<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 655.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 214.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade dos artefatos: SHA-256 e contagens verificados.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 83 | 28 | 0 | 0 | 1×1 | 83 |
| 1 | 78 | 24 | 0 | 0 | 1×1 | 78 |
| 2 | 67 | 30 | 0 | 0 | 1×1 | 67 |
| 3 | 83 | 34 | 0 | 0 | 1×1 | 83 |
| 4 | 100 | 22 | 0 | 0 | 1×1 | 100 |
| 5 | 100 | 22 | 0 | 0 | 1×1 | 100 |
| 6 | 73 | 29 | 0 | 0 | 1×1 | 73 |
| 7 | 71 | 25 | 0 | 0 | 1×1 | 71 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 655
- Registros com contexto adicional disponível apenas ao Viewer: 655.
- Cabeça de política com logits capturados (bench_slot): 360
- Cabeça de política com logits capturados (board_move_target): 82
- Cabeça de política com logits capturados (board_source): 82
- Cabeça de política com logits capturados (board_target): 274
- Cabeça de política com logits capturados (item_component_first): 57
- Cabeça de política com logits capturados (item_component_second): 57
- Cabeça de política com logits capturados (item_inventory): 14
- Cabeça de política com logits capturados (item_target): 71
- Cabeça de política com logits capturados (shop_slot): 130
- Cabeça de política com logits capturados (type): 655

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 655

## Namespace de origem

- tft.engine.observation-snapshot: 655

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está nos arquivos decision_context.part-*.jsonl; o manifesto lista a ordem e os hashes.
