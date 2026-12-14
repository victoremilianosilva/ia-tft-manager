<!-- source: audit_cobertura_artefatos.md; part: 4/4 -->
### strategic_direction_pivots

| Campo | Ocorrências | Nulos | Tipos |
|---|---:|---:|---|
| $.action_execution_enabled | 815 | 0 | boolean: 815 |
| $.active_composition | 815 | 165 | null: 165, object: 650 |
| $.active_composition.identity | 650 | 0 | string: 650 |
| $.active_composition.version | 650 | 0 | integer: 650 |
| $.carry_gate | 815 | 0 | object: 815 |
| $.carry_gate.available | 815 | 0 | boolean: 815 |
| $.carry_gate.champion_id | 815 | 11 | integer: 804, null: 11 |
| $.carry_gate.cost | 815 | 11 | integer: 804, null: 11 |
| $.carry_gate.eligible | 815 | 0 | boolean: 815 |
| $.carry_gate.reason | 815 | 0 | string: 815 |
| $.carry_gate.star | 815 | 11 | integer: 804, null: 11 |
| $.direction_anchor | 815 | 165 | null: 165, object: 650 |
| $.direction_anchor.composition_identity | 650 | 0 | string: 650 |
| $.direction_anchor.composition_version | 650 | 0 | integer: 650 |
| $.direction_anchor.direction | 650 | 0 | string: 650 |
| $.direction_anchor.identity | 650 | 0 | string: 650 |
| $.direction_anchor.lifecycle | 650 | 0 | string: 650 |
| $.direction_anchor.reason | 650 | 0 | string: 650 |
| $.direction_anchor.unit_ids | 650 | 0 | array: 650 |
| $.feasibility | 815 | 0 | object: 815 |
| $.feasibility.blockers | 815 | 0 | array: 815 |
| $.feasibility.blockers[] | 815 | 0 | array: 815 |
| $.feasibility.favorable_evidence | 28 | 0 | array: 28 |
| $.feasibility.missing_data | 815 | 0 | array: 815 |
| $.feasibility.missing_data[] | 705 | 0 | array: 705 |
| $.feasibility.reason | 815 | 0 | string: 815 |
| $.feasibility.score | 28 | 0 | number: 28 |
| $.feasibility.status | 815 | 0 | string: 815 |
| $.feasibility.traits | 28 | 0 | array: 28 |
| $.feasibility.traits[].owned | 71 | 0 | integer: 71 |
| $.feasibility.traits[].reachable_with_acquisition | 71 | 0 | integer: 71 |
| $.feasibility.traits[].reachable_with_pool | 71 | 0 | integer: 71 |
| $.feasibility.traits[].reachable_with_shop | 71 | 0 | integer: 71 |
| $.feasibility.traits[].required | 71 | 0 | integer: 71 |
| $.feasibility.traits[].satisfied | 71 | 0 | boolean: 71 |
| $.feasibility.traits[].trait | 71 | 0 | string: 71 |
| $.match_id | 815 | 0 | string: 815 |
| $.observed_context | 815 | 0 | object: 815 |
| $.observed_context.evaluation_sequence | 815 | 0 | integer: 815 |
| $.observed_context.gold_available | 815 | 0 | integer: 815 |
| $.phase | 815 | 0 | string: 815 |
| $.pivot_candidate | 815 | 790 | null: 790, object: 25 |
| $.pivot_candidate.identity | 25 | 0 | string: 25 |
| $.pivot_candidate.lifecycle | 25 | 0 | string: 25 |
| $.pivot_candidate.reason | 25 | 0 | string: 25 |
| $.pivot_candidate.source_composition_version | 25 | 0 | integer: 25 |
| $.pivot_candidate.source_direction_anchor_identity | 25 | 0 | string: 25 |
| $.pivot_candidate.target_composition_identity | 25 | 0 | string: 25 |
| $.pivot_candidate.unit_ids | 25 | 0 | array: 25 |
| $.player_id | 815 | 0 | integer: 815 |
| $.reason | 815 | 0 | string: 815 |
| $.round | 815 | 0 | integer: 815 |
| $.schema_version | 815 | 0 | integer: 815 |
| $.sequence | 815 | 0 | integer: 815 |
| $.shop_evidence | 815 | 0 | array: 815 |
| $.shop_evidence[] | 5 | 0 | array: 5 |
| $.shop_evidence[].champion_id | 3598 | 0 | integer: 3598 |
| $.shop_evidence[].copies | 3598 | 0 | integer: 3598 |
| $.shop_evidence[].cost | 3598 | 0 | integer: 3598 |
| $.shop_evidence[].source_sequence | 3598 | 0 | integer: 3598 |
| $.state_ownership | 815 | 0 | string: 815 |
| $.transition | 815 | 812 | null: 812, object: 3 |
| $.transition.destination_composition_identity | 3 | 0 | string: 3 |
| $.transition.destination_direction_anchor_identity | 3 | 0 | string: 3 |
| $.transition.evaluation_sequence | 3 | 0 | integer: 3 |
| $.transition.new_composition_version | 3 | 0 | integer: 3 |
| $.transition.previous_composition_identity | 3 | 3 | null: 3 |
| $.transition.previous_composition_version | 3 | 0 | integer: 3 |
| $.transition.source_direction_anchor_identity | 3 | 0 | string: 3 |
| $.unit_support | 815 | 0 | array: 815 |
| $.unit_support[].carry | 180 | 0 | boolean: 180 |
| $.unit_support[].carry_potential | 7852 | 0 | boolean: 7852 |
| $.unit_support[].champion_id | 8032 | 0 | integer: 8032 |
| $.unit_support[].copies_owned | 8032 | 0 | integer: 8032 |
| $.unit_support[].core | 180 | 0 | boolean: 180 |
| $.unit_support[].core_potential | 7852 | 0 | boolean: 7852 |
| $.unit_support[].cost | 8032 | 0 | integer: 8032 |
| $.unit_support[].highest_star | 8032 | 0 | integer: 8032 |
| $.unit_support[].in_shop | 7852 | 0 | boolean: 7852 |
| $.unit_support[].on_bench | 7852 | 0 | boolean: 7852 |
| $.unit_support[].on_board | 7852 | 0 | boolean: 7852 |
| $.unit_support[].pool_remaining | 8032 | 0 | integer: 8032 |
| $.unit_support[].relation | 8032 | 0 | string: 8032 |
| $.unit_support[].shop_copies | 180 | 0 | integer: 180 |
| $.unit_support[].target_star | 8032 | 0 | integer: 8032 |
| $.unit_support[].traits | 7852 | 0 | array: 7852 |

## Limites de interpretação

A presença e o perfil dos campos são comprovados pela leitura do SQLite. O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado.
A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.
A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.
