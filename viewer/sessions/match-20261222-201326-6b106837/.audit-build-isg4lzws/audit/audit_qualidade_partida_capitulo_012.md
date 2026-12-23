<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 685.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 18.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

### PPO × proposta nativa de posicionamento

- Comparações: divergence=221, inconclusive=464.
- Motivos: diagnostic_round_does_not_match_current_native_snapshot=242, native_positioning_proposal_missing=8, no active composition=50, no_selected_deploy_or_move_recommendation=164, ppo_action_does_not_match_native_positioning_proposal=221.

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 73 | 0 | 0 | 0 | 1×1 | 73 |
| 1 | 96 | 0 | 0 | 0 | 1×1 | 96 |
| 2 | 73 | 3 | 0 | 0 | 1×1 | 73 |
| 3 | 62 | 1 | 0 | 0 | 1×1 | 62 |
| 4 | 81 | 1 | 0 | 0 | 1×1 | 81 |
| 5 | 118 | 4 | 0 | 0 | 1×1 | 118 |
| 6 | 112 | 9 | 0 | 0 | 1×1 | 112 |
| 7 | 70 | 0 | 0 | 0 | 1×1 | 70 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 685
- Registros com contexto adicional disponível apenas ao Viewer: 685.
- Cabeça de política com logits capturados (bench_slot): 416
- Cabeça de política com logits capturados (board_target): 327
- Cabeça de política com logits capturados (item_component_first): 59
- Cabeça de política com logits capturados (item_component_second): 59
- Cabeça de política com logits capturados (item_inventory): 20
- Cabeça de política com logits capturados (item_target): 79
- Cabeça de política com logits capturados (shop_slot): 179
- Cabeça de política com logits capturados (type): 685

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 685

## Namespace de origem

- tft.engine.observation-snapshot: 685

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está no SQLite da sessão.
