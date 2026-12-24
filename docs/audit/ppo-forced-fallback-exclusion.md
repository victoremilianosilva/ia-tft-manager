# Forced/fallback action provenance — issue #825

## Scope
This opt-in/offline audit contract adds no per-step instrumentation, tensor,
synchronization, or logging to the PPO hot path. It normalizes persisted
execution evidence and exact policy-row metadata.

## Per-event separation
The normalized row retains sampled proposal only when an exact policy decision
exists, requested action, effective executed action, event and policy decision
sequences, fallback status/reason, trajectory validity, optimizer validity, and
policy-loss/statistics eligibility. Missing policy identity is never synthesized
by nearest-time, cross-player, or cross-episode matching. A request without an
exact policy source remains requested_action, not proposed_action.

## Known reason aliases
- timeout: preparation_timeout, timeout
- eliminated_player: eliminated_seat, eliminated_player
- no_positive_action: no_positive_movement_reward, no_positive_action
- backline_positioning_fallback: viewer_backline_fallback_at_5s, backline_fallback
- forced_pass: forced_pass
- forced_move_bench: forced_move_bench

Unrecognized or absent causes remain UNKNOWN. Explicit action_source values forced,
fallback, heuristic, or environment also classify the row as fallback.

## PPO learning boundary
The current Trainer derives transition_valid from active_agents and passes that
mask as both trajectory_valid and optimization_valid to RolloutBuffer. Eliminated
or inactive seats therefore do not enter optimizer minibatches. RolloutBuffer
enforces optimization_valid ⊆ trajectory_valid; get_batches selects only
optimization-valid rows. A valid environment reward may remain in trajectory/
return accounting, but a forced/fallback execution must not count as a sampled
policy action in policy loss, action-frequency behavior statistics, or policy
action attribution.

The audit helper does not change runtime behavior or RewardManager formulas.
Runtime training currently has no separate generic override/fallback action-source
carrier at Trainer's sampling boundary; Viewer/execution events are audit evidence,
not PPO targets. Such evidence must be joined by exact identity before eligibility
is asserted.

## Historical limitation
The analyzed session contained 704 events (423 policy-attributed and 281
forced/fallback: 241 PASS, 40 MOVE_BENCH). A reason can only be normalized if
the event actually persisted it. Missing historical reasons remain UNKNOWN;
this change does not fabricate causes or claim to add native runtime persistence.
