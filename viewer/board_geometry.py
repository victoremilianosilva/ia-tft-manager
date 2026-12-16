"""Validated 4x7 board coordinates and fail-closed orientation evidence."""
from __future__ import annotations
from collections.abc import Mapping, Sequence

BOARD_ROWS = 4
BOARD_COLUMNS = 7
BOARD_SLOTS = 28
BOARD_GEOMETRY_ID = "tft.board-grid.rectangular-4x7"
BOARD_GEOMETRY_VERSION = 1
BOARD_POSITION_FORMULA = "row=slot/7;column=slot%7"
BOARD_ORIENTATION_CONTRACT_ID = "tft.board-orientation"
BOARD_ORIENTATION_CONTRACT_VERSION = 1


def slot_to_coordinates(slot: int) -> tuple[int, int]:
    """Convert a row-major slot into zero-based (row, column)."""
    if isinstance(slot, bool) or not isinstance(slot, int) or not 0 <= slot < BOARD_SLOTS:
        raise ValueError("board slot must be an integer in [0, 27]")
    return divmod(slot, BOARD_COLUMNS)


def coordinates_to_slot(row: int, column: int) -> int:
    """Convert zero-based coordinates into a row-major slot."""
    if (isinstance(row, bool) or not isinstance(row, int)
            or isinstance(column, bool) or not isinstance(column, int)
            or not 0 <= row < BOARD_ROWS or not 0 <= column < BOARD_COLUMNS):
        raise ValueError("board coordinates must be inside the 4x7 grid")
    return row * BOARD_COLUMNS + column


def validate_geometry_contract(snapshot: Mapping) -> bool:
    """Validate the explicit native 4x7 row-major geometry declaration."""
    return bool(
        isinstance(snapshot, Mapping)
        and snapshot.get("board_geometry_id") == BOARD_GEOMETRY_ID
        and type(snapshot.get("board_geometry_version")) is int
        and snapshot.get("board_geometry_version") == BOARD_GEOMETRY_VERSION
        and type(snapshot.get("board_rows")) is int
        and snapshot.get("board_rows") == BOARD_ROWS
        and type(snapshot.get("board_columns")) is int
        and snapshot.get("board_columns") == BOARD_COLUMNS
        and snapshot.get("board_position_formula") == BOARD_POSITION_FORMULA
    )



MATCHUP_ORIENTATION_CONTRACT_ID = "tft.matchup-board-orientation"
MATCHUP_ORIENTATION_CONTRACT_VERSION = 1
IDENTITY_TRANSFORM = "identity"
MIRROR_COLUMNS_TRANSFORM = "mirror_columns"


def transform_coordinates(row: int, column: int, transform_id: str) -> tuple[int, int]:
    """Map local board coordinates into the shared combat coordinate frame."""
    if not (0 <= row < BOARD_ROWS and 0 <= column < BOARD_COLUMNS):
        raise ValueError("board coordinates must be inside the 4x7 grid")
    if transform_id == IDENTITY_TRANSFORM:
        return row, column
    if transform_id == MIRROR_COLUMNS_TRANSFORM:
        return row, BOARD_COLUMNS - 1 - column
    raise ValueError("unsupported or unavailable board transform")


def transform_slot(slot: int, transform_id: str) -> int:
    row, column = slot_to_coordinates(slot)
    transformed_row, transformed_column = transform_coordinates(row, column, transform_id)
    return coordinates_to_slot(transformed_row, transformed_column)


def validate_matchup_orientation(player: Mapping, opponent: Mapping) -> bool:
    """Require reciprocal pairing identity and the exact native side transform."""
    if not isinstance(player, Mapping) or not isinstance(opponent, Mapping):
        return False
    player_id = player.get("player_id")
    opponent_id = player.get("opponent_id")
    side = player.get("matchup_side")
    opponent_side = opponent.get("matchup_side")
    expected_transform = IDENTITY_TRANSFORM if side == 0 else MIRROR_COLUMNS_TRANSFORM
    expected_opponent_transform = (
        IDENTITY_TRANSFORM if opponent_side == 0 else MIRROR_COLUMNS_TRANSFORM
    )
    return bool(
        type(player_id) is int and type(opponent_id) is int
        and opponent.get("player_id") == opponent_id
        and opponent.get("opponent_id") == player_id
        and isinstance(player.get("matchup_id"), str) and player.get("matchup_id")
        and player.get("matchup_id") == opponent.get("matchup_id")
        and type(side) is int and side in (0, 1)
        and type(opponent_side) is int and opponent_side in (0, 1)
        and side != opponent_side
        and player.get("board_transform_id") == expected_transform
        and opponent.get("board_transform_id") == expected_opponent_transform
        and type(player.get("matchup_round")) is int
        and player.get("matchup_round") > 0
        and player.get("matchup_round") == opponent.get("matchup_round")
        and type(player.get("matchup_sequence")) is int
        and player.get("matchup_sequence") > 0
        and player.get("matchup_sequence") == opponent.get("matchup_sequence")
    )


def frontline_rows_from_state(state: Mapping) -> tuple[int, ...] | None:
    """Resolve native front rows from validated geometry and engine semantics.

    Native PositioningEngine scores tanks/fighters toward lower row indices;
    BoardEvaluation treats rows 0-1 as the frontline region. The geometry
    contract must be validated before applying that native convention.
    """
    if not isinstance(state, Mapping):
        return None
    snapshot = state.get("native_state_snapshot", state)
    if not isinstance(snapshot, Mapping) or not validate_geometry_contract(snapshot):
        return None
    return (0, 1)
