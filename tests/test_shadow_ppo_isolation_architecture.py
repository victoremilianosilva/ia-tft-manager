"""Architecture contract: native strategic facts flow into PPO without legacy strategy APIs."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "cpp" / "src" / "lobby" / "TftEngine.cpp"
ENGINE_HEADER = ROOT / "cpp" / "include" / "lobby" / "TftEngine.hpp"
BINDINGS = ROOT / "cpp" / "bindings" / "tft_engine_bindings.cpp"
PYTHON_ADAPTER = ROOT / "cpp_lobby_env.py"
ENGINE_CONTRACTS = ROOT / "engine_contracts.py"
SEMANTIC = ROOT / "semantic_observation.py"
TRAINER = ROOT / "trainer.py"
POLICY = ROOT / "policy.py"
ROLLOUT = ROOT / "rollout.py"
REWARD = ROOT / "cpp" / "include" / "reward" / "RewardManager.hpp"
CANDIDATE_BUILDER = ROOT / "cpp" / "include" / "composition_intelligence" / "StrategicActionCandidateBuilder.hpp"
CONTEXTUAL_EVALUATOR = ROOT / "cpp" / "include" / "composition_intelligence" / "ContextualActionEvaluator.hpp"


class NativeStrategicPpoContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = ENGINE.read_text(encoding="utf-8")
        cls.engine_header = ENGINE_HEADER.read_text(encoding="utf-8")
        cls.bindings = BINDINGS.read_text(encoding="utf-8")
        cls.adapter = PYTHON_ADAPTER.read_text(encoding="utf-8")
        cls.contracts = ENGINE_CONTRACTS.read_text(encoding="utf-8")
        cls.semantic = SEMANTIC.read_text(encoding="utf-8")
        cls.trainer = TRAINER.read_text(encoding="utf-8")
        cls.policy = POLICY.read_text(encoding="utf-8")
        cls.rollout = ROLLOUT.read_text(encoding="utf-8")
        cls.reward = REWARD.read_text(encoding="utf-8")
        cls.candidate_builder = CANDIDATE_BUILDER.read_text(encoding="utf-8")
        cls.contextual_evaluator = CONTEXTUAL_EVALUATOR.read_text(encoding="utf-8")

    def test_legacy_strategy_contracts_are_absent(self):
        forbidden = (
            "StrategyInfo",
            "StrategyPolicy",
            "CompositionDirectionPolicy",
            "get_strategies",
            "get_viewer_strategy_snapshots",
            "get_strategy_snapshots",
            "update_legacy_strategy_compatibility_projection",
            "class Strategy(IntEnum)",
        )
        sources = (
            self.engine,
            self.engine_header,
            self.bindings,
            self.adapter,
            self.contracts,
        )
        for source in sources:
            for token in forbidden:
                with self.subTest(token=token):
                    self.assertNotIn(token, source)

    def test_native_engine_publishes_owned_strategic_facts(self):
        self.assertIn("void refresh_native_strategic_state(std::size_t i)", self.engine)
        self.assertIn("refresh_native_composition_candidates", self.engine)
        self.assertIn("refresh_native_strategic_runtime", self.engine)
        self.assertIn("AuditStrategicOwnerSnapshot strategic_state", self.engine_header)
        for field in (
            "active_composition_id",
            "active_composition_version",
            "direction_identity",
            "pivot_candidate_identity",
            "unit_copy_progress",
            "opportunity_cost_available",
        ):
            with self.subTest(field=field):
                self.assertIn(field, self.engine_header)

    def test_python_adapter_validates_native_strategic_snapshot(self):
        self.assertIn('strategic = player.get("strategic_state")', self.adapter)
        self.assertIn('strategic.get("unit_copy_progress")', self.adapter)
        self.assertIn('result.get("native_state_snapshot")', self.adapter)
        self.assertIn("get_audit_snapshot", self.engine)

    def test_semantic_projection_consumes_native_strategic_facts(self):
        self.assertIn('strategic = state.get("strategic_state")', self.semantic)
        for field in (
            "active_composition_valid",
            "direction_valid",
            "pivot_candidate_valid",
            "unit_copy_progress",
            "opportunity_cost_available",
        ):
            with self.subTest(field=field):
                self.assertIn(field, self.semantic)

    def test_trainer_passes_semantic_state_to_ppo_and_rollout(self):
        self.assertNotIn("build_semantic_batch(", self.trainer)
        self.assertNotIn("project_semantic_batch", self.trainer)
        self.assertIn("self.vec_env.native_ppo_input(", self.trainer)
        self.assertIn("NativePPOInputBatch.from_native_payload", self.trainer)
        self.assertNotIn("supports_native_action_batch", self.trainer)
        self.assertIn("current_ppo_input = next_ppo_input", self.trainer)
        self.assertIn("semantic_state=semantic_state", self.trainer)
        self.assertIn("next_ppo_input = NativePPOInputBatch.from_", self.trainer)
        self.assertIn("self.policy.get_value(", self.trainer)
        self.assertIn("native_input=next_ppo_input", self.trainer)
        self.assertIn("recurrent_state=recurrent_state", self.trainer)
        self.assertNotIn("sample_semantic_state", self.trainer)
        self.assertNotIn("self.policy.evaluate_actions(", self.trainer)
        self.assertIn("Native PPO rollout requires the semantic-state v9 contract", self.rollout)
        self.assertIn("semantic_state.get(\"contract_id\") != SEMANTIC_STATE_CONTRACT_ID", self.rollout)
        self.assertIn("self.semantic_numeric[self.ptr].copy_", self.rollout)

    def test_policy_uses_native_semantic_encoder(self):
        self.assertIn("self.semantic_encoder", self.policy)
        self.assertIn("self._semantic_entity_features", self.policy)
        self.assertIn("TFTPolicy requires the native semantic-state v9 contract", self.policy)

    def test_evaluator_candidates_remain_outside_the_ppo_data_plane(self):
        # The native evaluator may consume a snapshot and emit Viewer diagnostics,
        # but none of its outputs may enter policy observations, masks, logits,
        # rollout/loss inputs, or reward calculation.
        ppo_sources = (
            self.semantic, self.trainer, self.policy, self.rollout, self.reward,
        )
        forbidden_outputs = (
            "contextual_evaluator",
            "action_evaluator_comparison",
            "shadow_auxiliary_supervision",
            "candidate_generation",
        )
        for source in ppo_sources:
            for token in forbidden_outputs:
                with self.subTest(token=token):
                    self.assertNotIn(token, source)
        self.assertIn("native_pass_mask", self.candidate_builder)
        self.assertIn("native_BUY_XP_mask", self.candidate_builder)
        self.assertIn('"shadow_only", true', self.contextual_evaluator)
        self.assertIn('"native_action_applied", false', self.engine)
        self.assertIn("strategic_context.action_candidates = candidate_build.candidates", self.engine)
        self.assertIn('diagnostic_json["action_evaluator_comparison"]', self.engine)

    def test_ppo_action_resolution_remains_read_only(self):
        self.assertIn("StrategicActionExecutor", self.engine)
        self.assertIn("resolution_request.source_context", self.engine)
        self.assertIn("StrategicActionResolutionRequest", self.engine)


if __name__ == "__main__":
    unittest.main()
