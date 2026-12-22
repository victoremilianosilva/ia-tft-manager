# Viewer Decision Identity Contract

**Schema ID:** `tft.viewer.decision-identity`  
**Schema version:** `1`  
**Scope:** Viewer audit/projection only; never a PPO observation or training input.

## Purpose

Provide one deterministic identity for each observed PPO decision so that the
native decision context, selected action, execution record, and later evidence
can be reconciled without timestamp matching, row proximity, or inferred IDs.

## Identity fields

| Field | Meaning | Preservation rule |
|---|---|---|
| `match_id` | Outer Viewer session/match namespace | Preserve the session namespace. |
| `engine_instance_id` | Native Engine instance | Preserve the original value and include it in native identity when present. |
| `engine_match_id` | Native Engine episode/match identity | Preserve the source field and type. |
| `episode_id` | Native episode alias when emitted by the producer | Preserve separately; do not erase it when `engine_match_id` is also present. |
| `player_id` | Player/seat identity | Integer; never inferred from another player's record. |
| `round` | Player decision round | Integer normalized only from the explicit source round. |
| `player_decision_sequence` | Per-player decision sequence | Preserve the native integer and its player namespace. |
| `decision_sequence` | Global native snapshot/decision sequence | Preserve the native integer and Engine namespace. |
| `stage` | Native game stage | Preserve when present; otherwise unavailable. |

## Namespaces and deterministic ID

### Native identity: `native-v2`

A native identity requires a valid Viewer match, player, round, per-player
sequence, and the complete pair `engine_match_id` + `decision_sequence`.
When `engine_instance_id` is present, it is retained as an exact guard against
cross-instance matches and included in the public `decision_id`. It is kept
outside the base join key so an instance mismatch can be classified explicitly
rather than silently becoming an unmatched record.

The key is serialized as a compact JSON array in this order:

```text
[
  "native-v2",
  match_id,
  engine_match_id_as_string,
  player_id,
  round,
  player_decision_sequence,
  decision_sequence
]
```

The public `decision_id` is `decision-v1:` followed by the compact JSON
serialization of `[identity_key, engine_instance_id_or_null]`. Original source
values remain available in the sibling identity fields; key normalization does
not rewrite the source payload.

### Legacy identity: `legacy-v1`

Legacy identity is allowed only when both native episode and global sequence
are absent and no Engine instance ID is supplied. It remains explicitly
namespaced as legacy and is never counted as an exact native-v2 match.

### Incomplete identity

A partial native identity is `identity_unavailable` and produces no
`decision_id`. This includes:
- only one of `engine_match_id` and `decision_sequence`;
- an Engine instance ID without the complete native episode/sequence pair;
- invalid player, round, or sequence values.

Do not downgrade partial native identity to legacy. Do not fill missing values
from timestamps, event order, nearby rows, Evaluator output, or another player.

## Strategy and phase provenance

The action projection records the PPO-owned
`ppo_strategy_decision.active_strategy`, its boundary/transition metadata,
and the native `stage` and `round`. A compact top-level context may omit
fields present in the structured decision payload; projection merges the two
with explicit top-level values taking precedence, without fabricating values.

Evaluator recommendations and Controller/Planner shadow decisions remain
separate diagnostic namespaces. They are not inputs to the identity key,
PPO observation, strategy, action mask, reward, fallback, or inference.

## Compatibility and versioning

- Consumers must check `schema_id` and `schema_version`.
- Additive optional fields may be introduced without changing the identity
  tuple only when they do not alter identity semantics.
- Any change to tuple ordering, namespace semantics, required fields, or
  `decision_id` serialization requires a schema-version increment and
  explicit compatibility handling.
- Duplicate keys remain ambiguous; mismatched or missing identities remain
  unavailable. No consumer may resolve them by temporal proximity.
