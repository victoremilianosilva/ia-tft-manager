<!-- source: audit_cobertura_artefatos.md; part: 4/4 -->
### strategic_direction_pivots

| Campo | Ocorrências | Nulos | Tipos |
|---|---:|---:|---|
| $.action_execution_enabled | 810 | 0 | boolean: 810 |
| $.active_composition | 810 | 119 | null: 119, object: 691 |
| $.active_composition.identity | 691 | 0 | string: 691 |
| $.active_composition.version | 691 | 0 | integer: 691 |
| $.carry_gate | 810 | 0 | object: 810 |
| $.carry_gate.available | 810 | 0 | boolean: 810 |
| $.carry_gate.champion_id | 810 | 4 | integer: 806, null: 4 |
| $.carry_gate.cost | 810 | 4 | integer: 806, null: 4 |
| $.carry_gate.eligible | 810 | 0 | boolean: 810 |
| $.carry_gate.reason | 810 | 0 | string: 810 |
| $.carry_gate.star | 810 | 4 | integer: 806, null: 4 |
| $.direction_anchor | 810 | 119 | null: 119, object: 691 |
| $.direction_anchor.composition_identity | 691 | 0 | string: 691 |
| $.direction_anchor.composition_version | 691 | 0 | integer: 691 |
| $.direction_anchor.direction | 691 | 0 | string: 691 |
| $.direction_anchor.identity | 691 | 0 | string: 691 |
| $.direction_anchor.lifecycle | 691 | 0 | string: 691 |
| $.direction_anchor.reason | 691 | 0 | string: 691 |
| $.direction_anchor.unit_ids | 691 | 0 | array: 691 |
| $.feasibility | 810 | 0 | object: 810 |
| $.feasibility.blockers | 810 | 0 | array: 810 |
| $.feasibility.blockers[] | 810 | 0 | array: 810 |
| $.feasibility.favorable_evidence | 35 | 0 | array: 35 |
| $.feasibility.missing_data | 810 | 0 | array: 810 |
| $.feasibility.missing_data[] | 729 | 0 | array: 729 |
| $.feasibility.reason | 810 | 0 | string: 810 |
| $.feasibility.score | 35 | 0 | number: 35 |
| $.feasibility.status | 810 | 0 | string: 810 |
| $.feasibility.traits | 35 | 0 | array: 35 |
| $.feasibility.traits[].owned | 72 | 0 | integer: 72 |
| $.feasibility.traits[].reachable_with_acquisition | 72 | 0 | integer: 72 |
| $.feasibility.traits[].reachable_with_pool | 72 | 0 | integer: 72 |
| $.feasibility.traits[].reachable_with_shop | 72 | 0 | integer: 72 |
| $.feasibility.traits[].required | 72 | 0 | integer: 72 |
| $.feasibility.traits[].satisfied | 72 | 0 | boolean: 72 |
| $.feasibility.traits[].trait | 72 | 0 | string: 72 |
| $.match_id | 810 | 0 | string: 810 |
| $.observed_context | 810 | 0 | object: 810 |
| $.observed_context.evaluation_sequence | 810 | 0 | integer: 810 |
| $.observed_context.gold_available | 810 | 0 | integer: 810 |
| $.phase | 810 | 0 | string: 810 |
| $.pivot_candidate | 810 | 784 | null: 784, object: 26 |
| $.pivot_candidate.identity | 26 | 0 | string: 26 |
| $.pivot_candidate.lifecycle | 26 | 0 | string: 26 |
| $.pivot_candidate.reason | 26 | 0 | string: 26 |
| $.pivot_candidate.source_composition_version | 26 | 0 | integer: 26 |
| $.pivot_candidate.source_direction_anchor_identity | 26 | 0 | string: 26 |
| $.pivot_candidate.target_composition_identity | 26 | 0 | string: 26 |
| $.pivot_candidate.unit_ids | 26 | 0 | array: 26 |
| $.player_id | 810 | 0 | integer: 810 |
| $.reason | 810 | 0 | string: 810 |
| $.round | 810 | 0 | integer: 810 |
| $.schema_version | 810 | 0 | integer: 810 |
| $.sequence | 810 | 0 | integer: 810 |
| $.shop_evidence | 810 | 0 | array: 810 |
| $.shop_evidence[] | 7 | 0 | array: 7 |
| $.shop_evidence[].champion_id | 3379 | 0 | integer: 3379 |
| $.shop_evidence[].copies | 3379 | 0 | integer: 3379 |
| $.shop_evidence[].cost | 3379 | 0 | integer: 3379 |
| $.shop_evidence[].source_sequence | 3379 | 0 | integer: 3379 |
| $.state_ownership | 810 | 0 | string: 810 |
| $.transition | 810 | 801 | null: 801, object: 9 |
| $.transition.destination_composition_identity | 9 | 0 | string: 9 |
| $.transition.destination_direction_anchor_identity | 9 | 0 | string: 9 |
| $.transition.evaluation_sequence | 9 | 0 | integer: 9 |
| $.transition.new_composition_version | 9 | 0 | integer: 9 |
| $.transition.previous_composition_identity | 9 | 9 | null: 9 |
| $.transition.previous_composition_version | 9 | 0 | integer: 9 |
| $.transition.source_direction_anchor_identity | 9 | 0 | string: 9 |
| $.unit_support | 810 | 0 | array: 810 |
| $.unit_support[].carry | 183 | 0 | boolean: 183 |
| $.unit_support[].carry_potential | 8553 | 0 | boolean: 8553 |
| $.unit_support[].champion_id | 8736 | 0 | integer: 8736 |
| $.unit_support[].copies_owned | 8736 | 0 | integer: 8736 |
| $.unit_support[].core | 183 | 0 | boolean: 183 |
| $.unit_support[].core_potential | 8553 | 0 | boolean: 8553 |
| $.unit_support[].cost | 8736 | 0 | integer: 8736 |
| $.unit_support[].highest_star | 8736 | 0 | integer: 8736 |
| $.unit_support[].in_shop | 8553 | 0 | boolean: 8553 |
| $.unit_support[].on_bench | 8553 | 0 | boolean: 8553 |
| $.unit_support[].on_board | 8553 | 0 | boolean: 8553 |
| $.unit_support[].pool_remaining | 8736 | 0 | integer: 8736 |
| $.unit_support[].relation | 8736 | 0 | string: 8736 |
| $.unit_support[].shop_copies | 183 | 0 | integer: 183 |
| $.unit_support[].target_star | 8736 | 0 | integer: 8736 |
| $.unit_support[].traits | 8553 | 0 | array: 8553 |

## Limites de interpretação

A presença e o perfil dos campos são comprovados pela leitura do SQLite. O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado.
A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.
A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.
