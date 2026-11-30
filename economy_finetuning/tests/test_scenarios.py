import unittest

from economy_finetuning.scenario_generator import (
    SCENARIOS, matching_scenarios,
)


class ScenarioGeneratorTests(unittest.TestCase):
    EXPECTED_CURRICULUM = (
        "critical_hp_high_gold",
        "late_game_high_gold_underleveled",
        "econ_gold_reserve",
        "econ_surplus_strong_board",
        "stabilize_weak_board",
        "fast8_strong_board",
        "all_in_emergency",
        "slowroll_winstreak",
    )

    def test_catalog_matches_the_current_focused_curriculum(self):
        ids = tuple(item.scenario_id for item in SCENARIOS)
        self.assertEqual(ids, self.EXPECTED_CURRICULUM)
        self.assertTrue(all(item.trainable for item in SCENARIOS))
        for item in SCENARIOS:
            exported = item.to_dict()
            self.assertFalse({
                "strategies", "reward_mode", "reward_buy_xp", "reward_pass", "reward_roll"
            }.intersection(exported))

    def test_critical_hp_scenario_matches_factual_hp_gold_and_stage(self):
        state = {
            "hp": 20, "gold": 90, "level": 6, "stage": 4,
            "round_number": 21,
        }
        ids = {item.scenario_id for item in matching_scenarios(state)}
        self.assertIn("critical_hp_high_gold", ids)

    def test_slowroll_winstreak_requires_winstreak_and_level_window(self):
        state = {
            "hp": 80, "gold": 60, "level": 6, "stage": 4,
            "round_number": 19, "win_streak": 2,
        }
        ids = {item.scenario_id for item in matching_scenarios(state)}
        self.assertIn("slowroll_winstreak", ids)
        state["win_streak"] = 1
        ids = {item.scenario_id for item in matching_scenarios(state)}
        self.assertNotIn("slowroll_winstreak", ids)

    def test_econ_gold_reserve_matches_factual_economy_fields(self):
        state = {
            "hp": 70, "gold": 40, "level": 7, "stage": 4,
            "round_number": 19,
        }
        ids = {item.scenario_id for item in matching_scenarios(state)}
        self.assertIn("econ_gold_reserve", ids)


if __name__ == "__main__":
    unittest.main()
