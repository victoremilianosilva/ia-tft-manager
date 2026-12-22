# Issue 797 — GRU hidden-state lifecycle audit

## Scope and conclusion

The existing GRU state flow is persistent and scoped to the engine instance, episode, and player. The Viewer and PPO trainer use separate state owners, and the recurrent tensor is handed back to the next inference/rollout decision. No GRU size or architecture change is justified by this audit.

## Viewer

- `ViewerSession` owns one hidden-state row per player seat in `recurrent_states`.
- The owner key is `(engine_instance_id, episode_id, player_id)`; a changed key clears only that seat before its next policy inference.
- `_action_for_player` passes the seat's stored state to the GRU and copies the returned `next_recurrent_state` back into that same seat.
- A dead/eliminated seat emits PASS and clears its recurrent state and owner key. If that seat later becomes active, the missing owner key forces a fresh-state path.
- Loading a checkpoint initializes a fresh state matrix and clears all player owner keys.
- The reset operation is now centralized in `_reset_player_recurrent_memory`, used for both identity changes and eliminated seats. This is behavior-preserving and makes seat isolation directly testable.

## Training / rollout

- Trainer allocates one `recurrent_state` row per native agent and one identity slot per agent.
- Agent identity uses `(engine_instance_id, episode_id, player_id)`. An identity change clears only that agent row and sets its `memory_episode_start` flag.
- Each action passes the current state into `_get_action_and_value_impl`; the returned state becomes the state for the next action.
- After native transitions, player-done and lobby-done flags zero the corresponding rows. Identity changes discovered at the next native input also reset that agent before inference/bootstrap.
- The rollout stores the recurrent input state and episode-start flag per step/agent. Recurrent minibatches preserve each agent's temporal order; replay uses the stored initial state and local episode-start resets.

## Policy sequence contract

- A missing initial state is initialized to zeros.
- An explicit `episode_start` masks only the corresponding batch row before the GRU step.
- The sequence path applies the same per-agent reset semantics across time.
- Deterministic and stochastic action selection share the same recurrent-state update path; sampling mode does not alter memory ownership.

## Tests added

- Sequential deterministic and stochastic inference: returned hidden state is supplied to the next decision and changes its result relative to a fresh zero state.
- Per-agent episode-start reset: the reset row matches an independent zero-state inference while the continuing row matches inference from its prior state.
- Viewer reset isolation: clearing one player's memory does not mutate any other player's state or identity; reset can be reused for elimination and identity-change paths.

## Performance

No per-decision instrumentation, additional hidden-state copies, serialization, or new model components were added. The only production change centralizes two existing reset operations. Consolidated performance comparison remains deferred until all planned audit issues are complete.

## Remaining validation boundary

These tests validate the policy's sequential handoff semantics, per-agent reset behavior, rollout storage contract, and Viewer seat-reset helper. A full live Viewer match remains the end-to-end confirmation that native engine identity changes and elimination events occur in the expected order; the current implementation's call sites were traced above.
