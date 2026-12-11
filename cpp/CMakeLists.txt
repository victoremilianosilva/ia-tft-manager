cmake_minimum_required(VERSION 3.20)

project(tft_combat_engine
    VERSION 0.1.0
    LANGUAGES CXX
)

find_package(Threads REQUIRED)

# =========================================================
# Configuração global
# =========================================================

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Counterfactual replay is an offline experiment capability. It is opt-in and
# never linked into the normal tft_engine/PPO training module.
option(TFT_BUILD_COUNTERFACTUAL_TOOLS
    "Build offline counterfactual experiment infrastructure" OFF)

# Composition-direction hysteresis is tunable without editing engine logic.
set(TFT_COMP_DIRECTION_MIN_RELATIVE_ADVANTAGE "0.20" CACHE STRING
    "Minimum relative advantage required to change a locked composition")
set(TFT_COMP_DIRECTION_MIN_ABSOLUTE_ADVANTAGE "0.75" CACHE STRING
    "Minimum absolute strength advantage required to change a locked composition")
set(TFT_COMP_DIRECTION_REQUIRED_UPDATES "3" CACHE STRING
    "Consecutive strategy refreshes required before a non-emergency direction change")
add_compile_definitions(
    TFT_COMP_DIRECTION_MIN_RELATIVE_ADVANTAGE=${TFT_COMP_DIRECTION_MIN_RELATIVE_ADVANTAGE}
    TFT_COMP_DIRECTION_MIN_ABSOLUTE_ADVANTAGE=${TFT_COMP_DIRECTION_MIN_ABSOLUTE_ADVANTAGE}
    TFT_COMP_DIRECTION_REQUIRED_UPDATES=${TFT_COMP_DIRECTION_REQUIRED_UPDATES}
)

# Default to the generated, versioned catalog for the active Set 18.
add_compile_definitions(
    TFT_DEFAULT_ITEM_CATALOG_PATH="${CMAKE_CURRENT_SOURCE_DIR}/../data/itens.json"
    TFT_DEFAULT_TRAITS_PATH="${CMAKE_CURRENT_SOURCE_DIR}/../data/traits.json"
)

set(CMAKE_RUNTIME_OUTPUT_DIRECTORY
    "${CMAKE_BINARY_DIR}/bin"
)

set(CMAKE_LIBRARY_OUTPUT_DIRECTORY
    "${CMAKE_BINARY_DIR}/bin"
)

set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY
    "${CMAKE_BINARY_DIR}/lib"
)

# Diretórios principais de includes.
set(TFT_INCLUDE_DIR
    "${CMAKE_CURRENT_SOURCE_DIR}/include"
)

set(TFT_COMBAT_INCLUDE_DIR
    "${TFT_INCLUDE_DIR}/combat"
)

set(TFT_DECISION_INCLUDE_DIR
    "${TFT_INCLUDE_DIR}/decision"
)

set(TFT_LOBBY_INCLUDE_DIR
    "${TFT_INCLUDE_DIR}/lobby"
)

# =========================================================
# Python e pybind11
# =========================================================

find_package(Python REQUIRED COMPONENTS
    Interpreter
    Development
)

execute_process(
    COMMAND "${Python_EXECUTABLE}" -m pybind11 --cmakedir
    OUTPUT_VARIABLE PYBIND11_CMAKE_DIR
    OUTPUT_STRIP_TRAILING_WHITESPACE
    RESULT_VARIABLE PYBIND11_RESULT
)

if(NOT PYBIND11_RESULT EQUAL 0)
    message(FATAL_ERROR
        "Nao foi possivel localizar pybind11 no Python selecionado.\n"
        "Instale com: ${Python_EXECUTABLE} -m pip install pybind11"
    )
endif()

find_package(pybind11 CONFIG REQUIRED
    PATHS "${PYBIND11_CMAKE_DIR}"
    NO_DEFAULT_PATH
)

# =========================================================
# 📦 JSON para o catálogo de campeões
# =========================================================

include(FetchContent)

find_package(nlohmann_json 3.11 CONFIG QUIET)

if(NOT nlohmann_json_FOUND)
    FetchContent_Declare(
        nlohmann_json
        URL https://github.com/nlohmann/json/releases/download/v3.11.3/json.tar.xz
    )

    FetchContent_MakeAvailable(nlohmann_json)
endif()


message(STATUS "Python: ${Python_EXECUTABLE}")
message(STATUS "pybind11: ${PYBIND11_CMAKE_DIR}")

# =========================================================
# Função auxiliar para configurar módulos Python
# =========================================================

# Keep assert-based regression checks active even when CI builds Release.
function(enable_tft_test_assertions target)
    if(MSVC)
        target_compile_options(${target} PRIVATE /UNDEBUG)
    else()
        target_compile_options(${target} PRIVATE -UNDEBUG)
    endif()
endfunction()

function(configure_tft_module target)
    target_compile_features(
        ${target}
        PRIVATE
            cxx_std_20
    )

    # Os módulos usam includes no formato:
    #   decision/DecisionEngine.hpp
    #   lobby/TftEngine.hpp
    #   CombatEngine.hpp (no módulo de combate)
    target_include_directories(
        ${target}
        PRIVATE
            "${TFT_INCLUDE_DIR}"
    )

    if(MSVC)
        target_compile_options(
            ${target}
            PRIVATE
                /W4
        )
    else()
        target_compile_options(
            ${target}
            PRIVATE
                -Wall
                -Wextra
                -Wpedantic
        )
    endif()
endfunction()

# TftEngine.cpp is a large translation unit on MSVC and can exceed
# the default COFF section limit without /bigobj.
function(enable_tft_bigobj target)
    if(MSVC)
        target_compile_options(${target} PRIVATE /bigobj)
    endif()
endfunction()

# =========================================================
# Módulo: combate
#
# Estrutura:
#   src/combat/CombatEngine.cpp
#   bindings/combat_engine_bindings.cpp
#   include/combat/.hpp
# =========================================================

pybind11_add_module(
    combat_engine
    src/combat/CombatEngine.cpp
    bindings/combat_engine_bindings.cpp
)

configure_tft_module(combat_engine)

# CombatEngine.cpp e combat_engine_bindings.cpp usam includes
# sem o prefixo "combat/", como "CombatEngine.hpp".
target_include_directories(
    combat_engine
    PRIVATE
        "${TFT_COMBAT_INCLUDE_DIR}"
)

# =========================================================
# Módulo: decisões
#
# Estrutura:
#   src/decision/*.cpp
#   include/decision/*.hpp
# =========================================================

pybind11_add_module(
    decision_engine
    src/decision/DecisionEngine.cpp
    src/decision/AntiLoopEngine.cpp
    src/decision/MoveValidator.cpp
    src/decision/ActionMaskEngine.cpp
    src/decision/decision_bindings.cpp
)

configure_tft_module(decision_engine)

# Os arquivos usam includes com prefixo "decision/".
# O diretório include/ é suficiente para esses caminhos.
# include/decision também é adicionado para compatibilidade
# com arquivos que incluam headers diretamente pelo nome.
target_include_directories(
    decision_engine
    PRIVATE
        "${TFT_DECISION_INCLUDE_DIR}"
)

# =========================================================
# Módulo: lobby completa
#
# A API está declarada em:
#   include/lobby/TftEngine.hpp
#
# O módulo só será criado quando a implementação existir.
# Isso permite compilar e testar combate/decisões enquanto
# src/lobby/TftEngine.cpp ainda está pendente.
# =========================================================

set(TFT_LOBBY_SOURCE
    "${CMAKE_CURRENT_SOURCE_DIR}/src/lobby/TftEngine.cpp"
)

set(TFT_LOBBY_BINDINGS
    "${CMAKE_CURRENT_SOURCE_DIR}/bindings/tft_engine_bindings.cpp"
)

if(EXISTS "${TFT_LOBBY_SOURCE}")
    pybind11_add_module(
        tft_engine
        src/lobby/TftEngine.cpp
        src/lobby/ChampionCatalog.cpp
        src/lobby/UnitInstanceFactory.cpp
        src/lobby/UnitPool.cpp
        src/lobby/ShopEngine.cpp
        src/lobby/EconomyEngine.cpp
        src/combat/CombatEngine.cpp
        src/decision/AntiLoopEngine.cpp
        src/decision/MoveValidator.cpp
        src/decision/ActionMaskEngine.cpp
        bindings/tft_engine_bindings.cpp
    )

    target_link_libraries(
        tft_engine
        PRIVATE nlohmann_json::nlohmann_json Threads::Threads
    )

    configure_tft_module(tft_engine)
    enable_tft_bigobj(tft_engine)

    target_compile_definitions(
        tft_engine
        PRIVATE
            TFT_DEFAULT_CATALOG_PATH="${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
    )

    target_include_directories(
        tft_engine
        PRIVATE
            "${TFT_LOBBY_INCLUDE_DIR}"
            "${TFT_COMBAT_INCLUDE_DIR}"
            "${TFT_DECISION_INCLUDE_DIR}"
    )

    message(STATUS "Modulo tft_engine habilitado.")
else()
    message(WARNING
        "Modulo tft_engine ainda desabilitado: "
        "src/lobby/TftEngine.cpp nao existe. "
        "Implemente a API declarada em include/lobby/TftEngine.hpp."
    )



endif()

# =========================================================
# Testes nativos
# =========================================================

include(CTest)

if(TFT_BUILD_COUNTERFACTUAL_TOOLS)
    add_subdirectory(counterfactual)
endif()

if(BUILD_TESTING)
    # Manifest contract is tested in the regular CI, but its production
    # library is only built when the offline tools option is explicitly enabled.
    add_executable(
        test_counterfactual_experiment_manifest
        tests/test_counterfactual_experiment_manifest.cpp
        src/counterfactual/ExperimentManifest.cpp
    )
    configure_tft_module(test_counterfactual_experiment_manifest)
    enable_tft_test_assertions(test_counterfactual_experiment_manifest)
    add_test(
        NAME counterfactual_experiment_manifest
        COMMAND test_counterfactual_experiment_manifest
    )

    add_executable(test_native_worker_pool tests/test_native_worker_pool.cpp)
    configure_tft_module(test_native_worker_pool)
    enable_tft_test_assertions(test_native_worker_pool)
    target_link_libraries(test_native_worker_pool PRIVATE Threads::Threads)
    add_test(NAME native_worker_pool COMMAND test_native_worker_pool)

    # NativeDecisionContext: immutable typed view over one correlated snapshot.
    add_executable(
        test_native_decision_context
        tests/test_native_decision_context.cpp
    )
    configure_tft_module(test_native_decision_context)
    enable_tft_test_assertions(test_native_decision_context)
    add_test(
        NAME native_decision_context
        COMMAND test_native_decision_context
    )

    add_executable(
        test_native_spatial_context
        tests/test_native_spatial_context.cpp
    )
    configure_tft_module(test_native_spatial_context)
    enable_tft_test_assertions(test_native_spatial_context)
    add_test(
        NAME native_spatial_context
        COMMAND test_native_spatial_context
    )

    add_executable(test_semantic_sha256 tests/test_semantic_sha256.cpp)
    configure_tft_module(test_semantic_sha256)
    target_link_libraries(test_semantic_sha256 PRIVATE nlohmann_json::nlohmann_json)
    add_test(NAME semantic_sha256 COMMAND test_semantic_sha256)

    add_executable(test_semantic_projection_v9 tests/test_semantic_projection_v9.cpp)
    configure_tft_module(test_semantic_projection_v9)
    target_link_libraries(test_semantic_projection_v9 PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_semantic_projection_v9)
    add_test(NAME semantic_projection_v9 COMMAND test_semantic_projection_v9)

    # -----------------------------------------------------
    # Composition Intelligence (isolated shadow foundation)
    # -----------------------------------------------------

    add_executable(
        test_composition_target_level_planner
        tests/test_composition_target_level_planner.cpp
    )
    configure_tft_module(test_composition_target_level_planner)
    target_link_libraries(test_composition_target_level_planner PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_composition_target_level_planner)
    add_test(
        NAME composition_target_level_planner
        COMMAND test_composition_target_level_planner
    )

    add_executable(
        test_active_composition_manager
        tests/test_active_composition_manager.cpp
    )
    configure_tft_module(test_active_composition_manager)
    enable_tft_test_assertions(test_active_composition_manager)
    add_test(
        NAME active_composition_manager
        COMMAND test_active_composition_manager
    )

    add_executable(
        test_composition_source_adapters
        tests/test_composition_source_adapters.cpp
    )
    configure_tft_module(test_composition_source_adapters)
    target_link_libraries(test_composition_source_adapters PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_composition_source_adapters)
    add_test(
        NAME composition_source_adapters
        COMMAND test_composition_source_adapters
    )

    add_executable(
        test_composition_evaluation
        tests/test_composition_evaluation.cpp
    )
    configure_tft_module(test_composition_evaluation)
    enable_tft_test_assertions(test_composition_evaluation)
    add_test(
        NAME composition_evaluation
        COMMAND test_composition_evaluation
    )

    add_executable(
        test_composition_bound_direction_anchor
        tests/test_composition_bound_direction_anchor.cpp
    )
    configure_tft_module(test_composition_bound_direction_anchor)
    enable_tft_test_assertions(test_composition_bound_direction_anchor)
    add_test(
        NAME composition_bound_direction_anchor
        COMMAND test_composition_bound_direction_anchor
    )

    add_executable(
        test_unit_priority_planner
        tests/test_unit_priority_planner.cpp
    )
    configure_tft_module(test_unit_priority_planner)
    enable_tft_test_assertions(test_unit_priority_planner)
    add_test(
        NAME unit_priority_planner
        COMMAND test_unit_priority_planner
    )

    add_executable(
        test_lineup_planner
        tests/test_lineup_planner.cpp
    )
    configure_tft_module(test_lineup_planner)
    enable_tft_test_assertions(test_lineup_planner)
    add_test(
        NAME lineup_planner
        COMMAND test_lineup_planner
    )

    add_executable(
        test_planner_evidence_adapters
        tests/test_planner_evidence_adapters.cpp
        src/lobby/EconomyEngine.cpp
    )
    configure_tft_module(test_planner_evidence_adapters)
    enable_tft_test_assertions(test_planner_evidence_adapters)
    add_test(NAME planner_evidence_adapters COMMAND test_planner_evidence_adapters)

    add_executable(test_strategic_context_bridge tests/test_strategic_context_bridge.cpp)
    configure_tft_module(test_strategic_context_bridge)
    target_link_libraries(test_strategic_context_bridge PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_strategic_context_bridge)
    add_test(NAME strategic_context_bridge COMMAND test_strategic_context_bridge)

    add_executable(test_composition_intelligence_runtime tests/test_composition_intelligence_runtime.cpp)
    configure_tft_module(test_composition_intelligence_runtime)
    target_link_libraries(test_composition_intelligence_runtime PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_composition_intelligence_runtime)
    add_test(NAME composition_intelligence_runtime COMMAND test_composition_intelligence_runtime)

    add_executable(
        test_composition_action_evaluator
        tests/test_composition_action_evaluator.cpp
        src/lobby/EconomyEngine.cpp
    )
    configure_tft_module(test_composition_action_evaluator)
    enable_tft_test_assertions(test_composition_action_evaluator)
    add_test(NAME composition_action_evaluator COMMAND test_composition_action_evaluator)

    add_executable(
        test_contextual_action_evaluator
        tests/test_contextual_action_evaluator.cpp
        src/lobby/EconomyEngine.cpp
    )
    configure_tft_module(test_contextual_action_evaluator)
    target_link_libraries(test_contextual_action_evaluator PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_contextual_action_evaluator)
    add_test(NAME contextual_action_evaluator COMMAND test_contextual_action_evaluator)

    add_executable(test_pr8_opportunity_combat_evidence tests/test_pr8_opportunity_combat_evidence.cpp)
    configure_tft_module(test_pr8_opportunity_combat_evidence)
    enable_tft_test_assertions(test_pr8_opportunity_combat_evidence)
    add_test(NAME pr8_opportunity_combat_evidence COMMAND test_pr8_opportunity_combat_evidence)

    add_executable(
        test_combat_prediction_pipeline
        tests/test_combat_prediction_pipeline.cpp
        src/combat/CombatEngine.cpp
    )
    configure_tft_module(test_combat_prediction_pipeline)
    target_include_directories(
        test_combat_prediction_pipeline
        PRIVATE "${TFT_COMBAT_INCLUDE_DIR}"
    )
    target_link_libraries(test_combat_prediction_pipeline PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_combat_prediction_pipeline)
    add_test(
        NAME combat_prediction_pipeline
        COMMAND test_combat_prediction_pipeline
    )

    add_executable(test_strategic_action_executor tests/test_strategic_action_executor.cpp)
    configure_tft_module(test_strategic_action_executor)
    target_link_libraries(test_strategic_action_executor PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_strategic_action_executor)
    add_test(NAME strategic_action_executor COMMAND test_strategic_action_executor)

    add_executable(
        test_strategic_integrated_replay
        tests/test_strategic_integrated_replay.cpp
        src/lobby/EconomyEngine.cpp
    )
    configure_tft_module(test_strategic_integrated_replay)
    target_link_libraries(test_strategic_integrated_replay PRIVATE nlohmann_json::nlohmann_json)
    target_compile_definitions(test_strategic_integrated_replay PRIVATE
        TFT_STRATEGIC_REPLAY_FIXTURE=\"${CMAKE_CURRENT_SOURCE_DIR}/../tests/fixtures/strategic_integrated_replay.v1.json\"
    )
    enable_tft_test_assertions(test_strategic_integrated_replay)
    add_test(
        NAME strategic_integrated_replay
        COMMAND test_strategic_integrated_replay
            "${CMAKE_CURRENT_BINARY_DIR}/strategic_integrated_replay.jsonl"
    )

    add_executable(
        test_strategic_action_candidate_builder
        tests/test_strategic_action_candidate_builder.cpp
        src/lobby/EconomyEngine.cpp
    )
    configure_tft_module(test_strategic_action_candidate_builder)
    target_link_libraries(test_strategic_action_candidate_builder PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_strategic_action_candidate_builder)
    add_test(NAME strategic_action_candidate_builder COMMAND test_strategic_action_candidate_builder)

    add_executable(test_strategic_position_planner tests/test_strategic_position_planner.cpp)
    configure_tft_module(test_strategic_position_planner)
    target_link_libraries(test_strategic_position_planner PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_strategic_position_planner)
    add_test(NAME strategic_position_planner COMMAND test_strategic_position_planner)

    add_executable(test_composition_diagnostics tests/test_composition_diagnostics.cpp)
    configure_tft_module(test_composition_diagnostics)
    target_link_libraries(test_composition_diagnostics PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_composition_diagnostics)
    add_test(NAME composition_diagnostics COMMAND test_composition_diagnostics)

    # The Shadow failure boundary is a standalone, no-throw guard. Its test
    # injects planner and diagnostic-recorder failures without constructing
    # or mutating a game engine.
    add_executable(
        test_shadow_failure_boundary
        tests/test_shadow_failure_boundary.cpp
    )
    configure_tft_module(test_shadow_failure_boundary)
    enable_tft_test_assertions(test_shadow_failure_boundary)
    add_test(
        NAME shadow_failure_boundary
        COMMAND test_shadow_failure_boundary
    )

    add_executable(test_combat_engine
        tests/test_combat_engine.cpp
        src/combat/CombatEngine.cpp
    )
    configure_tft_module(test_combat_engine)
    target_include_directories(test_combat_engine
        PRIVATE "${TFT_COMBAT_INCLUDE_DIR}"
    )
    add_test(NAME test_combat_engine COMMAND test_combat_engine)

    add_executable(
        test_strategic_planner
        tests/test_strategic_planner.cpp
        src/lobby/EconomyEngine.cpp
    )
    configure_tft_module(test_strategic_planner)
    enable_tft_test_assertions(test_strategic_planner)
    add_test(
        NAME strategic_planner_shadow
        COMMAND test_strategic_planner
    )

    add_executable(test_economic_controller tests/test_economic_controller.cpp)
    configure_tft_module(test_economic_controller)
    enable_tft_test_assertions(test_economic_controller)
    add_test(NAME economic_controller COMMAND test_economic_controller)

    add_executable(test_initial_strategic_direction_discovery tests/test_initial_strategic_direction_discovery.cpp)
    configure_tft_module(test_initial_strategic_direction_discovery)
    enable_tft_test_assertions(test_initial_strategic_direction_discovery)
    add_test(
        NAME initial_strategic_direction_discovery
        COMMAND test_initial_strategic_direction_discovery
    )

    add_executable(test_strategic_anchor_contracts tests/test_strategic_anchor_contracts.cpp)
    configure_tft_module(test_strategic_anchor_contracts)
    enable_tft_test_assertions(test_strategic_anchor_contracts)
    add_test(NAME strategic_anchor_contracts COMMAND test_strategic_anchor_contracts)

    add_executable(test_pivot_feasibility_evaluator tests/test_pivot_feasibility_evaluator.cpp)
    configure_tft_module(test_pivot_feasibility_evaluator)
    enable_tft_test_assertions(test_pivot_feasibility_evaluator)
    add_test(NAME pivot_feasibility_evaluator COMMAND test_pivot_feasibility_evaluator)

    add_executable(test_strategic_pivot_transition_coordinator tests/test_strategic_pivot_transition_coordinator.cpp)
    configure_tft_module(test_strategic_pivot_transition_coordinator)
    enable_tft_test_assertions(test_strategic_pivot_transition_coordinator)
    add_test(NAME strategic_pivot_transition_coordinator COMMAND test_strategic_pivot_transition_coordinator)

    add_executable(
        test_strategic_direction_pivot_audit_recorder
        tests/test_strategic_direction_pivot_audit_recorder.cpp
    )
    configure_tft_module(test_strategic_direction_pivot_audit_recorder)
    target_link_libraries(
        test_strategic_direction_pivot_audit_recorder
        PRIVATE nlohmann_json::nlohmann_json
    )
    enable_tft_test_assertions(test_strategic_direction_pivot_audit_recorder)
    add_test(
        NAME strategic_direction_pivot_audit_recorder
        COMMAND test_strategic_direction_pivot_audit_recorder
    )

    add_executable(test_unified_strategic_state_machine tests/test_unified_strategic_state_machine.cpp)
    configure_tft_module(test_unified_strategic_state_machine)
    # The runtime includes the JSONL audit recorder, so this test target must
    # inherit the same header-only JSON dependency as the runtime consumer.
    target_link_libraries(test_unified_strategic_state_machine
        PRIVATE nlohmann_json::nlohmann_json)
    enable_tft_test_assertions(test_unified_strategic_state_machine)
    add_test(NAME unified_strategic_state_machine COMMAND test_unified_strategic_state_machine)

    add_executable(
        test_unified_strategic_runtime
        tests/test_unified_strategic_runtime.cpp
    )
    configure_tft_module(test_unified_strategic_runtime)
    target_link_libraries(
        test_unified_strategic_runtime
        PRIVATE nlohmann_json::nlohmann_json
    )
    enable_tft_test_assertions(test_unified_strategic_runtime)
    add_test(
        NAME unified_strategic_runtime
        COMMAND test_unified_strategic_runtime
    )
    # Deterministic end-to-end scenarios spanning discovery, unit priorities,
    # pivot feasibility and atomic direction/composition transitions.
    add_executable(
        test_strategic_direction_pivot_e2e
        tests/test_strategic_direction_pivot_e2e.cpp
    )
    configure_tft_module(test_strategic_direction_pivot_e2e)
    enable_tft_test_assertions(test_strategic_direction_pivot_e2e)
    add_test(
        NAME strategic_direction_pivot_e2e
        COMMAND test_strategic_direction_pivot_e2e
    )

    add_executable(
        test_native_strategic_composition_generator
        tests/test_native_strategic_composition_generator.cpp
    )
    configure_tft_module(test_native_strategic_composition_generator)
    enable_tft_test_assertions(test_native_strategic_composition_generator)
    add_test(
        NAME native_strategic_composition_generator
        COMMAND test_native_strategic_composition_generator
    )

    add_executable(
        test_strategic_evidence_context
        tests/test_strategic_evidence_context.cpp
    )
    configure_tft_module(test_strategic_evidence_context)
    enable_tft_test_assertions(test_strategic_evidence_context)
    add_test(
        NAME strategic_evidence_context
        COMMAND test_strategic_evidence_context
    )

    add_executable(test_unit_combat_classifier tests/test_unit_combat_classifier.cpp)
    configure_tft_module(test_unit_combat_classifier)
    enable_tft_test_assertions(test_unit_combat_classifier)
    add_test(NAME test_unit_combat_classifier COMMAND test_unit_combat_classifier)

    add_executable(test_board_evaluation tests/test_board_evaluation.cpp)
    configure_tft_module(test_board_evaluation)
    enable_tft_test_assertions(test_board_evaluation)
    add_test(NAME test_board_evaluation COMMAND test_board_evaluation)

    add_executable(
        test_action_evaluator
        tests/test_action_evaluator.cpp
        src/lobby/EconomyEngine.cpp
    )
    configure_tft_module(test_action_evaluator)
    enable_tft_test_assertions(test_action_evaluator)
    add_test(NAME test_action_evaluator COMMAND test_action_evaluator)

    # Conservative temporal consequence attribution contract (no reward magnitude).
    add_executable(
        test_temporal_attribution
        tests/test_temporal_attribution.cpp
    )
    configure_tft_module(test_temporal_attribution)
    enable_tft_test_assertions(test_temporal_attribution)
    add_test(
        NAME temporal_attribution
        COMMAND test_temporal_attribution
    )

    add_executable(test_reward_model tests/test_reward_model.cpp)
    target_include_directories(test_reward_model PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/include)
    add_test(NAME test_reward_model COMMAND test_reward_model)

    add_executable(test_item_engine tests/test_item_engine.cpp)
    configure_tft_module(test_item_engine)
    enable_tft_test_assertions(test_item_engine)
    target_link_libraries(test_item_engine PRIVATE nlohmann_json::nlohmann_json)
    add_test(NAME item_engine COMMAND test_item_engine)

    add_executable(test_synergy_counter tests/test_synergy_counter.cpp)
    target_include_directories(test_synergy_counter PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/include)
    add_test(NAME test_synergy_counter COMMAND test_synergy_counter)


    # -----------------------------------------------------
    # Contrato de erros
    # -----------------------------------------------------

    add_executable(
        test_decision_error
        tests/test_decision_error.cpp
    )

    configure_tft_module(test_decision_error)

    add_test(
        NAME decision_error_contract
        COMMAND test_decision_error
    )

    # -----------------------------------------------------
    # Validador de movimentos
    # -----------------------------------------------------

    add_executable(
        test_move_validator
        tests/test_move_validator.cpp
        src/decision/MoveValidator.cpp
    )

    configure_tft_module(test_move_validator)

    target_include_directories(
        test_move_validator
        PRIVATE
            "${TFT_DECISION_INCLUDE_DIR}"
    )

    add_test(
        NAME move_validator
        COMMAND test_move_validator
    )

    # -----------------------------------------------------
    # Anti-loop
    # -----------------------------------------------------

    add_executable(
        test_anti_loop_engine
        tests/test_anti_loop_engine.cpp
        src/decision/AntiLoopEngine.cpp
    )

    configure_tft_module(test_anti_loop_engine)
    enable_tft_test_assertions(test_anti_loop_engine)

    target_include_directories(
        test_anti_loop_engine
        PRIVATE
            "${TFT_DECISION_INCLUDE_DIR}"
    )

    add_test(
        NAME anti_loop_engine
        COMMAND test_anti_loop_engine
    )

    # -----------------------------------------------------
    # Máscaras de ações
    # -----------------------------------------------------

    add_executable(
        test_action_mask_engine
        tests/test_action_mask_engine.cpp
        src/decision/ActionMaskEngine.cpp
        src/decision/MoveValidator.cpp
        src/decision/AntiLoopEngine.cpp
    )

    configure_tft_module(test_action_mask_engine)
    enable_tft_test_assertions(test_action_mask_engine)

    target_include_directories(
        test_action_mask_engine
        PRIVATE
            "${TFT_DECISION_INCLUDE_DIR}"
    )

    add_test(
        NAME action_mask_engine
        COMMAND test_action_mask_engine
    )

    # Zero-copy immutable view over the compact native decision owner.
    add_executable(
        test_native_opportunity_context
        tests/test_native_opportunity_context.cpp
        src/lobby/EconomyEngine.cpp
    )
    configure_tft_module(test_native_opportunity_context)
    add_test(
        NAME native_opportunity_context
        COMMAND test_native_opportunity_context
    )

    # -----------------------------------------------------
    # Importação dos módulos Python
    # -----------------------------------------------------

    add_test(
        NAME combat_engine_import
        COMMAND
            "${Python_EXECUTABLE}"
            -c
            "import combat_engine; print(combat_engine.__doc__)"
    )

    set_tests_properties(
        combat_engine_import
        PROPERTIES
            ENVIRONMENT
                "PYTHONPATH=$<TARGET_FILE_DIR:combat_engine>"
    )

    add_test(
        NAME decision_engine_import
        COMMAND
            "${Python_EXECUTABLE}"
            -c
            "import decision_engine; print(decision_engine.__doc__)"
    )

    set_tests_properties(
        decision_engine_import
        PROPERTIES
            ENVIRONMENT
                "PYTHONPATH=$<TARGET_FILE_DIR:decision_engine>"
    )

    add_executable(
        test_unit_instance_factory
        tests/test_unit_instance_factory.cpp
        src/lobby/ChampionCatalog.cpp
        src/lobby/UnitInstanceFactory.cpp
    )

    configure_tft_module(test_unit_instance_factory)

    target_link_libraries(
        test_unit_instance_factory
        PRIVATE nlohmann_json::nlohmann_json
    )

    add_test(
        NAME unit_instance_factory
        COMMAND test_unit_instance_factory
            "${CMAKE_SOURCE_DIR}/../data/units_gerado.json"
    )

    add_executable(
        test_unit_pool
        tests/test_unit_pool.cpp
        src/lobby/ChampionCatalog.cpp
        src/lobby/UnitPool.cpp
    )

    target_include_directories(
        test_unit_pool
        PRIVATE
        ${CMAKE_CURRENT_SOURCE_DIR}/include
    )

    target_link_libraries(
        test_unit_pool
        PRIVATE
        nlohmann_json::nlohmann_json
    )

    add_test(
        NAME unit_pool
        COMMAND test_unit_pool
            "${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
    )

    add_executable(
        test_tft_engine_pool
        tests/test_tft_engine_pool.cpp
        src/lobby/TftEngine.cpp
        src/lobby/ChampionCatalog.cpp
        src/lobby/UnitInstanceFactory.cpp
        src/lobby/UnitPool.cpp
        src/lobby/ShopEngine.cpp
        src/lobby/EconomyEngine.cpp
        src/combat/CombatEngine.cpp
        src/decision/AntiLoopEngine.cpp
        src/decision/MoveValidator.cpp
        src/decision/ActionMaskEngine.cpp
    )

    configure_tft_module(test_tft_engine_pool)
    enable_tft_bigobj(test_tft_engine_pool)

    # CombatEngine.cpp includes "CombatEngine.hpp" without the combat/ prefix.
    target_include_directories(
        test_tft_engine_pool
        PRIVATE
            "${TFT_COMBAT_INCLUDE_DIR}"
    )

    target_link_libraries(
        test_tft_engine_pool
        PRIVATE nlohmann_json::nlohmann_json
    )

    target_compile_definitions(
        test_tft_engine_pool
        PRIVATE
            TFT_DEFAULT_CATALOG_PATH="${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
    )

    add_test(
        NAME tft_engine_pool
        COMMAND test_tft_engine_pool
            "${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
    )

    add_test(
        NAME tft_engine_item_actions
        COMMAND test_tft_engine_pool
            "${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
            "${CMAKE_CURRENT_SOURCE_DIR}/tests/fixtures/items_test_catalog.json"
    )

    # Exercise the actual set catalog and PvE anvil schedule end-to-end.
    add_test(
        NAME tft_engine_item_anvil_rewards
        COMMAND test_tft_engine_pool
            "${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
            "${CMAKE_CURRENT_SOURCE_DIR}/tests/fixtures/items_test_catalog.json"
            "${CMAKE_CURRENT_SOURCE_DIR}/../data/itens.json"
    )

    # Validate the active item catalog consumed by the engine.
    add_executable(
        test_item_catalog
        tests/test_item_catalog.cpp
    )
    target_include_directories(
        test_item_catalog
        PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/include"
    )
    target_link_libraries(
        test_item_catalog
        PRIVATE nlohmann_json::nlohmann_json
    )
    add_test(
        NAME item_catalog_active
        COMMAND test_item_catalog
            "${CMAKE_CURRENT_SOURCE_DIR}/../data/itens.json"
    )

    # Validate the normalized Set 18 trait combat catalog and its coverage contracts.
    add_executable(
        test_trait_combat_catalog
        tests/test_trait_combat_catalog.cpp
    )
    target_include_directories(
        test_trait_combat_catalog
        PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/include"
    )
    target_link_libraries(
        test_trait_combat_catalog
        PRIVATE nlohmann_json::nlohmann_json
    )
    add_test(
        NAME trait_combat_catalog_active
        COMMAND test_trait_combat_catalog
            "${CMAKE_CURRENT_SOURCE_DIR}/../data/trait_combat_effects.json"
    )

    # Validate trait milestones and identifier mapping from the active production catalog.
    add_executable(
        test_trait_milestones
        tests/test_trait_milestones.cpp
    )
    configure_tft_module(test_trait_milestones)
    enable_tft_test_assertions(test_trait_milestones)
    target_link_libraries(
        test_trait_milestones
        PRIVATE nlohmann_json::nlohmann_json
    )
    add_test(
        NAME trait_milestones_active
        COMMAND test_trait_milestones
            "${CMAKE_CURRENT_SOURCE_DIR}/../data/traits.json"
    )

    # -----------------------------------------------------
    # Integração de combate + teste de estresse anti-loop
    # -----------------------------------------------------

    add_executable(
        test_tft_combat_anti_loop_soak
        tests/test_tft_combat_anti_loop_soak.cpp
        src/lobby/TftEngine.cpp
        src/lobby/ChampionCatalog.cpp
        src/lobby/UnitInstanceFactory.cpp
        src/lobby/UnitPool.cpp
        src/lobby/ShopEngine.cpp
        src/lobby/EconomyEngine.cpp
        src/combat/CombatEngine.cpp
        src/decision/AntiLoopEngine.cpp
        src/decision/MoveValidator.cpp
        src/decision/ActionMaskEngine.cpp
    )

    configure_tft_module(test_tft_combat_anti_loop_soak)
    enable_tft_bigobj(test_tft_combat_anti_loop_soak)

    # CombatEngine.cpp usa #include "CombatEngine.hpp" sem prefixo.
    # O teste de integração precisa também do diretório específico de combate.
    target_include_directories(
        test_tft_combat_anti_loop_soak
        PRIVATE
            "${CMAKE_CURRENT_SOURCE_DIR}/include/combat"
    )

    target_link_libraries(
        test_tft_combat_anti_loop_soak
        PRIVATE nlohmann_json::nlohmann_json
    )

    target_compile_definitions(
        test_tft_combat_anti_loop_soak
        PRIVATE
            TFT_DEFAULT_CATALOG_PATH="${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
    )

    add_test(
        NAME tft_combat_anti_loop_soak
        COMMAND test_tft_combat_anti_loop_soak
            "${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
    )

    # -----------------------------------------------------
    # Loja C++ e pool compartilhado
    # -----------------------------------------------------
    add_executable(
        test_shop_engine
        tests/test_shop_engine.cpp
        src/lobby/ShopEngine.cpp
        src/lobby/ChampionCatalog.cpp
        src/lobby/UnitInstanceFactory.cpp
        src/lobby/UnitPool.cpp
    )
    configure_tft_module(test_shop_engine)
    target_link_libraries(test_shop_engine PRIVATE nlohmann_json::nlohmann_json)
    add_test(
        NAME shop_engine
        COMMAND test_shop_engine "${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
    )

    # -----------------------------------------------------
    # Economia
    # -----------------------------------------------------

    add_executable(
        test_economy_engine
        tests/test_economy_engine.cpp
        src/lobby/EconomyEngine.cpp
    )

    configure_tft_module(test_economy_engine)

    target_include_directories(
        test_economy_engine
        PRIVATE
            "${TFT_LOBBY_INCLUDE_DIR}"
    )

    add_test(
        NAME economy_engine
        COMMAND test_economy_engine
    )

    # O teste da lobby só existe quando seu módulo é criado.
    if(TARGET tft_engine)
        add_test(
            NAME tft_engine_import
            COMMAND
                "${Python_EXECUTABLE}"
                -c
                "import tft_engine; print(tft_engine.__doc__)"
        )

        set_tests_properties(
            tft_engine_import
            PROPERTIES
                ENVIRONMENT
                    "PYTHONPATH=$<TARGET_FILE_DIR:tft_engine>"
        )
    endif()




endif()

# Offline native dataset producer. This executable is opt-in and never linked
# into the PPO module or its training hot path.
if(TFT_BUILD_COUNTERFACTUAL_TOOLS)
    add_executable(
        counterfactual_experiment_runner
        tests/counterfactual_experiment_runner.cpp
        src/lobby/TftEngine.cpp
        src/lobby/ChampionCatalog.cpp
        src/lobby/UnitInstanceFactory.cpp
        src/lobby/UnitPool.cpp
        src/lobby/ShopEngine.cpp
        src/lobby/EconomyEngine.cpp
        src/combat/CombatEngine.cpp
        src/decision/AntiLoopEngine.cpp
        src/decision/MoveValidator.cpp
        src/decision/ActionMaskEngine.cpp
    )
    configure_tft_module(counterfactual_experiment_runner)
    enable_tft_bigobj(counterfactual_experiment_runner)
    target_include_directories(
        counterfactual_experiment_runner
        PRIVATE "${TFT_COMBAT_INCLUDE_DIR}"
    )
    target_link_libraries(
        counterfactual_experiment_runner
        PRIVATE nlohmann_json::nlohmann_json Threads::Threads
    )
    target_compile_definitions(
        counterfactual_experiment_runner
        PRIVATE
            TFT_DEFAULT_CATALOG_PATH="${CMAKE_CURRENT_SOURCE_DIR}/../data/units_gerado.json"
    )
endif()
