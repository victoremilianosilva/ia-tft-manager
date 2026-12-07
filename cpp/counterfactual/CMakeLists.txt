# This target is deliberately separate from tft_engine and is disabled by
# default. Offline replay tools may link this contract without adding any
# counterfactual execution or snapshot work to the PPO training module.
add_library(tft_counterfactual_contract STATIC
    ../src/counterfactual/ExperimentManifest.cpp
)

target_compile_features(tft_counterfactual_contract PUBLIC cxx_std_20)
target_include_directories(tft_counterfactual_contract
    PUBLIC "${PROJECT_SOURCE_DIR}/include"
)

if(MSVC)
    target_compile_options(tft_counterfactual_contract PRIVATE /W4)
else()
    target_compile_options(tft_counterfactual_contract PRIVATE -Wall -Wextra -Wpedantic)
endif()
