# These tests isolate action-mask/log-probability contracts with explicit flat-policy fixtures.

import pytest
import torch

from action_contract import MASK_SHAPES
from policy import TFTPolicy
from trainer import Trainer
from rollout import RolloutBuffer
from native_ppo_input import PackedActionMaskViews
from semantic_fixtures import semantic_policy_state


def _empty_semantic_state(batch_size):
    return semantic_policy_state(batch_size)


def create_test_batch():
    """Cria um lote que exercita diferentes caminhos da política."""
    batch_size = 5
    obs = torch.zeros(batch_size, 1, dtype=torch.float32)

    # BUY, MOVE_BENCH, MOVE_BOARD, SELL e PASS.
    action_types = [0, 3, 4, 5, 6]

    masks = {
        "type_mask": torch.zeros(batch_size, 9, dtype=torch.bool),
        "shop_mask": torch.zeros(batch_size, 5, dtype=torch.bool),
        "bench_source_mask": torch.zeros(
            batch_size, 9, dtype=torch.bool
        ),
        "board_target_mask": torch.zeros(
            batch_size, 28, dtype=torch.bool
        ),
        "board_source_mask": torch.zeros(
            batch_size, 28, dtype=torch.bool
        ),
        "board_move_target_masks": torch.zeros(
            batch_size, 28, 28, dtype=torch.bool
        ),
        "bench_move_source_mask": torch.zeros(
            batch_size, 9, dtype=torch.bool
        ),
        "bench_to_board_target_masks": torch.zeros(
            batch_size, 9, 28, dtype=torch.bool
        ),
        "item_inventory_mask": torch.zeros(batch_size, 9, dtype=torch.bool),
        "item_component_first_mask": torch.zeros(batch_size, 10, dtype=torch.bool),
        "item_component_pair_masks": torch.zeros(batch_size, 10, 10, dtype=torch.bool),
        "item_target_mask": torch.zeros(batch_size, 37, dtype=torch.bool),
    }

    for i, action_type in enumerate(action_types):
        masks["type_mask"][i, action_type] = True

    # BUY: apenas o slot 2 é permitido.
    masks["shop_mask"][:, 2] = True

    # SELL: apenas o slot 7 do banco é permitido.
    masks["bench_source_mask"][:, 7] = True

    # MOVE_BENCH: origem 4 e destino 17.
    masks["bench_move_source_mask"][:, 4] = True
    masks["bench_to_board_target_masks"][:, 4, 17] = True

    # MOVE_BOARD: origem 9 e destino condicionado 18.
    masks["board_source_mask"][:, 9] = True
    masks["board_move_target_masks"][:, 9, 18] = True

    # Máscara genérica de destino, para compatibilidade.
    masks["board_target_mask"][:, 17] = True

    return obs, masks, action_types


def test_board_swap_cycle_mask_is_respected_by_recurrent_policy():
    torch.manual_seed(20261210)
    obs, masks, _ = create_test_batch()
    obs = obs[:1]
    masks = {name: value[:1].clone() for name, value in masks.items()}

    # Simula a máscara nativa após a auditoria de um ciclo envolvendo duas unidades:
    # a origem 0 só pode ir para 22; o destino 23 permanece bloqueado.
    masks["type_mask"].zero_()
    masks["type_mask"][0, 4] = True
    masks["board_source_mask"].zero_()
    masks["board_source_mask"][0, 0] = True
    masks["board_target_mask"].zero_()
    masks["board_target_mask"][0, 22] = True
    masks["board_move_target_masks"].zero_()
    masks["board_move_target_masks"][0, 0, 22] = True

    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
    )
    policy.eval()
    semantic_state = _empty_semantic_state(1)

    with torch.no_grad():
        for _ in range(100):
            actions, logprobs, _, values = policy.get_action_and_value(
                obs,
                masks=masks,
                deterministic=False,
                semantic_state=semantic_state,
            )
            assert actions[0, 0].item() == 4
            assert actions[0, 4].item() == 0
            assert actions[0, 5].item() == 22
            assert torch.isfinite(logprobs).all()
            assert torch.isfinite(values).all()


def test_collection_and_evaluation_logprobs_match():
    torch.manual_seed(42)

    obs, masks, expected_types = create_test_batch()

    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    )

    policy.eval()

    with torch.no_grad():
        actions, collected_logprobs, _, values = (
            policy.get_action_and_value(
                obs,
                masks=masks,
                deterministic=True,
            semantic_state=_empty_semantic_state(obs.shape[0]))
        )

        evaluated_logprobs, entropy, evaluated_values = (
            policy.evaluate_actions(
                obs,
                actions,
                masks=masks,
            semantic_state=_empty_semantic_state(obs.shape[0]))
        )

    # Todos os caminhos de ação planejados foram exercitados.
    assert actions[:, 0].tolist() == expected_types

    # Coleta e avaliação precisam calcular a mesma probabilidade.
    assert torch.allclose(
        collected_logprobs,
        evaluated_logprobs,
        atol=1e-5,
        rtol=1e-5,
    )

    assert torch.allclose(values, evaluated_values, atol=1e-5)

    assert torch.isfinite(collected_logprobs).all()
    assert torch.isfinite(evaluated_logprobs).all()
    assert torch.isfinite(entropy).all()
    assert torch.isfinite(values).all()


def test_sampled_actions_respect_masks():
    torch.manual_seed(123)

    obs, masks, expected_types = create_test_batch()

    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    )

    policy.eval()

    with torch.no_grad():
        actions, logprobs, entropy, values = policy.get_action_and_value(
            obs,
            masks=masks,
            deterministic=False,
        semantic_state=_empty_semantic_state(obs.shape[0]))

    assert actions[:, 0].tolist() == expected_types

    # BUY
    assert actions[0, 1].item() == 2

    # MOVE_BENCH: origem e destino condicionais
    assert actions[1, 2].item() == 4
    assert actions[1, 3].item() == 17

    # MOVE_BOARD: origem e destino condicionais
    assert actions[2, 4].item() == 9
    assert actions[2, 5].item() == 18

    # SELL
    assert actions[3, 2].item() == 7

    assert torch.isfinite(logprobs).all()
    assert torch.isfinite(entropy).all()
    assert torch.isfinite(values).all()


def test_item_actions_use_the_same_policy_and_ppo_logprob_path():
    torch.manual_seed(77)
    obs = torch.zeros(2, 1, dtype=torch.float32)
    masks = {
        "type_mask": torch.zeros(2, 9, dtype=torch.bool),
        "shop_mask": torch.ones(2, 5, dtype=torch.bool),
        "bench_source_mask": torch.ones(2, 9, dtype=torch.bool),
        "board_target_mask": torch.ones(2, 28, dtype=torch.bool),
        "board_source_mask": torch.ones(2, 28, dtype=torch.bool),
        "board_move_target_masks": torch.ones(2, 28, 28, dtype=torch.bool),
        "bench_move_source_mask": torch.ones(2, 9, dtype=torch.bool),
        "bench_to_board_target_masks": torch.ones(2, 9, 28, dtype=torch.bool),
        "item_inventory_mask": torch.zeros(2, 9, dtype=torch.bool),
        "item_component_first_mask": torch.zeros(2, 10, dtype=torch.bool),
        "item_component_pair_masks": torch.zeros(2, 10, 10, dtype=torch.bool),
        "item_target_mask": torch.zeros(2, 37, dtype=torch.bool),
    }
    masks["type_mask"][0, 7] = True
    masks["type_mask"][1, 8] = True
    masks["item_inventory_mask"][0, 2] = True
    masks["item_target_mask"][0, 36] = True
    masks["item_component_first_mask"][1, 1] = True
    masks["item_component_pair_masks"][1, 1, 2] = True
    masks["item_target_mask"][1, 4] = True

    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)
    policy.eval()
    with torch.no_grad():
        actions, collected, _, values = policy.get_action_and_value(
            obs, masks=masks, deterministic=True
        , semantic_state=_empty_semantic_state(obs.shape[0]))
        evaluated, entropy, evaluated_values = policy.evaluate_actions(obs, actions, masks, semantic_state=_empty_semantic_state(obs.shape[0]))

    assert actions[0].tolist() == [7, 2, 36, 0, 0, 0]
    assert actions[1].tolist() == [8, 1, 2, 4, 0, 0]
    assert torch.allclose(collected, evaluated, atol=1e-5, rtol=1e-5)
    assert torch.allclose(values, evaluated_values, atol=1e-5)
    assert torch.isfinite(entropy).all()


def test_reroll_and_buy_xp_logprobs_match():
    torch.manual_seed(42)

    # 🔄 REROLL, ⭐ BUY_XP e ⏭️ PASS
    expected_types = [1, 2, 6]
    batch_size = len(expected_types)

    obs = torch.zeros(batch_size, 1, dtype=torch.float32)

    masks = {
        "type_mask": torch.zeros(batch_size, 9, dtype=torch.bool),
        "shop_mask": torch.zeros(batch_size, 5, dtype=torch.bool),
        "bench_source_mask": torch.zeros(batch_size, 9, dtype=torch.bool),
        "board_target_mask": torch.zeros(batch_size, 28, dtype=torch.bool),
        "board_source_mask": torch.zeros(batch_size, 28, dtype=torch.bool),
        "board_move_target_masks": torch.zeros(
            batch_size, 28, 28, dtype=torch.bool
        ),
        "bench_move_source_mask": torch.zeros(
            batch_size, 9, dtype=torch.bool
        ),
        "bench_to_board_target_masks": torch.zeros(
            batch_size, 9, 28, dtype=torch.bool
        ),
        "item_inventory_mask": torch.zeros(batch_size, 9, dtype=torch.bool),
        "item_component_first_mask": torch.zeros(batch_size, 10, dtype=torch.bool),
        "item_component_pair_masks": torch.zeros(batch_size, 10, 10, dtype=torch.bool),
        "item_target_mask": torch.zeros(batch_size, 37, dtype=torch.bool),
    }

    for i, action_type in enumerate(expected_types):
        masks["type_mask"][i, action_type] = True

    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    )
    policy.eval()

    with torch.no_grad():
        actions, logprobs, _, values = policy.get_action_and_value(
            obs, masks=masks, deterministic=True
        , semantic_state=_empty_semantic_state(obs.shape[0]))

        evaluated_logprobs, entropy, evaluated_values = (
            policy.evaluate_actions(obs, actions, masks, semantic_state=_empty_semantic_state(obs.shape[0]))
        )

    assert actions[:, 0].tolist() == expected_types
    assert torch.allclose(logprobs, evaluated_logprobs, atol=1e-5)
    assert torch.allclose(values, evaluated_values, atol=1e-5)
    assert torch.isfinite(logprobs).all()
    assert torch.isfinite(entropy).all()


def test_nontrivial_masked_logprobs_match_collection_and_evaluation():
    torch.manual_seed(2026)

    obs, masks, expected_types = create_test_batch()

    # 🛒 BUY: duas opções possíveis.
    masks["shop_mask"][0, 1] = True

    # 🔄 MOVE_BENCH: duas origens e dois destinos por origem.
    masks["bench_move_source_mask"][1, 3] = True
    masks["bench_to_board_target_masks"][1, 4, 16] = True
    masks["bench_to_board_target_masks"][1, 3, 16] = True
    masks["bench_to_board_target_masks"][1, 3, 17] = True

    # ♟️ MOVE_BOARD: duas origens e destinos condicionais.
    masks["board_source_mask"][2, 8] = True
    masks["board_move_target_masks"][2, 8, 17] = True
    masks["board_move_target_masks"][2, 8, 18] = True
    masks["board_move_target_masks"][2, 9, 17] = True

    # 💰 SELL: duas opções possíveis.
    masks["bench_source_mask"][3, 6] = True

    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    )
    policy.eval()

    with torch.no_grad():
        actions, collected_logprobs, _, _ = (
            policy.get_action_and_value(
                obs,
                masks=masks,
                deterministic=True,
            semantic_state=_empty_semantic_state(obs.shape[0]))
        )

        evaluated_logprobs, entropy, _ = policy.evaluate_actions(
            obs, actions, masks
        , semantic_state=_empty_semantic_state(obs.shape[0]))

    # ✅ Os dois caminhos devem calcular a mesma log-probabilidade.
    assert torch.allclose(
        collected_logprobs,
        evaluated_logprobs,
        atol=1e-5,
        rtol=1e-5,
    )

    # ✅ As ações selecionadas precisam respeitar as máscaras.
    assert masks["shop_mask"][0, actions[0, 1]]
    assert masks["bench_move_source_mask"][1, actions[1, 2]]
    assert masks["bench_to_board_target_masks"][
        1, actions[1, 2], actions[1, 3]
    ]
    assert masks["board_source_mask"][2, actions[2, 4]]
    assert masks["board_move_target_masks"][
        2, actions[2, 4], actions[2, 5]
    ]
    assert masks["bench_source_mask"][3, actions[3, 2]]

    # ✅ Log-probabilidades e entropias devem ser finitas.
    assert torch.isfinite(collected_logprobs).all()
    assert torch.isfinite(evaluated_logprobs).all()
    assert torch.isfinite(entropy).all()

    # 📊 Escolhas com alternativas devem ter entropia positiva.
    assert (entropy[:4] > 0).all()

def test_masked_probabilities_match_manual_calculation():
    import math
    from torch.distributions import Categorical

    # 🎯 Logits conhecidos e máscara com três opções válidas.
    logits = torch.tensor([[2.0, 1.0, 0.0, 3.0]])
    mask = torch.tensor([[True, True, False, True]])

    masked_logits = TFTPolicy._mask_logits(logits, mask)
    dist = Categorical(logits=masked_logits)

    # 🧮 Referência independente: softmax somente sobre opções válidas.
    valid_logits = [2.0, 1.0, 3.0]
    denominator = sum(math.exp(x) for x in valid_logits)
    expected_probs = torch.tensor([[
        math.exp(2.0) / denominator,
        math.exp(1.0) / denominator,
        0.0,
        math.exp(3.0) / denominator,
    ]])

    assert torch.allclose(
        dist.probs,
        expected_probs,
        atol=1e-6,
        rtol=1e-6,
    )

    # 📊 Confere o log-probability de uma ação válida.
    selected_action = torch.tensor([0])
    expected_logprob = math.log(math.exp(2.0) / denominator)

    assert torch.allclose(
        dist.log_prob(selected_action),
        torch.tensor([expected_logprob]),
        atol=1e-6,
        rtol=1e-6,
    )

    # 🚫 A opção bloqueada precisa ter probabilidade zero.
    assert dist.probs[0, 2].item() == 0.0
    assert torch.isfinite(dist.log_prob(selected_action)).all()

def test_ppo_compute_loss_with_conditional_masks():
    import torch
    from ppo import PPOTrainer

    torch.manual_seed(2026)

    obs, masks, _ = create_test_batch()

    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    )

    optimizer = torch.optim.Adam(
        policy.parameters(),
        lr=3e-4,
    )

    ppo = PPOTrainer(
        policy=policy,
        optimizer=optimizer,
        writer=None,
    )

    # 🎮 Coleta ações e seus log-probabilities originais.
    actions, old_logprobs, _, old_values = (
        policy.get_action_and_value(
            obs,
            masks=masks,
            deterministic=True,
        semantic_state=_empty_semantic_state(obs.shape[0]))
    )

    batch_size = obs.shape[0]

    advantages = torch.linspace(
        -1.0, 1.0, batch_size
    )

    returns = old_values.detach() + advantages

    # 🧠 Executa a loss usada pelo treinamento PPO.
    result = ppo.compute_loss(
        obs=obs,
        actions=actions,
        old_logprobs=old_logprobs.detach(),
        old_values=old_values.detach(),
        advantages=advantages,
        returns=returns,
        masks=masks,
        semantic_state=_empty_semantic_state(batch_size),
    )

    loss = result[0]

    assert torch.isfinite(loss)

    # 🔙 Confirma que a loss permite backpropagation.
    optimizer.zero_grad(set_to_none=True)
    loss.backward()

    gradients = [
        parameter.grad
        for parameter in policy.parameters()
        if parameter.grad is not None
    ]

    assert gradients
    assert all(torch.isfinite(grad).all() for grad in gradients)

    # 🔧 Confirma que o otimizador consegue atualizar os pesos.
    optimizer.step()

def test_sampled_actions_are_valid_and_numerically_stable():
    torch.manual_seed(2026)

    obs, masks, _ = create_test_batch()

    # 🔀 Torna algumas escolhas não determinísticas.
    masks["shop_mask"][0, 1] = True
    masks["bench_move_source_mask"][1, 3] = True
    masks["bench_to_board_target_masks"][1, 3, 16] = True
    masks["board_source_mask"][2, 8] = True
    masks["board_move_target_masks"][2, 8, 17] = True
    masks["bench_source_mask"][3, 6] = True

    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    )
    policy.eval()

    # 🔎 Toda decisão condicional precisa ter uma opção válida.
    assert masks["type_mask"].any(dim=1).all()
    assert masks["shop_mask"][0].any()
    assert masks["bench_move_source_mask"][1].any()
    assert masks["board_source_mask"][2].any()
    assert masks["bench_source_mask"][3].any()

    with torch.no_grad():
        for _ in range(100):
            actions, logprobs, entropy, values = (
                policy.get_action_and_value(
                    obs,
                    masks=masks,
                    deterministic=False,
                semantic_state=_empty_semantic_state(obs.shape[0]))
            )

            # 📊 Nenhum resultado numérico inválido.
            assert torch.isfinite(logprobs).all()
            assert torch.isfinite(entropy).all()
            assert torch.isfinite(values).all()

            # 🛒 BUY
            assert masks["shop_mask"][0, actions[0, 1]]

            # 🪑 MOVE_BENCH: origem e destino correspondentes.
            bench_source = actions[1, 2].item()
            bench_target = actions[1, 3].item()

            assert masks["bench_move_source_mask"][1, bench_source]
            assert masks[
                "bench_to_board_target_masks"
            ][1, bench_source, bench_target]

            # ♟️ MOVE_BOARD: origem e destino correspondentes.
            board_source = actions[2, 4].item()
            board_target = actions[2, 5].item()

            assert masks["board_source_mask"][2, board_source]
            assert masks[
                "board_move_target_masks"
            ][2, board_source, board_target]

            # 💰 SELL
            assert masks["bench_source_mask"][3, actions[3, 2]]

def test_full_ppo_update_with_conditional_masks():
    import torch
    from ppo import PPOTrainer
    from rollout import RolloutBuffer

    torch.manual_seed(2026)

    # 🎮 Prepara experiências com diferentes tipos de ação.
    obs, masks, _ = create_test_batch()
    batch_size = obs.shape[0]

    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    )

    optimizer = torch.optim.Adam(
        policy.parameters(),
        lr=3e-4,
    )

    class TestWriter:
        def add_scalar(self, *args, **kwargs):
            pass

    ppo = PPOTrainer(
        policy=policy,
        optimizer=optimizer,
        writer=TestWriter(),
        target_kl=100.0,
    )

    # 📦 Coleta as experiências usando a própria política.
    with torch.no_grad():
        actions, logprobs, _, values = (
            policy.get_action_and_value(
                obs,
                masks=masks,
                deterministic=True,
            semantic_state=_empty_semantic_state(obs.shape[0]))
        )

    rollout = RolloutBuffer(
        num_steps=1,
        num_envs=batch_size,
        obs_dim=1,
        action_dim=actions.shape[-1],
        device="cpu",
        recurrent_hidden_size=policy.recurrent_hidden_size,
    )

    rewards = torch.arange(
        batch_size,
        dtype=torch.float32,
    )

    dones = torch.ones(batch_size)

    rollout.add(
        obs=obs,
        actions=actions,
        logprobs=logprobs.detach(),
        rewards=rewards,
        dones=dones,
        values=values.detach().reshape(-1),
        masks_dict=PackedActionMaskViews(torch.cat(
            [masks[name].reshape(batch_size, -1) for name in MASK_SHAPES], dim=1
        )),
        semantic_state=_empty_semantic_state(batch_size),
    )

    rollout.compute_returns_and_advantages(
        next_value=torch.zeros(batch_size),
        next_done=dones,
    )

    # 💾 Guarda os pesos antes da atualização.
    params_before = [
        parameter.detach().clone()
        for parameter in policy.parameters()
    ]

    # 🚀 Executa o fluxo real de atualização do PPO.
    ppo.update(
        rollout,
        batch_size=batch_size,
        epochs=1,
    )

    # ✅ Confirma que os parâmetros continuam válidos.
    params_after = list(policy.parameters())

    assert all(
        torch.isfinite(parameter).all()
        for parameter in params_after
    )

    # 🔧 Confirma que pelo menos algum peso foi atualizado.
    assert any(
        not torch.equal(before, after.detach())
        for before, after in zip(params_before, params_after)
    )

import pytest


def test_empty_action_mask_raises_error():
    logits = torch.zeros(2, 5)
    mask = torch.zeros(2, 5, dtype=torch.bool)

    with pytest.raises(ValueError, match="sem opções válidas"):
        TFTPolicy._mask_logits(logits, mask)


def test_evaluate_actions_rejects_masked_action():
    obs, masks, _ = create_test_batch()

    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    )

    with torch.no_grad():
        actions, _, _, _ = policy.get_action_and_value(
            obs,
            masks=masks,
            deterministic=True,
        semantic_state=_empty_semantic_state(obs.shape[0]))

    # 🛒 O slot 2 é permitido; o slot 1 não.
    actions[0, 1] = 1

    with pytest.raises(ValueError, match="shop_slot"):
        policy.evaluate_actions(obs, actions, masks, semantic_state=_empty_semantic_state(obs.shape[0]))

def test_item_masks_survive_rollout_and_ppo_minibatch_evaluation():
    torch.manual_seed(81)
    obs = torch.zeros(2, 1, dtype=torch.float32)
    masks = {
        "type_mask": torch.zeros(2, 9, dtype=torch.bool),
        "shop_mask": torch.ones(2, 5, dtype=torch.bool),
        "bench_source_mask": torch.ones(2, 9, dtype=torch.bool),
        "board_target_mask": torch.ones(2, 28, dtype=torch.bool),
        "board_source_mask": torch.ones(2, 28, dtype=torch.bool),
        "board_move_target_masks": torch.ones(2, 28, 28, dtype=torch.bool),
        "bench_move_source_mask": torch.ones(2, 9, dtype=torch.bool),
        "bench_to_board_target_masks": torch.ones(2, 9, 28, dtype=torch.bool),
        "item_inventory_mask": torch.zeros(2, 9, dtype=torch.bool),
        "item_component_first_mask": torch.zeros(2, 10, dtype=torch.bool),
        "item_component_pair_masks": torch.zeros(2, 10, 10, dtype=torch.bool),
        "item_target_mask": torch.zeros(2, 37, dtype=torch.bool),
    }
    masks["type_mask"][0, 7] = True
    masks["type_mask"][1, 8] = True
    masks["item_inventory_mask"][0, 4] = True
    masks["item_target_mask"][0, 36] = True
    masks["item_component_first_mask"][1, 9] = True
    masks["item_component_pair_masks"][1, 9, 3] = True
    masks["item_target_mask"][1, 35] = True

    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)
    policy.eval()
    actions, logprobs, _, values = policy.get_action_and_value(
        obs, masks=masks, deterministic=True
    , semantic_state=_empty_semantic_state(obs.shape[0]))

    rollout = RolloutBuffer(
        num_steps=1,
        num_envs=2,
        obs_dim=1,
        action_dim=Trainer.ACTION_DIM,
        device="cpu",
    )
    rollout.add(
        obs,
        actions,
        logprobs,
        torch.zeros(2),
        torch.zeros(2),
        values,
        PackedActionMaskViews(torch.cat(
            [masks[name].reshape(2, -1) for name in MASK_SHAPES], dim=1
        )),
        semantic_state=_empty_semantic_state(2),
        optimization_valid=torch.ones(2, dtype=torch.bool),
    )

    batch = next(rollout.get_batches(batch_size=2))
    # RolloutBuffer shuffles valid transition indices; compare the rows as
    # a set so the test validates preservation without assuming row order.
    def sorted_rows(tensor):
        return sorted(row.contiguous().numpy().tobytes() for row in tensor)

    assert sorted_rows(batch["masks"]["item_inventory_mask"]) == sorted_rows(
        masks["item_inventory_mask"]
    )
    assert sorted_rows(batch["masks"]["item_component_pair_masks"]) == sorted_rows(
        masks["item_component_pair_masks"]
    )
    assert sorted_rows(batch["masks"]["item_target_mask"]) == sorted_rows(
        masks["item_target_mask"]
    )

    evaluated, _, _ = policy.evaluate_actions(
        batch["obs"], batch["actions"], batch["masks"]
    , semantic_state=batch["semantic_state"])
    assert torch.allclose(batch["logprobs"], evaluated, atol=1e-5, rtol=1e-5)


def test_evaluation_rejects_legacy_bench_mask_fallbacks():
    obs, masks, _ = create_test_batch()
    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    )
    with torch.no_grad():
        actions, _, _, _ = policy.get_action_and_value(
            obs, masks=masks, deterministic=True
        , semantic_state=_empty_semantic_state(obs.shape[0]))

    missing_source = dict(masks)
    missing_source.pop("bench_move_source_mask")
    with pytest.raises(ValueError, match="bench_move_source_mask"):
        policy.evaluate_actions(obs, actions, missing_source, semantic_state=_empty_semantic_state(obs.shape[0]))

    missing_target = dict(masks)
    missing_target.pop("bench_to_board_target_masks")
    with pytest.raises(ValueError, match="bench_to_board_target_masks"):
        policy.evaluate_actions(obs, actions, missing_target, semantic_state=_empty_semantic_state(obs.shape[0]))


def test_policy_rejects_missing_native_mask_snapshot_for_collection_and_replay():
    obs, masks, _ = create_test_batch()
    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)

    with torch.no_grad():
        try:
            policy.get_action_and_value(obs, masks=None, semantic_state=_empty_semantic_state(obs.shape[0]))
        except ValueError as exc:
            assert "ausentes" in str(exc)
        else:
            raise AssertionError("Coleta aceitou action masks ausentes.")

        actions = torch.zeros((obs.shape[0], 6), dtype=torch.long)
        try:
            policy.evaluate_actions(obs, actions, masks=None, semantic_state=_empty_semantic_state(obs.shape[0]))
        except ValueError as exc:
            assert "ausentes" in str(exc)
        else:
            raise AssertionError("Replay aceitou action masks ausentes.")


def test_policy_rejects_incomplete_wrong_shape_and_non_boolean_mask_bundles():
    obs, masks, _ = create_test_batch()
    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)

    incomplete = dict(masks)
    del incomplete["item_target_mask"]
    try:
        policy.get_action_and_value(obs, masks=incomplete, semantic_state=_empty_semantic_state(obs.shape[0]))
    except ValueError as exc:
        assert "item_target_mask" in str(exc)
    else:
        raise AssertionError("Coleta aceitou bundle incompleto.")

    wrong_shape = dict(masks)
    wrong_shape["shop_mask"] = torch.ones((obs.shape[0], 4), dtype=torch.bool)
    try:
        policy.get_action_and_value(obs, masks=wrong_shape, semantic_state=_empty_semantic_state(obs.shape[0]))
    except ValueError as exc:
        assert "shop_mask" in str(exc)
    else:
        raise AssertionError("Coleta aceitou shape divergente.")

    wrong_dtype = dict(masks)
    wrong_dtype["shop_mask"] = wrong_dtype["shop_mask"].float()
    try:
        policy.get_action_and_value(obs, masks=wrong_dtype, semantic_state=_empty_semantic_state(obs.shape[0]))
    except TypeError as exc:
        assert "torch.bool" in str(exc)
    else:
        raise AssertionError("Coleta aceitou máscara fora do dtype canônico.")


def test_critic_receives_exact_mask_side_input():
    torch.manual_seed(20261118)
    obs, masks, _ = create_test_batch()
    policy = TFTPolicy(
        obs_dim=1,
        action_dims=Trainer.ACTION_DIMS,
        hidden_size=32,
        
    ).eval()

    # Make the independent mask path observable without changing actor logits.
    with torch.no_grad():
        policy.critic_mask_encoder.weight.fill_(0.01)
        policy.value_head.weight[:, 32:] = 0.01

    changed_masks = {name: value.clone() for name, value in masks.items()}
    changed_masks["type_mask"][0, 1] = True
    with torch.no_grad():
        original_values = policy.get_value(obs, masks=masks, semantic_state=_empty_semantic_state(obs.shape[0]))
        changed_values = policy.get_value(obs, masks=changed_masks, semantic_state=_empty_semantic_state(obs.shape[0]))
    assert not torch.allclose(original_values, changed_values)



def test_critic_mask_checkpoint_contract_is_versioned_and_rejects_drift():
    from action_contract import (
        build_critic_mask_input_checkpoint_contract,
        validate_critic_mask_input_checkpoint_contract,
    )

    contract = build_critic_mask_input_checkpoint_contract()
    validate_critic_mask_input_checkpoint_contract(contract)

    incompatible = dict(contract)
    incompatible["sha256"] = "0" * 64
    try:
        validate_critic_mask_input_checkpoint_contract(incompatible)
    except ValueError:
        pass
    else:
        raise AssertionError("Critic mask input contract drift must be rejected.")



@pytest.mark.parametrize(("mask_name", "shape"), list(MASK_SHAPES.items()))
def test_every_action_mask_family_fails_closed_when_its_row_is_empty(mask_name, shape):
    logits = torch.zeros((1, *shape), dtype=torch.float32)
    mask = torch.zeros((1, *shape), dtype=torch.bool)
    with pytest.raises(ValueError, match="sem opções válidas"):
        TFTPolicy._mask_logits(logits, mask)


def test_masked_action_parameter_is_rejected_during_ppo_evaluation():
    obs = torch.zeros(1, 1, dtype=torch.float32)
    masks = {
        "type_mask": torch.zeros(1, 9, dtype=torch.bool),
        "shop_mask": torch.zeros(1, 5, dtype=torch.bool),
        "bench_source_mask": torch.zeros(1, 9, dtype=torch.bool),
        "board_target_mask": torch.zeros(1, 28, dtype=torch.bool),
        "board_source_mask": torch.zeros(1, 28, dtype=torch.bool),
        "board_move_target_masks": torch.zeros(1, 28, 28, dtype=torch.bool),
        "bench_move_source_mask": torch.zeros(1, 9, dtype=torch.bool),
        "bench_to_board_target_masks": torch.zeros(1, 9, 28, dtype=torch.bool),
        "item_inventory_mask": torch.zeros(1, 9, dtype=torch.bool),
        "item_component_first_mask": torch.zeros(1, 10, dtype=torch.bool),
        "item_component_pair_masks": torch.zeros(1, 10, 10, dtype=torch.bool),
        "item_target_mask": torch.zeros(1, 37, dtype=torch.bool),
    }
    masks["type_mask"][0, 0] = True
    masks["shop_mask"][0, 1] = True
    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)
    invalid_action = torch.tensor([[0, 2, 0, 0, 0, 0]], dtype=torch.long)
    with pytest.raises(ValueError, match="bloqueada pela máscara"):
        policy.evaluate_actions(obs, invalid_action, masks, semantic_state=_empty_semantic_state(obs.shape[0]))



def test_collection_can_skip_entropy_without_constructing_entropy_values(monkeypatch):
    from torch.distributions import Categorical

    obs, masks, _ = create_test_batch()
    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)
    semantic_state = _empty_semantic_state(obs.shape[0])

    def unexpected_entropy(self):
        raise AssertionError("collection should not calculate entropy when disabled")

    monkeypatch.setattr(Categorical, "entropy", unexpected_entropy)
    actions, logprobs, entropy, values = policy.get_action_and_value(
        obs,
        masks=masks,
        deterministic=True,
        semantic_state=semantic_state,
        compute_entropy=False,
    )

    assert actions.shape == (obs.shape[0], 6)
    assert torch.isfinite(logprobs).all()
    assert torch.equal(entropy, torch.zeros_like(logprobs))
    assert torch.isfinite(values).all()


def test_ppo_replay_can_skip_entropy_when_loss_does_not_consume_it(monkeypatch):
    from torch.distributions import Categorical

    obs, masks, _ = create_test_batch()
    policy = TFTPolicy(obs_dim=1, action_dims=Trainer.ACTION_DIMS, hidden_size=32)
    semantic_state = _empty_semantic_state(obs.shape[0])
    with torch.no_grad():
        actions, _, _, _ = policy.get_action_and_value(
            obs,
            masks=masks,
            deterministic=True,
            semantic_state=semantic_state,
            compute_entropy=False,
        )

    def unexpected_entropy(self):
        raise AssertionError("replay should not calculate entropy when disabled")

    monkeypatch.setattr(Categorical, "entropy", unexpected_entropy)
    logprobs, entropy, values = policy.evaluate_actions(
        obs,
        actions,
        masks,
        semantic_state=semantic_state,
        compute_entropy=False,
    )

    assert torch.isfinite(logprobs).all()
    assert torch.equal(entropy, torch.zeros_like(logprobs))
    assert torch.isfinite(values).all()
