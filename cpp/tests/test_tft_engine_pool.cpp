
#include "lobby/TftEngine.hpp"
#include "counterfactual/CounterfactualReplayRunner.hpp"
#include "lobby/SemanticProjectionV9.hpp"
#include "combat/CombatEvidence.hpp"
#include "lobby/ChampionCatalog.hpp"
#include "CombatEngine.hpp"
#include <nlohmann/json.hpp>

#include <algorithm>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <cmath>
#include <iostream>
#include <iterator>
#include <limits>
#include <memory>
#include <map>
#include <limits>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>
#include <utility>

void require(bool condition, const std::string& message) {
    if (!condition) {
        throw std::runtime_error(message);
    }
}


// Test harness helper: PASS-driven simulations must still resolve forced anvils.
// It only substitutes an action when PASS is masked out and the anvil-choice
// action is the only enabled decision head; ordinary invalid-action tests remain intact.
tft::StepResult step_with_pending_anvils(
    tft::TFTEngine& engine,
    std::array<tft::PlayerAction, tft::kPlayersPerLobby> actions
) {
    const auto masks = engine.get_action_masks();
    for (std::size_t player = 0; player < actions.size(); ++player) {
        if (actions[player].values[0] != 6 ||
            masks[player].type_mask[6] != 0 ||
            masks[player].type_mask[7] != 1 ||
            std::count(masks[player].type_mask.begin(), masks[player].type_mask.end(), 1) != 1 ||
            masks[player].item_target_mask[0] != 1) {
            continue;
        }
        const auto option = std::find(
            masks[player].item_inventory_mask.begin(),
            masks[player].item_inventory_mask.end(), 1);
        if (option != masks[player].item_inventory_mask.end()) {
            const auto option_index = static_cast<std::int32_t>(
                std::distance(masks[player].item_inventory_mask.begin(), option));
            actions[player].values = {7, option_index, 0, 0, 0, 0};
        }
    }
    return engine.step(actions);
}


#if defined(_MSC_VER)
#define TFT_TEST_NOINLINE __declspec(noinline)
#elif defined(__GNUC__) || defined(__clang__)
#define TFT_TEST_NOINLINE __attribute__((noinline))
#else
#define TFT_TEST_NOINLINE
#endif

// Native audit/decision results contain large fixed-size per-player feature
// blocks. Keep their return-value temporaries out of the integration main frame.
TFT_TEST_NOINLINE std::unique_ptr<tft::AuditSnapshot> audit_snapshot_on_heap(
    tft::TFTEngine& engine
) {
    return std::make_unique<tft::AuditSnapshot>(engine.get_audit_snapshot());
}

TFT_TEST_NOINLINE std::unique_ptr<tft::ResetResult> reset_on_heap(
    tft::TFTEngine& engine,
    std::uint64_t seed,
    bool capture_audit_snapshot = true
) {
    return std::make_unique<tft::ResetResult>(
        engine.reset(seed, capture_audit_snapshot));
}

TFT_TEST_NOINLINE std::unique_ptr<tft::StepResult> step_on_heap(
    tft::TFTEngine& engine,
    const std::array<tft::PlayerAction, tft::kPlayersPerLobby>& actions,
    bool timer_enabled = false,
    bool timer_expired = false,
    bool capture_audit_snapshot = true
) {
    return std::make_unique<tft::StepResult>(
        engine.step(actions, timer_enabled, timer_expired, capture_audit_snapshot));
}

TFT_TEST_NOINLINE std::unique_ptr<tft::StepResult> step_with_pending_anvils_on_heap(
    tft::TFTEngine& engine,
    std::array<tft::PlayerAction, tft::kPlayersPerLobby> actions
) {
    return std::make_unique<tft::StepResult>(
        step_with_pending_anvils(engine, std::move(actions)));
}

int main(int argc, char** argv) {
    try {
        require(argc >= 2 && argc <= 4, "Informe catalogo de campeoes, opcionalmente catalogo de itens de fixture e catalogo real para testes de bigorna.");

        const std::string json_path = argv[1];
        const std::string item_catalog_path = argc >= 3 ? argv[2] : std::string{};
        const std::string anvil_catalog_path = argc == 4 ? argv[3] : std::string{};

        tft::ChampionCatalog catalog(json_path);
        tft::TFTEngine engine(12345, json_path);

        // The PPO publication mode must retain semantic identity while skipping
        // the expensive full audit projection on both reset and step boundaries.
        tft::TFTEngine semantic_only_engine(54321, json_path, item_catalog_path);
        const auto semantic_only_reset = reset_on_heap(semantic_only_engine, 54321, false);

        // PASS does not mutate any input represented by NativeStrategicProfile.
        // Its post-action profile must therefore reuse the pre-action snapshot.
        semantic_only_engine.set_strategic_profile_metrics_enabled(true);
        std::array<tft::PlayerAction, tft::kPlayersPerLobby> profile_reuse_pass_actions{};
        for (auto& action : profile_reuse_pass_actions) action.values = {6, 0, 0, 0, 0, 0};
        (void)step_on_heap(semantic_only_engine, profile_reuse_pass_actions, false, false, false);
        const auto pass_capture_metrics =
            semantic_only_engine.get_strategic_profile_capture_metrics();
        require(pass_capture_metrics.calls == tft::kPlayersPerLobby &&
                    pass_capture_metrics.before_calls == tft::kPlayersPerLobby &&
                    pass_capture_metrics.after_calls == 0,
                "PASS must reuse the pre-action strategic profile instead of capturing it twice.");

        // Full in-memory lobby checkpoint: evaluate two different legal
        // alternatives from the same boundary, then restore/replay each branch.
        tft::TFTEngine checkpoint_engine(654321, json_path, item_catalog_path);
        (void)reset_on_heap(checkpoint_engine, 654321, false);
        require(checkpoint_engine.set_player_economy_for_testing(0, 100, 8, 0),
                "Could not prepare gold for deterministic alternative branches.");
        const auto branch_masks = checkpoint_engine.get_action_masks();
        require(branch_masks[0].type_mask[1] == 1 && branch_masks[0].type_mask[2] == 1,
                "REROLL and BUY_XP must both be legal at the checkpoint boundary.");
        const auto lobby_checkpoint = checkpoint_engine.capture_counterfactual_snapshot();
        require(static_cast<bool>(lobby_checkpoint),
                "Whole-lobby checkpoint capture returned an empty handle.");
        const auto source_audit = audit_snapshot_on_heap(checkpoint_engine);

        std::array<tft::PlayerAction, tft::kPlayersPerLobby> reroll_actions{};
        reroll_actions[0].values = {1, 0, 0, 0, 0, 0};
        std::array<tft::PlayerAction, tft::kPlayersPerLobby> xp_actions{};
        xp_actions[0].values = {2, 0, 0, 0, 0, 0};

        const auto reroll_branch = step_on_heap(
            checkpoint_engine, reroll_actions, false, false, false);
        require(checkpoint_engine.restore_counterfactual_snapshot(*lobby_checkpoint),
                "Could not restore checkpoint before the BUY_XP branch.");
        const auto xp_branch = step_on_heap(
            checkpoint_engine, xp_actions, false, false, false);
        const auto same_masks = [](const tft::PlayerActionMasks& lhs,
                                   const tft::PlayerActionMasks& rhs) {
            return lhs.type_mask == rhs.type_mask &&
                lhs.shop_mask == rhs.shop_mask &&
                lhs.bench_source_mask == rhs.bench_source_mask &&
                lhs.board_target_mask == rhs.board_target_mask &&
                lhs.board_source_mask == rhs.board_source_mask &&
                lhs.board_move_target_masks == rhs.board_move_target_masks &&
                lhs.bench_move_source_mask == rhs.bench_move_source_mask &&
                lhs.bench_to_board_target_masks == rhs.bench_to_board_target_masks &&
                lhs.item_inventory_mask == rhs.item_inventory_mask &&
                lhs.item_component_first_mask == rhs.item_component_first_mask &&
                lhs.item_component_pair_masks == rhs.item_component_pair_masks &&
                lhs.item_target_mask == rhs.item_target_mask;
        };
        const auto same_transition = [&](const tft::StepResult& lhs,
                                         const tft::StepResult& rhs) {
            if (lhs.observations != rhs.observations || lhs.rewards != rhs.rewards ||
                lhs.action_rewards != rhs.action_rewards ||
                lhs.combat_rewards != rhs.combat_rewards ||
                lhs.placement_rewards != rhs.placement_rewards ||
                lhs.decision_sequence != rhs.decision_sequence ||
                lhs.player_decision_sequences != rhs.player_decision_sequences ||
                lhs.temporal_events.size() != rhs.temporal_events.size()) return false;
            for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
                if (!same_masks(lhs.action_masks[player], rhs.action_masks[player]) ||
                    lhs.action_traces[player].requested_action !=
                        rhs.action_traces[player].requested_action ||
                    lhs.action_traces[player].effective_action !=
                        rhs.action_traces[player].effective_action ||
                    lhs.action_traces[player].handler_applied !=
                        rhs.action_traces[player].handler_applied ||
                    lhs.action_outcome_events[player].normalized_action !=
                        rhs.action_outcome_events[player].normalized_action ||
                    lhs.action_outcome_events[player].event_id !=
                        rhs.action_outcome_events[player].event_id) return false;
            }
            for (std::size_t event = 0; event < lhs.temporal_events.size(); ++event) {
                if (lhs.temporal_events[event].event_id != rhs.temporal_events[event].event_id ||
                    lhs.temporal_events[event].global_sequence !=
                        rhs.temporal_events[event].global_sequence) return false;
            }
            return true;
        };
        require(reroll_branch->action_outcome_events[0].action_type !=
                    xp_branch->action_outcome_events[0].action_type &&
                reroll_branch->action_traces[0].effective_action !=
                    xp_branch->action_traces[0].effective_action &&
                reroll_branch->action_outcome_events[0].handler_applied &&
                xp_branch->action_outcome_events[0].handler_applied,
                "Distinct legal alternatives must be normalized and applied as different actions.");

        for (int replay = 0; replay < 2; ++replay) {
            require(checkpoint_engine.restore_counterfactual_snapshot(*lobby_checkpoint),
                    "Whole-lobby checkpoint failed validation or restore.");
            const auto replay_reroll = step_on_heap(
                checkpoint_engine, reroll_actions, false, false, false);
            require(same_transition(*reroll_branch, *replay_reroll),
                    "REROLL branch was not deterministic after checkpoint restore.");

            require(checkpoint_engine.restore_counterfactual_snapshot(*lobby_checkpoint),
                    "Whole-lobby checkpoint failed before replaying BUY_XP.");
            const auto replay_xp = step_on_heap(
                checkpoint_engine, xp_actions, false, false, false);
            require(same_transition(*xp_branch, *replay_xp),
                    "BUY_XP branch was not deterministic after checkpoint restore.");
        }

        // The replay loop above leaves the live Engine at the final branch.
        // Rewind to the exact source decision before deriving native masks and
        // semantic facts; otherwise the context cannot match source_audit.
        require(checkpoint_engine.restore_counterfactual_snapshot(*lobby_checkpoint),
                "Whole-lobby checkpoint failed before native opportunity enumeration.");

        // The offline runner executes each branch from the same full-lobby
        // checkpoint, then applies the same all-PASS continuation to the
        // declared player-decision horizon. It emits raw deltas only.
        const auto replay_report =
            tft::counterfactual::CounterfactualReplayRunner{}.run_from_native_decision(
                checkpoint_engine, lobby_checkpoint, *source_audit, 0,
                reroll_actions, 3);
        require(replay_report.complete && replay_report.branches.size() >= 2,
                "Offline counterfactual continuation did not complete native alternatives.");
        for (const auto& replay_branch : replay_report.branches) {
            require(replay_branch.source_audit_fingerprint ==
                        replay_report.source_audit_fingerprint &&
                    replay_branch.horizon_reached,
                    "Counterfactual branches did not share source identity and horizon.");
        }
        require(replay_report.source_metrics.legal_opportunity_count_available,
                "Source legal-opportunity baseline must come from the native decision.");
        const auto observed_replay = std::find_if(
            replay_report.branches.begin(), replay_report.branches.end(),
            [](const auto& branch) { return branch.observed; });
        const auto alternative_replay = std::find_if(
            replay_report.branches.begin(), replay_report.branches.end(),
            [](const auto& branch) { return !branch.observed; });
        require(observed_replay != replay_report.branches.end() &&
                alternative_replay != replay_report.branches.end() &&
                observed_replay->final_metrics.legal_opportunity_count_available &&
                alternative_replay->final_metrics.legal_opportunity_count_available,
                "Legal-opportunity comparison requires source and branch observations.");
        const auto legal_opportunity_delta = std::find_if(
            replay_report.evidence_deltas.begin(), replay_report.evidence_deltas.end(),
            [](const auto& evidence) {
                return evidence.metric == "final_legal_opportunity_count";
            });
        require(legal_opportunity_delta != replay_report.evidence_deltas.end() &&
                legal_opportunity_delta->eligible_for_opportunity_cost &&
                std::abs(legal_opportunity_delta->alternative_minus_observed -
                    (static_cast<double>(alternative_replay->final_metrics.concrete_legal_opportunity_count) -
                     static_cast<double>(observed_replay->final_metrics.concrete_legal_opportunity_count))) < 1e-9,
                "Legal-opportunity evidence must compare branch deltas against the same source baseline.");
        require(!replay_report.evidence_deltas.empty(),
                "Counterfactual runner did not emit raw attribution evidence.");
        for (std::size_t i = 0; i < replay_report.evidence_deltas.size(); ++i) {
            const auto& evidence = replay_report.evidence_deltas[i];
            require(!evidence.evidence_id.empty(),
                    "Counterfactual evidence requires a stable identity.");
            for (std::size_t j = i + 1; j < replay_report.evidence_deltas.size(); ++j) {
                require(evidence.evidence_id != replay_report.evidence_deltas[j].evidence_id,
                        "Counterfactual evidence identity was credited more than once.");
            }
            if (evidence.owner == "economic_reward" ||
                evidence.owner == "board_quality_reward" ||
                evidence.owner == "survival_placement_reward") {
                require(!evidence.eligible_for_opportunity_cost,
                        "Existing reward-owned evidence must not be counted as opportunity cost.");
            }
            if (evidence.owner == "opportunity_cost_residual") {
                require(evidence.valuation_status == "unvalued_raw_delta_only",
                        "Opportunity residual must remain raw until independently calibrated.");
            }
        }
        const auto replay_json = replay_report.to_json();
        require(replay_json["reward_activation_allowed"] == false &&
                replay_json["scalar_opportunity_cost"].is_null(),
                "Offline replay must not activate or invent a scalar PPO reward.");
        require(semantic_only_reset->native_decision_state &&
                !semantic_only_reset->native_decision_state->audit_snapshot,
                "PPO reset capture must omit the full audit snapshot when requested.");
        require(semantic_only_reset->native_decision_state->semantic_projection.engine_instance_id ==
                    semantic_only_reset->engine_instance_id,
                "Semantic-only reset must retain exact decision identity.");
        // Pool conservation is measured in physical champion copies, not
        // UnitInstance UUID count: three merged 1-star copies become one 2-star
        // UnitInstance but still consume three entries from UnitPool.
        tft::TFTEngine upgraded_checkpoint_engine(7654321, json_path, item_catalog_path);
        (void)reset_on_heap(upgraded_checkpoint_engine, 7654321, false);
        require(upgraded_checkpoint_engine.set_player_economy_for_testing(0, 100, 8, 0),
                "Could not prepare gold for upgraded-unit checkpoint fixture.");
        const auto& upgraded_fixture_champion = catalog.all().front().api_name;
        for (std::int32_t slot = 0; slot < 3; ++slot) {
            require(upgraded_checkpoint_engine.set_shop_offer_for_testing(
                        0, slot, upgraded_fixture_champion),
                    "Could not seed repeated champion offers for merge fixture.");
        }
        for (std::int32_t slot = 0; slot < 3; ++slot) {
            std::array<tft::PlayerAction, tft::kPlayersPerLobby> buy_actions{};
            for (auto& action : buy_actions) action.values = {6, 0, 0, 0, 0, 0};
            buy_actions[0].values = {0, slot, 0, 0, 0, 0};
            const auto masks = upgraded_checkpoint_engine.get_action_masks();
            require(masks[0].type_mask[0] == 1 &&
                    masks[0].shop_mask[static_cast<std::size_t>(slot)] == 1,
                    "Repeated champion offer must remain legally purchasable.");
            (void)step_on_heap(upgraded_checkpoint_engine, buy_actions, false, false, false);
        }
        (void)audit_snapshot_on_heap(upgraded_checkpoint_engine);
        const auto upgraded_checkpoint =
            upgraded_checkpoint_engine.capture_counterfactual_snapshot();
        require(static_cast<bool>(upgraded_checkpoint),
                "Upgraded-unit lobby checkpoint capture returned an empty handle.");
        require(upgraded_checkpoint_engine.restore_counterfactual_snapshot(*upgraded_checkpoint),
                "Checkpoint with a merged 2-star unit must preserve physical pool-copy accounting.");

        std::array<tft::PlayerAction, tft::kPlayersPerLobby> semantic_only_actions{};
        for (auto& action : semantic_only_actions) action.values = {6, 0, 0, 0, 0, 0};
        const auto semantic_only_step = step_on_heap(
            semantic_only_engine, semantic_only_actions, false, false, false);
        require(semantic_only_step->native_decision_state &&
                !semantic_only_step->native_decision_state->audit_snapshot,
                "PPO step capture must omit the full audit snapshot when requested.");
        require(semantic_only_step->native_decision_state->semantic_projection.snapshot_sequence ==
                    semantic_only_step->decision_sequence,
                "Semantic-only step must retain the exact published decision sequence.");
        for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
            const auto& action_event = semantic_only_step->action_outcome_events[player];
            require(action_event.board_quality_contract_id == "tft.ppo.board-quality-shadow" &&
                    action_event.board_quality_contract_version == 1 &&
                    action_event.board_quality_evidence_available,
                    "Native action event must carry versioned board-quality shadow evidence.");
            require(std::isfinite(action_event.board_quality_score_before) &&
                    std::isfinite(action_event.board_quality_score_after) &&
                    std::isfinite(action_event.board_quality_shadow_reward) &&
                    std::abs(action_event.board_quality_score_before) <= 1.0 &&
                    std::abs(action_event.board_quality_score_after) <= 1.0 &&
                    std::abs(action_event.board_quality_shadow_reward) <= 0.10,
                    "Board-quality shadow evidence must be finite and bounded.");
            require(std::abs(semantic_only_step->action_rewards[player] -
                                 action_event.board_quality_shadow_reward) <= 1e-6f,
                    "Board-quality reward must reach the PPO action reward carrier.");
        }
        semantic_only_engine.close();

        // Physical UnitInstance UUIDs are unique across the whole Engine
        // episode, while the Engine-instance + episode envelope scopes them.
        const auto identity_before_reset = audit_snapshot_on_heap(engine);
        const auto engine_instance_before_reset = engine.engine_instance_id();
        require(identity_before_reset->engine_instance_id == engine_instance_before_reset,
                "AuditSnapshot perdeu a identidade da instância da Engine.");
        require(identity_before_reset->shared_pool.catalog_fingerprint.size() == 64,
                "Snapshot do pool não publicou fingerprint SHA-256 do catálogo.");
        require(!identity_before_reset->players[0].bench[0].uuid.empty(),
                "Unidade inicial do banco não recebeu UUID.");
        std::unordered_set<std::string> episode_unit_ids;
        for (const auto& player : identity_before_reset->players) {
            for (const auto& unit : player.board) {
                if (unit.occupied) {
                    require(!unit.uuid.empty(), "Unidade do tabuleiro sem UUID.");
                    require(episode_unit_ids.insert(unit.uuid).second,
                            "UUID físico duplicado entre jogadores/tabuleiro/banco no mesmo episódio.");
                }
            }
            for (const auto& unit : player.bench) {
                if (unit.occupied) {
                    require(!unit.uuid.empty(), "Unidade do banco sem UUID.");
                    require(episode_unit_ids.insert(unit.uuid).second,
                            "UUID físico duplicado entre jogadores/tabuleiro/banco no mesmo episódio.");
                }
            }
        }
        const auto require_unique_active_uuid_ownership = [](const auto& snapshot) {
            std::unordered_set<std::string> active_uuids;
            for (const auto& player : snapshot.players) {
                for (const auto& unit : player.board) {
                    if (unit.occupied) {
                        require(!unit.uuid.empty(), "Unidade ativa no board sem UUID.");
                        require(active_uuids.insert(unit.uuid).second,
                                "UUID duplicado entre owners ativos do board/bench.");
                    }
                }
                for (const auto& unit : player.bench) {
                    if (unit.occupied) {
                        require(!unit.uuid.empty(), "Unidade ativa no bench sem UUID.");
                        require(active_uuids.insert(unit.uuid).second,
                                "UUID duplicado entre owners ativos do board/bench.");
                    }
                }
            }
        };
        require_unique_active_uuid_ownership(*identity_before_reset);
        const auto initial_episode_id = identity_before_reset->episode_id;
        const auto initial_owned_uuid = identity_before_reset->players[0].bench[0].uuid;

        // Same seed may reproduce the factory UUID stream; a different
        // Engine-instance scope must still make the physical identity distinct.
        tft::TFTEngine independent_engine(12345, json_path);
        const auto independent_identity = audit_snapshot_on_heap(independent_engine);
        require(identity_before_reset->shared_pool.catalog_fingerprint ==
                    independent_identity->shared_pool.catalog_fingerprint,
                "Catálogos idênticos produziram fingerprints diferentes.");
        require(independent_identity->engine_instance_id != engine_instance_before_reset,
                "Duas instâncias independentes receberam o mesmo engine_instance_id.");
        require(independent_identity->players[0].bench[0].uuid == initial_owned_uuid,
                "O fixture deixou de reproduzir o UUID da fábrica com seed idêntica.");

        const auto initial_state = engine.get_public_state();
        const auto initial_observations = engine.get_observations();
        require(engine.observation_dim() == 1,
                "Native PPO observation must be a neutral semantic-state carrier.");
        require(initial_observations.size() ==
                    tft::kPlayersPerLobby * engine.observation_dim(),
                "Tamanho do carrier de observacoes nao corresponde a dimensao declarada.");
        require(std::all_of(initial_observations.begin(), initial_observations.end(),
                            [](float value) { return value == 0.0f; }),
                "Native observation carrier must not publish positional features.");

        const auto comp_champion = std::find_if(
            catalog.all().begin(), catalog.all().end(),
            [](const auto& champion) { return !champion.traits.empty(); });
        require(comp_champion != catalog.all().end(),
                "Catalogo nao possui campeao com traits para testar composicao.");
        require(engine.set_unit_for_testing(
                    0, true, 0, comp_champion->api_name, 1),
                "Nao foi possivel configurar unidade de teste para composicao.");

        tft::CombatItem fixture_item{};
        fixture_item.api_name = "fixture_blade";
        fixture_item.name = "Fixture Blade";
        fixture_item.attack_damage = 15.0f;
        require(engine.set_unit_items_for_testing(0, true, 0, {fixture_item}),
                "Nao foi possivel anexar item à unidade de fixture.");
        const auto equipped_audit = audit_snapshot_on_heap(engine);
        require(equipped_audit->players[0].board[0].item_ids.size() == 1 &&
                    equipped_audit->players[0].board[0].item_ids[0] == "fixture_blade",
                "Snapshot nativo nao expõe o item equipado na unidade.");
        require(!engine.set_unit_items_for_testing(
                    0, true, 0, {fixture_item, fixture_item, fixture_item, fixture_item}),
                "Uma unidade nao pode receber mais de tres itens.");
        tft::CombatItem invalid_item = fixture_item;
        invalid_item.attack_damage = std::numeric_limits<float>::quiet_NaN();
        require(!engine.set_unit_items_for_testing(0, true, 0, {invalid_item}),
                "Bonus numerico invalido nao deve entrar no estado da unidade.");

        const auto carrier_after_mutation = engine.get_observations();
        require(carrier_after_mutation.size() == tft::kPlayersPerLobby &&
                    std::all_of(carrier_after_mutation.begin(), carrier_after_mutation.end(),
                                [](float value) { return value == 0.0f; }),
                "Alteracoes do tabuleiro/itens nao podem voltar a ocupar offsets posicionais.");

        require(
            initial_state.players.size() == tft::kPlayersPerLobby,
            "Quantidade inicial de jogadores incorreta."
        );

        for (const auto& player : initial_state.players) {
            require(player.gold == 0, "Ouro inicial deveria ser zero.");
            require(player.level == 2, "Nivel inicial deveria ser 2.");
            require(player.xp == 0, "XP inicial deveria ser zero.");
        }

        require(catalog.size() > 0, "Catálogo vazio.");

        for (const auto& champion : catalog.all()) {
            require(
                engine.pool_initial_count(champion.internal_id) > 0,
                "Campeão sem estoque inicial."
            );

            require(
                engine.pool_available(champion.internal_id) <=
                    engine.pool_initial_count(champion.internal_id),
                "Estoque ultrapassou a quantidade inicial."
            );
        }

        const auto total_with_initial_shops = engine.pool_total_available();

        // O reset devolve as ofertas antigas e gera lojas novas sem
        // duplicar nem perder cópias do pool compartilhado.
        const auto reset_result = reset_on_heap(engine, 12345);
        const auto identity_after_reset = audit_snapshot_on_heap(engine);
        require(identity_after_reset->engine_instance_id == engine_instance_before_reset,
                "Reset alterou a identidade da instância da Engine.");
        // The PPO carrier is captured from Engine state at the same decision
        // boundary as the complete audit snapshot. Verify byte-identical v9
        // projection for reset and step results, without an audit-to-carrier adapter.
        std::map<std::string, std::int32_t> semantic_catalog;
        for (const auto& champion : catalog.all())
            semantic_catalog.emplace(champion.api_name, champion.internal_id);
        const auto assert_semantic_projection_parity = [&](const auto& result_owner) {
            require(static_cast<bool>(result_owner),
                    "Resultado nativo sem owner do StepResult.");
            const auto& result = *result_owner;
            for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
                std::vector<double> audit_numeric;
                std::vector<double> native_numeric;
                require(static_cast<bool>(result.native_decision_state),
                        "Resultado nativo sem owner do decision state.");
                const auto& decision_state = *result.native_decision_state;
                require(static_cast<bool>(decision_state.audit_snapshot),
                        "Default decision capture must preserve the complete audit snapshot.");
                const auto audit_projection = tft::semantic_v9::project_player(
                    *decision_state.audit_snapshot, 0, player, semantic_catalog, audit_numeric);
                const auto native_projection = tft::semantic_v9::project_player(
                    decision_state.semantic_projection, 0, player,
                    semantic_catalog, native_numeric);
                require(audit_projection.sha256 == native_projection.sha256,
                        "Carrier nativo divergiu do hash semântico v9 do AuditSnapshot.");
                require(audit_projection.item_catalog_sha256 == native_projection.item_catalog_sha256,
                        "Carrier nativo divergiu do fingerprint do catálogo de itens.");
                require(audit_numeric == native_numeric,
                        "Carrier nativo divergiu dos valores numéricos semânticos v9.");
                require(audit_projection.champion_ids == native_projection.champion_ids,
                        "Carrier nativo divergiu dos IDs de campeões semânticos.");
                require(audit_projection.trait_ids == native_projection.trait_ids,
                        "Carrier nativo divergiu dos IDs de traits semânticos.");
                require(audit_projection.identity == native_projection.identity,
                        "Carrier nativo divergiu da identidade semântica.");
                require(audit_projection.item_state_identity == native_projection.item_state_identity,
                        "Carrier nativo divergiu da identidade de itens.");
                require(audit_projection.occupied == native_projection.occupied,
                        "Carrier nativo divergiu da ocupação das entidades.");
                require(audit_projection.unit_uuids == native_projection.unit_uuids,
                        "Carrier nativo divergiu dos UUIDs físicos.");
                require(audit_projection.shop_offer_revisions == native_projection.shop_offer_revisions,
                        "Carrier nativo divergiu das revisões da loja.");
            }
        };
        assert_semantic_projection_parity(reset_result);

        require(identity_after_reset->episode_id > initial_episode_id,
                "Reset não avançou a identidade do episódio.");
        require(identity_after_reset->players[0].bench[0].uuid == initial_owned_uuid,
                "O teste não confirmou a repetição esperada do UUID da fábrica após reset com mesmo seed.");
        require_unique_active_uuid_ownership(*identity_after_reset);
        require(identity_after_reset->engine_instance_id != independent_identity->engine_instance_id,
                "Escopos de Engine independentes foram confundidos após reset.");
        const auto total_after_reset = engine.pool_total_available();
        require(total_after_reset == total_with_initial_shops,
                "Reset mudou o estoque líquido das lojas iniciais.");

        const auto reset_state = engine.get_public_state();

        require(
            reset_state.players.size() == tft::kPlayersPerLobby,
            "Quantidade de jogadores incorreta apos reset."
        );

        for (const auto& player : reset_state.players) {
            require(player.gold == 0, "Reset nao restaurou o ouro.");
            require(player.level == 2, "Reset nao restaurou o nivel.");
            require(player.xp == 0, "Reset nao restaurou o XP.");
        }

        // As ofertas iniciais permanecem retiradas do pool após reset.
        // O total líquido já foi comparado acima e cada estoque deve
        // continuar dentro dos limites definidos para o campeão.
        require(engine.pool_total_available() <= total_with_initial_shops,
                "Pool aumentou inesperadamente após reset.");
        for (const auto& champion : catalog.all()) {
            require(
                engine.pool_available(champion.internal_id) <=
                    engine.pool_initial_count(champion.internal_id),
                "Reset ultrapassou o estoque inicial de um campeão."
            );
        }

        // Ações semanticamente inválidas devem falhar antes de qualquer
        // mutação do lote (inclusive renda/avanço de rodada).
        const auto round_before_invalid = engine.round();
        const auto pool_before_invalid = engine.pool_total_available();
        const auto gold_before_invalid =
            engine.get_public_state().players[0].gold;

        std::array<tft::PlayerAction, tft::kPlayersPerLobby> invalid_actions{};
        for (auto& action : invalid_actions) {
            action.values = {6, 0, 0, 0, 0, 0};
        }
        invalid_actions[0].values = {5, 0, 8, 0, 0, 0}; // Slot vazio; slot 0 contém a unidade inicial.

        bool invalid_sell_rejected = false;
        try {
            (void)step_with_pending_anvils_on_heap(engine, invalid_actions);
        } catch (const std::invalid_argument&) {
            invalid_sell_rejected = true;
        }
        require(invalid_sell_rejected,
                "Venda de slot vazio deveria ser rejeitada.");
        require(engine.round() == round_before_invalid,
                "Ação inválida avançou a rodada.");
        require(engine.pool_total_available() == pool_before_invalid,
                "Ação inválida alterou o estoque.");
        require(engine.get_public_state().players[0].gold == gold_before_invalid,
                "Ação inválida alterou o ouro.");

        invalid_actions[0].values = {0, 0, 0, 0, 0, 0}; // Sem ouro.
        bool invalid_buy_rejected = false;
        try {
            (void)step_with_pending_anvils_on_heap(engine, invalid_actions);
        } catch (const std::invalid_argument&) {
            invalid_buy_rejected = true;
        }
        require(invalid_buy_rejected,
                "Compra sem ouro deveria ser rejeitada.");
        require(engine.round() == round_before_invalid,
                "Compra inválida avançou a rodada.");
        require(engine.pool_total_available() == pool_before_invalid,
                "Compra inválida alterou o estoque.");
        require(engine.get_public_state().players[0].gold == gold_before_invalid,
                "Compra inválida alterou o ouro.");

        // Valida renda, máscara e compra a partir da loja inicial.
        std::array<tft::PlayerAction, tft::kPlayersPerLobby> actions{};
        for (auto& action : actions) action.values = {6, 0, 0, 0, 0, 0};
        // Only a calibrated, identity/sequence-bound prediction may enter
        // the Shadow economic context; experimental or stale predictions fail closed.
        tft::combat_evidence::CombatCalibrationCohort combat_cohort;
        combat_cohort.round = 1;
        combat_cohort.horizon_rounds = 1;
        combat_cohort.engine_version = "combat-engine-generic.v1";
        combat_cohort.composition_signature = "fixture-composition";
        combat_cohort.mechanics_signature = "fixture-mechanics";
        std::vector<tft::combat_evidence::ObservedCombatOutcome> combat_outcomes;
        for (std::uint64_t sample = 0; sample < 30; ++sample) {
            tft::combat_evidence::ObservedCombatOutcome outcome;
            outcome.match_id = 1000 + sample;
            outcome.player_id = static_cast<std::int32_t>(sample % 8);
            outcome.round = 1;
            outcome.sequence = 1;
            outcome.incoming_damage = 5.0;
            outcome.observed = true;
            outcome.source = "versioned_replay_outcome.v1";
            outcome.replay_artifact_id = "fixture-replay-" + std::to_string(sample % 3);
            outcome.dataset_version = "fixture-combat-dataset.v1";
            outcome.engine_version = combat_cohort.engine_version;
            outcome.composition_signature = combat_cohort.composition_signature;
            outcome.mechanics_signature = combat_cohort.mechanics_signature;
            outcome.horizon_rounds = 1;
            combat_outcomes.push_back(std::move(outcome));
        }
        auto combat_distribution =
            tft::combat_evidence::CombatPredictionCalibrator{}.calibrate_for_cohort(
                combat_outcomes, identity_after_reset->episode_id, 0, 1, 15,
                combat_cohort, 30);
        tft::combat_evidence::CalibrationAcceptanceCriteria combat_criteria;
        combat_criteria.approved = true;
        combat_criteria.protocol_id = "combat-calibration.v1";
        combat_criteria.minimum_training_samples = 30;
        combat_criteria.minimum_validation_samples = 20;
        combat_criteria.minimum_test_samples = 30;
        combat_criteria.maximum_mae = 5.0;
        combat_criteria.minimum_p90_coverage = 0.85;
        combat_criteria.maximum_p90_coverage = 0.95;
        combat_criteria.maximum_brier_score = 0.10;
        tft::combat_evidence::CalibrationValidationMetrics combat_metrics;
        combat_metrics.report_sha256 = std::string(64, 'a');
        combat_metrics.training_sample_count = 30;
        combat_metrics.train_manifest_sha256 = std::string(64, 'b');
        combat_metrics.validation_manifest_sha256 = std::string(64, 'c');
        combat_metrics.test_manifest_sha256 = std::string(64, 'd');
        combat_metrics.episode_splits_disjoint = true;
        combat_metrics.validation_sample_count = 25;
        combat_metrics.test_sample_count = 40;
        combat_metrics.mae = 1.2;
        combat_metrics.p90_coverage = 0.90;
        combat_metrics.brier_score = 0.05;
        require(tft::combat_evidence::approve_calibration(
                    combat_distribution, combat_metrics, combat_criteria),
                "Fixture cohort de combate não passou pelo gate de calibração.");
        auto calibrated_combat_risk =
            tft::combat_evidence::derive_survival_risk(100.0, combat_distribution);
        require(calibrated_combat_risk.available,
                "Não foi possível derivar risco do cohort aprovado.");

        // O treinamento só resolve a preparação depois de 15 ações de cada
        // jogador; PASS conta como ação, mas não encerra a rodada sozinho.
        for (int action = 0; action < 14; ++action)
            (void)step_with_pending_anvils_on_heap(engine, actions);
        tft::combat_evidence::SurvivalRiskEvidence forged_combat_risk;
        forged_combat_risk.available = true;
        forged_combat_risk.match_id = calibrated_combat_risk.match_id;
        forged_combat_risk.player_id = calibrated_combat_risk.player_id;
        forged_combat_risk.round = calibrated_combat_risk.round;
        forged_combat_risk.sequence = calibrated_combat_risk.sequence;
        forged_combat_risk.expected_damage = calibrated_combat_risk.expected_damage;
        forged_combat_risk.elimination_risk = calibrated_combat_risk.elimination_risk;
        forged_combat_risk.horizon_rounds = calibrated_combat_risk.horizon_rounds;
        forged_combat_risk.uncertainty = calibrated_combat_risk.uncertainty;
        forged_combat_risk.calibration_protocol_id =
            calibrated_combat_risk.calibration_protocol_id;
        forged_combat_risk.calibration_report_sha256 =
            calibrated_combat_risk.calibration_report_sha256;
        forged_combat_risk.dataset_version = calibrated_combat_risk.dataset_version;
        forged_combat_risk.replay_artifact_ids =
            calibrated_combat_risk.replay_artifact_ids;
        forged_combat_risk.source = calibrated_combat_risk.source;
        require(!engine.publish_combat_prediction_evidence(forged_combat_risk),
                "Risco manualmente montado sem token de aprovação deve ser rejeitado.");
        require(engine.publish_combat_prediction_evidence(calibrated_combat_risk),
                "A Engine deveria aceitar risco calibrado para a próxima sequência.");
        auto experimental_combat_risk = calibrated_combat_risk;
        experimental_combat_risk.source = "experimental_replay_cohort_distribution.v1";
        require(!engine.publish_combat_prediction_evidence(experimental_combat_risk),
                "A Engine não pode aceitar projeção experimental como evidência econômica.");
        const auto first_prediction_step = step_with_pending_anvils_on_heap(engine, actions);
        require(std::any_of(first_prediction_step->events.begin(),
            first_prediction_step->events.end(), [](const auto& event) {
                return event.find("COMBAT_PREDICTION_EVIDENCE_APPLIED") != std::string::npos;
            }), "Risco calibrado não chegou ao contexto econômico Shadow.");
        require(!engine.publish_combat_prediction_evidence(calibrated_combat_risk),
                "A Engine não pode reutilizar evidência de uma sequência anterior.");
        for (int action = 0; action < 15; ++action) {
            (void)step_with_pending_anvils_on_heap(engine, actions);
        } // duas rodadas completas de 15 ações

        // Uma ação inválida do jogador 0 não pode permitir que uma compra
        // válida do jogador 1 seja executada parcialmente no mesmo lote.
        const auto state_before_atomic_batch = engine.get_public_state();
        const auto pool_before_atomic_batch = engine.pool_total_available();
        const auto masks_before_atomic_batch = engine.get_action_masks();
        std::int32_t player1_buy_slot = -1;
        for (std::int32_t slot = 0;
             slot < static_cast<std::int32_t>(tft::kShopSlots);
             ++slot) {
            if (masks_before_atomic_batch[1].shop_mask[
                    static_cast<std::size_t>(slot)] == 1) {
                player1_buy_slot = slot;
                break;
            }
        }
        require(player1_buy_slot >= 0,
                "Jogador 1 deveria ter uma compra válida para testar atomicidade.");

        for (auto& action : actions) {
            action.values = {6, 0, 0, 0, 0, 0};
        }
        actions[0].values = {5, 0, 8, 0, 0, 0}; // Slot vazio; slot 0 contém a unidade inicial.
        actions[1].values = {0, player1_buy_slot, 0, 0, 0, 0}; // Compra válida.

        bool mixed_batch_rejected = false;
        try {
            (void)step_with_pending_anvils_on_heap(engine, actions);
        } catch (const std::invalid_argument&) {
            mixed_batch_rejected = true;
        }
        require(mixed_batch_rejected,
                "Lote com uma ação inválida deveria ser rejeitado.");
        const auto state_after_atomic_batch = engine.get_public_state();
        require(engine.round() == 2,
                "Lote inválido avançou a rodada.");
        require(engine.pool_total_available() == pool_before_atomic_batch,
                "Compra de outro jogador foi executada apesar do lote inválido.");
        require(state_after_atomic_batch.players[1].gold ==
                    state_before_atomic_batch.players[1].gold,
                "Lote inválido alterou o ouro de outro jogador.");

        for (auto& action : actions) {
            action.values = {6, 0, 0, 0, 0, 0};
        }
        const auto masks = engine.get_action_masks();
        require(masks[0].type_mask[0] == 1,
                "BUY deveria estar habilitado com ouro e espaço no banco.");
        std::int32_t buy_slot = -1;
        for (std::int32_t slot = 0; slot < static_cast<std::int32_t>(tft::kShopSlots); ++slot) {
            if (masks[0].shop_mask[static_cast<std::size_t>(slot)] == 1) {
                buy_slot = slot; break;
            }
        }
        require(buy_slot >= 0, "Nenhum slot de compra válido foi mascarado.");
        actions[0].values = {0, buy_slot, 0, 0, 0, 0};
        const auto bought = step_with_pending_anvils_on_heap(engine, actions);
        assert_semantic_projection_parity(bought);
        require(bought->players[0].gold >= 0,
                "Compra deixou ouro negativo.");
        require(std::abs(bought->rewards[0] - bought->action_rewards[0]) < 1e-6f,
                "Compra sem combate deve retornar apenas a recompensa da acao.");
        require(bought->action_rewards[0] > -0.25f && bought->action_rewards[0] < 0.50f,
                "Recompensa de compra com shaping economico deve permanecer limitada.");

        // Physical copy accounting is a native producer contract. Validate it
        // directly from the same atomic audit snapshot consumed by PPO/training.
        const auto native_strategy_snapshot = audit_snapshot_on_heap(engine);
        const auto& native_player = native_strategy_snapshot->players[0];
        const auto& native_strategy = native_player.strategic_state;
        std::size_t physical_owned_units = 0;
        for (const auto& unit : native_player.board)
            if (unit.occupied) ++physical_owned_units;
        for (const auto& unit : native_player.bench)
            if (unit.occupied) ++physical_owned_units;
        require(physical_owned_units > 0,
                "Fixture nativo não possui unidades físicas para contabilizar.");
        require(!native_strategy.unit_copy_progress.empty(),
                "Produtor nativo não publicou progresso de cópias das unidades.");
        require(std::all_of(native_strategy.unit_copy_progress.begin(),
                            native_strategy.unit_copy_progress.end(),
                            [](const auto& progress) {
                                return progress.champion_internal_id >= 0 &&
                                    progress.owned_copy_equivalent > 0;
                            }),
                "Progresso nativo contém cópias sem identidade ou quantidade válida.");

        // Mesmo com MOVE_BENCH habilitado por existir uma unidade no banco,
        // uma origem vazia deve rejeitar o lote sem efeitos colaterais.
        const auto round_before_invalid_move = engine.round();
        const auto gold_before_invalid_move =
            engine.get_public_state().players[0].gold;
        const auto pool_before_invalid_move = engine.pool_total_available();
        const auto metrics_before_invalid_move =
            engine.get_anti_loop_metrics()[0];

        actions[0].values = {3, 0, 8, 27, 0, 0}; // Slot 8 vazio.
        bool invalid_move_rejected = false;
        try {
            (void)step_with_pending_anvils_on_heap(engine, actions);
        } catch (const std::invalid_argument&) {
            invalid_move_rejected = true;
        }
        require(invalid_move_rejected,
                "Movimento a partir de slot vazio deveria ser rejeitado.");
        require(engine.round() == round_before_invalid_move,
                "Movimento inválido avançou a rodada.");
        require(engine.get_public_state().players[0].gold ==
                    gold_before_invalid_move,
                "Movimento inválido alterou o ouro.");
        require(engine.pool_total_available() == pool_before_invalid_move,
                "Movimento inválido alterou o estoque.");
        require(engine.get_anti_loop_metrics()[0].execution_attempts ==
                    metrics_before_invalid_move.execution_attempts,                "Movimento inválido alterou as métricas anti-loop.");

        actions[0].values = {6, 0, 0, 0, 0, 0};

        require(engine.set_shop_locked(0, true),
                "A loja deveria passar de desbloqueada para bloqueada.");
        require(engine.is_shop_locked(0), "A loja não ficou bloqueada.");
        require(!engine.toggle_shop_lock(0), "Toggle deveria desbloquear a loja.");
        require(!engine.is_shop_locked(0), "A loja deveria estar desbloqueada.");

        const auto pool_before_sale = engine.pool_total_available();
        actions[0].values = {5, 0, 0, 0, 0, 0};
        const auto sold = step_with_pending_anvils_on_heap(engine, actions);
        require(engine.pool_total_available() == pool_before_sale + 1,
                "Venda não devolveu exatamente uma cópia ao pool.");
        const auto sale_gold_delta =
            sold->players[0].gold - bought->players[0].gold;
        require(
            sale_gold_delta == 1 || sale_gold_delta == 2,
            "Venda deveria creditar somente o valor do campeão; "
            "a renda da rodada ainda não deve ser aplicada antes da décima quinta ação."
        );
        require(
            engine.round() == 2,
            "A rodada avançou antes de o jogador 0 terminar a preparação."
        );

        const auto buy_masks = engine.get_action_masks();
        std::int32_t second_buy_slot = -1;
        for (std::int32_t slot = 0; slot < static_cast<std::int32_t>(tft::kShopSlots); ++slot) {
            if (buy_masks[0].shop_mask[static_cast<std::size_t>(slot)] == 1) {
                second_buy_slot = slot;
                break;
            }
        }
        require(second_buy_slot >= 0, "Nenhuma oferta válida para segunda compra.");
        actions[0].values = {0, second_buy_slot, 0, 0, 0, 0};
        (void)step_with_pending_anvils_on_heap(engine, actions);

        const auto bench_masks = engine.get_action_masks();
        require(bench_masks[0].type_mask[3] == 1,
                "MOVE_BENCH deveria estar habilitado para unidade no banco.");
        std::int32_t bench_slot = -1;
        std::int32_t board_target = -1;
        for (std::int32_t source = 0; source < static_cast<std::int32_t>(tft::kBenchSlots); ++source) {
            for (std::int32_t target = 0; target < static_cast<std::int32_t>(tft::kBoardSlots); ++target) {
                const auto index = static_cast<std::size_t>(
                    source * static_cast<std::int32_t>(tft::kBoardSlots) + target
                );
                if (bench_masks[0].bench_to_board_target_masks[index] == 1) {
                    bench_slot = source;
                    board_target = target;
                    break;
                }
            }
            if (bench_slot >= 0) break;
        }
        require(bench_slot >= 0 && board_target >= 0,
                "ActionMaskEngine não encontrou movimento banco-tabuleiro.");
        actions[0].values = {3, 0, bench_slot, board_target, 0, 0};
        (void)step_with_pending_anvils_on_heap(engine, actions);

        auto metrics = engine.get_anti_loop_metrics();
        require(metrics[0].execution_attempts == 1,
                "Tentativa de movimento não foi contabilizada.");
        require(metrics[0].bench_to_board_executed == 1,
                "Movimento banco-tabuleiro não foi contabilizado.");

        const auto board_masks = engine.get_action_masks();
        require(board_masks[0].type_mask[4] == 1,
                "MOVE_BOARD deveria estar habilitado após colocar unidade no tabuleiro.");
        std::int32_t board_source = -1;
        std::int32_t next_target = -1;
        for (std::int32_t source = 0; source < static_cast<std::int32_t>(tft::kBoardSlots); ++source) {
            if (board_masks[0].board_source_mask[static_cast<std::size_t>(source)] != 1) continue;
            for (std::int32_t target = 0; target < static_cast<std::int32_t>(tft::kBoardSlots); ++target) {
                const auto index = static_cast<std::size_t>(
                    source * static_cast<std::int32_t>(tft::kBoardSlots) + target
                );
                if (board_masks[0].board_move_target_masks[index] == 1) {
                    board_source = source;
                    next_target = target;
                    break;
                }
            }
            if (board_source >= 0) break;
        }
        require(board_source >= 0 && next_target >= 0,
                "ActionMaskEngine não encontrou movimento de tabuleiro válido.");
        actions[0].values = {4, 0, 0, 0, board_source, next_target};
        (void)step_with_pending_anvils_on_heap(engine, actions);

        metrics = engine.get_anti_loop_metrics();
        require(metrics[0].execution_attempts == 2,
                "Métrica de tentativas não acompanhou movimento no tabuleiro.");
        require(metrics[0].board_moves_executed == 1,
                "Movimento no tabuleiro não foi contabilizado.");

        actions[0].values = {4, 0, 0, 0, next_target, board_source};
        (void)step_with_pending_anvils_on_heap(engine, actions);
        metrics = engine.get_anti_loop_metrics();
        require(metrics[0].execution_attempts == 3,
                "Tentativa de movimento reverso não foi contabilizada.");
        require(metrics[0].execution_blocks == 1 && metrics[0].blocked_reverse == 1,
                "AntiLoop não bloqueou/contabilizou o movimento reverso.");

        // Mesmo quando todos enviam PASS, o treinamento aguarda 15 ações.
        const auto round_before_pass = engine.round();
        actions[0].values = {6, 0, 0, 0, 0, 0};
        const auto after_pass = step_with_pending_anvils_on_heap(engine, actions);
        require(
            engine.round() == round_before_pass,
            "PASS encerrou a rodada antes de completar 15 ações."
        );
        bool resolved_too_early = false;
        for (const auto& event : after_pass->events) {
            if (event == "ROUND_RESOLVED") {
                resolved_too_early = true;
                break;
            }
        }
        require(!resolved_too_early,
                "A engine resolveu a rodada antes da décima quinta ação.");

        // A agenda oficial tem abertura/PvE até 1-4; o primeiro PvP ocorre em 2-1.
        // Como só o jogador 0 possui unidade no tabuleiro, a primeira rodada PvP
        // deve conceder a ele uma vitória automática contra uma equipe vazia.
        auto combat_round = std::make_unique<tft::StepResult>(*after_pass);
        for (int wait = 0;
             wait < 80 && combat_round->players[0].wins == 0;
             ++wait) {
            for (auto& action : actions) {
                action.values = {6, 0, 0, 0, 0, 0};
            }
            combat_round = step_with_pending_anvils_on_heap(engine, actions);
        }
        require(
            combat_round->players[0].wins >= 1,
            "Equipe com unidades não recebeu vitória automática na primeira rodada PvP."
        );
        require(
            combat_round->players[0].opponent_id.has_value(),
            "Matchmaking não registrou o oponente do jogador 0."
        );
        const auto opponent_id = static_cast<std::size_t>(
            *combat_round->players[0].opponent_id
        );
        require(opponent_id < tft::kPlayersPerLobby && opponent_id != 0,
                "Matchmaking atribuiu um oponente inválido.");
        require(
            combat_round->players[opponent_id].losses >= 1,
            "A derrota automática não foi registrada no oponente."
        );
        require(
            combat_round->players[opponent_id].damage_taken >= 1.0f,
            "Dano ao jogador não incluiu os sobreviventes da vitória automática."
        );
        bool saw_auto_win = false;
        for (const auto& event : combat_round->events) {
            if (event.find("AUTO_WIN_EMPTY_BOARD") != std::string::npos) {
                saw_auto_win = true;
                break;
            }
        }
        require(saw_auto_win,
                "Faltou evento de diagnóstico para vitória automática.");
        bool saw_winner_zero_damage = false;
        bool saw_loser_positive_damage = false;
        for (const auto& event : combat_round->events) {
            constexpr const char* prefix = "COMBAT_OUTCOME_V1:";
            if (event.rfind(prefix, 0) != 0) continue;
            const auto outcome = nlohmann::json::parse(
                event.substr(std::char_traits<char>::length(prefix)));
            const auto player_id = outcome.value("player_id", -1);
            const auto event_opponent_id = outcome.value("opponent_id", -1);
            const auto incoming_damage = outcome.value("incoming_damage", -1.0);
            saw_winner_zero_damage = saw_winner_zero_damage ||
                (player_id == 0 &&
                 event_opponent_id == static_cast<std::int32_t>(opponent_id) &&
                 incoming_damage == 0.0);
            saw_loser_positive_damage = saw_loser_positive_damage ||
                (player_id == static_cast<std::int32_t>(opponent_id) &&
                 event_opponent_id == 0 && incoming_damage > 0.0);
        }
        require(saw_winner_zero_damage && saw_loser_positive_damage,
                "Outcomes de combate devem registrar ambos os jogadores, inclusive dano zero do vencedor.");

        // A partir daqui, as ações econômicas são testadas na preparação posterior
        // ao primeiro PvP, já com sua renda e bônus de vitória aplicados.
        const auto round_before_economic_actions = engine.round();

        // Validação integrada de REROLL: custo 2, nova oferta e rodada
        // continua aberta até todos os jogadores completarem 15 ações.
        const auto gold_before_reroll = engine.get_public_state().players[0].gold;
        require(gold_before_reroll >= 2,
                "Pré-condição econômica inesperada para testar reroll.");
        const auto masks_before_reroll = engine.get_action_masks();
        require(masks_before_reroll[0].type_mask[1] == 1,
                "REROLL deveria estar habilitado com ouro suficiente.");
        actions[0].values = {1, 0, 0, 0, 0, 0};
        const auto rerolled = step_with_pending_anvils_on_heap(engine, actions);
        require(rerolled->players[0].gold == gold_before_reroll - 2,
                "REROLL não descontou exatamente 2 de ouro.");
        const auto& reroll_reward_event = rerolled->action_outcome_events[0];
        require(reroll_reward_event.economic_reward_contract_id ==
                    "tft.ppo.economic-contextual" &&
                reroll_reward_event.economic_reward_contract_version == 1 &&
                reroll_reward_event.economic_reward_evidence_available,
                "REROLL deve publicar evidência econômica contextual versionada.");
        require(std::isfinite(reroll_reward_event.economic_reward) &&
                std::isfinite(reroll_reward_event.economic_interest_reward) &&
                std::isfinite(reroll_reward_event.economic_shop_opportunity_reward) &&
                std::abs(reroll_reward_event.economic_reward) <= 0.05,
                "Reward econômica do REROLL deve ser finita e bounded.");
        require(std::abs(rerolled->action_rewards[0] -
                    (reroll_reward_event.board_quality_shadow_reward +
                     reroll_reward_event.economic_reward)) <= 1e-6f,
                "Carrier PPO deve somar board quality e economia sem perder proveniência.");
        require(engine.round() == round_before_economic_actions,
                "REROLL encerrou a rodada sem PASS.");
        actions[0].values = {6, 0, 0, 0, 0, 0};
        auto next_round = step_with_pending_anvils_on_heap(engine, actions);
        for (int action = 2; action < 15; ++action) {
            next_round = step_with_pending_anvils_on_heap(engine, actions);
        }
        require(engine.round() == round_before_economic_actions + 1,
                "A rodada não avançou após 15 ações por jogador.");

        // Com renda da rodada e bônus de vitória, deve haver ouro suficiente
        // para comprar XP. O nível/XP são verificados no estado público.
        const auto gold_before_xp = next_round->players[0].gold;
        require(gold_before_xp >= 4,
                "Pré-condição econômica inesperada para testar compra de XP.");
        const auto masks_before_xp = engine.get_action_masks();
        require(masks_before_xp[0].type_mask[2] == 1,
                "BUY_XP deveria estar habilitado com ouro suficiente.");
        const auto level_before_xp = next_round->players[0].level;
        const auto xp_before_xp = next_round->players[0].xp;
        actions[0].values = {2, 0, 0, 0, 0, 0};
        const auto bought_xp = step_with_pending_anvils_on_heap(engine, actions);
        require(bought_xp->players[0].gold == gold_before_xp - 4,
                "BUY_XP não descontou exatamente 4 de ouro.");
        require(level_before_xp == 4 && xp_before_xp == 4,
                "Progressão de XP passivo divergiu antes da compra de XP.");
        require(bought_xp->players[0].level == 4 && bought_xp->players[0].xp == 8,
                "BUY_XP deveria adicionar exatamente 4 XP sem subir de nível neste estado.");
        const auto& xp_reward_event = bought_xp->action_outcome_events[0];
        require(xp_reward_event.economic_reward_evidence_available &&
                xp_reward_event.economic_reward_contract_id ==
                    "tft.ppo.economic-contextual",
                "BUY_XP deve publicar evidência econômica versionada.");
        if (xp_reward_event.economic_capacity_pressure == 0.0) {
            require(xp_reward_event.economic_xp_reward == 0.0,
                    "BUY_XP sem board cheio e reserva útil não pode ser premiado.");
        }
        require(std::abs(bought_xp->action_rewards[0] -
                    (xp_reward_event.board_quality_shadow_reward +
                     xp_reward_event.economic_reward)) <= 1e-6f,
                "BUY_XP econômico deve chegar ao carrier efetivo do PPO.");
        require(engine.round() == round_before_economic_actions + 1,
                "BUY_XP encerrou a rodada sem PASS.");

        // Reset de episódio limpa os históricos de movimentos, mas mantém
        // as métricas acumuladas para diagnóstico entre episódios.
        const auto metrics_before_reset = engine.get_anti_loop_metrics();
        (void)reset_on_heap(engine, 12345);
        const auto metrics_after_reset = engine.get_anti_loop_metrics();
        require(
            metrics_after_reset[0].execution_attempts ==
                metrics_before_reset[0].execution_attempts,
            "Reset apagou as métricas acumuladas do AntiLoop."
        );
        require(
            metrics_after_reset[0].execution_blocks ==
                metrics_before_reset[0].execution_blocks,
            "Reset apagou os bloqueios acumulados do AntiLoop."
        );

        // Native composition migration intentionally has no legacy lock producer.
        // A six-unit trait fixture must not fabricate an active-composition lock;
        // direction/composition authority is exposed by the native owner snapshot.
        tft::TFTEngine comp_engine(56789, json_path);
        std::map<std::string, std::vector<std::string>> champions_by_trait;
        for (const auto& champion : catalog.all()) {
            for (const auto& trait : champion.traits)
                champions_by_trait[trait].push_back(champion.api_name);
        }
        auto dominant = std::find_if(
            champions_by_trait.begin(), champions_by_trait.end(),
            [](const auto& entry) { return entry.second.size() >= 6; });
        require(dominant != champions_by_trait.end(),
                "Catalogo nao possui trait com seis campeoes para testar a projecao nativa.");
        for (std::size_t slot = 0; slot < 6; ++slot) {
            require(comp_engine.set_unit_for_testing(
                        0, false, static_cast<std::int32_t>(slot),
                        dominant->second[slot], 1),
                    "Nao foi possivel montar fixture de seis unidades.");
        }
        std::array<tft::PlayerAction, tft::kPlayersPerLobby> pass_actions{};
        for (auto& action : pass_actions) action.values = {6, 0, 0, 0, 0, 0};
        for (int completed_rounds = 0;
             completed_rounds < 14 && comp_engine.stage() < 3;
             ++completed_rounds) {
            for (int action = 0; action < 15; ++action)
                (void)step_with_pending_anvils_on_heap(comp_engine, pass_actions);
        }
        require(comp_engine.stage() >= 3,
                "Fixture nao alcancou stage 3 para validar a projecao nativa.");
        (void)step_with_pending_anvils_on_heap(comp_engine, pass_actions);
        (void)step_with_pending_anvils_on_heap(comp_engine, pass_actions);
        const auto native_composition_snapshot = audit_snapshot_on_heap(comp_engine);
        const auto native_composition_state =
            native_composition_snapshot->players[0].strategic_state;
        if (native_composition_state.active_composition_valid) {
            require(native_composition_state.active_composition_version > 0 &&
                        !native_composition_state.active_composition_id.empty(),
                    "Composicao ativa nativa nao possui identidade/versionamento.");
        }

        // PASS must be neutral when no reserve-safe native opportunity exists,
        // but should expose a small negative PPO signal when an affordable matching
        // copy can be purchased while retaining 50+ gold.
        {
            const auto target = std::find_if(
                catalog.all().begin(), catalog.all().end(),
                [](const auto& champion) {
                    return champion.api_name.find("Teemo") != std::string::npos ||
                        champion.name.find("Teemo") != std::string::npos ||
                        champion.character_name.find("Teemo") != std::string::npos;
                });
            require(target != catalog.all().end(),
                    "Catalogo precisa conter Teemo para testar oportunidade economica no PASS.");
            const auto run_hold_case = [&](std::int32_t gold, bool expect_missed_opportunity) {
                tft::TFTEngine hold_engine(13579 + gold, json_path);
                require(hold_engine.set_unit_for_testing(
                            0, false, 0, target->api_name, 1),
                        "Nao foi possivel montar a copia existente para testar PASS.");
                require(hold_engine.set_player_economy_for_testing(0, gold, 2, 0),
                        "Nao foi possivel configurar ouro para testar PASS.");
                require(hold_engine.set_shop_offer_for_testing(0, 0, target->api_name),
                        "Nao foi possivel publicar a copia correspondente na loja.");
                std::array<tft::PlayerAction, tft::kPlayersPerLobby> hold_actions{};
                for (auto& action : hold_actions)
                    action.values = {6, 0, 0, 0, 0, 0};
                const auto result = step_with_pending_anvils_on_heap(hold_engine, hold_actions);
                const auto& event = result->action_outcome_events[0];
                require(event.economic_reward_evidence_available &&
                            event.economic_reward_contract_id == "tft.ppo.economic-contextual",
                        "PASS deve publicar evidência econômica nativa versionada.");
                require(std::isfinite(event.economic_shop_opportunity_reward),
                        "PASS deve publicar componente de oportunidade finito.");
                if (expect_missed_opportunity) {
                    require(result->players[0].gold == gold,
                            "PASS nao pode alterar o ouro do jogador.");
                    require(event.economic_shop_opportunity_reward < 0.0 &&
                                event.economic_reward < 0.0,
                            "PASS deve penalizar levemente uma melhoria compravel preservando 50+ ouro.");
                    const auto repeated_pass =
                        step_with_pending_anvils_on_heap(hold_engine, hold_actions);
                    require(repeated_pass->action_outcome_events[0].economic_reward_evidence_available &&
                                repeated_pass->action_outcome_events[0].economic_shop_opportunity_reward == 0.0,
                            "PASS repetido na mesma rodada nao deve cobrar varias vezes pela mesma oportunidade.");
                } else {
                    require(event.economic_shop_opportunity_reward == 0.0 &&
                                event.economic_reward == 0.0,
                            "PASS deve continuar neutro quando comprar a copia quebraria a reserva de 50 ouro.");
                }
                require(std::abs(result->action_rewards[0] -
                            (event.board_quality_shadow_reward + event.economic_reward +
                             event.strategic_coherence_reward + event.opportunity_cost_reward +
                             event.acquisition_reward + event.item_assignment_reward +
                             event.action_efficiency_reward + event.unit_progression_reward)) <= 1e-6f,
                        "Sinal economico de PASS deve chegar ao reward efetivo do PPO.");
            };
            run_hold_case(70, true);
            run_hold_case(50, false);
        }

        // Replay buy/sell reversal cases under the composite reward contract.
        // Validate native board/economy decomposition while preserving physical
        // purchase/sale behavior; no shaping-only purchase history is introduced.
        const auto verify_economic_action_reward = [](const tft::StepResult& result,
                                                           const std::string& label) {
            const auto& event = result.action_outcome_events[0];
            require(event.economic_reward_contract_id == "tft.ppo.economic-contextual" &&
                    event.economic_reward_contract_version == 1 &&
                    event.economic_reward_evidence_available,
                    (label + " deve carregar evidência econômica versionada.").c_str());
            require(std::isfinite(event.economic_reward) &&
                    std::isfinite(event.economic_interest_reward) &&
                    std::isfinite(event.economic_xp_reward) &&
                    std::isfinite(event.economic_shop_opportunity_reward) &&
                    std::abs(event.economic_reward) <= 0.05,
                    (label + " deve ter reward econômica finita e bounded.").c_str());
            const double expected_interest = std::clamp(
                0.01 * static_cast<double>(
                    event.economic_interest_after - event.economic_interest_before),
                -0.025, 0.025);
            require(std::abs(event.economic_interest_reward - expected_interest) <= 1e-6,
                    (label + " deve refletir a variação exata dos juros.").c_str());
            require(std::abs(event.economic_reward -
                    (event.economic_interest_reward + event.economic_xp_reward +
                     event.economic_shop_opportunity_reward)) <= 1e-6,
                    (label + " deve preservar a decomposição econômica.").c_str());
            const double expected_action_reward =
                event.board_quality_shadow_reward +
                event.economic_reward +
                event.strategic_coherence_reward +
                event.opportunity_cost_reward +
                event.acquisition_reward +
                event.item_assignment_reward +
                event.action_efficiency_reward +
                event.unit_progression_reward;
            require(std::isfinite(expected_action_reward) &&
                    std::abs(result.action_rewards[0] - expected_action_reward) <= 1e-6f,
                    (label + " deve chegar ao carrier PPO com todos os componentes nativos, " 
                            "incluindo acquisition e opportunity cost.").c_str());
            require(event.opportunity_cost_contract_id == "tft.ppo.opportunity-cost-native" &&
                    event.opportunity_cost_contract_version == 1 &&
                    std::isfinite(event.opportunity_cost_reward),
                    (label + " deve preservar o contrato de opportunity cost.").c_str());
            require(event.acquisition_reward_contract_id == "tft.ppo.acquisition-native" &&
                    event.acquisition_reward_contract_version == 1 &&
                    std::isfinite(event.acquisition_reward) &&
                    std::isfinite(event.acquisition_reward_effective_value),
                    (label + " deve publicar o contrato nativo de acquisition.").c_str());
            require(event.unit_progression_contract_id == "tft.ppo.unit-progression-native" &&
                    event.unit_progression_contract_version == 1 &&
                    std::isfinite(event.unit_progression_reward) &&
                    std::isfinite(event.unit_progression_progress_delta),
                    (label + " deve publicar o contrato nativo de unit progression.").c_str());
        };

        for (const std::string target_name :
             {"Teemo", "Caitlyn", "Ezreal", "Akali"}) {
            tft::TFTEngine reversal_engine(24680, json_path);
            const auto target = std::find_if(
                catalog.all().begin(), catalog.all().end(),
                [&](const auto& champion) {
                    return champion.api_name.find(target_name) != std::string::npos ||
                        champion.name.find(target_name) != std::string::npos ||
                        champion.character_name.find(target_name) != std::string::npos;
                });
            require(target != catalog.all().end(),
                    ("Catalogo precisa conter " + target_name +
                     " para reproduzir o ciclo do Viewer.").c_str());

            const auto starter = std::find_if(
                catalog.all().begin(), catalog.all().end(),
                [&](const auto& champion) {
                    if (champion.internal_id == target->internal_id) return false;
                    return std::none_of(
                        champion.traits.begin(), champion.traits.end(),
                        [&](const auto& trait) {
                            return std::find(target->traits.begin(), target->traits.end(), trait)
                                != target->traits.end();
                        });
                });
            require(starter != catalog.all().end(),
                    "Catalogo nao possui unidade alternativa para fixture.");
            require(reversal_engine.set_unit_for_testing(0, false, 0, starter->api_name, 1),
                    "Nao foi possivel isolar a unidade inicial da compra de teste.");
            require(reversal_engine.set_player_economy_for_testing(0, 10, 2, 0),
                    "Nao foi possivel configurar ouro para o teste de compra/venda.");
            require(reversal_engine.set_shop_offer_for_testing(0, 0, target->api_name),
                    ("Nao foi possivel colocar " + target_name + " na loja de teste.").c_str());

            const auto before_buy = audit_snapshot_on_heap(reversal_engine);
            require_unique_active_uuid_ownership(*before_buy);
            std::array<tft::PlayerAction, tft::kPlayersPerLobby> reversal_actions{};
            for (auto& action : reversal_actions)
                action.values = {6, 0, 0, 0, 0, 0};
            reversal_actions[0].values = {0, 0, 0, 0, 0, 0};
            const auto buy_result = step_with_pending_anvils_on_heap(reversal_engine, reversal_actions);
            verify_economic_action_reward(*buy_result, "Compra");

            const auto after_buy = audit_snapshot_on_heap(reversal_engine);
            require_unique_active_uuid_ownership(*after_buy);
            std::int32_t purchased_slot = -1;
            for (std::size_t slot = 0; slot < after_buy->players[0].bench.size(); ++slot) {
                const auto& unit = after_buy->players[0].bench[slot];
                const bool existed_before = std::any_of(
                    before_buy->players[0].bench.begin(),
                    before_buy->players[0].bench.end(),
                    [&](const auto& old_unit) {
                        return old_unit.occupied && old_unit.uuid == unit.uuid;
                    });
                if (unit.occupied && unit.champion_id == target->api_name && !existed_before) {
                    purchased_slot = static_cast<std::int32_t>(slot);
                    break;
                }
            }
            require(purchased_slot >= 0,
                    ("Compra de " + target_name + " nao deixou a nova copia no banco.").c_str());
            reversal_actions[0].values = {5, 0, purchased_slot, 0, 0, 0};
            const auto sell_result = step_with_pending_anvils_on_heap(reversal_engine, reversal_actions);
            verify_economic_action_reward(
                *sell_result, "Venda imediata de " + target_name);
            const auto after_sell = audit_snapshot_on_heap(reversal_engine);
            require_unique_active_uuid_ownership(*after_sell);
            require(!after_sell->players[0].bench[static_cast<std::size_t>(purchased_slot)].occupied,
                    ("Venda de " + target_name + " nao removeu a unidade comprada.").c_str());
        }

        // Selling an isolated unit or one that protects a pair must preserve
        // its distinct native economic/board evidence and physical ownership.
        {
            const auto& candidate = catalog.all().front();
            tft::TFTEngine isolated_sale_engine(13579, json_path);
            tft::TFTEngine paired_sale_engine(13579, json_path);
            for (auto* fixture : {&isolated_sale_engine, &paired_sale_engine}) {
                require(fixture->set_player_economy_for_testing(0, 10, 2, 0),
                        "Nao foi possivel configurar ouro para teste de retencao de par.");
                require(fixture->set_unit_for_testing(0, false, 0, candidate.api_name, 1),
                        "Nao foi possivel criar unidade isolada para teste de venda.");
            }
            require(paired_sale_engine.set_unit_for_testing(
                        0, false, 1, candidate.api_name, 1),
                    "Nao foi possivel criar segunda copia para teste de venda.");
            std::array<tft::PlayerAction, tft::kPlayersPerLobby> isolated_actions{};
            std::array<tft::PlayerAction, tft::kPlayersPerLobby> paired_actions{};
            for (auto& action : isolated_actions) action.values = {6, 0, 0, 0, 0, 0};
            for (auto& action : paired_actions) action.values = {6, 0, 0, 0, 0, 0};
            isolated_actions[0].values = {5, 0, 0, 0, 0, 0};
            paired_actions[0].values = {5, 0, 0, 0, 0, 0};
            const auto isolated_sale = step_with_pending_anvils_on_heap(isolated_sale_engine, isolated_actions);
            const auto paired_sale = step_with_pending_anvils_on_heap(paired_sale_engine, paired_actions);
            verify_economic_action_reward(*isolated_sale, "Venda isolada");
            verify_economic_action_reward(*paired_sale, "Venda de unidade do par");
            const auto isolated_after = audit_snapshot_on_heap(isolated_sale_engine);
            const auto paired_after = audit_snapshot_on_heap(paired_sale_engine);
            require(!isolated_after->players[0].bench[0].occupied &&
                    !paired_after->players[0].bench[0].occupied &&
                    paired_after->players[0].bench[1].occupied,
                    "Venda deve remover apenas a unidade selecionada e preservar a outra copia do par.");
        }

        if (!item_catalog_path.empty()) {
            tft::TFTEngine item_action_engine(9876, json_path, item_catalog_path);
            const auto& item_target = catalog.all().front();
            require(item_action_engine.set_unit_for_testing(0, true, 0, item_target.api_name, 1),
                    "Nao foi possivel preparar alvo para acao de item.");
            require(item_action_engine.add_item_component_for_testing(0, "sword") &&
                    item_action_engine.add_item_component_for_testing(0, "bow"),
                    "Nao foi possivel carregar componentes de fixture.");
            require(item_action_engine.add_completed_item_for_testing(0, "guard_plate"),
                    "Nao foi possivel carregar item completo para testar observacao semantica.");
            std::array<tft::PlayerAction, tft::kPlayersPerLobby> semantic_item_actions{};
            for (auto& action : semantic_item_actions)
                action.values = {6, 0, 0, 0, 0, 0};
            const auto item_semantic_step = step_with_pending_anvils_on_heap(
                item_action_engine, semantic_item_actions);
            assert_semantic_projection_parity(item_semantic_step);
            const auto initial_item_audit = audit_snapshot_on_heap(item_action_engine);
            require(std::find(initial_item_audit->players[0].item_component_catalog.begin(),
                              initial_item_audit->players[0].item_component_catalog.end(), "sword") !=
                        initial_item_audit->players[0].item_component_catalog.end(),
                    "Snapshot nao expoe catalogo ordenado de componentes.");
            const auto& item_player = initial_item_audit->players[0];
            const auto sword_component = std::find(
                item_player.item_component_catalog.begin(),
                item_player.item_component_catalog.end(), "sword"
            );
            const auto bow_component = std::find(
                item_player.item_component_catalog.begin(),
                item_player.item_component_catalog.end(), "bow"
            );
            require(sword_component != item_player.item_component_catalog.end() &&
                    bow_component != item_player.item_component_catalog.end(),
                    "Snapshot nao expoe as identidades canonicas dos componentes.");
            const auto sword_index = static_cast<std::size_t>(
                std::distance(item_player.item_component_catalog.begin(), sword_component)
            );
            const auto bow_index = static_cast<std::size_t>(
                std::distance(item_player.item_component_catalog.begin(), bow_component)
            );
            require(item_player.item_component_features[sword_index] > 0.0f &&
                    item_player.item_component_features[bow_index] > 0.0f,
                    "Contagens de componentes nao chegaram ao bloco semantico nativo.");
            require(item_player.item_inventory_features[0][5] > 0.0f,
                    "Atributos do item completo na bag nao chegaram ao bloco semantico nativo.");
            require(std::any_of(
                        item_player.item_recipe_features.begin(),
                        item_player.item_recipe_features.end(),
                        [](const auto& recipe) {
                            return std::any_of(recipe.begin(), recipe.end(),
                                [](float value) { return value > 0.0f; });
                        }),
                    "Atributos dos resultados de receitas nao chegaram ao bloco semantico nativo.");
            require(item_player.board[0].occupied &&
                    item_player.board[0].max_health > 0.0,
                    "Perfil da unidade-alvo nao chegou ao snapshot semantico nativo.");
            require(item_player.item_inventory_target_fit[0][0] > 0.0f,
                    "Compatibilidade do item da bag com o alvo nao chegou ao snapshot semantico nativo.");
            require(item_player.item_recipe_target_fit[1][0] > 0.0f,
                    "Compatibilidade do item craftavel com o alvo nao chegou ao snapshot semantico nativo.");
            auto masks = item_action_engine.get_action_masks();
            require(masks[0].type_mask[8] == 1,
                    "CRAFT_AND_EQUIP deveria estar habilitada com receita e alvo validos.");
            std::array<tft::PlayerAction, tft::kPlayersPerLobby> item_actions{};
            for (auto& action : item_actions) action.values = {6, 0, 0, 0, 0, 0};
            item_actions[0].values = {8, 0, 1, 0, 0, 0};
            (void)step_with_pending_anvils_on_heap(item_action_engine, item_actions);
            auto item_audit = audit_snapshot_on_heap(item_action_engine);
            require(item_audit->players[0].board[0].item_ids.size() == 1 &&
                    item_audit->players[0].board[0].item_ids[0] == "damage_blade",
                    "CRAFT_AND_EQUIP nao integrou o item ao CombatUnit da instancia.");
            require(item_audit->players[0].last_item_action_kind == "craft_and_equip" &&
                    item_audit->players[0].last_item_id == "damage_blade" &&
                    item_audit->players[0].last_item_first_component == "sword" &&
                    item_audit->players[0].last_item_second_component == "bow" &&
                    item_audit->players[0].last_item_target_on_board &&
                    item_audit->players[0].last_item_target_slot == 0 &&
                    !item_audit->players[0].last_item_target_uuid.empty() &&
                    item_audit->players[0].last_item_fit > 0.0,
                    "Auditoria nao preservou receita, item, alvo e compatibilidade do craft.");

            masks = item_action_engine.get_action_masks();
            require(masks[0].type_mask[7] == 1,
                    "EQUIP_FROM_INVENTORY deveria estar habilitada com item e alvo validos.");
            item_actions[0].values = {7, 0, 0, 0, 0, 0};
            (void)step_with_pending_anvils_on_heap(item_action_engine, item_actions);
            item_audit = audit_snapshot_on_heap(item_action_engine);
            require(item_audit->players[0].board[0].item_ids.size() == 2,
                    "EQUIP_FROM_INVENTORY nao anexou o item ao estado de combate.");
            require(item_audit->players[0].last_item_action_kind == "equip_inventory_item" &&
                    item_audit->players[0].last_item_id == "guard_plate" &&
                    item_audit->players[0].last_item_target_on_board &&
                    item_audit->players[0].last_item_target_slot == 0 &&
                    item_audit->players[0].last_item_target_uuid ==
                        item_audit->players[0].board[0].uuid,
                    "Auditoria nao identificou item e alvo da equipagem normal.");

            // End-to-end: read the exact CombatTeam assembled by the same
            // conversion used by normal PvP resolution, then run CombatEngine.
            const auto equipped_team = item_action_engine.get_combat_team_for_testing(
                0, tft::UnitTeam::PLAYER_A);
            require(equipped_team.units.size() == 1 &&
                    equipped_team.units[0].items.size() == 2,
                    "Itens do ItemEngine nao chegaram ao CombatTeam normal.");
            require(equipped_team.units[0].items[0].attack_damage == 10.0f &&
                    equipped_team.units[0].items[1].health == 150.0f,
                    "Adaptador de catalogo perdeu atributos ao criar CombatItem.");
            auto baseline_team = equipped_team;
            baseline_team.units[0].items.clear();
            tft::CombatTeam dummy_team{};
            dummy_team.team = tft::UnitTeam::PLAYER_B;
            dummy_team.player_id = 1;
            dummy_team.player_hp = 100.0f;
            tft::CombatUnit dummy{};
            dummy.id = 100;
            dummy.api_name = "combat_test_dummy";
            dummy.name = "Combat Test Dummy";
            dummy.team = tft::UnitTeam::PLAYER_B;
            dummy.position = {0, 1};
            dummy.hp = dummy.max_hp = 10000.0f;
            dummy.attack_damage = 0.1f;
            dummy.attack_speed = 0.1f;
            dummy.attack_range = 1.0f;
            dummy_team.units.push_back(dummy);

            tft::CombatInput baseline_input{};
            baseline_input.context = tft::CombatContext::PVP;
            baseline_input.seed = 4242;
            baseline_input.config.seed = 4242;
            baseline_input.config.deterministic = true;
            baseline_input.config.max_duration = 0.1f;
            baseline_input.config.record_damage = true;
            baseline_input.player_a = baseline_team;
            baseline_input.player_b = dummy_team;
            auto equipped_input = baseline_input;
            equipped_input.player_a = equipped_team;

            tft::CombatEngine combat_engine;
            const auto baseline_combat = combat_engine.simulate(baseline_input);
            const auto equipped_combat = combat_engine.simulate(equipped_input);
            require(baseline_combat.success && equipped_combat.success &&
                    !baseline_combat.damage_events.empty() &&
                    !equipped_combat.damage_events.empty(),
                    "Combate normal nao gerou ataques para comparar itens.");
            require(std::abs(equipped_combat.damage_events.front().raw_damage -
                             baseline_combat.damage_events.front().raw_damage - 10.0f) < 0.001f,
                    "Dano de ataque nao refletiu o AD do item craftado/equipado.");
            require(std::abs(equipped_combat.units.front().initial_hp -
                             baseline_combat.units.front().initial_hp - 150.0f) < 0.001f,
                    "Vida adicional do item equipado nao chegou aos atributos de combate.");
        }

        if (!anvil_catalog_path.empty()) {
            tft::TFTEngine loot_engine(246801, json_path, anvil_catalog_path);
            // Isolate PvE loot scheduling from combat survival.
            for (std::int32_t player = 0;
                 player < static_cast<std::int32_t>(tft::kPlayersPerLobby); ++player) {
                require(loot_engine.set_player_hp_for_testing(player, 10000.0f),
                        "Nao foi possivel preparar HP alto para teste de loot.");
            }
            std::array<tft::PlayerAction, tft::kPlayersPerLobby> pass_actions{};
            for (auto& action : pass_actions) action.values = {6, 0, 0, 0, 0, 0};
            const auto finish_round = [&]() {
                auto result = std::make_unique<tft::StepResult>();
                // PvE loot is emitted on the step that advances the round.
                // Preserve events from every action: the final action in the
                // round usually has no reward event and must not overwrite it.
                for (int action = 0; action < 15; ++action) {
                    auto step = step_with_pending_anvils_on_heap(loot_engine, pass_actions);
                    result->events.insert(result->events.end(),
                                          step->events.begin(), step->events.end());
                    result->observations = std::move(step->observations);
                    result->rewards = std::move(step->rewards);
                    result->dones = std::move(step->dones);
                }
                return result;
            };
            const auto contains_event = [](const tft::StepResult& result,
                                           const std::string& prefix) {
                return std::any_of(result.events.begin(), result.events.end(),
                    [&](const std::string& event) { return event.rfind(prefix, 0) == 0; });
            };
            const auto require_no_pending_choice = [&]() {
                const auto masks = loot_engine.get_action_masks();
                const auto snapshot = loot_engine.get_audit_snapshot();
                for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
                    require(!snapshot.players[player].pending_anvil,
                            "Drop direto abriu uma escolha obrigatoria de bigorna.");
                    require(masks[player].type_mask[6] == 1,
                            "Drop direto bloqueou PASS como se houvesse bigorna pendente.");
                }
            };

            auto round_result = std::make_unique<tft::StepResult>();
            const auto advance_until = [&](std::uint32_t target_round) {
                std::vector<std::string> accumulated_events;
                while (loot_engine.round() < target_round) {
                    auto step = finish_round();
                    accumulated_events.insert(accumulated_events.end(),
                                               step->events.begin(), step->events.end());
                }
                round_result->events = std::move(accumulated_events);
            };

            advance_until(11);
            require(contains_event(*round_result, "COMPONENT_LOOT_GRANTED:"),
                    "O loot normal de 2-7 nao concedeu componente diretamente.");
            require_no_pending_choice();

            advance_until(25);
            require(contains_event(*round_result, "COMPONENT_LOOT_GRANTED:"),
                    "A rodada 4-7 nao concedeu componentes diretamente.");
            require_no_pending_choice();

            advance_until(32);
            require(contains_event(*round_result, "COMPLETED_ITEM_GRANTED:"),
                    "A rodada 5-7 nao concedeu item completo diretamente.");
            require_no_pending_choice();

            advance_until(39);
            require(contains_event(*round_result, "COMPLETED_ITEM_GRANTED:"),
                    "A rodada 6-7 nao concedeu item completo diretamente.");
            require_no_pending_choice();
        }

        // Prove that the real TFTEngine per-player snapshot producer invokes
        // the unified strategic runtime and writes the session sidecar.
#ifdef _WIN32
        _putenv_s("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "1");
#else
        setenv("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "1", 1);
#endif
        const auto strategic_audit_path =
            std::filesystem::temp_directory_path() / "tft_strategic_direction_pivot_runtime_test.jsonl";
        std::error_code strategic_remove_error;
        std::filesystem::remove(strategic_audit_path, strategic_remove_error);
        tft::TFTEngine strategic_runtime_engine(20261112, json_path);
        (void)reset_on_heap(strategic_runtime_engine, 20261112);
        strategic_runtime_engine.set_strategic_direction_pivot_audit_path(
            strategic_audit_path.string());
        const auto strategic_fixture = std::find_if(
            catalog.all().begin(), catalog.all().end(),
            [](const auto& champion) { return !champion.traits.empty(); });
        require(strategic_fixture != catalog.all().end(),
                "Catalogo nao possui unidade com trait para auditoria estrategica.");
        require(strategic_runtime_engine.set_unit_for_testing(
                    0, true, 0, strategic_fixture->api_name, 1),
                "Nao foi possivel acionar o produtor real de snapshot estrategico.");
        require(strategic_runtime_engine.set_unit_for_testing(
                    0, false, 0, strategic_fixture->api_name, 1),
                "Nao foi possivel gerar uma segunda atualizacao do snapshot estrategico.");
        require(strategic_runtime_engine.set_unit_for_testing(
                    1, true, 0, strategic_fixture->api_name, 1),
                "Nao foi possivel gerar snapshot estrategico para o segundo jogador.");
        const auto strategic_audit_records =
            strategic_runtime_engine.get_strategic_direction_pivot_audit_records();
        require(strategic_audit_records.size() == 3,
                "Runtime estrategico nao reteve os tres registros no buffer SQLite.");
        require(strategic_audit_records[0].find("\"phase\"") != std::string::npos &&
                    strategic_audit_records[0].find("\"state_ownership\":\"native_canonical\"") != std::string::npos &&
                    strategic_audit_records[0].find("\"action_execution_enabled\":false") != std::string::npos &&
                    strategic_audit_records[0].find("\"player_id\":0") != std::string::npos,
                "Registro nao identifica o ownership nativo canonico e a ausencia de execucao de acoes.");
        require(strategic_audit_records[1].find("\"sequence\":2") != std::string::npos,
                "Atualizacao sucessiva do produtor real nao gerou o segundo evento da sequencia.");
        require(strategic_audit_records[2].find("\"player_id\":1") != std::string::npos &&
                    strategic_audit_records[2].find("\"sequence\":1") != std::string::npos,
                "Sequencia do segundo jogador nao foi isolada no produtor real.");
        require(!std::filesystem::exists(strategic_audit_path),
                "O recorder nativo ainda criou um sidecar JSONL.");
        require(strategic_audit_records[0].find("\"phase\"") != std::string::npos,
                "O primeiro snapshot estrategico nao foi preservado no buffer.");

        // Reset starts a fresh match/session sequence without carrying the
        // previous player's machine or recorder state forward.
        (void)reset_on_heap(strategic_runtime_engine, 20261113);
        require(strategic_runtime_engine.set_unit_for_testing(
                    0, true, 0, strategic_fixture->api_name, 1),
                "Nao foi possivel iniciar a sessao estrategica seguinte.");
        const auto next_session_records =
            strategic_runtime_engine.get_strategic_direction_pivot_audit_records();
        require(next_session_records.size() == 1 &&
                    next_session_records.front().find("\"sequence\":1") != std::string::npos,
                "Reset de partida nao reiniciou a sequencia do buffer SQLite.");
        require(!std::filesystem::exists(strategic_audit_path),
                "Reset recriou um sidecar JSONL.");


        // The native direction owner must refresh even when the optional
        // Composition Intelligence/Viewer pipeline is disabled and no SQLite
        // capture sink is configured.
#ifdef _WIN32
        _putenv_s("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "0");
#else
        setenv("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "0", 1);
#endif
        const auto native_carry_fixture = std::find_if(
            catalog.all().begin(), catalog.all().end(),
            [](const auto& champion) {
                return champion.combat_profile.is_carry && !champion.traits.empty();
            });
        require(native_carry_fixture != catalog.all().end(),
                "Catalogo nao possui carry nativo para o teste sem CI.");
        const auto native_frontline_fixture = std::find_if(
            catalog.all().begin(), catalog.all().end(),
            [&](const auto& champion) {
                if (&champion == &*native_carry_fixture ||
                    !(champion.combat_profile.frontline || champion.combat_profile.is_tank))
                    return false;
                return std::any_of(champion.traits.begin(), champion.traits.end(),
                    [&](const auto& trait) {
                        return std::find(native_carry_fixture->traits.begin(),
                            native_carry_fixture->traits.end(), trait) !=
                            native_carry_fixture->traits.end();
                    });
            });
        require(native_frontline_fixture != catalog.all().end(),
                "Catalogo nao possui frontline com trait compartilhado para o teste sem CI.");

        tft::TFTEngine native_only_engine(20261114, json_path);
        (void)reset_on_heap(native_only_engine, 20261114);
        require(native_only_engine.set_player_economy_for_testing(0, 100, 10, 0),
                "Nao foi possivel ampliar o tabuleiro para o teste do runtime nativo.");
        require(native_only_engine.set_unit_for_testing(
                    0, true, 0, native_carry_fixture->api_name, 1),
                "Nao foi possivel preparar carry do runtime nativo sem CI.");
        require(native_only_engine.set_unit_for_testing(
                    0, false, 1, native_frontline_fixture->api_name, 1),
                "Nao foi possivel preparar frontline do runtime nativo sem CI.");
        const auto native_only_snapshot = audit_snapshot_on_heap(native_only_engine);
        require(native_only_snapshot->players[0].strategic_state.direction_valid,
                "Runtime nativo nao selecionou direcao com Composition Intelligence desligada.");
        require(native_only_snapshot->players[0].strategic_state.active_composition_valid,
                "Runtime nativo nao publicou composicao com Composition Intelligence desligada.");

        require(native_only_engine.set_unit_for_testing(
                    1, true, 0, native_carry_fixture->api_name, 1) &&
                native_only_engine.set_unit_for_testing(
                    1, false, 1, native_frontline_fixture->api_name, 1),
                "Nao foi possivel inicializar o runtime nativo do segundo jogador.");
        const auto two_player_native_snapshot = audit_snapshot_on_heap(native_only_engine);
        require(two_player_native_snapshot->players[0].strategic_state.active_composition_version == 1 &&
                    two_player_native_snapshot->players[1].strategic_state.active_composition_version == 1,
                "Managers nativos nao mantiveram versoes isoladas por jogador.");

        require(native_only_engine.set_unit_for_testing(
                    0, false, 2, native_carry_fixture->api_name, 1),
                "Nao foi possivel atualizar evidencias durante a manutencao nativa.");
        const auto maintained_native_snapshot = audit_snapshot_on_heap(native_only_engine);
        require(maintained_native_snapshot->players[0].strategic_state.active_composition_version == 1,
                "A manutencao nativa substituiu indevidamente a composicao ativa.");

        (void)reset_on_heap(native_only_engine, 20261115);
        const auto reset_native_snapshot = audit_snapshot_on_heap(native_only_engine);
        require(!reset_native_snapshot->players[0].strategic_state.active_composition_valid &&
                    !reset_native_snapshot->players[0].strategic_state.direction_valid &&
                    !reset_native_snapshot->players[1].strategic_state.active_composition_valid &&
                    !reset_native_snapshot->players[1].strategic_state.direction_valid,
                "Reset nao limpou o estado nativo isolado dos jogadores.");

        require(native_only_engine.set_unit_for_testing(
                    0, true, 0, native_carry_fixture->api_name, 1) &&
                native_only_engine.set_unit_for_testing(
                    0, false, 1, native_frontline_fixture->api_name, 1),
                "Nao foi possivel reinicializar o runtime apos reset.");
        const auto reinitialized_native_snapshot = audit_snapshot_on_heap(native_only_engine);
        require(reinitialized_native_snapshot->players[0].strategic_state.active_composition_valid &&
                    reinitialized_native_snapshot->players[0].strategic_state.active_composition_version == 1 &&
                    !reinitialized_native_snapshot->players[1].strategic_state.active_composition_valid,
                "Runtime nativo nao reinicializou com versao e isolamento corretos apos reset.");

        // Exercise a real engine-produced pivot without Composition Intelligence
        // or an audit sidecar. Keep each trait group within the generator's
        // eight-unit initial target so discovery references fit the candidate.
        tft::TFTEngine native_pivot_engine(20261116, json_path);
        (void)reset_on_heap(native_pivot_engine, 20261116);
        const auto native_pivot_initial_snapshot = audit_snapshot_on_heap(native_pivot_engine);
        const auto initial_pivot_shop = native_pivot_initial_snapshot->players[0].shop;
        std::map<std::string, std::vector<const tft::ChampionDefinition*>> trait_groups;
        for (const auto& definition : catalog.all()) {
            for (const auto& trait : definition.traits)
                if (!trait.empty()) trait_groups[trait].push_back(&definition);
        }
        std::vector<const tft::ChampionDefinition*> pivot_fixture_units;
        bool found_pivot_trait_pair = false;
        for (auto first = trait_groups.begin();
             first != trait_groups.end() && !found_pivot_trait_pair; ++first) {
            if (first->second.size() < 2 || first->second.size() > 8 ||
                std::none_of(first->second.begin(), first->second.end(),
                    [](const auto* unit) { return unit->combat_profile.is_carry; }) ||
                std::none_of(first->second.begin(), first->second.end(),
                    [](const auto* unit) {
                        return unit->combat_profile.frontline ||
                            unit->combat_profile.is_tank;
                    })) {
                continue;
            }
            for (auto second = std::next(first); second != trait_groups.end(); ++second) {
                if (second->second.size() < 2 || second->second.size() > 8 ||
                    std::none_of(second->second.begin(), second->second.end(),
                        [](const auto* unit) { return unit->combat_profile.is_carry; }) ||
                    std::none_of(second->second.begin(), second->second.end(),
                        [](const auto* unit) {
                            return unit->combat_profile.frontline ||
                                unit->combat_profile.is_tank;
                        })) {
                    continue;
                }
                std::unordered_set<std::int32_t> ids;
                for (const auto* unit : first->second) ids.insert(unit->internal_id);
                for (const auto* unit : second->second) ids.insert(unit->internal_id);
                if (ids.size() > tft::kBoardSlots + tft::kBenchSlots) continue;
                std::map<std::string, std::int32_t> fixture_trait_counts;
                for (const auto id : ids) {
                    const auto* definition = catalog.find_by_id(id);
                    if (!definition) continue;
                    for (const auto& trait : definition->traits)
                        if (!trait.empty()) ++fixture_trait_counts[trait];
                }
                // Native candidate discovery counts both owned units and the
                // live shop. Include those same offers when selecting directions
                // so the fixture mirrors the generator's top-eight ordering.
                for (const auto& offer : initial_pivot_shop)
                    for (const auto& trait : offer.trait_names)
                        if (!trait.empty()) ++fixture_trait_counts[trait];
                std::vector<std::pair<std::string, std::int32_t>> ranked_fixture_traits(
                    fixture_trait_counts.begin(), fixture_trait_counts.end());
                std::stable_sort(ranked_fixture_traits.begin(), ranked_fixture_traits.end(),
                    [](const auto& lhs, const auto& rhs) {
                        if (lhs.second != rhs.second) return lhs.second > rhs.second;
                        return lhs.first < rhs.first;
                    });
                const auto is_generated_direction = [&](const std::string& trait) {
                    const auto limit = std::min<std::size_t>(8, ranked_fixture_traits.size());
                    for (std::size_t rank = 0; rank < limit; ++rank)
                        if (ranked_fixture_traits[rank].first == trait) return true;
                    return false;
                };
                if (!is_generated_direction(first->first) ||
                    !is_generated_direction(second->first)) continue;
                for (const auto id : ids) {
                    const auto* definition = catalog.find_by_id(id);
                    if (definition) pivot_fixture_units.push_back(definition);
                }
                found_pivot_trait_pair = true;
                break;
            }
        }
        require(found_pivot_trait_pair && !pivot_fixture_units.empty(),
                "Catalogo nao possui dois grupos compactos com carry e frontline para pivot nativo.");

        require(native_pivot_engine.set_player_economy_for_testing(0, 100, 10, 0),
                "Nao foi possivel preparar economia do teste de pivot nativo.");
        for (std::size_t index = 0; index < pivot_fixture_units.size(); ++index) {
            const auto* definition = pivot_fixture_units[index];
            const auto star = definition->combat_profile.is_carry ? 2 : 1;
            const bool on_board = index < tft::kBoardSlots;
            const auto slot = static_cast<std::int32_t>(
                on_board ? index : index - tft::kBoardSlots);
            require(native_pivot_engine.set_unit_for_testing(
                        0, on_board, slot, definition->api_name, star),
                    "Nao foi possivel preparar unidade fisica para pivot nativo.");
        }
        // The refresh that first publishes the active composition cannot also
        // build a pivot proposal from that source: pivot generation runs before
        // the state-machine refresh. Trigger one subsequent native refresh with
        // the same physical unit so the producer observes the newly active source.
        const auto* pivot_refresh_unit = pivot_fixture_units.front();
        const auto pivot_refresh_star =
            pivot_refresh_unit->combat_profile.is_carry ? 2 : 1;
        require(native_pivot_engine.set_unit_for_testing(
                    0, true, 0, pivot_refresh_unit->api_name, pivot_refresh_star),
                "Nao foi possivel executar a segunda avaliacao nativa do pivot.");
        auto native_pivot_snapshot = audit_snapshot_on_heap(native_pivot_engine);
        require(native_pivot_snapshot->players[0].strategic_state.direction_valid &&
                    native_pivot_snapshot->players[0].strategic_state.active_composition_valid,
                "Fixture nativo nao inicializou direcao e composicao antes do pivot.");
        const auto& native_pivot_state =
            native_pivot_snapshot->players[0].strategic_state;
        const bool native_pivot_pending =
            native_pivot_state.pivot_candidate_valid &&
            !native_pivot_state.pivot_candidate_identity.empty() &&
            !native_pivot_state.pivot_target_composition_identity.empty();
        const bool native_pivot_committed =
            native_pivot_state.pivot_generation_diagnostic_for_diagnostics.find(
                ";pivot_committed_atomically") != std::string::npos;
        require(native_pivot_pending || native_pivot_committed,
                "Engine nao publicou nem confirmou atomicamente o pivot nativo. "
                "refresh_failed=" + std::to_string(native_pivot_state.strategic_refresh_failed) +
                " refresh_reason=" + native_pivot_state.strategic_refresh_failure_reason +
                " direction=" + native_pivot_state.direction_identity +
                " direction_value=" + native_pivot_state.direction_value_for_diagnostics +
                " pivot_generation=" + native_pivot_state.pivot_generation_diagnostic_for_diagnostics +
                " active_composition=" + native_pivot_state.active_composition_id +
                " active_version=" + std::to_string(native_pivot_state.active_composition_version) +
                " pivot_identity=" + native_pivot_state.pivot_candidate_identity +
                " pivot_target=" + native_pivot_state.pivot_target_composition_identity);
        const auto source_version_marker =
            native_pivot_state.pivot_generation_diagnostic_for_diagnostics.find(
                ";source_version=");
        require(source_version_marker != std::string::npos,
                "Diagnostico do pivot nativo nao preservou a versao da composicao de origem: " +
                    native_pivot_state.pivot_generation_diagnostic_for_diagnostics);
        const auto source_version_start =
            source_version_marker + std::string(";source_version=").size();
        const auto source_version_end =
            native_pivot_state.pivot_generation_diagnostic_for_diagnostics.find(
                ';', source_version_start);
        const auto source_version_text =
            native_pivot_state.pivot_generation_diagnostic_for_diagnostics.substr(
                source_version_start,
                source_version_end == std::string::npos
                    ? std::string::npos : source_version_end - source_version_start);
        const auto pivot_source_version = static_cast<std::uint64_t>(
            std::stoull(source_version_text));
        const auto expected_active_version = native_pivot_committed
            ? pivot_source_version + 1
            : pivot_source_version;
        require(pivot_source_version > 0 &&
                    native_pivot_state.active_composition_version == expected_active_version,
                "Proposta de pivot nativa perdeu a identidade/versionamento da origem: source_version=" +
                    std::to_string(pivot_source_version) +
                    " active_version=" +
                    std::to_string(native_pivot_state.active_composition_version) +
                    " committed=" + std::to_string(native_pivot_committed));

#ifdef _WIN32
        _putenv_s("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "1");
#else
        setenv("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "1", 1);
#endif

        std::cout << "TFTEngine + loja/economia/ActionMask/AntiLoop/CompLock: OK\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "TFTEngine + UnitPool: FALHOU: "
                  << e.what() << '\n';
        return 1;
    }
}