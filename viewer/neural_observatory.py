"""Live, read-only visualization of actual PPO forward-pass activations."""
from __future__ import annotations

import math
import time

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QFont, QPainter, QPen, QBrush
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame


_ACTION_LABELS = (
    "BUY", "REROLL", "BUY XP", "BENCH", "BOARD",
    "SELL", "PASS", "EQUIP", "CRAFT",
)


class _NeuralCanvas(QWidget):
    """Animated interpolation between real activation snapshots from PPO."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(390)
        self.setMinimumWidth(620)
        self._current: list[list[float]] = []
        self._target: list[list[float]] = []
        self._layer_names = ["Board CNN", "Semantic", "Fusion", "Encoded", "GRU", "Action"]
        self._action_probabilities: list[float] = []
        self._selected_action = "Waiting for PPO decision"
        self._frame = 0
        self._timer = QTimer(self)
        self._timer.setInterval(33)
        self._timer.timeout.connect(self._animate)
        self._timer.start()

    @staticmethod
    def _bounded(values, count=24):
        if not isinstance(values, (list, tuple)):
            return [0.0] * count
        result = []
        for value in values[:count]:
            try:
                number = float(value)
            except (TypeError, ValueError):
                number = 0.0
            result.append(max(-1.0, min(1.0, number)))
        return result or [0.0] * count

    def set_trace(self, trace):
        if not isinstance(trace, dict) or trace.get("contract_id") != "tft.ppo.neural-activation-trace.v1":
            self._target = []
            self._current = []
            self._action_probabilities = []
            self._selected_action = "No live activation trace"
            self.update()
            return
        by_name = {
            str(layer.get("name")): self._bounded(layer.get("values"))
            for layer in trace.get("layers", [])
            if isinstance(layer, dict)
        }
        order = ("board_cnn", "semantic_encoder", "fusion", "encoded", "recurrent_gru")
        self._target = [by_name.get(name, [0.0] * 24) for name in order]
        heads = trace.get("action_heads", [])
        action_head = next(
            (item for item in heads if isinstance(item, dict) and item.get("name") == "type"),
            None,
        )
        self._action_probabilities = (
            self._bounded(action_head.get("probabilities", []), 9)
            if isinstance(action_head, dict) else []
        )
        self._selected_action = str(trace.get("selected_action") or "Action unavailable")
        if not self._current:
            self._current = [[0.0] * len(layer) for layer in self._target]
        self.update()

    def _animate(self):
        if not self._target:
            return
        if len(self._current) != len(self._target):
            self._current = [[0.0] * len(layer) for layer in self._target]
        changed = False
        for layer_index, target_layer in enumerate(self._target):
            current_layer = self._current[layer_index]
            if len(current_layer) != len(target_layer):
                current_layer = [0.0] * len(target_layer)
                self._current[layer_index] = current_layer
            for index, target in enumerate(target_layer):
                delta = target - current_layer[index]
                if abs(delta) > 0.004:
                    current_layer[index] += delta * 0.24
                    changed = True
                else:
                    current_layer[index] = target
        self._frame += 1
        if changed or self._frame % 3 == 0:
            self.update()

    def paintEvent(self, _event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillRect(self.rect(), QColor("#0b1020"))
        width = self.width()
        height = self.height()
        labels = self._layer_names
        columns = 6
        left, right = 52.0, width - 30.0
        usable = max(1.0, right - left)
        xs = [left + usable * i / (columns - 1) for i in range(columns)]
        top, bottom = 76.0, height - 58.0
        painter.setFont(QFont("Segoe UI", 8, QFont.Weight.DemiBold))
        for index, label in enumerate(labels):
            painter.setPen(QColor("#cbd5e1"))
            painter.drawText(int(xs[index] - 42), 27, 84, 22, Qt.AlignmentFlag.AlignCenter, label)

        layers = self._current if self._current else [[0.0] * 24 for _ in range(5)]
        output = self._action_probabilities or [0.0] * 9
        node_layers = layers + [output]
        node_positions = []
        for layer_index, values in enumerate(node_layers):
            count = len(values)
            if count > 24:
                stride = max(1, math.ceil(count / 24))
                values = values[::stride][:24]
            y_positions = [
                top + (bottom - top) * (i + 0.5) / max(1, len(values))
                for i in range(len(values))
            ]
            points = [(xs[layer_index], y) for y in y_positions]
            node_positions.append(points)

        # Sparse deterministic links keep the visualization readable and cheap.
        for layer_index in range(columns - 1):
            source_points = node_positions[layer_index]
            target_points = node_positions[layer_index + 1]
            for source_index, (sx, sy) in enumerate(source_points):
                source_value = (
                    node_layers[layer_index][source_index]
                    if source_index < len(node_layers[layer_index]) else 0.0
                )
                for offset in (-2, 0, 2):
                    target_index = (source_index * 3 + offset) % max(1, len(target_points))
                    tx, ty = target_points[target_index]
                    target_value = (
                        node_layers[layer_index + 1][target_index]
                        if target_index < len(node_layers[layer_index + 1]) else 0.0
                    )
                    strength = min(110, 18 + int(90 * abs(source_value * target_value)))
                    painter.setPen(QPen(QColor(120, 145, 180, strength), 1))
                    painter.drawLine(int(sx + 7), int(sy), int(tx - 7), int(ty))

        for layer_index, points in enumerate(node_positions):
            values = node_layers[layer_index]
            if len(values) > 24:
                stride = max(1, math.ceil(len(values) / 24))
                values = values[::stride][:24]
            for index, (x, y) in enumerate(points):
                value = float(values[index]) if index < len(values) else 0.0
                intensity = min(1.0, abs(value))
                if layer_index == 5:
                    color = QColor("#f59e0b")
                    intensity = min(1.0, max(0.12, value))
                elif value >= 0:
                    color = QColor("#ef4444")
                else:
                    color = QColor("#38bdf8")
                alpha = 65 + int(190 * intensity)
                radius = 4.5 + 2.5 * intensity
                painter.setPen(QPen(QColor(color.red(), color.green(), color.blue(), alpha), 1))
                painter.setBrush(QBrush(QColor(color.red(), color.green(), color.blue(), alpha)))
                painter.drawEllipse(int(x - radius), int(y - radius), int(radius * 2), int(radius * 2))

        painter.setPen(QColor("#f8fafc"))
        painter.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        painter.drawText(18, height - 25, f"Action selected: {self._selected_action}")
        if self._action_probabilities:
            summary = "   ".join(
                f"{_ACTION_LABELS[i]} {probability:.0%}"
                for i, probability in enumerate(self._action_probabilities[:9])
            )
            painter.setPen(QColor("#94a3b8"))
            painter.setFont(QFont("Segoe UI", 8))
            painter.drawText(18, height - 7, summary)


class NeuralObservatoryWidget(QWidget):
    """Viewer tab showing real, compact activations from the live PPO decision."""

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        header = QLabel("NEURAL OBSERVATORY · PPO")
        header.setStyleSheet("font-size:15pt;font-weight:800;color:#f87171;")
        layout.addWidget(header)
        self.status = QLabel("Aguardando uma decisão PPO do Viewer.")
        self.status.setStyleSheet("color:#94a3b8;")
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self.hierarchical_status = QLabel("Estratégia / composição / nível: aguardando decisão.")
        self.hierarchical_status.setWordWrap(True)
        self.hierarchical_status.setStyleSheet("color:#cbd5e1;font-size:9pt;")
        layout.addWidget(self.hierarchical_status)
        self.action_heads_status = QLabel("Cabeças de ação: aguardando distribuição.")
        self.action_heads_status.setWordWrap(True)
        self.action_heads_status.setStyleSheet("color:#cbd5e1;font-size:9pt;")
        layout.addWidget(self.action_heads_status)
        self._last_trace_captured_at = None
        self._trace_status_base = "Aguardando uma decisão PPO do Viewer."
        self._stale_timer = QTimer(self)
        self._stale_timer.setInterval(1000)
        self._stale_timer.timeout.connect(self._refresh_trace_freshness)
        self._stale_timer.start()
        self.canvas = _NeuralCanvas(self)
        frame = QFrame()
        frame.setStyleSheet("QFrame { background:#0b1020; border:1px solid #293751; border-radius:10px; }")
        frame_layout = QVBoxLayout(frame)
        frame_layout.addWidget(self.canvas)
        layout.addWidget(frame, 1)
        note = QLabel(
            "Ativações reais do forward pass: CNN espacial → encoder semântico → fusão → "
            "representação codificada → memória GRU → probabilidades da cabeça de ação. "
            "As conexões são uma representação visual; não representam os pesos individuais."
        )
        note.setWordWrap(True)
        note.setStyleSheet("color:#94a3b8;font-size:9pt;")
        layout.addWidget(note)

    def _refresh_trace_freshness(self):
        if self._last_trace_captured_at is None:
            return
        age = max(0.0, time.time() - self._last_trace_captured_at)
        suffix = f" · trace desatualizado há {age:.0f}s" if age > 5.0 else ""
        self.status.setText(self._trace_status_base + suffix)

    def set_decision(self, player_id: int, decision: dict | None):
        trace = decision.get("neural_trace") if isinstance(decision, dict) else None
        if isinstance(trace, dict):
            self._last_trace_captured_at = float(trace.get("captured_at_unix") or time.time())
            self._trace_status_base = (
                f"Jogador {player_id + 1} · decisão {decision.get('player_decision_sequence', '—')} · "
                f"ação {trace.get('selected_action', '—')} · valor estimado "
                f"{float(trace.get('value_estimate', 0.0) or 0.0):.3f}"
            )
            self._refresh_trace_freshness()
            head_summaries = []
            for head in trace.get("hierarchical_heads", []):
                if not isinstance(head, dict):
                    continue
                probabilities = head.get("probabilities", [])
                ranked = sorted(
                    enumerate(probabilities),
                    key=lambda pair: float(pair[1]),
                    reverse=True,
                )[:3]
                head_summaries.append(
                    f"{head.get('name')}: " + ", ".join(
                        f"{index} ({float(probability):.0%})"
                        for index, probability in ranked
                    )
                )
            self.hierarchical_status.setText(
                "Decisões hierárquicas · " + (
                    " | ".join(head_summaries) if head_summaries else "sem nova decisão estratégica neste passo"
                )
            )
            action_summaries = []
            for head in trace.get("action_heads", []):
                if not isinstance(head, dict):
                    continue
                probabilities = head.get("probabilities", [])
                ranked = sorted(
                    enumerate(probabilities),
                    key=lambda pair: float(pair[1]),
                    reverse=True,
                )[:2]
                action_summaries.append(
                    f"{head.get('name')}: " + ", ".join(
                        f"{index} ({float(probability):.0%})"
                        for index, probability in ranked
                    )
                )
            self.action_heads_status.setText(
                "Cabeças de ação · " + (
                    " | ".join(action_summaries) if action_summaries else "sem distribuição disponível"
                )
            )
            self.canvas.set_trace(trace)
        else:
            self.hierarchical_status.setText("Estratégia / composição / nível: sem dados nesta decisão.")
            self.action_heads_status.setText("Cabeças de ação: sem dados nesta decisão.")
            self._last_trace_captured_at = None
            if isinstance(decision, dict) and decision.get("neural_trace_status") == "sampled_out":
                self._trace_status_base = (
                    f"Jogador {player_id + 1} · decisão omitida pela amostragem configurada."
                )
            else:
                self._trace_status_base = (
                    f"Jogador {player_id + 1} · sem trace disponível. Habilite a captura e avance a partida."
                )
            self.status.setText(self._trace_status_base)
            self.canvas.set_trace(None)
