# Contextual economic investment in PPO

## Decision model

PPO does not receive a mandatory desired-gold balance. The 50-gold threshold
describes the cap on interest; it is not a spending floor, a target balance,
or a reason to stop investing.

The existing autoregressive action policy makes one decision from the current
native state. It chooses among legal actions such as buying a unit, rerolling,
buying XP, or passing. Passing preserves the current balance. The retained
balance is therefore an emergent result of the policy's repeated investment
versus preservation decisions, rather than a hard-coded reserve amount.

## Context used by the policy

The policy's semantic state includes current gold, gold before interest,
interest if resolved now, level, XP, streaks, stage and round. The action
policy is conditioned on the active PPO strategy and the active composition
plan/target level. Shop candidate scoring receives native candidate facts,
including unit cost, strategic priority, intent and opportunity-cost evidence.
Before selecting an action type, the policy also pools the learned scores of
currently legal shop offers (log-mean-exp) into the BUY logit. Thus an attractive
current upgrade competes directly with XP, reroll and PASS instead of being
considered only after BUY was selected. The same computation is replayed by
PPO when evaluating stored actions, and an empty/invalid shop contributes no
shop-opportunity adjustment.

This lets comparable gold balances lead to different actions when the board,
shop, streak, health, composition plan or target level differs. Candidate
priority is a preference signal only; native action masks and engine
validation remain the sole legality authority.

## Re-evaluation and stale evidence

The trainer submits one primitive action per player for a native environment
step. The wrapper invalidates the consumed snapshot and masks before stepping,
then publishes a fresh native snapshot and masks from the resulting state.
The next PPO decision is computed from that refreshed input. No multi-action
spending sequence is carried forward against stale shop or board evidence.

## Learning objective boundary

The action policy learns whether the current opportunity is worth investing
in or whether preserving the current balance is preferable. Reward quality
and delayed consequences are owned by the existing RewardManager/temporal
attribution path; this policy layer does not create a parallel reward manager,
duplicate opportunity cost, or use Evaluator/Controller recommendations as
action targets.

A balance above 50 can be retained when waiting is strategically valuable.
A balance below 50 can be spent when an immediate upgrade, level-up or
stabilization opportunity is more valuable than the lost interest. Neither
outcome is intrinsically rewarded or penalized solely because of the balance.
