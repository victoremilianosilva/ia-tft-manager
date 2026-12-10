<!-- source: audit_cobertura_artefatos.md; part: 4/4 -->
### strategic_direction_pivots

| Campo | Ocorrências | Nulos | Tipos |
|---|---:|---:|---|
| $.action_execution_enabled | 648 | 0 | boolean: 648 |
| $.active_composition | 648 | 440 | null: 440, object: 208 |
| $.active_composition.identity | 208 | 0 | string: 208 |
| $.active_composition.version | 208 | 0 | integer: 208 |
| $.carry_gate | 648 | 0 | object: 648 |
| $.carry_gate.champion_id | 648 | 613 | integer: 35, null: 613 |
| $.carry_gate.cost | 648 | 613 | integer: 35, null: 613 |
| $.carry_gate.eligible | 648 | 613 | boolean: 35, null: 613 |
| $.carry_gate.reason | 648 | 0 | string: 648 |
| $.carry_gate.star | 648 | 613 | integer: 35, null: 613 |
| $.direction_anchor | 648 | 440 | null: 440, object: 208 |
| $.direction_anchor.composition_identity | 208 | 0 | string: 208 |
| $.direction_anchor.composition_version | 208 | 0 | integer: 208 |
| $.direction_anchor.direction | 208 | 0 | string: 208 |
| $.direction_anchor.identity | 208 | 0 | string: 208 |
| $.direction_anchor.lifecycle | 208 | 0 | string: 208 |
| $.direction_anchor.reason | 208 | 0 | string: 208 |
| $.direction_anchor.unit_ids | 208 | 0 | array: 208 |
| $.feasibility | 648 | 0 | object: 648 |
| $.feasibility.blockers | 648 | 0 | array: 648 |
| $.feasibility.blockers[] | 648 | 0 | array: 648 |
| $.feasibility.favorable_evidence | 35 | 0 | array: 35 |
| $.feasibility.missing_data | 648 | 0 | array: 648 |
| $.feasibility.missing_data[] | 208 | 0 | array: 208 |
| $.feasibility.reason | 648 | 0 | string: 648 |
| $.feasibility.score | 35 | 0 | number: 35 |
| $.feasibility.status | 648 | 0 | string: 648 |
| $.feasibility.traits | 35 | 0 | array: 35 |
| $.feasibility.traits[].owned | 78 | 0 | integer: 78 |
| $.feasibility.traits[].reachable_with_acquisition | 78 | 0 | integer: 78 |
| $.feasibility.traits[].reachable_with_pool | 78 | 0 | integer: 78 |
| $.feasibility.traits[].reachable_with_shop | 78 | 0 | integer: 78 |
| $.feasibility.traits[].required | 78 | 0 | integer: 78 |
| $.feasibility.traits[].satisfied | 78 | 0 | boolean: 78 |
| $.feasibility.traits[].trait | 78 | 0 | string: 78 |
| $.match_id | 648 | 0 | string: 648 |
| $.observed_context | 648 | 0 | object: 648 |
| $.observed_context.evaluation_sequence | 648 | 0 | integer: 648 |
| $.observed_context.gold_available | 648 | 0 | integer: 648 |
| $.phase | 648 | 0 | string: 648 |
| $.pivot_candidate | 648 | 623 | null: 623, object: 25 |
| $.pivot_candidate.identity | 25 | 0 | string: 25 |
| $.pivot_candidate.lifecycle | 25 | 0 | string: 25 |
| $.pivot_candidate.reason | 25 | 0 | string: 25 |
| $.pivot_candidate.source_composition_version | 25 | 0 | integer: 25 |
| $.pivot_candidate.source_direction_anchor_identity | 25 | 0 | string: 25 |
| $.pivot_candidate.target_composition_identity | 25 | 0 | string: 25 |
| $.pivot_candidate.unit_ids | 25 | 0 | array: 25 |
| $.player_id | 648 | 0 | integer: 648 |
| $.reason | 648 | 0 | string: 648 |
| $.round | 648 | 0 | integer: 648 |
| $.schema_version | 648 | 0 | integer: 648 |
| $.sequence | 648 | 0 | integer: 648 |
| $.shop_evidence | 648 | 0 | array: 648 |
| $.shop_evidence[] | 4 | 0 | array: 4 |
| $.shop_evidence[].champion_id | 2881 | 0 | integer: 2881 |
| $.shop_evidence[].copies | 2881 | 0 | integer: 2881 |
| $.shop_evidence[].cost | 2881 | 0 | integer: 2881 |
| $.shop_evidence[].source_sequence | 2881 | 0 | integer: 2881 |
| $.state_ownership | 648 | 0 | string: 648 |
| $.transition | 648 | 638 | null: 638, object: 10 |
| $.transition.destination_composition_identity | 10 | 0 | string: 10 |
| $.transition.destination_direction_anchor_identity | 10 | 0 | string: 10 |
| $.transition.evaluation_sequence | 10 | 0 | integer: 10 |
| $.transition.new_composition_version | 10 | 0 | integer: 10 |
| $.transition.previous_composition_identity | 10 | 10 | null: 10 |
| $.transition.previous_composition_version | 10 | 0 | integer: 10 |
| $.transition.source_direction_anchor_identity | 10 | 0 | string: 10 |
| $.unit_support | 648 | 0 | array: 648 |
| $.unit_support[].carry | 174 | 0 | boolean: 174 |
| $.unit_support[].carry_potential | 6106 | 0 | boolean: 6106 |
| $.unit_support[].champion_id | 6280 | 0 | integer: 6280 |
| $.unit_support[].copies_owned | 6280 | 0 | integer: 6280 |
| $.unit_support[].core | 174 | 0 | boolean: 174 |
| $.unit_support[].core_potential | 6106 | 0 | boolean: 6106 |
| $.unit_support[].cost | 6280 | 0 | integer: 6280 |
| $.unit_support[].highest_star | 6280 | 0 | integer: 6280 |
| $.unit_support[].in_shop | 6106 | 0 | boolean: 6106 |
| $.unit_support[].on_bench | 6106 | 0 | boolean: 6106 |
| $.unit_support[].on_board | 6106 | 0 | boolean: 6106 |
| $.unit_support[].pool_remaining | 6280 | 0 | integer: 6280 |
| $.unit_support[].relation | 6280 | 0 | string: 6280 |
| $.unit_support[].shop_copies | 174 | 0 | integer: 174 |
| $.unit_support[].target_star | 6280 | 0 | integer: 6280 |
| $.unit_support[].traits | 6106 | 0 | array: 6106 |

## Limites de interpretação

A presença e o perfil dos campos são comprovados pela leitura do SQLite. O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado.
A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.
A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.
