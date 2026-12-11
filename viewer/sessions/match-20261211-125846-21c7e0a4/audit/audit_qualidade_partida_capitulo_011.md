<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 732.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 21.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 81 | 1 | 0 | 0 | 1×1 | 81 |
| 1 | 114 | 0 | 0 | 0 | 1×1 | 114 |
| 2 | 70 | 0 | 0 | 0 | 1×1 | 70 |
| 3 | 86 | 0 | 0 | 0 | 1×1 | 86 |
| 4 | 50 | 7 | 0 | 0 | 1×1 | 50 |
| 5 | 117 | 6 | 0 | 0 | 1×1 | 117 |
| 6 | 120 | 3 | 0 | 0 | 1×1 | 120 |
| 7 | 94 | 4 | 0 | 0 | 1×1 | 94 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 732
- Registros com contexto adicional disponível apenas ao Viewer: 732.
- Cabeça de política com logits capturados (bench_slot): 72
- Cabeça de política com logits capturados (board_move_target): 147
- Cabeça de política com logits capturados (board_source): 147
- Cabeça de política com logits capturados (board_target): 48
- Cabeça de política com logits capturados (item_component_first): 29
- Cabeça de política com logits capturados (item_component_second): 29
- Cabeça de política com logits capturados (item_inventory): 3
- Cabeça de política com logits capturados (item_target): 32
- Cabeça de política com logits capturados (shop_slot): 150
- Cabeça de política com logits capturados (type): 732

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 732

## Namespace de origem

- tft.engine.observation-snapshot: 732

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está no SQLite da sessão.
