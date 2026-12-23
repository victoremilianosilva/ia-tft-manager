<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: 6b106837-db48-4e13-94cd-32ea0c3fbafd
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 41 / 122
- Jogadores: 8 · decisões: 704 · resultados de round: 250 · achados: 310

## Decisões PPO × Evaluator

- Contextos do Evaluator: 685
- Ações PPO: 423
- Correlações exatas: 685
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 73 · rounds: 27 · achados: 35
- Ações: BUY: 21, CRAFT_AND_EQUIP: 2, MOVE_BENCH: 12, PASS: 25, SELL: 13
- Estratégias: UNKNOWN: 73
- Δ ouro observado: média 2.780822 (n=73)
- Δ HP observado: média -1.369863 (n=73)
- Δ nível observado: média 0.054795 (n=73)
- Recompensa média registrada: -0.348271

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-2 · step 73 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 1.0, ouro 203, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 203, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 21, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 69, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 117, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 165** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 165, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 213** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 213, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 261** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 261, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 310** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 310, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 347** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 347, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 396** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 396, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 444** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 444, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 492** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 492, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 11, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 540** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 540, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_1_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-2: placement —, recompensa de combate -2.6251003742218018 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate 3.0336546897888184 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate 2.8004989624023438 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-2: placement 6, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 96 · rounds: 34 · achados: 57
- Ações: BUY: 17, CRAFT_AND_EQUIP: 6, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 27, PASS: 32, SELL: 12
- Estratégias: UNKNOWN: 96
- Δ ouro observado: média 3.125 (n=96)
- Δ HP observado: média -1.041667 (n=96)
- Δ nível observado: média 0.041667 (n=96)
- Recompensa média registrada: 0.182139

### Decisões representativas

- **Round 3-3 · step 37 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 91.0, ouro 61, nível 5, tabuleiro 5 unidades.
  - Depois: HP 91.0, ouro 62, nível 5, tabuleiro 5 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-2 · step 96 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 16.0, ouro 300, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 300, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 3-3 · step 37** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Yorick) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 37.
  - Evidência compacta: {'buy_step': 34, 'cost': 1, 'sale_gold_delta': 1, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 21, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 117, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 165** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 165, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 166** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 166, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 214** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 214, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 262** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 262, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 263** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 263, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 311** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 311, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 312** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 312, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 349** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 349, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 350** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 350, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_2_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 5-2: placement —, recompensa de combate 2.955148220062256 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate 2.955148220062256 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate -2.832144260406494 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate -2.7996766567230225 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-2: placement 3, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 76 · rounds: 28 · achados: 37
- Ações: BUY: 20, CRAFT_AND_EQUIP: 3, MOVE_BENCH: 13, PASS: 29, SELL: 11
- Estratégias: UNKNOWN: 76
- Δ ouro observado: média 2.605263 (n=76)
- Δ HP observado: média -1.315789 (n=76)
- Δ nível observado: média 0.052632 (n=76)
- Recompensa média registrada: 0.008314

### Decisões representativas

- **Round 4-7 · step 67 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 44.0, ouro 158, nível 6, tabuleiro 6 unidades.
  - Depois: HP 44.0, ouro 160, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-3 · step 76 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 14.0, ouro 198, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 198, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 4-7 · step 67** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Elise) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 67.
  - Evidência compacta: {'buy_step': 66, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 21, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 165** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 165, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 214** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 214, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 540** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 540, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 576** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 576, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 13, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 611** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 611, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 14, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 659** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 659, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 15, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 660** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 660, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 15, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 709** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 709, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 710** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 710, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 759** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 759, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_3_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 17, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-3: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate 2.983654499053955 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.725100517272949 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 5-3: placement 5, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 63 · rounds: 23 · achados: 8
- Ações: BUY: 18, MOVE_BENCH: 17, PASS: 21, SELL: 7
- Estratégias: UNKNOWN: 63
- Δ ouro observado: média 2.31746 (n=63)
- Δ HP observado: média -1.587302 (n=63)
- Δ nível observado: média 0.063492 (n=63)
- Recompensa média registrada: -0.351532

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-5 · step 63 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 10.0, ouro 146, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 146, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 21, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_4_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 398** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 398, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 446** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 446, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 542** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 542, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 590** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 590, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 13, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 628** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 628, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_4_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 14, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1041** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1041, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_4_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 23, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1042** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1042, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_4_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 23, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 3-5: placement —, recompensa de combate -2.5370495319366455 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.725100517272949 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.8251004219055176 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.864036798477173 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement 8, recompensa de combate -2.8140368461608887 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 82 · rounds: 30 · achados: 29
- Ações: BUY: 15, CRAFT_AND_EQUIP: 4, EQUIP_FROM_INVENTORY: 4, MOVE_BENCH: 25, PASS: 28, SELL: 6
- Estratégias: UNKNOWN: 82
- Δ ouro observado: média 2.914634 (n=82)
- Δ HP observado: média -1.219512 (n=82)
- Δ nível observado: média 0.04878 (n=82)
- Recompensa média registrada: -0.049174

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-5 · step 82 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 14.0, ouro 239, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 239, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 21, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 165** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 165, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 213** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 213, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 214** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 214, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 262** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 262, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 263** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 263, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 312** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 312, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 540** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 540, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 12, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 588** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 588, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 13, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 625** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 625, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 14, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 673** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 673, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 15, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 722** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 722, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_5_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 16, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-5: placement —, recompensa de combate -2.725100517272949 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate 2.8836545944213867 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.78214430809021 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.832144260406494 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement 4, recompensa de combate -2.8821442127227783 (correlação; não prova causalidade).

## Jogador 6

- Decisões: 122 · rounds: 41 · achados: 55
- Ações: BUY: 14, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 6, MOVE_BENCH: 48, PASS: 40, SELL: 7
- Estratégias: UNKNOWN: 122
- Δ ouro observado: média 3.122951 (n=122)
- Δ HP observado: média -0.819672 (n=122)
- Δ nível observado: média 0.040984 (n=122)
- Recompensa média registrada: 0.238251

### Decisões representativas

- **Round 6-3 · step 97 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 75.0, ouro 322, nível 6, tabuleiro 6 unidades.
  - Depois: HP 75.0, ouro 325, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-2 · step 122 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 5.0, ouro 381, nível 7, tabuleiro 7 unidades.
  - Depois: HP 0.0, ouro 381, nível 7, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 6-3 · step 97** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_KhaZix) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 97.
  - Evidência compacta: {'buy_step': 95, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 21, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 69, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 117, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 309** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 309, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 310** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 310, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 346** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 346, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 347** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 347, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 395** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 395, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 396** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 396, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 9, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 445** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 445, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 446** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 446, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_6_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 10, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 6-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 7-2: placement 2, recompensa de combate -2.75 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 122 · rounds: 41 · achados: 79
- Ações: BUY: 21, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 3, MOVE_BENCH: 31, PASS: 48, SELL: 12
- Estratégias: UNKNOWN: 122
- Δ ouro observado: média 3.163934 (n=122)
- Δ HP observado: média -0.516393 (n=122)
- Δ nível observado: média 0.040984 (n=122)
- Recompensa média registrada: 0.279659

### Decisões representativas

- **Round 6-1 · step 91 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 37.0, ouro 286, nível 6, tabuleiro 6 unidades.
  - Depois: HP 37.0, ouro 289, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 6-2 · step 95 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 37.0, ouro 300, nível 6, tabuleiro 6 unidades.
  - Depois: HP 37.0, ouro 303, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-2 · step 122 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 37.0, ouro 385, nível 7, tabuleiro 7 unidades.
  - Depois: HP 37.0, ouro 386, nível 7, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 6-1 · step 91** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Azir) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 91.
  - Evidência compacta: {'buy_step': 88, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 6-2 · step 95** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_CrimsonRaptor18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 95.
  - Evidência compacta: {'buy_step': 94, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 21, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 69, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 117, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 118** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 118, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 166** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 166, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': '1 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 167** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 167, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 4, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 215** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 215, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': '2 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 216** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 216, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 5, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 265** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 265, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': '2 tank(s) posicionados atrás', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 266** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 266, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_7_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 6, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 6-2: placement —, recompensa de combate 3.0716686248779297 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 3.0216686725616455 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 3.0216686725616455 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 3.0716686248779297 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 3.1257431507110596 (correlação; não prova causalidade).
- Round 7-2: placement 1, recompensa de combate 2.9640276432037354 (correlação; não prova causalidade).

## Jogador 8

- Decisões: 70 · rounds: 26 · achados: 10
- Ações: BUY: 14, CRAFT_AND_EQUIP: 1, MOVE_BENCH: 22, PASS: 24, SELL: 9
- Estratégias: UNKNOWN: 70
- Δ ouro observado: média 2.714286 (n=70)
- Δ HP observado: média -1.428571 (n=70)
- Δ nível observado: média 0.057143 (n=70)
- Recompensa média registrada: -0.23555

### Decisões representativas

- **Round 4-6 · step 64 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 14.0, ouro 161, nível 6, tabuleiro 6 unidades.
  - Depois: HP 14.0, ouro 163, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-1 · step 70 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 2.0, ouro 190, nível 6, tabuleiro 6 unidades.
  - Depois: HP 0.0, ouro 190, nível 6, tabuleiro 0 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 4-6 · step 64** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Kayle) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 64.
  - Evidência compacta: {'buy_step': 61, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 21, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_8_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 1, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 69, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_8_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 2, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 117, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_8_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 3, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 309** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 309, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_8_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 7, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 345** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 345, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_8_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 8, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1036** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1036, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_8_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 23, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 4-6 · step 1072** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1072, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_8_log.tft', 'warning': '1 carry(s) expostos na frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 24, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 5-1 · step 1161** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1161, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_8_log.tft', 'warning': 'sem frontline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 26, 'action_line': None, 'action': None, 'action_reward': None}
- **LOW · TEXT_POSITION_WARNING · round 5-1 · step 1162** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': 1162, 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\player_8_log.tft', 'warning': 'sem backline', 'classification': 'outside_active_action_window', 'active_action_window': False, 'duplicate_in_scope': False, 'board_snapshot_sequence': 26, 'action_line': None, 'action': None, 'action_reward': None}

### Resultados de round

- Round 4-1: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate 2.8004989624023438 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.8140368461608887 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement 7, recompensa de combate -2.78214430809021 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
