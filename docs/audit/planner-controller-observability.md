# Planner / Economic Controller observability

The Viewer audit produces \`audit_planner_controller_cobertura.md\` and the
structured \`planner_controller_coverage_audit\` section in \`audit_report.json\`.

## Evidence chain

Each trace is correlated only through the end-to-end decision trace's exact
composition identity. No match is inferred from a nearby round, timestamp, or
sequence. The audit reports the following stages independently:

- **invoked**: an explicit native lifecycle marker says the producer ran.
- **emitted**: its output payload was included in the diagnostic record.
- **persisted / parsed**: the exact composition record was found in the
  persisted JSONL artifact and successfully parsed.
- **consumed by ContextBridge**: the bridge exposes fields derived from the
  producer output.
- **consumed by PPO**: a matching semantic-v8 policy carrier contains the
  factual features exposed by the producer. This means delivered at the policy
  boundary, not that a neural-network layer assigned a measurable causal weight.
- **available / quality / reason**: decision availability is kept separate from
  the evidence-quality classification and its reason. The report aggregates
  quality counts independently from invocation/delivery coverage.
- **recommendation state**: distinguishes a present decision, insufficient
  evidence, no candidate with an explicit reason, and a legitimate
  no-recommendation result when the producer says evidence was sufficient.

If no payload and no lifecycle marker exist, the status is
\`not_observable\`, not \`not_invoked\`. If a JSONL parse error has no recoverable
identity, it is counted globally and is not assigned to an arbitrary decision.
Missing values remain null; null is never converted to numeric zero.

## Native diagnostic payload

The native composition diagnostic now includes:

- \`strategic_planner_decision.input_context\`: the evidence context, provenance,
  owned units, anchor candidates, candidate-generation rejection counts, and
  action-candidate cost/evidence provenance.
- \`economic_controller_decision\`: the direct posture decision, evidence used,
  missing/invalid evidence, pressure scores, input values, availability flags,
  and source/horizon metadata.
- \`producer_lifecycle\`: explicit invocation/emission/availability/quality/
  reason markers for Strategic Planner, Economic Controller, and ContextBridge.
- \`runtime_execution.stages\`: the debug trace of those stages, when diagnostic
  debug capture is enabled.

Shadow recommendations remain diagnostic-only. They are not copied into PPO
observations, action masks, action targets, or rollout labels.

## Semantic v8 delivery contract

The audit decodes only the native semantic-v8 carrier after checking the
contract ID, 64-character contract hash, exact decision identity, 7,958 numeric
features, and 42 champion slots.

The global feature layout is defined by
\`cpp/include/lobby/SemanticProjectionV8.hpp\`:

| Numeric positions | Meaning |
|---|---|
| 0–16 | HP, damage, alive, wins/losses, gold, level, XP, streaks, interest, placement, opponent presence, stage and round |
| 17–20 | active composition, direction, pivot-candidate and opportunity-cost availability |
| 21–23 | free board slots, free bench slots and actions taken |
| 24–51 | board-move ages |
| 52–53 | planner-output availability and strategic-refresh failure |
| 54–69 | board-quality, positioning, structure, frontline/backline and trait metrics |

Each of the 42 entity slots has 45 features. Offsets 39–44 encode per-unit
priority, intent, lineup selection, lineup target, opportunity-cost value, and
opportunity-cost availability. The remaining entity features include active,
core, direction and pivot membership, copy progress, target profile and traits.

The policy receives compact factual features, not the entire diagnostic
recommendation object. The audit also flags evidence-usage telemetry gaps; in
particular, the current EconomicController scoring formula references stage in
its experience-investment score without listing stage in its evidence-used
telemetry or guarding that term with stage availability. This is surfaced as an
audit finding rather than silently treated as validated evidence.

The audit explicitly identifies fields not directly encoded in semantic v8,
including XP-to-next, projected next-round income,
incoming-damage and elimination-risk estimates, progression plan, raw
board-power/relative-power values, planner candidate scores/rejection reasons,
and cost provenance/horizon/uncertainty. Some strategic membership is delivered
as per-unit flags rather than as a textual direction recommendation.

Economic and strategic recommendations, confidence scores, and Evaluator
actions are intentionally excluded from PPO policy input. The audit does not
treat their absence as a delivery failure.
