"""Validated 4x7 board coordinates and fail-closed orientation evidence."""
from __future__ import annotations
from collections.abc import Mapping, Sequence

BOARD_ROWS = 4
BOARD_COLUMNS = 7
BOARD_SLOTS = 28
BOARD_GEOMETRY_ID = "tft.board-grid.rectangular-4x7"
BOARD_GEOMETRY_VERSION = 1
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
        and snapshot.get("board_position_formula") == "row=slot/7;column=slot%7"
    )


def frontline_rows_from_state(state: Mapping) -> tuple[int, ...] | None:
    """Return frontline rows only when a versioned native contract proves them."""
    if not isinstance(state, Mapping):
        return None
    contract = state.get("board_orientation_contract")
    if not isinstance(contract, Mapping):
        return None
    rows = contract.get("frontline_rows")
    if (contract.get("contract_id") != BOARD_ORIENTATION_CONTRACT_ID
            or type(contract.get("contract_version")) is not int
            or contract.get("contract_version") != BOARD_ORIENTATION_CONTRACT_VERSION
            or contract.get("source") != "native_engine"
            or not isinstance(rows, Sequence) or isinstance(rows, (str, bytes))
            or len(rows) != 2):
        return None
    normalized = []
    for row in rows:
        if isinstance(row, bool) or not isinstance(row, int) or not 0 <= row < BOARD_ROWS:
            return None
        if row in normalized:
            return None
        normalized.append(row)
    return tuple(sorted(normalized))
