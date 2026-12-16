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

The audit is diagnostic-only. It does not alter PPO observations, actions,
rewards, Evaluator recommendations, or training labels.
