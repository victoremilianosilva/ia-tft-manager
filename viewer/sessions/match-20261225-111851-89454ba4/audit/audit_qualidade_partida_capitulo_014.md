<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 1210.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 127.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

### PPO × proposta nativa de posicionamento

- Comparações: divergence=547, inconclusive=663.
- Motivos: native_positioning_proposal_missing=8, no active composition=13, no_selected_deploy_or_move_recommendation=642, ppo_action_does_not_match_native_positioning_proposal=547.

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 126 | 27 | 0 | 0 | 1×1 | 126 |
| 1 | 111 | 2 | 0 | 0 | 1×1 | 111 |
| 2 | 109 | 15 | 0 | 0 | 1×1 | 109 |
| 3 | 163 | 15 | 0 | 0 | 1×1 | 163 |
| 4 | 143 | 20 | 0 | 0 | 1×1 | 143 |
| 5 | 242 | 7 | 0 | 0 | 1×1 | 242 |
| 6 | 230 | 19 | 0 | 0 | 1×1 | 230 |
| 7 | 86 | 22 | 0 | 0 | 1×1 | 86 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 1210
- Registros com contexto adicional disponível apenas ao Viewer: 1210.
- Cabeça de política com logits capturados (bench_slot): 1059
- Cabeça de política com logits capturados (board_target): 1058
- Cabeça de política com logits capturados (item_component_first): 53
- Cabeça de política com logits capturados (item_component_second): 53
- Cabeça de política com logits capturados (item_inventory): 8
- Cabeça de política com logits capturados (item_target): 61
- Cabeça de política com logits capturados (shop_slot): 67
- Cabeça de política com logits capturados (type): 1210

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 1210

## Namespace de origem

- tft.engine.observation-snapshot: 1210

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está no SQLite da sessão.
