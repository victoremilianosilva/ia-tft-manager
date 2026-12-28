# PPO unit-intent input and comparison

## Scope

The retired global strategy labels `ECON`, `STABILIZE`, `FAST8`, `SLOWROLL`, `ALL_IN`, and `WINSTREAK` are not part of the active native PPO observation, policy, trainer, or engine projection path. A regression test keeps them out of those runtime files. Historical references outside the runtime path are not treated as active features.

## Evaluator intent as policy context

The per-unit `UnitIntent` values already arrive in semantic-state v8. The native semantic-state v8 payload keeps its scalar field for transport compatibility, but the policy removes those 42 scalar intent positions before encoding and replaces them with a categorical one-hot representation for each board/bench/shop slot. The seven codes are the six planner classes plus code 6 for `UNKNOWN`.

A unit without a planner row, or without a native champion identity, is encoded as `UNKNOWN`; it is never silently converted to `KEEP`. Semantic-state v8 remains unchanged, so this does not require a semantic contract version bump.

## Checkpoint compatibility

The policy encoder input removes one scalar intent column per entity and adds seven one-hot columns per entity. For a v8 checkpoint, the old numeric and embedding weights are copied to their corresponding new positions. Each removed scalar weight is projected into the seven categorical weights using `intent_code / 6`; this preserves the old scalar contribution exactly for all seven codes at migration time.

Adam's first and second moments are projected with the same column mapping; second moments use the squared class scale. Existing moments and optimizer step are retained. The run manifest receives a narrow migration record from policy architecture v2 to v3, preserves the experiment's original initialization hash, and records the migrated resume-state hash separately. That migration is accepted only when Engine artifact, catalogs, runtime, semantic/action/reward contracts, and all non-intent policy dimensions still match. Training settings must remain identical except for `checkpoint_path` and `total_updates`, the two resume fields already excluded by the training-resume contract. After migration, a PR merge may update the commit SHA only when the source tree hash is identical; a changed source tree is rejected. Other optimizer state, scheduler state, training update, and RNG state continue through the existing resume path. Unexpected key or shape changes are rejected rather than silently dropping weights.

## PPO-owned action intent

PPO intent labels are derived from the sampled action and factual pre-action unit identities, not from the evaluator label:

| PPO action evidence | PPO action-intent label |
| --- | --- |
| Buy a champion not currently owned | `SEEK` |
| Buy another copy of an owned champion that is below 3 stars | `UPGRADE` |
| Sell a selected bench unit | `SELL_CANDIDATE` |
| Deploy a bench unit or reposition a board unit | `KEEP` |\n| Combine two copies of the same champion below 3 stars | `UPGRADE` |
| Move a bench unit onto an occupied board slot with a different champion | `REPLACE` for the displaced unit |\n| Reposition two different units already on the board | `KEEP` for both units |
| Explicit `PASS` | `HOLD` for owned units |
| No unit-specific evidence, or no possible star upgrade for a max-star duplicate | `UNKNOWN` |

Only action-affected units with a valid evaluator label are included in the agreement and confusion-matrix metrics. Unaffected units remain `UNKNOWN` and are excluded; this avoids pretending that a single sampled action reveals the strategic intention for every unit.

The comparison is diagnostic-only, sampled every ten rollout steps. TensorBoard stores aggregate class counts, coverage, agreement/confusion metrics, and compact per-unit records (batch slot, entity slot/area, champion ID, both labels, and match result). It does not add an imitation loss, reward term, or evaluator-to-PPO label target. The PPO policy is free to disagree with the evaluator.

## Interpretation

This is an action-grounded, one-decision-horizon comparison. It is not claimed to be a second strategic planner or a learned six-class classifier. The labels answer: *what did PPO's selected action imply for the units it actually touched?* Strategic labels for untouched units require evidence over a longer horizon and must not be fabricated from a single action.


## Executed-action and native-state reconciliation

The Viewer decision trace correlates each composition intention with the exact PPO
decision identity and reports selected action, executed action, and execution origin
separately. Unit deltas are derived from the native before/after board and bench
snapshots using champion identity; stable UUIDs are used to recognize movement,
star changes, and item changes when present. No slot or position is synthesized.

Coverage distinguishes an observed delta, a complete snapshot with no unit delta,
an incomplete snapshot, and an unavailable unit identity. Execution is independently
classified as policy-executed, forced/fallback, selected/executed mismatch, or
unconfirmed. Reports include counts by intent and action. These are read-only
diagnostics: Planner intent does not become a PPO label, target, reward, or policy
input. A state delta is evidence of a transition, not proof that the intention
caused it.
