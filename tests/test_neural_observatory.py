"""Smoke tests for the Viewer Neural Observatory widget."""
import os

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
pytest.importorskip("PySide6")

from PySide6.QtWidgets import QApplication

from viewer.neural_observatory import NeuralObservatoryWidget


def test_neural_observatory_accepts_real_trace_and_hierarchical_heads():
    app = QApplication.instance() or QApplication([])
    widget = NeuralObservatoryWidget()
    trace = {
        "contract_id": "tft.ppo.neural-activation-trace.v1",
        "source": "native_ppo_forward_pass",
        "layers": [
            {"name": name, "values": [0.1, -0.2, 0.3] * 8}
            for name in ("board_cnn", "semantic_encoder", "fusion", "encoded", "recurrent_gru")
        ],
        "action_heads": [
            {"name": "type", "probabilities": [0.1, 0.2, 0.3, 0.05, 0.05, 0.1, 0.1, 0.05, 0.05]},
        ],
        "hierarchical_heads": [
            {"name": "strategy", "probabilities": [0.2, 0.8], "selected": 1},
        ],
        "selected_action": "BUY_XP",
        "value_estimate": 0.75,
    }

    widget.set_decision(2, {
        "player_decision_sequence": 42,
        "neural_trace": trace,
    })

    assert "Jogador 3" in widget.status.text()
    assert "BUY_XP" in widget.status.text()
    assert "strategy" in widget.hierarchical_status.text()
    assert "type" in widget.action_heads_status.text()
    assert len(widget.canvas._target) == 5
    assert len(widget.canvas._target[0]) == 24
    assert widget.canvas._action_probabilities[2] == pytest.approx(0.3)
    widget.close()
    app.processEvents()


def test_neural_observatory_marks_missing_trace_instead_of_fabricating_values():
    app = QApplication.instance() or QApplication([])
    widget = NeuralObservatoryWidget()
    widget.set_decision(0, {"action": [6, 0, 0, 0, 0, 0]})

    assert "sem trace disponível" in widget.status.text()
    assert widget.canvas._target == []
    widget.close()
    app.processEvents()


def test_neural_observatory_distinguishes_sampled_and_stale_traces():
    app = QApplication.instance() or QApplication([])
    widget = NeuralObservatoryWidget()
    widget.set_decision(0, {"neural_trace_status": "sampled_out"})
    assert "omitida pela amostragem" in widget.status.text()

    trace = {
        "contract_id": "tft.ppo.neural-activation-trace.v1",
        "source": "native_ppo_forward_pass",
        "captured_at_unix": 1.0,
        "layers": [
            {"name": name, "values": [0.1, -0.2, 0.3] * 8}
            for name in ("board_cnn", "semantic_encoder", "fusion", "encoded", "recurrent_gru")
        ],
    }
    widget.set_decision(0, {"player_decision_sequence": 43, "neural_trace": trace})
    widget._refresh_trace_freshness()
    assert "trace desatualizado" in widget.status.text()
    widget.close()
    app.processEvents()
