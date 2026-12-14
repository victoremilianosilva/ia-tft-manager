<!-- source: audit_contexto_ia.md; part: 1/1 -->
# Contexto exato entregue à IA

- Decisões registradas: 790.
- Jogadores com decisões: 8.
- Lacunas de sequência por jogador: 6.
- Sequências duplicadas: 0.
- Sequências fora de ordem: 0.
- Integridade do SQLite: PRAGMA integrity_check = ok; consultas feitas em modo read-only.
- Partes órfãs de gravações interrompidas: 0.

## Decisões por jogador

| Jogador | Decisões | Lacunas | Duplicadas | Fora de ordem | Dimensões da observação | Hashes semânticos |
|---|---:|---:|---:|---:|---|---:|
| 0 | 138 | 0 | 0 | 0 | 1×1 | 138 |
| 1 | 58 | 2 | 0 | 0 | 1×1 | 58 |
| 2 | 143 | 0 | 0 | 0 | 1×1 | 143 |
| 3 | 142 | 1 | 0 | 0 | 1×1 | 142 |
| 4 | 86 | 1 | 0 | 0 | 1×1 | 86 |
| 5 | 58 | 2 | 0 | 0 | 1×1 | 58 |
| 6 | 101 | 0 | 0 | 0 | 1×1 | 101 |
| 7 | 64 | 0 | 0 | 0 | 1×1 | 64 |

## Projeções futuras e contexto disponível

- Projeções futuras not_provided: 790
- Registros com contexto adicional disponível apenas ao Viewer: 790.
- Cabeça de política com logits capturados (bench_slot): 119
- Cabeça de política com logits capturados (board_move_target): 85
- Cabeça de política com logits capturados (board_source): 85
- Cabeça de política com logits capturados (board_target): 34
- Cabeça de política com logits capturados (item_component_first): 45
- Cabeça de política com logits capturados (item_component_second): 45
- Cabeça de política com logits capturados (item_inventory): 26
- Cabeça de política com logits capturados (item_target): 71
- Cabeça de política com logits capturados (shop_slot): 169
- Cabeça de política com logits capturados (type): 790

## Proveniência nativa

- Producer TFTEngine::get_audit_snapshot: 790

## Namespace de origem

- tft.engine.observation-snapshot: 790

## Integridade do payload

- Todos os registros contêm observação, máscaras e estado semântico.

O payload completo, sem resumo ou arredondamento, está no SQLite da sessão.
