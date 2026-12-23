# PPO future projection delivery to the strategy head

## Decision

The current native semantic contract (v9) delivers one explicit future-plan feature group to the PPO strategy head: the active composition target level and its validity flag. The target-level value is projected into the semantic state, encoded by the semantic encoder, carried through recurrent memory, and therefore reaches the strategy head as part of its recurrent input.

No additional native field is approved as a strategy-head feature by this audit. The other fields grouped under `future_projection_delivery` are Viewer/audit metadata or provenance, not independent policy inputs. The native opportunity-cost record includes a horizon descriptor, but the current semantic policy contract exposes the normalized opportunity-cost value/availability rather than the horizon as an independent future forecast. There is no validated evidence in the current contract that the metadata fields add reliable predictive information beyond the already-delivered semantic features. They remain excluded rather than being wired into PPO speculatively.

This is a no-schema-change result: no semantic contract version bump, checkpoint migration, reward change, or training hot-path work is required.

## Coverage matrix

| Native fact / field | Source and contract | Semantic transformation | PPO consumer | Result |
|---|---|---|---|---|
| `composition_target_level_valid` + `composition_target_level_evidence_current` | `native_state_snapshot.players[].strategic_state`; native snapshot v8 / strategic-owner observation v4 | Combined validity gate; stale or invalid evidence produces an unavailable feature | Semantic encoder input, global feature offset 70 | Delivered |
| `composition_target_level` | Same native strategic-owner state; bound to active composition identity/version and target-level evidence | Normalized to `target_level / 10`; zeroed unless the validity gate passes | Semantic encoder input, global feature offset 71 → recurrent representation → `strategy_head` | Delivered |
| Current economy, board, stage/round, opportunity availability/value, priorities and composition facts | Native player snapshot and strategic-owner state | Existing semantic v9 scalar/entity/item projection | Semantic encoder → recurrent representation → `strategy_head` | Delivered as current-state/context features, not as separate forecasts |
| `opportunity_costs[].horizon_rounds`, uncertainty, source and competing-candidate identifiers | Native strategic-owner opportunity-cost rows | Retained in native provenance/diagnostic evidence; the policy semantic projection uses the existing opportunity-cost availability/value features, not these metadata as independent dimensions | No independent strategy-head input | Not approved as a new feature; predictive value and independent freshness contract are not established |
| Other `future_projection_delivery` fields | Viewer decision-context/audit record | Recorded after policy inference for audit/reporting | No PPO consumer | Viewer metadata only; excluded |
| Evaluator / Controller recommendations, scores or confidence | Diagnostic/evaluator context | Explicitly excluded from semantic policy state | No PPO consumer | Forbidden as policy input or target |

## End-to-end path

1. The engine captures the native player facts and strategic-owner state in the immutable decision snapshot.
2. Native semantic projection v9 validates the target-level plan against its evidence: active composition identity/version, selected round, current round/stage/level/gold/HP and the remaining target evidence contract.
3. The native semantic carrier publishes the 72 global features. The target-level validity flag and normalized target level occupy offsets 70 and 71.
4. `NativePPOInputBatch` adapts the packed native semantic projection without reconstructing the player state or adding Viewer metadata.
5. `TFTPolicy.encode` sends the semantic numeric state through `semantic_encoder` and the recurrent path.
6. At a strategy decision boundary, `strategy_head` receives recurrent features plus the previous-strategy and age/outcome context. The target-level signal reaches it through the recurrent features; it is not passed as a separate Viewer field or as a separate strategy-head argument.

The policy also derives a 16-value active-target-level feature vector for target-level/action conditioning. That is a separate action-policy path and must not be confused with the two global semantic features that reach the strategy head.

## Freshness and fail-closed behavior

- A target level is considered available only when the native validity and current-evidence flags agree.
- The native projection validates composition identity/version and the evidence against the current snapshot context. Invalid or stale evidence is rejected rather than silently accepted as a future plan.
- The semantic projection emits zero/unavailable target-level features when no valid current plan exists.
- The policy's selected-target-level adapter validates aligned integer levels and returns zero features for unknown target levels; invalid out-of-range values fail closed.
- Decision identity and sequence remain bound to the native batch/projection boundary. Viewer metadata does not become a substitute for policy input freshness.

## Existing regression coverage

The current code already covers the accepted path and its isolation:

- `tests/test_strategic_policy.py::test_strategy_head_receives_current_economy_recurrent_memory_and_future_target_level` changes current gold, target-level projection and recurrent memory independently, then asserts that the actual `strategy_head` input changes.
- `tests/test_semantic_policy_input.py::test_composition_target_level_features_reach_the_ppo_semantic_encoder` asserts that offsets 70–71 arrive unchanged at the semantic encoder.
- `tests/test_policy_active_target_level_features.py` covers the separate selected-target-level action-conditioning projection, including equivalence, gradients, unknown rows and invalid levels.
- `tests/test_semantic_native_projection.py` compares the native v9 carrier against the Python projection oracle and verifies the native PPO payload boundary.
- `cpp/tests/test_semantic_projection_v9.cpp` covers native semantic projection contracts and target-level evidence validation.

The tests above establish delivery and boundary behavior; they do not claim that trained weights have learned to use the signal optimally. That requires the later consolidated training/behavior validation already planned for the project.

## Scope and guardrails

- PPO remains the owner of the choice among the five strategies.
- Evaluator and Controller remain comparison/audit-only, never PPO inputs or targets.
- No parallel reward, strategy-specific reward shaping, or fixed economy rule is introduced.
- No duplicate semantic features, additional inference work, telemetry, or expensive training hot-path instrumentation is added.
- Benchmark comparison remains deferred until all planned issues are complete.
