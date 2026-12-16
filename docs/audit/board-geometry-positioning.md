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

Role-versus-row checks are enabled only when the player snapshot contains a
native, versioned `board_orientation_contract`:

- `contract_id = tft.board-orientation`
- `contract_version = 1`
- `source = native_engine`
- `frontline_rows` is a non-empty list of unique row indices in [0, 3].

Viewer-authored assumptions, missing metadata, malformed contracts, and old
snapshots remain inconclusive. The current geometry declaration alone is not
orientation evidence.

## Interpretation

When orientation is proven, role/row findings are low-severity structural
review signals. They are not tactical errors: attack range, enemy threats,
target access, items, traits, stage, and protection context may justify unusual
placements. Those facts are not inferred from a row number. No frontline or
backline claim is rendered while orientation is unverified.

The audit is diagnostic-only. It does not alter PPO observations, actions,
rewards, Evaluator recommendations, or training labels.
