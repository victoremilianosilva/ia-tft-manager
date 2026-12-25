<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: 89454ba4-db2e-4d0a-a61d-b5c5794c2606
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 44 / 249
- Jogadores: 8 · decisões: 1343 · resultados de round: 260 · achados: 268

## Decisões PPO × Evaluator

- Contextos do Evaluator: 1210
- Ações PPO: 995
- Correlações exatas: 1210
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 154 · rounds: 31 · achados: 38
- Ações: BUY: 8, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 94, PASS: 43
- Estratégias: UNKNOWN: 154
- Δ ouro observado: média 1.798701 (n=154)
- Δ HP observado: média -0.649351 (n=154)
- Δ nível observado: média 0.025974 (n=154)
- Recompensa média registrada: -0.040034

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-6 · step 154 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 9.0, ouro 277, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 277, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 33, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 105** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 105, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 106** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 106, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 177** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 177, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 249** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 249, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 309** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 309, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 383** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 383, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 454** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 454, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 516** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 516, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 594** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 594, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 666** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 666, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 740** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 740, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-6: placement —, recompensa de combate 3.1117231845855713 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate 2.9617230892181396 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate 3.0551483631134033 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate 3.1551482677459717 (correlação; não prova causalidade).
- Round 5-6: placement 5, recompensa de combate -2.7496767044067383 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 113 · rounds: 24 · achados: 27
- Ações: BUY: 8, CRAFT_AND_EQUIP: 5, MOVE_BENCH: 77, PASS: 23
- Estratégias: UNKNOWN: 113
- Δ ouro observado: média 1.707965 (n=113)
- Δ HP observado: média -0.884956 (n=113)
- Δ nível observado: média 0.035398 (n=113)
- Recompensa média registrada: -0.217456

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-6 · step 113 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 3.0, ouro 193, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 193, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 33, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 34** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 34, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 106** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 106, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 107** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 107, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 179** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 179, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 251** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 251, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 314** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 314, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 394** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 394, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 472** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 472, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 551** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 551, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 632** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 632, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 709** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 709, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_2_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 3-6: placement —, recompensa de combate -2.782783031463623 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate 2.7162978649139404 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.7751004695892334 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.7751004695892334 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 4-6: placement 7, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 124 · rounds: 26 · achados: 23
- Ações: BUY: 6, CRAFT_AND_EQUIP: 5, MOVE_BENCH: 81, PASS: 32
- Estratégias: UNKNOWN: 124
- Δ ouro observado: média 1.774194 (n=124)
- Δ HP observado: média -0.806452 (n=124)
- Δ nível observado: média 0.032258 (n=124)
- Recompensa média registrada: -0.126513

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-1 · step 124 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 15.0, ouro 220, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 220, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 33, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 105** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 105, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 248** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 248, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 308** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 308, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 381** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 381, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 585** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 585, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 657** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 657, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 731** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 731, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 803** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 803, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 1011** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1011, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 15, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 1089** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1089, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 1168** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1168, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 17, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-1: placement —, recompensa de combate -2.5370495319366455 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.725100517272949 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.5827829837799072 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate 2.76159405708313 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement 6, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 180 · rounds: 35 · achados: 27
- Ações: BUY: 7, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 1, MOVE_BENCH: 120, PASS: 44, SELL: 1
- Estratégias: UNKNOWN: 180
- Δ ouro observado: média 1.75 (n=180)
- Δ HP observado: média -0.555556 (n=180)
- Δ nível observado: média 0.022222 (n=180)
- Recompensa média registrada: 0.092526

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-3 · step 180 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 12.0, ouro 315, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 315, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 33, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 105** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 105, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 605** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 605, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 682** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 682, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 744** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 744, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 961** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 961, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 14, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 1025** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1025, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 15, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 1102** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1102, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 1165** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1165, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 17, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1570** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1570, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 22, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1636** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1636, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 23, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 5-2 · step 1988** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1988, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 27, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 5-3: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate 2.9117231369018555 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate 3.1854090690612793 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate -2.78214430809021 (correlação; não prova causalidade).
- Round 6-3: placement 3, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 166 · rounds: 33 · achados: 37
- Ações: BUY: 6, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 1, MOVE_BENCH: 109, PASS: 43
- Estratégias: UNKNOWN: 166
- Δ ouro observado: média 1.843373 (n=166)
- Δ HP observado: média -0.60241 (n=166)
- Δ nível observado: média 0.024096 (n=166)
- Recompensa média registrada: 0.051147

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-1 · step 166 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 7.0, ouro 306, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 306, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 33, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 105** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 105, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 176** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 176, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 247** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 247, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 307** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 307, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 381** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 381, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 453** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 453, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 531** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 531, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 604** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 604, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 679** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 679, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 751** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 751, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 823** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 823, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 5-1: placement —, recompensa de combate 3.0551483631134033 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -2.832144260406494 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate -2.832144260406494 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate -2.9321441650390625 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement 4, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).

## Jogador 6

- Decisões: 249 · rounds: 44 · achados: 52
- Ações: BUY: 7, BUY_XP: 2, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 183, PASS: 48
- Estratégias: UNKNOWN: 249
- Δ ouro observado: média 1.638554 (n=249)
- Δ HP observado: média -0.401606 (n=249)
- Δ nível observado: média 0.02008 (n=249)
- Recompensa média registrada: 0.128089

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-5 · step 249 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 14.0, ouro 408, nível 7, tabuleiro 7 unidades.
  - Depois: HP 0.0, ouro 408, nível 7, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 33, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 34** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 34, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 106** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 106, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 179** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 179, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 251** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 251, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 311** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 311, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 383** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 383, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 455** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 455, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 528** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 528, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 600** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 600, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 672** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 672, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 744** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 744, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_6_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 6-5: placement —, recompensa de combate 2.8853516578674316 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 2.955148220062256 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 7-2: placement —, recompensa de combate 3.0640275478363037 (correlação; não prova causalidade).
- Round 7-3: placement —, recompensa de combate -2.75 (correlação; não prova causalidade).
- Round 7-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-5: placement 2, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 249 · rounds: 44 · achados: 35
- Ações: BUY: 7, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 177, PASS: 56
- Estratégias: UNKNOWN: 249
- Δ ouro observado: média 1.722892 (n=249)
- Δ HP observado: média -0.389558 (n=249)
- Δ nível observado: média 0.02008 (n=249)
- Recompensa média registrada: 0.128125

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-5 · step 249 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 3.0, ouro 428, nível 7, tabuleiro 7 unidades.
  - Depois: HP 3.0, ouro 429, nível 7, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 33, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 105** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 105, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 106** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 106, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 178** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 178, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 251** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 251, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 311** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 311, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 536** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 536, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 610** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 610, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 688** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 688, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 965** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 965, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 14, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 1025** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1025, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 15, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 1101** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1101, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_7_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 6-5: placement —, recompensa de combate -2.7321441173553467 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 3.225743055343628 (correlação; não prova causalidade).
- Round 7-2: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 7-3: placement —, recompensa de combate 2.956237554550171 (correlação; não prova causalidade).
- Round 7-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-5: placement 1, recompensa de combate 3.0140275955200195 (correlação; não prova causalidade).

## Jogador 8

- Decisões: 108 · rounds: 23 · achados: 29
- Ações: BUY: 5, BUY_XP: 9, CRAFT_AND_EQUIP: 5, MOVE_BENCH: 57, PASS: 32
- Estratégias: UNKNOWN: 108
- Δ ouro observado: média 1.37963 (n=108)
- Δ HP observado: média -0.925926 (n=108)
- Δ nível observado: média 0.046296 (n=108)
- Recompensa média registrada: -0.256194

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-5 · step 108 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 5.0, ouro 149, nível 7, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 149, nível 7, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 33, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 105** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 105, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 106** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 106, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 177** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 177, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 248** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 248, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 308** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 308, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 382** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 382, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 454** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 454, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 518** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 518, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 593** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 593, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 665** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 665, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '2 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 729** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 3 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 729, 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\player_8_log.tft', 'warning': '3 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 3-5: placement —, recompensa de combate -2.782783031463623 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.8751003742218018 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.7327828407287598 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.8251004219055176 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.7751004695892334 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement 8, recompensa de combate -2.725100517272949 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
