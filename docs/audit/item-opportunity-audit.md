# Item craft/equip opportunity audit

The item opportunity audit is diagnostic. It does not select actions, create PPO labels, or add another reward owner.

## Evidence contract

- Recipe availability comes from the active set catalog and the exact component inventory at the decision boundary.
- Recipe and inventory-item target fit come from the native `item_recipe_target_fit` and `item_inventory_target_fit` projections. The audit uses the same component-catalog order and target-slot indexing as the native observation.
- A target is legal only when the native board/bench snapshot identifies its UUID and it has fewer than three equipped items.
- Successful craft/equip attribution requires inventory/component consumption and a newly equipped item on the selected unit UUID.
- A component is considered reserved only when the snapshot includes an explicit non-empty reason.
- Missing target-fit, component, or identity evidence is inconclusive. The audit never infers an opportunity from an inventory count alone.

## Classifications

| Status | Meaning |
| --- | --- |
| `useful_available` | A catalog-backed recipe has the required components, a legal target, and native fit above the review threshold. |
| `neutral_available` | The recipe is legal, but no target has material native fit. |
| `reserved_justified` | At least one required component has an explicit reservation reason. |
| `no_legal_target` | Components and recipe exist, but no target has remaining item capacity. |
| `inconclusive` | Required native fit or inventory evidence is missing. |

A useful opportunity not selected is a review signal, not a confirmed mistake. The audit does not penalize saving components: downstream context, competing recipes, stage, and persistence must be reviewed before judging the decision.

## Run

```powershell
python scripts/audit_item_opportunities.py --input path/to/player_decisions.jsonl --output reports/item_opportunity_audit.md
```

The default catalog is `data/itens.json`; pass `--catalog` to analyze another active-set catalog. Markdown output is compact and includes up to 50 decision-level samples. The Python result also exposes structured per-decision observations for tests and downstream tooling.
