<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 761.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 51.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

### PPO × proposta nativa de posicionamento

- Comparações: divergence=297, inconclusive=464.
- Motivos: diagnostic_round_does_not_match_current_native_snapshot=248, native_positioning_proposal_missing=8, no active composition=73, no_selected_deploy_or_move_recommendation=135, ppo_action_does_not_match_native_positioning_proposal=297.

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 95 | 6 | 0 | 0 | 1×1 | 95 |
| 1 | 118 | 18 | 0 | 0 | 1×1 | 118 |
| 2 | 102 | 1 | 0 | 0 | 1×1 | 102 |
| 3 | 74 | 5 | 0 | 0 | 1×1 | 74 |
| 4 | 61 | 2 | 0 | 0 | 1×1 | 61 |
| 5 | 126 | 5 | 0 | 0 | 1×1 | 126 |
| 6 | 62 | 1 | 0 | 0 | 1×1 | 62 |
| 7 | 123 | 13 | 0 | 0 | 1×1 | 123 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 761
- Registros com contexto adicional disponível apenas ao Viewer: 761.
- Cabeça de política com logits capturados (bench_slot): 481
- Cabeça de política com logits capturados (board_target): 381
- Cabeça de política com logits capturados (item_component_first): 63
- Cabeça de política com logits capturados (item_component_second): 63
- Cabeça de política com logits capturados (item_inventory): 27
- Cabeça de política com logits capturados (item_target): 90
- Cabeça de política com logits capturados (shop_slot): 169
- Cabeça de política com logits capturados (type): 761

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 761

## Namespace de origem

- tft.engine.observation-snapshot: 761

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está no SQLite da sessão.
