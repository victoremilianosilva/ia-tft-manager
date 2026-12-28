<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: 9e18b008-519b-48b1-9873-2119d4962e6f
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 40 / 127
- Jogadores: 8 · decisões: 759 · resultados de round: 248 · achados: 232

## Decisões PPO × Evaluator

- Contextos do Evaluator: 725
- Ações PPO: 501
- Correlações exatas: 501
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 99 · rounds: 33 · achados: 32
- Ações: BUY: 17, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 3, MOVE_BENCH: 28, PASS: 32, SELL: 12
- Estratégias: UNKNOWN: 99
- Δ ouro observado: média 3.141414 (n=99)
- Δ HP observado: média -1.010101 (n=99)
- Δ nível observado: média 0.040404 (n=99)
- Recompensa média registrada: -0.051869

### Decisões representativas

- **Round 4-5 · step 67 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 176, nível 6, tabuleiro 6 unidades.
  - Depois: HP 4.0, ouro 178, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 5-6 · step 91 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 280, nível 6, tabuleiro 6 unidades.
  - Depois: HP 4.0, ouro 284, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 5-7 · step 94 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 295, nível 6, tabuleiro 6 unidades.
  - Depois: HP 4.0, ouro 298, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-1 · step 99 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 311, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 311, nível 6, tabuleiro 0 unidades.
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

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 4-5 · step 67** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Teemo) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 67.
  - Evidência compacta: {'buy_step': 64, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 5-6 · step 91** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Lillia) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 91.
  - Evidência compacta: {'buy_step': 89, 'cost': 4, 'sale_gold_delta': 4, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 5-7 · step 94** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_Vi18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 94.
  - Evidência compacta: {'buy_step': 92, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_1_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 189, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 285** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 285, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 429** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 429, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 478** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 478, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 526** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 526, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 574** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 574, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 671** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 671, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 14, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 5-1: placement —, recompensa de combate 2.8853516578674316 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate 3.00514817237854 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate 3.121668577194214 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate 3.1051483154296875 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate 3.0551483631134033 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement 5, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 103 · rounds: 34 · achados: 31
- Ações: BUY: 13, CRAFT_AND_EQUIP: 4, EQUIP_FROM_INVENTORY: 3, MOVE_BENCH: 44, PASS: 31, SELL: 8
- Estratégias: UNKNOWN: 103
- Δ ouro observado: média 2.825243 (n=103)
- Δ HP observado: média -0.970874 (n=103)
- Δ nível observado: média 0.038835 (n=103)
- Recompensa média registrada: 0.114519

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-2 · step 103 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 14.0, ouro 291, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 291, nível 6, tabuleiro 0 unidades.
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

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 45** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 45, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 189, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 285** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 285, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 286, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 334** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 334, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 383** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 383, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 575** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 575, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 576** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 576, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 624** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 624, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 13, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 768** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 768, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 5-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate 3.196805953979492 (correlação; não prova causalidade).
- Round 6-2: placement 3, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 99 · rounds: 33 · achados: 28
- Ações: BUY: 24, CRAFT_AND_EQUIP: 5, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 22, PASS: 29, SELL: 17
- Estratégias: UNKNOWN: 99
- Δ ouro observado: média 2.636364 (n=99)
- Δ HP observado: média -1.010101 (n=99)
- Δ nível observado: média 0.040404 (n=99)
- Recompensa média registrada: 0.009073

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-1 · step 99 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 3.0, ouro 261, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 261, nível 6, tabuleiro 0 unidades.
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
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 188** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 188, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 430** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 430, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 478** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 478, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 526** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 526, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 623** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 623, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 13, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 672** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 672, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 14, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 720** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 720, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 15, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 769** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 769, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 817** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 817, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 17, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 865** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 865, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 18, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 5-1: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate 2.955148220062256 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement 4, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 78 · rounds: 26 · achados: 11
- Ações: BUY: 24, MOVE_BENCH: 15, PASS: 26, SELL: 13
- Estratégias: UNKNOWN: 78
- Δ ouro observado: média 2.307692 (n=78)
- Δ HP observado: média -1.282051 (n=78)
- Δ nível observado: média 0.051282 (n=78)
- Recompensa média registrada: -0.137332

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-1 · step 78 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 13.0, ouro 180, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 180, nível 6, tabuleiro 0 unidades.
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
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 140** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 140, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 332** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 332, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 381** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 381, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 429** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 429, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 5-1 · step 1239** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1239, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 26, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 5-1 · step 1240** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1240, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 26, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 5-2 · step 1278** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1278, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 27, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 5-2 · step 1279** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1279, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 27, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 5-3 · step 1315** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1315, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 28, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 5-3 · step 1316** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1316, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_4_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 28, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-1: placement —, recompensa de combate 2.933654546737671 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement 6, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 63 · rounds: 21 · achados: 25
- Ações: BUY: 12, MOVE_BENCH: 29, PASS: 18, SELL: 4
- Estratégias: UNKNOWN: 63
- Δ ouro observado: média 2.349206 (n=63)
- Δ HP observado: média -1.587302 (n=63)
- Δ nível observado: média 0.063492 (n=63)
- Recompensa média registrada: -0.453703

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-3 · step 63 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 10.0, ouro 148, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 148, nível 6, tabuleiro 0 unidades.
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
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 140** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 140, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 188** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 188, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 189, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 238** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 238, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 286, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 287** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 287, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 335** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 335, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 336** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 336, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 384** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 384, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 385** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 385, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 3-3: placement —, recompensa de combate -2.5370495319366455 (correlação; não prova causalidade).
- Round 3-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 3-5: placement —, recompensa de combate -2.5370495319366455 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate 2.8615942001342773 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.899676561355591 (correlação; não prova causalidade).
- Round 4-3: placement 8, recompensa de combate -2.6251003742218018 (correlação; não prova causalidade).

## Jogador 6

- Decisões: 127 · rounds: 40 · achados: 44
- Ações: BUY: 17, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 11, MOVE_BENCH: 47, PASS: 35, SELL: 10
- Estratégias: UNKNOWN: 127
- Δ ouro observado: média 2.905512 (n=127)
- Δ HP observado: média -0.787402 (n=127)
- Δ nível observado: média 0.03937 (n=127)
- Recompensa média registrada: 0.204044

### Decisões representativas

- **Round 5-3 · step 82 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 62.0, ouro 248, nível 6, tabuleiro 6 unidades.
  - Depois: HP 62.0, ouro 251, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-1 · step 127 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 13.0, ouro 369, nível 7, tabuleiro 7 unidades.
  - Depois: HP 0.0, ouro 369, nível 7, tabuleiro 0 unidades.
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

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 5-3 · step 82** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Hecarim) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 82.
  - Evidência compacta: {'buy_step': 80, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 45** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 45, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 93, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 141, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 334** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 334, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 382** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 382, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 478** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 478, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 574** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 574, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 575** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 575, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 623** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 623, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 13, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 624** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 624, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_6_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 13, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 6-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 3.135409116744995 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement 2, recompensa de combate -2.75 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 63 · rounds: 21 · achados: 28
- Ações: BUY: 15, MOVE_BENCH: 23, PASS: 18, SELL: 7
- Estratégias: UNKNOWN: 63
- Δ ouro observado: média 2.206349 (n=63)
- Δ HP observado: média -1.587302 (n=63)
- Δ nível observado: média 0.063492 (n=63)
- Recompensa média registrada: -0.380798

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-3 · step 63 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 12.0, ouro 139, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 139, nível 6, tabuleiro 0 unidades.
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
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 92** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 92, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 140** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 140, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 141, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 189, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 237, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': '2 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 238** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 238, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 286, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 287** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 287, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 335** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 335, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 336** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 336, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 385** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 385, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_7_log.tft', 'warning': '2 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 3-3: placement —, recompensa de combate -2.5827829837799072 (correlação; não prova causalidade).
- Round 3-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 3-5: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.6327829360961914 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 4-3: placement 7, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).

## Jogador 8

- Decisões: 127 · rounds: 40 · achados: 32
- Ações: BUY: 27, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 4, MOVE_BENCH: 27, PASS: 48, SELL: 14
- Estratégias: UNKNOWN: 127
- Δ ouro observado: média 2.732283 (n=127)
- Δ HP observado: média -0.535433 (n=127)
- Δ nível observado: média 0.03937 (n=127)
- Recompensa média registrada: 0.336697

### Decisões representativas

- **Round 4-6 · step 71 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 78.0, ouro 172, nível 6, tabuleiro 6 unidades.
  - Depois: HP 78.0, ouro 174, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-1 · step 127 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 32.0, ouro 346, nível 7, tabuleiro 7 unidades.
  - Depois: HP 32.0, ouro 347, nível 7, tabuleiro 7 unidades.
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

- **MEDIUM · PURCHASE_REVERSED · round 4-6 · step 71** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_LeBlanc) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 71.
  - Evidência compacta: {'buy_step': 67, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 44, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 92** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 92, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 623** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 623, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 13, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 672** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 672, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 14, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 721** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 721, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 15, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 769** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 769, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 914** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 914, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 19, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 963** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 963, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 20, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-3 · step 1011** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1011, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 21, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1060** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1060, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 22, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1111** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1111, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\player_8_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 23, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 6-1: placement —, recompensa de combate 3.0216686725616455 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate 2.955148220062256 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 2.9716684818267822 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 3.196805953979492 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement 1, recompensa de combate 2.9640276432037354 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
