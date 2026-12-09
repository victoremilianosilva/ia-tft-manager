from semantic_observation import UNIT_INTENT_UNKNOWN, _unit_priority_features


def test_missing_unit_priority_is_unknown_not_keep():
    features = _unit_priority_features({}, 42)

    assert features[1] == UNIT_INTENT_UNKNOWN
    assert features[1] != 0  # KEEP is the explicit planner value zero.


def test_missing_champion_identity_is_unknown_not_keep():
    features = _unit_priority_features({}, None)

    assert features[1] == UNIT_INTENT_UNKNOWN


def test_explicit_keep_intent_is_preserved():
    features = _unit_priority_features({42: (75, 0, 0.9, 0, False)}, 42)

    assert features[1] == 0


def test_explicit_hold_and_sell_candidate_intents_are_preserved():
    priorities = {
        42: (25, 4, 0.6, 0, False),
        43: (5, 5, 0.8, 0, False),
    }

    assert _unit_priority_features(priorities, 42)[1] == 4
    assert _unit_priority_features(priorities, 43)[1] == 5
