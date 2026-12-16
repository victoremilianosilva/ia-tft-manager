from scripts.audit_item_opportunities import audit_item_opportunities, render_markdown


def _catalog():
    return {
        "set_id": "test-set",
        "components": [{"id": "sword"}, {"id": "bow"}, {"id": "rod"}],
        "items": [
            {"id": "blade", "recipe_components": ["sword", "bow"], "unit_equipable": True},
            {"id": "rod_item", "recipe_components": ["rod", "rod"], "unit_equipable": True},
            {"id": "player_item", "recipe_components": ["sword", "rod"], "unit_equipable": False},
        ],
    }


def _state(components, fit=0.8, *, targets=True, reservations=None):
    matrix = [[0.0] * 37 for _ in range(100)]
    matrix[1][0] = fit
    matrix[22][0] = fit
    return {
        "item_components": components,
        "item_component_catalog": ["sword", "bow", "rod"],
        "item_recipe_target_fit": matrix,
        "board": ([{"occupied": True, "uuid": "carry-1", "items": []}] if targets else []),
        "bench": [],
        "item_component_reservations": reservations or {},
    }


def test_only_catalog_backed_recipes_with_both_components_are_available():
    report = audit_item_opportunities([
        {"player_id": 0, "state_before": _state(["sword", "bow"])},
        {"player_id": 1, "state_before": _state(["sword"])},
    ], _catalog())
    assert report["metrics"]["recipe_available_observations"] == 1
    assert report["metrics"]["useful_recipe_opportunities"] == 1
    assert report["observations"][0]["recipes"][0]["item_id"] == "blade"


def test_neutral_item_and_missing_fit_are_not_reported_as_missed_opportunities():
    neutral = audit_item_opportunities([
        {"state_before": _state(["sword", "bow"], fit=0.0)}
    ], _catalog())
    assert neutral["metrics"]["neutral_recipe_opportunities"] == 1
    assert neutral["metrics"].get("useful_recipe_not_selected", 0) == 0
    missing = audit_item_opportunities([{
        "state_before": {
            "item_components": ["sword", "bow"],
            "item_component_catalog": ["sword", "bow", "rod"],
            "board": [{"occupied": True, "uuid": "carry-1", "items": []}],
        }
    }], _catalog())
    assert missing["metrics"]["inconclusive_recipe_observations"] == 1
    assert missing["metrics"].get("useful_recipe_not_selected", 0) == 0


def test_recipe_without_a_legal_target_is_not_an_opportunity():
    report = audit_item_opportunities([
        {"state_before": _state(["sword", "bow"], targets=False)}
    ], _catalog())
    assert report["metrics"]["no_legal_target_observations"] == 1
    assert report["metrics"].get("useful_recipe_opportunities", 0) == 0


def test_explicit_component_reservation_is_reported_as_justified():
    report = audit_item_opportunities([{
        "state_before": _state(["sword", "bow"], reservations={"sword": "reserved for planned carry item"})
    }], _catalog())
    recipe = report["observations"][0]["recipes"][0]
    assert recipe["status"] == "reserved_justified"
    assert recipe["reservation_reasons"]["sword"] == "reserved for planned carry item"
    assert report["metrics"]["reserved_recipe_observations"] == 1


def test_craft_is_successful_only_when_components_and_target_equipment_change():
    before = _state(["sword", "bow"])
    after = _state([])
    after["board"][0]["items"] = ["blade"]
    row = {
        "selected_action": [8, 0, 1, 0, 0, 0],
        "state_before": before, "state_after": after,
        "payload": {"item_audit": {"decision": {
            "operation": "craft_and_equip", "first_component": "sword",
            "second_component": "bow", "target_uuid": "carry-1", "item_id": "blade",
        }}},
    }
    report = audit_item_opportunities([row], _catalog())
    assert report["metrics"]["craft_actions"] == 1
    assert report["metrics"]["successful_crafts"] == 1
    assert report["metrics"].get("craft_actions_without_verified_conversion", 0) == 0


def test_markdown_report_keeps_unknowns_and_unselected_opportunities_distinct():
    report = audit_item_opportunities([{"state_before": _state(["sword", "bow"])}], _catalog())
    markdown = render_markdown(report)
    assert "Useful but not selected (review only)" in markdown
    assert "Missing target-fit evidence remains inconclusive" in markdown



def test_inventory_item_is_evaluated_against_each_legal_unit_and_traced_to_equip():
    before = _state([])
    before["item_inventory"] = ["blade"]
    before["item_inventory_target_fit"] = [[0.9] + [0.0] * 36] + [[0.0] * 37 for _ in range(8)]
    after = _state([])
    after["item_inventory"] = []
    after["board"][0]["items"] = ["blade"]
    report = audit_item_opportunities([{
        "selected_action": [7, 0, 0, 0, 0, 0],
        "state_before": before,
        "state_after": after,
    }], _catalog())
    assert report["metrics"]["useful_inventory_equip_opportunities"] == 1
    assert report["metrics"]["equip_actions"] == 1
    assert report["metrics"]["successful_equips"] == 1
    assert report["metrics"].get("useful_inventory_equip_not_selected", 0) == 0


def test_inventory_item_with_no_fit_evidence_is_inconclusive_not_a_missed_equip():
    before = _state([])
    before["item_inventory"] = ["blade"]
    report = audit_item_opportunities([{"state_before": before}], _catalog())
    assert report["metrics"]["inconclusive_inventory_fit_observations"] == 1
    assert report["metrics"].get("useful_inventory_equip_opportunities", 0) == 0



def test_viewer_audit_pipeline_runs_and_bounds_item_opportunity_samples():
    from pathlib import Path

    source = (Path(__file__).resolve().parents[1] / "scripts" / "audit_viewer_match.py").read_text(encoding="utf-8")
    assert "audit_item_opportunities(opportunity_rows, active_item_catalog)" in source
    assert 'opportunity_audit["observations"] = opportunity_audit.get("observations", [])[:50]' in source
    assert 'report.setdefault("item_opportunity_metrics", {})[player] = opportunity_audit' in source
