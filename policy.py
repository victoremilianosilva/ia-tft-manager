from collections.abc import Mapping
import copy
import os
import shutil
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.distributions import Categorical

from action_contract import (
    ACTION_DIMS,
    MASK_SHAPES,
    CRITIC_MASK_FEATURE_DIM,
    CRITIC_MASK_EMBED_DIM,
)
from hierarchical_rollout_contract import STRATEGY_CHOICES
# Must remain in parity with cpp/src/lobby/EconomyEngine.cpp.
# Prefix XP totals from level 2 to each target level (1..10).
_TARGET_LEVEL_XP_PREFIX = (0, 0, 0, 2, 8, 18, 38, 74, 130, 198, 266)
_TARGET_LEVEL_XP_PER_BUY = 4
_TARGET_LEVEL_GOLD_PER_BUY = 4

from semantic_observation import (
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_GLOBAL_FEATURES,
    SEMANTIC_ITEM_OFFSET,
    SEMANTIC_V8_GLOBAL_FEATURES,
    SEMANTIC_V8_ITEM_OFFSET,
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_ENTITY_FEATURES,
    SEMANTIC_ID_EMBED_DIM,
    SEMANTIC_TRAIT_SLOTS,
    SEMANTIC_TRAIT_VOCAB_SIZE,
    SEMANTIC_TRAIT_EMBED_DIM,
    SEMANTIC_STATE_CONTRACT_ID,
    SEMANTIC_INTENT_CLASSES,
    SEMANTIC_INTENT_FEATURE_INDEX,
)


def _manual_gru_sequence(encoded_sequence, recurrent_state, episode_start, weight_ih, weight_hh, bias_ih, bias_hh):
    """Pure tensor implementation of the PPO recurrent sequence replay."""
    input_gates = F.linear(encoded_sequence, weight_ih, bias_ih)
    hidden = recurrent_state
    outputs = []
    for time_index in range(encoded_sequence.shape[0]):
        hidden = hidden * (~episode_start[time_index]).to(
            dtype=encoded_sequence.dtype
        ).unsqueeze(-1)
        hidden_gates = F.linear(hidden, weight_hh, bias_hh)
        input_reset, input_update, input_new = input_gates[time_index].chunk(3, dim=-1)
        hidden_reset, hidden_update, hidden_new = hidden_gates.chunk(3, dim=-1)
        reset_gate = torch.sigmoid(input_reset + hidden_reset)
        update_gate = torch.sigmoid(input_update + hidden_update)
        new_gate = torch.tanh(input_new + reset_gate * hidden_new)
        hidden = new_gate + update_gate * (hidden - new_gate)
        outputs.append(hidden)
    return torch.stack(outputs, dim=0)


class _TemporalMappingView(Mapping):
    """Reusable read-only mapping that exposes one timestep without rebuilding dicts."""

    def __init__(self, source, index_ref, time_steps):
        self._index_ref = index_ref
        self._time_steps = time_steps
        self._values = {
            key: (
                _TemporalMappingView(value, index_ref, time_steps)
                if isinstance(value, Mapping)
                else value
            )
            for key, value in source.items()
        }

    def __getitem__(self, key):
        value = self._values[key]
        if isinstance(value, _TemporalMappingView):
            return value
        if (
            isinstance(value, torch.Tensor)
            and value.ndim > 0
            and value.shape[0] == self._time_steps
        ):
            return value[self._index_ref[0]]
        return value

    def __iter__(self):
        return iter(self._values)

    def __len__(self):
        return len(self._values)


def _semantic_encoder_numeric_layout(global_features, item_offset):
    intent_indices = tuple(
        global_features + slot * SEMANTIC_ENTITY_FEATURES + SEMANTIC_INTENT_FEATURE_INDEX
        for slot in range(SEMANTIC_ENTITY_SLOTS)
    )
    intent_set = set(intent_indices)
    kept = [index for index in range(item_offset) if index not in intent_set]
    return intent_indices, kept


def _copy_v8_numeric_columns(source, migrated, old_kept, new_kept):
    # v9 appends two global plan features immediately before entity slots.
    # Global columns retain their indices; every entity/item-prefix column
    # moves by +2. New target-level columns remain zero for old checkpoints.
    new_positions = {feature_index: position for position, feature_index in enumerate(new_kept)}
    for old_position, old_feature_index in enumerate(old_kept):
        new_feature_index = (
            old_feature_index
            if old_feature_index < SEMANTIC_V8_GLOBAL_FEATURES
            else old_feature_index + 2
        )
        migrated[:, new_positions[new_feature_index]] = source[:, old_position]


def _migrate_scalar_intent_encoder_tensor(saved_tensor, current_shape, device=None, moment_power=1):
    """Migrate legacy scalar intents and insert neutral v9 target-level columns."""
    old_numeric_dim = SEMANTIC_V8_ITEM_OFFSET
    new_numeric_dim = SEMANTIC_ITEM_OFFSET - SEMANTIC_ENTITY_SLOTS
    embedding_dim = (
        SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
    )
    old_intents, old_kept = _semantic_encoder_numeric_layout(
        SEMANTIC_V8_GLOBAL_FEATURES, old_numeric_dim
    )
    new_intents, new_kept = _semantic_encoder_numeric_layout(
        SEMANTIC_GLOBAL_FEATURES, SEMANTIC_ITEM_OFFSET
    )
    old_input_dim = old_numeric_dim + embedding_dim
    new_input_dim = len(new_kept) + embedding_dim + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES + 1
    if (
        saved_tensor.ndim != 2
        or tuple(saved_tensor.shape)[1] != old_input_dim
        or tuple(current_shape)[1] != new_input_dim
        or tuple(saved_tensor.shape)[0] != tuple(current_shape)[0]
    ):
        raise ValueError(
            f"scalar-intent encoder tensor has incompatible shapes: "
            f"saved={tuple(saved_tensor.shape)}, current={tuple(current_shape)}"
        )
    target_device = saved_tensor.device if device is None else device
    migrated = torch.zeros(tuple(current_shape), dtype=saved_tensor.dtype, device=target_device)
    source = saved_tensor.to(device=target_device)
    _copy_v8_numeric_columns(source, migrated, old_kept, new_kept)
    new_numeric_dim = len(new_kept)
    migrated[:, new_numeric_dim:new_numeric_dim + embedding_dim] = source[:, old_numeric_dim:]
    categorical_offset = new_numeric_dim + embedding_dim
    for slot, old_index in enumerate(old_intents):
        scalar_moment = source[:, old_index]
        for intent_code in range(SEMANTIC_INTENT_CLASSES):
            scale = (intent_code / 6.0) ** moment_power
            migrated[:, categorical_offset + slot * SEMANTIC_INTENT_CLASSES + intent_code] = (
                scalar_moment * scale
            )
    return migrated


def _migrate_v8_onehot_encoder_tensor(saved_tensor, current_shape, device=None):
    """Insert v9 target-level columns while preserving all v8 encoder weights."""
    old_numeric_dim = SEMANTIC_V8_ITEM_OFFSET
    embedding_dim = (
        SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
    )
    _, old_kept = _semantic_encoder_numeric_layout(
        SEMANTIC_V8_GLOBAL_FEATURES, old_numeric_dim
    )
    _, new_kept = _semantic_encoder_numeric_layout(
        SEMANTIC_GLOBAL_FEATURES, SEMANTIC_ITEM_OFFSET
    )
    old_numeric_kept_dim = len(old_kept)
    new_numeric_kept_dim = len(new_kept)
    categorical_dim = SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES
    old_input_dim = old_numeric_kept_dim + embedding_dim + categorical_dim
    new_input_dim = new_numeric_kept_dim + embedding_dim + categorical_dim + 1
    if (
        saved_tensor.ndim != 2
        or tuple(saved_tensor.shape)[1] != old_input_dim
        or tuple(current_shape)[1] != new_input_dim
        or tuple(saved_tensor.shape)[0] != tuple(current_shape)[0]
    ):
        raise ValueError(
            f"semantic v8 encoder tensor has incompatible shapes: "
            f"saved={tuple(saved_tensor.shape)}, current={tuple(current_shape)}"
        )
    target_device = saved_tensor.device if device is None else device
    migrated = torch.zeros(tuple(current_shape), dtype=saved_tensor.dtype, device=target_device)
    source = saved_tensor.to(device=target_device)
    _copy_v8_numeric_columns(source, migrated, old_kept, new_kept)
    migrated[:, new_numeric_kept_dim:new_numeric_kept_dim + embedding_dim] = (
        source[:, old_numeric_kept_dim:old_numeric_kept_dim + embedding_dim]
    )
    old_categorical_offset = old_numeric_kept_dim + embedding_dim
    new_categorical_offset = new_numeric_kept_dim + embedding_dim
    migrated[:, new_categorical_offset:new_categorical_offset + categorical_dim] = source[:, old_categorical_offset:old_categorical_offset + categorical_dim]
    return migrated


def _migrate_semantic_encoder_tensor(saved_tensor, current_shape, device=None, moment_power=1):
    old_v9_onehot_dim = (
        SEMANTIC_ITEM_OFFSET - SEMANTIC_ENTITY_SLOTS
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES
    )
    if saved_tensor.ndim == 2 and tuple(saved_tensor.shape)[1] == old_v9_onehot_dim:
        expected = (tuple(saved_tensor.shape)[0], old_v9_onehot_dim + 1)
        if tuple(current_shape) != expected:
            raise ValueError(
                f"semantic v9 encoder tensor has incompatible shapes: "
                f"saved={tuple(saved_tensor.shape)}, current={tuple(current_shape)}"
            )
        migrated = torch.zeros(tuple(current_shape), dtype=saved_tensor.dtype,
                               device=saved_tensor.device if device is None else device)
        migrated[:, :old_v9_onehot_dim] = saved_tensor.to(device=migrated.device)
        return migrated
    old_v8_onehot_dim = (
        SEMANTIC_V8_ITEM_OFFSET - SEMANTIC_ENTITY_SLOTS
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES
    )
    if saved_tensor.ndim == 2 and tuple(saved_tensor.shape)[1] == old_v8_onehot_dim:
        return _migrate_v8_onehot_encoder_tensor(
            saved_tensor, current_shape, device=device
        )
    return _migrate_scalar_intent_encoder_tensor(
        saved_tensor, current_shape, device=device, moment_power=moment_power
    )


def migrate_policy_state_dict(saved_state: Mapping, current_state: Mapping) -> dict:
    """Migrate v8 semantic policy weights to v9 without resetting learned behavior.

    Existing global/entity/item, champion and trait columns are preserved.
    The two newly introduced target-level features start with zero influence.
    Legacy scalar-intent checkpoints also retain the existing scalar-to-one-hot
    projection, with the v9 feature offset applied explicitly.
    """
    if not isinstance(saved_state, Mapping) or not isinstance(current_state, Mapping):
        raise TypeError("policy checkpoint migration requires state-dict mappings")
    missing = set(current_state) - set(saved_state)
    unexpected = set(saved_state) - set(current_state)
    approved_new_head = {
        "strategy_head.weight", "strategy_head.bias",
        "composition_candidate_encoder.0.weight",
        "composition_candidate_encoder.0.bias",
        "composition_candidate_scorer.0.weight",
        "composition_candidate_scorer.0.bias",
        "composition_candidate_scorer.2.weight",
        "composition_candidate_scorer.2.bias",
    }
    if unexpected or missing - approved_new_head:
        raise ValueError(
            "policy checkpoint keys are incompatible: "
            f"missing={sorted(missing)}, unexpected={sorted(unexpected)}"
        )
    required_groups = (
        {"strategy_head.weight", "strategy_head.bias"},
        {"composition_candidate_encoder.0.weight", "composition_candidate_encoder.0.bias"},
        {"composition_candidate_scorer.0.weight", "composition_candidate_scorer.0.bias"},
        {"composition_candidate_scorer.2.weight", "composition_candidate_scorer.2.bias"},
    )
    if any(group.intersection(missing) and not group.issubset(missing) for group in required_groups):
        raise ValueError("Strategic warm start cannot migrate a partial policy head.")
    migrated = {}
    expanded_key = "semantic_encoder.0.weight"
    for name, current_value in current_state.items():
        if name not in saved_state:
            # The new policy head is deliberately initialized from the current
            # seeded policy. Every pre-existing parameter remains checkpoint-owned.
            migrated[name] = current_value.detach().clone()
            continue
        saved_value = saved_state[name]
        if not isinstance(saved_value, torch.Tensor) or not isinstance(current_value, torch.Tensor):
            raise TypeError(f"policy checkpoint entry {name} must be a tensor")
        if tuple(saved_value.shape) == tuple(current_value.shape):
            migrated[name] = saved_value
            continue
        if name == expanded_key:
            migrated[name] = _migrate_semantic_encoder_tensor(
                saved_value, current_value.shape, device=current_value.device
            )
            continue
        raise ValueError(
            f"policy checkpoint tensor {name} has incompatible shape "
            f"{tuple(saved_value.shape)}; expected {tuple(current_value.shape)}"
        )
    return migrated


def migrate_optimizer_state_dict(saved_state: Mapping, policy: nn.Module) -> dict:
    """Migrate Adam moments alongside semantic v8 -> v9 policy weights."""
    if not isinstance(saved_state, Mapping) or not isinstance(policy, nn.Module):
        raise TypeError("optimizer checkpoint migration requires a mapping and policy module")
    migrated = copy.deepcopy(saved_state)
    groups = migrated.get("param_groups")
    state = migrated.get("state")
    if not isinstance(groups, list) or not isinstance(state, Mapping):
        raise ValueError("optimizer checkpoint is missing param_groups or state")
    parameter_ids = [identifier for group in groups for identifier in group.get("params", [])]
    named_parameters = list(policy.named_parameters())
    if len(parameter_ids) < len(named_parameters):
        missing_parameters = named_parameters[len(parameter_ids):]
        missing_names = [name for name, _ in missing_parameters]
        strategy_parameters = ["strategy_head.weight", "strategy_head.bias"]
        composition_parameters = [
            "composition_candidate_encoder.0.weight", "composition_candidate_encoder.0.bias",
            "composition_candidate_scorer.0.weight", "composition_candidate_scorer.0.bias",
            "composition_candidate_scorer.2.weight", "composition_candidate_scorer.2.bias",
        ]
        # New heads may be introduced together or independently, but must form
        # the exact suffix of the current parameter order. Existing Adam IDs
        # therefore remain aligned with every legacy parameter.
        approved_suffixes = (
            strategy_parameters,
            composition_parameters,
            strategy_parameters + composition_parameters,
            composition_parameters + strategy_parameters,
        )
        if len(groups) != 1 or missing_names not in approved_suffixes:
            raise ValueError("optimizer parameter ordering does not match the migrated policy")
        next_identifier = max(parameter_ids, default=-1) + 1
        new_identifiers = list(range(next_identifier, next_identifier + len(missing_parameters)))
        groups[0]["params"].extend(new_identifiers)
        parameter_ids.extend(new_identifiers)
        for identifier in new_identifiers:
            state[identifier] = {}
    if len(parameter_ids) != len(named_parameters):
        raise ValueError("optimizer parameter ordering does not match the migrated policy")
    expanded_name = "semantic_encoder.0.weight"
    for identifier, (name, parameter) in zip(parameter_ids, named_parameters):
        if name != expanded_name or identifier not in state:
            continue
        parameter_state = state[identifier]
        if not isinstance(parameter_state, Mapping):
            raise ValueError("Adam parameter state must be a mapping")
        for state_name, value in list(parameter_state.items()):
            if not isinstance(value, torch.Tensor) or value.ndim == 0:
                continue
            if tuple(value.shape) == tuple(parameter.shape):
                continue
            moment_power = 2 if state_name in {"exp_avg_sq", "max_exp_avg_sq"} else 1
            parameter_state[state_name] = _migrate_semantic_encoder_tensor(
                value, parameter.shape, device=parameter.device, moment_power=moment_power
            )
    return migrated

class TFTPolicy(nn.Module):
  
    def __init__(self, obs_dim, action_dims, hidden_size=512, semantic_vocab_size=2):
        super().__init__()

        if list(action_dims) != ACTION_DIMS:
            raise ValueError(
                f"Dimensões de ação inválidas: {action_dims}. "
                f"Esperado: {ACTION_DIMS}"
            )
        if isinstance(obs_dim, bool) or int(obs_dim) != 1 or obs_dim != 1:
            raise ValueError(
                "Native PPO observations are a one-scalar carrier; "
                "all decision features must come from semantic-state v9."
            )

        self.obs_dim = 1
        self.action_dims = list(action_dims)
        self.num_action_types = self.action_dims[0]
        self.num_cell_features = 5
        self.candidate_feature_dim = 6
        self.item_component_feature_dim = 10
        self.item_semantic_feature_dim = 17
        self.item_target_feature_dim = 17
        intent_scalar_indices = {
            SEMANTIC_GLOBAL_FEATURES
            + slot * SEMANTIC_ENTITY_FEATURES
            + SEMANTIC_INTENT_FEATURE_INDEX
            for slot in range(SEMANTIC_ENTITY_SLOTS)
        }
        self.register_buffer(
            "_semantic_numeric_keep_indices",
            torch.tensor(
                [index for index in range(SEMANTIC_ITEM_OFFSET) if index not in intent_scalar_indices],
                dtype=torch.long,
            ),
            persistent=False,
        )

        # Encoder Convolucional (Percepção Espacial Geométrica)
        self.board_cnn = nn.Sequential(
            nn.Conv2d(in_channels=self.num_cell_features, out_channels=32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Flatten()
        )
        cnn_output_dim = 4 * 7 * 64  # 1792 neurônios de mapas de características

        # Camada de Fusão de Alta Performance
        self.fusion = nn.Sequential(
            nn.Linear(cnn_output_dim + 256, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU()
        )

        # --- Cabeças de Decisão Autorregressivas ---
        self.type_head = nn.Linear(hidden_size, action_dims[0])
        # Bench and shop candidates are projected from the native semantic entity
        # records. Shared per-slot scorers condition each action logit on its
        # factual candidate features, not only its slot index.
        self.shop_head = nn.Sequential(
            nn.Linear(hidden_size + self.num_action_types + self.candidate_feature_dim, 256),
            nn.ReLU(),
            nn.Linear(256, 1),
        )
        # The shop scorer now also contributes to the BUY-vs-other-action
        # decision. Start that shared opportunity signal neutrally; legacy
        # checkpoints still restore their learned scorer weights unchanged.
        nn.init.zeros_(self.shop_head[-1].weight)
        nn.init.zeros_(self.shop_head[-1].bias)
        self.sell_head = nn.Sequential(
            nn.Linear(hidden_size + self.num_action_types + self.candidate_feature_dim, 256),
            nn.ReLU(),
            nn.Linear(256, 1),
        )
        self.bench_head = nn.Linear(hidden_size + self.num_action_types, action_dims[2])
        self.bench_to_board_head = nn.Linear(
            hidden_size + self.num_action_types + action_dims[2] + self.candidate_feature_dim,
            action_dims[3],
        )
        self.board_source_head = nn.Linear(hidden_size + self.num_action_types, action_dims[4])
        self.board_move_target_head = nn.Linear(
            hidden_size + self.num_action_types + action_dims[4], action_dims[5]
        )
        # Item operations share the same action type distribution and six-value
        # action record, but use conditional argument heads while preserving the
        # canonical shop/move action argument dimensions.
        self.item_inventory_head = nn.Linear(hidden_size + self.num_action_types, 9)
        self.item_component_first_head = nn.Linear(hidden_size + self.num_action_types, 10)
        self.item_component_second_head = nn.Linear(
            hidden_size + self.num_action_types + 10, 10
        )
        self.item_target_head = nn.Linear(
            hidden_size + self.num_action_types + 20, 37
        )
        # Slot-local semantic scorers let item actions compare the actual item,
        # component, recipe and target rather than learning arbitrary slot IDs.
        # Their final layers start at zero so candidate features contribute
        # neutrally at initialization and are learned through PPO updates.
        self.item_inventory_candidate_head = nn.Sequential(
            nn.Linear(hidden_size + self.num_action_types + self.item_semantic_feature_dim + 2, 64),
            nn.ReLU(),
            nn.Linear(64, 1),
        )
        self.item_anvil_candidate_head = nn.Sequential(
            nn.Linear(hidden_size + self.num_action_types + 13, 64),
            nn.ReLU(),
            nn.Linear(64, 1),
        )
        self.item_component_candidate_head = nn.Sequential(
            nn.Linear(hidden_size + self.num_action_types + 10 + 1, 64),
            nn.ReLU(),
            nn.Linear(64, 1),
        )
        self.item_target_candidate_head = nn.Sequential(
            nn.Linear(
                hidden_size + self.num_action_types + 20
                + self.item_semantic_feature_dim + self.item_target_feature_dim + 1,
                128,
            ),
            nn.ReLU(),
            nn.Linear(128, 1),
        )
        for candidate_head in (
            self.item_inventory_candidate_head,
            self.item_anvil_candidate_head,
            self.item_component_candidate_head,
            self.item_target_candidate_head,
        ):
            nn.init.zeros_(candidate_head[-1].weight)
            nn.init.zeros_(candidate_head[-1].bias)
        # The Critic receives the exact decision-correlated mask bundle through
        # an independent side input. Zero initialization starts with a neutral
        # mask contribution while allowing PPO to learn mask relevance.
        self.critic_mask_encoder = nn.Linear(
            CRITIC_MASK_FEATURE_DIM, CRITIC_MASK_EMBED_DIM
        )
        nn.init.zeros_(self.critic_mask_encoder.weight)
        nn.init.zeros_(self.critic_mask_encoder.bias)
        # Shared recurrent state is the PPO agent's own temporal memory. It is
        # deliberately independent from Evaluator/StrategicPlanner outputs.
        self.recurrent_hidden_size = int(hidden_size)
        self.recurrent_cell = nn.GRUCell(hidden_size, hidden_size)
        self.recurrent_compile_enabled = self._configure_recurrent_compile()
        # Full-sequence compilation is opt-in: the measured cold compile took
        # ~154s on the target Windows CPU, so it must never surprise training.
        self.recurrent_sequence_compile_enabled = self._read_recurrent_sequence_compile_flag()
        self._compiled_recurrent_sequence = None
        self._recurrent_sequence_compile_failed = False
        self.value_head = nn.Linear(hidden_size + CRITIC_MASK_EMBED_DIM, 1)

        # Native semantic state is an independent, versioned side input. A
        # zero-initialized final layer starts with a neutral semantic residual
        # while allowing PPO gradients to train the native feature path.
        if isinstance(semantic_vocab_size, bool) or int(semantic_vocab_size) < 2:
            raise ValueError("semantic_vocab_size must be an integer >= 2")
        self.semantic_id_embedding = nn.Embedding(
            int(semantic_vocab_size), SEMANTIC_ID_EMBED_DIM, padding_idx=0
        )
        self.semantic_trait_embedding = nn.Embedding(
            SEMANTIC_TRAIT_VOCAB_SIZE + 1, SEMANTIC_TRAIT_EMBED_DIM, padding_idx=0
        )
        semantic_input_dim = (
            SEMANTIC_ITEM_OFFSET - SEMANTIC_ENTITY_SLOTS
            + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
            + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
            + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES
            + 1  # policy-side gold above the 50-gold interest cap
        )
        self.semantic_encoder = nn.Sequential(
            nn.Linear(semantic_input_dim, 256),
            nn.ReLU(),
            nn.Linear(256, hidden_size),
        )
        nn.init.zeros_(self.semantic_encoder[-1].weight)
        nn.init.zeros_(self.semantic_encoder[-1].bias)
        # New policies start with neutral categorical-intent influence. Legacy
        # checkpoints project their scalar weights into these columns on warm start.
        # The categorical intent block and appended excess-gold signal start neutral.
        # Include the extra gold column in the slice offset; otherwise the first
        # intent column remains randomly initialized and changes the warm start.
        nn.init.zeros_(
            self.semantic_encoder[0].weight[
                :, -(SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES + 1):
            ]
        )

        # Candidate-conditioned composition policy. Candidate evidence is
        # encoded per option, then scored against the same recurrent PPO state.
        self.composition_candidate_encoder = nn.Sequential(
            nn.Linear(16, hidden_size),
            nn.Tanh(),
        )
        self.composition_candidate_scorer = nn.Sequential(
            nn.Linear(hidden_size * 2 + len(STRATEGY_CHOICES), hidden_size),
            nn.Tanh(),
            nn.Linear(hidden_size, 1),
        )
        # All newly introduced hierarchical parameters stay after the legacy
        # action-only parameters. Strategy is registered last so the original
        # Adam parameter IDs remain a strict prefix during warm-start migration.
        self.strategy_head = nn.Linear(
            hidden_size + len(STRATEGY_CHOICES), len(STRATEGY_CHOICES)
        )

    @staticmethod
    def _read_recurrent_compile_flag():
        raw = os.environ.get("TFT_GRU_COMPILE", "1").strip().lower()
        if raw in {"1", "true", "yes", "on"}:
            return True
        if raw in {"0", "false", "no", "off", ""}:
            return False
        raise ValueError(
            "TFT_GRU_COMPILE must be one of 1/0, true/false, yes/no or on/off."
        )

    @staticmethod
    def _windows_cpp_compiler_available():
        return os.name != "nt" or shutil.which("cl") is not None

    def _configure_recurrent_compile(self):
        """Optionally compile only the GRUCell without changing its parameters or state-dict keys."""
        enabled = self._read_recurrent_compile_flag()
        mode = os.environ.get("TFT_GRU_COMPILE_MODE", "default").strip().lower()
        supported_modes = {
            "default",
            "reduce-overhead",
            "max-autotune",
            "max-autotune-no-cudagraphs",
        }
        if mode not in supported_modes:
            raise ValueError(
                "TFT_GRU_COMPILE_MODE must be one of: "
                + ", ".join(sorted(supported_modes))
            )
        if not enabled:
            return False

        # TorchInductor's CPU backend requires a working C++ compiler on Windows.
        # Keep training usable from ordinary PowerShell/CMD sessions where the
        # Visual Studio developer environment (cl.exe) has not been initialized.
        if not self._windows_cpp_compiler_available():
            print(
                "⚠️ TFT_GRU_COMPILE habilitado, mas cl.exe não está no PATH; "
                "usando GRU eager nesta execução. Abra um Developer Command Prompt "
                "para habilitar a compilação."
            )
            return False

        compile_module = getattr(self.recurrent_cell, "compile", None)
        if not callable(compile_module):
            raise RuntimeError(
                "TFT_GRU_COMPILE=1 requires a PyTorch version exposing nn.Module.compile()."
            )
        # Module.compile installs a lazy compiled call path in-place. The GRUCell
        # module and its parameter names remain unchanged, so checkpoints/optimizers
        # retain the exact eager state-dict contract. Compilation happens on first use.
        compile_module(mode=mode)
        return True

    @staticmethod
    def _read_recurrent_sequence_compile_flag():
        raw = os.environ.get("TFT_GRU_SEQUENCE_COMPILE", "0").strip().lower()
        if raw in {"1", "true", "yes", "on"}:
            return True
        if raw in {"0", "false", "no", "off", ""}:
            return False
        raise ValueError(
            "TFT_GRU_SEQUENCE_COMPILE must be one of 1/0, true/false, yes/no or on/off."
        )

    def _run_recurrent_sequence(self, encoded_sequence, recurrent_state, episode_start):
        """Replay the exact GRU sequence, optionally using a lazy compiled graph."""
        if encoded_sequence.ndim != 3:
            raise ValueError("Recurrent sequence input must be [time, agents, features].")
        time_steps, agents = encoded_sequence.shape[:2]
        expected_state = (agents, self.recurrent_hidden_size)
        if tuple(recurrent_state.shape) != expected_state:
            raise ValueError("Recurrent sequence initial state has an incompatible shape.")
        if tuple(episode_start.shape) != (time_steps, agents):
            raise ValueError("Recurrent sequence episode_start must be [time, agents].")

        cell = self.recurrent_cell
        args = (
            encoded_sequence, recurrent_state, episode_start,
            cell.weight_ih, cell.weight_hh, cell.bias_ih, cell.bias_hh,
        )
        if self.recurrent_sequence_compile_enabled and not self._recurrent_sequence_compile_failed:
            if self._compiled_recurrent_sequence is None:
                mode = os.environ.get("TFT_GRU_SEQUENCE_COMPILE_MODE", "default").strip().lower()
                supported_modes = {
                    "default", "reduce-overhead", "max-autotune",
                    "max-autotune-no-cudagraphs",
                }
                if mode not in supported_modes:
                    raise ValueError(
                        "TFT_GRU_SEQUENCE_COMPILE_MODE must be one of: "
                        + ", ".join(sorted(supported_modes))
                    )
                if not self._windows_cpp_compiler_available():
                    self._recurrent_sequence_compile_failed = True
                    print(
                        "⚠️ TFT_GRU_SEQUENCE_COMPILE habilitado, mas cl.exe não está no PATH; "
                        "usando replay eager nesta execução."
                    )
                else:
                    try:
                        self._compiled_recurrent_sequence = torch.compile(
                            _manual_gru_sequence, mode=mode
                        )
                    except Exception as exc:
                        self._recurrent_sequence_compile_failed = True
                        print(
                            "⚠️ Não foi possível preparar a compilação da sequência GRU; "
                            f"usando eager. Motivo: {type(exc).__name__}: {exc}"
                        )
            if self._compiled_recurrent_sequence is not None:
                try:
                    return self._compiled_recurrent_sequence(*args)
                except Exception as exc:
                    # A failed compiled invocation has not returned an output, so
                    # replay the same inputs through the reference eager function.
                    self._compiled_recurrent_sequence = None
                    self._recurrent_sequence_compile_failed = True
                    print(
                        "⚠️ Falha no replay compilado da sequência GRU; "
                        f"desativando-o e usando eager. Motivo: {type(exc).__name__}: {exc}"
                    )
        return _manual_gru_sequence(*args)

    @staticmethod
    def _neural_activation_profile(tensor, bins=24):
        """Return a bounded signed activation profile for read-only Viewer telemetry."""
        if not isinstance(tensor, torch.Tensor) or tensor.ndim < 2:
            raise ValueError("Neural activation telemetry expects a batched tensor.")
        flattened = tensor.detach().float().reshape(tensor.shape[0], 1, -1)
        pooled = F.adaptive_avg_pool1d(flattened, min(int(bins), flattened.shape[-1]))
        return torch.tanh(pooled.squeeze(1)).cpu().tolist()

    def encode(self, obs, semantic_state=None, semantic_entities=None, return_diagnostics=False):
        """Encode only the identity-bound native semantic-state v9 projection."""
        if not isinstance(obs, torch.Tensor) or obs.ndim != 2 or obs.shape[-1] != 1:
            raise ValueError("Native PPO observations must be a [batch, 1] neutral carrier.")
        entities = (
            semantic_entities
            if semantic_entities is not None
            else self._semantic_entity_features(semantic_state, obs)
        )
        board_entities = entities[:, :28, :]
        board_features = torch.stack(
            (
                board_entities[:, :, 0],
                board_entities[:, :, 2],
                board_entities[:, :, 1],
                board_entities[:, :, 3],
                board_entities[:, :, 4],
            ),
            dim=-1,
        )
        board_2d = board_features.reshape(
            obs.shape[0], 4, 7, self.num_cell_features
        ).permute(0, 3, 1, 2).contiguous()
        cnn_features = self.board_cnn(board_2d)

        numeric = semantic_state["numeric"]
        global_numeric = numeric[:, :SEMANTIC_ITEM_OFFSET].index_select(
            1, self._semantic_numeric_keep_indices
        )
        champion_ids = semantic_state.get("champion_ids")
        if (
            not isinstance(champion_ids, torch.Tensor)
            or tuple(champion_ids.shape) != (obs.shape[0], SEMANTIC_ENTITY_SLOTS)
            or champion_ids.dtype != torch.long
            or champion_ids.device != obs.device
        ):
            raise ValueError("semantic champion IDs are missing or misaligned")
        if champion_ids.numel() and (
            (champion_ids < 0).any()
            or (champion_ids >= self.semantic_id_embedding.num_embeddings).any()
        ):
            raise ValueError("semantic champion ID is outside the checkpoint catalog vocabulary")
        embedded_ids = self.semantic_id_embedding(champion_ids).reshape(obs.shape[0], -1)

        item_state = semantic_state.get("items")
        if not isinstance(item_state, Mapping):
            raise ValueError("native semantic item state is missing")
        trait_ids = item_state.get("trait_ids")
        if (
            not isinstance(trait_ids, torch.Tensor)
            or tuple(trait_ids.shape) != (
                obs.shape[0], SEMANTIC_ENTITY_SLOTS, SEMANTIC_TRAIT_SLOTS
            )
            or trait_ids.dtype != torch.long
            or trait_ids.device != obs.device
        ):
            raise ValueError("semantic trait IDs are missing or misaligned")
        if trait_ids.numel() and (
            (trait_ids < 0).any()
            or (trait_ids > SEMANTIC_TRAIT_VOCAB_SIZE).any()
        ):
            raise ValueError("semantic trait ID is outside the stable hash vocabulary")
        trait_embeddings = self.semantic_trait_embedding(trait_ids)
        trait_mask = (trait_ids != 0).unsqueeze(-1)
        trait_counts = trait_mask.sum(dim=2).clamp_min(1)
        pooled_trait_embeddings = (
            trait_embeddings * trait_mask.to(trait_embeddings.dtype)
        ).sum(dim=2) / trait_counts.to(trait_embeddings.dtype)
        intent_codes = torch.round(
            entities[:, :, SEMANTIC_INTENT_FEATURE_INDEX] * 6.0
        ).long().clamp_(0, SEMANTIC_INTENT_CLASSES - 1)
        intent_one_hot = F.one_hot(
            intent_codes, num_classes=SEMANTIC_INTENT_CLASSES
        ).to(dtype=global_numeric.dtype).reshape(obs.shape[0], -1)
        # Explicit factual signal for gold above the 50-gold interest cap.
        # This is not a target balance: PPO jointly learns whether to invest or
        # retain the excess based on strategy, composition and match context.
        gold_above_interest_cap = torch.clamp(
            numeric[:, 5] - (50.0 / 200.0), min=0.0
        ).unsqueeze(-1)
        semantic_input = torch.cat(
            [
                global_numeric,
                embedded_ids,
                pooled_trait_embeddings.reshape(obs.shape[0], -1),
                intent_one_hot,
                gold_above_interest_cap,
            ],
            dim=-1,
        )
        semantic_hidden = self.semantic_encoder[0:2](semantic_input)
        combined = torch.cat([cnn_features, semantic_hidden], dim=-1)
        latent = self.fusion(combined)
        semantic_residual = self.semantic_encoder[2](semantic_hidden)
        encoded = latent + semantic_residual
        if not return_diagnostics:
            return encoded
        trace = {
            "contract_id": "tft.ppo.neural-activation-trace.v1",
            "source": "native_ppo_forward_pass",
            "layers": [
                {"name": "board_cnn", "values": self._neural_activation_profile(cnn_features)[0]},
                {"name": "semantic_encoder", "values": self._neural_activation_profile(semantic_hidden)[0]},
                {"name": "fusion", "values": self._neural_activation_profile(latent)[0]},
                {"name": "encoded", "values": self._neural_activation_profile(encoded)[0]},
            ],
        }
        return encoded, trace

    @staticmethod
    def _semantic_entity_features(semantic_state, obs):
        if (
            not isinstance(semantic_state, Mapping)
            or semantic_state.get("contract_id") != SEMANTIC_STATE_CONTRACT_ID
        ):
            raise ValueError("TFTPolicy requires the native semantic-state v9 contract.")
        if not isinstance(obs, torch.Tensor) or obs.ndim != 2 or obs.shape[-1] != 1:
            raise ValueError("Native PPO observations must be a [batch, 1] neutral carrier.")
        numeric = semantic_state.get("numeric")
        expected = (obs.shape[0], SEMANTIC_NUMERIC_DIM)
        if not isinstance(numeric, torch.Tensor) or tuple(numeric.shape) != expected:
            raise ValueError(f"semantic numeric input must have shape {expected}")
        if numeric.dtype != torch.float32 or numeric.device != obs.device:
            raise TypeError("semantic numeric input must be float32 on the observation device")
        return numeric[:, SEMANTIC_GLOBAL_FEATURES:SEMANTIC_ITEM_OFFSET].reshape(
            obs.shape[0], SEMANTIC_ENTITY_SLOTS, SEMANTIC_ENTITY_FEATURES
        )

    def _candidate_features(self, obs, semantic_state=None, semantic_entities=None):
        """Build bench/shop candidate features from native semantic entity rows."""
        entities = (
            semantic_entities
            if semantic_entities is not None
            else self._semantic_entity_features(semantic_state, obs)
        )
        candidates = entities[:, 28:, :]
        # Candidate-local intent, priority and opportunity cost accompany
        # base unit facts. Planner labels influence preference, never legality
        # or forced actions; lineup membership remains in the global context.
        features = torch.stack(
            (
                candidates[:, :, 0], candidates[:, :, 2], candidates[:, :, 1],
                candidates[:, :, 39], candidates[:, :, 40], candidates[:, :, 43],
            ),
            dim=-1,
        )
        return features[:, :self.action_dims[2], :], features[:, self.action_dims[2]:, :]

    def _item_state_features(self, obs, semantic_state=None, semantic_entities=None):
        """Return item/anvil tensors from the native semantic-state v9 carrier."""
        entities = (
            semantic_entities
            if semantic_entities is not None
            else self._semantic_entity_features(semantic_state, obs)
        )
        item_state = semantic_state.get("items")
        if not isinstance(item_state, Mapping):
            raise ValueError("native semantic item state is missing")
        expected = {
            "components": (obs.shape[0], self.item_component_feature_dim),
            "inventory": (obs.shape[0], 9, self.item_semantic_feature_dim),
            "recipes": (obs.shape[0], 100, self.item_semantic_feature_dim),
            "inventory_target_fit": (obs.shape[0], 9, 37),
            "recipe_target_fit": (obs.shape[0], 100, 37),
            "anvil_options": (obs.shape[0], 9, 11),
        }
        for field, shape in expected.items():
            value = item_state.get(field)
            if (
                not isinstance(value, torch.Tensor)
                or tuple(value.shape) != shape
                or value.dtype != torch.float32
                or value.device != obs.device
            ):
                raise ValueError(f"native semantic item field {field} is missing or misaligned")
        anvil_pending = item_state.get("anvil_pending")
        anvil_kind_features = item_state.get("anvil_kind_features")
        if (
            not isinstance(anvil_pending, torch.Tensor)
            or tuple(anvil_pending.shape) != (obs.shape[0],)
            or anvil_pending.dtype != torch.bool
            or anvil_pending.device != obs.device
            or not isinstance(anvil_kind_features, torch.Tensor)
            or tuple(anvil_kind_features.shape) != (obs.shape[0], 2)
            or anvil_kind_features.dtype != torch.float32
            or anvil_kind_features.device != obs.device
        ):
            raise ValueError("native semantic anvil identity/kind is missing or misaligned")
        targets = entities[:, :37, 12:29]
        return (
            item_state["components"],
            item_state["inventory"],
            item_state["recipes"],
            targets,
            item_state["inventory_target_fit"],
            item_state["recipe_target_fit"],
            item_state["anvil_options"],
            anvil_pending,
            anvil_kind_features,
        )

    def _item_inventory_logits(
        self, conditioned, inventory_features, inventory_target_fit,
        anvil_option_features, anvil_pending, anvil_kind_features
    ):
        logits = self.item_inventory_head(conditioned)
        context = conditioned.unsqueeze(1).expand(-1, 9, -1)
        fit_summary = torch.stack([
            inventory_target_fit.max(dim=-1).values,
            inventory_target_fit.mean(dim=-1),
        ], dim=-1)
        bag_scores = self.item_inventory_candidate_head(torch.cat(
            [
                context,
                inventory_features.to(dtype=conditioned.dtype),
                fit_summary.to(dtype=conditioned.dtype),
            ], dim=-1
        )).squeeze(-1)
        anvil_scores = self.item_anvil_candidate_head(torch.cat(
            [context, anvil_option_features.to(dtype=conditioned.dtype),
             anvil_kind_features.unsqueeze(1).expand(-1, 9, -1).to(dtype=conditioned.dtype)], dim=-1
        )).squeeze(-1)
        scores = torch.where(anvil_pending.unsqueeze(-1), anvil_scores, bag_scores)
        return logits + scores

    def _item_component_logits(self, conditioned, component_features, first_context=None):
        if first_context is None:
            first_context = torch.zeros(
                conditioned.shape[0], 10, device=conditioned.device, dtype=conditioned.dtype
            )
            logits = self.item_component_first_head(conditioned)
        else:
            logits = self.item_component_second_head(torch.cat([conditioned, first_context], dim=-1))
        candidate_context = torch.cat([
            conditioned.unsqueeze(1).expand(-1, 10, -1),
            first_context.unsqueeze(1).expand(-1, 10, -1),
            component_features.unsqueeze(-1).to(dtype=conditioned.dtype),
        ], dim=-1)
        return logits + self.item_component_candidate_head(candidate_context).squeeze(-1)

    def _item_target_logits(
        self, conditioned, target_context, item_features, target_features,
        compatibility_scores, anvil_pending
    ):
        logits = self.item_target_head(torch.cat([conditioned, target_context], dim=-1))
        batch = conditioned.shape[0]
        joined = torch.cat([
            conditioned.unsqueeze(1).expand(-1, 37, -1),
            target_context.unsqueeze(1).expand(-1, 37, -1),
            item_features.unsqueeze(1).expand(-1, 37, -1).to(dtype=conditioned.dtype),
            target_features.to(dtype=conditioned.dtype),
            compatibility_scores.unsqueeze(-1).to(dtype=conditioned.dtype),
        ], dim=-1)
        scores = self.item_target_candidate_head(joined).squeeze(-1)
        return logits + scores * (~anvil_pending).to(dtype=logits.dtype).unsqueeze(-1)

    def _bench_to_board_logits(self, conditioned, selected_slots, bench_candidate_features):
        """Score board destinations conditioned on the selected bench unit."""
        slot_onehot = F.one_hot(
            selected_slots.long(),
            num_classes=self.action_dims[2],
        ).to(dtype=conditioned.dtype)
        selected_features = bench_candidate_features.gather(
            1,
            selected_slots.long().view(-1, 1, 1).expand(
                -1, 1, self.candidate_feature_dim
            ),
        ).squeeze(1).to(dtype=conditioned.dtype)
        target_input = torch.cat(
            [conditioned, slot_onehot, selected_features],
            dim=-1,
        )
        return self.bench_to_board_head(target_input)

    @staticmethod
    def _candidate_logits(head, conditioned, candidate_features):
        """Score each candidate with shared weights and its own slot-local features."""
        batch, slots, feature_dim = candidate_features.shape
        context = conditioned.unsqueeze(1).expand(-1, slots, -1)
        joined = torch.cat([context, candidate_features], dim=-1)
        return head(joined.reshape(batch * slots, -1)).reshape(batch, slots)

    def _add_shop_opportunity_to_buy_logit(
        self, type_logits, action_features, shop_candidate_features, masks
    ):
        """Pool legal shop value into BUY before selecting the action type.

        Sampling and PPO replay share this exact computation so stored action
        log-probabilities remain consistent with the current policy.
        """
        if masks is None:
            return type_logits, None
        batch_size = action_features.shape[0]
        buy_type = torch.zeros(batch_size, dtype=torch.long, device=action_features.device)
        buy_onehot = F.one_hot(
            buy_type, num_classes=self.num_action_types
        ).to(dtype=action_features.dtype)
        buy_conditioned = torch.cat([action_features, buy_onehot], dim=-1)
        shop_opportunity_logits = self._candidate_logits(
            self.shop_head, buy_conditioned, shop_candidate_features
        )
        legal_shop = masks["shop_mask"].to(
            device=action_features.device, dtype=torch.bool
        )
        legal_shop_count = legal_shop.sum(dim=-1)
        masked_shop_opportunities = shop_opportunity_logits.masked_fill(
            ~legal_shop, torch.finfo(shop_opportunity_logits.dtype).min
        )
        shop_opportunity_value = (
            torch.logsumexp(masked_shop_opportunities, dim=-1)
            - legal_shop_count.clamp_min(1).to(
                dtype=shop_opportunity_logits.dtype
            ).log()
        )
        shop_opportunity_value = torch.where(
            legal_shop_count > 0,
            shop_opportunity_value,
            torch.zeros_like(shop_opportunity_value),
        )
        adjusted = type_logits.clone()
        adjusted[:, 0] = adjusted[:, 0] + shop_opportunity_value
        # BUY slot scoring uses the same BUY-conditioned candidates. Return the
        # differentiable logits so callers can reuse them instead of running the
        # identical shop_head projection a second time.
        return adjusted, shop_opportunity_logits

    def _critic_value(self, features, masks):
        """Estimate value from state features plus the independent exact-mask side input."""
        # Native mask validation guarantees bool tensors on the observation
        # device. Concatenate in bool and cast once, preserving contract order.
        mask_features = torch.cat([
            masks[name].reshape(masks[name].shape[0], -1)
            for name in MASK_SHAPES
        ], dim=-1).to(dtype=features.dtype)
        if mask_features.shape[-1] != CRITIC_MASK_FEATURE_DIM:
            raise ValueError(
                f"Critic mask feature size mismatch: {mask_features.shape[-1]} != "
                f"{CRITIC_MASK_FEATURE_DIM}."
            )
        mask_embedding = torch.tanh(self.critic_mask_encoder(mask_features))
        return self.value_head(torch.cat([features, mask_embedding], dim=-1)).squeeze(-1)

    @staticmethod
    def _resolve_native_ppo_input(obs, masks, semantic_state, native_input):
        if native_input is None:
            if obs is None:
                raise ValueError("Policy requires observations or a NativePPOInputBatch.")
            if not isinstance(semantic_state, Mapping):
                raise ValueError("Explicit policy tensors require native semantic_state v9.")
            return obs, masks, semantic_state
        if obs is not None or masks is not None or semantic_state is not None:
            raise ValueError("Pass native_input or explicit policy tensors, not both.")
        observations = getattr(native_input, "observations", None)
        native_masks = getattr(native_input, "masks", None)
        native_semantic_state = getattr(native_input, "semantic_state", None)
        if not isinstance(observations, torch.Tensor):
            raise TypeError("NativePPOInputBatch observations must be a torch.Tensor.")
        if not isinstance(native_masks, Mapping) or not isinstance(native_semantic_state, Mapping):
            raise TypeError("NativePPOInputBatch masks and semantic_state must be mappings.")
        return observations, native_masks, native_semantic_state

    def get_value(
        self, obs=None, masks=None, semantic_state=None, native_input=None,
        recurrent_state=None, episode_start=None, return_recurrent_state=False,
        active_strategies=None, active_composition_features=None, active_target_levels=None,
    ):
        """Evaluate a state using the same recurrent and hierarchical intent context."""
        obs, masks, semantic_state = self._resolve_native_ppo_input(
            obs, masks, semantic_state, native_input
        )
        masks = self._validate_mask_bundle(obs, masks)
        self._validate_semantic_state_finite(semantic_state, obs)
        encoded = self.encode(obs, semantic_state=semantic_state)
        if recurrent_state is None:
            recurrent_state = encoded.new_zeros((obs.shape[0], self.recurrent_hidden_size))
        if tuple(recurrent_state.shape) != (obs.shape[0], self.recurrent_hidden_size):
            raise ValueError("PPO recurrent state has an incompatible shape")
        if episode_start is not None:
            starts = torch.as_tensor(episode_start, dtype=torch.bool, device=obs.device).reshape(obs.shape[0])
            recurrent_state = recurrent_state * (~starts).to(encoded.dtype).unsqueeze(-1)
        next_state = self.recurrent_cell(encoded, recurrent_state)
        active_target_level_features = self._active_target_level_features(
            semantic_state, active_target_levels
        )
        critic_features = self._condition_action_features(
            next_state, active_strategies, active_composition_features,
            active_target_level_features,
        )
        value = self._critic_value(critic_features, masks)
        return (value, next_state) if return_recurrent_state else value

    def get_action(
        self, obs=None, masks=None, deterministic=False, semantic_state=None, native_input=None,
        compute_entropy=True, recurrent_state=None, episode_start=None,
        return_recurrent_state=False,
    ):
        """Sample actions and evaluate log probabilities through the native policy contract."""
        return self.get_action_and_value(
            obs, masks=masks, deterministic=deterministic,
            semantic_state=semantic_state, native_input=native_input,
            compute_entropy=compute_entropy, recurrent_state=recurrent_state,
            episode_start=episode_start, return_recurrent_state=return_recurrent_state,
        )

    @staticmethod
    def _validate_mask_bundle(obs, masks):
        """Validate the complete native mask snapshot before any policy computation."""
        if masks is None:
            raise ValueError(
                "Action masks nativas ausentes: a Policy exige o snapshot de "
                "legalidade correlacionado à observação."
            )
        if not isinstance(masks, Mapping):
            raise TypeError("Action masks devem ser fornecidas como um mapping.")

        if not isinstance(obs, torch.Tensor) or obs.ndim != 2:
            raise ValueError("Observação deve ser um tensor [batch, features].")

        batch_size = obs.shape[0]
        expected_keys = set(MASK_SHAPES)
        actual_keys = set(masks)
        missing = sorted(expected_keys - actual_keys)
        unexpected = sorted(actual_keys - expected_keys)
        if missing or unexpected:
            raise ValueError(
                f"Contrato de action masks inválido: ausentes={missing}, "
                f"inesperadas={unexpected}."
            )

        for name, shape in MASK_SHAPES.items():
            mask = masks[name]
            if not isinstance(mask, torch.Tensor):
                raise TypeError(f"Action mask '{name}' deve ser torch.Tensor.")
            expected_shape = (batch_size, *shape)
            if tuple(mask.shape) != expected_shape:
                raise ValueError(
                    f"Shape inválido para action mask '{name}': "
                    f"{tuple(mask.shape)}; esperado: {expected_shape}."
                )
            if mask.dtype != torch.bool:
                raise TypeError(
                    f"Action mask '{name}' deve ter dtype torch.bool; "
                    f"recebido {mask.dtype}."
                )
            if mask.device != obs.device:
                raise ValueError(
                    f"Action mask '{name}' está em {mask.device}, "
                    f"mas a observação está em {obs.device}."
                )
        return masks

    @staticmethod
    def _require_mask(masks, key):
        """Require a contract mask; never substitute a broader legacy mask."""
        if masks is None:
            raise ValueError(
                f"Action masks ausentes ao resolver a máscara obrigatória '{key}'."
            )
        if key not in masks:
            raise ValueError(
                f"Action mask obrigatória '{key}' ausente no snapshot correlacionado."
            )
        return masks[key]

    @staticmethod
    def _mask_logits(logits, mask):
        """Apply a validated native boolean mask to one policy distribution."""
        if not isinstance(mask, torch.Tensor) or mask.dtype != torch.bool:
            raise TypeError("Policy logits require a native torch.bool action mask.")
        if mask.device != logits.device:
            raise ValueError("Policy logits and action mask must share the same device.")
        if mask.shape != logits.shape:
            raise ValueError(
                f"Shape de máscara inválido: {tuple(mask.shape)}; "
                f"esperado: {tuple(logits.shape)}"
            )

        # 🚫 Não permitir distribuições sem nenhuma opção válida.
        invalid_rows = ~mask.any(dim=-1)

        if invalid_rows.any():
            rows = invalid_rows.nonzero().flatten().tolist()
            raise ValueError(
                f"Máscara sem opções válidas nas linhas: {rows}"
            )

        if not torch.isfinite(logits).all():
            raise FloatingPointError(
                "Os logits contêm NaN ou infinito."
            )

        return logits.masked_fill(
            ~mask,
            torch.finfo(logits.dtype).min,
        )

    @staticmethod
    def _validate_selected_actions(actions, mask, name):
        """Reject malformed or masked action indices without coercion."""
        if not isinstance(actions, torch.Tensor) or actions.dtype != torch.long:
            raise TypeError(f"Ação '{name}' deve ser um tensor torch.int64.")
        if not isinstance(mask, torch.Tensor) or mask.dtype != torch.bool:
            raise TypeError(f"Máscara de '{name}' deve ser um tensor torch.bool.")
        if actions.device != mask.device:
            raise ValueError(f"Ação e máscara de '{name}' devem estar no mesmo device.")
        if actions.ndim != 1 or mask.ndim != 2:
            raise ValueError(f"Formato inválido ao validar ação '{name}'.")
        if actions.shape[0] != mask.shape[0]:
            raise ValueError(f"Batch incompatível ao validar ação '{name}'.")
        if ((actions < 0) | (actions >= mask.shape[1])).any():
            raise ValueError(f"Índice fora dos limites para a ação '{name}'.")

        selected_valid = mask.gather(1, actions.unsqueeze(1)).squeeze(1)
        if not selected_valid.all():
            rows = (~selected_valid).nonzero().flatten().tolist()
            raise ValueError(
                f"Ação '{name}' bloqueada pela máscara nas linhas: {rows}"
            )

    @staticmethod
    def _validate_canonical_action_parameters(actions):
        """Validate the six-int PPO record without rewriting its parameter payload."""
        if not isinstance(actions, torch.Tensor) or actions.ndim != 2 or actions.shape[1] != 6:
            raise ValueError("Ações devem ter shape [batch, 6].")
        if actions.dtype != torch.long:
            raise TypeError("Ações PPO devem usar dtype torch.int64.")
        if actions.numel() and ((actions[:, 0] < 0) | (actions[:, 0] >= 9)).any():
            raise ValueError("Tipo de ação fora do catálogo PPO v1.")

    @staticmethod
    def _sample_categorical(logits, deterministic):
        """Build one categorical distribution and reuse it for sampling and scoring."""
        dist = Categorical(logits=logits)
        actions = torch.argmax(logits, dim=-1) if deterministic else dist.sample()
        return actions, dist

    def _validate_previous_strategies(self, previous_strategies, expected_shape, device):
        if (
            not isinstance(previous_strategies, torch.Tensor)
            or previous_strategies.dtype != torch.long
            or tuple(previous_strategies.shape) != tuple(expected_shape)
            or previous_strategies.device != device
        ):
            raise ValueError("previous_strategies must be aligned int64 strategy IDs or -1.")
        # One range check per sampled batch/sequence, never one device sync per
        # recurrent timestep in the BPTT replay loop.
        if bool(((previous_strategies < -1) | (
            previous_strategies >= len(STRATEGY_CHOICES)
        )).any()):
            raise ValueError("previous_strategies contains an unsupported strategy ID.")

    def _condition_action_features(
        self, recurrent_features, active_strategies=None, active_composition_features=None,
        active_target_level_features=None,
    ):
        """Use the learned strategic head directions as actor-side context.

        This shares existing parameters, preserving checkpoint and optimizer
        shapes. Unknown strategies are neutral; native legality masks remain
        the only authority for which concrete actions may be selected.
        """
        batch_size = recurrent_features.shape[0]
        conditioned = recurrent_features
        if active_strategies is not None:
            if (
                not isinstance(active_strategies, torch.Tensor)
                or active_strategies.dtype != torch.long
                or tuple(active_strategies.shape) != (batch_size,)
                or active_strategies.device != recurrent_features.device
            ):
                raise ValueError("active_strategies must be aligned int64 strategy IDs or -1.")
            if bool(((active_strategies < -1) | (active_strategies >= len(STRATEGY_CHOICES))).any()):
                raise ValueError("active_strategies contains an unsupported strategy ID.")
            known = active_strategies >= 0
            one_hot = F.one_hot(
                active_strategies.clamp_min(0), num_classes=len(STRATEGY_CHOICES)
            ).to(dtype=recurrent_features.dtype)
            one_hot = one_hot * known.to(recurrent_features.dtype).unsqueeze(-1)
            directions = self.strategy_head.weight[:, :self.recurrent_hidden_size]
            conditioned = conditioned + (
                one_hot @ directions
            ) / (len(STRATEGY_CHOICES) ** 0.5)
        if active_composition_features is not None:
            if (
                not isinstance(active_composition_features, torch.Tensor)
                or active_composition_features.dtype != torch.float32
                or tuple(active_composition_features.shape) != (batch_size, 16)
                or active_composition_features.device != recurrent_features.device
                or not torch.isfinite(active_composition_features).all()
            ):
                raise ValueError(
                    "active_composition_features must be finite device-local float32 [batch, 16]."
                )
            known_composition = active_composition_features.abs().sum(dim=-1, keepdim=True) > 0
            composition_embedding = self.composition_candidate_encoder(
                active_composition_features
            )
            conditioned = conditioned + (
                composition_embedding * known_composition.to(composition_embedding.dtype)
            ) / 2.0
        if active_target_level_features is not None:
            if (
                not isinstance(active_target_level_features, torch.Tensor)
                or active_target_level_features.dtype != torch.float32
                or tuple(active_target_level_features.shape) != (batch_size, 16)
                or active_target_level_features.device != recurrent_features.device
                or not torch.isfinite(active_target_level_features).all()
            ):
                raise ValueError(
                    "active_target_level_features must be finite device-local float32 [batch, 16]."
                )
            known_target = active_target_level_features.abs().sum(dim=-1, keepdim=True) > 0
            target_embedding = self.composition_candidate_encoder(active_target_level_features)
            conditioned = conditioned + (
                target_embedding * known_target.to(target_embedding.dtype)
            ) / 2.0
        return conditioned

    def _strategy_features(self, recurrent_features, previous_strategies=None, strategy_context=None):
        if (
            not isinstance(recurrent_features, torch.Tensor)
            or recurrent_features.ndim != 2
            or recurrent_features.shape[-1] != self.recurrent_hidden_size
        ):
            raise ValueError("Strategic policy requires [agents, recurrent_hidden] features.")
        if previous_strategies is None:
            previous_strategies = torch.full(
                (recurrent_features.shape[0],), -1, dtype=torch.long,
                device=recurrent_features.device,
            )
        if (
            not isinstance(previous_strategies, torch.Tensor)
            or previous_strategies.dtype != torch.long
            or tuple(previous_strategies.shape) != (recurrent_features.shape[0],)
            or previous_strategies.device != recurrent_features.device
        ):
            raise ValueError("previous_strategies must be aligned int64 strategy IDs or -1.")
        known = previous_strategies >= 0
        previous_one_hot = F.one_hot(
            previous_strategies.clamp_min(0), num_classes=len(STRATEGY_CHOICES)
        ).to(dtype=recurrent_features.dtype)
        previous_one_hot = previous_one_hot * known.to(recurrent_features.dtype).unsqueeze(-1)
        if strategy_context is None:
            strategy_context = recurrent_features.new_zeros((recurrent_features.shape[0], 2))
        if (
            not isinstance(strategy_context, torch.Tensor)
            or tuple(strategy_context.shape) != (recurrent_features.shape[0], 2)
            or strategy_context.device != recurrent_features.device
            or not strategy_context.is_floating_point()
        ):
            raise ValueError("strategy_context must be a floating [agents, 2] age/outcome tensor.")
        # Context finiteness is checked once at the collection/replay boundary.
        # Modulate the existing recurrent latent rather than adding parameters:
        # age and recent outcomes can influence the learned strategy logits
        # without changing checkpoint or Adam tensor shapes.
        age = strategy_context[:, 0].to(dtype=recurrent_features.dtype).clamp(0.0, 2.0)
        outcome = strategy_context[:, 1].to(dtype=recurrent_features.dtype).clamp(-1.0, 1.0)
        conditioned = recurrent_features * (1.0 + age.unsqueeze(-1)) + outcome.unsqueeze(-1)
        return torch.cat([conditioned, previous_one_hot], dim=-1)

    def _sample_strategy_actions(
        self, recurrent_features, deterministic=False, strategy_mask=None,
        compute_entropy=True, previous_strategies=None, strategy_context=None,
        include_diagnostics=False,
    ):
        """Sample strategy from recurrent state, prior intent, age and recent outcome."""
        if strategy_mask is None:
            strategy_mask = torch.ones(
                (recurrent_features.shape[0], len(STRATEGY_CHOICES)),
                dtype=torch.bool, device=recurrent_features.device,
            )
        if previous_strategies is not None:
            self._validate_previous_strategies(
                previous_strategies, (recurrent_features.shape[0],), recurrent_features.device
            )
        if strategy_context is not None and not torch.isfinite(strategy_context).all():
            raise ValueError("strategy_context must contain only finite values.")
        # Keep the exact input to the strategy head available to Viewer diagnostics.
        # The optional tensors are returned only for Viewer capture; training rollouts
        # retain the previous lightweight payload and do not serialize this evidence.
        strategy_head_input = self._strategy_features(
            recurrent_features, previous_strategies, strategy_context
        )
        pre_mask_logits = self.strategy_head(strategy_head_input)
        logits = self._mask_logits(pre_mask_logits, strategy_mask)
        actions, distribution = self._sample_categorical(logits, deterministic)
        logprobs = distribution.log_prob(actions)
        result = {
            "actions": actions,
            "logprobs": logprobs,
            "entropy": distribution.entropy() if compute_entropy else torch.zeros_like(logprobs),
            "masks": strategy_mask,
            # Detached decision-time diagnostics. These are stored by Viewer/rollout,
            # not used as evaluator labels or as additional training targets.
            "logits": logits.detach(),
            "probabilities": distribution.probs.detach(),
        }
        if include_diagnostics:
            result.update({
                "pre_mask_logits": pre_mask_logits.detach(),
                "head_input": strategy_head_input.detach(),
                "recurrent_features": recurrent_features.detach(),
                "previous_strategies": (
                    previous_strategies.detach()
                    if isinstance(previous_strategies, torch.Tensor) else None
                ),
                "strategy_context": (
                    strategy_context.detach()
                    if isinstance(strategy_context, torch.Tensor) else None
                ),
            })
        return result

    def _composition_candidate_logits(
        self, recurrent_features, candidate_features, selected_strategies,
        candidate_mask=None,
    ):
        if (
            not isinstance(candidate_features, torch.Tensor)
            or candidate_features.ndim != 3
            or candidate_features.shape[0] != recurrent_features.shape[0]
            or candidate_features.shape[-1] != 16
            or candidate_features.device != recurrent_features.device
            or candidate_features.dtype != torch.float32
            or not torch.isfinite(candidate_features).all()
        ):
            raise ValueError("Composition candidate features must be finite float32 [batch, options, 16].")
        self._validate_previous_strategies(
            selected_strategies, (recurrent_features.shape[0],), recurrent_features.device
        )
        if (selected_strategies < 0).any():
            raise ValueError("Composition selection requires the PPO-selected strategic posture.")
        if candidate_mask is None:
            candidate_embeddings = self.composition_candidate_encoder(candidate_features)
            context = recurrent_features.unsqueeze(1).expand_as(candidate_embeddings)
            strategy_context = F.one_hot(
                selected_strategies, num_classes=len(STRATEGY_CHOICES)
            ).to(dtype=recurrent_features.dtype).unsqueeze(1).expand(
                -1, candidate_embeddings.shape[1], -1
            )
            return self.composition_candidate_scorer(
                torch.cat((context, candidate_embeddings, strategy_context), dim=-1)
            ).squeeze(-1)

        if (
            not isinstance(candidate_mask, torch.Tensor)
            or candidate_mask.dtype != torch.bool
            or tuple(candidate_mask.shape) != tuple(candidate_features.shape[:2])
            or candidate_mask.device != recurrent_features.device
            or not candidate_mask.any(dim=-1).all()
        ):
            raise ValueError("Composition candidate mask must be bool [batch, options] with at least one legal candidate per row.")

        # CPU profiling shows compact scoring wins until masks are nearly dense.
        # Keep the dense path at >=95% legality to avoid nonzero/gather/scatter
        # overhead when very few candidates can be skipped.
        if candidate_mask.float().mean().item() >= 0.95:
            candidate_embeddings = self.composition_candidate_encoder(candidate_features)
            context = recurrent_features.unsqueeze(1).expand_as(candidate_embeddings)
            strategy_context = F.one_hot(
                selected_strategies, num_classes=len(STRATEGY_CHOICES)
            ).to(dtype=recurrent_features.dtype).unsqueeze(1).expand(
                -1, candidate_embeddings.shape[1], -1
            )
            return self.composition_candidate_scorer(
                torch.cat((context, candidate_embeddings, strategy_context), dim=-1)
            ).squeeze(-1)

        rows, columns = candidate_mask.nonzero(as_tuple=True)
        selected_embeddings = self.composition_candidate_encoder(
            candidate_features[rows, columns]
        )
        selected_context = recurrent_features.index_select(0, rows)
        selected_strategy_context = F.one_hot(
            selected_strategies.index_select(0, rows),
            num_classes=len(STRATEGY_CHOICES),
        ).to(dtype=recurrent_features.dtype)
        selected_logits = self.composition_candidate_scorer(
            torch.cat(
                (selected_context, selected_embeddings, selected_strategy_context),
                dim=-1,
            )
        ).squeeze(-1)
        return candidate_features.new_zeros(candidate_mask.shape).index_put(
            (rows, columns), selected_logits
        )

    def _sample_composition_actions(
        self, recurrent_features, candidate_features, candidate_mask, selected_strategies,
        deterministic=False, compute_entropy=True,
    ):
        if (
            not isinstance(candidate_mask, torch.Tensor)
            or candidate_mask.dtype != torch.bool
            or tuple(candidate_mask.shape) != tuple(candidate_features.shape[:2])
            or candidate_mask.device != recurrent_features.device
            or not candidate_mask.any(dim=-1).all()
        ):
            raise ValueError("Every sampled composition decision requires at least one legal candidate.")
        logits = self._composition_candidate_logits(
            recurrent_features, candidate_features, selected_strategies,
            candidate_mask=candidate_mask,
        )
        logits = self._mask_logits(logits, candidate_mask)
        actions, distribution = self._sample_categorical(logits, deterministic)
        logprobs = distribution.log_prob(actions)
        return {
            "actions": actions,
            "logprobs": logprobs,
            "entropy": distribution.entropy() if compute_entropy else torch.zeros_like(logprobs),
            "masks": candidate_mask,
            "logits": logits.detach(),
            "probabilities": distribution.probs.detach(),
        }

    def _target_level_candidate_features(self, semantic_state):
        """Build legal target-level alternatives from the current native economy state."""
        if not isinstance(semantic_state, Mapping):
            raise TypeError("Target-level candidates require the native semantic-state mapping.")
        numeric = semantic_state.get("numeric")
        if (
            not isinstance(numeric, torch.Tensor)
            or numeric.ndim != 2
            or numeric.shape[-1] != SEMANTIC_NUMERIC_DIM
            or numeric.dtype != torch.float32
        ):
            raise ValueError("Target-level candidates require float32 semantic numeric [batch, features].")
        current_levels = torch.round(numeric[:, 6] * 10.0).to(dtype=torch.long)
        level_values = torch.arange(1, 11, dtype=torch.long, device=numeric.device)
        level_values_float = torch.arange(
            1, 11, dtype=numeric.dtype, device=numeric.device
        )
        current_levels_float = current_levels.to(dtype=numeric.dtype)
        candidate_mask = level_values.unsqueeze(0) >= current_levels.unsqueeze(-1)
        candidate_mask &= (
            (current_levels >= 1) & (current_levels <= 10)
        ).unsqueeze(-1)

        batch_size = numeric.shape[0]
        candidates = numeric.new_zeros((batch_size, 10, 16))
        candidates[:, :, 0] = level_values_float.unsqueeze(0) / 10.0
        candidates[:, :, 1] = (
            level_values_float.unsqueeze(0) - current_levels_float.unsqueeze(-1)
        ) / 10.0
        # Native planner target level is evidence, not a PPO label. Keep it as
        # one candidate feature so PPO can retain or override it contextually.
        candidates[:, :, 2] = (numeric[:, 71] * numeric[:, 70]).unsqueeze(-1)
        candidates[:, :, 3] = numeric[:, 5].unsqueeze(-1)   # current gold
        candidates[:, :, 4] = numeric[:, 0].unsqueeze(-1)   # current HP
        candidates[:, :, 5] = numeric[:, 7].unsqueeze(-1)   # current XP
        candidates[:, :, 6] = numeric[:, 8].unsqueeze(-1)   # win streak
        candidates[:, :, 7] = numeric[:, 9].unsqueeze(-1)   # loss streak
        candidates[:, :, 8] = numeric[:, 10].unsqueeze(-1)  # gold before interest
        candidates[:, :, 9] = numeric[:, 11].unsqueeze(-1)  # interest
        candidates[:, :, 10] = numeric[:, 15].unsqueeze(-1) # stage
        candidates[:, :, 11] = numeric[:, 17].unsqueeze(-1) # active composition
        candidates[:, :, 12] = numeric[:, 70].unsqueeze(-1) # planner target available
        # Project the exact native XP purchase cost to each candidate level.
        # This is a planning cost, not a legality mask: long-term target levels
        # remain selectable even when they are not immediately affordable.
        xp_prefix = numeric.new_tensor(_TARGET_LEVEL_XP_PREFIX)
        current_xp = torch.round(numeric[:, 7] * 10.0).to(dtype=torch.long)
        current_gold = torch.round(numeric[:, 5] * 200.0).to(dtype=torch.long)
        target_prefix = xp_prefix.index_select(0, level_values)
        current_prefix = xp_prefix.index_select(0, current_levels.clamp(1, 10))
        xp_needed = (
            target_prefix.unsqueeze(0)
            - current_prefix.unsqueeze(-1)
            - current_xp.unsqueeze(-1)
        ).clamp_min(0.0)
        xp_purchases = torch.ceil(xp_needed / float(_TARGET_LEVEL_XP_PER_BUY))
        projected_gold_cost = xp_purchases * float(_TARGET_LEVEL_GOLD_PER_BUY)
        candidates[:, :, 13] = projected_gold_cost / 200.0
        candidates[:, :, 14] = (
            current_gold.to(numeric.dtype).unsqueeze(-1) - projected_gold_cost
        ) / 200.0
        candidates[:, :, 15] = 2.0  # explicit target-level candidate type marker
        if not torch.isfinite(candidates).all():
            raise ValueError("Target-level candidate features contain NaN or infinity.")
        return candidates, candidate_mask

    def _sample_target_level_actions(
        self, recurrent_features, semantic_state, selected_strategies,
        deterministic=False, compute_entropy=True, active_composition_features=None,
    ):
        candidate_features, candidate_mask = self._target_level_candidate_features(
            semantic_state
        )
        if active_composition_features is not None:
            if (
                not isinstance(active_composition_features, torch.Tensor)
                or active_composition_features.dtype != torch.float32
                or tuple(active_composition_features.shape) != (recurrent_features.shape[0], 16)
                or active_composition_features.device != recurrent_features.device
                or not torch.isfinite(active_composition_features).all()
            ):
                raise ValueError("Target-level composition context must be finite float32 [batch, 16].")
            known_composition = active_composition_features.abs().sum(dim=-1, keepdim=True) > 0
            recurrent_features = recurrent_features + (
                self.composition_candidate_encoder(active_composition_features)
                * known_composition.to(recurrent_features.dtype)
            ) / 2.0
        if not candidate_mask.any(dim=-1).all():
            raise ValueError("Every target-level decision requires at least one legal level.")
        logits = self._mask_logits(
            self._composition_candidate_logits(
                recurrent_features, candidate_features, selected_strategies,
                candidate_mask=candidate_mask,
            ),
            candidate_mask,
        )
        indices, distribution = self._sample_categorical(logits, deterministic)
        return {
            "actions": indices + 1,
            "indices": indices,
            "logprobs": distribution.log_prob(indices),
            "entropy": distribution.entropy() if compute_entropy else torch.zeros_like(indices, dtype=torch.float32),
            "masks": candidate_mask,
            "logits": logits.detach(),
            "probabilities": distribution.probs.detach(),
        }

    def _active_target_level_features(self, semantic_state, active_target_levels):
        if active_target_levels is None:
            return None
        numeric = semantic_state.get("numeric") if isinstance(semantic_state, Mapping) else None
        if (
            not isinstance(numeric, torch.Tensor)
            or numeric.ndim != 2
            or not isinstance(active_target_levels, torch.Tensor)
            or active_target_levels.dtype != torch.long
            or tuple(active_target_levels.shape) != (numeric.shape[0],)
            or active_target_levels.device != numeric.device
            or bool(((active_target_levels != -1) & ((active_target_levels < 1) | (active_target_levels > 10))).any())
        ):
            raise ValueError("active_target_levels must be aligned int64 values in [-1, 10].")
        # Compute only the selected level's features. Building the full [B, 10, 16]
        # candidate tensor and gathering one row duplicated scalar features and XP
        # projection work in both inference and recurrent PPO replay.
        current_levels = torch.round(numeric[:, 6] * 10.0).to(dtype=torch.long)
        selected_levels = active_target_levels.clamp(min=1, max=10)
        selected_level_float = selected_levels.to(dtype=numeric.dtype)
        current_levels_float = current_levels.to(dtype=numeric.dtype)

        selected = numeric.new_zeros((numeric.shape[0], 16))
        selected[:, 0] = selected_level_float / 10.0
        selected[:, 1] = (selected_level_float - current_levels_float) / 10.0
        selected[:, 2] = numeric[:, 71] * numeric[:, 70]
        selected[:, 3] = numeric[:, 5]
        selected[:, 4] = numeric[:, 0]
        selected[:, 5] = numeric[:, 7]
        selected[:, 6] = numeric[:, 8]
        selected[:, 7] = numeric[:, 9]
        selected[:, 8] = numeric[:, 10]
        selected[:, 9] = numeric[:, 11]
        selected[:, 10] = numeric[:, 15]
        selected[:, 11] = numeric[:, 17]
        selected[:, 12] = numeric[:, 70]

        xp_prefix = numeric.new_tensor(_TARGET_LEVEL_XP_PREFIX)
        current_xp = torch.round(numeric[:, 7] * 10.0).to(dtype=torch.long)
        current_gold = torch.round(numeric[:, 5] * 200.0).to(dtype=torch.long)
        target_prefix = xp_prefix.index_select(0, selected_levels)
        current_prefix = xp_prefix.index_select(0, current_levels.clamp(1, 10))
        xp_needed = (
            target_prefix - current_prefix - current_xp
        ).clamp_min(0.0)
        xp_purchases = torch.ceil(xp_needed / float(_TARGET_LEVEL_XP_PER_BUY))
        projected_gold_cost = xp_purchases * float(_TARGET_LEVEL_GOLD_PER_BUY)
        selected[:, 13] = projected_gold_cost / 200.0
        selected[:, 14] = (
            current_gold.to(numeric.dtype) - projected_gold_cost
        ) / 200.0
        selected[:, 15] = 2.0

        known_target = (active_target_levels >= 1) & (
            (current_levels >= 1) & (current_levels <= 10)
        )
        selected = selected * known_target.to(selected.dtype).unsqueeze(-1)
        if not torch.isfinite(selected).all():
            raise ValueError("Active target-level features contain NaN or infinity.")
        return selected

    def get_action_and_value(
        self, obs=None, masks=None, deterministic=False, semantic_state=None, native_input=None,
        compute_entropy=True, recurrent_state=None, episode_start=None,
        return_recurrent_state=False, return_strategy_decision=False,
        previous_strategies=None, strategy_context=None, active_strategies=None,
        active_composition_features=None, active_target_levels=None,
    ):
        """Consume either explicit PPO tensors or one typed native input batch."""
        obs, masks, semantic_state = self._resolve_native_ppo_input(
            obs, masks, semantic_state, native_input
        )
        result = self._get_action_and_value_impl(
            obs, masks=masks, deterministic=deterministic, semantic_state=semantic_state,
            collect_diagnostics=False, compute_entropy=compute_entropy,
            recurrent_state=recurrent_state, episode_start=episode_start,
            return_recurrent_state=return_recurrent_state,
            return_strategy_decision=return_strategy_decision,
            previous_strategies=previous_strategies,
            strategy_context=strategy_context,
            active_strategies=active_strategies,
            active_composition_features=active_composition_features,
            active_target_levels=active_target_levels,
        )
        actions, logprob, entropy, value, _ = result[:5]
        if return_strategy_decision:
            strategy_decision = result[5]
            if return_recurrent_state:
                return actions, logprob, entropy, value, strategy_decision, result[6]
            return actions, logprob, entropy, value, strategy_decision
        return (actions, logprob, entropy, value, result[5]) if return_recurrent_state else (
            actions, logprob, entropy, value
        )

    def get_action_and_value_with_diagnostics(
        self, obs=None, masks=None, deterministic=False, semantic_state=None, native_input=None,
        recurrent_state=None, episode_start=None, return_recurrent_state=False,
        active_strategies=None,
    ):
        """Optional action diagnostics over explicit tensors or a typed native batch."""
        obs, masks, semantic_state = self._resolve_native_ppo_input(
            obs, masks, semantic_state, native_input
        )
        return self._get_action_and_value_impl(
            obs, masks=masks, deterministic=deterministic, semantic_state=semantic_state,
            collect_diagnostics=True, compute_entropy=True,
            recurrent_state=recurrent_state, episode_start=episode_start,
            return_recurrent_state=return_recurrent_state,
            active_strategies=active_strategies,
        )

    def get_action_and_value_with_entropy_diagnostics(
        self, obs=None, masks=None, deterministic=False, semantic_state=None, native_input=None,
        recurrent_state=None, episode_start=None, return_recurrent_state=False,
        active_strategies=None,
    ):
        """Entropy diagnostics over explicit tensors or a typed native batch."""
        obs, masks, semantic_state = self._resolve_native_ppo_input(
            obs, masks, semantic_state, native_input
        )
        return self._get_action_and_value_impl(
            obs, masks=masks, deterministic=deterministic, semantic_state=semantic_state,
            collect_entropy_diagnostics=True, compute_entropy=False,
            recurrent_state=recurrent_state, episode_start=episode_start,
            return_recurrent_state=return_recurrent_state,
            active_strategies=active_strategies,
        )

    @staticmethod
    def _validate_semantic_state_finite(semantic_state, obs):
        """Check floating semantic inputs once at the policy call boundary."""
        if not isinstance(obs, torch.Tensor) or obs.ndim != 2 or obs.shape[-1] != 1:
            raise ValueError("Native PPO observations must be a [batch, 1] neutral carrier.")
        if (
            not isinstance(semantic_state, Mapping)
            or semantic_state.get("contract_id") != SEMANTIC_STATE_CONTRACT_ID
        ):
            raise ValueError("TFTPolicy requires the native semantic-state v9 contract.")
        numeric = semantic_state.get("numeric")
        if not isinstance(numeric, torch.Tensor) or tuple(numeric.shape) != (obs.shape[0], SEMANTIC_NUMERIC_DIM):
            raise ValueError("semantic numeric input is missing or misaligned")
        if numeric.dtype != torch.float32 or numeric.device != obs.device:
            raise TypeError("semantic numeric input must be float32 on the observation device")
        if not numeric.is_contiguous():
            raise ValueError("semantic numeric input must be contiguous")
        if not torch.isfinite(numeric).all():
            raise ValueError("semantic numeric input contains NaN or infinity")
        items = semantic_state.get("items")
        if not isinstance(items, Mapping):
            raise ValueError("native semantic item state is missing")
        numeric_storage = numeric.untyped_storage().data_ptr()
        numeric_start = numeric.storage_offset()
        numeric_end = numeric_start + numeric.numel()
        for name, value in items.items():
            if not isinstance(value, torch.Tensor) or not value.is_floating_point():
                continue
            # NativePPOInputBatch creates float32 item blocks as views wholly
            # contained in this immutable v9 numeric carrier. Only those exact
            # aliases inherit its finiteness guarantee; another view into the
            # same underlying allocation must still be validated independently.
            if (
                value.dtype == numeric.dtype
                and value.untyped_storage().data_ptr() == numeric_storage
            ):
                if value.numel() == 0:
                    continue
                value_start = value.storage_offset()
                value_end = value_start + sum(
                    (size - 1) * stride
                    for size, stride in zip(value.shape, value.stride())
                )
                if numeric_start <= value_start and value_end < numeric_end:
                    continue
            if not torch.isfinite(value).all():
                raise ValueError(f"native semantic item field {name} contains NaN or infinity")

    def _get_action_and_value_impl(
        self, obs, masks=None, deterministic=False, semantic_state=None, collect_diagnostics=False,
        collect_entropy_diagnostics=False, compute_entropy=True,
        recurrent_state=None, episode_start=None, return_recurrent_state=False,
        return_strategy_decision=False, previous_strategies=None, strategy_context=None,
        recurrent_features=None, semantic_state_finite_validated=False,
        active_strategies=None, semantic_entities=None, active_composition_features=None,
        active_target_levels=None,
    ):
        masks = self._validate_mask_bundle(obs, masks)
        if not semantic_state_finite_validated:
            self._validate_semantic_state_finite(semantic_state, obs)
        if semantic_entities is None:
            semantic_entities = self._semantic_entity_features(semantic_state, obs)
        device = obs.device
        batch_size = obs.shape[0]
        player_diagnostics = [[] for _ in range(batch_size)] if collect_diagnostics else None
        entropy_totals = {} if collect_entropy_diagnostics else None
        bench_candidate_features, shop_candidate_features = self._candidate_features(
            obs, semantic_state, semantic_entities=semantic_entities
        )
        (
            item_component_features, item_inventory_features, item_recipe_features,
            item_target_features, item_inventory_target_fit, item_recipe_target_fit,
            item_anvil_options, item_anvil_pending, item_anvil_kind_features,
        ) = self._item_state_features(
            obs, semantic_state, semantic_entities=semantic_entities
        )

        def record_distribution(name, logits, chosen, row_mask, applied_mask=None, pre_mask_logits=None):
            if not collect_diagnostics and not collect_entropy_diagnostics:
                return
            probabilities = torch.softmax(logits, dim=-1).detach()
            entropy_nats = -(
                probabilities * probabilities.clamp_min(
                    torch.finfo(probabilities.dtype).tiny
                ).log()
            ).sum(dim=-1)
            if applied_mask is not None:
                valid_counts = applied_mask.to(
                    device=probabilities.device, dtype=torch.bool
                ).sum(dim=-1).clamp_min(1)
            else:
                valid_counts = torch.full(
                    (probabilities.shape[0],), probabilities.shape[-1],
                    device=probabilities.device, dtype=torch.long,
                )
            max_entropy = valid_counts.to(probabilities.dtype).log()
            normalized_entropy = torch.where(
                max_entropy > 0,
                entropy_nats / max_entropy.clamp_min(torch.finfo(probabilities.dtype).tiny),
                torch.zeros_like(entropy_nats),
            )

            if collect_entropy_diagnostics:
                # Keep aggregation on-device and per action head. The Trainer
                # consumes only means, so no row IDs, nested lists or records
                # need to be materialized in Python.
                current = entropy_totals.get(name)
                entropy_totals[name] = (
                    entropy_nats.sum() if current is None else current[0] + entropy_nats.sum(),
                    normalized_entropy.sum() if current is None else current[1] + normalized_entropy.sum(),
                    entropy_nats.numel() if current is None else current[2] + entropy_nats.numel(),
                )

            if not collect_diagnostics:
                return

            row_indices = (
                torch.arange(batch_size, device=device)
                if row_mask is None else torch.where(row_mask)[0]
            )
            row_ids = row_indices.detach().long().tolist()
            entropy_values = entropy_nats.tolist()
            normalized_entropy_values = normalized_entropy.tolist()
            selected_values = chosen.detach().long().tolist()
            mask_values = (
                applied_mask.detach().bool().tolist()
                if applied_mask is not None else None
            )
            top_count = min(3, probabilities.shape[-1])
            top_probs, top_indices = probabilities.topk(top_count, dim=-1)
            top_probs = top_probs.tolist()
            top_indices = top_indices.tolist()
            all_probs = probabilities.tolist()
            all_logits = logits.detach().tolist()
            all_pre_mask_logits = (
                pre_mask_logits.detach().tolist()
                if pre_mask_logits is not None else None
            )

            for row, player_id in enumerate(row_ids):
                item = {
                    "head": name,
                    "logits": all_logits[row],
                    "pre_mask_logits": (
                        all_pre_mask_logits[row]
                        if all_pre_mask_logits is not None else None
                    ),
                    "entropy_nats": float(entropy_values[row]),
                    "entropy_normalized": float(normalized_entropy_values[row]),
                    "mask": mask_values[row] if mask_values is not None else None,
                    "probabilities": all_probs[row],
                    "selected": int(selected_values[row]),
                    "selected_probability": float(all_probs[row][selected_values[row]]),
                    "top_choices": [
                        {"index": int(index), "probability": float(probability)}
                        for index, probability in zip(top_indices[row], top_probs[row])
                    ],
                }
                player_diagnostics[player_id].append(item)

        if recurrent_features is None:
            encoded_features = self.encode(
                obs, semantic_state=semantic_state, semantic_entities=semantic_entities
            )
            if recurrent_state is None:
                recurrent_state = encoded_features.new_zeros(
                    (batch_size, self.recurrent_hidden_size)
                )
            if tuple(recurrent_state.shape) != (batch_size, self.recurrent_hidden_size):
                raise ValueError("PPO recurrent state has an incompatible shape")
            if episode_start is not None:
                episode_start = torch.as_tensor(
                    episode_start, dtype=torch.bool, device=obs.device
                ).reshape(batch_size)
                recurrent_state = recurrent_state * (~episode_start).to(encoded_features.dtype).unsqueeze(-1)
            recurrent_state_out = self.recurrent_cell(encoded_features, recurrent_state)
        else:
            if (
                not isinstance(recurrent_features, torch.Tensor)
                or tuple(recurrent_features.shape) != (batch_size, self.recurrent_hidden_size)
                or recurrent_features.dtype != torch.float32
                or recurrent_features.device != obs.device
            ):
                raise ValueError("Precomputed recurrent_features must be device-local float32 [batch, hidden].")
            recurrent_state_out = recurrent_features
        features = recurrent_state_out
        active_target_level_features = self._active_target_level_features(
            semantic_state, active_target_levels
        )
        action_features = self._condition_action_features(
            features,
            active_strategies if active_strategies is not None else previous_strategies,
            active_composition_features,
            active_target_level_features,
        )

        # --- Action type ---
        type_logits = self.type_head(action_features)
        type_logits, shop_opportunity_logits = self._add_shop_opportunity_to_buy_logit(
            type_logits, action_features, shop_candidate_features, masks
        )
        pre_mask_type_logits = type_logits if collect_diagnostics else None
        if masks is not None:
            type_logits = self._mask_logits(type_logits, masks["type_mask"])
        else:
            # Without the native legality snapshot, do not sample item commands
            # that cannot be resolved/validated by the runtime.
            type_logits = type_logits.clone()
            type_logits[:, 7:] = torch.finfo(type_logits.dtype).min
        action_type, type_dist = self._sample_categorical(type_logits, deterministic)
        
        type_logprob = type_dist.log_prob(action_type)
        type_entropy = type_dist.entropy() if compute_entropy else torch.zeros_like(type_logprob)
        record_distribution(
            "type", type_logits, action_type,
            None,
            masks.get("type_mask") if masks is not None else None,
            pre_mask_logits=pre_mask_type_logits,
        )

        total_logprob = type_logprob.clone()
        total_entropy = type_entropy.clone()

        # --- Conditioning ---
        type_onehot = F.one_hot(action_type, num_classes=self.num_action_types).float()
        conditioned = torch.cat([action_features, type_onehot], dim=-1)

        # Default tensors
        shop_slot = torch.zeros(batch_size, dtype=torch.long, device=device)
        bench_slot = torch.zeros(batch_size, dtype=torch.long, device=device)
        board_target = torch.zeros(batch_size, dtype=torch.long, device=device)
        board_source = torch.zeros(batch_size, dtype=torch.long, device=device)
        board_move_target = torch.zeros(batch_size, dtype=torch.long, device=device)

        # --- BUY ---
        buy_mask = action_type == 0
        if buy_mask.any():
            logits = (
                shop_opportunity_logits[buy_mask]
                if shop_opportunity_logits is not None
                else self._candidate_logits(
                    self.shop_head, conditioned[buy_mask], shop_candidate_features[buy_mask]
                )
            )
            if masks is not None:
                logits = self._mask_logits(logits, masks["shop_mask"][buy_mask])
            sampled, dist = self._sample_categorical(logits, deterministic)
            shop_slot[buy_mask] = sampled
            total_logprob[buy_mask] += dist.log_prob(sampled)
            if compute_entropy:
                total_entropy[buy_mask] += dist.entropy()
            record_distribution(
                "shop_slot", logits, sampled, buy_mask,
                masks["shop_mask"][buy_mask] if masks is not None else None,
            )

        # --- MOVE BENCH ---
        move_bench_mask = action_type == 3
        if move_bench_mask.any():
            # Bench source
            logits = self.bench_head(conditioned[move_bench_mask])

            if masks is not None:
                # Máscara específica para mover unidades do banco.
                # bench_source_mask continua disponível para SELL.
                source_mask = self._require_mask(
                    masks, "bench_move_source_mask"
                )
                logits = self._mask_logits(
                    logits,
                    source_mask[move_bench_mask]
                )

            sampled, dist = self._sample_categorical(logits, deterministic)
            bench_slot[move_bench_mask] = sampled
            total_logprob[move_bench_mask] += dist.log_prob(sampled)
            if compute_entropy:
                total_entropy[move_bench_mask] += dist.entropy()
            record_distribution(
                "bench_slot", logits, sampled, move_bench_mask,
                self._require_mask(masks, "bench_move_source_mask")[move_bench_mask]
                if masks is not None else None,
            )

            # Board target condicionado ao slot selecionado no banco
            logits = self._bench_to_board_logits(
                conditioned[move_bench_mask],
                sampled,
                bench_candidate_features[move_bench_mask],
            )

            if masks is not None:
                batch_indices = torch.where(move_bench_mask)[0]

                target_mask = self._require_mask(
                    masks, "bench_to_board_target_masks"
                )[
                    batch_indices,
                    sampled,
                    :
                ]

                logits = self._mask_logits(logits, target_mask)

            sampled_target, dist = self._sample_categorical(logits, deterministic)
            board_target[move_bench_mask] = sampled_target
            total_logprob[move_bench_mask] += dist.log_prob(sampled_target)
            if compute_entropy:
                total_entropy[move_bench_mask] += dist.entropy()
            record_distribution(
                "board_target", logits, sampled_target, move_bench_mask,
                target_mask if masks is not None else None,
            )

        # --- MOVE BOARD ---
        move_board_mask = action_type == 4
        if move_board_mask.any():
            # Source
            logits = self.board_source_head(conditioned[move_board_mask])
            if masks is not None:
                logits = self._mask_logits(
                    logits,
                    masks["board_source_mask"][move_board_mask]
                )

            sampled_source, src_dist = self._sample_categorical(logits, deterministic)
            board_source[move_board_mask] = sampled_source
            total_logprob[move_board_mask] += src_dist.log_prob(sampled_source)
            if compute_entropy:
                total_entropy[move_board_mask] += src_dist.entropy()
            record_distribution(
                "board_source", logits, sampled_source, move_board_mask,
                masks["board_source_mask"][move_board_mask] if masks is not None else None,
            )

            # Target condicionado à origem selecionada
            source_onehot = F.one_hot(
                sampled_source,
                num_classes=self.action_dims[4]
            ).float()

            target_input = torch.cat(
                [conditioned[move_board_mask], source_onehot],
                dim=-1
            )
            target_logits = self.board_move_target_head(target_input)

            if masks is not None:
                full_move_masks = masks["board_move_target_masks"]
                batch_indices = torch.where(move_board_mask)[0]
                target_mask = full_move_masks[
                    batch_indices,
                    sampled_source,
                    :
                ]
                target_logits = self._mask_logits(target_logits, target_mask)

            target_sampled, target_dist = self._sample_categorical(
                target_logits,
                deterministic
            )
            board_move_target[move_board_mask] = target_sampled
            total_logprob[move_board_mask] += target_dist.log_prob(target_sampled)
            if compute_entropy:
                total_entropy[move_board_mask] += target_dist.entropy()
            record_distribution(
                "board_move_target", target_logits, target_sampled,
                move_board_mask,
                target_mask if masks is not None else None,
            )

        # --- EQUIP FROM INVENTORY ---
        equip_item_mask = action_type == 7
        if equip_item_mask.any():
            conditioned_item = conditioned[equip_item_mask]
            logits = self._item_inventory_logits(
                conditioned_item, item_inventory_features[equip_item_mask],
                item_inventory_target_fit[equip_item_mask], item_anvil_options[equip_item_mask],
                item_anvil_pending[equip_item_mask], item_anvil_kind_features[equip_item_mask],
            )
            inventory_mask = masks["item_inventory_mask"][equip_item_mask] if masks is not None else None
            if inventory_mask is not None:
                logits = self._mask_logits(logits, inventory_mask)
            item_index, dist = self._sample_categorical(logits, deterministic)
            shop_slot[equip_item_mask] = item_index
            total_logprob[equip_item_mask] += dist.log_prob(item_index)
            if compute_entropy:
                total_entropy[equip_item_mask] += dist.entropy()
            record_distribution("item_inventory", logits, item_index, equip_item_mask, inventory_mask)

            item_context = F.one_hot(item_index, num_classes=9).to(dtype=conditioned.dtype)
            item_context = F.pad(item_context, (0, 1))
            target_context = torch.cat([item_context, torch.zeros_like(item_context)], dim=-1)
            selected_item_features = item_inventory_features[equip_item_mask].gather(
                1, item_index.view(-1, 1, 1).expand(-1, 1, self.item_semantic_feature_dim)
            ).squeeze(1)
            selected_item_fit = item_inventory_target_fit[equip_item_mask].gather(
                1, item_index.view(-1, 1, 1).expand(-1, 1, 37)
            ).squeeze(1)
            target_logits = self._item_target_logits(
                conditioned_item, target_context, selected_item_features,
                item_target_features[equip_item_mask], selected_item_fit,
                item_anvil_pending[equip_item_mask],
            )
            target_mask = masks["item_target_mask"][equip_item_mask] if masks is not None else None
            if target_mask is not None:
                target_logits = self._mask_logits(target_logits, target_mask)
            target_index, target_dist = self._sample_categorical(target_logits, deterministic)
            bench_slot[equip_item_mask] = target_index
            total_logprob[equip_item_mask] += target_dist.log_prob(target_index)
            if compute_entropy:
                total_entropy[equip_item_mask] += target_dist.entropy()
            record_distribution("item_target", target_logits, target_index, equip_item_mask, target_mask)

        # --- CRAFT AND EQUIP ---
        craft_item_mask = action_type == 8
        if craft_item_mask.any():
            conditioned_item = conditioned[craft_item_mask]
            first_logits = self._item_component_logits(
                conditioned_item, item_component_features[craft_item_mask], None
            )
            first_mask = masks["item_component_first_mask"][craft_item_mask] if masks is not None else None
            if first_mask is not None:
                first_logits = self._mask_logits(first_logits, first_mask)
            first_index, first_dist = self._sample_categorical(first_logits, deterministic)
            shop_slot[craft_item_mask] = first_index
            total_logprob[craft_item_mask] += first_dist.log_prob(first_index)
            if compute_entropy:
                total_entropy[craft_item_mask] += first_dist.entropy()
            record_distribution("item_component_first", first_logits, first_index, craft_item_mask, first_mask)

            first_onehot = F.one_hot(first_index, num_classes=10).to(dtype=conditioned.dtype)
            second_logits = self._item_component_logits(
                conditioned_item, item_component_features[craft_item_mask], first_onehot
            )
            pair_masks = masks["item_component_pair_masks"][craft_item_mask] if masks is not None else None
            second_mask = pair_masks[torch.arange(first_index.shape[0], device=device), first_index] if pair_masks is not None else None
            if second_mask is not None:
                second_logits = self._mask_logits(second_logits, second_mask)
            second_index, second_dist = self._sample_categorical(second_logits, deterministic)
            bench_slot[craft_item_mask] = second_index
            total_logprob[craft_item_mask] += second_dist.log_prob(second_index)
            if compute_entropy:
                total_entropy[craft_item_mask] += second_dist.entropy()
            record_distribution("item_component_second", second_logits, second_index, craft_item_mask, second_mask)

            second_onehot = F.one_hot(second_index, num_classes=10).to(dtype=conditioned.dtype)
            target_context = torch.cat([first_onehot, second_onehot], dim=-1)
            recipe_index = first_index * 10 + second_index
            selected_recipe_features = item_recipe_features[craft_item_mask].gather(
                1, recipe_index.view(-1, 1, 1).expand(-1, 1, self.item_semantic_feature_dim)
            ).squeeze(1)
            selected_recipe_fit = item_recipe_target_fit[craft_item_mask].gather(
                1, recipe_index.view(-1, 1, 1).expand(-1, 1, 37)
            ).squeeze(1)
            target_logits = self._item_target_logits(
                conditioned_item, target_context, selected_recipe_features,
                item_target_features[craft_item_mask], selected_recipe_fit,
                item_anvil_pending[craft_item_mask],
            )
            target_mask = masks["item_target_mask"][craft_item_mask] if masks is not None else None
            if target_mask is not None:
                target_logits = self._mask_logits(target_logits, target_mask)
            target_index, target_dist = self._sample_categorical(target_logits, deterministic)
            board_target[craft_item_mask] = target_index
            total_logprob[craft_item_mask] += target_dist.log_prob(target_index)
            if compute_entropy:
                total_entropy[craft_item_mask] += target_dist.entropy()
            record_distribution("item_target", target_logits, target_index, craft_item_mask, target_mask)

        # --- SELL ---
        sell_mask = action_type == 5
        if sell_mask.any():
            logits = self._candidate_logits(
                self.sell_head, conditioned[sell_mask], bench_candidate_features[sell_mask]
            )
            if masks is not None:
                # Venda continua usando a máscara original do banco.
                logits = self._mask_logits(
                    logits,
                    masks["bench_source_mask"][sell_mask]
                )

            sampled, dist = self._sample_categorical(logits, deterministic)
            bench_slot[sell_mask] = sampled
            total_logprob[sell_mask] += dist.log_prob(sampled)
            if compute_entropy:
                total_entropy[sell_mask] += dist.entropy()
            record_distribution(
                "bench_slot", logits, sampled, sell_mask,
                masks["bench_source_mask"][sell_mask] if masks is not None else None,
            )

        actions = torch.stack([
            action_type, shop_slot, bench_slot, board_target, board_source, board_move_target
        ], dim=-1)

        value = self._critic_value(action_features, masks)

        if collect_diagnostics:
            result = (actions, total_logprob, total_entropy, value, player_diagnostics)
        elif collect_entropy_diagnostics:
            result = (actions, total_logprob, total_entropy, value, entropy_totals)
        else:
            result = (actions, total_logprob, total_entropy, value, None)

        if return_strategy_decision:
            strategy_payload = self._sample_strategy_actions(
                features, deterministic=deterministic, compute_entropy=True,
                previous_strategies=previous_strategies,
                strategy_context=strategy_context,
            )
            result = (*result, strategy_payload)

        if return_recurrent_state:
            return (*result, recurrent_state_out)
        return result

    def evaluate_strategy_actions(
        self, obs, strategy_actions, strategy_masks, *, decision_valid,
        previous_strategies, composition_plan_versions, target_levels,
        composition_plan_identities, semantic_state, recurrent_state, episode_start,
        recurrent_features=None, strategy_context=None,
        composition_actions=None, composition_decision_valid=None,
        target_level_actions=None, target_level_decision_valid=None, target_level_masks=None,
        active_composition_features=None,
    ):
        """Re-evaluate strategy, composition and target-level choices on the recurrent PPO timeline."""
        if not isinstance(decision_valid, torch.Tensor) or decision_valid.dtype != torch.bool:
            raise TypeError("decision_valid must be a bool tensor")
        expected_shape = tuple(decision_valid.shape)
        self._validate_previous_strategies(
            previous_strategies, expected_shape, obs.device
        )
        if strategy_context is None:
            strategy_context = obs.new_zeros((*expected_shape, 2))
        if (
            not isinstance(strategy_context, torch.Tensor)
            or tuple(strategy_context.shape) != (*expected_shape, 2)
            or strategy_context.device != obs.device
            or not strategy_context.is_floating_point()
            or not torch.isfinite(strategy_context).all()
        ):
            raise ValueError("strategy_context must be finite floating [..., agents, 2] context.")
        if (
            not isinstance(strategy_actions, torch.Tensor)
            or strategy_actions.dtype != torch.long
            or tuple(strategy_actions.shape) != expected_shape
            or not isinstance(strategy_masks, torch.Tensor)
            or strategy_masks.dtype != torch.bool
            or tuple(strategy_masks.shape) != (*expected_shape, len(STRATEGY_CHOICES))
        ):
            raise ValueError("Strategic actions/masks are not aligned with the decision timeline.")

        if obs.ndim == 3:
            time_steps, agents = obs.shape[:2]
            if tuple(decision_valid.shape) != (time_steps, agents):
                raise ValueError("Strategic decision mask is not aligned with [time, agents].")
            if recurrent_state is None or tuple(recurrent_state.shape) != (
                agents, self.recurrent_hidden_size
            ):
                raise ValueError("Strategic sequence replay requires one initial hidden state per agent.")
            if episode_start is None or tuple(episode_start.shape) != (time_steps, agents):
                raise ValueError("Strategic sequence replay requires [time, agents] episode_start.")
            if recurrent_features is not None:
                if tuple(recurrent_features.shape) != (
                    time_steps, agents, self.recurrent_hidden_size
                ):
                    raise ValueError("Cached recurrent strategy features are misaligned.")
                strategy_features = recurrent_features
            else:
                flat_obs = obs.reshape(time_steps * agents, obs.shape[-1])
                flat_semantic = {
                    "contract_id": semantic_state["contract_id"],
                    "numeric": semantic_state["numeric"].reshape(
                        time_steps * agents, *semantic_state["numeric"].shape[2:]
                    ),
                    "champion_ids": semantic_state["champion_ids"].reshape(
                        time_steps * agents, *semantic_state["champion_ids"].shape[2:]
                    ),
                    "items": {
                        name: value.reshape(time_steps * agents, *value.shape[2:])
                        for name, value in semantic_state["items"].items()
                        if isinstance(value, torch.Tensor) and value.ndim >= 2
                    },
                }
                self._validate_semantic_state_finite(flat_semantic, flat_obs)
                encoded = self.encode(flat_obs, semantic_state=flat_semantic).reshape(
                    time_steps, agents, -1
                )
                strategy_features = self._run_recurrent_sequence(
                    encoded, recurrent_state, episode_start
                )
        elif obs.ndim == 2:
            if tuple(decision_valid.shape) != (obs.shape[0],):
                raise ValueError("Strategic decision mask is not aligned with the batch.")
            if recurrent_features is not None:
                if tuple(recurrent_features.shape) != (obs.shape[0], self.recurrent_hidden_size):
                    raise ValueError("Cached recurrent strategy features are misaligned.")
                strategy_features = recurrent_features
            else:
                self._validate_semantic_state_finite(semantic_state, obs)
                encoded = self.encode(obs, semantic_state=semantic_state)
                if recurrent_state is None:
                    recurrent_state = encoded.new_zeros((obs.shape[0], self.recurrent_hidden_size))
                if tuple(recurrent_state.shape) != (obs.shape[0], self.recurrent_hidden_size):
                    raise ValueError("Strategic recurrent state has an incompatible shape.")
                if episode_start is not None:
                    recurrent_state = recurrent_state * (
                        ~episode_start.to(dtype=torch.bool, device=obs.device)
                    ).to(encoded.dtype).unsqueeze(-1)
                strategy_features = self.recurrent_cell(encoded, recurrent_state)
        else:
            raise ValueError("Strategic PPO expects [agents, features] or [time, agents, features].")

        # Keep the GRU timeline intact for BPTT, but execute the strategic head
        # only for actual boundary rows. Ordinary action rows never query it.
        logprobs = strategy_features.new_zeros(expected_shape)
        entropy = strategy_features.new_zeros(expected_shape)
        if bool(decision_valid.any()):
            selected_features = strategy_features[decision_valid]
            selected_previous = previous_strategies[decision_valid]
            selected_context = strategy_context[decision_valid]
            selected_masks = strategy_masks[decision_valid]
            selected_actions = strategy_actions[decision_valid]
            if ((selected_actions < 0) | (selected_actions >= len(STRATEGY_CHOICES))).any():
                raise ValueError("A valid strategic row contains an unsupported strategy index.")
            if not selected_masks.gather(1, selected_actions.unsqueeze(-1)).all():
                raise ValueError("A sampled strategic action is blocked by its stored mask.")
            selected_logits = self.strategy_head(self._strategy_features(
                selected_features, selected_previous, selected_context
            ))
            selected_logits = self._mask_logits(selected_logits, selected_masks)
            distribution = Categorical(logits=selected_logits)
            logprobs[decision_valid] = distribution.log_prob(selected_actions)
            entropy[decision_valid] = distribution.entropy()

        if composition_decision_valid is not None:
            if (
                not isinstance(composition_decision_valid, torch.Tensor)
                or composition_decision_valid.dtype != torch.bool
                or tuple(composition_decision_valid.shape) != expected_shape
                or composition_decision_valid.device != obs.device
                or bool((composition_decision_valid & ~decision_valid).any())
            ):
                raise ValueError("Composition decision mask must be a subset of strategy decision rows.")
            if not isinstance(composition_actions, torch.Tensor) or (
                composition_actions.dtype != torch.long
                or tuple(composition_actions.shape) != expected_shape
                or composition_actions.device != obs.device
            ):
                raise ValueError("Composition actions are not aligned with the strategic timeline.")
            candidate_features = semantic_state.get("composition_candidate_features")
            candidate_mask = semantic_state.get("composition_candidate_mask")
            expected_features_shape = (*expected_shape, 32, 16)
            expected_mask_shape = (*expected_shape, 32)
            if (
                not isinstance(candidate_features, torch.Tensor)
                or tuple(candidate_features.shape) != expected_features_shape
                or candidate_features.device != obs.device
                or not isinstance(candidate_mask, torch.Tensor)
                or candidate_mask.dtype != torch.bool
                or tuple(candidate_mask.shape) != expected_mask_shape
                or candidate_mask.device != obs.device
            ):
                raise ValueError("Composition candidate tensors are not aligned with the PPO timeline.")
            if bool(composition_decision_valid.any()):
                selected_actions = composition_actions[composition_decision_valid]
                selected_masks = candidate_mask[composition_decision_valid]
                selected_features = candidate_features[composition_decision_valid]
                if (
                    (selected_actions < 0).any()
                    or (selected_actions >= selected_masks.shape[-1]).any()
                    or not selected_masks.gather(1, selected_actions.unsqueeze(-1)).all()
                ):
                    raise ValueError("A sampled composition action is blocked by its stored candidate mask.")
                selected_recurrent = strategy_features[composition_decision_valid]
                selected_logits = self._mask_logits(
                    self._composition_candidate_logits(
                        selected_recurrent, selected_features,
                        strategy_actions[composition_decision_valid],
                        candidate_mask=selected_masks,
                    ),
                    selected_masks,
                )
                distribution = Categorical(logits=selected_logits)
                logprobs[composition_decision_valid] += distribution.log_prob(selected_actions)
                entropy[composition_decision_valid] += distribution.entropy()

        if target_level_decision_valid is not None:
            if (
                not isinstance(target_level_decision_valid, torch.Tensor)
                or target_level_decision_valid.dtype != torch.bool
                or tuple(target_level_decision_valid.shape) != expected_shape
                or target_level_decision_valid.device != obs.device
                or bool((target_level_decision_valid & ~decision_valid).any())
            ):
                raise ValueError("Target-level decisions must be a subset of strategic decision rows.")
            if (
                not isinstance(target_level_actions, torch.Tensor)
                or target_level_actions.dtype != torch.long
                or tuple(target_level_actions.shape) != expected_shape
                or target_level_actions.device != obs.device
            ):
                raise ValueError("Target-level actions are not aligned with the strategic timeline.")
            if bool(target_level_decision_valid.any()):
                numeric = semantic_state.get("numeric")
                if obs.ndim == 3:
                    flat_numeric = numeric.reshape(time_steps * agents, -1)
                    candidate_features, candidate_mask = self._target_level_candidate_features(
                        {"numeric": flat_numeric}
                    )
                    candidate_features = candidate_features.reshape(time_steps, agents, 10, 16)
                    candidate_mask = candidate_mask.reshape(time_steps, agents, 10)
                else:
                    candidate_features, candidate_mask = self._target_level_candidate_features(
                        semantic_state
                    )
                if (
                    not isinstance(target_level_masks, torch.Tensor)
                    or target_level_masks.dtype != torch.bool
                    or tuple(target_level_masks.shape) != (*expected_shape, 10)
                    or target_level_masks.device != obs.device
                ):
                    raise ValueError("Stored target-level masks are not aligned with the decision timeline.")
                selected_actions = target_level_actions[target_level_decision_valid]
                selected_indices = selected_actions - 1
                selected_masks = target_level_masks[target_level_decision_valid]
                expected_masks = candidate_mask[target_level_decision_valid]
                if not torch.equal(selected_masks, expected_masks):
                    raise ValueError("Stored target-level masks disagree with native current-level evidence.")
                selected_features = candidate_features[target_level_decision_valid]
                if (
                    ((selected_actions < 1) | (selected_actions > 10)).any()
                    or not selected_masks.gather(1, selected_indices.clamp(0, 9).unsqueeze(-1)).all()
                ):
                    raise ValueError("A sampled target level is blocked by the native current-level mask.")
                selected_recurrent = strategy_features[target_level_decision_valid]
                selected_strategies = strategy_actions[target_level_decision_valid]
                if active_composition_features is not None:
                    if (
                        not isinstance(active_composition_features, torch.Tensor)
                        or active_composition_features.dtype != torch.float32
                        or tuple(active_composition_features.shape) != (*expected_shape, 16)
                        or active_composition_features.device != obs.device
                        or not torch.isfinite(active_composition_features).all()
                    ):
                        raise ValueError("Replay composition context must be finite float32 [..., agents, 16].")
                    selected_composition = active_composition_features[target_level_decision_valid]
                    known_composition = selected_composition.abs().sum(dim=-1, keepdim=True) > 0
                    selected_recurrent = selected_recurrent + (
                        self.composition_candidate_encoder(selected_composition)
                        * known_composition.to(selected_recurrent.dtype)
                    ) / 2.0
                selected_logits = self._mask_logits(
                    self._composition_candidate_logits(
                        selected_recurrent, selected_features, selected_strategies,
                        candidate_mask=selected_masks,
                    ),
                    selected_masks,
                )
                distribution = Categorical(logits=selected_logits)
                logprobs[target_level_decision_valid] += distribution.log_prob(selected_indices)
                entropy[target_level_decision_valid] += distribution.entropy()

        return {
            "logprobs": logprobs,
            "entropy": entropy,
            "values": None,
        }

    def evaluate_actions(
        self, obs, actions, masks, semantic_state=None, validate_semantic_finite=True,
        compute_entropy=True, recurrent_state=None, episode_start=None,
        return_recurrent_state=False, return_recurrent_features=False,
        active_strategies=None, active_composition_features=None, active_target_levels=None,
    ):
        # Encode the independent semantic/spatial path for the full sequence
        # in one batch. Replay the GRU and action heads in order to preserve BPTT.
        if obs.ndim == 3:
            time_steps, agents = obs.shape[:2]
            if recurrent_state is None or tuple(recurrent_state.shape) != (
                agents, self.recurrent_hidden_size
            ):
                raise ValueError("Sequence replay requires one initial hidden state per agent")
            if episode_start is None or tuple(episode_start.shape) != (time_steps, agents):
                raise ValueError("Sequence replay requires a [time, agents] episode-start mask")
            if not isinstance(semantic_state, Mapping):
                raise TypeError("Sequence replay requires the native semantic-state mapping")

            flat_obs = obs.reshape(time_steps * agents, obs.shape[-1])
            if (
                not isinstance(actions, torch.Tensor)
                or tuple(actions.shape) != (time_steps, agents, 6)
                or actions.dtype != torch.long
                or actions.device != obs.device
            ):
                raise ValueError(
                    "Sequence replay actions must be a [time, agents, 6] int64 tensor "
                    "on the observation device."
                )
            flat_actions = actions.reshape(time_steps * agents, 6)
            # Unbind the action record once for the full sequence. Each timestep
            # consumes views from these columns instead of repeating unbind in the
            # autoregressive replay helper.
            action_columns_sequence = tuple(
                column.unbind(dim=0) for column in actions.unbind(dim=2)
            )
            if active_strategies is not None and (
                not isinstance(active_strategies, torch.Tensor)
                or active_strategies.dtype != torch.long
                or tuple(active_strategies.shape) != (time_steps, agents)
                or active_strategies.device != obs.device
            ):
                raise ValueError("Sequence active_strategies must be device-local int64 [time, agents].")
            if active_target_levels is not None and (
                not isinstance(active_target_levels, torch.Tensor)
                or active_target_levels.dtype != torch.long
                or tuple(active_target_levels.shape) != (time_steps, agents)
                or active_target_levels.device != obs.device
                or bool(((active_target_levels != -1) & ((active_target_levels < 1) | (active_target_levels > 10))).any())
            ):
                raise ValueError("Sequence active_target_levels must be aligned int64 [time, agents] in [-1, 10].")
            if active_composition_features is not None and (
                not isinstance(active_composition_features, torch.Tensor)
                or active_composition_features.dtype != torch.float32
                or tuple(active_composition_features.shape) != (time_steps, agents, 16)
                or active_composition_features.device != obs.device
                or not torch.isfinite(active_composition_features).all()
            ):
                raise ValueError(
                    "Sequence active_composition_features must be finite float32 [time, agents, 16]."
                )
            if not isinstance(masks, Mapping):
                self._validate_mask_bundle(flat_obs, masks)
            expected_mask_keys = set(MASK_SHAPES)
            if set(masks) != expected_mask_keys:
                self._validate_mask_bundle(flat_obs, masks)
            flat_masks = {}
            for name, shape in MASK_SHAPES.items():
                value = masks[name]
                expected_shape = (time_steps, agents, *shape)
                if not isinstance(value, torch.Tensor) or tuple(value.shape) != expected_shape:
                    raise ValueError(
                        f"Sequence action mask '{name}' must have shape {expected_shape}."
                    )
                flat_masks[name] = value.reshape(time_steps * agents, *shape)
            # Validate structural contracts and action-type bounds once for the
            # complete replay batch. Per-step replay receives only slices of
            # these already validated tensors; selected-action/mask checks remain
            # in place inside each autoregressive head.
            self._validate_mask_bundle(flat_obs, flat_masks)
            self._validate_canonical_action_parameters(flat_actions)
            flat_semantic = {
                "contract_id": semantic_state["contract_id"],
                "numeric": semantic_state["numeric"].reshape(
                    time_steps * agents, *semantic_state["numeric"].shape[2:]
                ),
                "champion_ids": semantic_state["champion_ids"].reshape(
                    time_steps * agents, *semantic_state["champion_ids"].shape[2:]
                ),
                "items": {
                    name: value.reshape(time_steps * agents, *value.shape[2:])
                    for name, value in semantic_state["items"].items()
                    if isinstance(value, torch.Tensor) and value.ndim >= 2
                },
            }
            if validate_semantic_finite:
                self._validate_semantic_state_finite(flat_semantic, flat_obs)
            flat_entities = self._semantic_entity_features(flat_semantic, flat_obs)
            flat_encoded = self.encode(
                flat_obs, semantic_state=flat_semantic, semantic_entities=flat_entities
            )
            encoded_sequence = flat_encoded.reshape(time_steps, agents, -1)
            entity_sequence = flat_entities.reshape(
                time_steps, agents, *flat_entities.shape[1:]
            )
            flat_candidate_features = self._candidate_features(
                flat_obs, flat_semantic, semantic_entities=flat_entities
            )
            candidate_sequence = tuple(
                value.reshape(time_steps, agents, *value.shape[1:])
                for value in flat_candidate_features
            )
            flat_item_features = self._item_state_features(
                flat_obs, flat_semantic, semantic_entities=flat_entities
            )
            item_sequence = tuple(
                value.reshape(time_steps, agents, *value.shape[1:])
                for value in flat_item_features
            )

            logprobs, entropies, values, recurrent_features = [], [], [], []
            recurrent_sequence = self._run_recurrent_sequence(
                encoded_sequence, recurrent_state, episode_start
            )
            hidden_state = recurrent_state
            # Reuse mapping wrappers across timesteps. The cursor changes only
            # the tensor slice exposed by each view; validation and the
            # autoregressive action heads still execute in temporal order.
            temporal_index = [0]
            semantic_step = _TemporalMappingView(
                {
                    "contract_id": semantic_state["contract_id"],
                    "numeric": semantic_state["numeric"],
                    "champion_ids": semantic_state["champion_ids"],
                    "items": {
                        name: value
                        for name, value in semantic_state["items"].items()
                        if isinstance(value, torch.Tensor) and value.ndim > 0
                    },
                },
                temporal_index,
                time_steps,
            )
            masks_step = _TemporalMappingView(masks, temporal_index, time_steps)
            for time_index in range(time_steps):
                temporal_index[0] = time_index
                lp, ent, val, hidden_state = self._evaluate_actions_single(
                    obs[time_index], actions[time_index], masks_step,
                    action_columns=tuple(column[time_index] for column in action_columns_sequence),
                    semantic_state=semantic_step,
                    validate_semantic_finite=False,
                    compute_entropy=compute_entropy,
                    recurrent_state=hidden_state,
                    episode_start=episode_start[time_index],
                    recurrent_output=recurrent_sequence[time_index],
                    return_recurrent_state=True,
                    active_strategies=(active_strategies[time_index] if active_strategies is not None else None),
                    active_composition_features=(active_composition_features[time_index] if active_composition_features is not None else None),
                    active_target_levels=(active_target_levels[time_index] if active_target_levels is not None else None),
                    semantic_entities=entity_sequence[time_index],
                    encoded_features=encoded_sequence[time_index],
                    candidate_features=tuple(
                        value[time_index] for value in candidate_sequence
                    ),
                    item_features=tuple(
                        value[time_index] for value in item_sequence
                    ),
                    inputs_validated=True,
                )
                logprobs.append(lp)
                entropies.append(ent)
                values.append(val)
                if return_recurrent_features:
                    recurrent_features.append(hidden_state)
            result = (torch.stack(logprobs), torch.stack(entropies), torch.stack(values))
            if return_recurrent_features:
                features = torch.stack(recurrent_features)
                return (*result, hidden_state, features) if return_recurrent_state else (*result, features)
            return (*result, hidden_state) if return_recurrent_state else result

        result = self._evaluate_actions_single(
            obs, actions, masks, semantic_state=semantic_state,
            validate_semantic_finite=validate_semantic_finite,
            compute_entropy=compute_entropy, recurrent_state=recurrent_state,
            episode_start=episode_start,
            return_recurrent_state=(return_recurrent_state or return_recurrent_features),
            active_strategies=active_strategies,
            active_composition_features=active_composition_features,
            active_target_levels=active_target_levels,
        )
        if return_recurrent_features:
            return (*result, result[-1])
        return result

    def _evaluate_actions_single(
        self, obs, actions, masks, semantic_state=None, validate_semantic_finite=True,
        compute_entropy=True, recurrent_state=None, episode_start=None,
        return_recurrent_state=False, semantic_entities=None, encoded_features=None,
        candidate_features=None, item_features=None, inputs_validated=False,
        active_strategies=None, active_composition_features=None, active_target_levels=None,
        recurrent_output=None, action_columns=None,
    ):
        if not inputs_validated:
            masks = self._validate_mask_bundle(obs, masks)
            if not isinstance(actions, torch.Tensor) or tuple(actions.shape) != (obs.shape[0], 6):
                raise ValueError(
                    f"Ações devem ter shape {(obs.shape[0], 6)}; "
                    f"recebido {getattr(actions, 'shape', None)}."
                )
            if actions.dtype != torch.long:
                raise TypeError("Ações PPO devem usar dtype torch.int64; coerção silenciosa é proibida.")
            if actions.device != obs.device:
                raise ValueError("Ações e observação devem estar no mesmo device.")
            self._validate_canonical_action_parameters(actions)

        # Validate once at the PPO replay boundary and share the exact entity
        # projection across encoder, candidate heads and item-state features.
        # This keeps NaN/Inf rejection while avoiding repeated semantic slicing
        # and reshape work for the same batch.
        if validate_semantic_finite:
            self._validate_semantic_state_finite(semantic_state, obs)
        if semantic_entities is None:
            semantic_entities = self._semantic_entity_features(semantic_state, obs)
        if encoded_features is None:
            encoded_features = self.encode(
                obs, semantic_state=semantic_state, semantic_entities=semantic_entities
            )
        if recurrent_state is None:
            recurrent_state = encoded_features.new_zeros(
                (obs.shape[0], self.recurrent_hidden_size)
            )
        if tuple(recurrent_state.shape) != (obs.shape[0], self.recurrent_hidden_size):
            raise ValueError("PPO recurrent state has an incompatible shape")
        if episode_start is not None:
            episode_start = torch.as_tensor(
                episode_start, dtype=torch.bool, device=obs.device
            ).reshape(obs.shape[0])
            recurrent_state = recurrent_state * (~episode_start).to(encoded_features.dtype).unsqueeze(-1)
        next_recurrent_state = (
            recurrent_output
            if recurrent_output is not None
            else self.recurrent_cell(encoded_features, recurrent_state)
        )
        hidden = next_recurrent_state
        active_target_level_features = self._active_target_level_features(
            semantic_state, active_target_levels
        )
        action_hidden = self._condition_action_features(
            hidden, active_strategies, active_composition_features,
            active_target_level_features,
        )
        if candidate_features is None:
            candidate_features = self._candidate_features(
                obs, semantic_state, semantic_entities=semantic_entities
            )
        bench_candidate_features, shop_candidate_features = candidate_features
        if item_features is None:
            item_features = self._item_state_features(
                obs, semantic_state, semantic_entities=semantic_entities
            )
        (
            item_component_features, item_inventory_features, item_recipe_features,
            item_target_features, item_inventory_target_fit, item_recipe_target_fit,
            item_anvil_options, item_anvil_pending, item_anvil_kind_features,
        ) = item_features

        # Type
        type_logits = self.type_head(action_hidden)
        type_logits, shop_opportunity_logits = self._add_shop_opportunity_to_buy_logit(
            type_logits, action_hidden, shop_candidate_features, masks
        )
        type_logits = self._mask_logits(type_logits, masks["type_mask"])
        type_dist = Categorical(logits=type_logits)
        if action_columns is None:
            action_columns = actions.unbind(dim=1)
        action_type = action_columns[0]

        # 🛡️ Validar se o tipo escolhido é permitido
        self._validate_selected_actions(
            action_type,
            masks["type_mask"],
            "type",
        )

        total_logprob = type_dist.log_prob(action_type)
        total_entropy = (
            type_dist.entropy() if compute_entropy else torch.zeros_like(total_logprob)
        )

        # Conditioning
        type_onehot = F.one_hot(action_type, num_classes=self.num_action_types).float()
        conditioned = torch.cat([action_hidden, type_onehot], dim=-1)

        # BUY
        buy_mask = action_type == 0
        buy_indices = torch.nonzero(buy_mask, as_tuple=True)[0]
        if buy_indices.numel() > 0:
            logits = (
                shop_opportunity_logits.index_select(0, buy_indices)
                if shop_opportunity_logits is not None
                else self._candidate_logits(
                    self.shop_head,
                    conditioned.index_select(0, buy_indices),
                    shop_candidate_features.index_select(0, buy_indices),
                )
            )
            shop_mask = masks["shop_mask"].index_select(0, buy_indices)
            logits = self._mask_logits(logits, shop_mask)

            # 🛡️ Validar o slot selecionado
            self._validate_selected_actions(
                action_columns[1].index_select(0, buy_indices),
                shop_mask,
                "shop_slot",
            )

            dist = Categorical(logits=logits)
            total_logprob = total_logprob.index_add(0, buy_indices, dist.log_prob(action_columns[1].index_select(0, buy_indices)))
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, buy_indices, dist.entropy())

        # MOVE BENCH
        move_bench_mask = action_type == 3
        move_bench_indices = torch.nonzero(move_bench_mask, as_tuple=True)[0]
        if move_bench_indices.numel() > 0:
            # Reuse the differentiable gather across both conditional heads.
            conditioned_move_bench = conditioned.index_select(0, move_bench_indices)

            # Bench source
            logits = self.bench_head(conditioned_move_bench)

            source_mask = self._require_mask(
                masks, "bench_move_source_mask"
            ).index_select(0, move_bench_indices)

            logits = self._mask_logits(logits, source_mask)

            # 🛡️ Validar a origem escolhida
            selected_bench_slots = action_columns[2].index_select(0, move_bench_indices)
            self._validate_selected_actions(
                selected_bench_slots,
                source_mask,
                "bench_source",
            )

            dist = Categorical(logits=logits)
            total_logprob = total_logprob.index_add(
                0, move_bench_indices, dist.log_prob(
                    selected_bench_slots
                )
            )
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, move_bench_indices, dist.entropy())

            # Target condicionado ao slot selecionado no banco
            logits = self._bench_to_board_logits(
                conditioned_move_bench,
                selected_bench_slots,
                bench_candidate_features.index_select(0, move_bench_indices),
            )

            batch_indices = move_bench_indices

            target_mask = self._require_mask(
                masks, "bench_to_board_target_masks"
            )[
                batch_indices,
                selected_bench_slots,
                :
            ]

            logits = self._mask_logits(logits, target_mask)

            # 🛡️ Validar o destino escolhido
            self._validate_selected_actions(
                action_columns[3].index_select(0, move_bench_indices),
                target_mask,
                "bench_target",
            )

            dist = Categorical(logits=logits)
            total_logprob = total_logprob.index_add(
                0, move_bench_indices, dist.log_prob(
                    action_columns[3].index_select(0, move_bench_indices)
                )
            )
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, move_bench_indices, dist.entropy())

        # MOVE BOARD
        move_board_mask = action_type == 4
        move_board_indices = torch.nonzero(move_board_mask, as_tuple=True)[0]
        if move_board_indices.numel() > 0:
            # Reuse the differentiable gather for source and target heads.
            conditioned_move_board = conditioned.index_select(0, move_board_indices)

            # Source
            logits = self.board_source_head(conditioned_move_board)
            logits = self._mask_logits(
                logits,
                masks["board_source_mask"].index_select(0, move_board_indices)
            )
            dist = Categorical(logits=logits)
            total_logprob = total_logprob.index_add(
                0, move_board_indices, dist.log_prob(
                    action_columns[4].index_select(0, move_board_indices)
                )
            )
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, move_board_indices, dist.entropy())

            # Target condicionado à origem selecionada
            source_action = action_columns[4].index_select(0, move_board_indices)

            # 🛡️ Validar a origem escolhida
            self._validate_selected_actions(
                source_action,
                masks["board_source_mask"].index_select(0, move_board_indices),
                "board_source",
            )

            source_onehot = F.one_hot(
                source_action,
                num_classes=self.action_dims[4]
            ).float()

            target_input = torch.cat(
                [conditioned_move_board, source_onehot],
                dim=-1
            )
            target_logits = self.board_move_target_head(target_input)

            # Máscara condicional por origem
            full_move_masks = masks["board_move_target_masks"]
            batch_indices = move_board_indices
            target_mask = full_move_masks[
                batch_indices,
                source_action,
                :
            ]
            target_logits = self._mask_logits(target_logits, target_mask)

            # 🛡️ Validar o destino escolhido
            self._validate_selected_actions(
                action_columns[5].index_select(0, move_board_indices),
                target_mask,
                "board_move_target",
            )

            target_dist = Categorical(logits=target_logits)
            total_logprob = total_logprob.index_add(
                0, move_board_indices, target_dist.log_prob(
                    action_columns[5].index_select(0, move_board_indices)
                )
            )
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, move_board_indices, target_dist.entropy())

        # EQUIP FROM INVENTORY
        equip_item_mask = action_type == 7
        equip_item_indices = torch.nonzero(equip_item_mask, as_tuple=True)[0]
        if equip_item_indices.numel() > 0:
            conditioned_item = conditioned.index_select(0, equip_item_indices)
            item_index = action_columns[1].index_select(0, equip_item_indices).long()
            inventory_mask = masks["item_inventory_mask"].index_select(0, equip_item_indices)
            logits = self._mask_logits(
                self._item_inventory_logits(
                    conditioned_item,
                    item_inventory_features.index_select(0, equip_item_indices),
                    item_inventory_target_fit.index_select(0, equip_item_indices),
                    item_anvil_options.index_select(0, equip_item_indices),
                    item_anvil_pending.index_select(0, equip_item_indices),
                    item_anvil_kind_features.index_select(0, equip_item_indices),
                ), inventory_mask
            )
            self._validate_selected_actions(item_index, inventory_mask, "item_inventory")
            dist = Categorical(logits=logits)
            total_logprob = total_logprob.index_add(0, equip_item_indices, dist.log_prob(item_index))
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, equip_item_indices, dist.entropy())

            target_index = action_columns[2].index_select(0, equip_item_indices).long()
            item_context = F.one_hot(item_index, num_classes=9).to(dtype=conditioned.dtype)
            item_context = F.pad(item_context, (0, 1))
            target_context = torch.cat([item_context, torch.zeros_like(item_context)], dim=-1)
            target_mask = masks["item_target_mask"].index_select(0, equip_item_indices)
            selected_item_features = item_inventory_features.index_select(0, equip_item_indices).gather(
                1, item_index.view(-1, 1, 1).expand(-1, 1, self.item_semantic_feature_dim)
            ).squeeze(1)
            selected_item_fit = item_inventory_target_fit.index_select(0, equip_item_indices).gather(
                1, item_index.view(-1, 1, 1).expand(-1, 1, 37)
            ).squeeze(1)
            target_logits = self._mask_logits(
                self._item_target_logits(
                    conditioned_item, target_context, selected_item_features,
                    item_target_features.index_select(0, equip_item_indices), selected_item_fit,
                    item_anvil_pending.index_select(0, equip_item_indices),
                ), target_mask,
            )
            self._validate_selected_actions(target_index, target_mask, "item_target")
            target_dist = Categorical(logits=target_logits)
            total_logprob = total_logprob.index_add(0, equip_item_indices, target_dist.log_prob(target_index))
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, equip_item_indices, target_dist.entropy())

        # CRAFT AND EQUIP
        craft_item_mask = action_type == 8
        craft_item_indices = torch.nonzero(craft_item_mask, as_tuple=True)[0]
        if craft_item_indices.numel() > 0:
            conditioned_item = conditioned.index_select(0, craft_item_indices)
            first_index = action_columns[1].index_select(0, craft_item_indices).long()
            second_index = action_columns[2].index_select(0, craft_item_indices).long()
            target_index = action_columns[3].index_select(0, craft_item_indices).long()

            first_mask = masks["item_component_first_mask"].index_select(0, craft_item_indices)
            first_logits = self._mask_logits(
                self._item_component_logits(
                    conditioned_item,
                    item_component_features.index_select(0, craft_item_indices),
                    None
                ), first_mask
            )
            self._validate_selected_actions(first_index, first_mask, "item_component_first")
            first_dist = Categorical(logits=first_logits)
            total_logprob = total_logprob.index_add(0, craft_item_indices, first_dist.log_prob(first_index))
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, craft_item_indices, first_dist.entropy())

            first_onehot = F.one_hot(first_index, num_classes=10).to(dtype=conditioned.dtype)
            second_logits = self._item_component_logits(
                conditioned_item,
                item_component_features.index_select(0, craft_item_indices),
                first_onehot
            )
            pair_masks = masks["item_component_pair_masks"].index_select(0, craft_item_indices)
            second_mask = pair_masks[
                torch.arange(first_index.shape[0], device=first_index.device), first_index
            ]
            second_logits = self._mask_logits(second_logits, second_mask)
            self._validate_selected_actions(second_index, second_mask, "item_component_second")
            second_dist = Categorical(logits=second_logits)
            total_logprob = total_logprob.index_add(0, craft_item_indices, second_dist.log_prob(second_index))
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, craft_item_indices, second_dist.entropy())

            second_onehot = F.one_hot(second_index, num_classes=10).to(dtype=conditioned.dtype)
            target_context = torch.cat([first_onehot, second_onehot], dim=-1)
            target_mask = masks["item_target_mask"].index_select(0, craft_item_indices)
            recipe_index = first_index * 10 + second_index
            selected_recipe_features = item_recipe_features.index_select(0, craft_item_indices).gather(
                1, recipe_index.view(-1, 1, 1).expand(-1, 1, self.item_semantic_feature_dim)
            ).squeeze(1)
            selected_recipe_fit = item_recipe_target_fit.index_select(0, craft_item_indices).gather(
                1, recipe_index.view(-1, 1, 1).expand(-1, 1, 37)
            ).squeeze(1)
            target_logits = self._mask_logits(
                self._item_target_logits(
                    conditioned_item, target_context, selected_recipe_features,
                    item_target_features.index_select(0, craft_item_indices), selected_recipe_fit,
                    item_anvil_pending.index_select(0, craft_item_indices),
                ), target_mask,
            )
            self._validate_selected_actions(target_index, target_mask, "item_target")
            target_dist = Categorical(logits=target_logits)
            total_logprob = total_logprob.index_add(0, craft_item_indices, target_dist.log_prob(target_index))
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, craft_item_indices, target_dist.entropy())

        # SELL
        sell_mask = action_type == 5
        sell_indices = torch.nonzero(sell_mask, as_tuple=True)[0]
        if sell_indices.numel() > 0:
            logits = self._candidate_logits(
                self.sell_head,
                conditioned.index_select(0, sell_indices),
                bench_candidate_features.index_select(0, sell_indices),
            )
            sell_source_mask = masks["bench_source_mask"].index_select(0, sell_indices)
            logits = self._mask_logits(logits, sell_source_mask)

            # 🛡️ Validar o slot que será vendido
            self._validate_selected_actions(
                action_columns[2].index_select(0, sell_indices),
                sell_source_mask,
                "sell_source",
            )

            dist = Categorical(logits=logits)
            total_logprob = total_logprob.index_add(0, sell_indices, dist.log_prob(action_columns[2].index_select(0, sell_indices)))
            if compute_entropy:
                total_entropy = total_entropy.index_add(0, sell_indices, dist.entropy())

        value = self._critic_value(action_hidden, masks)
        if return_recurrent_state:
            return total_logprob, total_entropy, value, next_recurrent_state
        return total_logprob, total_entropy, value