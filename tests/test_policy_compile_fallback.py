import torch.nn as nn

from policy import TFTPolicy


def test_gru_compile_falls_back_to_eager_without_windows_cpp_compiler(monkeypatch, capsys):
    monkeypatch.setenv("TFT_GRU_COMPILE", "1")
    monkeypatch.setattr(
        TFTPolicy,
        "_windows_cpp_compiler_available",
        staticmethod(lambda: False),
    )

    policy = TFTPolicy.__new__(TFTPolicy)
    nn.Module.__init__(policy)
    policy.recurrent_cell = nn.GRUCell(8, 8)

    assert policy._configure_recurrent_compile() is False
    assert "usando GRU eager" in capsys.readouterr().out
    assert isinstance(policy.recurrent_cell, nn.GRUCell)
