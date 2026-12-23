# PPO excess-gold spend-down audit

The Viewer produces `audit_ouro_excedente_ppo.md` from the existing
identity-bound end-to-end PPO decision trace. The source of truth remains the
completed `viewer_session.sqlite3`; the audit adds no training-time
instrumentation, JSONL sidecars, publication step, or parallel storage path.

## What is measured

For each exact match/player/round/player-decision identity, the report correlates:

- gold before and after the action, excess above the 50-gold interest cap, and
  realized action cost when native economic diagnostics are present;
- interest available if the round resolved now;
- legal action masks and actionable shop candidates from the semantic state;
- the selected PPO strategy, composition identity, target level, and policy
  delivery evidence;
- concrete action, subsequent HP/board-power observations, and placement when
  a later outcome is identity-linked.

Only actions with native `action_source=policy` (or a matching
`policy_selected` execution status) are attributed to PPO. Forced/fallback
actions are counted separately, and missing provenance remains partial evidence.

The audit distinguishes excess invested, excess retained despite an evidenced
opportunity, retention aligned with an explicit `ACCUMULATE_RESOURCES` strategy
and a delivered future target level, reserve breaches accompanied by urgency
evidence, excess retained without a legal/useful opportunity or future-plan
evidence, non-economic actions, and partial evidence. Planned-retention
alignment is evidence of intent, not proof that waiting was optimal. It does
not turn the interest cap into a mandatory balance.

## Policy delivery

The reserve/excess input is reconstructed only when the captured semantic state
matches the current semantic contract and dimensions. The explicit policy-side
feature is `max(0, gold / 200 - 50 / 200)`; interest is read from the matching
semantic global feature. The report also checks whether the active PPO strategy,
composition membership and target-level context reached action inference.

This proves that the captured facts were delivered through the policy input
contract and the current encoder path. It does not prove that learned weights
used the feature effectively or that a particular action was optimal.

## Opportunity and outcome interpretation

A shop candidate is considered evidenced only when its native slot is legal,
the candidate identity is valid, it is affordable, and it carries native
priority/intent/composition/lineup evidence. XP opportunity requires a legal
BUY_XP action and a current target level above the player's level. Missing
masks or semantic rows remain partial/unavailable; missing evidence is never
silently treated as zero.

Repeated rounds retaining excess are summarized with subsequent HP loss,
board-power decline, missed evidenced upgrades/XP opportunities and placement.
These are temporal associations, not proof that saving caused the loss.
Evaluator and Controller shadow recommendations are kept out of all
classifications and remain diagnostic-only.

The builder accepts traces spanning multiple matches and groups all metrics by
match and player. A single-session Viewer run naturally reports one match.
To aggregate other completed sessions in the same report, pass
`--excess-gold-session <session-directory-or-viewer_session.sqlite3>` once for
each additional match. The loader reads each SQLite database in read-only mode
and joins decisions only by match, engine instance, engine episode, player and
player-decision sequence; it never joins players or sessions by round alone.


## Decision assessment and reward reconciliation

For excess-gold PASS/HOLD decisions, the Viewer now emits a separate
`retention_assessment`:

- `opportunity_confirmed`: a legal BUY_XP target-level opportunity or an
  affordable, actionable shop candidate is present in the captured native
  masks and semantic state.
- `justified_by_explicit_future_plan`: the PPO posture is
  `ACCUMULATE_RESOURCES`, a higher target level is selected and delivered to
  the policy, and no recorded urgency signal conflicts with waiting.
- `inconclusive`: neither of those evidence paths is established, including
  cases where the shop/semantic evidence is incomplete.

The planned-retention label means the action is aligned with an explicit plan;
it does not claim that waiting was optimal. Absence of a confirmed opportunity
is not itself proof that retention was justified. The original operational
classification remains available alongside this assessment.

The action audit also extracts the detailed native
`economic_contextual_reward` from the same action outcome record:
`interest`, `xp`, `shop_opportunity`, and `total`, including its contract,
evidence flag, PPO-applied flag, and causal action event ID. These values are
reconciled against the aggregate `economy` component and source event in the
PPO reward trace. A missing breakdown remains unavailable; it is never
reconstructed from unrelated values. This makes the posture, executed action,
economic reward, opportunity-cost reward, and identity-linked later outcome
inspectable together without changing the reward calculation or training path.


## PPO strategy and economic behavior

The Viewer cross-tabulates each action against the PPO-owned active strategy.
The decision trace validates the strategy ID/name pair, sampled strategy at a
strategic boundary, previous/active strategy transition, log probability,
age/outcome context, and confirmation that the active strategy conditioned the
action policy. Between boundaries, the active strategy must persist without a
new sample. The policy tests separately verify that all five legal strategies
can be sampled and that changing the active strategy changes the action
distribution without changing native action legality.

The strategy head receives the recurrent representation of the current
semantic state, previous strategy, and compact age/recent-outcome context.
Current economy features and the native composition target-level feature are
part of the semantic projection; the target-level feature is checked at the
strategy-head input boundary. This is the verified future-plan signal. The
Viewer also records additional native `future_projection_delivery` metadata,
but that metadata is not itself passed as a separate policy argument and must
not be reported as a consumed PPO feature.

## Reward relationship boundary

The economic contextual reward is deliberately factual and independent of the
strategy ID. It measures interest, XP progression, and actionable shop
opportunity from the native action outcome. This avoids changing the score of
the same factual economic outcome merely because a strategy label changed.
The existing `strategic_coherence_reward` is a separate native reward for
trait continuity and justified/unproductive composition pivots; it is not a
direct reward for following one of the five economic strategy labels.

The Viewer therefore reports the economic reward and strategic-coherence
reward separately, grouped by active PPO strategy, alongside actual action
counts, gold retained/spent, urgency, and confirmed opportunities. This is a
diagnostic cross-tab, not proof of causality and not a new training target.
If this evidence shows that a strategy's economic intent is not reflected in
actions or later outcomes, that gap should be addressed explicitly rather than
silently coupling the existing economic reward to a strategy ID.


## Expected economic posture (diagnostic, not hard rules)

| PPO posture | Expected economic behavior to inspect |
|---|---|
| `PRESERVE_WIN_STREAK` | Protect an active winning board; investment is supported when it protects the streak, while a stable board may preserve resources. |
| `ACCUMULATE_RESOURCES` | Preserve interest and future flexibility; invest when a concrete upgrade, level plan or risk justifies the opportunity cost. |
| `EMERGENCY_INVESTMENT` | Convert reserves into immediate stabilization when factual danger is present; retaining gold through critical HP and actionable opportunities deserves review. |
| `PRESERVE_LOSS_STREAK` | Preserve a controlled loss/economy while health allows; a loss streak alone is not evidence that the agent must spend. |
| `STABILIZE_BOARD` | Prefer immediate board-strength investment when useful legal opportunities exist; do not assume every spend or reroll is beneficial. |

These are expectations for audit comparison, not action masks or deterministic
rules. HP, board quality, legal opportunities, current/future target level,
streak context and later outcomes must be considered together. Win/loss streaks
are context; HP-critical evidence is treated separately as urgency.


The per-decision `strategy_economic_assessment` uses three levels of
interpretation: evidence-backed consistency, a review flag when an actionable
opportunity or risk appears to conflict with the active posture, and explicit
inconclusive/unavailable states. A review flag is not automatically a policy
error: it is a prompt to inspect the exact action, legal masks, board context
and later outcome. The assessment never contributes to PPO reward or action
selection.
