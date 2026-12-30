<!-- source: audit_cobertura_artefatos.md; part: 4/4 -->
### strategic_direction_pivots

| Campo | Ocorrências | Nulos | Tipos |
|---|---:|---:|---|
| $.action_execution_enabled | 790 | 0 | boolean: 790 |
| $.active_composition | 790 | 90 | null: 90, object: 700 |
| $.active_composition.identity | 700 | 0 | string: 700 |
| $.active_composition.version | 700 | 0 | integer: 700 |
| $.carry_gate | 790 | 0 | object: 790 |
| $.carry_gate.available | 790 | 0 | boolean: 790 |
| $.carry_gate.champion_id | 790 | 11 | integer: 779, null: 11 |
| $.carry_gate.cost | 790 | 11 | integer: 779, null: 11 |
| $.carry_gate.eligible | 790 | 0 | boolean: 790 |
| $.carry_gate.reason | 790 | 0 | string: 790 |
| $.carry_gate.star | 790 | 11 | integer: 779, null: 11 |
| $.direction_anchor | 790 | 90 | null: 90, object: 700 |
| $.direction_anchor.composition_identity | 700 | 0 | string: 700 |
| $.direction_anchor.composition_version | 700 | 0 | integer: 700 |
| $.direction_anchor.direction | 700 | 0 | string: 700 |
| $.direction_anchor.identity | 700 | 0 | string: 700 |
| $.direction_anchor.lifecycle | 700 | 0 | string: 700 |
| $.direction_anchor.reason | 700 | 0 | string: 700 |
| $.direction_anchor.unit_ids | 700 | 0 | array: 700 |
| $.feasibility | 790 | 0 | object: 790 |
| $.feasibility.blockers | 790 | 0 | array: 790 |
| $.feasibility.blockers[] | 790 | 0 | array: 790 |
| $.feasibility.favorable_evidence | 71 | 0 | array: 71 |
| $.feasibility.missing_data | 790 | 0 | array: 790 |
| $.feasibility.missing_data[] | 726 | 0 | array: 726 |
| $.feasibility.reason | 790 | 0 | string: 790 |
| $.feasibility.score | 71 | 0 | number: 71 |
| $.feasibility.status | 790 | 0 | string: 790 |
| $.feasibility.traits | 71 | 0 | array: 71 |
| $.feasibility.traits[].owned | 180 | 0 | integer: 180 |
| $.feasibility.traits[].reachable_with_acquisition | 180 | 0 | integer: 180 |
| $.feasibility.traits[].reachable_with_pool | 180 | 0 | integer: 180 |
| $.feasibility.traits[].reachable_with_shop | 180 | 0 | integer: 180 |
| $.feasibility.traits[].required | 180 | 0 | integer: 180 |
| $.feasibility.traits[].satisfied | 180 | 0 | boolean: 180 |
| $.feasibility.traits[].trait | 180 | 0 | string: 180 |
| $.match_id | 790 | 0 | string: 790 |
| $.observed_context | 790 | 0 | object: 790 |
| $.observed_context.evaluation_sequence | 790 | 0 | integer: 790 |
| $.observed_context.gold_available | 790 | 0 | integer: 790 |
| $.phase | 790 | 0 | string: 790 |
| $.pivot_candidate | 790 | 738 | null: 738, object: 52 |
| $.pivot_candidate.identity | 52 | 0 | string: 52 |
| $.pivot_candidate.lifecycle | 52 | 0 | string: 52 |
| $.pivot_candidate.reason | 52 | 0 | string: 52 |
| $.pivot_candidate.source_composition_version | 52 | 0 | integer: 52 |
| $.pivot_candidate.source_direction_anchor_identity | 52 | 0 | string: 52 |
| $.pivot_candidate.target_composition_identity | 52 | 0 | string: 52 |
| $.pivot_candidate.unit_ids | 52 | 0 | array: 52 |
| $.player_id | 790 | 0 | integer: 790 |
| $.reason | 790 | 0 | string: 790 |
| $.round | 790 | 0 | integer: 790 |
| $.schema_version | 790 | 0 | integer: 790 |
| $.sequence | 790 | 0 | integer: 790 |
| $.shop_evidence | 790 | 0 | array: 790 |
| $.shop_evidence[] | 22 | 0 | array: 22 |
| $.shop_evidence[].champion_id | 3169 | 0 | integer: 3169 |
| $.shop_evidence[].copies | 3169 | 0 | integer: 3169 |
| $.shop_evidence[].cost | 3169 | 0 | integer: 3169 |
| $.shop_evidence[].source_sequence | 3169 | 0 | integer: 3169 |
| $.state_ownership | 790 | 0 | string: 790 |
| $.transition | 790 | 771 | null: 771, object: 19 |
| $.transition.destination_composition_identity | 19 | 0 | string: 19 |
| $.transition.destination_direction_anchor_identity | 19 | 0 | string: 19 |
| $.transition.evaluation_sequence | 19 | 0 | integer: 19 |
| $.transition.new_composition_version | 19 | 0 | integer: 19 |
| $.transition.previous_composition_identity | 19 | 19 | null: 19 |
| $.transition.previous_composition_version | 19 | 0 | integer: 19 |
| $.transition.source_direction_anchor_identity | 19 | 0 | string: 19 |
| $.unit_support | 790 | 0 | array: 790 |
| $.unit_support[].carry | 464 | 0 | boolean: 464 |
| $.unit_support[].carry_potential | 8026 | 0 | boolean: 8026 |
| $.unit_support[].champion_id | 8490 | 0 | integer: 8490 |
| $.unit_support[].copies_owned | 8490 | 0 | integer: 8490 |
| $.unit_support[].core | 464 | 0 | boolean: 464 |
| $.unit_support[].core_potential | 8026 | 0 | boolean: 8026 |
| $.unit_support[].cost | 8490 | 0 | integer: 8490 |
| $.unit_support[].highest_star | 8490 | 0 | integer: 8490 |
| $.unit_support[].in_shop | 8026 | 0 | boolean: 8026 |
| $.unit_support[].on_bench | 8026 | 0 | boolean: 8026 |
| $.unit_support[].on_board | 8026 | 0 | boolean: 8026 |
| $.unit_support[].pool_remaining | 8490 | 0 | integer: 8490 |
| $.unit_support[].relation | 8490 | 0 | string: 8490 |
| $.unit_support[].shop_copies | 464 | 0 | integer: 464 |
| $.unit_support[].target_star | 8490 | 0 | integer: 8490 |
| $.unit_support[].traits | 8026 | 0 | array: 8026 |

## Limites de interpretação

A presença e o perfil dos campos são comprovados pela leitura do SQLite. O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado.
A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.
A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.
