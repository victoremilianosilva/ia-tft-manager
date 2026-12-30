<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: ff1b8d0f-ccd6-4004-99fd-ca8ef5538d4b
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 42 / 134
- Jogadores: 8 · decisões: 778 · resultados de round: 253 · achados: 285

## Decisões PPO × Evaluator

- Contextos do Evaluator: 746
- Ações PPO: 503
- Correlações exatas: 503
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 72 · rounds: 24 · achados: 15
- Ações: BUY: 16, CRAFT_AND_EQUIP: 1, EQUIP_FROM_INVENTORY: 1, MOVE_BENCH: 23, PASS: 22, SELL: 9
- Estratégias: UNKNOWN: 72
- Δ ouro observado: média 2.486111 (n=72)
- Δ HP observado: média -1.388889 (n=72)
- Δ nível observado: média 0.055556 (n=72)
- Recompensa média registrada: -0.334687

### Decisões representativas

- **Round 3-6 · step 49 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 35.0, ouro 114, nível 5, tabuleiro 5 unidades.
  - Depois: HP 35.0, ouro 116, nível 5, tabuleiro 5 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-6 · step 72 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 1.0, ouro 179, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 179, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 3-6 · step 49** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Yunara) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 49.
  - Evidência compacta: {'buy_step': 47, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 189, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 285** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 285, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 429** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 429, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 478** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 478, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 526** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 526, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 574** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 574, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 969** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 969, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 20, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-3 · step 1017** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1017, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 21, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1067** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1067, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_1_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 22, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 3-6: placement —, recompensa de combate 2.8615942001342773 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.864036798477173 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.6251003742218018 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate 2.850498914718628 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.6251003742218018 (correlação; não prova causalidade).
- Round 4-6: placement 7, recompensa de combate -2.6251003742218018 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 126 · rounds: 40 · achados: 69
- Ações: BUY: 21, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 38, PASS: 45, SELL: 13
- Estratégias: UNKNOWN: 126
- Δ ouro observado: média 2.81746 (n=126)
- Δ HP observado: média -0.793651 (n=126)
- Δ nível observado: média 0.039683 (n=126)
- Recompensa média registrada: 0.250752

### Decisões representativas

- **Round 6-3 · step 105 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 33.0, ouro 309, nível 6, tabuleiro 6 unidades.
  - Depois: HP 33.0, ouro 312, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 6-3 · step 107 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 33.0, ouro 309, nível 6, tabuleiro 6 unidades.
  - Depois: HP 33.0, ouro 312, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-1 · step 126 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 16.0, ouro 355, nível 7, tabuleiro 7 unidades.
  - Depois: HP 0.0, ouro 355, nível 7, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 6-3 · step 105** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Rammus) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 105.
  - Evidência compacta: {'buy_step': 103, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 6-3 · step 107** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_Vi18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 107.
  - Evidência compacta: {'buy_step': 106, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 45** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 45, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 189, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 285** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 285, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 286, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 334** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 334, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 383** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 383, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 479** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 479, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 527** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 527, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 6-1: placement —, recompensa de combate 3.0716686248779297 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 2.955148220062256 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement 3, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 80 · rounds: 27 · achados: 21
- Ações: BUY: 21, MOVE_BENCH: 23, PASS: 24, SELL: 12
- Estratégias: UNKNOWN: 80
- Δ ouro observado: média 2.35 (n=80)
- Δ HP observado: média -1.25 (n=80)
- Δ nível observado: média 0.05 (n=80)
- Recompensa média registrada: -0.095527

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-2 · step 80 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 11.0, ouro 188, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 188, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 188** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 188, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 430** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 430, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 478** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 478, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 526** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 526, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 575** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 575, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 720** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 720, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 15, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 768** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 768, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 817** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 817, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 17, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 865** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 865, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 18, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 913** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 913, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 19, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-2: placement —, recompensa de combate 2.8836545944213867 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate 2.9617230892181396 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 5-2: placement 6, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 80 · rounds: 27 · achados: 17
- Ações: BUY: 23, CRAFT_AND_EQUIP: 1, MOVE_BENCH: 21, PASS: 23, SELL: 12
- Estratégias: UNKNOWN: 80
- Δ ouro observado: média 2.3875 (n=80)
- Δ HP observado: média -1.25 (n=80)
- Δ nível observado: média 0.05 (n=80)
- Recompensa média registrada: -0.131381

### Decisões representativas

- **Round 4-1 · step 55 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 59.0, ouro 107, nível 5, tabuleiro 5 unidades.
  - Depois: HP 59.0, ouro 109, nível 5, tabuleiro 5 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-2 · step 80 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 10.0, ouro 191, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 191, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 4-1 · step 55** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Warwick) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 55.
  - Evidência compacta: {'buy_step': 53, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 140** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 140, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 332** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 332, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 381** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 381, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 429** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 429, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 478** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 478, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1062** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1062, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 22, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1110** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1110, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 23, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1111** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1111, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 23, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-6 · step 1159** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1159, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 24, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-6 · step 1160** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1160, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_4_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 24, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-2: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate 2.8836545944213867 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 5-2: placement 5, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 63 · rounds: 21 · achados: 21
- Ações: BUY: 11, MOVE_BENCH: 30, PASS: 19, SELL: 3
- Estratégias: UNKNOWN: 63
- Δ ouro observado: média 2.269841 (n=63)
- Δ HP observado: média -1.587302 (n=63)
- Δ nível observado: média 0.063492 (n=63)
- Recompensa média registrada: -0.467302

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-3 · step 63 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 7.0, ouro 143, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 143, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 140** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 140, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 188** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 188, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 189, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 238** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 238, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 286, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 287** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 287, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 335** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 335, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 336** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 336, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 384** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 384, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 385** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 385, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 3-3: placement —, recompensa de combate 2.7162978649139404 (correlação; não prova causalidade).
- Round 3-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 3-5: placement —, recompensa de combate -2.8251004219055176 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.6827828884124756 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-3: placement 8, recompensa de combate -2.7996766567230225 (correlação; não prova causalidade).

## Jogador 6

- Decisões: 134 · rounds: 42 · achados: 44
- Ações: BUY: 21, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 11, MOVE_BENCH: 45, PASS: 39, SELL: 11
- Estratégias: UNKNOWN: 134
- Δ ouro observado: média 3.104478 (n=134)
- Δ HP observado: média -0.746269 (n=134)
- Δ nível observado: média 0.037313 (n=134)
- Recompensa média registrada: 0.307877

### Decisões representativas

- **Round 5-7 · step 95 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 87.0, ouro 323, nível 6, tabuleiro 6 unidades.
  - Depois: HP 87.0, ouro 326, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 6-2 · step 101 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 71.0, ouro 344, nível 6, tabuleiro 6 unidades.
  - Depois: HP 71.0, ouro 347, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-3 · step 134 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 16.0, ouro 416, nível 7, tabuleiro 7 unidades.
  - Depois: HP 0.0, ouro 416, nível 7, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 5-7 · step 95** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 95.
  - Evidência compacta: {'buy_step': 94, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 6-2 · step 101** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Cassiopeia) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 101.
  - Evidência compacta: {'buy_step': 99, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 45** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 45, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 93, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 141, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 334** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 334, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 382** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 382, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 526** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 526, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 527** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 527, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 575** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 575, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 671** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 671, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 14, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 6-3: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 3.2336747646331787 (correlação; não prova causalidade).
- Round 7-2: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 7-3: placement 2, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 134 · rounds: 42 · achados: 78
- Ações: BUY: 22, CRAFT_AND_EQUIP: 4, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 41, PASS: 51, SELL: 14
- Estratégias: UNKNOWN: 134
- Δ ouro observado: média 2.686567 (n=134)
- Δ HP observado: média -0.679104 (n=134)
- Δ nível observado: média 0.037313 (n=134)
- Recompensa média registrada: 0.122405

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-3 · step 134 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 9.0, ouro 359, nível 7, tabuleiro 7 unidades.
  - Depois: HP 9.0, ouro 360, nível 7, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 92** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 92, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 140** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 140, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 141, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 189, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': '2 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 238** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 238, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 286, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 287** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 287, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 335** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 335, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 336** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 336, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 385** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 385, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_7_log.tft', 'warning': '2 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 6-3: placement —, recompensa de combate 3.085409164428711 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 3.135409116744995 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-2: placement —, recompensa de combate 3.130096435546875 (correlação; não prova causalidade).
- Round 7-3: placement 1, recompensa de combate 3.1257431507110596 (correlação; não prova causalidade).

## Jogador 8

- Decisões: 89 · rounds: 30 · achados: 19
- Ações: BUY: 23, MOVE_BENCH: 24, PASS: 27, SELL: 15
- Estratégias: UNKNOWN: 89
- Δ ouro observado: média 2.505618 (n=89)
- Δ HP observado: média -1.123596 (n=89)
- Δ nível observado: média 0.044944 (n=89)
- Recompensa média registrada: -0.048164

### Decisões representativas

- **Round 5-3 · step 82 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 5.0, ouro 190, nível 6, tabuleiro 6 unidades.
  - Depois: HP 5.0, ouro 193, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-5 · step 89 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 5.0, ouro 223, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 223, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 5-3 · step 82** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Hecarim) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 82.
  - Evidência compacta: {'buy_step': 78, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 92** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 92, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 575** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 575, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 623** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 623, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 13, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 865** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 865, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 18, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 914** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 914, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 19, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 962** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 962, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 20, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-3 · step 1012** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1012, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 21, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1062** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1062, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 22, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1110** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1110, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 23, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-6 · step 1160** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1160, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 24, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-5: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.7996766567230225 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate 2.955148220062256 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement 4, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
