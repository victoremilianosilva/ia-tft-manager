# Forced/fallback action provenance — issue #825

## Scope

This is an opt-in/offline audit contract, not runtime training telemetry. It adds
no per-step instrumentation, tensor, synchronization, or logging to the PPO hot
path. It normalizes persisted execution evidence and exact policy-row metadata.

## Per-event separation

The normalized row retains the sampled proposal (when exact policy provenance
exists), requested action, effective executed action, event and policy decision
sequences, fallback status/reason, trajectory validity, optimizer validity, and
policy-loss/statistics eligibility. Missing policy identity is never synthesized
by nearest-time, cross-player, or cross-episode matching.

## Known reason aliases

- timeout: preparation_timeout, timeout
- eliminated_player: eliminated_seat, eliminated_player
- no_positive_action: no_positive_movement_reward, no_positive_action
- backline_positioning_fallback: viewer_backline_fallback_at_5s, backline_fallback
- forced_pass: forced_pass
- forced_move_bench: forced_move_bench

Unrecognized or absent causes remain UNKNOWN.

## PPO learning boundary

A valid environment reward may remain in trajectory/return accounting, but a
forced/fallback execution must not count as a sampled policy action in policy
loss, action-frequency behavior statistics, or policy-action attribution.
RolloutBuffer uses trajectory_valid and optimization_valid, with the latter a
subset of the former and the minibatch row-selection mask. This audit helper
does not change runtime behavior or RewardManager formulas.

## Historical limitation

The analyzed session contained 704 events (423 policy-attributed and 281
forced/fallback: 241 PASS, 40 MOVE_BENCH). A reason can only be normalized if
the event actually persisted it. Missing historical reasons remain UNKNOWN;
this change does not fabricate causes or claim to add native runtime persistence.
