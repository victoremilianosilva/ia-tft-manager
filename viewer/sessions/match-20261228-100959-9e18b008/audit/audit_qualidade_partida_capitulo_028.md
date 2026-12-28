<!-- source: audit_resultado_sessao.md; part: 1/1 -->
# Reconciliação do resultado final da sessão

- Estado: consistent.
- Player logs: 8.
- Status terminal explícito: 8.
- Colocações distintas: 8.
- Colocações 1–8 completas: sim.
- alive_player_ids da sessão disponível: sim.

## Evidência por jogador

| Player log | player_id | Captura | Status terminal | HP terminal | Colocação |
|---|---:|---|---|---:|---:|
| Jogador 1 | indisponível | round_finished/365/99 | eliminated | 0 | 5 |
| Jogador 2 | 1 | round_finished/371/103 | eliminated | 0 | 3 |
| Jogador 3 | 2 | round_finished/367/99 | eliminated | 0 | 4 |
| Jogador 4 | 3 | round_finished/298/78 | eliminated | 0 | 6 |
| Jogador 5 | 4 | round_finished/228/63 | eliminated | 0 | 8 |
| Jogador 6 | 5 | round_finished/444/127 | eliminated | 0 | 2 |
| Jogador 7 | 6 | round_finished/229/63 | eliminated | 0 | 7 |
| Jogador 8 | 7 | round_finished/452/127 | alive | 32 | 1 |

## Inconsistências

- Nenhuma inconsistência explícita detectada.

## Fronteiras de captura

Cada linha usa o último state_after observado no player log. O estado econômico continua separado e pode representar o último snapshot ainda vivo. HP zero isolado não prova eliminação; alive_player_ids só é comparado quando player_id explícito existe.

O estado econômico (final_gold, final_level, final_hp) permanece vinculado ao último snapshot em que o jogador ainda estava vivo. O estado terminal usa o último state_after observado, inclusive após eliminação; não são a mesma fotografia.
