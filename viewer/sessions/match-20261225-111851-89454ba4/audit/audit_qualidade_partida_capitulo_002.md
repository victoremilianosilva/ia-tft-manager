<!-- source: audit_action_evaluator_por_decisao.md; part: 1/3 -->
# Action Evaluator por decisão PPO

- Schema: v2
- Match: 89454ba4-db2e-4d0a-a61d-b5c5794c2606
- Contextos de decisão: 1210
- Ações PPO observadas: 995
- Entrega de dados nativos ao PPO: {'delivered': 1210}
- Recomendações do Evaluator detectadas na entrada da política: 0
- Pares native-v2 com identidade exata: 1210
- Pares legados isolados (não contabilizados como exatos): 0
- Identidades native-v2: 1210 contextos / 995 ações
- Identidades legadas isoladas: 0 contextos / 0 ações
- Mismatches de identidade do evaluator: 0

## Disponibilidade do evaluator

| Estado | Decisões |
|---|---:|
| available | 1202 |
| unavailable | 8 |

## Integridade das partições de contexto

- Registros no manifesto: indisponível
- Partições verificadas: indisponível
- Schema da validação de sequência: indisponível

| Escopo de sequência do jogador | Registros | Duplicados | Fora de ordem | Lacunas |
|---|---:|---:|---:|---:|

| Escopo da sequência global do Engine | Snapshots | Repetições não adjacentes | Fora de ordem | Lacunas |
|---|---:|---:|---:|---:|

## Reconciliação contextos × ações

| Categoria | Registros |
|---|---:|
| action_context_identity_mismatch | 0 |
| action_context_identity_unavailable | 0 |
| action_identity_unavailable | 133 |
| action_source_unavailable | 0 |
| action_without_context | 0 |
| action_without_context_source_unknown | 0 |
| ambiguous_action_identity | 0 |
| ambiguous_context_identity | 0 |
| composition_identity_mismatch | 0 |
| composition_identity_unavailable | 8 |
| context_identity_unavailable | 0 |
| evaluator_available_for_action | 1202 |
| forced_or_fallback_actions | 348 |
| forced_or_fallback_without_context | 133 |
| inference_without_action | 0 |
| legacy_identity_actions | 0 |
| legacy_identity_contexts | 0 |
| matched_context_action | 1210 |
| native_v2_identity_actions | 995 |
| native_v2_identity_contexts | 1210 |
| partial_native_identity_actions | 0 |
| partial_native_identity_contexts | 0 |
| policy_action_without_context | 0 |
| policy_actions | 995 |

## Cobertura por jogador

| Player id | Contextos | Ações | Pares exatos |
|---:|---:|---:|---:|
| 0 | 126 | 154 | 126 |
| 1 | 111 | 113 | 111 |
| 2 | 109 | 124 | 109 |
| 3 | 163 | 180 | 163 |
| 4 | 143 | 166 | 143 |
| 5 | 242 | 249 | 242 |
| 6 | 230 | 249 | 230 |
| 7 | 86 | 108 | 86 |

## Cobertura por rodada

| Round | Contextos | Ações |
|---:|---:|---:|
| 1 | 16 | 16 |
| 2 | 40 | 40 |
| 3 | 23 | 40 |
| 4 | 33 | 40 |
| 5 | 28 | 32 |
| 6 | 40 | 40 |
| 7 | 38 | 40 |
| 8 | 34 | 40 |
| 9 | 32 | 40 |
| 10 | 37 | 40 |
| 11 | 32 | 40 |
| 12 | 38 | 40 |
| 13 | 32 | 32 |
| 14 | 38 | 40 |
| 15 | 28 | 32 |
| 16 | 35 | 40 |
| 17 | 29 | 40 |
| 18 | 38 | 40 |
| 19 | 40 | 40 |
| 20 | 35 | 40 |
| 21 | 36 | 40 |
| 22 | 38 | 40 |
| 23 | 30 | 32 |
| 24 | 35 | 35 |
| 25 | 32 | 36 |
| 26 | 30 | 30 |
| 27 | 30 | 30 |
| 28 | 25 | 30 |
| 29 | 27 | 30 |
| 30 | 26 | 30 |
| 31 | 25 | 30 |
| 32 | 24 | 24 |
| 33 | 21 | 24 |
| 34 | 18 | 21 |
| 35 | 15 | 21 |
| 36 | 16 | 16 |
| 37 | 16 | 16 |
| 38 | 16 | 16 |
| 39 | 16 | 16 |
| 40 | 16 | 16 |
| 41 | 10 | 16 |
| 42 | 14 | 14 |
| 43 | 14 | 14 |
| 44 | 14 | 14 |

## Cobertura por sequência do jogador

- Sequências observadas: 1210
- Sequências com divergência/ambiguidade: 0

| Player:sequence | Contextos | Ações | Pares exatos |
|---|---:|---:|---:|
| Todas | Cobertura consistente | | |

## Origem das ações

| Fonte | Ações |
|---|---:|
| forced_or_fallback | 348 |
| policy | 995 |

## Amostras de ações sem contexto

- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=3 player_seq=None step=10 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=3 player_seq=None step=11 action=MOVE_BENCH source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=3 player_seq=None step=12 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=4 player_seq=None step=17 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=5 player_seq=None step=21 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=7 player_seq=None step=30 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=7 player_seq=None step=31 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=8 player_seq=None step=34 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=8 player_seq=None step=35 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=8 player_seq=None step=36 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=9 player_seq=None step=41 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=11 player_seq=None step=50 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=11 player_seq=None step=51 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=12 player_seq=None step=55 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=12 player_seq=None step=56 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=15 player_seq=None step=69 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=16 player_seq=None step=73 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=16 player_seq=None step=74 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=17 player_seq=None step=77 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=17 player_seq=None step=78 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=17 player_seq=None step=79 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=18 player_seq=None step=83 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=18 player_seq=None step=84 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=28 player_seq=None step=134 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=28 player_seq=None step=135 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=28 player_seq=None step=136 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=30 player_seq=None step=148 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=0 round=31 player_seq=None step=154 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=1 round=3 player_seq=None step=11 action=MOVE_BENCH source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=1 round=3 player_seq=None step=12 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=3 player_seq=None step=10 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=3 player_seq=None step=11 action=MOVE_BENCH source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=3 player_seq=None step=12 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=4 player_seq=None step=16 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=4 player_seq=None step=17 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=5 player_seq=None step=21 action=MOVE_BENCH source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=9 player_seq=None step=39 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=9 player_seq=None step=40 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=9 player_seq=None step=41 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=15 player_seq=None step=69 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=16 player_seq=None step=73 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=16 player_seq=None step=74 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=21 player_seq=None step=97 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=21 player_seq=None step=98 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=2 round=21 player_seq=None step=99 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=3 player_seq=None step=10 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=3 player_seq=None step=11 action=MOVE_BENCH source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=3 player_seq=None step=12 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=11 player_seq=None step=49 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=11 player_seq=None step=50 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=11 player_seq=None step=51 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=14 player_seq=None step=64 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=14 player_seq=None step=65 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=17 player_seq=None step=77 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=17 player_seq=None step=78 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=17 player_seq=None step=79 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=23 player_seq=None step=108 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=29 player_seq=None step=140 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=29 player_seq=None step=141 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=29 player_seq=None step=142 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=35 player_seq=None step=179 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=3 round=35 player_seq=None step=180 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=3 player_seq=None step=10 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=3 player_seq=None step=11 action=MOVE_BENCH source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=3 player_seq=None step=12 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=4 player_seq=None step=16 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=4 player_seq=None step=17 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=5 player_seq=None step=21 action=MOVE_BENCH source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=9 player_seq=None step=40 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=9 player_seq=None step=41 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=10 player_seq=None step=44 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=10 player_seq=None step=45 action=MOVE_BENCH source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=10 player_seq=None step=46 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=22 player_seq=None step=103 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=22 player_seq=None step=104 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=23 player_seq=None step=108 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=25 player_seq=None step=116 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=25 player_seq=None step=117 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=25 player_seq=None step=118 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=25 player_seq=None step=119 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=28 player_seq=None step=135 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=28 player_seq=None step=136 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=33 player_seq=None step=164 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=33 player_seq=None step=165 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=4 round=33 player_seq=None step=166 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=5 round=17 player_seq=None step=77 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=5 round=17 player_seq=None step=78 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=5 round=17 player_seq=None step=79 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=5 round=31 player_seq=None step=151 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=5 round=31 player_seq=None step=152 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=5 round=31 player_seq=None step=153 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=5 round=31 player_seq=None step=154 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=6 round=20 player_seq=None step=93 action=MOVE_BENCH source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=6 round=20 player_seq=None step=94 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=6 round=21 player_seq=None step=99 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=6 round=30 player_seq=None step=146 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=6 round=30 player_seq=None step=147 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=6 round=30 player_seq=None step=148 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=6 round=34 player_seq=None step=171 action=PASS source=forced_or_fallback
- reason=action_identity_unavailable_forced_or_fallback scope=None match=89454ba4-db2e-4d0a-a61d-b5c5794c2606 engine=None decision=None player=6 round=34 player_seq=None step=172 action=PASS source=forced_or_fallback

## Amostras de inferências sem ação

- Nenhuma amostra.

## Causas das ações sem contexto

| Causa | Registros |
|---|---:|

## Causas das inferências sem ação

| Causa | Registros |
|---|---:|

## Identidades duplicadas

- Nenhuma identidade duplicada.

## Identidades indisponíveis

- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 10, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 11, 'action_name': 'MOVE_BENCH', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 12, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 4, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 17, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 5, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 21, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 7, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 30, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 7, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 31, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 8, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 34, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 8, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 35, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 8, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 36, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 9, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 41, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 11, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 50, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 11, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 51, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 12, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 55, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 12, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 56, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 15, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 69, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 16, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 73, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 16, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 74, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 17, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 77, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 17, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 78, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 17, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 79, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 18, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 83, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 18, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 84, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 28, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 134, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 28, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 135, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 28, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 136, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 30, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 148, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 0, 'round': 31, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 154, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 1, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 11, 'action_name': 'MOVE_BENCH', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 1, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 12, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 10, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 11, 'action_name': 'MOVE_BENCH', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 12, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 4, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 16, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 4, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 17, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 5, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 21, 'action_name': 'MOVE_BENCH', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 9, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 39, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 9, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 40, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 9, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 41, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 15, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 69, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 16, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 73, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 16, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 74, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 21, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 97, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 21, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 98, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 2, 'round': 21, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 99, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 10, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 11, 'action_name': 'MOVE_BENCH', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 12, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 11, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 49, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 11, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 50, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 11, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 51, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 14, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 64, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 14, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 65, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 17, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 77, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 17, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 78, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 17, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 79, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 23, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 108, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 29, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 140, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 29, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 141, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 29, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 142, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 35, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 179, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 3, 'round': 35, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 180, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 10, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 11, 'action_name': 'MOVE_BENCH', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 3, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 12, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 4, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 16, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 4, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 17, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 5, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 21, 'action_name': 'MOVE_BENCH', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 9, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 40, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 9, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 41, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 10, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 44, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 10, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 45, 'action_name': 'MOVE_BENCH', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 10, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 46, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 22, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 103, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 22, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 104, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 23, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 108, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 25, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 116, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 25, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 117, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 25, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 118, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 25, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 119, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 28, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 135, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 28, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 136, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 33, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 164, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 33, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 165, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 4, 'round': 33, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 166, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 5, 'round': 17, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 77, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 5, 'round': 17, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 78, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 5, 'round': 17, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 79, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 5, 'round': 31, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 151, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 5, 'round': 31, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 152, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 5, 'round': 31, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 153, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 5, 'round': 31, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 154, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 6, 'round': 20, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 93, 'action_name': 'MOVE_BENCH', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 6, 'round': 20, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 94, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 6, 'round': 21, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 99, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 6, 'round': 30, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 146, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 6, 'round': 30, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 147, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 6, 'round': 30, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 148, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 6, 'round': 34, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 171, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}
- Ação: {'match_id': '89454ba4-db2e-4d0a-a61d-b5c5794c2606', 'player_id': 6, 'round': 34, 'player_decision_sequence': None, 'engine_match_id': None, 'decision_sequence': None, 'step': 172, 'action_name': 'PASS', 'reason': 'required_identity_field_missing_or_invalid'}

## Motivos de indisponibilidade

| Motivo | Registros |
|---|---:|
| evaluator_comparison_unavailable | 8 |

## Cobertura e comparação PPO × Contextual

A cobertura abaixo compara famílias de ação (kind), não prova equivalência de campeão, slot ou parâmetros.

| Relação | Registros |
|---|---:|
| different_action_kind | 663 |
| not_comparable | 66 |
| same_action_kind | 481 |

| Cobertura de candidatos | Registros |
|---|---:|
| candidates_unavailable | 8 |
| covered | 629 |
| not_covered | 515 |
| unsupported_ppo_action | 58 |

## Evidência tática de combate — início do combate

- Avaliações de destino de movimento: 871
- Ameaçadas: 0
- Livres na cobertura observada: 0
- Inconclusivas: 871
- Escopo: ataques básicos observados no início do combate; não representa pathing, movimentação posterior ou habilidades.

