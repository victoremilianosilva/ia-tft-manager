"""Offline analysis of Viewer policy-decision JSONL distribution diagnostics.

Expected input is the existing policy_decision_context stream (one JSON object
per line). This tool is opt-in and never runs in the training hot path.
"""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter, defaultdict
from pathlib import Path


def _distribution_rows(record):
    output = record.get("policy_output", {})
    if not isinstance(output, dict):
        return []
    rows = output.get("distributions", [])
    return rows if isinstance(rows, list) else []


def analyze_records(records, concentration_threshold=0.99):
    by_head_context = defaultdict(list)
    for record in records:
        if not isinstance(record, dict):
            continue
        context = (
            str(record.get("stage", "unknown")),
            str(record.get("round", "unknown")),
        )
        for distribution in _distribution_rows(record):
            if not isinstance(distribution, dict):
                continue
            probabilities = distribution.get("probabilities")
            mask = distribution.get("mask")
            logits = distribution.get("logits")
            head = distribution.get("head")
            selected = distribution.get("selected")
            if not isinstance(head, str) or not isinstance(probabilities, list):
                continue
            if not isinstance(mask, list) or len(mask) != len(probabilities):
                continue
            if not isinstance(logits, list) or len(logits) != len(probabilities):
                continue
            legal = [i for i, allowed in enumerate(mask) if bool(allowed)]
            if not legal:
                continue
            probs = [float(value) for value in probabilities]
            legal_probs = [probs[i] for i in legal]
            if any(not math.isfinite(value) or value < 0.0 for value in probs):
                continue
            if not math.isclose(sum(probs), 1.0, rel_tol=1e-4, abs_tol=1e-5):
                continue
            if any(probs[i] > 1e-7 for i in range(len(probs)) if i not in legal):
                continue
            ranked = sorted(legal, key=lambda index: probs[index], reverse=True)
            top_probability = probs[ranked[0]]
            second_probability = probs[ranked[1]] if len(ranked) > 1 else 0.0
            legal_logits = sorted((float(logits[i]) for i in legal), reverse=True)
            entropy = -sum(p * math.log(max(p, 1e-30)) for p in legal_probs if p > 0)
            selected_index = int(selected) if selected is not None else -1
            by_head_context[(head, context)].append({
                "selected": selected_index,
                "selected_legal": selected_index in legal,
                "legal_count": len(legal),
                "top_action": ranked[0],
                "top_probability": top_probability,
                "probability_margin": top_probability - second_probability,
                "logit_margin": (
                    legal_logits[0] - legal_logits[1] if len(legal_logits) > 1 else None
                ),
                "entropy_nats": entropy,
            })

    heads = defaultdict(list)
    for (head, context), rows in by_head_context.items():
        actionable = [row for row in rows if row["legal_count"] >= 2]
        if not actionable:
            continue
        dominant = Counter(row["top_action"] for row in actionable).most_common(1)[0]
        selected_counts = Counter(
            row["selected"] for row in actionable if row["selected_legal"]
        )
        heads[head].append({
            "stage": context[0],
            "round": context[1],
            "samples": len(actionable),
            "selected_action_frequencies": dict(selected_counts),
            "legal_alternatives_min": min(row["legal_count"] for row in actionable),
            "mean_entropy_nats": sum(row["entropy_nats"] for row in actionable) / len(actionable),
            "mean_top_probability": sum(row["top_probability"] for row in actionable) / len(actionable),
            "mean_probability_margin": sum(row["probability_margin"] for row in actionable) / len(actionable),
            "mean_logit_margin": (
                sum(row["logit_margin"] for row in actionable if row["logit_margin"] is not None)
                / sum(row["logit_margin"] is not None for row in actionable)
            ),
            "dominant_action": dominant[0],
            "dominant_action_fraction": dominant[1] / len(actionable),
            "concentrated_99_percent": (
                all(row["top_probability"] >= concentration_threshold for row in actionable)
            ),
        })

    result = {}
    for head, contexts in heads.items():
        selected_action_counts = Counter()
        for context in contexts:
            selected_action_counts.update(context["selected_action_frequencies"])
        dominant_by_context = Counter(
            context["dominant_action"] for context in contexts
            if context["dominant_action_fraction"] >= concentration_threshold
        )
        result[head] = {
            "contexts_with_multiple_legal_actions": len(contexts),
            "contexts_concentrated_99_percent": sum(
                item["concentrated_99_percent"] for item in contexts
            ),
            "persistent_same_action_collapse": (
                len(contexts) >= 2
                and bool(dominant_by_context)
                and dominant_by_context.most_common(1)[0][1] >= 2
            ),
            "dominant_action_context_frequency": dict(dominant_by_context),
            "selected_action_frequencies": dict(selected_action_counts),
            "contexts": contexts,
        }
    return {
        "schema_version": 1,
        "contract_id": "tft.ppo.policy-distribution-collapse-analysis.v1",
        "concentration_threshold": float(concentration_threshold),
        "heads": result,
        "interpretation": (
            "A 99% concentration is only flagged as persistent when the same "
            "dominant action appears in at least two distinct stage/round contexts "
            "with at least two legal alternatives. This is a diagnostic signal, "
            "not proof of collapse or strategic error."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Viewer policy-decision JSONL")
    parser.add_argument("--output", type=Path, default=Path("reports/policy_distribution_collapse.json"))
    parser.add_argument("--threshold", type=float, default=0.99)
    args = parser.parse_args()
    if not 0.0 < args.threshold <= 1.0:
        parser.error("--threshold must be in (0, 1]")
    if not args.input.is_file():
        raise FileNotFoundError(args.input)
    records = []
    with args.input.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at line {line_number}: {exc}") from exc
    result = analyze_records(records, args.threshold)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    markdown = [
        "# PPO policy distribution concentration", "",
        f"- Input: {args.input}",
        f"- Threshold: {args.threshold:.1%}",
        f"- Heads analyzed: {len(result['heads'])}", "",
    ]
    for head, summary in sorted(result["heads"].items()):
        markdown.extend([
            f"## {head}",
            f"- Contexts with multiple legal actions: {summary['contexts_with_multiple_legal_actions']}",
            f"- Contexts concentrated at threshold: {summary['contexts_concentrated_99_percent']}",
            f"- Persistent same-action concentration: {summary['persistent_same_action_collapse']}",
            "",
        ])
        for context in summary["contexts"]:
            markdown.append(
                f"- {context['stage']}/{context['round']}: "
                f"entropy={context['mean_entropy_nats']:.4f}, "
                f"top_p={context['mean_top_probability']:.4f}, "
                f"prob_margin={context['mean_probability_margin']:.4f}, "
                f"logit_margin={context['mean_logit_margin']:.4f}"
            )
        markdown.append("")
    markdown.append(result["interpretation"])
    args.output.with_suffix(".md").write_text("\n".join(markdown) + "\n", encoding="utf-8")
    print(json.dumps({
        "heads": len(result["heads"]),
        "output": str(args.output),
        "markdown": str(args.output.with_suffix(".md")),
    }, indent=2))


if __name__ == "__main__":
    main()
