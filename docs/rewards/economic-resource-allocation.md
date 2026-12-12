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
