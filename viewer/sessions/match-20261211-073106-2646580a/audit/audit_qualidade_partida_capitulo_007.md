<!-- source: audit_cobertura_artefatos.md; part: 4/4 -->
### strategic_direction_pivots

| Campo | Ocorrências | Nulos | Tipos |
|---|---:|---:|---|
| $.action_execution_enabled | 564 | 0 | boolean: 564 |
| $.active_composition | 564 | 385 | null: 385, object: 179 |
| $.active_composition.identity | 179 | 0 | string: 179 |
| $.active_composition.version | 179 | 0 | integer: 179 |
| $.carry_gate | 564 | 0 | object: 564 |
| $.carry_gate.champion_id | 564 | 529 | integer: 35, null: 529 |
| $.carry_gate.cost | 564 | 529 | integer: 35, null: 529 |
| $.carry_gate.eligible | 564 | 529 | boolean: 35, null: 529 |
| $.carry_gate.reason | 564 | 0 | string: 564 |
| $.carry_gate.star | 564 | 529 | integer: 35, null: 529 |
| $.direction_anchor | 564 | 385 | null: 385, object: 179 |
| $.direction_anchor.composition_identity | 179 | 0 | string: 179 |
| $.direction_anchor.composition_version | 179 | 0 | integer: 179 |
| $.direction_anchor.direction | 179 | 0 | string: 179 |
| $.direction_anchor.identity | 179 | 0 | string: 179 |
| $.direction_anchor.lifecycle | 179 | 0 | string: 179 |
| $.direction_anchor.reason | 179 | 0 | string: 179 |
| $.direction_anchor.unit_ids | 179 | 0 | array: 179 |
| $.feasibility | 564 | 0 | object: 564 |
| $.feasibility.blockers | 564 | 0 | array: 564 |
| $.feasibility.blockers[] | 564 | 0 | array: 564 |
| $.feasibility.favorable_evidence | 35 | 0 | array: 35 |
| $.feasibility.missing_data | 564 | 0 | array: 564 |
| $.feasibility.missing_data[] | 179 | 0 | array: 179 |
| $.feasibility.reason | 564 | 0 | string: 564 |
| $.feasibility.score | 35 | 0 | number: 35 |
| $.feasibility.status | 564 | 0 | string: 564 |
| $.feasibility.traits | 35 | 0 | array: 35 |
| $.feasibility.traits[].owned | 69 | 0 | integer: 69 |
| $.feasibility.traits[].reachable_with_acquisition | 69 | 0 | integer: 69 |
| $.feasibility.traits[].reachable_with_pool | 69 | 0 | integer: 69 |
| $.feasibility.traits[].reachable_with_shop | 69 | 0 | integer: 69 |
| $.feasibility.traits[].required | 69 | 0 | integer: 69 |
| $.feasibility.traits[].satisfied | 69 | 0 | boolean: 69 |
| $.feasibility.traits[].trait | 69 | 0 | string: 69 |
| $.match_id | 564 | 0 | string: 564 |
| $.observed_context | 564 | 0 | object: 564 |
| $.observed_context.evaluation_sequence | 564 | 0 | integer: 564 |
| $.observed_context.gold_available | 564 | 0 | integer: 564 |
| $.phase | 564 | 0 | string: 564 |
| $.pivot_candidate | 564 | 538 | null: 538, object: 26 |
| $.pivot_candidate.identity | 26 | 0 | string: 26 |
| $.pivot_candidate.lifecycle | 26 | 0 | string: 26 |
| $.pivot_candidate.reason | 26 | 0 | string: 26 |
| $.pivot_candidate.source_composition_version | 26 | 0 | integer: 26 |
| $.pivot_candidate.source_direction_anchor_identity | 26 | 0 | string: 26 |
| $.pivot_candidate.target_composition_identity | 26 | 0 | string: 26 |
| $.pivot_candidate.unit_ids | 26 | 0 | array: 26 |
| $.player_id | 564 | 0 | integer: 564 |
| $.reason | 564 | 0 | string: 564 |
| $.round | 564 | 0 | integer: 564 |
| $.schema_version | 564 | 0 | integer: 564 |
| $.sequence | 564 | 0 | integer: 564 |
| $.shop_evidence | 564 | 0 | array: 564 |
| $.shop_evidence[] | 7 | 0 | array: 7 |
| $.shop_evidence[].champion_id | 2504 | 0 | integer: 2504 |
| $.shop_evidence[].copies | 2504 | 0 | integer: 2504 |
| $.shop_evidence[].cost | 2504 | 0 | integer: 2504 |
| $.shop_evidence[].source_sequence | 2504 | 0 | integer: 2504 |
| $.state_ownership | 564 | 0 | string: 564 |
| $.transition | 564 | 555 | null: 555, object: 9 |
| $.transition.destination_composition_identity | 9 | 0 | string: 9 |
| $.transition.destination_direction_anchor_identity | 9 | 0 | string: 9 |
| $.transition.evaluation_sequence | 9 | 0 | integer: 9 |
| $.transition.new_composition_version | 9 | 0 | integer: 9 |
| $.transition.previous_composition_identity | 9 | 9 | null: 9 |
| $.transition.previous_composition_version | 9 | 0 | integer: 9 |
| $.transition.source_direction_anchor_identity | 9 | 0 | string: 9 |
| $.unit_support | 564 | 0 | array: 564 |
| $.unit_support[].carry | 164 | 0 | boolean: 164 |
| $.unit_support[].carry_potential | 4063 | 0 | boolean: 4063 |
| $.unit_support[].champion_id | 4227 | 0 | integer: 4227 |
| $.unit_support[].copies_owned | 4227 | 0 | integer: 4227 |
| $.unit_support[].core | 164 | 0 | boolean: 164 |
| $.unit_support[].core_potential | 4063 | 0 | boolean: 4063 |
| $.unit_support[].cost | 4227 | 0 | integer: 4227 |
| $.unit_support[].highest_star | 4227 | 0 | integer: 4227 |
| $.unit_support[].in_shop | 4063 | 0 | boolean: 4063 |
| $.unit_support[].on_bench | 4063 | 0 | boolean: 4063 |
| $.unit_support[].on_board | 4063 | 0 | boolean: 4063 |
| $.unit_support[].pool_remaining | 4227 | 0 | integer: 4227 |
| $.unit_support[].relation | 4227 | 0 | string: 4227 |
| $.unit_support[].shop_copies | 164 | 0 | integer: 164 |
| $.unit_support[].target_star | 4227 | 0 | integer: 4227 |
| $.unit_support[].traits | 4063 | 0 | array: 4063 |

## Limites de interpretação

A presença e o perfil dos campos são comprovados pela leitura do SQLite. O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado.
A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.
A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.
