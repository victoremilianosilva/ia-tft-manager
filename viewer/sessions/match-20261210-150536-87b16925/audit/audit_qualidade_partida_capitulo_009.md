<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 156.
- Jogadores com decisões: 5.
- Lacunas de sequência por jogador: 197.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 89 | 17 | 0 | 0 | 1×1 | 89 |
| 1 | 11 | 55 | 0 | 0 | 1×1 | 11 |
| 2 | 52 | 79 | 0 | 0 | 1×1 | 52 |
| 3 | 2 | 46 | 0 | 0 | 1×1 | 2 |
| 6 | 2 | 0 | 0 | 0 | 1×1 | 2 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 156
- Registros com contexto adicional disponível apenas ao Viewer: 156.
- Cabeça de política com logits capturados (bench_slot): 30
- Cabeça de política com logits capturados (board_move_target): 90
- Cabeça de política com logits capturados (board_source): 90
- Cabeça de política com logits capturados (board_target): 30
- Cabeça de política com logits capturados (item_component_first): 7
- Cabeça de política com logits capturados (item_component_second): 7
- Cabeça de política com logits capturados (item_inventory): 2
- Cabeça de política com logits capturados (item_target): 9
- Cabeça de política com logits capturados (shop_slot): 6
- Cabeça de política com logits capturados (type): 156

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 156

## Namespace de origem

- tft.engine.observation-snapshot: 156

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está no SQLite da sessão.
