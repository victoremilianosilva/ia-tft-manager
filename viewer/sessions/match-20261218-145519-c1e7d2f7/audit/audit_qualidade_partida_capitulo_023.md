<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: c1e7d2f7-5dc6-40dc-9d58-542160b61762
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 41 / 136
- Jogadores: 8 · decisões: 536 · resultados de round: 256 · achados: 240

## Decisões PPO × Evaluator

- Contextos do Evaluator: 761
- Ações PPO: 536
- Correlações exatas: 526
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 66 · rounds: 33 · achados: 29
- Ações: BUY: 16, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 3, MOVE_BENCH: 25, PASS: 4, SELL: 11
- Estratégias: UNKNOWN: 66
- Δ ouro observado: média -0.227273 (n=66)
- Δ HP observado: média 0.0 (n=66)
- Δ nível observado: média 0.0 (n=66)
- Recompensa média registrada: 0.000824

### Decisões representativas

- **Round 4-5 · step 67 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 176, nível 6, tabuleiro 6 unidades.
  - Depois: HP 4.0, ouro 178, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 5-4 · step 87 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 254, nível 6, tabuleiro 6 unidades.
  - Depois: HP 4.0, ouro 257, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-1 · step 101 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 311, nível 6, tabuleiro 6 unidades.
  - Depois: HP 4.0, ouro 311, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 4-5 · step 67** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Teemo) vendida após 3 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 67.
  - Evidência compacta: {'buy_step': 64, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 5-4 · step 87** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_Krug18) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 87.
  - Evidência compacta: {'buy_step': 85, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 285** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 429** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 478** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 526** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 574** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 671** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 719** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_1_log.tft'}

### Resultados de round

- Round 5-1: placement —, recompensa de combate 2.8853516578674316 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate 3.0551483631134033 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate 3.121668577194214 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate 2.9853515625 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate 3.1051483154296875 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement 5, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 87 · rounds: 41 · achados: 46
- Ações: BUY: 14, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 4, MOVE_BENCH: 49, PASS: 6, SELL: 7
- Estratégias: UNKNOWN: 87
- Δ ouro observado: média -0.229885 (n=87)
- Δ HP observado: média 0.0 (n=87)
- Δ nível observado: média 0.0 (n=87)
- Recompensa média registrada: -0.000333

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-2 · step 135 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 29.0, ouro 375, nível 7, tabuleiro 7 unidades.
  - Depois: HP 29.0, ouro 375, nível 7, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 45** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 285** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 334** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 383** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 575** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 576** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 624** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 768** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_2_log.tft'}

### Resultados de round

- Round 6-2: placement —, recompensa de combate 3.121668577194214 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 3.121668577194214 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 3.1854090690612793 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 3.00514817237854 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 3.2300963401794434 (correlação; não prova causalidade).
- Round 7-2: placement 1, recompensa de combate 3.0204520225524902 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 70 · rounds: 33 · achados: 28
- Ações: BUY: 24, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 4, MOVE_BENCH: 17, PASS: 1, SELL: 17
- Estratégias: UNKNOWN: 70
- Δ ouro observado: média -0.271429 (n=70)
- Δ HP observado: média 0.0 (n=70)
- Δ nível observado: média 0.0 (n=70)
- Recompensa média registrada: 0.000294

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-1 · step 102 · EQUIP_FROM_INVENTORY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 262, nível 6, tabuleiro 6 unidades.
  - Depois: HP 4.0, ouro 262, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 188** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 430** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 478** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 526** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 623** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 672** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 720** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 769** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 817** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 865** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_3_log.tft'}

### Resultados de round

- Round 5-1: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate 2.8853516578674316 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement 4, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 51 · rounds: 26 · achados: 8
- Ações: BUY: 23, MOVE_BENCH: 11, PASS: 3, SELL: 14
- Estratégias: UNKNOWN: 51
- Δ ouro observado: média -0.45098 (n=51)
- Δ HP observado: média 0.0 (n=51)
- Δ nível observado: média 0.0 (n=51)
- Recompensa média registrada: 3.1e-05

### Decisões representativas

- **Round 4-7 · step 74 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 13.0, ouro 166, nível 6, tabuleiro 6 unidades.
  - Depois: HP 13.0, ouro 169, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-1 · step 78 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 13.0, ouro 181, nível 6, tabuleiro 6 unidades.
  - Depois: HP 13.0, ouro 184, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 4-7 · step 74** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 74.
  - Evidência compacta: {'buy_step': 70, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 140** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 332** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 381** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 429** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 5-1 · step 1247** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 5-1 · step 1248** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_4_log.tft'}

### Resultados de round

- Round 4-1: placement —, recompensa de combate 2.933654546737671 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement 6, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 42 · rounds: 21 · achados: 25
- Ações: BUY: 12, MOVE_BENCH: 25, PASS: 1, SELL: 4
- Estratégias: UNKNOWN: 42
- Δ ouro observado: média -0.52381 (n=42)
- Δ HP observado: média 0.0 (n=42)
- Δ nível observado: média 0.0 (n=42)
- Recompensa média registrada: 0.000597

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-3 · step 62 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 10.0, ouro 148, nível 6, tabuleiro 6 unidades.
  - Depois: HP 10.0, ouro 148, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 140** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 188** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 238** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 287** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 335** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 336** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 384** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 385** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_5_log.tft'}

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

- Decisões: 91 · rounds: 40 · achados: 44
- Ações: BUY: 18, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 9, MOVE_BENCH: 44, PASS: 2, SELL: 11
- Estratégias: UNKNOWN: 91
- Δ ouro observado: média -0.241758 (n=91)
- Δ HP observado: média 0.0 (n=91)
- Δ nível observado: média 0.0 (n=91)
- Recompensa média registrada: 0.00081

### Decisões representativas

- **Round 6-4 · step 112 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 32.0, ouro 336, nível 6, tabuleiro 6 unidades.
  - Depois: HP 32.0, ouro 339, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-1 · step 130 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 15.0, ouro 376, nível 7, tabuleiro 7 unidades.
  - Depois: HP 15.0, ouro 376, nível 7, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 6-4 · step 112** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_KogMaw18_AD) vendida após 2 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 112.
  - Evidência compacta: {'buy_step': 110, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 45** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 334** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 382** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 478** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 574** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 575** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 623** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 624** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_6_log.tft'}

### Resultados de round

- Round 6-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement 3, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 42 · rounds: 21 · achados: 28
- Ações: BUY: 15, MOVE_BENCH: 19, PASS: 1, SELL: 7
- Estratégias: UNKNOWN: 42
- Δ ouro observado: média -0.428571 (n=42)
- Δ HP observado: média 0.0 (n=42)
- Δ nível observado: média 0.0 (n=42)
- Recompensa média registrada: 0.001142

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-3 · step 62 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 12.0, ouro 139, nível 6, tabuleiro 6 unidades.
  - Depois: HP 12.0, ouro 139, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 92** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 140** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 237** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 238** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 287** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 335** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 336** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 385** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_7_log.tft'}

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

- Decisões: 87 · rounds: 41 · achados: 32
- Ações: BUY: 27, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 4, MOVE_BENCH: 29, PASS: 5, SELL: 15
- Estratégias: UNKNOWN: 87
- Δ ouro observado: média -0.356322 (n=87)
- Δ HP observado: média 0.0 (n=87)
- Δ nível observado: média 0.0 (n=87)
- Recompensa média registrada: 0.00044

### Decisões representativas

- **Round 4-6 · step 71 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 78.0, ouro 172, nível 6, tabuleiro 6 unidades.
  - Depois: HP 78.0, ouro 174, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-2 · step 135 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 3.0, ouro 358, nível 7, tabuleiro 7 unidades.
  - Depois: HP 3.0, ouro 358, nível 7, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 4-6 · step 71** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_LeBlanc) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 71.
  - Evidência compacta: {'buy_step': 67, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 92** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 623** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 672** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 721** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 769** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 914** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 963** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-3 · step 1011** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1060** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1111** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\player_8_log.tft'}

### Resultados de round

- Round 6-2: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-2: placement 2, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
