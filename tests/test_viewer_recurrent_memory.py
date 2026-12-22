import torch

from viewer.session import ViewerSession


def test_viewer_recurrent_memory_reset_is_scoped_to_one_player():
    session = ViewerSession()
    session.recurrent_states.fill_(3.0)
    session.recurrent_identity_by_player = [
        ("engine-a", "episode-a", player_id) for player_id in range(8)
    ]

    session._reset_player_recurrent_memory(3)

    assert torch.count_nonzero(session.recurrent_states[3]).item() == 0
    assert session.recurrent_identity_by_player[3] is None
    for player_id in (0, 1, 2, 4, 5, 6, 7):
        assert torch.all(session.recurrent_states[player_id] == 3.0)
        assert session.recurrent_identity_by_player[player_id] == (
            "engine-a", "episode-a", player_id
        )


def test_viewer_recurrent_memory_reset_can_be_reused_for_elimination_and_identity_change():
    session = ViewerSession()
    session.recurrent_states[0].fill_(1.0)
    session.recurrent_states[1].fill_(2.0)
    session.recurrent_identity_by_player[0] = ("engine-a", "episode-a", 0)
    session.recurrent_identity_by_player[1] = ("engine-a", "episode-a", 1)

    session._reset_player_recurrent_memory(0)
    session._reset_player_recurrent_memory(1)

    assert not session.recurrent_states.any()
    assert session.recurrent_identity_by_player == [None] * 8
