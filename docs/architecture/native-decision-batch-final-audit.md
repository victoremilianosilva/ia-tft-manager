# Auditoria final — Native Decision Batch

**Audited source head:** \`1ffb8fd97bda84e43f31ee929c472f7f672ab287\`  
**Audit/test follow-up:** \`e20ee96eca1ca895b5d194685b9a8f9330c43bac\`  
**Implementation PR:** #597  
**Scope:** issues #602–#609 and the production path C++ Engine → NativeDecisionBatch → Policy → Rollout → GAE → PPO → Trainer.

## Executive result

The production path now consumes native observations, packed masks, semantic v8 carriers, typed action/event provenance, and terminal reward components. Python performs policy inference/training and validates the native contracts; it does not reconstruct the authoritative lobby state from player/event dictionaries.

The remaining Python work is limited to the policy/PPO algorithm, tensor/device views, compact identity/contract validation, update-level metrics, terminal bookkeeping, and explicitly requested diagnostics. These are intentional consumers, not duplicate Engine state reconstruction.

## Traceability: original findings → implementation → evidence

| Original finding | Owner | Final implementation / evidence | Status |
|---|---:|---|---|
| Legacy action shaping still runs although action reward is neutral | #602 | \`PlayerEnv::step\` returns \`action_reward = 0.0\`; retired purchase/reroll/sale/composition shaping and its history are absent. \`RewardModel.hpp\` retains combat, placement and item audit annotations only. | Resolved |
| Duplicate mask copies/rebuilds and repeated move validation | #603 | Native mask generation is centralized in \`ActionMaskEngine\`; move preflight is reused only when action and \`mask_generation\` match. Mutations invalidate the cached preflight. | Resolved |
| Full audit snapshots and static catalog work are built for every PPO decision | #604 | Audit snapshot is optional on the PPO path; semantic v8 projection is built from native state, catalog-derived data is cached/shared, and ItemFitCache validates profile revisions. Full audit remains available to Viewer/public callers. | Resolved |
| Eager Python dict/list materialization of players and events | #605 | Action traces, ActionOutcomeEvents and temporal events travel in \`NativeRolloutActionContextBatch\`; PPO validates the native carrier without indexing its mapping adapter. Full mappings are cold-path diagnostics/API output. | Resolved |
| Combat event loop scans all units for effects and burns | #606 | Generic effect descriptors and active burns are indexed; counters/tests prove visits are limited to indexed candidates while deterministic order/tick behavior is preserved. | Resolved |
| Duplicate PPO distributions/entropy, repeated finite checks, device copies and per-transition metrics | #607 | Categorical distributions are reused for sampling/log-probability; entropy is optional; semantic finiteness is validated at trust boundaries; device is configurable; anti-loop metrics are read at update boundaries. | Resolved |
| No integrated proof that native experience changes PPO parameters | #608 | \`test_native_lobby_experience_reaches_gae_and_updates_policy\` executes a real native lobby through Rollout, GAE, PPO.update and optimizer step, asserting finite values/gradients and changed trainable parameters. | Resolved |
| Independent lobbies execute sequentially | #609 | Persistent configurable C++ worker pool runs independent Engine reset/step/autoreset tasks; stable indexed results, barrier/error invalidation, per-Engine ownership and serial fallback for audit sidecars. | Resolved |

## Nine-action trace: Policy → masks/preflight → Engine → factual result/event

The six-integer action contract remains stable: \`[type, shop_slot, bench_slot, board_target, board_source, board_move_target]\`. The Engine is authoritative for legality and effects; the Policy consumes the packed native masks.

| Action | Native legality / preflight | Engine effect and factual event | Evidence |
|---|---|---|---|
| BUY (0) | \`type_mask\` + \`shop_mask\`; offer, gold and bench capacity | Spend gold, remove shop offer, add/merge unit; \`purchase\` ActionOutcomeEvent carries candidate/affected UUIDs | \`test_native_action_event_records_purchase_candidate_and_affected_uuid\` |
| REROLL (1) | \`type_mask\` and native reroll cost | Spend gold and reroll shop; \`reroll\` event records economics | \`test_native_action_events_cover_economic_action_families\` |
| BUY XP (2) | \`type_mask\`, level cap and native XP cost | Native economy purchase; \`xp_purchase\` event records gold/XP/level deltas | \`test_native_action_events_cover_economic_action_families\` |
| MOVE BENCH → BOARD (3) | Per-source target matrix from ActionMaskEngine; generation-bound preflight and anti-loop validation | Deploy or replace atomically; \`deploy\` event carries unit identities | \`test_native_action_event_covers_bench_to_board_deployment\` |
| MOVE BOARD (4) | Per-source board target matrix; generation-bound preflight and anti-loop validation | Move/swap positions; \`positioning\` event carries unit identities | \`test_native_action_event_covers_board_positioning\` |
| SELL (5) | \`type_mask\` + \`bench_source_mask\` | Return copies to shared pool, return eligible equipment and credit sale proceeds; \`sale\` event records affected UUID/proceeds | \`test_native_action_event_covers_bench_sale\` |
| PASS (6) | Native \`type_mask\`; also the only real action for eliminated players | No state-changing handler; does not resolve combat early; \`pass\` event retains decision identity/sequence | \`test_native_decision_batch_publishes_versioned_action_context_and_events\` |
| EQUIP / ANVIL (7) | Inventory + target masks; pending anvil uses a masked target sentinel and offered option index | ItemEngine equips an inventory item or consumes the selected anvil option; \`item_action\` event identifies kind/item/target | New: \`test_native_action_event_covers_inventory_item_equip\`; \`test_native_action_event_covers_component_anvil_choice\` |
| CRAFT + EQUIP (8) | Valid component-pair matrix + target mask | ItemEngine consumes components, crafts and equips; \`item_action\` event identifies crafted item and affected unit | New: \`test_native_action_event_covers_craft_and_equip\` |

The new item-action tests use the real native Engine and NativeDecisionBatch event serialization, rather than testing only Viewer text formatting or ItemEngine in isolation.

## Reward and transition integrity

- Reward Contract v1 keeps action-level reward neutral. Combat and terminal placement remain the authoritative delayed reward sources.
- Placement uses the single shared \`reward_model::placement\` implementation.
- Item assignment/crafting quality remains an audit annotation stored with item-action diagnostics; it is not added to PPO action reward.
- Trainer validates native reward components and action/event provenance before Rollout ingestion. RewardOutcomeLedger prevents duplicate combat/placement credit and resets by episode identity.
- The integrated #608 test proves native transitions reach GAE and produce a real optimizer update.

## Native carrier, identity and Rollout boundaries

- NativeDecisionBatch owns contiguous observations, packed masks, semantic v8 carriers and compact decision identities.
- PPO semantic projection is pinned/cached per immutable batch. Item blocks are views into the numeric carrier; device transfer occurs at the aggregate tensor boundary rather than per item block.
- NativeRolloutActionContextBatch retains action traces, ActionOutcomeEvents, temporal events and per-lobby offsets/identity. Its Python mapping adapter is reserved for explicit inspection.
- NativePPOInputBatch checks the event carrier through \`validate_for_rollout()\` without indexing/materializing event mappings.
- Rollout retains immutable native provenance objects and checks contract, identity/hash alignment and event carrier validity. It does not reconstruct board, bench, shop, economy or event facts.
- Remaining loops are bounded to required work: native result aggregation by lobby, terminal-only reset/metrics, compact metadata shape checks, and PPO minibatch/update logic. No Python per-player simulation or parallel execution was reintroduced.

## Checkpoint boundary

Trainer checkpoints contain Policy/optimizer/scheduler state, update index, versioned action/mask/semantic/reward/native-input contracts, run manifest and RNG state. They do not serialize or restore internal Engine/lobby state. Restore begins at the next update and creates fresh native lobbies; there is no mid-match Engine resume path.

## Explicitly retained / excluded semantics

The draft \`observation-projection-consumer-matrix.v1.draft.json\` remains explicitly marked \`semantic_consumer_decisions_proposed_not_approved\`; it is not an approved neural feature contract. Its unresolved/unavailable entries are not silently fabricated or encoded as zero:

- \`focus_weight_by_catalog_trait\`: no independent authoritative native producer.
- \`composition_locked\`: no authoritative owner; a hardcoded false is not accepted as fact.
- \`core_or_planned\`: core and flexible/planned memberships are distinct semantics and cannot be collapsed into one flag.
- \`upgrade_path\`: requires an explicit horizon, cost and uncertainty contract before it can become a feature.
- \`sell_value_or_affordability\`: sell value and affordability are different types and must not share one feature slot.
- \`core_trait_flag_by_catalog_order\`: legacy alias is excluded rather than equated with native completed-trait evidence.

These are explicit non-feature/unavailable decisions pending an authoritative producer or a separately approved semantic contract. NativeDecisionContext uses availability states such as unknown, missing, stale and not_applicable rather than inventing factual values. This is a documented exception, not a remaining Python reconstruction path.

## CI / benchmark gate

**Final CI passed on the implementation/test tree `e20ee96eca1ca895b5d194685b9a8f9330c43bac`.** The five commits after that tested tree only add/update this audit document; the comparison `e20ee96...df90bb4` confirms no source or test files changed after validation.

- `build-and-test`: success — CTest 61/61; pytest 545 passed, 1 skipped, 51 subtests passed; native PPO smoke checkpoint lineage verified; two-seed battery smoke verified changed weights and strict reload.
- `native-strategic-tests`: success.
- `audit-tests`: success.
- `combat-address-undefined-sanitizers`: success.

The workflow-dispatch-only final profile comparison was skipped on the pull-request run. No performance benchmark was executed. Benchmark remains gated behind #610, only after #601 acceptance.
## Field → producer → contract → carrier → consumer matrix

| Field family | Native producer | Contract | Native carrier | Production consumer |
|---|---|---|---|---|
| Observation rows | TFTEngine decision boundary / NativeDecisionBatch | tft.native-ppo-input v2 | Contiguous float32 observation array | NativePPOInputBatch → TFTPolicy encoder |
| Action type/parameters | Policy action heads; Engine validates the result | tft.ppo-action.v1 v1 | Six-int action array | Trainer native action batch → TFTEngine |
| Packed action masks | ActionMaskEngine + TFTEngine mask refresh | Packed mask layout tft.action-masks.packed v1; checkpoint semantics tft.ppo-action-mask.v1 | Contiguous packed bool array | Policy actor heads, Critic mask encoder and vectorized Trainer audit |
| Semantic numeric features | SemanticProjectionV8 from live native player/unit/item facts | tft.ppo.semantic-native-state.v8 | Owner-backed float32 numeric carrier | NativePPOInputBatch → Policy semantic/global encoders |
| Champion/trait IDs and entity identity | SemanticProjectionV8 | Semantic v8 identity/projection hash | Contiguous int64 ID arrays + compact indexed identity/hash rows | Policy embeddings; Rollout alignment/hash validation |
| Item blocks (components, inventory, recipes, fit, anvil) | Native ItemEngine + SemanticProjectionV8 | Semantic v8 item layout | Read-only views into the shared numeric carrier | Policy item heads; no per-block copy |
| Decision identity | TFTEngine decision boundary | NativeDecisionIdentity (engine/episode/sequence/player-count) | NativeDecisionIdentityBatch, one row per lobby | NativePPOInputBatch and Rollout next-state alignment |
| Action traces/outcomes | TFTEngine StepResult | tft.engine.action-context v1; tft.engine.action-outcome-event v1 | NativeRolloutActionContextBatch with per-lobby offsets | Native validation, RewardOutcomeLedger and Rollout provenance |
| Temporal events/history | TFTEngine temporal event ledger | tft.engine.temporal-event v1; tft.engine.temporal-history v1 | Typed native event carrier with offsets/identity | Rollout causal validation; cold NativeDecisionContext inspection |
| Reward components | TFTEngine StepResult (action/combat/placement) | tft.ppo.outcome-reward.v1 | Contiguous float32 arrays | Trainer reward validator/ledger → Rollout → GAE |
| Dones and terminal outcomes | TFTEngine StepResult / NativeAutoResetBatch | Native step/terminal result contracts | Bool dones/lobby_done and int32 placements/ranking/rounds | Rollout trajectory validity; Trainer terminal metrics and auto-reset |
| Full audit and strategic/economic context | TFTEngine::get_audit_snapshot | tft.native-state-snapshot v7; temporal history v1 | Optional shared_ptr<const AuditSnapshot> behind NativeDecisionContext | Viewer, public API and explicit audit only; omitted from PPO hot path |
| Spatial relationships | NativeDecisionContext::spatial_context | tft.native-spatial-context v1 | Lazy owner-backed relation view | Explicit spatial/audit consumers |
| Checkpoint state | Trainer update boundary | Versioned checkpoint lineage, action/mask/semantic/reward/native-input/resume contracts | Policy/optimizer/scheduler/RNG/update payload; no Engine bytes | Trainer restores at next update with fresh native lobbies |

The more detailed existing matrices remain the canonical field-family references: docs/architecture/native-ppo-input-batch.md (Producer-to-consumer matrix) and docs/architecture/semantic-v8-native-projection.md (Field-to-consumer matrix). This audit adds the action/event/terminal/checkpoint crosswalk and records the deliberate unavailable semantic fields above.
## Deliberately retained cold-path / test-oracle surfaces

- semantic_observation.py still contains project_native_player_state and build_semantic_batch as a reference oracle for parity tests, not as a Trainer fallback. Trainer requires NativePPOInputBatch and fails closed when the native producer is absent/invalid. tests/test_semantic_native_projection.py compares Engine-produced v8 carriers against the independent reference projection; this is intentional differential coverage, not a production state reconstruction.
- cpp_lobby_env.py keeps get_public_state and get_audit_snapshot for public/diagnostic consumers. NativeDecisionBatch mapping accessors (lobby_result, action_context and step_to_dict) remain explicit inspection APIs; PPO requests capture_audit_snapshot=false and does not use them.
- Legacy strategy snapshot accessors remain outside the Trainer hot path; Viewer consumes the dedicated viewer strategy snapshot API. They are not used to rebuild policy features.
- NativePPOInputBatch iterates the fixed set of seven item-block descriptors to validate shape/stride and create tensor views; it does not loop over players or reconstruct item facts.
- Rollout performs compact identity/hash shape and provenance checks. Trainer's per-lobby Python work is restricted to terminal rows and update-level scalar metrics; Engine simulation and event production remain native.
- No references to get_player_liveness, _flatten_masks or env_method remain in Trainer/vector environment production files.
