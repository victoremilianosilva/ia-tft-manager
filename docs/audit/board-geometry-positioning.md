# Board geometry and positioning audit

## Proven geometry

The native snapshot contract declares a rectangular 4×7 board, version 1, with
row-major slot mapping:

- `row = slot // 7`
- `column = slot % 7`
- `slot = row * 7 + column`

This defines all 28 coordinate conversions. It does **not** by itself define
which rows face the opponent.

## Orientation evidence

The native implementation establishes the player-facing row convention:
`PositioningEngine` scores tanks/fighters toward lower row indices and carries
toward higher row indices; `BoardEvaluation` treats rows 0–1 as the frontline
region for protection and formation checks. `NativeSpatialContext` encodes
frontline support from a smaller row index toward a larger one.

The Viewer resolves frontline rows as `(0, 1)` only after validating the
native snapshot's exact 4×7 row-major geometry declaration. Missing, malformed,
legacy, or differently shaped geometry remains inconclusive. Orientation is
never inferred from screen layout alone. The root AuditSnapshot geometry
contract is explicitly passed into each player-board renderer.

## Matchup orientation and combat sequence

The native pairing assigns a reciprocal matchup ID, side 0/1, and explicit
board transforms (`identity` / `mirror_columns`). The combat snapshot repeats
that pairing contract and records the actual per-matchup combat sequence,
resolved phase (`combat`), and phase producer. Every serialized combat unit
retains its source board slot/row/column, transformed combat coordinates, and
catalog-backed attack range. This makes the origin and coordinate frame
traceable without confusing the local board with the mirrored combat board.

The native combat snapshot publishes versioned combat-start basic-attack
coverage in the shared combat coordinate frame. For each opposing attacker it
records UUID, source board slot, transformed combat coordinates, attack range,
nearest alive target (distance ties use the engine-unit ID), and all in-range
candidates. The selected-target threat map follows the simulator's Manhattan
distance and `distance <= attack_range` rule. It does not claim future movement,
pathing, line-of-sight, ability, item, or trait threat. Coverage is complete
only when the same-snapshot matchup, roster, origins, and ranges validate.

## Structural and tactical evidence

Role/row findings are LOW-severity structural review signals, not tactical
errors. The audit records adjacent tank/fighter support for carries and keeps
assassins distinct from carries. Missing adjacency is a review signal only.

Threat evidence is accepted only from `positioning_context` schema v1 when
the context repeats the validated 4×7 geometry contract and exact native
identity (match, player, round, strategic-context sequence, composition ID,
and version). It must also provide a supported phase (`planning` or
`combat`), complete threat-slot coverage, a non-empty evidence source, and a
finite unit attack range. Planning results are labeled predicted; generic positioning-context combat
results are labeled observed. Missing, partial, stale, malformed, or
mismatched evidence remains inconclusive.

Native combat-start evidence is consumed separately by
`assess_combat_start_threat`. It requires the `tft.combat-snapshot.v2`
phase/source and exact decision/combat sequence, the versioned matchup and
threat-coverage contracts, and the reciprocal side transforms. It verifies
that every opposing roster UUID has exactly one threat-origin record and that
each selected target resolves to the player's roster UUID/slot. The consumer
reconstructs threatened slots from the per-attacker selected-target evidence
and rejects any mismatch with the producer's summary.

The Viewer correlates each combat event to the action batch that caused that
combat before writing the decision-context record. The join requires an exact
match on engine episode, player, round, global decision sequence, and that
player's decision sequence. The assessment is therefore stored with the
originating PPO action, not with the next observation or a later action from
the same match. Missing, stale, malformed, or duplicate matches are recorded
as inconclusive; match/player identity alone is never sufficient.

The combat-snapshot consumer also validates phase, combat sequence,
matchup orientation, coverage contract, and each threat origin/range trace
before classifying a slot. The result is explicitly scoped to observed
combat-start basic attacks; unsupported or incomplete evidence remains
inconclusive. The audit must not infer threats or attack reach from role names
or row numbers.

## Same-snapshot PPO comparison

The Viewer records the sampled PPO movement action beside the native
`StrategicPositionPlanner` proposal only when match, player, round,
strategic-context sequence, lineup sequence, composition ID, and composition
version agree. Source zone/slot and destination slot are compared directly.
A stale or incomplete identity is inconclusive. The integrated Markdown audit
reports match, divergence, not-applicable, or inconclusive separately from
action legality.

The native proposal scores role fit, row, centrality, frontline presence, and
adjacent frontline support for carries. It does not consume opponent threat
maps, attack range/target access, item-specific risk, or a phase-aware tactical
threat model. A match means PPO selected the same movement as the native
proposal; it does not prove that the placement is tactically optimal.

## Isolation

All positioning diagnostics are read-only. They do not alter PPO observations,
actions, rewards, Evaluator recommendations, training labels, or game
execution.
