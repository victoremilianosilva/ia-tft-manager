"""Tela de auditoria completa de uma sessão TFT, integrada ao Viewer."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QColor, QPainter, QPen, QFont
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QFileDialog, QLineEdit, QTabWidget, QPlainTextEdit,
    QTableWidget, QTableWidgetItem, QMessageBox, QSplitter, QScrollArea, QFrame,
)

ROOT = Path(__file__).resolve().parents[1]


class AuditPublishThread(QThread):
    completed = Signal(object)
    failed = Signal(str)
    progress = Signal(str)

    def __init__(self, session_dir: Path, parent=None):
        super().__init__(parent)
        self.session_dir = Path(session_dir)

    def run(self):
        try:
            # Reuse the Viewer publisher; publication stays outside the UI thread.
            from viewer.audit_publication import publish_viewer_session
            self.completed.emit(publish_viewer_session(self.session_dir, progress=self.progress.emit))
        except Exception as exc:
            self.failed.emit(str(exc))


def _fmt(value):
    if value is None:
        return "—"
    if isinstance(value, float):
        return f"{value:.3f}"
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    return str(value)


class BarChart(QWidget):
    """Small dependency-free chart; keeps the audit UI usable without matplotlib."""
    def __init__(self, title="", values=None, parent=None):
        super().__init__(parent)
        self.title = title
        self.values = list(values or [])
        self.setMinimumHeight(220)
        self.setMinimumWidth(300)

    def set_data(self, title, values):
        self.title, self.values = title, list(values or [])
        self.update()

    def paintEvent(self, _event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QColor("#e5e7eb"))
        painter.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        painter.drawText(12, 22, self.title)
        if not self.values:
            painter.setPen(QColor("#94a3b8"))
            painter.drawText(12, 52, "Sem dados suficientes para este gráfico.")
            return
        values = [(str(label), float(value or 0)) for label, value in self.values[:16]]
        max_value = max([abs(v) for _, v in values] + [1.0])
        left, right = 155, max(180, self.width() - 24)
        top, row_h = 38, max(18, min(30, (self.height() - 48) // len(values)))
        plot_w = max(20, right - left)
        for i, (label, value) in enumerate(values):
            y = top + i * row_h
            painter.setPen(QColor("#cbd5e1"))
            painter.setFont(QFont("Segoe UI", 8))
            short = label if len(label) < 23 else label[:20] + "…"
            painter.drawText(10, y + 13, short)
            width = int(plot_w * abs(value) / max_value)
            painter.fillRect(left, y + 2, max(1, width), max(8, row_h - 6),
                             QColor("#38bdf8") if value >= 0 else QColor("#fb7185"))
            painter.setPen(QColor("#e5e7eb"))
            painter.drawText(min(right - 28, left + width + 5), y + 13, f"{value:.2f}"[:10])


class AuditWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("TFT — Auditoria completa de partida")
        self.resize(1180, 820)
        self.setMinimumSize(820, 560)
        self.session_dir: Path | None = None
        self.report: dict = {}
        self.report_md = ""
        self._publish_thread: AuditPublishThread | None = None
        self._publishing_automatically = False
        root = QWidget()
        self.setCentralWidget(root)
        layout = QVBoxLayout(root)

        header = QHBoxLayout()
        header.addWidget(QLabel("Pasta da partida"))
        self.path_edit = QLineEdit()
        self.path_edit.setPlaceholderText("Selecione viewer/sessions/match-…")
        header.addWidget(self.path_edit, 1)
        browse = QPushButton("Selecionar pasta…")
        browse.clicked.connect(self.choose_folder)
        header.addWidget(browse)
        self.audit_button = QPushButton("Executar auditoria")
        self.audit_button.clicked.connect(self.run_audit)
        header.addWidget(self.audit_button)
        self.publish_button = QPushButton("Publicar no GitHub")
        self.publish_button.setEnabled(False)
        self.publish_button.setToolTip(
            "Disponível após gerar a auditoria em uma sessão Viewer com manifesto válido."
        )
        self.publish_button.clicked.connect(self.publish_audit)
        header.addWidget(self.publish_button)
        layout.addLayout(header)

        self.status = QLabel("Logs novos incluem estado antes/depois, máscaras legais, diagnóstico da política, recompensas por canal e UUIDs. Partidas antigas são auditadas conforme os campos registrados.")
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs, 1)
        self._build_empty_tabs()

    def _build_empty_tabs(self):
        for title in ("Visão geral", "Economia", "Estratégia", "Composição", "Correlação integrada", "Tabuleiro", "Itens", "Loops e movimentos", "Qualidade dos dados", "Achados"):
            page = QWidget()
            box = QVBoxLayout(page)
            label = QLabel("Execute a auditoria para carregar os dados desta aba.")
            label.setWordWrap(True)
            label.setObjectName("muted")
            box.addWidget(label)
            box.addStretch()
            self.tabs.addTab(page, title)

    def choose_folder(self):
        initial = self.path_edit.text().strip() or str(ROOT / "viewer" / "sessions")
        folder = QFileDialog.getExistingDirectory(self, "Selecionar pasta da partida", initial)
        if folder:
            self.path_edit.setText(folder)

    def run_audit(self):
        raw = self.path_edit.text().strip()
        folder = Path(raw).expanduser() if raw else None
        if folder is None or not folder.is_dir():
            QMessageBox.warning(self, "Pasta inválida", "Selecione uma pasta de partida existente.")
            return
        logs = list(folder.glob("player_*_log.json"))
        if not logs:
            logs = list(folder.glob("player_*_log.tft"))
        if not logs:
            logs = list(folder.rglob("player_*_log.json"))
        if not logs:
            logs = list(folder.rglob("player_*_log.tft"))
        if not logs:
            QMessageBox.warning(self, "Logs não encontrados", "A pasta não contém registros de partida compatíveis para auditoria.")
            return
        self.session_dir = None
        self.publish_button.setEnabled(False)
        self.audit_button.setEnabled(False)
        self.status.setText(f"Analisando {len(logs)} arquivos em {folder}…")
        QApplication.processEvents()
        out_dir = folder / "audit"
        try:
            # JSON is only an internal hand-off to this window and lives in a
            # temporary directory. The session audit folder receives Markdown only.
            with tempfile.TemporaryDirectory(prefix="tft-viewer-audit-") as internal_dir:
                command = [
                    sys.executable, str(ROOT / "scripts" / "audit_viewer_match.py"),
                    str(folder), "--out-dir", internal_dir, "--markdown-dir", str(out_dir),
                ]
                completed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
                report_path = Path(internal_dir) / "audit_report.json"
                md_path = out_dir / "audit_report.md"
                from viewer.audit_report_io import load_audit_report

                self.report = load_audit_report(
                    report_path,
                    returncode=completed.returncode,
                    stdout=completed.stdout,
                    stderr=completed.stderr,
                )
                self.report_md = md_path.read_text(encoding="utf-8") if md_path.is_file() else completed.stdout
            # Remove only the legacy generated report file from older Viewer
            # versions; source session JSON logs are never touched.
            legacy_report_json = out_dir / "audit_report.json"
            if legacy_report_json.is_file():
                legacy_report_json.unlink()
            self.session_dir = folder
            self._render_report()
            publishable = (folder / "viewer_artifacts.manifest.json").is_file()
            self.publish_button.setEnabled(publishable)
            issues = self.report.get("issues", [])
            counts = Counter(x.get("severity", "UNKNOWN") for x in issues)
            self.status.setText(
                f"Concluído · {len(self.report.get('log_files', []))} arquivos · "
                f"{len(self.report.get('players_seen', []))}/8 jogadores · "
                f"{self.report.get('entries_read', 0)} entradas estruturadas · "
                f"{len(issues)} achados (CRITICAL {counts['CRITICAL']}, HIGH {counts['HIGH']}, "
                f"MEDIUM {counts['MEDIUM']}, LOW {counts['LOW']}). "
                f"Relatórios Markdown salvos em {out_dir}"
            )
            if completed.returncode not in (0, 1):
                self.status.setText(self.status.text() + f" · auditor retornou código {completed.returncode}")
            if publishable:
                self._start_publication(automatic=True)
            else:
                self.status.setText(
                    self.status.text()
                    + " · publicação automática indisponível: manifesto da sessão Viewer ausente"
                )
        except Exception as exc:
            QMessageBox.critical(self, "Falha na auditoria", str(exc))
            self.status.setText("A auditoria falhou. Veja a mensagem de erro.")
        finally:
            self.audit_button.setEnabled(self._publish_thread is None)

    def publish_audit(self):
        """Retry or manually publish the current completed audit bundle."""
        self._start_publication(automatic=False)

    def _start_publication(self, *, automatic: bool):
        session_dir = self.session_dir
        if session_dir is None or not session_dir.is_dir():
            QMessageBox.information(
                self, "Auditoria não disponível",
                "Gere uma auditoria antes de publicar no GitHub."
            )
            return
        if not (session_dir / "viewer_artifacts.manifest.json").is_file():
            self.publish_button.setEnabled(False)
            if not automatic:
                QMessageBox.information(
                    self, "Sessão não publicável",
                    "Esta pasta não possui viewer_artifacts.manifest.json. "
                    "A publicação exige uma sessão registrada pelo Viewer."
                )
            return
        if self._publish_thread is not None:
            return

        self._publishing_automatically = automatic
        self.publish_button.setEnabled(False)
        self.audit_button.setEnabled(False)
        self.status.setText(
            "Auditoria gerada. Publicando automaticamente no GitHub em segundo plano…"
            if automatic else "Publicando auditoria no GitHub em segundo plano…"
        )
        thread = AuditPublishThread(session_dir, self)
        self._publish_thread = thread
        thread.progress.connect(self._on_publish_progress)
        thread.completed.connect(self._on_publish_completed)
        thread.failed.connect(self._on_publish_failed)
        thread.finished.connect(self._cleanup_publish_thread)
        thread.start()

    def _on_publish_progress(self, message):
        self.status.setText(f"Publicando auditoria no GitHub · {message}")

    def _on_publish_completed(self, result):
        self.status.setText(
            "Auditoria publicada no repositório GitHub privado · "
            f"{result['file_count']} arquivos · {result['part_count']} partes · "
            f"{result['latest_url']}"
        )
        QMessageBox.information(
                self, "Auditoria publicada",
                "A sessão foi publicada no repositório privado.\n"
                f"Match: {result['match_id']}\n"
                f"Arquivos: {result['file_count']} · Partes: {result['part_count']}\n"
                f"Manifesto: {result['manifest_url']}\n"
                f"Consulta: {result['latest_url']}"
            )

    def _on_publish_failed(self, message):
        self.status.setText(
            "Auditoria gerada e mantida localmente; falha ao publicar no GitHub. "
            "Use ‘Publicar no GitHub’ para tentar novamente."
        )
        QMessageBox.warning(self, "Falha ao publicar auditoria", message)

    def _cleanup_publish_thread(self):
        thread = self.sender()
        if thread is None or thread is not self._publish_thread:
            return
        self._publish_thread = None
        self._publishing_automatically = False
        thread.deleteLater()
        self.audit_button.setEnabled(True)
        self.publish_button.setEnabled(
            self.session_dir is not None
            and (self.session_dir / "viewer_artifacts.manifest.json").is_file()
        )

    def closeEvent(self, event):
        if self._publish_thread is not None:
            QMessageBox.information(
                self, "Publicação em andamento",
                "Aguarde a publicação no GitHub terminar antes de fechar a tela de auditoria."
            )
            event.ignore()
            return
        super().closeEvent(event)

    def _replace_tabs(self):
        while self.tabs.count():
            page = self.tabs.widget(0)
            self.tabs.removeTab(0)
            page.deleteLater()

    def _page(self, title):
        page = QWidget()
        layout = QVBoxLayout(page)
        self.tabs.addTab(page, title)
        return layout

    def _add_chart(self, layout, title, values):
        chart = BarChart(title, values)
        layout.addWidget(chart)

    def _add_text(self, layout, text):
        box = QPlainTextEdit()
        box.setReadOnly(True)
        box.setPlainText(text)
        layout.addWidget(box, 1)

    def _render_report(self):
        self._replace_tabs()
        report = self.report
        issues = report.get("issues", [])
        counts = Counter(x.get("severity", "UNKNOWN") for x in issues)

        layout = self._page("Visão geral")
        overview = [
            f"Origem: {report.get('source', '—')}",
            f"Arquivos: {len(set(report.get('log_files', [])))}",
            f"Jogadores: {', '.join(map(str, report.get('players_seen', []))) or 'nenhum'}",
            f"Entradas estruturadas: {report.get('entries_read', 0)}",
            f"Diagnósticos ausentes: {report.get('diagnostics_missing', 0)}",
            f"Decisões reconstruídas: {len(report.get('decision_timeline', []))}",
            f"Snapshots de máscaras: {sum(x.get('mask_snapshots', 0) for x in report.get('decision_audit_metrics', {}).values())}",
            f"Canais de recompensa completos: {sum(x.get('reward_channels_complete', 0) for x in report.get('decision_audit_metrics', {}).values())}",
            f"Achados totais: {len(issues)}",
            f"Severidade: CRITICAL={counts['CRITICAL']} | HIGH={counts['HIGH']} | MEDIUM={counts['MEDIUM']} | LOW={counts['LOW']}",
            "", "O relatório completo inclui evidências e limitações; alertas são pistas para investigação, não causalidade automática."
        ]
        self._add_text(layout, "\n".join(overview))
        self._add_chart(layout, "Achados por severidade", list(counts.items()))

        layout = self._page("Decisões")
        decisions = report.get("decision_timeline", [])
        summary = []
        for player, data in sorted(report.get("decision_audit_metrics", {}).items()):
            summary.append(f"{player}: ações={data.get('actions', 0)} | máscaras={data.get('mask_snapshots', 0)} | tipo bloqueado={data.get('chosen_type_disabled', 0)} | falhas de parâmetros={data.get('full_action_validation_failed', 0)} | estado completo={data.get('decision_state_complete', 0)} | recompensas completas={data.get('reward_channels_complete', 0)}")
        self._add_text(layout, "\n".join(summary) or "Sem timeline estruturada; logs legados podem não conter contexto completo.")
        table = QTableWidget(len(decisions), 16)
        table.setHorizontalHeaderLabels(["Jogador", "Round", "Step", "Ação", "Estratégia", "HP", "Nível", "Ouro", "Juros", "Força", "Direção/foco", "Tipos legais", "Tipo permitido", "Parâmetros válidos", "Rew ação/combate/colocação", "UUIDs adicionados/removidos"])
        table.setAlternatingRowColors(True)
        for row, d in enumerate(decisions):
            c, m, r, u = d.get("decision_context") or {}, d.get("legal_action_audit") or {}, d.get("reward_components") or {}, d.get("unit_changes") or {}
            legal = ", ".join(str(x.get("name", x.get("id"))) for x in m.get("legal_action_types", [])) or "—"
            ids = "+" + ",".join(str(x.get("uuid")) for x in u.get("added", [])) + " / -" + ",".join(str(x.get("uuid")) for x in u.get("removed", []))
            values = [d.get("player"), d.get("round"), d.get("step"), d.get("action_name") or d.get("raw_action"), d.get("strategy"), c.get("hp"), c.get("level"), c.get("gold"), c.get("interest_if_resolved_now"), c.get("board_power"), f"{c.get('composition_direction') or '—'} / {c.get('composition_focus') or '—'}", legal, m.get("chosen_type_enabled"), m.get("chosen_action_fully_validated"), " / ".join(_fmt(r.get(k)) for k in ("action", "combat", "placement")), ids]
            for col, value in enumerate(values):
                item = QTableWidgetItem(_fmt(value))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                table.setItem(row, col, item)
        table.horizontalHeader().setStretchLastSection(True)
        table.resizeColumnsToContents()
        layout.addWidget(table, 1)

        layout = self._page("Máscaras & política")
        rows = []
        table = QTableWidget(len(decisions), 9)
        table.setHorizontalHeaderLabels(["Jogador", "Round", "Step", "Ação", "Status", "Tipos legais", "Tipo permitido", "Validação completa", "Entropia / Value"])
        for row, d in enumerate(decisions):
            m, p = d.get("legal_action_audit") or {}, d.get("policy_diagnostics") or {}
            values = [d.get("player"), d.get("round"), d.get("step"), d.get("action_name"), p.get("status", m.get("policy_status", "—")), ", ".join(str(x.get("name", x.get("id"))) for x in m.get("legal_action_types", [])), m.get("chosen_type_enabled"), m.get("chosen_action_fully_validated"), f"{_fmt(p.get('entropy'))} / {_fmt(p.get('value_estimate'))}"]
            for col, value in enumerate(values):
                item = QTableWidgetItem(_fmt(value))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                table.setItem(row, col, item)
            rows.append((d, m, p))
        table.horizontalHeader().setStretchLastSection(True)
        table.resizeColumnsToContents()
        details = QPlainTextEdit()
        details.setReadOnly(True)
        def show_details(row, _col):
            if 0 <= row < len(rows):
                d, m, p = rows[row]
                details.setPlainText(json.dumps({
                    "decision_context": d.get("decision_context"), "action": d.get("action"),
                    "legal_action_audit": m, "policy_diagnostics": p,
                    "action_mask_after": d.get("action_mask_after"),
                    "reward_components": d.get("reward_components"),
                    "economic_diagnostics": d.get("economic_diagnostics"),
                    "unit_changes": d.get("unit_changes"),
                }, ensure_ascii=False, indent=2))
        table.cellClicked.connect(show_details)
        layout.addWidget(table, 2)
        layout.addWidget(QLabel("Máscara bruta, distribuição da política, estado e recompensa da decisão selecionada:"))
        layout.addWidget(details, 2)
        if table.rowCount():
            show_details(0, 0)

        layout = self._page("Economia")
        econ = report.get("economic_action_metrics", {})
        econ_text = []
        action_totals = Counter()
        for player, data in sorted(econ.items()):
            econ_text.append(f"{player}: ações={data.get('actions')} | gasto={data.get('gold_spent')} | recuperado={data.get('gold_recovered')} | juros potenciais perdidos={data.get('potential_interest_lost')} | XP sem level-up={data.get('xp_without_level_up')} | XP level-up não aproveitado={data.get('xp_level_up_unused')} | reroll sem ganho imediato={data.get('rerolls_without_immediate_gain')} | reroll seguido de PASS={data.get('rerolls_followed_by_pass')} | ouro final={data.get('final_gold')}")
            for action, vals in (data.get("by_action") or {}).items():
                action_totals[action] += int(vals.get("actions", 0) or 0)
        self._add_chart(layout, "Ações econômicas por tipo", list(action_totals.items()))
        self._add_text(layout, "\n".join(econ_text) or "Sem economic_diagnostics estruturado. Para maior precisão, grave partidas com o snapshot atual da engine.")

        layout = self._page("Estratégia")
        comp_metrics = report.get("composition_direction_metrics", {})
        progression = report.get("team_progression_metrics", {})
        strategy_lines = []
        for player, data in sorted(progression.items()):
            strategy_lines.append(f"{player}: nível final={data.get('final_level')} | HP final={data.get('final_hp')} | ouro final={data.get('final_gold')} | colocação={data.get('final_placement')} | mudanças de comp={data.get('composition_direction_changes')} | ganhos de qualidade={data.get('positioning_improved_actions')} | pioras={data.get('positioning_worsened_actions')}")
        for player, data in sorted(comp_metrics.items()):
            strategy_lines.append(f"{player}: mudanças de direção={data.get('direction_changes')} | com ganho mensurável={data.get('changes_with_measurable_gain')} | sem ganho mensurável={data.get('changes_without_measurable_gain')} | taxa sem ganho={data.get('rate_without_measurable_gain')}")
        planner_metrics = report.get("strategic_planner_metrics", {})
        planner_details = []
        for player, data in sorted(planner_metrics.items()):
            decisions = data.get("decision_counts", {})
            reasons = data.get("insufficient_reason_counts", {})
            generation = data.get("candidate_generation_reason_counts", {})
            rejections = data.get("candidate_generation_rejections", {})
            strategy_lines.append(
                f"{player}: Strategic Planner registros={data.get('records', 0)} | "
                f"INSUFFICIENT_EVIDENCE com âncora={data.get('insufficient_with_anchor', 0)} / "
                f"sem âncora={data.get('insufficient_without_anchor', 0)} | "
                f"viabilidade da direção atual={data.get('insufficient_current_viability_counts', {})} | "
                f"decisões={decisions} | motivos INSUFFICIENT_EVIDENCE={reasons} | "
                f"geração de candidatos={generation} | filtros={rejections}"
            )
            for sample in data.get("samples", [])[:30]:
                planner_details.append(
                    f"{player} · round {sample.get('round')} · step {sample.get('step')} | "
                    f"{sample.get('decision_path_reason')} | geração={sample.get('candidate_generation_reason')} | "
                    f"direção={sample.get('current_direction')} | viável={_fmt(sample.get('current_direction_viable'))} | "
                    f"score atual={_fmt(sample.get('current_direction_score'))} | "
                    f"score âncora={_fmt(sample.get('best_anchor_score'))} | vantagem={_fmt(sample.get('alternative_advantage'))} | "
                    f"mín. ADAPT={_fmt(sample.get('minimum_adapt_advantage'))} | "
                    f"limite PIVOT={_fmt(sample.get('required_pivot_advantage'))} | "
                    f"conf. âncora={_fmt(sample.get('anchor_confidence'))} | "
                    f"conf. direção atual={_fmt(sample.get('current_direction_confidence'))}"
                )
        if planner_metrics:
            strategy_lines.append(
                "Confianças são métricas derivadas de score, não probabilidades calibradas. "
                "Snapshots repetidos por ação não representam revisões independentes."
            )
        self._add_chart(layout, "Mudanças de composição por jogador", [(p, d.get("direction_changes", 0)) for p, d in sorted(comp_metrics.items())])
        self._add_text(layout, "\n".join(strategy_lines + (["", "Amostras INSUFFICIENT_EVIDENCE:"] + planner_details if planner_details else [])) or "Sem métricas estratégicas estruturadas.")

        layout = self._page("Composição")
        purchase = report.get("purchase_sequence_metrics", {})
        lines = []
        for player, data in sorted(purchase.items()):
            classes = data.get("classified_sales", {})
            lines.append(f"{player}: compras={data.get('buys')} | vendas={data.get('sells')} | reversões={data.get('reversed_1')} em ≤1 ação / {data.get('reversed_2')} em ≤2 / {data.get('reversed_4')} em ≤4 | ouro perdido={data.get('net_gold_lost_reversed')} | upgrades={data.get('upgrade_completing_buys')} | vendas core/par={data.get('core_or_pair_sales')} | classificação={classes}")
        self._add_chart(layout, "Compras por jogador", [(p, d.get("buys", 0)) for p, d in sorted(purchase.items())])
        self._add_text(layout, "\n".join(lines) or "Sem snapshots suficientes para correlacionar compras e vendas.")

        layout = self._page("Correlação integrada")
        integrated = report.get("integrated_audit_index") or {}
        integrated_metrics = report.get("integrated_audit_metrics") or {}
        producer_labels = {
            "strategic_planner": "Strategic Planner",
            "economic_controller": "Economic Controller",
            "economy_evidence": "Economy evidence records",
            "economy_evidence_valid": "Economy evidence valid",
            "board_evidence": "Board evidence records",
            "board_evidence_valid": "Board evidence valid",
            "item_evidence": "Item evidence records",
            "item_evidence_valid": "Item evidence valid",
            "unit_priority": "Unit Priority",
            "lineup": "Lineup Planner",
            "composition_intelligence": "Composition Intelligence",
            "action_evaluator_baseline": "Action Evaluator baseline",
            "contextual_action_evaluator": "Contextual Action Evaluator",
            "ppo": "Ações PPO observadas",
            "outcomes": "Outcomes",
        }
        integrated_lines = [
            f"Schema: v{integrated.get('schema_version', 'unavailable')} | grupos jogador/round: {integrated.get('group_count', 0)}",
            f"Produtores ausentes: {', '.join(integrated_metrics.get('missing_producers', [])) or 'nenhum'}",
            f"Envelopes incompletos: {integrated_metrics.get('composition_envelope_missing_count', 0)} | "
            f"Context Bridge identity mismatches: {integrated_metrics.get('bridge_identity_mismatch_count', 0)} | "
            f"duplicatas: {integrated_metrics.get('composition_duplicate_count', 0)} | "
            f"inversões de sequência: {integrated_metrics.get('out_of_order_sequence_count', 0)} | "
            f"lacunas: {integrated_metrics.get('sequence_gap_count', 0)} | "
            f"duplicatas de log: {integrated_metrics.get('player_log_duplicate_count', 0)} | "
            f"conflitos de sequência: player={integrated_metrics.get('player_sequence_conflict_count', 0)} "
            f"CI={integrated_metrics.get('composition_sequence_conflict_count', 0)} | "
            f"schemas legados sem versão: {integrated_metrics.get('legacy_schema_count', 0)} | "
            f"schemas incompatíveis: {integrated_metrics.get('incompatible_schema_count', 0)}",
            f"comparações baseline/contextual: {integrated_metrics.get('evaluator_comparison_count', 0)} | "
            f"divergências entre evaluators: {integrated_metrics.get('evaluator_divergence_count', 0)}",
            "",
            "Produtores:",
        ]
        presence = integrated.get("source_presence") or {}
        counts = integrated.get("producer_counts") or {}
        for key, label in producer_labels.items():
            integrated_lines.append(
                f"  {label}: {counts.get(key, 0)} · "
                f"{'disponível' if presence.get(key) else 'unavailable'}"
            )
        comparisons = integrated.get("recommendation_vs_ppo") or {}
        integrated_lines += ["", "Comparação observacional com PPO (não é métrica de qualidade):"]
        for key, label in (("baseline", "Baseline"), ("contextual", "Contextual")):
            data = comparisons.get(key) or {}
            integrated_lines.append(
                f"  {label}: comparáveis={data.get('compared', 0)} | "
                f"concordâncias={data.get('matches', 0)} | "
                f"divergências={data.get('divergences', 0)} | "
                f"indisponíveis={data.get('unavailable', 0)}"
            )
        integrated_lines += ["", "Timeline por jogador/round:"]
        for group in integrated.get("groups", [])[:500]:
            integrated_lines.append(
                f"  Jogador {group.get('player_id', -1) + 1} · round {group.get('round')} · "
                f"reviews únicos={group.get('strategic_review_count', 0)} "
                f"(observações={group.get('strategic_review_observations', 0)}) · "
                f"PPO={group.get('ppo_action_count', 0)} · "
                f"CI={group.get('composition_snapshot_count', 0)} · "
                f"outcomes={group.get('outcome_count', 0)} · "
                f"{group.get('correlation_quality', 'unavailable')}"
            )
            for recommendation in group.get("action_evaluator_recommendations", [])[-1:]:
                baseline = recommendation.get("baseline") or {}
                contextual = recommendation.get("contextual") or {}
                integrated_lines.append(
                    f"    Evaluators: baseline={baseline.get('category') or 'unavailable'} · "
                    f"contextual={contextual.get('category') or 'unavailable'}"
                )
        integrated_lines += [
            "",
            "Associação por match/player/round não demonstra causalidade. "
            "A ação PPO não é ground truth. Ausências e snapshots antigos sem identidade permanecem unavailable.",
            "Relatório completo: audit/audit_integrado.md",
        ]
        self._add_text(layout, "\n".join(integrated_lines))

        drill_rows = []
        for group in integrated.get("groups", []):
            player_number = group.get("player_id", -1) + 1
            round_number = group.get("round")
            for review in group.get("strategic_reviews", []):
                ref = review.get("source_reference") or {}
                drill_rows.append((
                    player_number, round_number, "Strategic Planner",
                    review.get("decision") or "unavailable",
                    ref.get("sequence_id", review.get("sequence", "—")),
                    ref.get("file", "composition_diagnostics.jsonl"),
                    review.get("payload") or review,
                ))
            for economy in group.get("economic_observations", []):
                drill_rows.append((
                    player_number, round_number, economy.get("source", "Economy"),
                    economy.get("posture") or "economic evidence",
                    economy.get("sequence", economy.get("sequence_id", "—")),
                    "composition_diagnostics.jsonl" if economy.get("sequence") is not None else f"player_{player_number}_log.json",
                    economy,
                ))
            for action in group.get("ppo_actions", []):
                ref = action.get("source_reference") or {}
                drill_rows.append((
                    player_number, round_number, "PPO",
                    f"{action.get('action')} → {action.get('normalized_category') or 'unavailable'}",
                    ref.get("sequence_id", "—"), ref.get("file", "unavailable"),
                    action.get("source_payload") or action,
                ))
            for snapshot in group.get("composition_snapshots", []):
                ref = snapshot.get("source_reference") or {}
                drill_rows.append((
                    player_number, round_number, "Composition Intelligence",
                    f"{snapshot.get('composition_id') or 'unavailable'}@{snapshot.get('composition_version')}",
                    ref.get("sequence", "—"), ref.get("file", "composition_diagnostics.jsonl"),
                    snapshot.get("source_payload") or snapshot,
                ))
            for outcome in group.get("outcomes", []):
                ref = outcome.get("source_reference") or {}
                drill_rows.append((
                    player_number, round_number, "Outcome",
                    f"placement={outcome.get('placement')}",
                    ref.get("sequence_id", "—"), ref.get("file", f"player_{player_number}_log.json"),
                    outcome.get("source_payload") or outcome,
                ))
        detail_table = QTableWidget(len(drill_rows), 6)
        detail_table.setHorizontalHeaderLabels(["Jogador", "Round", "Fonte", "Resumo", "Sequência", "Arquivo original"])
        detail_table.setAlternatingRowColors(True)
        for row, values in enumerate(drill_rows):
            player, round_value, source_name, summary, sequence, source_file, payload = values
            cells = [player, round_value, source_name, summary, sequence, source_file]
            for column, value in enumerate(cells):
                item = QTableWidgetItem(_fmt(value))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                if column == 0:
                    item.setData(Qt.ItemDataRole.UserRole, json.dumps(payload, ensure_ascii=False, indent=2, default=str))
                detail_table.setItem(row, column, item)
        detail_table.horizontalHeader().setStretchLastSection(True)
        detail_table.resizeColumnsToContents()
        layout.addWidget(QLabel("Drill-down: selecione um evento para inspecionar seu payload original."))
        layout.addWidget(detail_table, 1)
        detail_payload = QPlainTextEdit()
        detail_payload.setReadOnly(True)
        detail_payload.setPlaceholderText("O payload do evento selecionado aparecerá aqui.")
        detail_table.cellClicked.connect(
            lambda row, _column, source_table=detail_table, target=detail_payload:
                target.setPlainText(source_table.item(row, 0).data(Qt.ItemDataRole.UserRole) or "")
        )
        layout.addWidget(detail_payload, 1)

        layout = self._page("Tabuleiro")
        board = report.get("board_quality_metrics", {})
        board_lines = []
        for player, data in sorted(board.items()):
            board_lines.append(f"{player}: ações avaliadas={data.get('actions_with_metrics')} | ganhos={data.get('positive_quality_delta')} | pioras={data.get('negative_quality_delta')} | neutras={data.get('neutral_quality_delta')} | Δ qualidade média={data.get('mean_quality_delta')} | Δ estrutural={data.get('mean_structural_delta')} | Δ quando combate positivo={data.get('mean_quality_delta_when_combat_reward_positive')} | Δ quando combate negativo={data.get('mean_quality_delta_when_combat_reward_negative')}")
        self._add_chart(layout, "Variação média de qualidade do tabuleiro", [(p, d.get("mean_quality_delta", 0)) for p, d in sorted(board.items())])
        self._add_text(layout, "\n".join(board_lines) or "Sem métricas de qualidade/posicionamento nos snapshots.")

        layout = self._page("Itens")
        item_lines = []
        text_metrics = report.get("text_log_metrics", {})
        for player, data in sorted(text_metrics.items()):
            action_counts = data.get("action_counts", {})
            item_lines.append(
                f"{player}: snapshots de inventário={data.get('item_snapshots', 0)} | "
                f"snapshots com itens/componentes={data.get('item_nonempty_snapshots', 0)} | "
                f"ações de item identificadas={action_counts.get('ITEM', 0)}"
            )
            item_events = [event for event in data.get("timeline", []) if event.get("action") == "ITEM"]
            for event in item_events[:100]:
                item_lines.append(
                    f"  linha {event.get('line')} · round {event.get('round')} · "
                    f"{event.get('raw_action')} · recompensa {event.get('reward')}"
                )
        self._add_text(layout, "\n".join(item_lines) or "Nenhum snapshot textual de itens encontrado. Os logs antigos podem registrar apenas componentes/itens visíveis no fim do round, sem histórico completo de bigorna, transferência ou equipamento.")

        layout = self._page("Loops e movimentos")
        movement_issues = [x for x in issues if "LOOP" in str(x.get("code", "")).upper() or "MOVE" in str(x.get("code", "")).upper() or "CYCLE" in str(x.get("code", "")).upper()]
        self._add_chart(layout, "Achados de loops/movimentos por severidade", list(Counter(x.get("severity", "UNKNOWN") for x in movement_issues).items()))
        self._add_text(layout, "\n".join(
            f"[{x.get('severity')}] jogador {x.get('player')} rodada {x.get('round')} step {x.get('step')}: {x.get('code')} — {x.get('message')} | evidência={_fmt(x.get('evidence'))}"
            for x in movement_issues
        ) or "Nenhum ciclo textual/estrutural identificado nos dados disponíveis. Ciclos de estado exatos exigem snapshots estruturados.")

        layout = self._page("Qualidade dos dados")
        self._add_text(layout, "\n".join([
            f"Arquivos registrados: {len(report.get('log_files', []))}",
            f"Jogadores únicos: {len(report.get('players_seen', []))}/8",
            f"Entradas estruturadas lidas: {report.get('entries_read', 0)}",
            f"Diagnósticos ausentes: {report.get('diagnostics_missing', 0)}",
            "", "Limitações registradas pelo analisador:",
            *[f"- {note}" for note in report.get("notes", [])],
            "", "Importante: uma métrica ausente é marcada como não disponível; não deve ser interpretada como zero.",
            "Logs legados em texto não registram a máscara completa de ações legais nem os canais de recompensa separados; nesses casos a timeline contém recompensa total e flags de revisão, não uma prova de que a ação era ótima.",
            f"Decisões reconstruídas: {len(report.get('decision_timeline', []))}"
        ]))
        layout = self._page("Achados")
        issue_rows = sorted(issues, key=lambda x: ({"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}.get(x.get("severity"), 4), str(x.get("player")), str(x.get("step"))))
        table = QTableWidget(len(issue_rows), 7)
        table.setHorizontalHeaderLabels(["Severidade", "Jogador", "Round", "Step", "Código", "Descrição", "Evidência"])
        table.setWordWrap(True)
        table.setAlternatingRowColors(True)
        for row, issue in enumerate(issue_rows):
            values = [issue.get("severity"), issue.get("player"), issue.get("round"), issue.get("step"), issue.get("code"), issue.get("message"), _fmt(issue.get("evidence"))]
            for col, value in enumerate(values):
                item = QTableWidgetItem(_fmt(value))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                table.setItem(row, col, item)
        table.horizontalHeader().setStretchLastSection(True)
        table.resizeColumnsToContents()
        layout.addWidget(table)
        self.tabs.setCurrentIndex(0)


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = AuditWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
