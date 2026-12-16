# Board geometry and positioning audit

## Proven geometry

The native snapshot contract declares a rectangular 4×7 board, version 1, with
row-major slot mapping:

- `row = slot // 7`
- `column = slot % 7`
- `slot = row * 7 + column`

This defines the 28 coordinate conversions. It does **not** define which rows
face the opponent or establish that rows 0–1 are always the frontline.

## Orientation evidence

The native implementation establishes the player-facing row convention:
`PositioningEngine` scores tanks/fighters toward lower row indices and carries
toward higher row indices; `BoardEvaluation` treats rows 0–1 as the frontline
region for protection and formation checks. `NativeSpatialContext` also
encodes frontline support from a smaller row index toward a larger one.

The Viewer may resolve frontline rows as `(0, 1)` only after validating the
native snapshot's exact 4×7 row-major geometry declaration. Missing, malformed,
legacy, or differently shaped geometry remains inconclusive. The Viewer must
not infer orientation from screen layout alone.

## Interpretation

When orientation is proven, role/row findings are low-severity structural
review signals. They are not tactical errors: attack range, enemy threats,
target access, items, traits, stage, and protection context may justify unusual
placements. Those facts are not inferred from a row number. No frontline or
backline claim is rendered while orientation is unverified.

## Same-snapshot PPO comparison

The Viewer records the sampled PPO movement action beside the native
`StrategicPositionPlanner` proposal only when match, player, round,
strategic-context sequence, lineup sequence, composition ID, and composition
version agree. Source zone/slot and destination slot are compared directly.
A stale or incomplete identity is inconclusive. The comparison is exported to
the integrated Markdown audit as match, divergence, or inconclusive.

The audit also records whether a carry has an adjacent tank/fighter in a
preceding row. Missing adjacency is a LOW-severity structural review signal,
not a tactical error.

Threat evidence is accepted only from `positioning_context` schema v1 when
the context repeats the validated 4×7 geometry contract and exact native
identity (match, player, round, strategic-context sequence, composition ID,
and version). It must also provide a supported phase (`planning` or
`combat`), complete threat-slot coverage, a non-empty evidence source, and a
finite unit attack range.
Planning results are labeled predicted; combat results are labeled observed.
Missing, partial, stale, or mismatched evidence stays inconclusive. The current
native snapshot does not yet publish this threat context, so the production
audit will remain inconclusive for enemy-threat conclusions until a producer
supplies it.

The native proposal currently scores role fit, row, centrality, and frontline
presence. The offline audit now consumes a versioned `positioning_context`
only when it contains phase, unit attack range, a complete threatened-slot
map, and an explicit evidence source. A covered slot is marked threatened or
clear; missing, partial, malformed, or range-incomplete evidence remains
inconclusive. The current Engine snapshot does not yet publish this tactical
context, so live audit results remain inconclusive for threat-dependent
conclusions. A match means PPO selected the same movement as the native
proposal, not that the placement is proven tactically optimal.

The audit is diagnostic-only. It does not alter PPO observations, actions,
rewards, Evaluator recommendations, or training labels.
