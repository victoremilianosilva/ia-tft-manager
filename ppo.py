import math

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

        # ============================================================
        # TENSORBOARD
        # ============================================================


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

        evaluated = self.policy.evaluate_actions(
            obs,
            actions,
            masks=masks,
            semantic_state=semantic_state,
            validate_semantic_finite=validate_semantic_finite,
            recurrent_state=recurrent_state,
            episode_start=episode_start,
            return_recurrent_state=obs.ndim == 3,
        )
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

        # ============================================================
        # METRICS
        # ============================================================

        with torch.no_grad():

            # --------------------------------------------------------
            # Approximate KL
            # --------------------------------------------------------

            # Estimador não negativo: E[(r - 1) - log(r)].
            # Mais estável que mean(old_logprob - new_logprob), que pode
            # ficar negativo por ruído amostral e mascarar divergência.
            approx_kl = (
                (ratio - 1.0) - logratio
            ).mean().clamp_min(0.0)

            # --------------------------------------------------------
            # Clip fraction
            # --------------------------------------------------------

            clip_fraction = (
                (
                    torch.abs(
                        ratio - 1.0
                    ) > self.clip_coef
                )
                .float()
                .mean()
            )

            # --------------------------------------------------------
            # Ratio médio
            # --------------------------------------------------------

            batch_ratio = ratio.mean()

        return (
            loss,
            pg_loss.detach(),
            v_loss.detach(),
            entropy_loss.detach(),
            approx_kl.detach(),
            clip_fraction.detach(),
            batch_ratio.detach()
        )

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

                (
                    loss,
                    pg_loss,
                    v_loss,
                    entropy_loss,
                    approx_kl,
                    clip_fraction,
                    batch_ratio
                ) = self.compute_loss(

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
