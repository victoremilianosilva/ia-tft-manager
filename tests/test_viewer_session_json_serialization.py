import json

import numpy as np

from viewer.session import ViewerSession


def test_viewer_snapshot_normalizes_numpy_values_for_json_metadata():
    session = ViewerSession()
    session.public_state = {
        "round": np.int64(3),
        "stage": np.int32(2),
        "ranking": np.asarray([2, 1], dtype=np.int64),
        "players": [{"player_id": np.int64(0), "health": np.asarray([72.0, 68.0])}],
    }
    session.audit_snapshot = {
        "players": [{"player_id": np.int64(0), "board_power": np.float32(12.5)}],
    }

    snapshot = session._snapshot_for_event()
    encoded = json.dumps(snapshot, ensure_ascii=False)

    assert json.loads(encoded) == {
        "round": 3,
        "stage": 2,
        "finished": False,
        "ranking": [2, 1],
        "winner_id": None,
        "players": [{"player_id": 0, "health": [72.0, 68.0]}],
        "audit_players": [{"player_id": 0, "board_power": 12.5}],
    }
