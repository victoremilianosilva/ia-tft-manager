# Issue #823 — contextual XP reward review

## Scope and evidence

This review follows the native `RewardManager::calculate_economic_reward` contract and the existing native regression scenarios in `cpp/tests/test_reward_model.cpp`. It is a code-contract review, not a claim that the historical Viewer match contains full counterfactual reward/outcome evidence.

The economic reward already separates three signals:

- **Realized interest delta**: `0.01 * (interest_after - interest_before)`, bounded, for BUY / BUY_XP / SELL. REROLL only receives this component when native actionable shop opportunity exists.
- **XP progress**: bounded `tanh` shaping from observed XP progress delta, multiplied by capacity pressure, health pressure and stage factor. It is emitted only for BUY_XP with positive native capacity pressure.
- **Actionable shop opportunity**: REROLL reward depends on before/after native opportunity; PASS can receive a small bounded negative signal only when the pre-action snapshot proves an actionable, reserve-safe opportunity. Missing evidence is neutral.

No raw gold balance, spend amount, low-balance target, or fixed 50-gold threshold is rewarded. Acquisition, board quality, same-snapshot BUY opportunity cost, and combat outcome remain owned by their existing RewardManager components; they are not duplicated by economic XP shaping.

## Contextual scenario matrix

| Situation | Expected existing signal | Why |
|---|---|---|
| BUY_XP creates useful level/XP progress with a native reserve/capacity opportunity | XP progress may be positive; realized interest cost remains separate | Both progress and opportunity cost are observable |
| BUY_XP gains XP but no actionable reserve/capacity pressure exists | XP component neutral; realized interest delta still applies | Avoid paying for abstract XP progress without demonstrated near-term use |
| BUY_XP sacrifices interest while gaining no useful progress | Negative interest component, no XP bonus | Spending itself is not rewarded |
| REROLL improves actionable shop opportunity | Positive shop-opportunity delta, interest loss separately if evidenced | Value requires a native actionable before/after comparison |
| REROLL has no actionable matching-copy opportunity | Neutral shop component; no fabricated opportunity penalty | Lack of evidence is not evidence of waste |
| PASS with no reserve-safe actionable opportunity | Neutral | Saving can be strategically correct |
| PASS ignores a proven actionable reserve-safe opportunity | Small bounded negative opportunity feedback, stronger under native health pressure | The missed opportunity is evidenced, not inferred from gold balance |
| High/low gold alone | No direct reward | Prevent fixed spend-to-50 or spend-for-spend incentives |

## Finding

The hypothesized gap — XP reward only being credited under capacity pressure — is an explicit safety gate, not by itself a demonstrated defect. Existing native tests already cover productive XP, XP progress without capacity pressure, independent interest loss, useful investment above and below 50 gold, wasteful investment, preserving excess without opportunity, urgency, missing evidence, and reward bounds.

The current issue evidence (zero BUY_XP/REROLL selected in one match despite legality) does not prove reward misalignment: policy logits/probabilities, exact action outcome, reward attribution, and later consequence must be linked before changing shaping. Lowering the capacity gate or adding a spend/XP bonus now could reward unproductive progression and violate opportunity-cost requirements.

## Decision

**No RewardManager formula change is justified by the evidence currently available.** Keep the existing contract. The next behavior diagnosis should use opt-in, identity-linked rollout reward/outcome provenance and the already exported policy logits to determine whether useful XP decisions are missing credit or simply losing policy probability to other actions.

This review adds no training telemetry, no Evaluator/EconomicController target, no reward target, no training, no Viewer match and no benchmark.
