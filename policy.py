from collections.abc import Mapping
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
from semantic_observation import (
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_ITEM_OFFSET,
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_ENTITY_FEATURES,
    SEMANTIC_GLOBAL_FEATURES,
    SEMANTIC_ID_EMBED_DIM,
    SEMANTIC_TRAIT_SLOTS,
    SEMANTIC_TRAIT_VOCAB_SIZE,
    SEMANTIC_TRAIT_EMBED_DIM,
)


LEGACY_ACTION_DIMS = [7, 5, 9, 28, 28, 28]

class TFTPolicy(nn.Module):
  
    def __init__(self, obs_dim, action_dims, hidden_size=512, semantic_vocab_size=2, require_semantic_state=True):
        super().__init__()

        # 🛡️ Valida o contrato das seis dimensões antes de criar as camadas.
        expected_dims = ACTION_DIMS

        if list(action_dims) != expected_dims:
            raise ValueError(
                f"Dimensões de ação inválidas: {action_dims}. "
                f"Esperado: {expected_dims}"
            )

        self.obs_dim = int(obs_dim)
        self.require_semantic_state = bool(require_semantic_state)
        if self.obs_dim == 1 and not self.require_semantic_state:
            raise ValueError(
                "Native observation is a neutral carrier; "
                "TFTPolicy requires require_semantic_state=True."
            )
        self.action_dims = action_dims
        self.num_action_types = action_dims[0]
        
        # --- DIMENSÕES BLINDADAS (Lendo de frente para trás) ---
        self.num_cell_features = 5  # [occupied, cost/5, star/3, role, strength]
        self.pre_board_dim = 10     # Apenas fatos globais; sem slots de estratégia/padding legado
        self.board_flat_dim = 4 * 7 * self.num_cell_features  # 140
        self.economic_context_dim = 5
        self.candidate_feature_dim = 6
        self.candidate_observation_dim = (
            action_dims[2] + action_dims[1]
        ) * self.candidate_feature_dim
        self.item_component_feature_dim = 10
        self.item_semantic_feature_dim = 17
        self.item_target_feature_dim = 17
        self.item_anvil_observation_dim = 3 + 9 * 11
        self.item_compatibility_observation_dim = (9 + 100) * 37
        self.item_global_observation_dim = (
            self.item_component_feature_dim
            + 9 * self.item_semantic_feature_dim
            + 100 * self.item_semantic_feature_dim
            + 37 * self.item_target_feature_dim
        )
        self.item_state_observation_dim = (
            self.item_global_observation_dim + self.item_compatibility_observation_dim
        )
        self.has_item_compatibility_observation = (
            not self.require_semantic_state
            and obs_dim >= (
                self.pre_board_dim + self.board_flat_dim
                + self.item_anvil_observation_dim + self.item_state_observation_dim
                + self.candidate_observation_dim
            )
        )

        # Native PPO has no positional observation payload. Its one-scalar
        # carrier supplies only batch/device identity; semantic_encoder owns
        # every decision feature. Keep the legacy dimension only for isolated
        # non-production fixtures that explicitly opt out of strict semantics.
        self.global_features_dim = 1 if self.require_semantic_state else max(
            1,
            obs_dim - self.board_flat_dim
            - (self.item_compatibility_observation_dim
               if self.has_item_compatibility_observation else 0)
            + self.economic_context_dim,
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

        # Encoder MLP para Dados Globais e Contextuais combinados
        self.global_mlp = (
            nn.Identity() if self.require_semantic_state else nn.Sequential(
                nn.Linear(self.global_features_dim, 256),
                nn.ReLU(),
                nn.Linear(256, 256),
                nn.ReLU()
            )
        )

        # Camada de Fusão de Alta Performance
        self.fusion = nn.Sequential(
            nn.Linear(cnn_output_dim + 256, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU()
        )

        # --- Cabeças de Decisão Autorregressivas ---
        self.type_head = nn.Linear(hidden_size, action_dims[0])
        # The native observation ends with 9 bench + 5 shop candidate records,
        # each with 6 factual/action-conditioning features. Shared per-slot scorers make
        # each action logit depend on that candidate, not only its slot index.
        self.shop_head = nn.Sequential(
            nn.Linear(hidden_size + self.num_action_types + self.candidate_feature_dim, 256),
            nn.ReLU(),
            nn.Linear(256, 1),
        )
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
        # action record, but use conditional argument heads so legacy shop/move
        # argument heads retain their original dimensions.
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
        # Their final layers start at zero to preserve legacy checkpoint logits.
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
        # an independent side input. Zero initialization preserves legacy value
        # predictions while allowing the new lineage to learn mask relevance.
        self.critic_mask_encoder = nn.Linear(
            CRITIC_MASK_FEATURE_DIM, CRITIC_MASK_EMBED_DIM
        )
        nn.init.zeros_(self.critic_mask_encoder.weight)
        nn.init.zeros_(self.critic_mask_encoder.bias)
        self.value_head = nn.Linear(hidden_size + CRITIC_MASK_EMBED_DIM, 1)

        # Native semantic state is an independent, versioned side input. A
        # zero-initialized final layer preserves historical logits/values while
        # allowing PPO gradients to train the new semantic path.
        if isinstance(semantic_vocab_size, bool) or int(semantic_vocab_size) < 2:
            raise ValueError("semantic_vocab_size must be an integer >= 2")
        self.semantic_id_embedding = nn.Embedding(
            int(semantic_vocab_size), SEMANTIC_ID_EMBED_DIM, padding_idx=0
        )
        self.semantic_trait_embedding = nn.Embedding(
            SEMANTIC_TRAIT_VOCAB_SIZE + 1, SEMANTIC_TRAIT_EMBED_DIM, padding_idx=0
        )
        semantic_input_dim = (
            SEMANTIC_ITEM_OFFSET
            + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
            + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
        )
        self.semantic_encoder = nn.Sequential(
            nn.Linear(semantic_input_dim, 256),
            nn.ReLU(),
            nn.Linear(256, hidden_size),
        )
        nn.init.zeros_(self.semantic_encoder[-1].weight)
        nn.init.zeros_(self.semantic_encoder[-1].bias)

    @torch.no_grad()
    def reset_migrated_semantic_consumer_columns(self):
        """Neutralize columns whose meaning changed in semantic observation v6.

        The first three board channels retain their factual meaning. The final
        two now represent equipped-item and trait counts instead of role/strength.
        Candidate feature columns changed from strategy-fit fields to native
        entity facts, so only those input columns are reset on an explicit
        v2 -> v6 warm-start.
        """
        self.board_cnn[0].weight[:, 3:5, :, :].zero_()
        for head in (self.shop_head, self.sell_head):
            head[0].weight[:, -self.candidate_feature_dim:].zero_()
        self.bench_to_board_head.weight[:, -self.candidate_feature_dim:].zero_()
        self.item_anvil_candidate_head[0].weight[:, -2:].zero_()

    def load_compatible_state_dict(self, state_dict):
        """Viewer-only adapter for historical checkpoint shapes.

        PPO training must use strict load_state_dict plus the native run manifest;
        this compatibility path is retained only until the Viewer migration.
        """
        target = self.state_dict()
        item_head_keys = {key for key in target if key.startswith((
            "item_inventory_head.", "item_component_first_head.",
            "item_component_second_head.", "item_target_head.",
            "item_inventory_candidate_head.", "item_anvil_candidate_head.",
            "item_component_candidate_head.",
            "item_target_candidate_head."
        ))}
        critic_mask_keys = {key for key in target if key.startswith("critic_mask_encoder.")}
        semantic_keys = {
            key for key in target
            if key.startswith(("semantic_id_embedding.", "semantic_encoder."))
        }
        optional_trait_keys = {
            key for key in target if key.startswith("semantic_trait_embedding.")
        }
        present_semantic_keys = set(state_dict) & semantic_keys
        if present_semantic_keys and present_semantic_keys != semantic_keys:
            missing_semantic = sorted(semantic_keys - present_semantic_keys)
            raise RuntimeError(
                "Checkpoint semântico incompleto; pesos ausentes: "
                f"{missing_semantic}"
            )
        optional_new_keys = item_head_keys | critic_mask_keys | semantic_keys | optional_trait_keys
        missing = sorted((set(target) - set(state_dict)) - optional_new_keys)
        ignored_retired_flat_keys = {
            key for key in state_dict
            if self.require_semantic_state and key.startswith("global_mlp.")
        }
        unexpected = sorted(set(state_dict) - set(target) - ignored_retired_flat_keys)
        if missing or unexpected:
            raise RuntimeError(
                f"Checkpoint keys incompatible: missing={missing[:8]}, "
                f"unexpected={unexpected[:8]}"
            )

        # Dropping historical global_mlp weights is a model migration even
        # though the strict semantic path never consumes them. This must reset
        # optimizer/scheduler state because their parameter groups changed.
        migrated = bool(ignored_retired_flat_keys)
        loaded = {}
        for key, target_value in target.items():
            if key not in state_dict:
                # New item, Critic-mask and semantic modules use their declared
                # neutral initialization when migrating a historical checkpoint.
                loaded[key] = target_value
                migrated = True
                continue
            source_value = state_dict[key]
            if source_value.shape == target_value.shape:
                loaded[key] = source_value
                continue

            if (
                key == "semantic_encoder.0.weight"
                and source_value.ndim == 2
                and target_value.ndim == 2
                and source_value.shape[0] == target_value.shape[0]
                and source_value.shape[1] == (
                    (SEMANTIC_GLOBAL_FEATURES - 16)
                    + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ENTITY_FEATURES
                    + SEMANTIC_ENTITY_SLOTS * (
                        SEMANTIC_ID_EMBED_DIM + SEMANTIC_TRAIT_EMBED_DIM
                    )
                )
                and target_value.shape[1] == (
                    SEMANTIC_ITEM_OFFSET
                    + SEMANTIC_ENTITY_SLOTS * (
                        SEMANTIC_ID_EMBED_DIM + SEMANTIC_TRAIT_EMBED_DIM
                    )
                )
            ):
                # v7 -> v8 appends sixteen BoardEvaluation globals. Preserve the
                # old globals, relocate entity features and embeddings, and leave
                # the new board-evaluation columns neutral for a safe warm-start.
                old_global_dim = SEMANTIC_GLOBAL_FEATURES - 16
                old_entity_offset = old_global_dim
                old_item_offset = old_entity_offset + (
                    SEMANTIC_ENTITY_SLOTS * SEMANTIC_ENTITY_FEATURES
                )
                new_entity_offset = SEMANTIC_GLOBAL_FEATURES
                new_item_offset = SEMANTIC_ITEM_OFFSET
                expanded = torch.zeros_like(target_value)
                expanded[:, :old_global_dim] = source_value[:, :old_global_dim]
                expanded[
                    :, new_entity_offset:new_item_offset
                ] = source_value[:, old_entity_offset:old_item_offset]
                expanded[:, new_item_offset:] = source_value[:, old_item_offset:]
                loaded[key] = expanded
                migrated = True
                continue

            if (
                key == "semantic_encoder.0.weight"
                and source_value.ndim == 2
                and target_value.ndim == 2
                and source_value.shape[0] == target_value.shape[0]
                and source_value.shape[1] == (
                    52 + SEMANTIC_ENTITY_SLOTS * 39
                    + SEMANTIC_ENTITY_SLOTS * (
                        SEMANTIC_ID_EMBED_DIM + SEMANTIC_TRAIT_EMBED_DIM
                    )
                )
                and target_value.shape[1] == (
                    SEMANTIC_ITEM_OFFSET
                    + SEMANTIC_ENTITY_SLOTS * (
                        SEMANTIC_ID_EMBED_DIM + SEMANTIC_TRAIT_EMBED_DIM
                    )
                )
            ):
                # v6 -> v8 keeps the 39 historical entity facts, relocates each
                # slot to the expanded stride, and initializes all new fields.
                old_global_dim = 52
                old_entity_features = 39
                old_item_offset = old_global_dim + (
                    SEMANTIC_ENTITY_SLOTS * old_entity_features
                )
                new_entity_offset = SEMANTIC_GLOBAL_FEATURES
                new_entity_features = SEMANTIC_ENTITY_FEATURES
                new_item_offset = SEMANTIC_ITEM_OFFSET
                expanded = torch.zeros_like(target_value)
                expanded[:, :old_global_dim] = source_value[:, :old_global_dim]
                for slot in range(SEMANTIC_ENTITY_SLOTS):
                    old_start = old_global_dim + slot * old_entity_features
                    new_start = new_entity_offset + slot * new_entity_features
                    expanded[:, new_start:new_start + old_entity_features] = (
                        source_value[:, old_start:old_start + old_entity_features]
                    )
                expanded[:, new_item_offset:] = source_value[:, old_item_offset:]
                loaded[key] = expanded
                migrated = True
                continue

            if (
                key in {"type_head.weight", "type_head.bias"}
                and source_value.ndim == target_value.ndim
                and source_value.shape[0] == 7
                and target_value.shape[0] == 9
                and source_value.shape[1:] == target_value.shape[1:]
            ):
                expanded = torch.zeros_like(target_value)
                expanded[:7] = source_value
                loaded[key] = expanded
                migrated = True
                continue

            if (
                key == "global_mlp.0.weight"
                and source_value.ndim == 2
                and target_value.ndim == 2
                and source_value.shape[0] == target_value.shape[0]
                and target_value.shape[1] > source_value.shape[1]
            ):
                added = target_value.shape[1] - source_value.shape[1]
                # Native item features are inserted in the observation before
                # the derived economic context. Recent checkpoints already have
                # that context; older checkpoints do not. Detect both layouts
                # from the exact added-column count so economic columns are not
                # accidentally mapped onto item features.
                if added == self.item_global_observation_dim:
                    trailing_context = self.economic_context_dim
                elif added == self.item_global_observation_dim + self.economic_context_dim:
                    trailing_context = 0
                else:
                    trailing_context = 0
                insertion = (
                    source_value.shape[1] - self.candidate_observation_dim - trailing_context
                )
                expanded = torch.zeros_like(target_value)
                if 0 <= insertion <= source_value.shape[1]:
                    expanded[:, :insertion] = source_value[:, :insertion]
                    expanded[:, insertion + added:] = source_value[:, insertion:]
                else:
                    # Older checkpoints without the explicit candidate tail:
                    # preserve their known columns and initialize the new tail.
                    expanded[:, :source_value.shape[1]] = source_value
                loaded[key] = expanded
                migrated = True
                continue

            if (
                key == "item_anvil_candidate_head.0.weight"
                and source_value.ndim == 2
                and target_value.ndim == 2
                and source_value.shape[0] == target_value.shape[0]
                and target_value.shape[1] == source_value.shape[1] + 2
            ):
                # Explicit component/completed-item kind flags are new inputs.
                # Preserve prior option scoring and initialize only the new flags.
                expanded = torch.zeros_like(target_value)
                expanded[:, :source_value.shape[1]] = source_value
                loaded[key] = expanded
                migrated = True
                continue

            if (
                key == "value_head.weight"
                and source_value.ndim == 2
                and target_value.ndim == 2
                and source_value.shape[0] == target_value.shape[0]
                and target_value.shape[1] == source_value.shape[1] + CRITIC_MASK_EMBED_DIM
            ):
                # Keep the target module's deterministic mask columns.
                # The mask encoder is zero-initialized, so the old value is
                # preserved exactly while gradients can reach the encoder.
                expanded = target_value.clone()
                expanded[:, :source_value.shape[1]] = source_value
                loaded[key] = expanded
                migrated = True
                continue

            if (
                key == "bench_to_board_head.weight"
                and source_value.ndim == 2
                and target_value.ndim == 2
                and source_value.shape[0] == target_value.shape[0]
                and source_value.shape[1] < target_value.shape[1]
            ):
                expanded = torch.zeros_like(target_value)
                expanded[:, :source_value.shape[1]] = source_value
                loaded[key] = expanded
                migrated = True
                continue

            if (
                key == "semantic_encoder.0.weight"
                and source_value.ndim == 2
                and target_value.ndim == 2
                and source_value.shape[0] == target_value.shape[0]
                and source_value.shape[1] == 525 + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
                and target_value.shape[1] == SEMANTIC_ITEM_OFFSET + SEMANTIC_ENTITY_SLOTS * (SEMANTIC_ID_EMBED_DIM + SEMANTIC_TRAIT_EMBED_DIM)
            ):
                # v2 -> v6 adds capacity/temporal facts, target profiles, trait IDs,
                # and structured item/anvil blocks. Preserve the old 21 globals
                # and 12 entity facts; initialize only newly sourced fields.
                old_numeric_dim = 525
                old_global_dim = 21
                old_entity_features = 12
                expanded = torch.zeros_like(target_value)
                expanded[:, :old_global_dim] = source_value[:, :old_global_dim]
                for slot in range(SEMANTIC_ENTITY_SLOTS):
                    old_start = old_global_dim + slot * old_entity_features
                    new_start = SEMANTIC_GLOBAL_FEATURES + slot * SEMANTIC_ENTITY_FEATURES
                    expanded[:, new_start:new_start + old_entity_features] = (
                        source_value[:, old_start:old_start + old_entity_features]
                    )
                expanded[
                    :, SEMANTIC_ITEM_OFFSET:
                    SEMANTIC_ITEM_OFFSET + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
                ] = source_value[:, old_numeric_dim:]
                loaded[key] = expanded
                migrated = True
                continue

            if (
                key == "semantic_encoder.0.weight"
                and source_value.ndim == 2
                and target_value.ndim == 2
                and source_value.shape[0] == target_value.shape[0]
                and source_value.shape[1] == 269 + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
                and target_value.shape[1] == SEMANTIC_ITEM_OFFSET + SEMANTIC_ENTITY_SLOTS * (SEMANTIC_ID_EMBED_DIM + SEMANTIC_TRAIT_EMBED_DIM)
            ):
                # Map v1's named global/entity blocks; initialize only new fields.
                old_numeric_dim = 269
                old_entity_features = 6
                expanded = torch.zeros_like(target_value)
                expanded[:, :17] = source_value[:, :17]
                for slot in range(SEMANTIC_ENTITY_SLOTS):
                    old_start = 17 + slot * old_entity_features
                    new_start = SEMANTIC_GLOBAL_FEATURES + slot * SEMANTIC_ENTITY_FEATURES
                    expanded[:, new_start:new_start + old_entity_features] = source_value[:, old_start:old_start + old_entity_features]
                expanded[
                    :, SEMANTIC_ITEM_OFFSET:
                    SEMANTIC_ITEM_OFFSET + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
                ] = source_value[:, old_numeric_dim:]
                loaded[key] = expanded
                migrated = True
                continue

            raise RuntimeError(
                f"Checkpoint shape incompatível em {key}: "
                f"{tuple(source_value.shape)} != {tuple(target_value.shape)}"
            )

        self.load_state_dict(loaded, strict=True)
        return migrated

    def encode(self, obs, semantic_state=None, semantic_entities=None):
        """Fatia o tabuleiro e reutiliza a projeção de entidades validada na chamada."""
        # FIX: se o env mudar de dimensão, o erro aparece aqui com mensagem clara
        # em vez do CNN processar features errados silenciosamente.
        assert obs.shape[-1] == self.obs_dim, (
            f"obs_dim mismatch: esperado {self.obs_dim}, recebido {obs.shape[-1]}. "
            f"Verifique se pre_board_dim={self.pre_board_dim} está alinhado com _get_state()."
        )
        # Native board facts are projected from the identity-bound semantic
        # entity records. The flat board slice remains only for isolated legacy
        # fixtures; production native transitions must use the semantic path.
        if semantic_entities is None:
            semantic_entities = self._semantic_entity_features(semantic_state, obs)
        if semantic_entities is not None:
            board_entities = semantic_entities[:, :28, :]
            board_features = torch.stack(
                (
                    board_entities[:, :, 0],  # occupied
                    board_entities[:, :, 2],  # cost
                    board_entities[:, :, 1],  # star
                    board_entities[:, :, 3],  # equipped item count
                    board_entities[:, :, 4],  # trait count
                ),
                dim=-1,
            )
            # Native slots are row-major [slot, feature], so transpose the
            # feature axis only after restoring the 4x7 spatial grid.
            board_2d = board_features.reshape(
                obs.shape[0], 4, 7, self.num_cell_features
            ).permute(0, 3, 1, 2).contiguous()
            # No global facts are read from flat offsets on the native path.
            global_part = None
        else:
            if self.require_semantic_state:
                raise ValueError("native PPO inference requires semantic_state v8; flat positional fallback is disabled")
            board_part = obs[:, self.pre_board_dim : self.pre_board_dim + self.board_flat_dim]
            board_2d = board_part.view(-1, self.num_cell_features, 4, 7)
            pre_part = obs[:, :self.pre_board_dim]
            post_part = obs[:, self.pre_board_dim + self.board_flat_dim :]
            candidate_tail = post_part[:, -self.candidate_observation_dim:]
            middle_part = post_part[:, :-self.candidate_observation_dim]
            if self.has_item_compatibility_observation:
                middle_part = middle_part[:, :-self.item_compatibility_observation_dim]
            economic_context = self._economic_context_features(obs)
            global_part = torch.cat(
                [pre_part, middle_part, economic_context, candidate_tail], dim=-1
            )

        # (B, 5, 4, 7): semantic board facts replace positional CNN input.
        
        # Processamento paralelo nas sub-redes dedicadas
        cnn_features = self.board_cnn(board_2d)
        semantic_input = None
        if semantic_entities is not None:
            numeric = semantic_state["numeric"]
            global_numeric = numeric[:, :SEMANTIC_ITEM_OFFSET]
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
            trait_ids = item_state.get("trait_ids") if isinstance(item_state, Mapping) else None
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
            semantic_input = torch.cat(
                [global_numeric, embedded_ids, pooled_trait_embeddings.reshape(obs.shape[0], -1)],
                dim=-1,
            )
            # The first semantic encoder stage is the global MLP input path.
            # It consumes native facts and entity identity instead of flat
            # global/trait/capacity/action-memory offsets.
            global_features = self.semantic_encoder[0:2](semantic_input)
        else:
            global_features = self.global_mlp(global_part)
        
        # Fusão latente
        combined = torch.cat([cnn_features, global_features], dim=-1)
        latent = self.fusion(combined)
        if semantic_input is not None:
            latent = latent + self.semantic_encoder(semantic_input)
        return latent

    def _economic_context_features(self, obs):
        """Deprecated legacy slots retained as zero-width-semantic placeholders.

        The old target-level/reserve formula encoded ECON/FAST8/SLOWROLL policy
        rules through a StrategyInfo one-hot. Native gold, HP, level, XP and
        round facts are already available in the factual observation and the
        versioned semantic-state side input. No fixed strategic posture is
        synthesized here while canonical strategic-owner inputs are migrated.
        """
        return obs.new_zeros((obs.shape[0], 5))

    @staticmethod
    def _semantic_entity_features(semantic_state, obs):
        if semantic_state is None:
            return None
        if not isinstance(semantic_state, Mapping):
            raise TypeError("semantic_state must be a mapping")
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
        """Build candidate conditioning from the already validated native entities."""
        entities = (
            semantic_entities if semantic_entities is not None
            else self._semantic_entity_features(semantic_state, obs)
        )
        if entities is not None:
            # Entity layout: board[0:28], bench[28:37], shop[37:42].
            # All six features are factual and share the same semantic projection
            # used by the CNN/global encoder; no positional candidate tail read.
            candidates = entities[:, 28:, :]
            features = torch.stack(
                (
                    candidates[:, :, 0],   # occupied
                    candidates[:, :, 2],   # cost
                    candidates[:, :, 1],   # star
                    candidates[:, :, 4],   # trait count
                    candidates[:, :, 10],  # owned copy-equivalent progress
                    candidates[:, :, 11],  # same-star upgrade progress
                ),
                dim=-1,
            )
            return features[:, :self.action_dims[2], :], features[:, self.action_dims[2]:, :]

        if obs.shape[-1] < self.candidate_observation_dim:
            raise ValueError(
                f"Observação curta para features de candidatos: {obs.shape[-1]} < "
                f"{self.candidate_observation_dim}. Recompile a engine C++ atualizada."
            )
        candidate_tail = obs[:, -self.candidate_observation_dim:]
        bench_size = self.action_dims[2] * self.candidate_feature_dim
        bench = candidate_tail[:, :bench_size].reshape(
            -1, self.action_dims[2], self.candidate_feature_dim
        )
        shop = candidate_tail[:, bench_size:].reshape(
            -1, self.action_dims[1], self.candidate_feature_dim
        )
        return bench, shop

    def _item_state_features(self, obs, semantic_state=None, semantic_entities=None):
        """Return item/anvil tensors using the shared validated entity projection."""
        if semantic_state is not None:
            entities = (
                semantic_entities if semantic_entities is not None
                else self._semantic_entity_features(semantic_state, obs)
            )
            item_state = semantic_state.get("items")
            if entities is None or not isinstance(item_state, Mapping):
                raise ValueError("native semantic item state is missing")
            expected = {
                "components": (obs.shape[0], 10),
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

        start = obs.shape[-1] - self.candidate_observation_dim - self.item_state_observation_dim
        end = obs.shape[-1] - self.candidate_observation_dim
        if start < self.item_anvil_observation_dim:
            # Small synthetic/legacy policy fixtures do not include the native
            # item block. Treat them as an empty inventory rather than changing
            # their established observation contract.
            batch = obs.shape[0]
            zeros = torch.zeros(batch, device=obs.device, dtype=obs.dtype)
            return (
                zeros.unsqueeze(-1).expand(-1, 10),
                zeros.view(batch, 1, 1).expand(-1, 9, self.item_semantic_feature_dim),
                zeros.view(batch, 1, 1).expand(-1, 100, self.item_semantic_feature_dim),
                zeros.view(batch, 1, 1).expand(-1, 37, self.item_target_feature_dim),
                zeros.view(batch, 1, 1).expand(-1, 9, 37),
                zeros.view(batch, 1, 1).expand(-1, 100, 37),
                zeros.view(batch, 1, 1).expand(-1, 9, 11),
                torch.zeros(batch, device=obs.device, dtype=torch.bool),
                zeros.view(batch, 1).expand(-1, 2),
            )
        block = obs[:, start:end]
        offset = 0
        components = block[:, offset:offset + self.item_component_feature_dim]
        offset += self.item_component_feature_dim
        inventory_size = 9 * self.item_semantic_feature_dim
        inventory = block[:, offset:offset + inventory_size].reshape(
            -1, 9, self.item_semantic_feature_dim
        )
        offset += inventory_size
        recipe_size = 100 * self.item_semantic_feature_dim
        recipes = block[:, offset:offset + recipe_size].reshape(
            -1, 100, self.item_semantic_feature_dim
        )
        offset += recipe_size
        target_size = 37 * self.item_target_feature_dim
        semantic_entities = self._semantic_entity_features(semantic_state, obs)
        if semantic_entities is not None:
            # Board and bench target profiles are native entity attributes;
            # the flat item-target record is skipped, never consumed.
            targets = semantic_entities[:, :37, 12:29]
        else:
            targets = block[:, offset:offset + target_size].reshape(
                -1, 37, self.item_target_feature_dim
            )
        offset += target_size
        inventory_fit_size = 9 * 37
        inventory_target_fit = block[:, offset:offset + inventory_fit_size].reshape(
            -1, 9, 37
        )
        offset += inventory_fit_size
        recipe_target_fit = block[:, offset:].reshape(-1, 100, 37)
        anvil_index = start - self.item_anvil_observation_dim
        if anvil_index >= 0:
            anvil_pending = obs[:, anvil_index] > 0.5
            anvil_kind_features = obs[:, anvil_index + 1:anvil_index + 3]
            anvil_options = obs[:, anvil_index + 3:anvil_index + self.item_anvil_observation_dim].reshape(
                -1, 9, 11
            )
        else:
            anvil_pending = torch.zeros(obs.shape[0], device=obs.device, dtype=torch.bool)
            anvil_kind_features = torch.zeros(obs.shape[0], 2, device=obs.device, dtype=obs.dtype)
            anvil_options = torch.zeros(obs.shape[0], 9, 11, device=obs.device, dtype=obs.dtype)
        return (
            components, inventory, recipes, targets,
            inventory_target_fit, recipe_target_fit, anvil_options, anvil_pending,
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

    def _critic_value(self, features, masks):
        """Estimate value from state features plus the independent exact-mask side input."""
        mask_features = torch.cat([
            masks[name].reshape(masks[name].shape[0], -1).to(dtype=features.dtype)
            for name in MASK_SHAPES
        ], dim=-1)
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

    def get_value(self, obs=None, masks=None, semantic_state=None, native_input=None):
        """Return value from a tensor bundle or the typed native PPO input contract."""
        obs, masks, semantic_state = self._resolve_native_ppo_input(
            obs, masks, semantic_state, native_input
        )
        masks = self._validate_mask_bundle(obs, masks)
        self._validate_semantic_state_finite(semantic_state, obs)
        return self._critic_value(self.encode(obs, semantic_state=semantic_state), masks)

    def get_action(
        self, obs=None, masks=None, deterministic=False, semantic_state=None, native_input=None
    ):
        """Compatibility alias that also accepts the typed native PPO input."""
        return self.get_action_and_value(
            obs, masks=masks, deterministic=deterministic,
            semantic_state=semantic_state, native_input=native_input,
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
        """🛡️ Valida máscaras antes de criar uma distribuição."""
        mask = torch.as_tensor(mask, device=logits.device)

        if mask.shape != logits.shape:
            raise ValueError(
                f"Shape de máscara inválido: {tuple(mask.shape)}; "
                f"esperado: {tuple(logits.shape)}"
            )

        if mask.dtype != torch.bool:
            if mask.is_floating_point() and not torch.isfinite(mask).all():
                raise ValueError("A máscara contém NaN ou infinito.")

            if not ((mask == 0) | (mask == 1)).all():
                raise ValueError("A máscara deve conter somente 0 e 1.")

            mask = mask.bool()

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
        if deterministic:
            return torch.argmax(logits, dim=-1)
        else:
            dist = Categorical(logits=logits)
            return dist.sample()

    def get_action_and_value(
        self, obs=None, masks=None, deterministic=False, semantic_state=None, native_input=None
    ):
        """Consume either explicit PPO tensors or one typed native input batch."""
        obs, masks, semantic_state = self._resolve_native_ppo_input(
            obs, masks, semantic_state, native_input
        )
        actions, logprob, entropy, value, _ = self._get_action_and_value_impl(
            obs, masks=masks, deterministic=deterministic, semantic_state=semantic_state,
            collect_diagnostics=False
        )
        return actions, logprob, entropy, value

    def get_action_and_value_with_diagnostics(
        self, obs=None, masks=None, deterministic=False, semantic_state=None, native_input=None
    ):
        """Optional action diagnostics over explicit tensors or a typed native batch."""
        obs, masks, semantic_state = self._resolve_native_ppo_input(
            obs, masks, semantic_state, native_input
        )
        return self._get_action_and_value_impl(
            obs, masks=masks, deterministic=deterministic, semantic_state=semantic_state,
            collect_diagnostics=True
        )

    def get_action_and_value_with_entropy_diagnostics(
        self, obs=None, masks=None, deterministic=False, semantic_state=None, native_input=None
    ):
        """Entropy diagnostics over explicit tensors or a typed native batch."""
        obs, masks, semantic_state = self._resolve_native_ppo_input(
            obs, masks, semantic_state, native_input
        )
        return self._get_action_and_value_impl(
            obs, masks=masks, deterministic=deterministic, semantic_state=semantic_state,
            collect_entropy_diagnostics=True
        )

    @staticmethod
    def _validate_semantic_state_finite(semantic_state, obs):
        """Check floating semantic inputs once at the policy call boundary."""
        if semantic_state is None:
            return
        numeric = semantic_state.get("numeric") if isinstance(semantic_state, Mapping) else None
        if not isinstance(numeric, torch.Tensor) or tuple(numeric.shape) != (obs.shape[0], SEMANTIC_NUMERIC_DIM):
            raise ValueError("semantic numeric input is missing or misaligned")
        if numeric.dtype != torch.float32 or numeric.device != obs.device:
            raise TypeError("semantic numeric input must be float32 on the observation device")
        if not torch.isfinite(numeric).all():
            raise ValueError("semantic numeric input contains NaN or infinity")
        items = semantic_state.get("items")
        if not isinstance(items, Mapping):
            raise ValueError("native semantic item state is missing")
        for name, value in items.items():
            if isinstance(value, torch.Tensor) and value.is_floating_point():
                if not torch.isfinite(value).all():
                    raise ValueError(f"native semantic item field {name} contains NaN or infinity")

    def _get_action_and_value_impl(
        self, obs, masks=None, deterministic=False, semantic_state=None, collect_diagnostics=False,
        collect_entropy_diagnostics=False
    ):
        masks = self._validate_mask_bundle(obs, masks)
        self._validate_semantic_state_finite(semantic_state, obs)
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

        def record_distribution(name, logits, chosen, row_mask, applied_mask=None):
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

            for row, player_id in enumerate(row_ids):
                item = {
                    "head": name,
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

        features = self.encode(
            obs, semantic_state=semantic_state, semantic_entities=semantic_entities
        )

        # --- Action type ---
        type_logits = self.type_head(features)
        if masks is not None:
            type_logits = self._mask_logits(type_logits, masks["type_mask"])
        else:
            # Without the native legality snapshot, do not sample item commands
            # that cannot be resolved/validated by the runtime.
            type_logits = type_logits.clone()
            type_logits[:, 7:] = torch.finfo(type_logits.dtype).min
        action_type = self._sample_categorical(type_logits, deterministic)
        
        type_dist = Categorical(logits=type_logits)
        type_logprob = type_dist.log_prob(action_type)
        type_entropy = type_dist.entropy()
        record_distribution(
            "type", type_logits, action_type,
            None,
            masks.get("type_mask") if masks is not None else None,
        )

        total_logprob = type_logprob.clone()
        total_entropy = type_entropy.clone()

        # --- Conditioning ---
        type_onehot = F.one_hot(action_type, num_classes=self.num_action_types).float()
        conditioned = torch.cat([features, type_onehot], dim=-1)

        # Default tensors
        shop_slot = torch.zeros(batch_size, dtype=torch.long, device=device)
        bench_slot = torch.zeros(batch_size, dtype=torch.long, device=device)
        board_target = torch.zeros(batch_size, dtype=torch.long, device=device)
        board_source = torch.zeros(batch_size, dtype=torch.long, device=device)
        board_move_target = torch.zeros(batch_size, dtype=torch.long, device=device)

        # --- BUY ---
        buy_mask = action_type == 0
        if buy_mask.any():
            logits = self._candidate_logits(
                self.shop_head, conditioned[buy_mask], shop_candidate_features[buy_mask]
            )
            if masks is not None:
                logits = self._mask_logits(logits, masks["shop_mask"][buy_mask])
            sampled = self._sample_categorical(logits, deterministic)
            shop_slot[buy_mask] = sampled
            dist = Categorical(logits=logits)
            total_logprob[buy_mask] += dist.log_prob(sampled)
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

            sampled = self._sample_categorical(logits, deterministic)
            bench_slot[move_bench_mask] = sampled
            dist = Categorical(logits=logits)
            total_logprob[move_bench_mask] += dist.log_prob(sampled)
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

            sampled_target = self._sample_categorical(logits, deterministic)
            board_target[move_bench_mask] = sampled_target
            dist = Categorical(logits=logits)
            total_logprob[move_bench_mask] += dist.log_prob(sampled_target)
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

            sampled_source = self._sample_categorical(logits, deterministic)
            board_source[move_board_mask] = sampled_source
            src_dist = Categorical(logits=logits)
            total_logprob[move_board_mask] += src_dist.log_prob(sampled_source)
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

            target_sampled = self._sample_categorical(
                target_logits,
                deterministic
            )
            board_move_target[move_board_mask] = target_sampled
            target_dist = Categorical(logits=target_logits)
            total_logprob[move_board_mask] += target_dist.log_prob(target_sampled)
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
            item_index = self._sample_categorical(logits, deterministic)
            shop_slot[equip_item_mask] = item_index
            dist = Categorical(logits=logits)
            total_logprob[equip_item_mask] += dist.log_prob(item_index)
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
            target_index = self._sample_categorical(target_logits, deterministic)
            bench_slot[equip_item_mask] = target_index
            target_dist = Categorical(logits=target_logits)
            total_logprob[equip_item_mask] += target_dist.log_prob(target_index)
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
            first_index = self._sample_categorical(first_logits, deterministic)
            shop_slot[craft_item_mask] = first_index
            first_dist = Categorical(logits=first_logits)
            total_logprob[craft_item_mask] += first_dist.log_prob(first_index)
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
            second_index = self._sample_categorical(second_logits, deterministic)
            bench_slot[craft_item_mask] = second_index
            second_dist = Categorical(logits=second_logits)
            total_logprob[craft_item_mask] += second_dist.log_prob(second_index)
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
            target_index = self._sample_categorical(target_logits, deterministic)
            board_target[craft_item_mask] = target_index
            target_dist = Categorical(logits=target_logits)
            total_logprob[craft_item_mask] += target_dist.log_prob(target_index)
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

            sampled = self._sample_categorical(logits, deterministic)
            bench_slot[sell_mask] = sampled
            dist = Categorical(logits=logits)
            total_logprob[sell_mask] += dist.log_prob(sampled)
            total_entropy[sell_mask] += dist.entropy()
            record_distribution(
                "bench_slot", logits, sampled, sell_mask,
                masks["bench_source_mask"][sell_mask] if masks is not None else None,
            )

        actions = torch.stack([
            action_type, shop_slot, bench_slot, board_target, board_source, board_move_target
        ], dim=-1)

        value = self._critic_value(features, masks)

        if collect_diagnostics:
            return actions, total_logprob, total_entropy, value, player_diagnostics
        if collect_entropy_diagnostics:
            return actions, total_logprob, total_entropy, value, entropy_totals
        return actions, total_logprob, total_entropy, value, None

    def evaluate_actions(self, obs, actions, masks, semantic_state=None):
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
        self._validate_semantic_state_finite(semantic_state, obs)
        semantic_entities = self._semantic_entity_features(semantic_state, obs)
        hidden = self.encode(
            obs, semantic_state=semantic_state, semantic_entities=semantic_entities
        )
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

        # Type
        type_logits = self.type_head(hidden)
        type_logits = self._mask_logits(type_logits, masks["type_mask"])
        type_dist = Categorical(logits=type_logits)
        action_type = actions[:, 0]

        # 🛡️ Validar se o tipo escolhido é permitido
        self._validate_selected_actions(
            action_type,
            masks["type_mask"],
            "type",
        )

        total_logprob = type_dist.log_prob(action_type)
        total_entropy = type_dist.entropy()

        # Conditioning
        type_onehot = F.one_hot(action_type, num_classes=self.num_action_types).float()
        conditioned = torch.cat([hidden, type_onehot], dim=-1)

        # BUY
        buy_mask = action_type == 0
        if buy_mask.any():
            logits = self._candidate_logits(
                self.shop_head, conditioned[buy_mask], shop_candidate_features[buy_mask]
            )
            shop_mask = masks["shop_mask"][buy_mask]
            logits = self._mask_logits(logits, shop_mask)

            # 🛡️ Validar o slot selecionado
            self._validate_selected_actions(
                actions[buy_mask, 1],
                shop_mask,
                "shop_slot",
            )

            dist = Categorical(logits=logits)
            total_logprob[buy_mask] += dist.log_prob(actions[buy_mask, 1])
            total_entropy[buy_mask] += dist.entropy()

        # MOVE BENCH
        move_bench_mask = action_type == 3
        if move_bench_mask.any():
            # Bench source
            logits = self.bench_head(conditioned[move_bench_mask])

            source_mask = self._require_mask(
                masks, "bench_move_source_mask"
            )[move_bench_mask]

            logits = self._mask_logits(logits, source_mask)

            # 🛡️ Validar a origem escolhida
            selected_bench_slots = actions[move_bench_mask, 2]
            self._validate_selected_actions(
                selected_bench_slots,
                source_mask,
                "bench_source",
            )

            dist = Categorical(logits=logits)
            total_logprob[move_bench_mask] += dist.log_prob(
                selected_bench_slots
            )
            total_entropy[move_bench_mask] += dist.entropy()

            # Target condicionado ao slot selecionado no banco
            logits = self._bench_to_board_logits(
                conditioned[move_bench_mask],
                selected_bench_slots,
                bench_candidate_features[move_bench_mask],
            )

            batch_indices = torch.where(move_bench_mask)[0]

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
                actions[move_bench_mask, 3],
                target_mask,
                "bench_target",
            )

            dist = Categorical(logits=logits)
            total_logprob[move_bench_mask] += dist.log_prob(
                actions[move_bench_mask, 3]
            )
            total_entropy[move_bench_mask] += dist.entropy()

        # MOVE BOARD
        move_board_mask = action_type == 4
        if move_board_mask.any():
            # Source
            logits = self.board_source_head(conditioned[move_board_mask])
            logits = self._mask_logits(
                logits,
                masks["board_source_mask"][move_board_mask]
            )
            dist = Categorical(logits=logits)
            total_logprob[move_board_mask] += dist.log_prob(
                actions[move_board_mask, 4]
            )
            total_entropy[move_board_mask] += dist.entropy()

            # Target condicionado à origem selecionada
            source_action = actions[move_board_mask, 4]

            # 🛡️ Validar a origem escolhida
            self._validate_selected_actions(
                source_action,
                masks["board_source_mask"][move_board_mask],
                "board_source",
            )

            source_onehot = F.one_hot(
                source_action,
                num_classes=self.action_dims[4]
            ).float()

            target_input = torch.cat(
                [conditioned[move_board_mask], source_onehot],
                dim=-1
            )
            target_logits = self.board_move_target_head(target_input)

            # Máscara condicional por origem
            full_move_masks = masks["board_move_target_masks"]
            batch_indices = torch.where(move_board_mask)[0]
            target_mask = full_move_masks[
                batch_indices,
                source_action,
                :
            ]
            target_logits = self._mask_logits(target_logits, target_mask)

            # 🛡️ Validar o destino escolhido
            self._validate_selected_actions(
                actions[move_board_mask, 5],
                target_mask,
                "board_move_target",
            )

            target_dist = Categorical(logits=target_logits)
            total_logprob[move_board_mask] += target_dist.log_prob(
                actions[move_board_mask, 5]
            )
            total_entropy[move_board_mask] += target_dist.entropy()

        # EQUIP FROM INVENTORY
        equip_item_mask = action_type == 7
        if equip_item_mask.any():
            conditioned_item = conditioned[equip_item_mask]
            item_index = actions[equip_item_mask, 1].long()
            inventory_mask = masks["item_inventory_mask"][equip_item_mask]
            logits = self._mask_logits(
                self._item_inventory_logits(
                    conditioned_item, item_inventory_features[equip_item_mask],
                    item_inventory_target_fit[equip_item_mask], item_anvil_options[equip_item_mask],
                    item_anvil_pending[equip_item_mask], item_anvil_kind_features[equip_item_mask],
                ), inventory_mask
            )
            self._validate_selected_actions(item_index, inventory_mask, "item_inventory")
            dist = Categorical(logits=logits)
            total_logprob[equip_item_mask] += dist.log_prob(item_index)
            total_entropy[equip_item_mask] += dist.entropy()

            target_index = actions[equip_item_mask, 2].long()
            item_context = F.one_hot(item_index, num_classes=9).to(dtype=conditioned.dtype)
            item_context = F.pad(item_context, (0, 1))
            target_context = torch.cat([item_context, torch.zeros_like(item_context)], dim=-1)
            target_mask = masks["item_target_mask"][equip_item_mask]
            selected_item_features = item_inventory_features[equip_item_mask].gather(
                1, item_index.view(-1, 1, 1).expand(-1, 1, self.item_semantic_feature_dim)
            ).squeeze(1)
            selected_item_fit = item_inventory_target_fit[equip_item_mask].gather(
                1, item_index.view(-1, 1, 1).expand(-1, 1, 37)
            ).squeeze(1)
            target_logits = self._mask_logits(
                self._item_target_logits(
                    conditioned_item, target_context, selected_item_features,
                    item_target_features[equip_item_mask], selected_item_fit,
                    item_anvil_pending[equip_item_mask],
                ), target_mask,
            )
            self._validate_selected_actions(target_index, target_mask, "item_target")
            target_dist = Categorical(logits=target_logits)
            total_logprob[equip_item_mask] += target_dist.log_prob(target_index)
            total_entropy[equip_item_mask] += target_dist.entropy()

        # CRAFT AND EQUIP
        craft_item_mask = action_type == 8
        if craft_item_mask.any():
            conditioned_item = conditioned[craft_item_mask]
            first_index = actions[craft_item_mask, 1].long()
            second_index = actions[craft_item_mask, 2].long()
            target_index = actions[craft_item_mask, 3].long()

            first_mask = masks["item_component_first_mask"][craft_item_mask]
            first_logits = self._mask_logits(
                self._item_component_logits(
                    conditioned_item, item_component_features[craft_item_mask], None
                ), first_mask
            )
            self._validate_selected_actions(first_index, first_mask, "item_component_first")
            first_dist = Categorical(logits=first_logits)
            total_logprob[craft_item_mask] += first_dist.log_prob(first_index)
            total_entropy[craft_item_mask] += first_dist.entropy()

            first_onehot = F.one_hot(first_index, num_classes=10).to(dtype=conditioned.dtype)
            second_logits = self._item_component_logits(
                conditioned_item, item_component_features[craft_item_mask], first_onehot
            )
            pair_masks = masks["item_component_pair_masks"][craft_item_mask]
            second_mask = pair_masks[
                torch.arange(first_index.shape[0], device=first_index.device), first_index
            ]
            second_logits = self._mask_logits(second_logits, second_mask)
            self._validate_selected_actions(second_index, second_mask, "item_component_second")
            second_dist = Categorical(logits=second_logits)
            total_logprob[craft_item_mask] += second_dist.log_prob(second_index)
            total_entropy[craft_item_mask] += second_dist.entropy()

            second_onehot = F.one_hot(second_index, num_classes=10).to(dtype=conditioned.dtype)
            target_context = torch.cat([first_onehot, second_onehot], dim=-1)
            target_mask = masks["item_target_mask"][craft_item_mask]
            recipe_index = first_index * 10 + second_index
            selected_recipe_features = item_recipe_features[craft_item_mask].gather(
                1, recipe_index.view(-1, 1, 1).expand(-1, 1, self.item_semantic_feature_dim)
            ).squeeze(1)
            selected_recipe_fit = item_recipe_target_fit[craft_item_mask].gather(
                1, recipe_index.view(-1, 1, 1).expand(-1, 1, 37)
            ).squeeze(1)
            target_logits = self._mask_logits(
                self._item_target_logits(
                    conditioned_item, target_context, selected_recipe_features,
                    item_target_features[craft_item_mask], selected_recipe_fit,
                    item_anvil_pending[craft_item_mask],
                ), target_mask,
            )
            self._validate_selected_actions(target_index, target_mask, "item_target")
            target_dist = Categorical(logits=target_logits)
            total_logprob[craft_item_mask] += target_dist.log_prob(target_index)
            total_entropy[craft_item_mask] += target_dist.entropy()

        # SELL
        sell_mask = action_type == 5
        if sell_mask.any():
            logits = self._candidate_logits(
                self.sell_head, conditioned[sell_mask], bench_candidate_features[sell_mask]
            )
            sell_source_mask = masks["bench_source_mask"][sell_mask]
            logits = self._mask_logits(logits, sell_source_mask)

            # 🛡️ Validar o slot que será vendido
            self._validate_selected_actions(
                actions[sell_mask, 2],
                sell_source_mask,
                "sell_source",
            )

            dist = Categorical(logits=logits)
            total_logprob[sell_mask] += dist.log_prob(actions[sell_mask, 2])
            total_entropy[sell_mask] += dist.entropy()

        value = self._critic_value(hidden, masks)
        return total_logprob, total_entropy, value