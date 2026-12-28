<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 725.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 33.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

### PPO × proposta nativa de posicionamento

- Comparações: divergence=287, inconclusive=438.
- Motivos: diagnostic_round_does_not_match_current_native_snapshot=240, native_positioning_proposal_missing=8, no active composition=74, no_selected_deploy_or_move_recommendation=116, ppo_action_does_not_match_native_positioning_proposal=287.

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 96 | 2 | 0 | 0 | 1×1 | 96 |
| 1 | 98 | 5 | 0 | 0 | 1×1 | 98 |
| 2 | 98 | 1 | 0 | 0 | 1×1 | 98 |
| 3 | 73 | 5 | 0 | 0 | 1×1 | 73 |
| 4 | 61 | 2 | 0 | 0 | 1×1 | 61 |
| 5 | 123 | 4 | 0 | 0 | 1×1 | 123 |
| 6 | 62 | 1 | 0 | 0 | 1×1 | 62 |
| 7 | 114 | 13 | 0 | 0 | 1×1 | 114 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 725
- Registros com contexto adicional disponível apenas ao Viewer: 725.
- Cabeça de política com logits capturados (bench_slot): 451
- Cabeça de política com logits capturados (board_target): 351
- Cabeça de política com logits capturados (item_component_first): 61
- Cabeça de política com logits capturados (item_component_second): 61
- Cabeça de política com logits capturados (item_inventory): 30
- Cabeça de política com logits capturados (item_target): 91
- Cabeça de política com logits capturados (shop_slot): 167
- Cabeça de política com logits capturados (type): 725

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 725

## Namespace de origem

- tft.engine.observation-snapshot: 725

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está no SQLite da sessão.
