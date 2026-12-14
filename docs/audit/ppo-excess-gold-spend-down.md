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
