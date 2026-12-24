# Unit upgrade opportunity and purchase churn audit — issue #826

## Scope
The opt-in offline helper `unit_upgrade_opportunity_audit.py` inspects action-level before/after snapshots. It does not alter PPO inputs, policy decisions, reward formulas, thresholds, runtime telemetry, or training.

## Evidence rules
- Owned copies are counted only from board and bench; shop offers are reported separately.
- Upgrade availability is derived from champion identity and star tiers. A three-copy same-tier opportunity is evidence; max-star units are not upgradeable.
- A star change is attributed only when the same unit identity is present in both snapshots. Stable UUID is preferred; fallback name/star/cost identity is explicitly lower quality.
- Missing action or state snapshots are marked inconclusive, not interpreted as zero opportunity or a failed upgrade.
- Policy attribution requires explicit action source and decision sequence. The helper does not infer PPO provenance from timestamp proximity or action shape.
- Repeated BUY/SELL/BUY sequences are not automatically classified as harmful churn. Their assessment requires gold/cost, copies, shop, composition, capacity, and outcome context.

## Known limits
This helper is evidence collection, not a full episode-level churn verdict. Shop offer revisions, exact copy counts by TFT merge semantics, bench/board capacity pressure, strategic composition changes, and PPO-intent binding must be reconciled in a downstream report before claiming a missed upgrade or bad cycle. It intentionally does not change upgrade thresholds.

## Tests
`tests/test_unit_upgrade_opportunity_audit.py` covers owned vs shop copies, upgrade availability, max star, identity-grounded star change, fallback identity, missing snapshots, exact policy provenance, and non-judgment of repeated transactions.
