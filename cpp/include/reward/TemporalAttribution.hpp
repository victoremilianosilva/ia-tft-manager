#pragma once

#include <cstdint>
#include <string_view>

namespace tft::reward {

enum class TemporalAttributionStatus : std::uint8_t {
    attributable = 0,
    shared = 1,
    inconclusive = 2,
};

enum class TemporalAttributionReason : std::uint8_t {
    none = 0,
    invalid_identity,
    incomplete_history,
    source_action_not_applied,
    expired_horizon,
    intervening_action,
    competing_consequence,
    duplicate_credit,
    already_owned_by_other_reward,
};

// Factual envelope for deciding whether a delayed native event can be
// attributed to one PPO action. This type deliberately carries no reward
// magnitude: attribution validity and reward valuation are separate concerns.
struct TemporalAttributionEvidence {
    std::string_view source_engine_instance_id;
    std::string_view observed_engine_instance_id;
    std::uint64_t source_episode_id{0};
    std::uint64_t observed_episode_id{0};
    std::int32_t source_player_id{-1};
    std::int32_t observed_player_id{-1};
    std::string_view source_event_id;
    std::string_view consequence_event_id;
    std::uint64_t source_decision_sequence{0};
    std::uint32_t source_round{0};
    std::uint64_t observed_decision_sequence{0};
    std::uint32_t observed_round{0};
    std::uint32_t horizon_rounds{0};
    std::uint32_t intervening_player_actions{0};
    std::uint32_t competing_consequences{0};
    bool history_complete{false};
    bool source_action_applied{false};
    bool already_credited{false};
    bool consequence_owned_by_existing_reward{false};
};

struct TemporalAttributionDecision {
    TemporalAttributionStatus status{TemporalAttributionStatus::inconclusive};
    TemporalAttributionReason reason{TemporalAttributionReason::invalid_identity};

    [[nodiscard]] constexpr bool creditable() const noexcept {
        return status == TemporalAttributionStatus::attributable &&
            reason == TemporalAttributionReason::none;
    }
};

// Conservative classification: missing evidence is never converted into
// causal credit. Shared effects are distinguishable from inconclusive ones,
// and already-owned reward components cannot be credited a second time.
[[nodiscard]] inline TemporalAttributionDecision classify_temporal_attribution(
    const TemporalAttributionEvidence& evidence
) noexcept {
    if (evidence.source_engine_instance_id.empty() ||
        evidence.observed_engine_instance_id.empty() ||
        evidence.source_engine_instance_id != evidence.observed_engine_instance_id ||
        evidence.source_episode_id == 0 ||
        evidence.source_episode_id != evidence.observed_episode_id ||
        evidence.source_player_id < 0 ||
        evidence.source_player_id != evidence.observed_player_id ||
        evidence.source_event_id.empty() ||
        evidence.consequence_event_id.empty() ||
        evidence.source_event_id == evidence.consequence_event_id ||
        evidence.source_decision_sequence == 0 ||
        evidence.observed_decision_sequence <= evidence.source_decision_sequence ||
        evidence.source_round == 0 ||
        evidence.observed_round < evidence.source_round ||
        evidence.horizon_rounds == 0) {
        return {TemporalAttributionStatus::inconclusive,
            TemporalAttributionReason::invalid_identity};
    }
    if (!evidence.history_complete) {
        return {TemporalAttributionStatus::inconclusive,
            TemporalAttributionReason::incomplete_history};
    }
    if (!evidence.source_action_applied) {
        return {TemporalAttributionStatus::inconclusive,
            TemporalAttributionReason::source_action_not_applied};
    }
    if (evidence.observed_round - evidence.source_round > evidence.horizon_rounds) {
        return {TemporalAttributionStatus::inconclusive,
            TemporalAttributionReason::expired_horizon};
    }
    if (evidence.already_credited) {
        return {TemporalAttributionStatus::inconclusive,
            TemporalAttributionReason::duplicate_credit};
    }
    if (evidence.consequence_owned_by_existing_reward) {
        return {TemporalAttributionStatus::inconclusive,
            TemporalAttributionReason::already_owned_by_other_reward};
    }
    if (evidence.intervening_player_actions > 0) {
        return {TemporalAttributionStatus::shared,
            TemporalAttributionReason::intervening_action};
    }
    if (evidence.competing_consequences > 0) {
        return {TemporalAttributionStatus::shared,
            TemporalAttributionReason::competing_consequence};
    }
    return {TemporalAttributionStatus::attributable,
        TemporalAttributionReason::none};
}

} // namespace tft::reward
