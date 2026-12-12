import pytest
import torch

from action_contract import MASK_SHAPES
from policy import ACTION_DIMS, TFTPolicy, _migrate_v8_onehot_encoder_tensor, migrate_optimizer_state_dict, migrate_policy_state_dict
from semantic_fixtures import semantic_item_views, semantic_policy_state
from semantic_observation import SEMANTIC_ENTITY_FEATURES, SEMANTIC_ENTITY_SLOTS, SEMANTIC_GLOBAL_FEATURES, SEMANTIC_ITEM_OFFSET, SEMANTIC_NUMERIC_DIM, SEMANTIC_TRAIT_VOCAB_SIZE, SEMANTIC_V8_GLOBAL_FEATURES, SEMANTIC_V8_ITEM_OFFSET


def _batch(batch_size=2):
    obs = torch.zeros(batch_size, 1, dtype=torch.float32)
    masks = {
        name: torch.zeros((batch_size, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    masks["type_mask"][:, 6] = True
    return obs, masks, semantic_policy_state(batch_size)



def test_policy_rejects_semantic_state_from_another_contract_version():
    obs, masks, semantic = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=1,
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    )
    incompatible = dict(semantic)
    incompatible["contract_id"] = "tft.ppo.semantic-native-state.v7"
    with pytest.raises(ValueError, match="semantic-state v9 contract"):
        policy.get_value(obs, masks=masks, semantic_state=incompatible)


def test_policy_rejects_flat_observation_dimensions():
    with pytest.raises(ValueError, match="one-scalar carrier"):
        TFTPolicy(
            obs_dim=64,
            action_dims=list(ACTION_DIMS),
            hidden_size=32,
            semantic_vocab_size=64,
        )


def test_strict_semantic_policy_uses_only_neutral_observation_carrier():
    _, _, semantic = _batch(batch_size=1)
    carrier = torch.zeros((1, 1), dtype=torch.float32)
    policy = TFTPolicy(
        obs_dim=1,
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    ).eval()

    assert not hasattr(policy, "global_mlp")
    assert not any(key.startswith("global_mlp.") for key in policy.state_dict())

    first = policy.encode(carrier, semantic_state=semantic)
    second = policy.encode(carrier + 1.0, semantic_state=semantic)
    torch.testing.assert_close(first, second)


def test_policy_defaults_to_native_semantic_state():
    policy = TFTPolicy(
        obs_dim=1,
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    )
    assert policy.obs_dim == 1
    assert not hasattr(policy, "require_semantic_state")


def test_native_policy_checkpoint_roundtrip_is_strict():
    obs, _, _ = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1],
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    )
    restored = TFTPolicy(
        obs_dim=obs.shape[-1],
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    )
    restored.load_state_dict(policy.state_dict(), strict=True)
    for name, tensor in policy.state_dict().items():
        torch.testing.assert_close(restored.state_dict()[name], tensor)

    incomplete = dict(policy.state_dict())
    incomplete.pop("semantic_encoder.0.weight")
    with pytest.raises(RuntimeError, match="Missing key"):
        restored.load_state_dict(incomplete, strict=True)


def test_native_semantic_entities_drive_board_cnn_and_action_candidates():
    obs, _, semantic = _batch(batch_size=1)
    policy = TFTPolicy(obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS), hidden_size=32, semantic_vocab_size=64).eval()
    entities = semantic["numeric"][:, SEMANTIC_GLOBAL_FEATURES:SEMANTIC_ITEM_OFFSET].view(1, SEMANTIC_ENTITY_SLOTS, SEMANTIC_ENTITY_FEATURES)
    entities[0, 0, 0] = 1.0
    entities[0, 0, 1] = 2.0 / 3.0
    entities[0, 0, 2] = 4.0 / 5.0
    entities[0, 0, 3] = 1.0 / 3.0
    entities[0, 0, 4] = 0.2
    entities[0, 28, 0] = 1.0
    entities[0, 28, 1] = 1.0 / 3.0
    entities[0, 28, 2] = 3.0 / 5.0
    entities[0, 28, 39] = 2.0 / 3.0
    entities[0, 28, 40] = 0.3
    entities[0, 28, 43] = 4.0 / 9.0
    entities[0, 37, 0] = 1.0
    entities[0, 37, 1] = 1.0 / 3.0
    entities[0, 37, 2] = 2.0 / 5.0
    entities[0, 37, 40] = 2.0 / 9.0
    captured = {}
    def capture_board(_module, args):
        captured["board"] = args[0].detach().clone()
    handle = policy.board_cnn[0].register_forward_pre_hook(capture_board)
    with torch.no_grad():
        policy.encode(obs, semantic_state=semantic)
        bench, shop = policy._candidate_features(obs, semantic_state=semantic)
    handle.remove()
    assert captured["board"].shape == (1, 5, 4, 7)
    assert torch.allclose(captured["board"][0, :, 0, 0], torch.tensor([1.0, 0.8, 2.0 / 3.0, 1.0 / 3.0, 0.2]))
    assert torch.allclose(bench[0, 0], torch.tensor([1.0, 0.6, 1.0 / 3.0, 2.0 / 3.0, 0.3, 4.0 / 9.0]))
    assert torch.allclose(shop[0, 0], torch.tensor([1.0, 0.4, 1.0 / 3.0, 0.0, 2.0 / 9.0, 0.0]))
    entities[0, 0, 12] = 1.0
    entities[0, 0, 13] = 1.0
    entities[0, 0, 15] = 2.0 / 3.0
    entities[0, 0, 16] = 1.0
    entities[0, 0, 23] = 0.5
    _, _, _, targets, _, _, _, _, _ = policy._item_state_features(obs, semantic_state=semantic)
    assert targets[0, 0, 0].item() == 1.0
    assert targets[0, 0, 1].item() == 1.0
    assert targets[0, 0, 2].item() == 0.0
    assert targets[0, 0, 4].item() == 1.0
    assert targets[0, 0, 11].item() == 0.5


def test_economic_progression_facts_are_direct_inputs_to_semantic_encoder():
    obs, _, semantic = _batch(batch_size=1)
    # Native v9 global order: gold, level, XP, streaks, gold before interest,
    # interest if resolved now, stage and round. These are factual inputs, not
    # hand-authored economic allocation targets.
    economic = torch.tensor(
        [[0.31, 0.60, 0.20, 0.40, 0.10, 0.25, 0.60, 0.30]],
        dtype=torch.float32,
    )
    semantic["numeric"][:, 5:12] = economic[:, :7]
    semantic["numeric"][:, 15:17] = economic[:, 6:8]
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    ).eval()
    captured = []
    handle = policy.semantic_encoder[0].register_forward_pre_hook(
        lambda _module, args: captured.append(args[0].detach().clone())
    )
    with torch.no_grad():
        policy.encode(obs, semantic_state=semantic)
    handle.remove()

    assert captured
    torch.testing.assert_close(captured[0][:, 5:12], economic[:, :7])
    torch.testing.assert_close(captured[0][:, 15:17], economic[:, 6:8])


def test_board_evaluation_metrics_are_direct_inputs_to_semantic_encoder():
    obs, _, semantic = _batch(batch_size=1)
    metrics = torch.arange(16, dtype=torch.float32).unsqueeze(0) / 16.0
    semantic["numeric"][:, 54:70] = metrics
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    ).eval()
    captured = []
    handle = policy.semantic_encoder[0].register_forward_pre_hook(
        lambda _module, args: captured.append(args[0].detach().clone())
    )
    with torch.no_grad():
        policy.encode(obs, semantic_state=semantic)
    handle.remove()
    assert captured
    torch.testing.assert_close(captured[0][:, 54:70], metrics)


def test_semantic_encoder_reuses_its_hidden_projection_once():
    obs, _, semantic = _batch(batch_size=2)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1],
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    ).eval()
    calls = []
    handle = policy.semantic_encoder[0].register_forward_hook(
        lambda _module, _args, output: calls.append(output.detach().clone())
    )
    with torch.no_grad():
        encoded = policy.encode(obs, semantic_state=semantic)
    handle.remove()

    assert len(calls) == 1
    assert encoded.shape == (2, 32)
    assert torch.isfinite(encoded).all()


def test_native_semantic_global_encoder_produces_finite_features():
    torch.manual_seed(20261118)
    obs, masks, semantic = _batch()
    policy = TFTPolicy(
        obs_dim=obs.shape[-1],
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    ).eval()

    with torch.no_grad():
        semantic_values = policy.get_value(obs, masks=masks, semantic_state=semantic)
    assert semantic_values.shape == (obs.shape[0],)
    assert torch.isfinite(semantic_values).all()




def test_anvil_candidate_scorer_distinguishes_component_and_completed_item_options():
    obs, _, _ = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    )
    with torch.no_grad():
        policy.item_anvil_candidate_head[0].weight[:, -2].fill_(1.0)
        policy.item_anvil_candidate_head[0].weight[:, -1].fill_(2.0)
        policy.item_anvil_candidate_head[0].bias.zero_()
        policy.item_anvil_candidate_head[-1].weight.fill_(1.0)
        policy.item_anvil_candidate_head[-1].bias.zero_()
    conditioned = torch.zeros(1, 32 + ACTION_DIMS[0])
    option_features = torch.zeros(1, 9, 11)
    pending = torch.ones(1, dtype=torch.bool)
    component_kind = torch.tensor([[1.0, 0.0]])
    completed_kind = torch.tensor([[0.0, 1.0]])

    component_scores = policy._item_inventory_logits(
        conditioned, torch.zeros(1, 9, 17), torch.zeros(1, 9, 37),
        option_features, pending, component_kind,
    )
    completed_scores = policy._item_inventory_logits(
        conditioned, torch.zeros(1, 9, 17), torch.zeros(1, 9, 37),
        option_features, pending, completed_kind,
    )
    assert not torch.allclose(component_scores, completed_scores)

def test_semantic_global_encoder_embeds_trait_identity_and_receives_gradients():
    obs, _, semantic = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    )
    trait_offset = SEMANTIC_GLOBAL_FEATURES + 29
    semantic["numeric"][0, trait_offset] = 123.0 / SEMANTIC_TRAIT_VOCAB_SIZE
    semantic["numeric"][0, trait_offset + 1] = 456.0 / SEMANTIC_TRAIT_VOCAB_SIZE
    semantic["items"] = semantic_item_views(semantic["numeric"])

    latent = policy.encode(obs, semantic_state=semantic)
    latent.square().mean().backward()

    gradient = policy.semantic_trait_embedding.weight.grad
    assert gradient is not None
    assert gradient[123].abs().sum().item() > 0.0
    assert gradient[456].abs().sum().item() > 0.0

def test_native_policy_fails_closed_when_semantic_state_is_missing():
    obs, masks, semantic = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    )
    with pytest.raises(ValueError, match="semantic_state v9"):
        policy.get_value(obs, masks=masks)
    assert torch.isfinite(policy.get_value(obs, masks=masks, semantic_state=semantic)).all()


def test_policy_consumers_ignore_neutral_carrier_value():
    obs, _, semantic = _batch(batch_size=2)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    )
    policy.eval()
    unrelated_flat = torch.randn_like(obs) * 100.0

    assert torch.equal(
        policy.encode(obs, semantic_state=semantic),
        policy.encode(unrelated_flat, semantic_state=semantic),
    )
    candidates = policy._candidate_features(obs, semantic_state=semantic)
    changed_candidates = policy._candidate_features(
        unrelated_flat, semantic_state=semantic
    )
    for left, right in zip(candidates, changed_candidates):
        assert torch.equal(left, right)

    item_features = policy._item_state_features(obs, semantic_state=semantic)
    changed_item_features = policy._item_state_features(
        unrelated_flat, semantic_state=semantic
    )
    for left, right in zip(item_features, changed_item_features):
        assert torch.equal(left, right)


def test_semantic_side_input_changes_actor_and_critic_and_receives_gradients():
    torch.manual_seed(20261119)
    obs, masks, semantic = _batch()
    policy = TFTPolicy(
        obs_dim=obs.shape[-1],
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    )
    with torch.no_grad():
        policy.semantic_encoder[0].weight.fill_(0.001)
        policy.semantic_encoder[0].bias.fill_(0.1)
        policy.semantic_encoder[-1].weight.fill_(0.01)
        policy.semantic_encoder[-1].bias.zero_()
        policy.type_head.weight.fill_(0.01)
        policy.type_head.bias.zero_()
        policy.value_head.weight[:, :32].fill_(0.01)

    changed_numeric = torch.ones_like(semantic["numeric"])
    changed = {
        "contract_id": semantic["contract_id"],
        "numeric": changed_numeric,
        "items": semantic_item_views(changed_numeric),
        "champion_ids": torch.ones_like(semantic["champion_ids"]),
    }
    policy.eval()
    with torch.no_grad():
        base_features = policy.encode(obs, semantic_state=semantic)
        enriched_features = policy.encode(obs, semantic_state=changed)
        base_logits = policy.type_head(base_features)
        enriched_logits = policy.type_head(enriched_features)
        base_values = policy.get_value(obs, masks=masks, semantic_state=semantic)
        enriched_values = policy.get_value(obs, masks=masks, semantic_state=changed)
    assert not torch.allclose(base_values, enriched_values)
    assert not torch.allclose(base_logits, enriched_logits)

    policy.train()
    policy.zero_grad(set_to_none=True)
    policy.get_value(obs, masks=masks, semantic_state=changed).sum().backward()
    gradient = policy.semantic_encoder[-1].weight.grad
    assert gradient is not None
    assert float(gradient.abs().sum()) > 0.0


def test_sampling_value_and_action_re_evaluation_share_the_same_semantic_row():
    torch.manual_seed(20261120)
    obs, masks, semantic = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    ).eval()
    with torch.no_grad():
        policy.semantic_encoder[0].weight.fill_(0.001)
        policy.semantic_encoder[0].bias.fill_(0.1)
        policy.semantic_encoder[-1].weight.fill_(0.01)
        policy.semantic_encoder[-1].bias.zero_()

    with torch.no_grad():
        actions, sampled_logprob, _, sampled_value = policy.get_action(
            obs, masks=masks, deterministic=True, semantic_state=semantic
        )
        replay_logprob, replay_entropy, replay_value = policy.evaluate_actions(
            obs, actions, masks=masks, semantic_state=semantic
        )
        unrelated_flat = torch.randn_like(obs) * 100.0
        perturbed_actions, perturbed_logprob, _, perturbed_value = policy.get_action(
            unrelated_flat, masks=masks, deterministic=True, semantic_state=semantic
        )
        perturbed_replay_logprob, _, perturbed_replay_value = policy.evaluate_actions(
            unrelated_flat, actions, masks=masks, semantic_state=semantic
        )
        changed_numeric = torch.ones_like(semantic["numeric"])
        missing_context_value = policy.get_value(obs, masks=masks, semantic_state={
            "contract_id": semantic["contract_id"],
            "numeric": changed_numeric,
            "items": semantic_item_views(changed_numeric),
            "champion_ids": torch.ones_like(semantic["champion_ids"]),
        })

    assert actions[0, 0].item() == 6
    assert torch.equal(actions, perturbed_actions)
    assert torch.allclose(sampled_logprob, replay_logprob, atol=1e-7, rtol=1e-7)
    assert torch.allclose(sampled_value, replay_value, atol=1e-7, rtol=1e-7)
    assert torch.allclose(sampled_logprob, perturbed_logprob, atol=1e-7, rtol=1e-7)
    assert torch.allclose(sampled_value, perturbed_value, atol=1e-7, rtol=1e-7)
    assert torch.allclose(replay_logprob, perturbed_replay_logprob, atol=1e-7, rtol=1e-7)
    assert torch.allclose(replay_value, perturbed_replay_value, atol=1e-7, rtol=1e-7)
    assert replay_entropy.shape == (1,)
    assert not torch.allclose(sampled_value, missing_context_value)


def test_policy_rejects_non_finite_semantic_state_at_call_boundary():
    obs, masks, semantic = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    ).eval()
    semantic["numeric"][0, 0] = float("nan")
    with pytest.raises(ValueError, match="semantic numeric input contains NaN or infinity"):
        policy.get_action(obs, masks=masks, semantic_state=semantic)



def test_policy_reuses_entity_projection_across_encoder_candidate_and_item_paths(monkeypatch):
    obs, masks, semantic = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    ).eval()
    original = policy._semantic_entity_features
    calls = {"count": 0}

    def counted(state, observation):
        calls["count"] += 1
        return original(state, observation)

    monkeypatch.setattr(policy, "_semantic_entity_features", counted)
    with torch.no_grad():
        policy.get_action(obs, masks=masks, deterministic=True, semantic_state=semantic)
    assert calls["count"] == 1



def test_repeated_projection_reference_preserves_policy_outputs_and_ppo_loss(monkeypatch):
    from ppo import PPOTrainer

    torch.manual_seed(20261124)
    obs, masks, semantic = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    ).eval()

    with torch.no_grad():
        optimized = policy.get_action(
            obs, masks=masks, deterministic=True, semantic_state=semantic
        )
        actions = optimized[0].clone()

    optimized_trainer = PPOTrainer(
        policy, optimizer=None, writer=None, clip_coef=0.2,
        ent_coef=0.02, vf_coef=0.5, target_kl=None,
    )
    old_logprobs = optimized[1].detach().clone()
    old_values = optimized[3].detach().clone()
    advantages = torch.tensor([0.75])
    returns = old_values + torch.tensor([0.25])

    with torch.no_grad():
        optimized_loss = optimized_trainer.compute_loss(
            obs, actions, old_logprobs, old_values, advantages, returns,
            masks, semantic_state=semantic,
        )

    original_encode = policy.encode
    original_candidates = policy._candidate_features
    original_items = policy._item_state_features

    # Emulate the pre-optimization call pattern: each consumer independently
    # derives the same entity tensor instead of receiving the shared projection.
    def independently_projected_encode(observation, semantic_state=None, semantic_entities=None):
        return original_encode(observation, semantic_state, semantic_entities=None)

    def independently_projected_candidates(observation, semantic_state=None, semantic_entities=None):
        return original_candidates(observation, semantic_state, semantic_entities=None)

    def independently_projected_items(observation, semantic_state=None, semantic_entities=None):
        return original_items(observation, semantic_state, semantic_entities=None)

    monkeypatch.setattr(policy, "encode", independently_projected_encode)
    monkeypatch.setattr(policy, "_candidate_features", independently_projected_candidates)
    monkeypatch.setattr(policy, "_item_state_features", independently_projected_items)

    with torch.no_grad():
        repeated = policy.get_action(
            obs, masks=masks, deterministic=True, semantic_state=semantic
        )
        repeated_loss = optimized_trainer.compute_loss(
            obs, actions, old_logprobs, old_values, advantages, returns,
            masks, semantic_state=semantic,
        )

    assert torch.equal(optimized[0], repeated[0])
    for before, after in zip(optimized[1:], repeated[1:]):
        torch.testing.assert_close(before, after, atol=1e-7, rtol=1e-7)
    for before, after in zip(optimized_loss, repeated_loss):
        torch.testing.assert_close(before, after, atol=1e-7, rtol=1e-7)



def test_ppo_replay_reuses_one_semantic_entity_projection(monkeypatch):
    obs, masks, semantic = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1],
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    ).eval()

    actions = torch.tensor([[6, 0, 0, 0, 0, 0]], dtype=torch.long)
    calls = []
    original = policy._semantic_entity_features

    def counted_projection(state, observation):
        calls.append(1)
        return original(state, observation)

    monkeypatch.setattr(policy, "_semantic_entity_features", counted_projection)
    with torch.no_grad():
        policy.evaluate_actions(obs, actions, masks, semantic_state=semantic)

    assert len(calls) == 1


def test_ppo_replay_rejects_non_finite_semantic_inputs():
    obs, masks, semantic = _batch(batch_size=1)
    policy = TFTPolicy(
        obs_dim=obs.shape[-1],
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    ).eval()
    semantic["numeric"][0, 0] = float("nan")
    actions = torch.tensor([[6, 0, 0, 0, 0, 0]], dtype=torch.long)

    with pytest.raises(ValueError, match="NaN or infinity"):
        policy.evaluate_actions(obs, actions, masks, semantic_state=semantic)



def test_semantic_v8_policy_weights_migrate_to_v9_with_neutral_target_columns():
    from semantic_observation import (
        SEMANTIC_ENTITY_SLOTS,
        SEMANTIC_ENTITY_FEATURES,
        SEMANTIC_ID_EMBED_DIM,
        SEMANTIC_TRAIT_EMBED_DIM,
        SEMANTIC_INTENT_CLASSES,
        SEMANTIC_INTENT_FEATURE_INDEX,
    )

    embedding_dim = (
        SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
    )
    old_intents = {
        SEMANTIC_V8_GLOBAL_FEATURES
        + slot * SEMANTIC_ENTITY_FEATURES
        + SEMANTIC_INTENT_FEATURE_INDEX
        for slot in range(SEMANTIC_ENTITY_SLOTS)
    }
    new_intents = {
        SEMANTIC_GLOBAL_FEATURES
        + slot * SEMANTIC_ENTITY_FEATURES
        + SEMANTIC_INTENT_FEATURE_INDEX
        for slot in range(SEMANTIC_ENTITY_SLOTS)
    }
    old_kept = [index for index in range(SEMANTIC_V8_ITEM_OFFSET) if index not in old_intents]
    new_kept = [index for index in range(SEMANTIC_ITEM_OFFSET) if index not in new_intents]
    old_input_dim = (
        len(old_kept) + embedding_dim
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES
    )
    new_input_dim = (
        len(new_kept) + embedding_dim
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES + 1
    )
    saved = torch.arange(3 * old_input_dim, dtype=torch.float32).reshape(3, old_input_dim)
    migrated = _migrate_v8_onehot_encoder_tensor(saved, (3, new_input_dim))
    saved_state = {
        "semantic_encoder.0.weight": saved,
        "head.weight": torch.ones((2, 2), dtype=torch.float32),
    }
    current_state = {
        "semantic_encoder.0.weight": torch.zeros((3, new_input_dim), dtype=torch.float32),
        "head.weight": torch.zeros((2, 2), dtype=torch.float32),
    }
    migrated_state = migrate_policy_state_dict(saved_state, current_state)
    torch.testing.assert_close(migrated_state["semantic_encoder.0.weight"], migrated)

    torch.testing.assert_close(migrated[:, :SEMANTIC_V8_GLOBAL_FEATURES],
                               saved[:, :SEMANTIC_V8_GLOBAL_FEATURES])
    assert torch.count_nonzero(migrated[:, 70:72]) == 0
    # The first entity feature follows the two new global target-level features.
    torch.testing.assert_close(migrated[:, 72], saved[:, 70])
    torch.testing.assert_close(
        migrated[:, len(new_kept):len(new_kept) + embedding_dim],
        saved[:, len(old_kept):len(old_kept) + embedding_dim],
    )
    torch.testing.assert_close(
        migrated[:, len(new_kept) + embedding_dim:-1],
        saved[:, len(old_kept) + embedding_dim:],
    )
    assert torch.count_nonzero(migrated[:, -1]) == 0



def test_composition_target_level_features_reach_the_ppo_semantic_encoder():
    obs, _, semantic = _batch(batch_size=1)
    semantic["numeric"][:, 70] = 1.0
    semantic["numeric"][:, 71] = 0.9
    policy = TFTPolicy(
        obs_dim=obs.shape[-1],
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    ).eval()
    captured = []
    handle = policy.semantic_encoder[0].register_forward_pre_hook(
        lambda _module, args: captured.append(args[0].detach().clone())
    )
    with torch.no_grad():
        policy.encode(obs, semantic_state=semantic)
    handle.remove()

    assert captured
    torch.testing.assert_close(
        captured[0][:, :SEMANTIC_GLOBAL_FEATURES],
        semantic["numeric"][:, :SEMANTIC_GLOBAL_FEATURES],
    )
    torch.testing.assert_close(
        captured[0][:, 70:72],
        torch.tensor([[1.0, 0.9]], dtype=torch.float32),
    )



def test_semantic_v8_adam_moments_migrate_with_zero_target_level_columns():
    from torch import nn
    from semantic_observation import (
        SEMANTIC_ENTITY_SLOTS,
        SEMANTIC_ID_EMBED_DIM,
        SEMANTIC_TRAIT_EMBED_DIM,
        SEMANTIC_INTENT_CLASSES,
    )

    embedding_dim = (
        SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
    )
    old_kept_dim = SEMANTIC_V8_ITEM_OFFSET - SEMANTIC_ENTITY_SLOTS
    new_kept_dim = SEMANTIC_ITEM_OFFSET - SEMANTIC_ENTITY_SLOTS
    old_input_dim = old_kept_dim + embedding_dim + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES
    new_input_dim = new_kept_dim + embedding_dim + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES + 1

    policy = nn.Module()
    policy.semantic_encoder = nn.Sequential(nn.Linear(new_input_dim, 3))
    optimizer = torch.optim.Adam(policy.parameters())
    saved_optimizer = optimizer.state_dict()
    weight_id = saved_optimizer["param_groups"][0]["params"][0]
    saved_optimizer["state"][weight_id] = {
        "step": torch.tensor(3.0),
        "exp_avg": torch.ones((3, old_input_dim), dtype=torch.float32),
        "exp_avg_sq": torch.full((3, old_input_dim), 4.0, dtype=torch.float32),
    }

    migrated = migrate_optimizer_state_dict(saved_optimizer, policy)
    moments = migrated["state"][weight_id]
    assert tuple(moments["exp_avg"].shape) == (3, new_input_dim)
    assert tuple(moments["exp_avg_sq"].shape) == (3, new_input_dim)
    assert torch.count_nonzero(moments["exp_avg"][:, 70:72]) == 0
    assert torch.count_nonzero(moments["exp_avg_sq"][:, 70:72]) == 0
    assert torch.all(moments["exp_avg"][:, 72] == 1.0)
    assert torch.all(moments["exp_avg_sq"][:, 72] == 4.0)


def test_semantic_v9_policy_weights_migrate_with_neutral_excess_gold_column():
    from semantic_observation import (
        SEMANTIC_ENTITY_SLOTS,
        SEMANTIC_ID_EMBED_DIM,
        SEMANTIC_TRAIT_EMBED_DIM,
        SEMANTIC_INTENT_CLASSES,
    )

    old_input_dim = (
        SEMANTIC_ITEM_OFFSET - SEMANTIC_ENTITY_SLOTS
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ID_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_TRAIT_EMBED_DIM
        + SEMANTIC_ENTITY_SLOTS * SEMANTIC_INTENT_CLASSES
    )
    saved = torch.arange(2 * old_input_dim, dtype=torch.float32).reshape(2, old_input_dim)
    migrated = migrate_policy_state_dict(
        {"semantic_encoder.0.weight": saved},
        {"semantic_encoder.0.weight": torch.zeros((2, old_input_dim + 1))}
    )["semantic_encoder.0.weight"]
    torch.testing.assert_close(migrated[:, :-1], saved)
    assert torch.count_nonzero(migrated[:, -1]) == 0


def test_policy_receives_explicit_gold_above_interest_cap_without_forcing_target_balance():
    obs, _, semantic = _batch(batch_size=5)
    gold_values = torch.tensor([49.0, 50.0, 51.0, 100.0, 200.0])
    semantic["numeric"][:, 5] = gold_values / 200.0
    policy = TFTPolicy(
        obs_dim=obs.shape[-1], action_dims=list(ACTION_DIMS),
        hidden_size=32, semantic_vocab_size=64,
    ).eval()
    captured = []
    handle = policy.semantic_encoder[0].register_forward_pre_hook(
        lambda _module, args: captured.append(args[0].detach().clone())
    )
    with torch.no_grad():
        policy.encode(obs, semantic_state=semantic)
    handle.remove()

    assert captured
    expected_excess = torch.tensor([0.0, 0.0, 1.0, 50.0, 150.0]) / 200.0
    torch.testing.assert_close(captured[0][:, -1], expected_excess)
    torch.testing.assert_close(captured[0][:, 5], gold_values / 200.0)
