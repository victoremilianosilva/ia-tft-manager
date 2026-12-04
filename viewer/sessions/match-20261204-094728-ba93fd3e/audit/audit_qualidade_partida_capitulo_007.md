<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 669.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 113.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade dos artefatos: SHA-256 e contagens verificados.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 96 | 14 | 0 | 0 | 1×1 | 96 |
| 1 | 93 | 11 | 0 | 0 | 1×1 | 93 |
| 2 | 98 | 11 | 0 | 0 | 1×1 | 98 |
| 3 | 69 | 15 | 0 | 0 | 1×1 | 69 |
| 4 | 72 | 15 | 0 | 0 | 1×1 | 72 |
| 5 | 90 | 14 | 0 | 0 | 1×1 | 90 |
| 6 | 80 | 18 | 0 | 0 | 1×1 | 80 |
| 7 | 71 | 15 | 0 | 0 | 1×1 | 71 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 669
- Registros com contexto adicional disponível apenas ao Viewer: 669.
- Cabeça de política com logits capturados (bench_slot): 338
- Cabeça de política com logits capturados (board_move_target): 77
- Cabeça de política com logits capturados (board_source): 77
- Cabeça de política com logits capturados (board_target): 245
- Cabeça de política com logits capturados (item_component_first): 65
- Cabeça de política com logits capturados (item_component_second): 65
- Cabeça de política com logits capturados (item_inventory): 24
- Cabeça de política com logits capturados (item_target): 89
- Cabeça de política com logits capturados (shop_slot): 153
- Cabeça de política com logits capturados (type): 669

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 669

## Namespace de origem

- tft.engine.observation-snapshot: 669

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está nos arquivos decision_context.part-*.jsonl; o manifesto lista a ordem e os hashes.
