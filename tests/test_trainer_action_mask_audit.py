import numpy as np
import torch

from trainer import Trainer


def test_flatten_vector_preserves_native_bool_dones_as_a_zero_copy_view():
    trainer = Trainer.__new__(Trainer)
    trainer.num_envs = 2
    trainer.num_agents = 16

    native_dones = np.zeros((2, 8), dtype=np.bool_)
    native_dones[1, 3] = True
    flattened = trainer._flatten_native_agent_vector(
        native_dones, "player_dones", dtype=np.bool_
    )

    assert flattened.dtype == np.bool_
    assert flattened.shape == (16,)
    assert flattened[11]
    assert np.shares_memory(flattened, native_dones)


def test_native_agent_vector_rejects_dtype_conversion_and_noncontiguous_carriers():
    trainer = Trainer.__new__(Trainer)
    trainer.num_envs = 2
    trainer.num_agents = 16

    with np.testing.assert_raises(TypeError):
        trainer._flatten_native_agent_vector(
            np.zeros((2, 8), dtype=np.int64),
            "rewards",
            dtype=np.float32,
        )

    noncontiguous = np.zeros((2, 16), dtype=np.float32)[:, ::2]
    assert noncontiguous.shape == (2, 8)
    assert not noncontiguous.flags.c_contiguous
    with np.testing.assert_raises(ValueError):
        trainer._flatten_native_agent_vector(
            noncontiguous,
            "rewards",
            dtype=np.float32,
        )
