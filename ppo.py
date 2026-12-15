import math
from collections.abc import Mapping

import torch
import torch.nn.functional as F
def exponential_schedule_value(progress, initial, final, decay_rate=2.0):
    """Exponential decay normalized to reach `initial` at 0 and `final` at 1."""
    values = (progress, initial, final, decay_rate)
    if not all(math.isfinite(float(value)) for value in values):
        raise ValueError("Os parâmetros do schedule devem ser finitos.")
    if initial < final or final < 0.0 or decay_rate <= 0.0:
        raise ValueError("Esperado initial >= final >= 0 e decay_rate > 0.")

    progress = min(1.0, max(0.0, float(progress)))
    decay_end = math.exp(-float(decay_rate))
    decay = (math.exp(-float(decay_rate) * progress) - decay_end) / (1.0 - decay_end)
    return float(final + (initial - final) * decay)


class PPOTrainer:

    def __init__(
        self,
        policy,
        optimizer,
        writer=None,
        clip_coef=0.2,
        ent_coef=0.02,
        vf_coef=0.5,
        max_grad_norm=0.5,
        target_kl=0.02
    ):
        """
        PPO Trainer compatível com Self-Play.

        ================================================================
        SELF-PLAY
        ================================================================

        A policy é compartilhada entre todos os jogadores.

            Player 0 ─┐
            Player 1  │
            Player 2  │
            ...       ├──> mesma TFTPolicy
            Player 7  │
                      │
                      └──> PPOTrainer

        O RolloutBuffer transforma:

            lobbies × 8 jogadores

        em um batch de agentes.

        Portanto, este trainer não precisa conhecer diretamente
        o conceito de lobby.
        """

        self.policy = policy
        self.optimizer = optimizer

        # ============================================================
        # PPO CONFIG
        # ============================================================

        self.clip_coef = clip_coef
        self.ent_coef = ent_coef
        self.vf_coef = vf_coef

        self.max_grad_norm = max_grad_norm
        self.target_kl = target_kl
        if not 0.0 < float(clip_coef) < 1.0:
            raise ValueError("clip_coef deve estar entre 0 e 1.")
        if float(vf_coef) < 0.0 or float(max_grad_norm) <= 0.0:
            raise ValueError("vf_coef deve ser >= 0 e max_grad_norm deve ser > 0.")
        if target_kl is not None and float(target_kl) <= 0.0:
            raise ValueError("target_kl deve ser > 0 ou None.")
        if float(ent_coef) < 0.0:
            raise ValueError("ent_coef deve ser >= 0.")

        # Legacy `writer` argument is accepted but intentionally ignored.


    # =================================================================
    # PPO LOSS
    # =================================================================

    def compute_loss(
        self,
        obs,
        actions,
        old_logprobs,
        old_values,
        advantages,
        returns,
        masks,
        semantic_state=None,
        validate_semantic_finite=True,
        recurrent_state=None,
        episode_start=None,
        loss_mask=None,
        hierarchical_decision=None,
    ):
        """
        Calcula a loss PPO de um mini-batch.

        O batch pode conter experiências de vários jogadores,
        vários lobbies e vários rounds.

        A policy continua sendo compartilhada.
        """

        # ============================================================
        # POLICY EVALUATION
        # ============================================================

        evaluation_kwargs = {
            "masks": masks,
            "semantic_state": semantic_state,
            "validate_semantic_finite": validate_semantic_finite,
            "recurrent_state": recurrent_state,
            "episode_start": episode_start,
            "return_recurrent_state": obs.ndim == 3,
        }
        if hierarchical_decision is not None:
            evaluation_kwargs["return_recurrent_features"] = True
            # Strategy selection occurs before concrete action sampling at a
            # valid boundary. Replay the resulting active strategy exactly.
            evaluation_kwargs["active_strategies"] = hierarchical_decision.get(
                "active_strategies"
            )
            evaluation_kwargs["active_composition_features"] = hierarchical_decision.get(
                "active_composition_features"
            )
            evaluation_kwargs["active_target_levels"] = hierarchical_decision.get(
                "active_target_levels"
            )
        evaluated = self.policy.evaluate_actions(obs, actions, **evaluation_kwargs)
        new_logprob, entropy, new_values = evaluated[:3]

        # ============================================================
        # GARANTIR SHAPES
        # ============================================================

        new_values = new_values.reshape(-1)
        old_values = old_values.reshape(-1)

        old_logprobs = old_logprobs.reshape(-1)

        advantages = advantages.reshape(-1)
        returns = returns.reshape(-1)

        new_logprob = new_logprob.reshape(-1)
        entropy = entropy.reshape(-1)
        if loss_mask is not None:
            selected = loss_mask.reshape(-1).to(dtype=torch.bool)
            if not selected.any():
                raise ValueError("Recurrent PPO minibatch contains no optimization-valid rows")
            new_values = new_values[selected]
            old_values = old_values[selected]
            old_logprobs = old_logprobs[selected]
            advantages = advantages[selected]
            returns = returns[selected]
            new_logprob = new_logprob[selected]
            entropy = entropy[selected]

        # ============================================================
        # PPO RATIO
        # ============================================================

        logratio = (
            new_logprob
            - old_logprobs
        )

        ratio = logratio.exp()

        # ============================================================
        # POLICY LOSS
        # ============================================================

        pg_loss1 = (
            -advantages * ratio
        )

        pg_loss2 = (
            -advantages
            * torch.clamp(
                ratio,
                1.0 - self.clip_coef,
                1.0 + self.clip_coef
            )
        )

        pg_loss = torch.max(
            pg_loss1,
            pg_loss2
        ).mean()

        # ============================================================
        # VALUE CLIPPING
        # ============================================================

        value_pred_clipped = (
            old_values
            + torch.clamp(
                new_values - old_values,
                -self.clip_coef,
                self.clip_coef
            )
        )

        value_loss_unclipped = (
            returns - new_values
        ).pow(2)

        value_loss_clipped = (
            returns - value_pred_clipped
        ).pow(2)

        v_loss = (
            0.5
            * torch.max(
                value_loss_unclipped,
                value_loss_clipped
            ).mean()
        )

        # ============================================================
        # ENTROPY
        # ============================================================

        entropy_loss = entropy.mean()

        # ============================================================
        # TOTAL LOSS
        # ============================================================

        loss = (
            pg_loss
            - self.ent_coef * entropy_loss
            + self.vf_coef * v_loss
        )

        # Strategic decisions are sparse events on the same recurrent timeline.
        # Their advantages are normalized independently by RolloutBuffer and
        # their PPO ratio/entropy are reduced only over decision-valid rows.
        strategy_approx_kl = torch.zeros((), dtype=loss.dtype, device=loss.device)
        if hierarchical_decision is not None:
            decision_valid = hierarchical_decision.get("strategy_decision_valid")
            if not isinstance(decision_valid, torch.Tensor):
                raise TypeError("hierarchical decision minibatch requires a tensor decision mask")
            decision_valid = decision_valid.to(dtype=torch.bool)
            if bool(decision_valid.any()):
                evaluator = getattr(self.policy, "evaluate_strategy_actions", None)
                if not callable(evaluator):
                    raise RuntimeError(
                        "Rollout contains strategic decisions, but policy does not implement "
                        "evaluate_strategy_actions; add the PPO strategic head before optimizing them."
                    )
                strategic_recurrent_features = (
                    evaluated[4] if len(evaluated) > 4 else None
                )
                strategic = evaluator(
                    obs,
                    hierarchical_decision["strategy_actions"],
                    hierarchical_decision["strategy_masks"],
                    decision_valid=decision_valid,
                    previous_strategies=hierarchical_decision["previous_strategies"],
                    composition_plan_versions=hierarchical_decision["composition_plan_versions"],
                    target_levels=hierarchical_decision["target_levels"],
                    composition_plan_identities=hierarchical_decision["composition_plan_identities"],
                    semantic_state=semantic_state,
                    recurrent_state=recurrent_state,
                    episode_start=episode_start,
                    recurrent_features=strategic_recurrent_features,
                    strategy_context=hierarchical_decision.get("strategy_context"),
                    composition_actions=hierarchical_decision.get("composition_actions"),
                    composition_decision_valid=hierarchical_decision.get("composition_decision_valid"),
                    target_level_actions=hierarchical_decision.get("target_level_actions"),
                    target_level_decision_valid=hierarchical_decision.get("target_level_decision_valid"),
                    target_level_masks=hierarchical_decision.get("target_level_masks"),
                    active_composition_features=hierarchical_decision.get("active_composition_features"),
                )
                if not isinstance(strategic, Mapping):
                    raise TypeError("evaluate_strategy_actions must return a mapping")
                new_strategy_logprobs = strategic.get("logprobs")
                strategy_entropy = strategic.get("entropy")
                expected_shape = tuple(decision_valid.shape)
                if (
                    not isinstance(new_strategy_logprobs, torch.Tensor)
                    or tuple(new_strategy_logprobs.shape) != expected_shape
                    or not isinstance(strategy_entropy, torch.Tensor)
                    or tuple(strategy_entropy.shape) != expected_shape
                ):
                    raise ValueError(
                        "Strategic policy evaluation must return [time, agents] logprobs and entropy."
                    )
                old_strategy_logprobs = (
                    hierarchical_decision["strategy_logprobs"]
                    + hierarchical_decision.get(
                        "composition_logprobs",
                        torch.zeros_like(hierarchical_decision["strategy_logprobs"]),
                    )
                    + hierarchical_decision.get(
                        "target_level_logprobs",
                        torch.zeros_like(hierarchical_decision["strategy_logprobs"]),
                    )
                )
                strategy_advantages = hierarchical_decision["strategy_advantages"]
                if (
                    tuple(old_strategy_logprobs.shape) != expected_shape
                    or tuple(strategy_advantages.shape) != expected_shape
                ):
                    raise ValueError("Strategic PPO targets are not aligned with decision rows.")

                selected_old = old_strategy_logprobs[decision_valid]
                selected_new = new_strategy_logprobs[decision_valid]
                selected_advantages = strategy_advantages[decision_valid]
                selected_entropy = strategy_entropy[decision_valid]
                strategy_logratio = selected_new - selected_old
                strategy_ratio = strategy_logratio.exp()
                strategy_pg_loss = torch.maximum(
                    -selected_advantages * strategy_ratio,
                    -selected_advantages * torch.clamp(
                        strategy_ratio, 1.0 - self.clip_coef, 1.0 + self.clip_coef
                    ),
                ).mean()
                strategy_entropy_loss = selected_entropy.mean()
                loss = loss + strategy_pg_loss - self.ent_coef * strategy_entropy_loss
                with torch.no_grad():
                    strategy_approx_kl = (
                        (strategy_ratio - 1.0) - strategy_logratio
                    ).mean().clamp_min(0.0)

                # A policy may expose a dedicated strategic value estimate.
                # When absent, the existing shared critic/value loss remains
                # authoritative; no duplicate value objective is introduced.
                strategy_values = strategic.get("values")
                if strategy_values is not None:
                    if not isinstance(strategy_values, torch.Tensor) or tuple(strategy_values.shape) != expected_shape:
                        raise ValueError("Optional strategic values must match the decision timeline.")
                    strategy_returns = hierarchical_decision["strategy_returns"]
                    if tuple(strategy_returns.shape) != expected_shape:
                        raise ValueError("Strategic returns are not aligned with decision rows.")
                    selected_values = strategy_values[decision_valid]
                    selected_returns = strategy_returns[decision_valid]
                    strategy_value_loss = 0.5 * (selected_returns - selected_values).pow(2).mean()
                    loss = loss + self.vf_coef * strategy_value_loss

        # Approximate KL combines the independent action and strategic policy
        # distributions so early stopping protects both heads.
        with torch.no_grad():
            approx_kl = (
                (ratio - 1.0) - logratio
            ).mean().clamp_min(0.0) + strategy_approx_kl

        return loss, approx_kl

    # =================================================================
    # UPDATE
    # =================================================================

    def update(
        self,
        rollout,
        batch_size=256,
        epochs=4
    ):
        """
        Executa uma atualização PPO completa.

        ================================================================
        SELF-PLAY
        ================================================================

        O rollout pode conter:

            8 jogadores
            16 jogadores
            32 jogadores
            ...

        dependendo de quantos lobbies o Trainer estiver executando.

        O PPO não precisa saber a origem das experiências.
        """

        # ============================================================
        # VALIDAR ROLLOUT
        # ============================================================

        if rollout.ptr <= 0:
            print("⚠️ PPO Update ignorado: rollout vazio.")
            return {}
        if batch_size <= 0 or epochs <= 0:
            raise ValueError("batch_size e epochs devem ser > 0.")

        # ============================================================
        # NORMALIZAÇÃO DAS ADVANTAGES
        # ============================================================

        rollout.normalize_advantages()
        # ============================================================
        optimizer_steps = 0
        stop_early = False

        # PPO EPOCHS
        # ============================================================

        for epoch in range(epochs):

            if stop_early:
                break

            for batch in rollout.get_recurrent_batches(
                batch_size=batch_size,
                sequence_length=16,
            ):

                # ====================================================
                # COMPUTE LOSS
                # ====================================================

                loss, approx_kl = self.compute_loss(

                    batch["obs"],
                    batch["actions"],

                    batch["logprobs"],
                    batch["values"],

                    batch["advantages"],
                    batch["returns"],

                    batch["masks"],
                    semantic_state=batch["semantic_state"],
                    validate_semantic_finite=False,
                    recurrent_state=batch["recurrent_state"],
                    episode_start=batch["episode_start"],
                    loss_mask=batch["loss_mask"],
                    hierarchical_decision={
                        name: batch[name]
                        for name in (
                            "strategy_actions", "strategy_logprobs", "strategy_masks",
                            "strategy_context", "strategy_decision_valid", "active_strategies",
                            "previous_strategies", "composition_plan_identities",
                            "composition_plan_versions",
                            "target_levels", "plan_transition", "strategy_transition",
                            "strategy_advantages", "strategy_returns",
                            "composition_actions", "composition_logprobs",
                            "composition_logits", "composition_probabilities",
                            "composition_decision_valid", "active_composition_features",
                            "target_level_actions", "target_level_logprobs", "target_level_logits",
                            "target_level_probabilities", "target_level_masks",
                            "target_level_decision_valid", "active_target_levels",
                        )
                    },
                )


                # ====================================================
                # KL EARLY STOP — ANTES DO OPTIMIZER STEP
                # ====================================================
                # O minibatch que excede o limite não deve atualizar os pesos.
                # A checagem ocorre após avaliar a policy atual e antes do backward.
                if self.target_kl is not None and approx_kl.item() > self.target_kl:
                    stop_early = True
                    print(
                        f"🛑 PPO Early Stop | KL={approx_kl.item():.5f} "
                        f"> {self.target_kl:.5f}; minibatch ignorado"
                    )
                    break

                # ====================================================
                # SEGURANÇA NUMÉRICA
                # ====================================================

                if not torch.isfinite(loss):

                    print(
                        "⚠️ PPO: loss inválida. "
                        "Update interrompido."
                    )

                    stop_early = True
                    break

                # ====================================================
                # BACKPROP
                # ====================================================

                self.optimizer.zero_grad(
                    set_to_none=True
                )

                loss.backward()

                # ====================================================
                # GRADIENT CLIPPING
                # ====================================================

                grad_norm = torch.nn.utils.clip_grad_norm_(
                    self.policy.parameters(),
                    self.max_grad_norm,
                )

                self.optimizer.step()
                optimizer_steps += 1

                # ====================================================


        # ============================================================
        # UPDATE COUNTER
        # ============================================================

        return {"optimizer_steps": optimizer_steps}
