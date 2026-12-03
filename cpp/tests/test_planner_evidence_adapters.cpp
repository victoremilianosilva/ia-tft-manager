#include "composition_intelligence/PlannerEvidenceAdapters.hpp"
#include "composition_intelligence/CompositionEvaluation.hpp"
#include <cassert>
#include <cmath>
#include <iostream>
#include <unordered_map>
#include <limits>
using namespace tft::composition_intelligence;

void economy_test(){
 tft::strategy::StrategicSharedContext c;c.player_id=4;c.round=12;c.gold=38;c.level=7;c.xp=4;c.xp_to_next=8;
 c.interest_if_resolved_now=3;c.projected_next_round_income=8;c.win_streak=2;c.alive=true;
 c.evidence.gold=true;c.evidence.level=true;c.evidence.xp=true;c.evidence.xp_to_next=true;
 c.evidence.interest_if_resolved_now=true;c.evidence.streaks=true;
 tft::strategy::EconomicControlDecision d;d.shadow_only=true;d.posture=tft::strategy::EconomicPosture::InvestExperience;
 d.reason=tft::strategy::StrategicReason::ProgressionTiming;d.survival_pressure=.2;d.board_pressure=.4;
 d.economy_pressure=.7;d.confidence=.8;
 auto e=PlannerEvidenceAdapters::economic(c,d,12,4);
 assert(e.metadata.available&&e.metadata.quality==EvidenceQuality::Valid&&e.gold==38&&e.xp_to_next==8);
 assert(e.posture==tft::strategy::EconomicPosture::InvestExperience);
 assert(e.gold_available&&e.level_available&&e.xp_available&&e.xp_to_next_available);
 assert(e.interest_available&&!e.projected_income_available);
 assert(e.win_streak_available);

 c.evidence.projected_next_round_income=true;
 const auto projected=PlannerEvidenceAdapters::economic(c,d,12,4);
 assert(projected.projected_income_available);
 assert(projected.projected_next_round_income==8);
 assert(projected.projected_income_source=="EconomyEngine::get_base_round_gold:base_only");
 assert(projected.projected_income_horizon_rounds==1);
 assert(projected.projected_income_uncertainty==0.0);
 assert(!e.projected_income_available&&!e.incoming_damage_available&&
  !e.elimination_risk_available&&!e.progression_available);

 c.sequence=19;
 c.estimated_incoming_damage=12.5;
 c.elimination_risk=0.25;
 c.incoming_damage_source="observed_hp+approved_replay_calibration.v1";
 c.elimination_risk_source=c.incoming_damage_source;
 c.combat_evidence_horizon_rounds=1;
 c.combat_evidence_sequence=19;
 c.combat_evidence_uncertainty=0.15;
 c.combat_calibration_protocol_id="combat-calibration.v1";
 c.combat_calibration_report_sha256=std::string(64,'a');
 c.combat_dataset_version="combat-dataset.v2";
 c.combat_replay_artifact_ids={"replay-a","replay-b"};
 c.evidence.estimated_incoming_damage=true;
 c.evidence.elimination_risk=true;
 const auto combat=PlannerEvidenceAdapters::economic(c,d,12,4);
 assert(combat.metadata.available&&combat.incoming_damage_available&&
  combat.elimination_risk_available);
 assert(combat.incoming_damage==12.5&&combat.elimination_risk==0.25);
 assert(combat.combat_horizon_rounds==1&&combat.combat_evidence_sequence==19);
 assert(combat.combat_calibration_report_sha256==std::string(64,'a'));
 auto missing_combat_provenance=c;
 missing_combat_provenance.combat_calibration_report_sha256.clear();
 const auto rejected_combat=PlannerEvidenceAdapters::economic(
  missing_combat_provenance,d,12,4);
 assert(!rejected_combat.metadata.available&&
  rejected_combat.metadata.quality==EvidenceQuality::Invalid);
 assert(rejected_combat.metadata.reason==
  "combat_evidence_provenance_horizon_or_sequence_invalid");

 auto stale=PlannerEvidenceAdapters::economic(c,d,13,4);
 assert(!stale.metadata.available&&stale.metadata.quality==EvidenceQuality::Stale);
 d.shadow_only=false;assert(!PlannerEvidenceAdapters::economic(c,d,12,4).metadata.available);
 auto wrong_player=PlannerEvidenceAdapters::economic(c,d,12,5);
 assert(!wrong_player.metadata.available&&wrong_player.metadata.quality==EvidenceQuality::Invalid);
}
void contradictory_economic_sources_are_rejected() {
 tft::strategy::StrategicSharedContext c;
 c.player_id=4;c.round=12;c.gold=38;c.interest_if_resolved_now=4;c.alive=true;
 c.evidence.gold=true;c.evidence.interest_if_resolved_now=true;
 tft::strategy::EconomicControlDecision d;d.shadow_only=true;
 const auto result=PlannerEvidenceAdapters::economic(c,d,12,4);
 assert(!result.metadata.available);
 assert(result.metadata.quality==EvidenceQuality::Invalid);
 assert(result.metadata.reason=="interest_gold_inconsistency");
 assert(!result.interest_available);

 c.interest_if_resolved_now=3;
 d.evidence_invalid={"elimination_risk"};
 const auto rejected=PlannerEvidenceAdapters::economic(c,d,12,4);
 assert(!rejected.metadata.available);
 assert(rejected.metadata.reason=="economic_controller_rejected_contradictory_evidence");
 assert(rejected.evidence_invalid.size()==1);
}

void board_test(){
 tft::strategy::BoardEvaluationResult r;r.unit_count=6;r.frontline_count=2;r.carry_count=2;
 r.positional_score=.8;r.structural_score=.7;r.synergy_score=.6;r.total_score=.72;
 r.strategic_fit_score=.4;r.exposed_carry_count=1;
 auto e=PlannerEvidenceAdapters::board(r,12,12);
 assert(e.metadata.available&&e.frontline_count==2&&e.exposed_carry_count==1);
 assert(std::abs(e.total_score-.72)<1e-9);
 r.unit_count=0;auto missing=PlannerEvidenceAdapters::board(r,12,12);
 assert(!missing.metadata.available&&missing.metadata.quality==EvidenceQuality::Missing);
}
void item_test(){
 tft::items::ItemDefinition sword;sword.id="test_sword";sword.name="Test Sword";
 sword.attack_damage=20;sword.carry_weight=1.0;sword.unit_equipable=true;
 tft::items::ItemEngine engine({sword},{"bf"});tft::items::ItemPlayerState state;
 state.inventory={"test_sword"};state.equipped_by_unit_uuid["unit-1"]={"test_sword"};
 tft::items::UnitProfile profile;profile.uuid="unit-1";profile.role=1;profile.backline=true;profile.attack_damage=100;
 const std::vector<ItemUnitBinding> bindings{{42,profile,
  "derived:UnitCombatClassifier(ChampionDefinition+observed_stats+ability+items)",
  "derived:ActiveCompositionManager.core_unit_catalog_traits","comp-A",5}};
 auto e=PlannerEvidenceAdapters::item(engine,state,bindings,12,12);
 assert(e.metadata.available&&e.units.size()==1&&e.units[0].has_equipped_items&&e.units[0].has_inventory_candidate);
 assert(e.units[0].role_source.find("UnitCombatClassifier")!=std::string::npos);
 assert(e.units[0].composition_source.find("ActiveCompositionManager")!=std::string::npos);
 assert(e.units[0].composition_id=="comp-A"&&e.units[0].composition_version==5);
 assert(e.units[0].composition_fit==profile.composition_fit);
 assert(e.units[0].preferred_traits==profile.preferred_traits);
 assert(e.units[0].best_inventory_item_id=="test_sword"&&e.inventory_count==1&&state.inventory.size()==1);
 auto stale=PlannerEvidenceAdapters::item(engine,state,bindings,11,12);
 assert(!stale.metadata.available&&stale.metadata.quality==EvidenceQuality::Stale);
}
void identity_and_source_freshness_are_enforced() {
 PlannerEvidenceSnapshot snapshot;
 snapshot.match_id=77;snapshot.player_id=2;snapshot.composition_id="comp-A";
 snapshot.composition_version=5;snapshot.round=16;
 const auto set_valid=[&](EvidenceSourceMetadata& m,const std::string& source) {
  m.source=source;m.source_round=16;m.expected_round=16;
  m.quality=EvidenceQuality::Valid;m.available=true;
 };
 set_valid(snapshot.economy.metadata,"EconomicController");
 set_valid(snapshot.board.metadata,"BoardEvaluation");
 set_valid(snapshot.items.metadata,"ItemEngine");
 assert(PlannerEvidenceAdapters::snapshot_identity_matches(snapshot,77,2,"comp-A",5,16));
 assert(PlannerEvidenceAdapters::source_matches(snapshot.economy.metadata,16));
 assert(!PlannerEvidenceAdapters::snapshot_identity_matches(snapshot,77,1,"comp-A",5,16));
 assert(!PlannerEvidenceAdapters::snapshot_identity_matches(snapshot,77,2,"comp-A",6,16));
 assert(!PlannerEvidenceAdapters::source_matches(snapshot.board.metadata,17));
 snapshot.items.metadata.quality=EvidenceQuality::Partial;
 assert(!PlannerEvidenceAdapters::source_matches(snapshot.items.metadata,16));
}
void invalid_source_values_are_not_silently_zeroed(){
 tft::strategy::StrategicSharedContext c;c.player_id=4;c.round=3;c.alive=true;
 tft::strategy::EconomicControlDecision d;d.shadow_only=true;
 auto mismatch=PlannerEvidenceAdapters::economic(c,d,3,2);
 assert(!mismatch.metadata.available&&mismatch.metadata.quality==EvidenceQuality::Invalid);
 tft::strategy::BoardEvaluationResult b;b.unit_count=2;b.total_score=std::numeric_limits<double>::quiet_NaN();
 auto invalid=PlannerEvidenceAdapters::board(b,3,3);
 assert(!invalid.metadata.available&&invalid.metadata.quality==EvidenceQuality::Invalid);
}

void item_fit_uses_the_published_new_composition_traits() {
 tft::composition_intelligence::CompositionCandidate candidate;
 candidate.composition_id="native-core-item-fit";
 candidate.set_id="TFT18";
 candidate.target_board_size=1;
 candidate.main_carry_id=42;
 candidate.units={{42,tft::composition_intelligence::UnitRole::MainCarry,true,90}};
 tft::composition_intelligence::ActiveCompositionManager active;
 const auto published=active.publish(candidate);
 assert(published.status==tft::composition_intelligence::PublishStatus::Published);

 tft::items::ItemDefinition emblem;
 emblem.id="DA_18_Blackthorn";
 emblem.name="Blackthorn Emblem";
 emblem.grants_trait="DA_18_Blackthorn";
 emblem.carry_weight=0.4;
 tft::items::ItemEngine engine({emblem});
 tft::items::UnitProfile profile;
 profile.uuid="native-core-carry";
 profile.role=1;
 profile.backline=true;
 profile.attack_damage=100;
 profile.composition_fit=1.0;
 profile.traits={"Arcanist"};
 // The preferred trait is projected from the active native composition's
 // core-unit definition, not from a legacy StrategyInfo/default carry.
 const std::unordered_map<std::int32_t,std::vector<std::string>> native_traits{
  {42,{"Blackthorn","Arcanist"}}
 };
 for(const auto& unit:active.current()->candidate.units) {
  if(!unit.core) continue;
  const auto found=native_traits.find(unit.champion_id);
  if(found!=native_traits.end())
   profile.preferred_traits.insert(profile.preferred_traits.end(),
    found->second.begin(),found->second.end());
 }
 const auto native_fit=engine.item_fit(emblem.id,profile);
 profile.preferred_traits.clear();
 const auto without_new_composition_fit=engine.item_fit(emblem.id,profile);
 assert(native_fit>without_new_composition_fit);
}

void board_marginal_contribution_is_same_snapshot_leave_one_out() {
    using namespace tft::strategy;
    Roles board(28, -1);
    std::vector<BoardUnitProfile> profiles(28);
    board[0] = PositioningEngine::tank;
    board[7] = PositioningEngine::carry;
    profiles[0] = {10, PositioningEngine::tank, 2, 3, {"Vanguard", "Guardian"}};
    profiles[7] = {20, PositioningEngine::carry, 2, 4, {"Arcanist"}};
    StrategicBoardContext context;
    context.level = 6;
    context.core_unit_ids = {20};
    context.planned_unit_ids = {10, 20};
    context.core_traits = {"Arcanist"};
    context.trait_milestones["Arcanist"] = {2, 4};
    const auto contribution = BoardEvaluation::marginal_contribution(
        board, 7, {}, 0.0, {}, profiles, context);
    assert(contribution.available);
    assert(std::isfinite(contribution.total_delta));
    assert(std::isfinite(contribution.synergy_delta));
    const auto invalid = BoardEvaluation::marginal_contribution(
        board, 27, {}, 0.0, {}, profiles, context);
    assert(!invalid.available);
}

int main(){board_marginal_contribution_is_same_snapshot_leave_one_out();economy_test();contradictory_economic_sources_are_rejected();board_test();item_test();identity_and_source_freshness_are_enforced();invalid_source_values_are_not_silently_zeroed();item_fit_uses_the_published_new_composition_traits();std::cout<<"Planner evidence adapter tests passed\\n";}
