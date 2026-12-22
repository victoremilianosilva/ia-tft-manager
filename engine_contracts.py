"""Enums de contrato entre o PPO Python e a engine nativa C++.

Este módulo contém apenas IDs estáveis da API. Regras de jogo, máscaras,
recompensas e estado da partida pertencem à engine C++.
"""
from enum import IntEnum

PLAYERS_PER_LOBBY = 8


class ActionType(IntEnum):
    BUY = 0
    REROLL = 1
    BUY_XP = 2
    MOVE_BENCH = 3
    MOVE_BOARD = 4
    SELL = 5
    PASS = 6
    EQUIP_FROM_INVENTORY = 7
    CRAFT_AND_EQUIP = 8
