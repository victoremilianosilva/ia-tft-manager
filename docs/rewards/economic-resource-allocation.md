# PPO economic resource allocation

The concrete PPO action policy owns the choice among BUY, REROLL, BUY_XP and
PASS. The five agent-owned economic strategies condition that policy; they do
not prescribe an action, gold reserve, spend percentage or XP schedule. Native
action masks remain the authority for legality.

## Observation ownership

The semantic v9 state exposes native facts already available at the decision
boundary: gold, level, XP, win/loss streaks, gold before interest, interest if
the round resolved now, stage, round, HP, board evaluation, bench capacity,
shop offers and their costs, unit priorities/intents, active composition and
the current evidence-gated target level. BUY candidate heads receive the
shop-slot cost and unit-local priority, intent and lineup membership.

The policy must not receive shadow EconomicController recommendations as
labels or commands. A target level is a plan context, not a mandatory BUY_XP
instruction. A later stabilization choice may defer progression without
discarding the active composition plan.

## Reward ownership

- **Realized interest change** belongs to the existing contextual economic
  reward. BUY, BUY_XP and SELL account for an observed interest-threshold
  change. REROLL accounts for that change only when an actionable shop
  opportunity is evidenced.
- **XP progress** belongs to the economic reward only when native board
  capacity pressure and a usable reserve are evidenced. The XP reward is
  independent from the interest component: an XP purchase can make useful
  progress while still sacrificing interest, or can be unproductive while
  still incurring the observed interest loss.
- **Reroll opportunity** belongs to the economic reward only when the
  before/after shop opportunity is backed by native actionable candidates.
  An unproductive reroll is not assigned a fabricated shop-value penalty.
- **BUY opportunity cost** remains the existing same-snapshot comparison
  between the selected legal shop offer and the best forgone legal shop offer.
  It does not own direct gold cost, interest loss or realized board change.
- **Board quality** owns the causally observed change in the native board.
  It is kept separate from interest and opportunity-cost components.

Raw gold balance and passive gold accumulation are not rewarded. Missing or
stale evidence remains unavailable/neutral; no synthetic zero is treated as a
measured opportunity. These components continue through the existing
RewardManager and action-outcome event pipeline and are not duplicated by a
second reward manager.


## Delayed investment attribution

The native economic component is computed once at the action boundary. When the
Engine later emits an identity-bound `economy_resolution` or
`level_transition` for that same economic action, the existing signed
`economic_reward` is moved from the original action row to the active
strategic-decision row. This is a transfer, not an additional reward: the
combined action-plus-strategy return is unchanged.

Transfer requires complete temporal history, matching engine/episode/player
identity, a successful economic action, native economic reward evidence, and
an exclusive causal link with no intervening player action or competing
consequence. The first qualifying economic consequence can transfer the
component only once; a second event for the same source cannot duplicate it.
If evidence is missing, shared, expired, or arrives after optimization, the
original reward is restored before GAE or remains action-owned. No reward is
created for holding gold, spending below/above 50, or reaching a particular
balance.


Scenario tests compose the existing native components rather than adding a
gold-balance bonus: a valuable purchase can remain positive above or below 50
after its realized interest cost; a weak purchase with a better forgone offer
and a board regression is negative; preserving excess with no valid investment
is neutral. Sparse strategy GAE also carries the later value of a justified
investment back to the earlier preserve decision, while a later combat loss
carries negative feedback to that decision. The balance itself is never a
reward target.


## Action-family and preserve/pass coverage

The native economic contract is restricted to the action families that actually
change economic resources:

- **BUY** (including a purchase whose board effect is stabilization) combines
  the existing acquisition, pair/upgrade progression, board-quality and
  interest signals. The BUY-only same-shop opportunity-cost signal remains
  separate.
- **REROLL** receives a shop-opportunity signal only when the native before/after
  shop snapshot contains actionable candidates; otherwise it remains neutral.
  Realized interest loss is included only when that opportunity is evidenced.
- **BUY_XP** combines evidenced XP/capacity progress with its independently
  measured interest change. A full board without a usable reserve does not
  receive synthetic XP progress, but the actual interest cost is still kept.
- **SELL** can reflect a real interest-threshold change; it does not receive
  acquisition, reroll or BUY opportunity-cost reward.
- Positioning, PASS, item actions and other non-economic action families do
  not enter delayed economic transfer. Their existing reward owners remain
  unchanged.

Temporal tests exercise each supported economic action family and explicitly
reject deferral for non-economic action types. In every accepted case the
signed value is moved exactly once and the sum of the source action reward and
strategy reward is conserved.

A preserve/PASS decision does not receive an automatic penalty merely because
a shop offer exists: that would turn a potentially correct decision to wait
for XP, a stronger upgrade or a later stabilization into a fixed spending rule.
Instead, the strategy decision remains exposed to subsequent realized outcomes
through ordinary GAE. The negative-path test verifies that a later combat loss
propagates to the still-active preserve decision; the neutral-path test verifies
that preserving without a demonstrated future investment or adverse outcome
does not create a fabricated reward. This deliberately avoids using Evaluator
or shadow-controller recommendations as labels.
