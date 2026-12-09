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
        # UPDATE COUNTER
        # ============================================================

        return {"optimizer_steps": optimizer_steps}
