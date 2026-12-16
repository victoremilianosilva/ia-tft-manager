#include <cassert>
#include <memory>
#include "lobby/NativeSpatialContext.hpp"
int main(){
 auto s=std::make_shared<tft::AuditSnapshot>();
 s->engine_instance_id="spatial-test-engine";s->snapshot_sequence=1;
 s->shared_pool.contract_id="tft.shared-champion-pool-snapshot";
 s->shared_pool.contract_version=2;
 for(std::size_t i=0;i<tft::kPlayersPerLobby;++i)s->players[i].player_id=static_cast<std::int32_t>(i);
 auto& p=s->players[0];
 auto& a=p.board[1];a.occupied=true;a.uuid="tank-a";a.champion_internal_id=10;a.role=0;a.attack_damage=40;a.attack_range=1.0;a.trait_names={"Frontline","Trait_A"};
 auto& b=p.board[8];b.occupied=true;b.uuid="carry-b";b.champion_internal_id=11;b.role=1;
 auto& c=p.board[9];c.occupied=true;c.uuid="carry-c";c.champion_internal_id=11;c.role=1;
 tft::NativeSpatialContext x(s,0);assert(x.availability()==tft::ContextAvailability::Complete);
 assert(x.row_buffer()[1]==0&&x.column_buffer()[1]==1);assert(x.metrics().board[8].uuid!=x.metrics().board[9].uuid);
 assert(x.stats_buffer()[1][0]==40.0f);assert(x.attack_range_buffer()[1]==1.0);assert(x.metrics().board[1].trait_names.size()==2);assert(x.player_decision_sequence()==s->player_decision_sequences[0]);bool n=false,f=false;
 for(const auto&r:x.relations()){if(r.source_slot==1&&r.target_slot==8&&r.kind==tft::SpatialRelationKind::RectangularNeighbor)n=true;
 if(r.source_slot==1&&r.target_slot==8&&r.kind==tft::SpatialRelationKind::FrontlineSupportsBackline)f=true;}
 assert(n&&f);auto bad=std::make_shared<tft::AuditSnapshot>(*s);bad->board_geometry_id="hex";
 tft::NativeSpatialContext y(bad,0);assert(y.availability()==tft::ContextAvailability::Incompatible&&y.relations().empty());
 auto invalid=std::make_shared<tft::AuditSnapshot>(*s);invalid->contract_version=7;
 bool rejected=false;try{tft::NativeSpatialContext z(invalid,0);}catch(const std::invalid_argument&){rejected=true;}
 assert(rejected);

 // Every native context shares the same snapshot identity gate.
 auto missing_engine=std::make_shared<tft::AuditSnapshot>(*s);
 missing_engine->engine_instance_id.clear();
 bool missing_engine_rejected=false;
 try { tft::NativeSpatialContext z(missing_engine,0); }
 catch(const std::invalid_argument&) { missing_engine_rejected=true; }
 assert(missing_engine_rejected);
 auto missing_sequence=std::make_shared<tft::AuditSnapshot>(*s);
 missing_sequence->snapshot_sequence=0;
 bool missing_sequence_rejected=false;
 try { tft::NativeSpatialContext z(missing_sequence,0); }
 catch(const std::invalid_argument&) { missing_sequence_rejected=true; }
 assert(missing_sequence_rejected);
 auto wrong_player=std::make_shared<tft::AuditSnapshot>(*s);
 wrong_player->players[1].player_id=0;
 bool wrong_player_rejected=false;
 try { tft::NativeSpatialContext z(wrong_player,0); }
 catch(const std::invalid_argument&) { wrong_player_rejected=true; }
 assert(wrong_player_rejected);
}