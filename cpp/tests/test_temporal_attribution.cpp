#include "reward/TemporalAttribution.hpp"

#include <cassert>

using namespace tft::reward;

static TemporalAttributionEvidence valid_evidence() {
    TemporalAttributionEvidence evidence{};
    evidence.source_engine_instance_id = "engine-1";
    evidence.observed_engine_instance_id = "engine-1";
    evidence.source_episode_id = 7;
    evidence.observed_episode_id = 7;
    evidence.source_player_id = 2;
    evidence.observed_player_id = 2;
    evidence.source_event_id = "engine-1/episode/7/decision/10/player/2/action";
    evidence.consequence_event_id = "engine-1/episode/7/temporal/44";
    evidence.source_decision_sequence = 10;
    evidence.source_round = 3;
    evidence.observed_decision_sequence = 11;
    evidence.observed_round = 5;
    evidence.horizon_rounds = 3;
    evidence.history_complete = true;
    evidence.source_action_applied = true;
    return evidence;
}

int main() {
    auto evidence = valid_evidence();
    auto decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::attributable);
    assert(decision.creditable());

    evidence = valid_evidence();
    evidence.history_complete = false;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::inconclusive);
    assert(decision.reason == TemporalAttributionReason::incomplete_history);

    evidence = valid_evidence();
    evidence.source_action_applied = false;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::inconclusive);
    assert(decision.reason == TemporalAttributionReason::source_action_not_applied);

    evidence = valid_evidence();
    evidence.observed_round = 7;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::inconclusive);
    assert(decision.reason == TemporalAttributionReason::expired_horizon);

    evidence = valid_evidence();
    evidence.intervening_player_actions = 1;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::shared);
    assert(decision.reason == TemporalAttributionReason::intervening_action);

    evidence = valid_evidence();
    evidence.competing_consequences = 2;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::shared);
    assert(decision.reason == TemporalAttributionReason::competing_consequence);

    evidence = valid_evidence();
    evidence.already_credited = true;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::inconclusive);
    assert(decision.reason == TemporalAttributionReason::duplicate_credit);

    evidence = valid_evidence();
    evidence.consequence_owned_by_existing_reward = true;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::inconclusive);
    assert(decision.reason == TemporalAttributionReason::already_owned_by_other_reward);

    evidence = valid_evidence();
    evidence.source_engine_instance_id = "";
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::inconclusive);
    assert(decision.reason == TemporalAttributionReason::invalid_identity);


    evidence = valid_evidence();
    evidence.observed_episode_id = 8;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::inconclusive);
    assert(decision.reason == TemporalAttributionReason::invalid_identity);

    evidence = valid_evidence();
    evidence.observed_player_id = 3;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::inconclusive);
    assert(decision.reason == TemporalAttributionReason::invalid_identity);

    evidence = valid_evidence();
    evidence.consequence_event_id = evidence.source_event_id;
    decision = classify_temporal_attribution(evidence);
    assert(decision.status == TemporalAttributionStatus::inconclusive);
    assert(decision.reason == TemporalAttributionReason::invalid_identity);

    return 0;
}
