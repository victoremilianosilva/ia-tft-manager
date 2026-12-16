import pytest

from viewer.board_geometry import (
    BOARD_GEOMETRY_ID,
    BOARD_GEOMETRY_VERSION,
    coordinates_to_slot,
    frontline_rows_from_state,
    slot_to_coordinates,
    validate_geometry_contract,
)
from viewer.composition_plan import is_position_misplaced


@pytest.mark.parametrize("slot", range(28))
def test_all_board_slots_round_trip_through_row_major_coordinates(slot):
    row, column = slot_to_coordinates(slot)
    assert 0 <= row < 4
    assert 0 <= column < 7
    assert coordinates_to_slot(row, column) == slot


@pytest.mark.parametrize("slot", [-1, 28, True, 1.5, "1"])
def test_invalid_board_slots_are_rejected(slot):
    with pytest.raises(ValueError):
        slot_to_coordinates(slot)


@pytest.mark.parametrize(
    "row,column",
    [(-1, 0), (4, 0), (0, -1), (0, 7), (True, 0), (0, False)],
)
def test_invalid_coordinates_are_rejected(row, column):
    with pytest.raises(ValueError):
        coordinates_to_slot(row, column)


def test_native_geometry_contract_requires_exact_4x7_row_major_declaration():
    snapshot = {
        "board_geometry_id": BOARD_GEOMETRY_ID,
        "board_geometry_version": BOARD_GEOMETRY_VERSION,
        "board_rows": 4,
        "board_columns": 7,
        "board_position_formula": "row=slot/7;column=slot%7",
    }
    assert validate_geometry_contract(snapshot)
    snapshot["board_position_formula"] = "column=slot/4;row=slot%4"
    assert not validate_geometry_contract(snapshot)
    snapshot["board_position_formula"] = "row=slot/7;column=slot%7"
    snapshot["board_geometry_version"] = True
    assert not validate_geometry_contract(snapshot)


def test_frontline_is_inconclusive_without_native_geometry_contract():
    assert frontline_rows_from_state({"board": [{}] * 28}) is None


def test_frontline_uses_native_engine_row_orientation_after_geometry_validation():
    state = {
        "board_geometry_id": BOARD_GEOMETRY_ID,
        "board_geometry_version": BOARD_GEOMETRY_VERSION,
        "board_rows": 4,
        "board_columns": 7,
        "board_position_formula": "row=slot/7;column=slot%7",
    }
    assert frontline_rows_from_state(state) == (0, 1)


def test_frontline_resolves_from_wrapped_native_snapshot():
    state = {
        "native_state_snapshot": {
            "board_geometry_id": BOARD_GEOMETRY_ID,
            "board_geometry_version": BOARD_GEOMETRY_VERSION,
            "board_rows": 4,
            "board_columns": 7,
            "board_position_formula": "row=slot/7;column=slot%7",
        }
    }
    assert frontline_rows_from_state(state) == (0, 1)


@pytest.mark.parametrize(
    "contract",
    [
        {"board_geometry_id": BOARD_GEOMETRY_ID, "board_geometry_version": 1,
         "board_rows": 4, "board_columns": 7,
         "board_position_formula": "column=slot/4;row=slot%4"},
        {"board_geometry_id": BOARD_GEOMETRY_ID, "board_geometry_version": True,
         "board_rows": 4, "board_columns": 7,
         "board_position_formula": "row=slot/7;column=slot%7"},
        {"board_geometry_id": BOARD_GEOMETRY_ID, "board_geometry_version": 1,
         "board_rows": 7, "board_columns": 4,
         "board_position_formula": "row=slot/7;column=slot%7"},
    ],
)
def test_malformed_or_non_native_orientation_is_inconclusive(contract):
    assert frontline_rows_from_state({"board_orientation_contract": contract}) is None


def test_role_row_review_uses_explicit_frontline_rows_not_hard_coded_top_rows():
    tank = {"role_name": "tank", "combat_profile": {"is_tank": True}}
    carry = {"role_name": "carry", "combat_profile": {"is_carry": True}}
    frontline_rows = (2, 3)
    assert not is_position_misplaced(tank, 2, frontline_rows)
    assert is_position_misplaced(tank, 0, frontline_rows)
    assert is_position_misplaced(carry, 3, frontline_rows)
    assert not is_position_misplaced(carry, 0, frontline_rows)


def test_unknown_roles_are_not_flagged_even_with_valid_orientation():
    unknown = {"role_name": "unknown", "combat_profile": {}}
    assert not is_position_misplaced(unknown, 0, (0, 1))
