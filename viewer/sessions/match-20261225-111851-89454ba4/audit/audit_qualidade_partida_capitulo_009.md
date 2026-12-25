<!-- source: audit_cobertura_artefatos.md; part: 4/4 -->
### strategic_direction_pivots

| Campo | Ocorrências | Nulos | Tipos |
|---|---:|---:|---|
| $.action_execution_enabled | 1181 | 0 | boolean: 1181 |
| $.active_composition | 1181 | 13 | null: 13, object: 1168 |
| $.active_composition.identity | 1168 | 0 | string: 1168 |
| $.active_composition.version | 1168 | 0 | integer: 1168 |
| $.carry_gate | 1181 | 0 | object: 1181 |
| $.carry_gate.available | 1181 | 0 | boolean: 1181 |
| $.carry_gate.champion_id | 1181 | 9 | integer: 1172, null: 9 |
| $.carry_gate.cost | 1181 | 9 | integer: 1172, null: 9 |
| $.carry_gate.eligible | 1181 | 0 | boolean: 1181 |
| $.carry_gate.reason | 1181 | 0 | string: 1181 |
| $.carry_gate.star | 1181 | 9 | integer: 1172, null: 9 |
| $.direction_anchor | 1181 | 13 | null: 13, object: 1168 |
| $.direction_anchor.composition_identity | 1168 | 0 | string: 1168 |
| $.direction_anchor.composition_version | 1168 | 0 | integer: 1168 |
| $.direction_anchor.direction | 1168 | 0 | string: 1168 |
| $.direction_anchor.identity | 1168 | 0 | string: 1168 |
| $.direction_anchor.lifecycle | 1168 | 0 | string: 1168 |
| $.direction_anchor.reason | 1168 | 0 | string: 1168 |
| $.direction_anchor.unit_ids | 1168 | 0 | array: 1168 |
| $.feasibility | 1181 | 0 | object: 1181 |
| $.feasibility.blockers | 1181 | 0 | array: 1181 |
| $.feasibility.blockers[] | 1181 | 0 | array: 1181 |
| $.feasibility.favorable_evidence | 187 | 0 | array: 187 |
| $.feasibility.missing_data | 1181 | 0 | array: 1181 |
| $.feasibility.missing_data[] | 1168 | 0 | array: 1168 |
| $.feasibility.reason | 1181 | 0 | string: 1181 |
| $.feasibility.score | 187 | 0 | number: 187 |
| $.feasibility.status | 1181 | 0 | string: 1181 |
| $.feasibility.traits | 187 | 0 | array: 187 |
| $.feasibility.traits[].owned | 476 | 0 | integer: 476 |
| $.feasibility.traits[].reachable_with_acquisition | 476 | 0 | integer: 476 |
| $.feasibility.traits[].reachable_with_pool | 476 | 0 | integer: 476 |
| $.feasibility.traits[].reachable_with_shop | 476 | 0 | integer: 476 |
| $.feasibility.traits[].required | 476 | 0 | integer: 476 |
| $.feasibility.traits[].satisfied | 476 | 0 | boolean: 476 |
| $.feasibility.traits[].trait | 476 | 0 | string: 476 |
| $.match_id | 1181 | 0 | string: 1181 |
| $.observed_context | 1181 | 0 | object: 1181 |
| $.observed_context.evaluation_sequence | 1181 | 0 | integer: 1181 |
| $.observed_context.gold_available | 1181 | 0 | integer: 1181 |
| $.phase | 1181 | 0 | string: 1181 |
| $.pivot_candidate | 1181 | 1034 | null: 1034, object: 147 |
| $.pivot_candidate.identity | 147 | 0 | string: 147 |
| $.pivot_candidate.lifecycle | 147 | 0 | string: 147 |
| $.pivot_candidate.reason | 147 | 0 | string: 147 |
| $.pivot_candidate.source_composition_version | 147 | 0 | integer: 147 |
| $.pivot_candidate.source_direction_anchor_identity | 147 | 0 | string: 147 |
| $.pivot_candidate.target_composition_identity | 147 | 0 | string: 147 |
| $.pivot_candidate.unit_ids | 147 | 0 | array: 147 |
| $.player_id | 1181 | 0 | integer: 1181 |
| $.reason | 1181 | 0 | string: 1181 |
| $.round | 1181 | 0 | integer: 1181 |
| $.schema_version | 1181 | 0 | integer: 1181 |
| $.sequence | 1181 | 0 | integer: 1181 |
| $.shop_evidence | 1181 | 0 | array: 1181 |
| $.shop_evidence[] | 71 | 0 | array: 71 |
| $.shop_evidence[].champion_id | 4766 | 0 | integer: 4766 |
| $.shop_evidence[].copies | 4766 | 0 | integer: 4766 |
| $.shop_evidence[].cost | 4766 | 0 | integer: 4766 |
| $.shop_evidence[].source_sequence | 4766 | 0 | integer: 4766 |
| $.state_ownership | 1181 | 0 | string: 1181 |
| $.transition | 1181 | 1141 | null: 1141, object: 40 |
| $.transition.destination_composition_identity | 40 | 0 | string: 40 |
| $.transition.destination_direction_anchor_identity | 40 | 0 | string: 40 |
| $.transition.evaluation_sequence | 40 | 0 | integer: 40 |
| $.transition.new_composition_version | 40 | 0 | integer: 40 |
| $.transition.previous_composition_identity | 40 | 40 | null: 40 |
| $.transition.previous_composition_version | 40 | 0 | integer: 40 |
| $.transition.source_direction_anchor_identity | 40 | 0 | string: 40 |
| $.unit_support | 1181 | 0 | array: 1181 |
| $.unit_support[].carry | 1227 | 0 | boolean: 1227 |
| $.unit_support[].carry_potential | 8495 | 0 | boolean: 8495 |
| $.unit_support[].champion_id | 9722 | 0 | integer: 9722 |
| $.unit_support[].copies_owned | 9722 | 0 | integer: 9722 |
| $.unit_support[].core | 1227 | 0 | boolean: 1227 |
| $.unit_support[].core_potential | 8495 | 0 | boolean: 8495 |
| $.unit_support[].cost | 9722 | 0 | integer: 9722 |
| $.unit_support[].highest_star | 9722 | 0 | integer: 9722 |
| $.unit_support[].in_shop | 8495 | 0 | boolean: 8495 |
| $.unit_support[].on_bench | 8495 | 0 | boolean: 8495 |
| $.unit_support[].on_board | 8495 | 0 | boolean: 8495 |
| $.unit_support[].pool_remaining | 9722 | 0 | integer: 9722 |
| $.unit_support[].relation | 9722 | 0 | string: 9722 |
| $.unit_support[].shop_copies | 1227 | 0 | integer: 1227 |
| $.unit_support[].target_star | 9722 | 0 | integer: 9722 |
| $.unit_support[].traits | 8495 | 0 | array: 8495 |

## Limites de interpretação

A presença e o perfil dos campos são comprovados pela leitura do SQLite. O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado.
A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.
A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.
