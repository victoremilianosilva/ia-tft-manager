<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: 3b8c9e52-92ae-45a8-b2a4-02c9474e405b
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 41 / 143
- Jogadores: 8 · decisões: 555 · resultados de round: 241 · achados: 252

## Decisões PPO × Evaluator

- Contextos do Evaluator: 790
- Ações PPO: 555
- Correlações exatas: 553
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 98 · rounds: 39 · achados: 29
- Ações: BUY: 26, BUY_XP: 45, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 5, MOVE_BOARD: 1, SELL: 12
- Estratégias: UNKNOWN: 98
- Δ ouro observado: média -2.295918 (n=98)
- Δ HP observado: média 0.0 (n=98)
- Δ nível observado: média 0.05102 (n=98)
- Recompensa média registrada: 0.000231

### Decisões representativas

- **Round 5-6 · step 100 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 7.0, ouro 0, nível 9, tabuleiro 9 unidades.
  - Depois: HP 7.0, ouro 2, nível 9, tabuleiro 9 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-1 · step 137 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 7.0, ouro 6, nível 9, tabuleiro 9 unidades.
  - Depois: HP 7.0, ouro 2, nível 9, tabuleiro 9 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 5, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 1, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 5-6 · step 100** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_Gromp18_AP) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 100.
  - Evidência compacta: {'buy_step': 99, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 81** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 764** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 813** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 861** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 912** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 960** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-3 · step 1021** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1081** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-6 · step 1201** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_1_log.tft'}

### Resultados de round

- Round 6-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate 3.146806001663208 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 3.0354089736938477 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 3.0354089736938477 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement 3, recompensa de combate -2.75 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 40 · rounds: 19 · achados: 39
- Ações: BUY: 2, BUY_XP: 5, MOVE_BENCH: 2, MOVE_BOARD: 9, PASS: 1, REROLL: 21
- Estratégias: UNKNOWN: 40
- Δ ouro observado: média -1.7 (n=40)
- Δ HP observado: média 0.0 (n=40)
- Δ nível observado: média 0.025 (n=40)
- Recompensa média registrada: 0.000438

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-2 · step 59 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 5.0, ouro 81, nível 6, tabuleiro 2 unidades.
  - Depois: HP 5.0, ouro 81, nível 6, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 80** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 81** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 128** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 129** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 177** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 178** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 225** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 226** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 272** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 273** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 320** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_2_log.tft'}

### Resultados de round

- Round 3-2: placement —, recompensa de combate -2.687049627304077 (correlação; não prova causalidade).
- Round 3-3: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 3-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 3-5: placement —, recompensa de combate -2.687049627304077 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.914036750793457 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.9821441173553467 (correlação; não prova causalidade).
- Round 4-2: placement 8, recompensa de combate -2.9821441173553467 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 102 · rounds: 40 · achados: 35
- Ações: BUY: 21, BUY_XP: 49, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 11, MOVE_BENCH: 5, SELL: 9
- Estratégias: UNKNOWN: 102
- Δ ouro observado: média -2.22549 (n=102)
- Δ HP observado: média 0.0 (n=102)
- Δ nível observado: média 0.068627 (n=102)
- Recompensa média registrada: -0.000326

### Decisões representativas

- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-2 · step 142 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 9.0, ouro 45, nível 10, tabuleiro 8 unidades.
  - Depois: HP 9.0, ouro 49, nível 10, tabuleiro 8 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 4, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 412** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 471** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 517** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 565** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 611** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 657** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 703** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 750** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 3 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 797** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 3 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 844** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 3 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 894** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 3 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 3 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_3_log.tft'}

### Resultados de round

- Round 6-2: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-2: placement 2, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 102 · rounds: 40 · achados: 31
- Ações: BUY: 31, BUY_XP: 47, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 5, SELL: 10
- Estratégias: UNKNOWN: 102
- Δ ouro observado: média -2.294118 (n=102)
- Δ HP observado: média 0.0 (n=102)
- Δ nível observado: média 0.058824 (n=102)
- Recompensa média registrada: 0.001211

### Decisões representativas

- **Round 5-7 · step 104 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 53.0, ouro 1, nível 9, tabuleiro 8 unidades.
  - Depois: HP 53.0, ouro 3, nível 9, tabuleiro 8 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-2 · step 142 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 19.0, ouro 3, nível 10, tabuleiro 9 unidades.
  - Depois: HP 19.0, ouro 0, nível 10, tabuleiro 9 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 5, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 1, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 5-7 · step 104** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Sejuani) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 104.
  - Evidência compacta: {'buy_step': 103, 'cost': 2, 'sale_gold_delta': 2, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 615** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 663** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 713** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 763** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 810** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 858** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 909** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 956** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-3 · step 1015** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1073** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_4_log.tft'}

### Resultados de round

- Round 6-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 3.0468060970306396 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 2.970451831817627 (correlação; não prova causalidade).
- Round 7-2: placement 1, recompensa de combate 3.0204520225524902 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 60 · rounds: 26 · achados: 25
- Ações: BUY: 12, BUY_XP: 29, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 2, MOVE_BOARD: 6, SELL: 2
- Estratégias: UNKNOWN: 60
- Δ ouro observado: média -2.266667 (n=60)
- Δ HP observado: média 0.0 (n=60)
- Δ nível observado: média 0.066667 (n=60)
- Recompensa média registrada: 0.000758

### Decisões representativas

- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-2 · step 86 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 8.0, ouro 1, nível 8, tabuleiro 7 unidades.
  - Depois: HP 8.0, ouro 1, nível 8, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 4, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 81** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 414** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 473** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 520** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 570** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 620** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 671** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 718** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 769** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 816** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 866** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_5_log.tft'}

### Resultados de round

- Round 4-2: placement —, recompensa de combate 3.1353516578674316 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.7996766567230225 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.7996766567230225 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 5-2: placement 5, recompensa de combate -2.75 (correlação; não prova causalidade).

## Jogador 6

- Decisões: 40 · rounds: 19 · achados: 37
- Ações: BUY: 2, BUY_XP: 10, CRAFT_AND_EQUIP: 2, MOVE_BOARD: 7, PASS: 1, REROLL: 18
- Estratégias: UNKNOWN: 40
- Δ ouro observado: média -2.1 (n=40)
- Δ HP observado: média 0.0 (n=40)
- Δ nível observado: média 0.05 (n=40)
- Recompensa média registrada: 0.000166

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-2 · step 59 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 10.0, ouro 30, nível 7, tabuleiro 2 unidades.
  - Depois: HP 10.0, ouro 25, nível 7, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 80** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 81** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 128** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 176** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 177** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 225** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 226** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 272** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 273** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 321** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 322** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_6_log.tft'}

### Resultados de round

- Round 3-2: placement —, recompensa de combate -2.914036750793457 (correlação; não prova causalidade).
- Round 3-3: placement —, recompensa de combate -2.914036750793457 (correlação; não prova causalidade).
- Round 3-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 3-5: placement —, recompensa de combate -2.8751003742218018 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.9821441173553467 (correlação; não prova causalidade).
- Round 4-2: placement 7, recompensa de combate -2.7751004695892334 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 70 · rounds: 30 · achados: 34
- Ações: BUY: 9, BUY_XP: 38, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 5, MOVE_BOARD: 8, SELL: 1
- Estratégias: UNKNOWN: 70
- Δ ouro observado: média -2.371429 (n=70)
- Δ HP observado: média 0.0 (n=70)
- Δ nível observado: média 0.085714 (n=70)
- Recompensa média registrada: 0.001023

### Decisões representativas

- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-6 · step 100 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 13.0, ouro 2, nível 9, tabuleiro 7 unidades.
  - Depois: HP 13.0, ouro 2, nível 9, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 5, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 1, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 4, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 81** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 82** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 131** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 178** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 228** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 274** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 321** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 322** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 369** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 415** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 474** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_7_log.tft'}

### Resultados de round

- Round 4-6: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate 2.9854090213775635 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.78214430809021 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 5-6: placement 4, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).

## Jogador 8

- Decisões: 43 · rounds: 20 · achados: 22
- Ações: BUY: 2, BUY_XP: 24, CRAFT_AND_EQUIP: 4, MOVE_BENCH: 1, MOVE_BOARD: 12
- Estratégias: UNKNOWN: 43
- Δ ouro observado: média -2.302326 (n=43)
- Δ HP observado: média 0.0 (n=43)
- Δ nível observado: média 0.116279 (n=43)
- Recompensa média registrada: 0.000228

### Decisões representativas

- **Round 1-2 · step 2 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-3 · step 63 · CRAFT_AND_EQUIP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 11.0, ouro 1, nível 8, tabuleiro 3 unidades.
  - Depois: HP 11.0, ouro 1, nível 8, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 6, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 4, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 4, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 4, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 81** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 367** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 413** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 472** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 473** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 519** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 520** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 568** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 569** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 617** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 665** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\player_8_log.tft'}

### Resultados de round

- Round 3-3: placement —, recompensa de combate -2.914036750793457 (correlação; não prova causalidade).
- Round 3-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 3-5: placement —, recompensa de combate 2.866297960281372 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.9821441173553467 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.9821441173553467 (correlação; não prova causalidade).
- Round 4-3: placement 6, recompensa de combate -3.0 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
