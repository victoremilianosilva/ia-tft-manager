<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 838.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 1011.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade dos artefatos: SHA-256 e contagens verificados.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 101 | 173 | 0 | 0 | 1×1 | 101 |
| 1 | 118 | 124 | 0 | 0 | 1×1 | 118 |
| 2 | 81 | 119 | 0 | 0 | 1×1 | 81 |
| 3 | 158 | 133 | 0 | 0 | 1×1 | 158 |
| 4 | 62 | 98 | 0 | 0 | 1×1 | 62 |
| 5 | 133 | 150 | 0 | 0 | 1×1 | 133 |
| 6 | 89 | 109 | 0 | 0 | 1×1 | 89 |
| 7 | 96 | 105 | 0 | 0 | 1×1 | 96 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 838
- Registros com contexto adicional disponível apenas ao Viewer: 838.
- Cabeça de política com logits capturados (bench_slot): 483
- Cabeça de política com logits capturados (board_move_target): 68
- Cabeça de política com logits capturados (board_source): 68
- Cabeça de política com logits capturados (board_target): 370
- Cabeça de política com logits capturados (item_component_first): 52
- Cabeça de política com logits capturados (item_component_second): 52
- Cabeça de política com logits capturados (item_inventory): 12
- Cabeça de política com logits capturados (item_target): 64
- Cabeça de política com logits capturados (shop_slot): 158
- Cabeça de política com logits capturados (type): 838

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 838

## Namespace de origem

- tft.engine.observation-snapshot: 838

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está nos arquivos decision_context.part-*.jsonl; o manifesto lista a ordem e os hashes.
