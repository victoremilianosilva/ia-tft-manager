# PPO inference isolation: autograd and parameter immutability

## Traced production paths

### Viewer
- `ViewerSession.load_checkpoint` creates the policy, loads the checkpoint strictly, calls `eval()`, and sets each parameter to `requires_grad_(False)`.
- `ViewerSession._action_for_player` encloses semantic validation, feature encoding, strategy/composition/target-level sampling, and the action-policy call in `torch.inference_mode()`.
- The returned recurrent state is detached before being copied to the persistent per-seat CPU state.
- No optimizer is created or stepped by the Viewer session.

### Trainer collection and bootstrap
- Each rollout update switches the policy to `eval()` before experience collection.
- Per-step policy inference and bootstrap value evaluation execute under `torch.no_grad()`.
- After returns/advantages are computed, the Trainer explicitly switches to `train()` and delegates optimization to `PPOTrainer.update`.
- `PPOTrainer.update` is the only traced path that calls `zero_grad`, `backward`, gradient clipping, and `optimizer.step()`.

## Evidence and boundary

The regression tests exercise the real `TFTPolicy._get_action_and_value_impl` under inference mode and prove:
- outputs do not require gradients and have no autograd graph;
- model parameters remain byte-for-byte equal to their pre-inference snapshots;
- no gradients or Adam state are created by inference;
- the normal training path still computes gradients and changes parameters after an optimizer step.

Viewer additionally freezes parameters at checkpoint load. Trainer intentionally does **not** freeze parameters: `eval()` controls module behavior, while `no_grad()` prevents graph construction during rollout; gradients must remain available during PPO optimization.

The tests do not instantiate a native Viewer lobby or run a full native training update. The production call sites were traced directly, while the isolated policy test covers the tensor/autograd and optimizer invariants without adding expensive parameter snapshots to the hot path.

## Performance

No production code or runtime telemetry is added. Full parameter comparisons occur only in tests. The existing `inference_mode()` Viewer path and `no_grad()` Trainer rollout/bootstrap paths are retained.
