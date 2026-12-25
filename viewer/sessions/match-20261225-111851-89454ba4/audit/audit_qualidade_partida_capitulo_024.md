<!-- source: audit_ouro_excedente_ppo.md; part: 1/3 -->
# Auditoria PPO de investimento do ouro excedente

- Decisões correlacionadas: 1210.
- Partidas observadas: 1.
- Combinações partida/jogador: 8.
- Registros recebidos: 1210; identidade inválida: 0; sem classificação: 0; duplicados: 0.
- Status de correlação do contexto: {'matched': 1210}.
- Status da seleção/persistência PPO: {'invalid_or_incomplete_boundary_selection': 245, 'valid_ppo_selection_at_boundary': 960, 'valid_strategy_persistence': 5}.
- 50 gold é tratado como referência do teto de juros, não como meta obrigatória de saldo.

## Classificação das decisões

| Classificação | Decisões |
|---|---:|
| excess_available_and_invested | 24 |
| excess_retained_non_economic_action | 707 |
| no_excess_available | 223 |
| non_policy_action | 215 |
| spend_below_interest_cap_without_urgency_evidence | 41 |

## Seleção PPO e comportamento econômico por estratégia

| Estratégia ativa | Decisões | Seleção/persistência válida | Novas escolhas em boundary | Ação condicionada | Ações | Gastou >50 | Reteve >50 | HP crítico | Win streak | Loss streak | Oportunidades | Coerência econômica observada | Reward econômico médio | Strategic coherence médio |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| EMERGENCY_INVESTMENT | 6 | 4 | 4 | 6 | MOVE_BENCH:4, PASS:2 | 0 | 1 | 0 | 0 | 0 | 6 | emergency_context_not_established:4, not_a_confirmed_policy_action:2 | — | — |
| PRESERVE_LOSS_STREAK | 514 | 401 | 399 | 514 | BUY:28, BUY_XP:11, CRAFT_AND_EQUIP:26, EQUIP_FROM_INVENTORY:3, MOVE_BENCH:370, PASS:76 | 16 | 46 | 172 | 0 | 260 | 495 | investment_requires_loss_streak_review:4, loss_streak_context_unavailable:158, loss_streak_decision_inconclusive:119, loss_streak_strategy_under_health_pressure:147, not_a_confirmed_policy_action:86 | — | — |
| PRESERVE_WIN_STREAK | 622 | 511 | 508 | 622 | BUY:21, CRAFT_AND_EQUIP:19, EQUIP_FROM_INVENTORY:5, MOVE_BENCH:465, PASS:112 | 7 | 90 | 112 | 307 | 15 | 616 | not_a_confirmed_policy_action:117, supported_win_streak_protection:2, win_streak_context_unavailable:248, win_streak_decision_inconclusive:255 | — | — |
| STABILIZE_BOARD | 68 | 49 | 49 | 68 | BUY:5, CRAFT_AND_EQUIP:5, MOVE_BENCH:47, PASS:10, SELL:1 | 1 | 5 | 6 | 48 | 0 | 68 | board_stabilization_evidence_inconclusive:58, not_a_confirmed_policy_action:10 | — | — |

Seleção válida exige sampled/active strategy, log-probability e boundary coerentes; entre boundaries, a estratégia deve persistir sem novo sample. A coerência econômica usa apenas sinais observáveis e inconclusivos permanecem explicitamente separados. A tabela cruza ações e rewards por postura, mas não presume que a reward econômica seja condicionada ao rótulo.

## Avaliação da retenção de excesso

| Avaliação | Decisões |
|---|---:|
| inconclusive | 142 |
| not_applicable | 1068 |

Oportunidade confirmada exige evidência legal e acionável; retenção justificada exige plano futuro explícito entregue ao PPO. Ausência de oportunidade ou de evidência suficiente permanece inconclusiva.

## Resultado por partida e jogador

| Partida | Jogador | Decisões | Rodadas | Investiu excesso | Benefício imediato | Sem benefício evidenciado | Gastos abaixo de 50 com urgência | Gastos abaixo de 50 sem urgência evidenciada | Reteve excesso | Retenção planejada | Rodadas retendo | HP caiu depois | Força caiu depois | Upgrades ignorados | XP ignorado | Colocações observadas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 89454ba4-db2e-4d0a-a61d-b5c5794c2606 | 0 | 126 | 31 | 4 | 3 | 1 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 89454ba4-db2e-4d0a-a61d-b5c5794c2606 | 1 | 111 | 24 | 1 | 1 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 89454ba4-db2e-4d0a-a61d-b5c5794c2606 | 2 | 109 | 26 | 2 | 0 | 2 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 89454ba4-db2e-4d0a-a61d-b5c5794c2606 | 3 | 163 | 35 | 1 | 0 | 1 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 89454ba4-db2e-4d0a-a61d-b5c5794c2606 | 4 | 143 | 33 | 2 | 2 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 89454ba4-db2e-4d0a-a61d-b5c5794c2606 | 5 | 242 | 44 | 2 | 0 | 2 | 0 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 89454ba4-db2e-4d0a-a61d-b5c5794c2606 | 6 | 230 | 44 | 3 | 0 | 3 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| 89454ba4-db2e-4d0a-a61d-b5c5794c2606 | 7 | 86 | 23 | 9 | 9 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |

