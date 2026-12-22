"""Explainable, evidence-linked behavioral report for a TFT Viewer session.

This is a presentation layer over existing audit outputs. It never changes PPO,
Evaluator, Planner, Controller, rewards, masks, or source artifacts.
"""
from __future__ import annotations

from collections import Counter, defaultdict
import heapq
from statistics import mean
from typing import Any, Iterable

SCHEMA_VERSION = 1
REPORT_VERSION = "1.0.0"


def _mapping(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _number(value: Any) -> float | None:
    if isinstance(value, bool) or value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _player(value: Any) -> str:
    raw = str(value or "unknown")
    if raw.isdigit():
        return f"Jogador {int(raw) + 1}"
    return raw


def _round_key(value: Any) -> str:
    return str(value if value is not None else "?")


def _unit_count(state: dict, field: str) -> int | None:
    units = state.get(field)
    if not isinstance(units, list):
        return None
    count = 0
    for row in units:
        for unit in (row if isinstance(row, list) else [row]):
            if isinstance(unit, dict) and unit.get("occupied", True) and (
                unit.get("champion_id") or unit.get("apiName") or unit.get("name")
            ):
                count += 1
    return count


def _state_summary(state: dict) -> dict:
    context = {}
    for key in (
        "hp", "gold", "xp", "level", "board_power", "board_strength",
        "win_streak", "loss_streak", "comp_direction", "composition_direction",
        "comp_focus", "composition_focus", "placement",
    ):
        if state.get(key) is not None:
            context[key] = state[key]
    for field in ("board", "bench"):
        count = _unit_count(state, field)
        if count is not None:
            context[f"{field}_unit_count"] = count
    return context


def _decision_ref(decision: dict) -> dict:
    return {
        key: decision.get(key)
        for key in (
            "player", "round", "step", "sequence_id",
            "player_decision_sequence", "decision_sequence", "timestamp",
        )
        if decision.get(key) is not None
    }


def _compact_decision(decision: dict, issue_codes: list[str]) -> dict:
    before = _mapping(decision.get("state_before"))
    after = _mapping(decision.get("state_after"))
    context = _mapping(decision.get("decision_context"))
    rewards = _mapping(decision.get("reward_components"))
    changes = _mapping(decision.get("unit_changes"))
    legal = _mapping(decision.get("legal_action_audit"))
    payload = _mapping(decision.get("source_payload"))
    return {
        **_decision_ref(decision),
        "action": decision.get("action_name") or decision.get("raw_action") or "UNKNOWN",
        "strategy": decision.get("strategy"),
        "strategy_reason": decision.get("strategy_reason"),
        "state_before": _state_summary(before),
        "decision_context": {
            key: context.get(key)
            for key in ("hp", "level", "gold", "xp", "board_power",
                        "composition_direction", "composition_focus", "strategy_reason")
            if context.get(key) is not None
        },
        "state_after": _state_summary(after),
        "reward": _number(decision.get("reward")),
        "reward_components": {
            key: _number(value) for key, value in rewards.items()
            if _number(value) is not None
        },
        "unit_changes": {
            "added": [
                item.get("champion_id") or item.get("name") or item.get("uuid")
                for item in (changes.get("added") or []) if isinstance(item, dict)
            ],
            "removed": [
                item.get("champion_id") or item.get("name") or item.get("uuid")
                for item in (changes.get("removed") or []) if isinstance(item, dict)
            ],
        },
        "action_validation": {
            "chosen_type_enabled": legal.get("chosen_type_enabled"),
            "chosen_action_fully_validated": legal.get("chosen_action_fully_validated"),
        },
        "issue_codes": sorted(set(issue_codes)),
        "evidence_classification": "observed",
        "confidence": (
            "high" if (before and after and (
                decision.get("player_decision_sequence") is not None
                or decision.get("sequence_id") is not None
            )) else "medium"
        ),
        "source": {
            "source_file": payload.get("source_file") or decision.get("source_file"),
            "sequence_id": decision.get("sequence_id"),
        },
    }


def _metric_summary(values: list[float]) -> dict:
    return {
        "count": len(values),
        "mean": round(mean(values), 6) if values else None,
        "min": min(values) if values else None,
        "max": max(values) if values else None,
    }


def _compact_evidence(value: Any) -> Any:
    if isinstance(value, dict):
        compact = {}
        for key, item in value.items():
            if isinstance(item, (str, int, float, bool)) or item is None:
                compact[str(key)] = item
            elif isinstance(item, list):
                compact[str(key)] = [
                    entry for entry in item[:8]
                    if isinstance(entry, (str, int, float, bool)) or entry is None
                ]
            elif isinstance(item, dict):
                compact[str(key)] = {"field_count": len(item)}
            if len(compact) >= 10:
                break
        return compact
    if isinstance(value, list):
        return [
            entry for entry in value[:8]
            if isinstance(entry, (str, int, float, bool)) or entry is None
        ]
    return value if isinstance(value, (str, int, float, bool)) or value is None else None


def _player_summary(player: str, decisions: list[dict], issues: list[dict],
                    outcomes: list[dict], *, max_examples: int) -> dict:
    action_counts: Counter[str] = Counter()
    strategy_counts: Counter[str] = Counter()
    rounds = set()
    gold_deltas: list[float] = []
    hp_deltas: list[float] = []
    level_deltas: list[float] = []
    rewards: list[float] = []
    state_observations = 0
    issue_by_decision: dict[tuple, list[str]] = defaultdict(list)
    for issue in issues:
        key = (_round_key(issue.get("round")), issue.get("step"))
        issue_by_decision[key].append(str(issue.get("code") or "UNCLASSIFIED"))

    for decision in decisions:
        action_counts[str(decision.get("action_name") or "UNKNOWN")] += 1
        strategy_counts[str(decision.get("strategy") or "UNKNOWN")] += 1
        rounds.add(_round_key(decision.get("round")))
        before = _mapping(decision.get("state_before"))
        after = _mapping(decision.get("state_after"))
        if before and after:
            state_observations += 1
        for field, target in (("gold", gold_deltas), ("hp", hp_deltas), ("level", level_deltas)):
            left, right = _number(before.get(field)), _number(after.get(field))
            if left is not None and right is not None:
                target.append(right - left)
        reward = _number(decision.get("reward"))
        if reward is not None:
            rewards.append(reward)

    indexed = []
    decision_references = {}
    for decision in decisions:
        key = (_round_key(decision.get("round")), decision.get("step"))
        codes = issue_by_decision.get(key, [])
        indexed.append((decision, codes))
        decision_references.setdefault(key, {
            **_decision_ref(decision),
            "source_file": decision.get("source_file"),
        })
    # Prefer decisions tied to findings, then preserve temporal coverage.
    selected = []
    seen = set()

    def add(decision: dict, codes: list[str]) -> None:
        identity = (
            decision.get("round"), decision.get("step"),
            decision.get("sequence_id"), decision.get("player_decision_sequence"),
        )
        if identity in seen or len(selected) >= max_examples:
            return
        seen.add(identity)
        selected.append(_compact_decision(decision, codes))

    for decision, codes in indexed:
        if codes:
            add(decision, codes)
    if decisions:
        add(decisions[0], issue_by_decision.get(
            (_round_key(decisions[0].get("round")), decisions[0].get("step")), []
        ))
        add(decisions[-1], issue_by_decision.get(
            (_round_key(decisions[-1].get("round")), decisions[-1].get("step")), []
        ))
    for decision, codes in indexed:
        add(decision, codes)

    issue_examples = heapq.nsmallest(
        12,
        issues,
        key=lambda item: {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}.get(
            str(item.get("severity") or "").upper(), 4
        ),
    )
    outcome_rows = []
    for outcome in outcomes:
        row = {
            key: outcome.get(key)
            for key in ("round", "step", "sequence_id", "combat_reward", "reward", "placement")
            if outcome.get(key) is not None
        }
        if row:
            row["relationship"] = "correlation_only_not_causality"
            outcome_rows.append(row)

    return {
        "decision_count": len(decisions),
        "round_count": len(rounds),
        "action_distribution": dict(sorted(action_counts.items())),
        "strategy_distribution": dict(sorted(strategy_counts.items())),
        "observed_state_transition_count": state_observations,
        "gold_delta": _metric_summary(gold_deltas),
        "hp_delta": _metric_summary(hp_deltas),
        "level_delta": _metric_summary(level_deltas),
        "reward": _metric_summary(rewards),
        "issue_count": len(issues),
        "issues_by_severity": dict(sorted(Counter(
            str(item.get("severity") or "UNKNOWN") for item in issues
        ).items())),
        "findings": [
            {
                "severity": item.get("severity") or "UNKNOWN",
                "code": item.get("code") or "UNCLASSIFIED",
                "round": item.get("round"),
                "step": item.get("step"),
                "message": str(item.get("message") or "")[:500],
                "classification": item.get("classification") or "unclassified",
                "confidence": item.get("confidence"),
                "source_reference": decision_references.get(
                    (_round_key(item.get("round")), item.get("step"))
                ),
                "evidence": _compact_evidence(item.get("evidence")),
            }
            for item in issue_examples
        ],
        "findings_truncated_count": max(0, len(issues) - len(issue_examples)),
        "representative_decisions": selected,
        "round_outcomes": outcome_rows[-max_examples:],
    }


def build_behavioral_report(report: dict, *, max_examples_per_player: int = 8) -> dict:
    """Build an explainable per-session/per-player report from existing evidence."""
    timeline = report.get("decision_timeline", [])
    issues = report.get("issues", [])
    outcomes = report.get("round_outcome_timeline", [])
    by_player_decisions: dict[str, list[dict]] = defaultdict(list)
    by_player_issues: dict[str, list[dict]] = defaultdict(list)
    by_player_outcomes: dict[str, list[dict]] = defaultdict(list)

    for decision in timeline:
        if isinstance(decision, dict):
            by_player_decisions[_player(decision.get("player"))].append(decision)
    for issue in issues:
        if isinstance(issue, dict):
            player = _player(issue.get("player"))
            if player.startswith("Jogador "):
                by_player_issues[player].append(issue)
    for outcome in outcomes:
        if isinstance(outcome, dict):
            player = _player(outcome.get("player"))
            if player.startswith("Jogador "):
                by_player_outcomes[player].append(outcome)

    players = sorted(
        set(by_player_decisions) | set(by_player_issues) | set(by_player_outcomes),
        key=lambda value: (0, int(value.split()[-1])) if value.startswith("Jogador ") and value.split()[-1].isdigit() else (1, value),
    )
    player_reports = {
        player: _player_summary(
            player, by_player_decisions[player], by_player_issues[player],
            by_player_outcomes[player], max_examples=max(1, int(max_examples_per_player)),
        )
        for player in players
    }

    metadata = _mapping(report.get("session_metadata"))
    coverage = _mapping(report.get("artifact_coverage_metrics"))
    integrated = _mapping(report.get("integrated_audit_metrics"))
    evaluator = _mapping(report.get("action_evaluator_decision_metrics"))
    planner = _mapping(report.get("strategic_planner_decision_metrics"))
    economic = _mapping(report.get("economic_controller_decision_metrics"))
    trace = _mapping(report.get("end_to_end_decision_trace_metrics"))
    execution = _mapping(report.get("execution_status"))

    limitations = []
    if not metadata:
        limitations.append("Metadados da sessão ausentes; identidade/encerramento não podem ser confirmados.")
    if not outcomes:
        limitations.append("Nenhum evento round_finished foi observado; resultado final da partida não está comprovado.")
    if metadata.get("termination_status") != "completed" or metadata.get("termination_reason") != "engine_finished":
        limitations.append("Status de término ausente ou não conclusivo; último snapshot vivo não prova encerramento da partida.")
    if not evaluator:
        limitations.append("Comparação PPO × Evaluator indisponível ou não produzida.")
    if not planner:
        limitations.append("Cobertura do Strategic Planner não disponível.")
    if not economic:
        limitations.append("Cobertura do Economic Controller não disponível.")
    if coverage and coverage.get("complete") is False:
        limitations.append("Auditoria de cobertura incompleta; parte dos campos/artefatos não foi validada.")
    if report.get("diagnostics_missing"):
        limitations.append(f"{report.get('diagnostics_missing')} entradas sem diagnósticos estruturados.")
    if not timeline:
        limitations.append("Nenhuma decisão estruturada disponível para análise comportamental.")

    severity_counts = Counter(
        str(issue.get("severity") or "UNKNOWN")
        for issue in issues if isinstance(issue, dict)
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "report_version": REPORT_VERSION,
        "session": {
            "match_id": metadata.get("match_id") or report.get("source"),
            "seed": metadata.get("seed"),
            "engine": metadata.get("engine"),
            "policy_class": metadata.get("policy_class"),
            "termination_status": metadata.get("termination_status"),
            "termination_reason": metadata.get("termination_reason"),
            "last_round": metadata.get("last_round"),
            "last_stage": metadata.get("last_stage"),
            "last_step": metadata.get("last_step"),
            "alive_player_ids": metadata.get("alive_player_ids"),
            "execution_status": execution.get("status"),
            "execution_complete": execution.get("complete"),
        },
        "summary": {
            "players": len(player_reports),
            "decisions": len(timeline),
            "round_outcomes": len(outcomes),
            "findings": len(issues),
            "findings_by_severity": dict(sorted(severity_counts.items())),
            "evaluator": {
                "decision_contexts": evaluator.get("decision_context_count"),
                "ppo_actions": evaluator.get("ppo_action_count"),
                "matched_actions": evaluator.get("matched_action_count"),
                "status_counts": evaluator.get("evaluator_status_counts"),
                "reconciliation": evaluator.get("reconciliation"),
                "interpretation": "Baseline observacional para revisão; não é verdade absoluta nem target de treinamento.",
            },
            "planner": {
                "decision_count": planner.get("record_count"),
                "correlated_count": planner.get("correlated_record_count"),
                "status_counts": planner.get("status_counts"),
            },
            "economic_controller": {
                "decision_context_count": economic.get("decision_context_count"),
                "correlated_action_count": economic.get("correlated_action_count"),
                "execution_count": economic.get("controller_execution_count"),
                "status_counts": economic.get("status_counts"),
            },
            "decision_trace": {
                "decision_count": trace.get("decision_count"),
                "status_counts": trace.get("status_counts"),
                "evidence_domain_counts": trace.get("evidence_domain_counts"),
                "by_player": trace.get("by_player"),
            },
            "producer_coverage_by_player": _mapping(
                _mapping(report.get("planner_controller_coverage_metrics")).get("by_player")
            ),
            "integrity": {
                "artifact_coverage_complete": coverage.get("complete"),
                "artifact_coverage_status": coverage.get("status"),
                "sequence_gap_count": integrated.get("sequence_gap_count"),
                "identity_mismatch_count": integrated.get("bridge_identity_mismatch_count"),
                "local_artifact_integrity_verified": _mapping(
                    report.get("artifact_manifest_metrics")
                ).get("local_integrity_verified"),
            },
        },
        "players": player_reports,
        "limitations": limitations,
        "interpretation_rules": [
            "Fatos observados são separados de hipóteses e correlações.",
            "Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.",
            "Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.",
            "Campos ausentes permanecem indisponíveis e nunca são tratados como zero.",
            "Ausência de evento terminal não comprova que a partida terminou.",
        ],
    }


def format_behavioral_report_markdown(behavior: dict) -> str:
    session = _mapping(behavior.get("session"))
    summary = _mapping(behavior.get("summary"))
    evaluator = _mapping(summary.get("evaluator"))
    lines = [
        "# Relatório comportamental explicável",
        "",
        "Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.",
        "",
        "## Resumo da partida",
        "",
        f"- Match: {session.get('match_id') or '—'}",
        f"- Execução da auditoria: {session.get('execution_status') or '—'} (completa: {session.get('execution_complete') if session.get('execution_complete') is not None else '—'})",
        f"- Término registrado: {session.get('termination_status') or 'não comprovado'}",
        f"- Motivo do término: {session.get('termination_reason') or '—'}",
        f"- Último round/step: {session.get('last_round') or '—'} / {session.get('last_step') or '—'}",
        f"- Jogadores: {summary.get('players', 0)} · decisões: {summary.get('decisions', 0)} · resultados de round: {summary.get('round_outcomes', 0)} · achados: {summary.get('findings', 0)}",
        "",
        "## Decisões PPO × Evaluator",
        "",
        f"- Contextos do Evaluator: {evaluator.get('decision_contexts') if evaluator.get('decision_contexts') is not None else 'não disponível'}",
        f"- Ações PPO: {evaluator.get('ppo_actions') if evaluator.get('ppo_actions') is not None else 'não disponível'}",
        f"- Correlações exatas: {evaluator.get('matched_actions') if evaluator.get('matched_actions') is not None else 'não disponível'}",
        "- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.",
        "",
    ]
    for player, data in _mapping(behavior.get("players")).items():
        actions = ", ".join(f"{name}: {count}" for name, count in _mapping(data.get("action_distribution")).items()) or "sem decisões"
        lines.extend([
            f"## {player}",
            "",
            f"- Decisões: {data.get('decision_count', 0)} · rounds: {data.get('round_count', 0)} · achados: {data.get('issue_count', 0)}",
            f"- Ações: {actions}",
            f"- Estratégias: {', '.join(f'{name}: {count}' for name, count in _mapping(data.get('strategy_distribution')).items()) or 'não observadas'}",
            f"- Δ ouro observado: média {(_mapping(data.get('gold_delta'))).get('mean') if _mapping(data.get('gold_delta')).get('mean') is not None else '—'} (n={_mapping(data.get('gold_delta')).get('count', 0)})",
            f"- Δ HP observado: média {(_mapping(data.get('hp_delta'))).get('mean') if _mapping(data.get('hp_delta')).get('mean') is not None else '—'} (n={_mapping(data.get('hp_delta')).get('count', 0)})",
            f"- Δ nível observado: média {(_mapping(data.get('level_delta'))).get('mean') if _mapping(data.get('level_delta')).get('mean') is not None else '—'} (n={_mapping(data.get('level_delta')).get('count', 0)})",
            f"- Recompensa média registrada: {(_mapping(data.get('reward'))).get('mean') if _mapping(data.get('reward')).get('mean') is not None else '—'}",
            "",
            "### Decisões representativas",
            "",
        ])
        examples = data.get("representative_decisions") or []
        if not examples:
            lines.append("Nenhuma decisão estruturada disponível.")
        for item in examples:
            before = _mapping(item.get("state_before"))
            after = _mapping(item.get("state_after"))
            lines.extend([
                f"- **Round {item.get('round', '—')} · step {item.get('step', '—')} · {item.get('action', 'UNKNOWN')}** — estratégia {item.get('strategy') or '—'}; confiança {item.get('confidence')}.",
                f"  - Antes: HP {before.get('hp', '—')}, ouro {before.get('gold', '—')}, nível {before.get('level', '—')}, tabuleiro {before.get('board_unit_count', '—')} unidades.",
                f"  - Depois: HP {after.get('hp', '—')}, ouro {after.get('gold', '—')}, nível {after.get('level', '—')}, tabuleiro {after.get('board_unit_count', '—')} unidades.",
                f"  - Achados relacionados: {', '.join(item.get('issue_codes') or []) or 'nenhum associado por identidade jogador/round/step'}.",
            ])
        lines.extend(["", "### Achados por jogador", ""])
        findings = data.get("findings") or []
        if not findings:
            lines.append("Nenhum achado atribuído diretamente a este jogador.")
        for finding in findings:
            lines.append(
                f"- **{finding.get('severity')} · {finding.get('code')} · "
                f"round {finding.get('round', '—')} · step {finding.get('step', '—')}** "
                f"({finding.get('classification')}; confiança {finding.get('confidence') or 'não informada'}): "
                f"{finding.get('message') or 'Sem descrição.'}"
            )
            source_ref = _mapping(finding.get("source_reference"))
            lines.append(
                f"  - Origem: {source_ref.get('source_file') or 'referência não mapeada'}; "
                f"sequência {source_ref.get('player_decision_sequence') or source_ref.get('sequence_id') or '—'}."
            )
            if finding.get("evidence"):
                lines.append(f"  - Evidência compacta: {finding.get('evidence')}")

        lines.extend(["", "### Resultados de round", ""])
        outcomes = data.get("round_outcomes") or []
        if not outcomes:
            lines.append("Sem resultado de round observado.")
        else:
            for outcome in outcomes:
                lines.append(
                    f"- Round {outcome.get('round', '—')}: placement {outcome.get('placement', '—')}, "
                    f"recompensa de combate {outcome.get('combat_reward', '—')} "
                    "(correlação; não prova causalidade)."
                )
        lines.append("")
    lines.extend(["## Limitações e qualidade da evidência", ""])
    limitations = behavior.get("limitations") or []
    if limitations:
        lines.extend(f"- {item}" for item in limitations)
    else:
        lines.append("- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.")
    lines.extend([
        "",
        "## Regras de interpretação",
        "",
        *[f"- {item}" for item in behavior.get("interpretation_rules", [])],
        "",
        "Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.",
        "",
    ])
    return "\n".join(lines)


def _markdown_fragment(markdown: str, prefix: str) -> str:
    import html
    import re

    rendered = []
    paragraph = []
    list_open = False

    def inline(value: str) -> str:
        value = html.escape(value, quote=True)
        value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
        value = re.sub(r"`([^`]+)`", r"<code>\1</code>", value)
        return value

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            rendered.append("<p>" + inline(" ".join(paragraph)) + "</p>")
            paragraph = []

    def close_list() -> None:
        nonlocal list_open
        if list_open:
            rendered.append("</ul>")
            list_open = False

    for raw in markdown.splitlines():
        line = raw.strip()
        if not line:
            flush_paragraph()
            close_list()
            continue
        if line.startswith("#"):
            flush_paragraph()
            close_list()
            level = min(6, len(line) - len(line.lstrip("#")))
            title = line[level:].strip()
            anchor = re.sub(r"[^a-z0-9]+", "-", title.casefold()).strip("-")
            rendered.append(
                f'<h{level} id="{prefix}-{anchor}">{inline(title)}</h{level}>'
            )
            continue
        if line.startswith("- "):
            flush_paragraph()
            if not list_open:
                rendered.append("<ul>")
                list_open = True
            rendered.append("<li>" + inline(line[2:]) + "</li>")
            continue
        close_list()
        paragraph.append(line)
    flush_paragraph()
    close_list()
    return "\n".join(rendered)


def format_audit_html(documents: dict[str, str]) -> str:
    """Render the consolidated Markdown chapters as one self-contained HTML file."""
    import html

    chapter_names = [
        name for name in sorted(documents)
        if name.endswith(".md") and name != "audit_qualidade_partida.md"
    ]
    sections = []
    toc = []
    for index, name in enumerate(chapter_names, 1):
        title = name.removesuffix(".md").replace("_", " ").title()
        anchor = f"chapter-{index:03d}"
        toc.append(f'<li><a href="#{anchor}">{html.escape(title)}</a></li>')
        sections.append(
            f'<section id="{anchor}"><h2>{html.escape(title)}</h2>'
            + _markdown_fragment(documents[name], anchor)
            + "</section>"
        )
    return "\n".join([
        "<!doctype html>",
        '<html lang="pt-BR"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>Auditoria de qualidade da partida</title>",
        "<style>body{font:16px/1.55 system-ui,sans-serif;max-width:1100px;margin:2rem auto;padding:0 1rem;color:#202124}nav{background:#f4f4f5;padding:1rem;border-radius:8px}section{border-top:1px solid #ddd;margin-top:2rem;padding-top:1rem}table{border-collapse:collapse}th,td{border:1px solid #ddd;padding:.35rem .6rem}code{background:#f4f4f5;padding:.1rem .25rem}a{color:#2457a7}</style>",
        "</head><body>",
        "<h1>Auditoria de qualidade da partida</h1>",
        "<nav><h2>Sumário</h2><ol>" + "".join(toc) + "</ol></nav>",
        *sections,
        "</body></html>",
        "",
    ])
