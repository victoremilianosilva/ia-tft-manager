<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 688.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 498.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade dos artefatos: SHA-256 e contagens verificados.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 85 | 68 | 0 | 0 | 1×1 | 85 |
| 1 | 59 | 63 | 0 | 0 | 1×1 | 59 |
| 2 | 112 | 64 | 0 | 0 | 1×1 | 112 |
| 3 | 92 | 64 | 0 | 0 | 1×1 | 92 |
| 4 | 77 | 56 | 0 | 0 | 1×1 | 77 |
| 5 | 62 | 63 | 0 | 0 | 1×1 | 62 |
| 6 | 118 | 58 | 0 | 0 | 1×1 | 118 |
| 7 | 83 | 62 | 0 | 0 | 1×1 | 83 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 688
- Registros com contexto adicional disponível apenas ao Viewer: 688.
- Cabeça de política com logits capturados (bench_slot): 11
- Cabeça de política com logits capturados (board_move_target): 499
- Cabeça de política com logits capturados (board_source): 499
- Cabeça de política com logits capturados (board_target): 11
- Cabeça de política com logits capturados (item_component_first): 13
- Cabeça de política com logits capturados (item_component_second): 13
- Cabeça de política com logits capturados (item_inventory): 7
- Cabeça de política com logits capturados (item_target): 20
- Cabeça de política com logits capturados (shop_slot): 3
- Cabeça de política com logits capturados (type): 688

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 688

## Namespace de origem

- tft.engine.observation-snapshot: 688

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está nos arquivos decision_context.part-*.jsonl; o manifesto lista a ordem e os hashes.
