<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 619.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 75.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 76 | 3 | 0 | 0 | 1×1 | 76 |
| 1 | 57 | 4 | 0 | 0 | 1×1 | 57 |
| 2 | 105 | 9 | 0 | 0 | 1×1 | 105 |
| 3 | 66 | 46 | 0 | 0 | 1×1 | 66 |
| 4 | 64 | 2 | 0 | 0 | 1×1 | 64 |
| 5 | 71 | 2 | 0 | 0 | 1×1 | 71 |
| 6 | 78 | 4 | 0 | 0 | 1×1 | 78 |
| 7 | 102 | 5 | 0 | 0 | 1×1 | 102 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 619
- Registros com contexto adicional disponível apenas ao Viewer: 619.
- Cabeça de política com logits capturados (bench_slot): 75
- Cabeça de política com logits capturados (board_move_target): 425
- Cabeça de política com logits capturados (board_source): 425
- Cabeça de política com logits capturados (board_target): 75
- Cabeça de política com logits capturados (item_component_first): 19
- Cabeça de política com logits capturados (item_component_second): 19
- Cabeça de política com logits capturados (item_inventory): 2
- Cabeça de política com logits capturados (item_target): 21
- Cabeça de política com logits capturados (shop_slot): 45
- Cabeça de política com logits capturados (type): 619

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 619

## Namespace de origem

- tft.engine.observation-snapshot: 619

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está no SQLite da sessão.
