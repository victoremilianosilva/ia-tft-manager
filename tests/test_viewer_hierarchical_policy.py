import json

import torch

from viewer.session import _viewer_composition_candidate_inputs


def _candidate_set():
    return {
        "schema_version": 1,
        "match_id": 91,
        "player_id": 2,
        "round": 7,
        "source_sequence": 14,
        "valid": True,
        "options": [{
            "composition_identity": "native:TraitA",
            "direction": "TraitA",
            "candidate_unit_ids": [17, 18],
            "anchor_value": 40.0,
            "transition_cost": 0.25,
            "contestation": 2.1,
            "reusable_owned_units": 3,
            "shop_available": True,
            "anchor_unit": {
                "cost": 4,
                "star": 2,
                "copies_owned": 5,
                "on_board": True,
                "on_bench": False,
                "is_core": True,
                "board_contribution": 0.7,
                "composition_fit": 0.8,
                "item_fit": 0.6,
                "item_fit_available": True,
                "item_fit_uncertainty": 0.1,
            },
        }],
    }


def _semantic_identity(source_sequence=14):
    return {
        "identity": {
            "episode_id": 91,
            "player_id": 2,
            "round": 7,
            "strategic_owner_provenance": {
                "strategic_context_sequence": source_sequence,
            },
        }
    }


def test_viewer_composition_candidates_accept_only_fresh_native_sidecar():
    candidate_set = _candidate_set()
    native_player = {
        "strategic_state": {
            "composition_candidate_set_json": json.dumps(candidate_set),
        }
    }
    features, mask, identities, status = _viewer_composition_candidate_inputs(
        native_player, _semantic_identity(), torch.device("cpu")
    )

    assert status == "available"
    assert mask.shape == (1, 32)
    assert mask[0, 0]
    assert mask.sum().item() == 1
    assert identities[0] == "native:TraitA"
    assert features[0, 0, 0].item() == 0.8
    assert features[0, 0, 1].item() == 0.25
    assert features[0, 0, 5].item() == 0.8


def test_viewer_composition_candidates_reject_stale_sidecar_without_fallback():
    candidate_set = _candidate_set()
    native_player = {
        "strategic_state": {
            "composition_candidate_set_json": json.dumps(candidate_set),
        }
    }
    features, mask, identities, status = _viewer_composition_candidate_inputs(
        native_player, _semantic_identity(source_sequence=15), torch.device("cpu")
    )

    assert status == "stale_or_invalid"
    assert not mask.any()
    assert not features.any()
    assert identities == [None] * 32
