"""Vectorized, observation-only scenario matching for economic fine-tuning."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import torch

from semantic_observation import SEMANTIC_NUMERIC_DIM, SEMANTIC_STATE_CONTRACT_ID


@dataclass(frozen=True)
class ScenarioSpec:
    scenario_id: str
    title: str
    description: str
    stage_min: int = 1
    stage_max: int = 7
    gold_min: float = 0.0
    gold_max: float = 250.0
    level_min: float = 1.0
    level_max: float = 10.0
    hp_min: float = 1.0
    hp_max: float = 100.0
    trainable: bool = False
    objective: str = "monitor"
    win_streak_min: int = 0
    round_min: float = 1.0
    round_max: float = 42.0
    trainable_heads: tuple[str, ...] = ("type_head", "value_head")

    def to_dict(self) -> dict[str, Any]:
        value = asdict(self)
        value["trainable_heads"] = list(self.trainable_heads)
        return value


SCENARIOS: tuple[ScenarioSpec, ...] = (
    ScenarioSpec("critical_hp_high_gold", "HP crítico / reserva alta",
        "Treino histórico preservado: escolher compra útil, XP, roll ou PASS sob pressão real de vida.",
        stage_min=3, stage_max=7, gold_min=50, gold_max=250,
        level_min=1, level_max=10, hp_min=0, hp_max=30, trainable=True,
        objective="historico_estabilizacao_com_reward_nativo"),
    ScenarioSpec("late_game_high_gold_underleveled", "Fim de jogo / reserva alta / nível baixo",
        "Treino histórico preservado: converter reserva em força sem gastar indiscriminadamente.",
        stage_min=4, stage_max=5, gold_min=60, gold_max=250,
        level_min=1, level_max=7.99, hp_min=30.01, hp_max=100, trainable=True,
        objective="historico_conversao_tardia_com_reward_nativo", round_min=23, round_max=30),
    ScenarioSpec("econ_gold_reserve", "Reserva de ouro abaixo de 50",
        "Proteger breakpoints de juros até 50, mas comprar pares, upgrades e peças de composição com valor real.",
        stage_min=1, stage_max=7, gold_min=0, gold_max=49.99,
        level_min=1, level_max=10, hp_min=1, hp_max=100, trainable=True,
        objective="preservar_juros_e_comprar_unidades_uteis"),
    ScenarioSpec("econ_surplus_strong_board", "Excedente de ouro com tabuleiro forte",
        "Converter excedente acima de 50 em XP sem gastar indiscriminadamente.",
        stage_min=3, stage_max=7, gold_min=50.01, gold_max=250,
        level_min=1, level_max=10, hp_min=1, hp_max=100, trainable=True,
        objective="upar_com_excedente_sem_quebrar_reserva"),
    ScenarioSpec("stabilize_weak_board", "Tabuleiro sob pressão",
        "Sob pressão de vida, gastar seletivamente em XP, roll melhorado e peças que fortaleçam o tabuleiro.",
        stage_min=2, stage_max=7, gold_min=0, gold_max=250,
        level_min=1, level_max=10, hp_min=1, hp_max=65, trainable=True,
        objective="estabilizar_board_com_gasto_seletivo"),
    ScenarioSpec("fast8_strong_board", "Nível abaixo de 8 / reserva para XP",
        "Combinar economia, nível e XP sem assumir força de tabuleiro não validada pelo filtro.",
        stage_min=3, stage_max=7, gold_min=0, gold_max=250,
        level_min=6, level_max=7.99, hp_min=38.01, hp_max=100, trainable=True,
        objective="fast8_com_board_forte"),
    ScenarioSpec("all_in_emergency", "HP crítico / recursos disponíveis",
        "Em HP crítico, gastar o ouro restante em compras, roll melhorado, XP e implantação para tentar estabilizar imediatamente.",
        stage_min=3, stage_max=7, gold_min=0, gold_max=250,
        level_min=1, level_max=10, hp_min=0, hp_max=25, trainable=True,
        objective="all_in_para_sobreviver"),
    ScenarioSpec("slowroll_winstreak", "Progresso de upgrade / winstreak",
        "Padrão do exemplo Kha'Zix: buscar cópias úteis e gastar controladamente em nível, peças e implantação para prolongar a winstreak.",
        stage_min=3, stage_max=4, gold_min=30, gold_max=250,
        level_min=5, level_max=6.99, hp_min=38.01, hp_max=100, trainable=True,
        objective="slowroll_com_winstreak_e_gasto_controlado", win_streak_min=2),
)


def scenario_match_matrix(semantic_state):
    """Return factual global features and [scenario, player] matches on-device."""
    if (
        not isinstance(semantic_state, dict)
        or semantic_state.get("contract_id") != SEMANTIC_STATE_CONTRACT_ID
    ):
        raise ValueError("economic scenarios require the native semantic-state v8 contract")
    numeric = semantic_state.get("numeric")
    if (
        not isinstance(numeric, torch.Tensor)
        or numeric.ndim != 2
        or numeric.shape[1] != SEMANTIC_NUMERIC_DIM
        or numeric.dtype != torch.float32
    ):
        raise ValueError("economic scenarios require the native float32 v8 numeric carrier")

    selected = numeric[:, (0, 5, 6, 15, 16, 8, 9)]
    if not torch.isfinite(selected).all():
        raise ValueError("semantic scenario rows contain non-finite global features")
    features = torch.stack((
        (selected[:, 0] * 100.0).clamp(0.0, 100.0),
        (selected[:, 1] * 200.0).clamp(0.0, 200.0),
        (selected[:, 2] * 10.0).clamp(1.0, 10.0),
        (selected[:, 3] * 7.0).round().clamp(1.0, 7.0),
        (selected[:, 4] * 50.0).clamp(1.0, 50.0),
        (selected[:, 5] * 10.0).clamp_min(0.0),
        (selected[:, 6] * 10.0).clamp_min(0.0),
    ), dim=1)
    comparison_features = features[:, (3, 1, 2, 0, 4, 5)]
    lower = torch.tensor([
        (item.stage_min, item.gold_min, item.level_min, item.hp_min,
         item.round_min, item.win_streak_min) for item in SCENARIOS
    ], dtype=features.dtype, device=features.device)
    upper = torch.tensor([
        (item.stage_max, item.gold_max, item.level_max, item.hp_max,
         item.round_max, float("inf")) for item in SCENARIOS
    ], dtype=features.dtype, device=features.device)
    matches = (
        (comparison_features.unsqueeze(0) >= lower.unsqueeze(1))
        & (comparison_features.unsqueeze(0) <= upper.unsqueeze(1))
    ).all(dim=-1)
    return features, matches


def scenario_catalog() -> list[dict[str, Any]]:
    return [item.to_dict() for item in SCENARIOS]
