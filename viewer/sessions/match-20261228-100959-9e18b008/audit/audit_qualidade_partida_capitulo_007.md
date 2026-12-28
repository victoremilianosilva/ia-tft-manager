<!-- source: audit_cobertura_artefatos.md; part: 4/4 -->
### strategic_direction_pivots

| Campo | Ocorrências | Nulos | Tipos |
|---|---:|---:|---|
| $.action_execution_enabled | 774 | 0 | boolean: 774 |
| $.active_composition | 774 | 117 | null: 117, object: 657 |
| $.active_composition.identity | 657 | 0 | string: 657 |
| $.active_composition.version | 657 | 0 | integer: 657 |
| $.carry_gate | 774 | 0 | object: 774 |
| $.carry_gate.available | 774 | 0 | boolean: 774 |
| $.carry_gate.champion_id | 774 | 4 | integer: 770, null: 4 |
| $.carry_gate.cost | 774 | 4 | integer: 770, null: 4 |
| $.carry_gate.eligible | 774 | 0 | boolean: 774 |
| $.carry_gate.reason | 774 | 0 | string: 774 |
| $.carry_gate.star | 774 | 4 | integer: 770, null: 4 |
| $.direction_anchor | 774 | 117 | null: 117, object: 657 |
| $.direction_anchor.composition_identity | 657 | 0 | string: 657 |
| $.direction_anchor.composition_version | 657 | 0 | integer: 657 |
| $.direction_anchor.direction | 657 | 0 | string: 657 |
| $.direction_anchor.identity | 657 | 0 | string: 657 |
| $.direction_anchor.lifecycle | 657 | 0 | string: 657 |
| $.direction_anchor.reason | 657 | 0 | string: 657 |
| $.direction_anchor.unit_ids | 657 | 0 | array: 657 |
| $.feasibility | 774 | 0 | object: 774 |
| $.feasibility.blockers | 774 | 0 | array: 774 |
| $.feasibility.blockers[] | 774 | 0 | array: 774 |
| $.feasibility.favorable_evidence | 39 | 0 | array: 39 |
| $.feasibility.missing_data | 774 | 0 | array: 774 |
| $.feasibility.missing_data[] | 696 | 0 | array: 696 |
| $.feasibility.reason | 774 | 0 | string: 774 |
| $.feasibility.score | 39 | 0 | number: 39 |
| $.feasibility.status | 774 | 0 | string: 774 |
| $.feasibility.traits | 39 | 0 | array: 39 |
| $.feasibility.traits[].owned | 68 | 0 | integer: 68 |
| $.feasibility.traits[].reachable_with_acquisition | 68 | 0 | integer: 68 |
| $.feasibility.traits[].reachable_with_pool | 68 | 0 | integer: 68 |
| $.feasibility.traits[].reachable_with_shop | 68 | 0 | integer: 68 |
| $.feasibility.traits[].required | 68 | 0 | integer: 68 |
| $.feasibility.traits[].satisfied | 68 | 0 | boolean: 68 |
| $.feasibility.traits[].trait | 68 | 0 | string: 68 |
| $.match_id | 774 | 0 | string: 774 |
| $.observed_context | 774 | 0 | object: 774 |
| $.observed_context.evaluation_sequence | 774 | 0 | integer: 774 |
| $.observed_context.gold_available | 774 | 0 | integer: 774 |
| $.phase | 774 | 0 | string: 774 |
| $.pivot_candidate | 774 | 744 | null: 744, object: 30 |
| $.pivot_candidate.identity | 30 | 0 | string: 30 |
| $.pivot_candidate.lifecycle | 30 | 0 | string: 30 |
| $.pivot_candidate.reason | 30 | 0 | string: 30 |
| $.pivot_candidate.source_composition_version | 30 | 0 | integer: 30 |
| $.pivot_candidate.source_direction_anchor_identity | 30 | 0 | string: 30 |
| $.pivot_candidate.target_composition_identity | 30 | 0 | string: 30 |
| $.pivot_candidate.unit_ids | 30 | 0 | array: 30 |
| $.player_id | 774 | 0 | integer: 774 |
| $.reason | 774 | 0 | string: 774 |
| $.round | 774 | 0 | integer: 774 |
| $.schema_version | 774 | 0 | integer: 774 |
| $.sequence | 774 | 0 | integer: 774 |
| $.shop_evidence | 774 | 0 | array: 774 |
| $.shop_evidence[] | 14 | 0 | array: 14 |
| $.shop_evidence[].champion_id | 3194 | 0 | integer: 3194 |
| $.shop_evidence[].copies | 3194 | 0 | integer: 3194 |
| $.shop_evidence[].cost | 3194 | 0 | integer: 3194 |
| $.shop_evidence[].source_sequence | 3194 | 0 | integer: 3194 |
| $.state_ownership | 774 | 0 | string: 774 |
| $.transition | 774 | 765 | null: 765, object: 9 |
| $.transition.destination_composition_identity | 9 | 0 | string: 9 |
| $.transition.destination_direction_anchor_identity | 9 | 0 | string: 9 |
| $.transition.evaluation_sequence | 9 | 0 | integer: 9 |
| $.transition.new_composition_version | 9 | 0 | integer: 9 |
| $.transition.previous_composition_identity | 9 | 9 | null: 9 |
| $.transition.previous_composition_version | 9 | 0 | integer: 9 |
| $.transition.source_direction_anchor_identity | 9 | 0 | string: 9 |
| $.unit_support | 774 | 0 | array: 774 |
| $.unit_support[].carry | 196 | 0 | boolean: 196 |
| $.unit_support[].carry_potential | 8095 | 0 | boolean: 8095 |
| $.unit_support[].champion_id | 8291 | 0 | integer: 8291 |
| $.unit_support[].copies_owned | 8291 | 0 | integer: 8291 |
| $.unit_support[].core | 196 | 0 | boolean: 196 |
| $.unit_support[].core_potential | 8095 | 0 | boolean: 8095 |
| $.unit_support[].cost | 8291 | 0 | integer: 8291 |
| $.unit_support[].highest_star | 8291 | 0 | integer: 8291 |
| $.unit_support[].in_shop | 8095 | 0 | boolean: 8095 |
| $.unit_support[].on_bench | 8095 | 0 | boolean: 8095 |
| $.unit_support[].on_board | 8095 | 0 | boolean: 8095 |
| $.unit_support[].pool_remaining | 8291 | 0 | integer: 8291 |
| $.unit_support[].relation | 8291 | 0 | string: 8291 |
| $.unit_support[].shop_copies | 196 | 0 | integer: 196 |
| $.unit_support[].target_star | 8291 | 0 | integer: 8291 |
| $.unit_support[].traits | 8095 | 0 | array: 8095 |

## Limites de interpretação

A presença e o perfil dos campos são comprovados pela leitura do SQLite. O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado.
A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.
A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.
