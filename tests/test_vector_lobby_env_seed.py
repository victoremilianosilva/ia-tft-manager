from pathlib import Path

import numpy as np
import pytest

from cpp_lobby_env import CppTFTLobbyWrapper, _NativeLobbyBatchManager
from vector_lobby_env import LobbyVectorEnv


def _make_vector(count, seed):
    item_catalog = Path(__file__).resolve().parents[1] / "data" / "itens.json"
    manager = _NativeLobbyBatchManager(count, seed, "", str(item_catalog))
    envs = [
        lambda index=index: CppTFTLobbyWrapper(
            seed=seed + index,
            item_catalog_path=str(item_catalog),
            native_engine=manager.engine(index),
        )
        for index in range(count)
    ]
    return LobbyVectorEnv(envs, batch_manager=manager), item_catalog


def test_vector_reset_offsets_seed_per_lobby():
    vector, item_catalog = _make_vector(3, 700)
    references = [
        CppTFTLobbyWrapper(seed=700 + index, item_catalog_path=str(item_catalog))
        for index in range(3)
    ]
    try:
        result = vector.reset(seed=700)
        reference_observations = np.stack([
            env.reset(seed=700 + index) for index, env in enumerate(references)
        ])
        assert result.shape == (3, 8, result.shape[-1])
        np.testing.assert_array_equal(result, reference_observations)
    finally:
        vector.close()
        for env in references:
            env.close()


def test_vector_reset_without_seed_uses_native_engine_defaults():
    vector, _ = _make_vector(2, 800)
    try:
        result = vector.reset()
        assert result.shape[0] == 2
        assert np.shares_memory(result, vector._last_native_batch.observations)
    finally:
        vector.close()


@pytest.mark.parametrize("seed", [-1, True, 1.5])
def test_vector_reset_rejects_invalid_seed(seed):
    vector, _ = _make_vector(1, 900)
    try:
        with pytest.raises(ValueError, match="seed"):
            vector.reset(seed=seed)
    finally:
        vector.close()


def test_vector_reset_rejects_seed_that_overflows_lobby_offsets():
    vector, _ = _make_vector(2, 1000)
    try:
        with pytest.raises(ValueError, match="uint32"):
            vector.reset(seed=0xFFFFFFFF)
    finally:
        vector.close()
