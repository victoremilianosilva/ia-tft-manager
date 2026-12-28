# Issue #844 — PPO strategy provenance audit

## Scope
Opt-in Viewer/session audit only. This change records decision-time PPO strategy-head
evidence and classifies reconstructability. It does not change strategy selection,
training rollouts, rewards, or the Evaluator boundary.

## Decision-time evidence
At a fresh strategy boundary, the Viewer records the exact strategy-head input,
pre-mask and post-mask logits, legal mask, probabilities, previous/sampled/active
strategy IDs, boundary reason, compact age/outcome context, recurrent-state norms,
and engine/episode/player identity. Raw hidden-state tensors are not duplicated;
the exact recurrent feature vector already fed to the strategy head remains the
head-input evidence.

## Classification
- `selected_new`: a new PPO strategy was sampled at a valid boundary.
- `retained_previous`: no boundary occurred and the prior posture remained active.
- `reset_without_prior_strategy`: recurrent identity reset left no prior posture.
- `invalid_mask`: a boundary was requested but the legal strategy mask is absent/empty.
- `fallback`: explicitly marked fallback; excluded from PPO strategy-learning evidence.
- `inconclusive`: required identity or decision provenance is unavailable.

Context factors carry source and validity metadata. They are decision-time evidence,
not post-hoc causal explanations. Missing/stale evidence is never filled from nearby
rounds. Evaluator output remains diagnostic-only and is not a teacher, policy input,
or training target.

## Performance
The new evidence is serialized only in Viewer inference. No Trainer hot-path
instrumentation, training, match, or benchmark is introduced.
