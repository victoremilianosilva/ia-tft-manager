# Issue #866 — indexed temporal correlation

## Hotspot addressed

The integrated audit correlated every PPO action with Composition Intelligence snapshots by building a filtered list for each action and running a linear nearest-timestamp scan. For a player/round with A actions and S snapshots, that repeated work is O(A × S), and repeatedly allocates temporary lists.

## Change

- Build timestamp-sorted snapshot buckets once per player/round.
- Index buckets by composition ID, composition version, and exact composition identity.
- For fully identified decisions, select the eligible bucket directly and use binary search to find the nearest timestamp.
- Preserve the 30-second availability threshold, identity eligibility rules, original source record, and stable original-order tie breaking for equally distant timestamps.
- Keep all work in explicit offline audit generation; no training or live-match instrumentation.

## Validation and limitations

Unit tests compare indexed nearest selection with the previous stable linear `min` semantics for exact hits, boundaries, equidistant ties, duplicate timestamps, and empty buckets.

This change reduces repeated candidate filtering/scanning in the fully identified path from O(A × S) to O(S log S + A log S). It adds sorted index references during audit generation; it does not claim a measured wall-time or RSS improvement. A consolidated equivalent benchmark remains reserved for issue #849 and requires explicit authorization.
