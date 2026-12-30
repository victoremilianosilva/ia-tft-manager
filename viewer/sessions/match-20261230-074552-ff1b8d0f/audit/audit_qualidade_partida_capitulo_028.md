<!-- source: audit_resultado_sessao.md; part: 1/1 -->
# Reconciliação do resultado final da sessão

- Estado: consistent.
- Player logs: 8.
- Status terminal explícito: 8.
- Colocações distintas: 8.
- Colocações 1–8 completas: sim.
- alive_player_ids da sessão disponível: sim.
- Vivos declarados pela sessão: 1.
- Últimos estados terminais explicitamente vivos: 1.
- IDs vivos reconciliados: sim.

## Evidência por jogador

| Player log | player_id | Captura | Status terminal | HP terminal | Colocação |
|---|---:|---|---|---:|---:|
| Jogador 1 | indisponível | round_finished/265/72 | eliminated | 0 | 7 |
| Jogador 2 | 1 | round_finished/442/126 | eliminated | 0 | 3 |
| Jogador 3 | 2 | round_finished/303/80 | eliminated | 0 | 6 |
| Jogador 4 | 3 | round_finished/300/80 | eliminated | 0 | 5 |
| Jogador 5 | 4 | round_finished/228/63 | eliminated | 0 | 8 |
| Jogador 6 | 5 | round_finished/468/134 | eliminated | 0 | 2 |
| Jogador 7 | 6 | round_finished/471/134 | alive | 9 | 1 |
| Jogador 8 | 7 | round_finished/343/89 | eliminated | 0 | 4 |

## Inconsistências

- Nenhuma inconsistência explícita detectada.

## Fronteiras de captura

Cada linha usa o último state_after observado no player log; alive_player_ids e o contador de vivos são comparados por player_id nativo explícito, sem inferir IDs a partir dos rótulos dos logs. O estado econômico continua separado e pode representar o último snapshot ainda vivo, enquanto o estado terminal usa o último state_after observado. HP zero isolado não prova eliminação. Identidades ausentes, inválidas ou duplicadas impedem uma reconciliação completa.

O estado econômico (final_gold, final_level, final_hp) permanece vinculado ao último snapshot em que o jogador ainda estava vivo. O estado terminal usa o último state_after observado, inclusive após eliminação; não são a mesma fotografia.
