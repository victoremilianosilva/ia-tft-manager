<!-- source: audit_cobertura_artefatos.md; part: 4/4 -->
### strategic_direction_pivots

| Campo | Ocorrências | Nulos | Tipos |
|---|---:|---:|---|
| $.action_execution_enabled | 711 | 0 | boolean: 711 |
| $.active_composition | 711 | 89 | null: 89, object: 622 |
| $.active_composition.identity | 622 | 0 | string: 622 |
| $.active_composition.version | 622 | 0 | integer: 622 |
| $.carry_gate | 711 | 0 | object: 711 |
| $.carry_gate.available | 711 | 0 | boolean: 711 |
| $.carry_gate.champion_id | 711 | 3 | integer: 708, null: 3 |
| $.carry_gate.cost | 711 | 3 | integer: 708, null: 3 |
| $.carry_gate.eligible | 711 | 0 | boolean: 711 |
| $.carry_gate.reason | 711 | 0 | string: 711 |
| $.carry_gate.star | 711 | 3 | integer: 708, null: 3 |
| $.direction_anchor | 711 | 89 | null: 89, object: 622 |
| $.direction_anchor.composition_identity | 622 | 0 | string: 622 |
| $.direction_anchor.composition_version | 622 | 0 | integer: 622 |
| $.direction_anchor.direction | 622 | 0 | string: 622 |
| $.direction_anchor.identity | 622 | 0 | string: 622 |
| $.direction_anchor.lifecycle | 622 | 0 | string: 622 |
| $.direction_anchor.reason | 622 | 0 | string: 622 |
| $.direction_anchor.unit_ids | 622 | 0 | array: 622 |
| $.feasibility | 711 | 0 | object: 711 |
| $.feasibility.blockers | 711 | 0 | array: 711 |
| $.feasibility.blockers[] | 711 | 0 | array: 711 |
| $.feasibility.favorable_evidence | 46 | 0 | array: 46 |
| $.feasibility.missing_data | 711 | 0 | array: 711 |
| $.feasibility.missing_data[] | 657 | 0 | array: 657 |
| $.feasibility.reason | 711 | 0 | string: 711 |
| $.feasibility.score | 46 | 0 | number: 46 |
| $.feasibility.status | 711 | 0 | string: 711 |
| $.feasibility.traits | 46 | 0 | array: 46 |
| $.feasibility.traits[].owned | 113 | 0 | integer: 113 |
| $.feasibility.traits[].reachable_with_acquisition | 113 | 0 | integer: 113 |
| $.feasibility.traits[].reachable_with_pool | 113 | 0 | integer: 113 |
| $.feasibility.traits[].reachable_with_shop | 113 | 0 | integer: 113 |
| $.feasibility.traits[].required | 113 | 0 | integer: 113 |
| $.feasibility.traits[].satisfied | 113 | 0 | boolean: 113 |
| $.feasibility.traits[].trait | 113 | 0 | string: 113 |
| $.match_id | 711 | 0 | string: 711 |
| $.observed_context | 711 | 0 | object: 711 |
| $.observed_context.evaluation_sequence | 711 | 0 | integer: 711 |
| $.observed_context.gold_available | 711 | 0 | integer: 711 |
| $.phase | 711 | 0 | string: 711 |
| $.pivot_candidate | 711 | 677 | null: 677, object: 34 |
| $.pivot_candidate.identity | 34 | 0 | string: 34 |
| $.pivot_candidate.lifecycle | 34 | 0 | string: 34 |
| $.pivot_candidate.reason | 34 | 0 | string: 34 |
| $.pivot_candidate.source_composition_version | 34 | 0 | integer: 34 |
| $.pivot_candidate.source_direction_anchor_identity | 34 | 0 | string: 34 |
| $.pivot_candidate.target_composition_identity | 34 | 0 | string: 34 |
| $.pivot_candidate.unit_ids | 34 | 0 | array: 34 |
| $.player_id | 711 | 0 | integer: 711 |
| $.reason | 711 | 0 | string: 711 |
| $.round | 711 | 0 | integer: 711 |
| $.schema_version | 711 | 0 | integer: 711 |
| $.sequence | 711 | 0 | integer: 711 |
| $.shop_evidence | 711 | 0 | array: 711 |
| $.shop_evidence[] | 18 | 0 | array: 18 |
| $.shop_evidence[].champion_id | 2939 | 0 | integer: 2939 |
| $.shop_evidence[].copies | 2939 | 0 | integer: 2939 |
| $.shop_evidence[].cost | 2939 | 0 | integer: 2939 |
| $.shop_evidence[].source_sequence | 2939 | 0 | integer: 2939 |
| $.state_ownership | 711 | 0 | string: 711 |
| $.transition | 711 | 699 | null: 699, object: 12 |
| $.transition.destination_composition_identity | 12 | 0 | string: 12 |
| $.transition.destination_direction_anchor_identity | 12 | 0 | string: 12 |
| $.transition.evaluation_sequence | 12 | 0 | integer: 12 |
| $.transition.new_composition_version | 12 | 0 | integer: 12 |
| $.transition.previous_composition_identity | 12 | 12 | null: 12 |
| $.transition.previous_composition_version | 12 | 0 | integer: 12 |
| $.transition.source_direction_anchor_identity | 12 | 0 | string: 12 |
| $.unit_support | 711 | 0 | array: 711 |
| $.unit_support[].carry | 271 | 0 | boolean: 271 |
| $.unit_support[].carry_potential | 7236 | 0 | boolean: 7236 |
| $.unit_support[].champion_id | 7507 | 0 | integer: 7507 |
| $.unit_support[].copies_owned | 7507 | 0 | integer: 7507 |
| $.unit_support[].core | 271 | 0 | boolean: 271 |
| $.unit_support[].core_potential | 7236 | 0 | boolean: 7236 |
| $.unit_support[].cost | 7507 | 0 | integer: 7507 |
| $.unit_support[].highest_star | 7507 | 0 | integer: 7507 |
| $.unit_support[].in_shop | 7236 | 0 | boolean: 7236 |
| $.unit_support[].on_bench | 7236 | 0 | boolean: 7236 |
| $.unit_support[].on_board | 7236 | 0 | boolean: 7236 |
| $.unit_support[].pool_remaining | 7507 | 0 | integer: 7507 |
| $.unit_support[].relation | 7507 | 0 | string: 7507 |
| $.unit_support[].shop_copies | 271 | 0 | integer: 271 |
| $.unit_support[].target_star | 7507 | 0 | integer: 7507 |
| $.unit_support[].traits | 7236 | 0 | array: 7236 |

## Limites de interpretação

A presença e o perfil dos campos são comprovados pela leitura do SQLite. O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado.
A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.
A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.
