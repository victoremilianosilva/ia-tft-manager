import pytest

from viewer.positioning_context import assess_positioning_context


@pytest.mark.parametrize("role", ["tank", "carry", "melee", "ranged"])
def test_complete_phase_and_threat_evidence_classifies_the_exact_slot(role):
    unit = {"role": role, "attack_range": 4 if role == "ranged" else 1}
    state = {
        "positioning_context": {
            "schema_version": 1,
            "phase": "planning",
            "threat_coverage_complete": True,
            "threatened_board_slots": [17],
            "evidence_source": "native_threat_projection",
        }
    }
    result = assess_positioning_context(unit, 17, state)
    assert result["status"] == "threatened"
    assert result["threatened"] is True
    assert result["phase"] == "planning"
    assert result["attack_range"] == unit["attack_range"]


def test_complete_threat_map_can_confirm_slot_is_not_directly_threatened():
    result = assess_positioning_context(
        {"attack_range": 4},
        24,
        {"positioning_context": {
            "schema_version": 1, "phase": "combat",
            "threat_coverage_complete": True, "threatened_board_slots": [],
        }},
    )
    assert result["status"] == "clear"
    assert result["threatened"] is False


@pytest.mark.parametrize(
    "context,reason",
    [
        (None, "positioning_threat_context_unavailable"),
        ({"schema_version": 1, "phase": "combat", "threat_coverage_complete": False,
          "threatened_board_slots": [17]}, "threat_coverage_incomplete"),
        ({"schema_version": 1, "phase": "combat", "threat_coverage_complete": True},
         "threatened_slots_unavailable"),
        ({"schema_version": 1, "phase": "combat", "threat_coverage_complete": True,
          "threatened_board_slots": [28]}, "threatened_slots_invalid"),
    ],
)
def test_missing_or_invalid_threat_evidence_is_inconclusive(context, reason):
    state = {} if context is None else {"positioning_context": context}
    result = assess_positioning_context({"attack_range": 3}, 17, state)
    assert result["status"] == "inconclusive"
    assert result["reason"] == reason


def test_phase_and_attack_range_are_required_even_with_threat_map():
    context = {
        "schema_version": 1, "phase": "planning",
        "threat_coverage_complete": True, "threatened_board_slots": [17],
    }
    assert assess_positioning_context({}, 17, {"positioning_context": context})["status"] == "inconclusive"
    context.pop("phase")
    assert assess_positioning_context({"attack_range": 3}, 17, {"positioning_context": context})["status"] == "inconclusive"
