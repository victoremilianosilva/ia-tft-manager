# Neural Observatory (Viewer)

The Neural Observatory is a read-only visualization of the native PPO policy during Viewer inference.

## Data shown

For each real decision, the Viewer collects a compact activation profile from the same forward pass that produces the action:

- `board_cnn`: spatial board feature map after the CNN encoder.
- `semantic_encoder`: native semantic-state representation.
- `fusion`: fused latent representation.
- `encoded`: final encoder output.
- `recurrent_gru`: recurrent state used by the strategy and action heads.
- `action_heads`: actual masked categorical probabilities recorded by the PPO action sampler.
- `hierarchical_heads`: strategy, composition, and target-level probabilities when those decisions are valid on that step.

Each activation vector is adaptively pooled to at most 24 signed values and passed through `tanh` for bounded display. The UI interpolates between successive snapshots to animate the observed activations. The drawn links are a visual guide between activation layers; they are not a rendering of individual learned weights.

## Safety and runtime contract

- Telemetry is opt-in through the Viewer session checkbox and collected only in `ViewerSession._action_for_player`; the Trainer and training hot path do not request it.
- The profiles are extracted from the existing forward pass. No second policy inference is run.
- Telemetry does not mutate model parameters, consume RNG, change masks, alter probabilities, override PPO actions, or feed Evaluator output back into PPO.
- The activation trace contract is `tft.ppo.neural-activation-trace.v1`.
- The payload is bounded and intended for live diagnostics, not a replacement for full model introspection or a scientific explanation of individual neuron semantics.
- The Viewer exposes a sampling interval (`1/N` decisions); use larger N values to reduce diagnostic CPU and serialization overhead. The default is every decision.
- Every trace carries a capture timestamp. The widget marks a trace as stale after five seconds without a newer sampled decision, and distinguishes a decision skipped by sampling from a missing trace.

## Interpretation

Activation intensity shows which encoded values are active in the current decision. It does not, by itself, establish causality or explain why a particular action is optimal. The action probability panel shows the policy's actual categorical output after legality masks. Strategy/composition/target-level panels appear only when PPO made those decisions on the current step.
