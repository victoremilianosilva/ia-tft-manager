<!-- source: audit_cobertura_artefatos.md; part: 4/4 -->
### strategic_direction_pivots

| Campo | Ocorrências | Nulos | Tipos |
|---|---:|---:|---|
| $.action_execution_enabled | 735 | 0 | boolean: 735 |
| $.active_composition | 735 | 172 | null: 172, object: 563 |
| $.active_composition.identity | 563 | 0 | string: 563 |
| $.active_composition.version | 563 | 0 | integer: 563 |
| $.carry_gate | 735 | 0 | object: 735 |
| $.carry_gate.champion_id | 735 | 732 | integer: 3, null: 732 |
| $.carry_gate.cost | 735 | 732 | integer: 3, null: 732 |
| $.carry_gate.eligible | 735 | 732 | boolean: 3, null: 732 |
| $.carry_gate.reason | 735 | 0 | string: 735 |
| $.carry_gate.star | 735 | 732 | integer: 3, null: 732 |
| $.direction_anchor | 735 | 172 | null: 172, object: 563 |
| $.direction_anchor.composition_identity | 563 | 0 | string: 563 |
| $.direction_anchor.composition_version | 563 | 0 | integer: 563 |
| $.direction_anchor.direction | 563 | 0 | string: 563 |
| $.direction_anchor.identity | 563 | 0 | string: 563 |
| $.direction_anchor.lifecycle | 563 | 0 | string: 563 |
| $.direction_anchor.reason | 563 | 0 | string: 563 |
| $.direction_anchor.unit_ids | 563 | 0 | array: 563 |
| $.feasibility | 735 | 0 | object: 735 |
| $.feasibility.blockers | 735 | 0 | array: 735 |
| $.feasibility.blockers[] | 735 | 0 | array: 735 |
| $.feasibility.favorable_evidence | 3 | 0 | array: 3 |
| $.feasibility.missing_data | 735 | 0 | array: 735 |
| $.feasibility.missing_data[] | 563 | 0 | array: 563 |
| $.feasibility.reason | 735 | 0 | string: 735 |
| $.feasibility.score | 3 | 0 | number: 3 |
| $.feasibility.status | 735 | 0 | string: 735 |
| $.feasibility.traits | 3 | 0 | array: 3 |
| $.feasibility.traits[].owned | 6 | 0 | integer: 6 |
| $.feasibility.traits[].reachable_with_acquisition | 6 | 0 | integer: 6 |
| $.feasibility.traits[].reachable_with_pool | 6 | 0 | integer: 6 |
| $.feasibility.traits[].reachable_with_shop | 6 | 0 | integer: 6 |
| $.feasibility.traits[].required | 6 | 0 | integer: 6 |
| $.feasibility.traits[].satisfied | 6 | 0 | boolean: 6 |
| $.feasibility.traits[].trait | 6 | 0 | string: 6 |
| $.match_id | 735 | 0 | string: 735 |
| $.observed_context | 735 | 0 | object: 735 |
| $.observed_context.evaluation_sequence | 735 | 0 | integer: 735 |
| $.observed_context.gold_available | 735 | 0 | integer: 735 |
| $.phase | 735 | 0 | string: 735 |
| $.pivot_candidate | 735 | 733 | null: 733, object: 2 |
| $.pivot_candidate.identity | 2 | 0 | string: 2 |
| $.pivot_candidate.lifecycle | 2 | 0 | string: 2 |
| $.pivot_candidate.reason | 2 | 0 | string: 2 |
| $.pivot_candidate.source_composition_version | 2 | 0 | integer: 2 |
| $.pivot_candidate.source_direction_anchor_identity | 2 | 0 | string: 2 |
| $.pivot_candidate.target_composition_identity | 2 | 0 | string: 2 |
| $.pivot_candidate.unit_ids | 2 | 0 | array: 2 |
| $.player_id | 735 | 0 | integer: 735 |
| $.reason | 735 | 0 | string: 735 |
| $.round | 735 | 0 | integer: 735 |
| $.schema_version | 735 | 0 | integer: 735 |
| $.sequence | 735 | 0 | integer: 735 |
| $.shop_evidence | 735 | 0 | array: 735 |
| $.shop_evidence[].champion_id | 3319 | 0 | integer: 3319 |
| $.shop_evidence[].copies | 3319 | 0 | integer: 3319 |
| $.shop_evidence[].cost | 3319 | 0 | integer: 3319 |
| $.shop_evidence[].source_sequence | 3319 | 0 | integer: 3319 |
| $.state_ownership | 735 | 0 | string: 735 |
| $.transition | 735 | 734 | null: 734, object: 1 |
| $.transition.destination_composition_identity | 1 | 0 | string: 1 |
| $.transition.destination_direction_anchor_identity | 1 | 0 | string: 1 |
| $.transition.evaluation_sequence | 1 | 0 | integer: 1 |
| $.transition.new_composition_version | 1 | 0 | integer: 1 |
| $.transition.previous_composition_identity | 1 | 1 | null: 1 |
| $.transition.previous_composition_version | 1 | 0 | integer: 1 |
| $.transition.source_direction_anchor_identity | 1 | 0 | string: 1 |
| $.unit_support | 735 | 0 | array: 735 |
| $.unit_support[].carry | 12 | 0 | boolean: 12 |
| $.unit_support[].carry_potential | 9770 | 0 | boolean: 9770 |
| $.unit_support[].champion_id | 9782 | 0 | integer: 9782 |
| $.unit_support[].copies_owned | 9782 | 0 | integer: 9782 |
| $.unit_support[].core | 12 | 0 | boolean: 12 |
| $.unit_support[].core_potential | 9770 | 0 | boolean: 9770 |
| $.unit_support[].cost | 9782 | 0 | integer: 9782 |
| $.unit_support[].highest_star | 9782 | 0 | integer: 9782 |
| $.unit_support[].in_shop | 9770 | 0 | boolean: 9770 |
| $.unit_support[].on_bench | 9770 | 0 | boolean: 9770 |
| $.unit_support[].on_board | 9770 | 0 | boolean: 9770 |
| $.unit_support[].pool_remaining | 9782 | 0 | integer: 9782 |
| $.unit_support[].relation | 9782 | 0 | string: 9782 |
| $.unit_support[].shop_copies | 12 | 0 | integer: 12 |
| $.unit_support[].target_star | 9782 | 0 | integer: 9782 |
| $.unit_support[].traits | 9770 | 0 | array: 9770 |

## Limites de interpretação

A presença e o perfil dos campos são comprovados pela leitura do SQLite. O perfil não prova, isoladamente, que cada campo influenciou uma decisão ou achado.
A ausência de um campo não é convertida em zero; campos ausentes permanecem lacunas explícitas.
A cobertura temporal e semântica deve ser interpretada em conjunto com os relatórios por domínio e os oito .tft originais.
