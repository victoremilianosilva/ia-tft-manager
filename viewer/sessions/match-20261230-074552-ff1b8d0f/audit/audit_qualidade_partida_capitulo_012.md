<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 746.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 32.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

### PPO × proposta nativa de posicionamento

- Comparações: divergence=289, inconclusive=457.
- Motivos: diagnostic_round_does_not_match_current_native_snapshot=245, native_positioning_proposal_missing=8, no active composition=58, no_selected_deploy_or_move_recommendation=146, ppo_action_does_not_match_native_positioning_proposal=289.

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 71 | 1 | 0 | 0 | 1×1 | 71 |
| 1 | 117 | 9 | 0 | 0 | 1×1 | 117 |
| 2 | 79 | 1 | 0 | 0 | 1×1 | 79 |
| 3 | 79 | 1 | 0 | 0 | 1×1 | 79 |
| 4 | 61 | 2 | 0 | 0 | 1×1 | 61 |
| 5 | 131 | 3 | 0 | 0 | 1×1 | 131 |
| 6 | 120 | 14 | 0 | 0 | 1×1 | 120 |
| 7 | 88 | 1 | 0 | 0 | 1×1 | 88 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 746
- Registros com contexto adicional disponível apenas ao Viewer: 746.
- Cabeça de política com logits capturados (bench_slot): 490
- Cabeça de política com logits capturados (board_target): 389
- Cabeça de política com logits capturados (item_component_first): 41
- Cabeça de política com logits capturados (item_component_second): 41
- Cabeça de política com logits capturados (item_inventory): 21
- Cabeça de política com logits capturados (item_target): 62
- Cabeça de política com logits capturados (shop_slot): 179
- Cabeça de política com logits capturados (type): 746

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 746

## Namespace de origem

- tft.engine.observation-snapshot: 746

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está no SQLite da sessão.
