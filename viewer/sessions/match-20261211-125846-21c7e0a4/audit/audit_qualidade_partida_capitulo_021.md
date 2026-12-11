<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: 21c7e0a4-bc76-4c71-a49e-7cb56a3c3558
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 37 / 123
- Jogadores: 8 · decisões: 516 · resultados de round: 237 · achados: 217

## Decisões PPO × Evaluator

- Contextos do Evaluator: 732
- Ações PPO: 516
- Correlações exatas: 506
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 55 · rounds: 27 · achados: 16
- Ações: BUY: 14, BUY_XP: 26, MOVE_BENCH: 3, MOVE_BOARD: 12
- Estratégias: UNKNOWN: 55
- Δ ouro observado: média -2.363636 (n=55)
- Δ HP observado: média 0.0 (n=55)
- Δ nível observado: média 0.072727 (n=55)
- Recompensa média registrada: -0.000816

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-2 · step 81 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 13.0, ouro 11, nível 8, tabuleiro 8 unidades.
  - Depois: HP 13.0, ouro 7, nível 8, tabuleiro 8 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 522** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 569** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 802** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 850** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 896** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 954** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-3 · step 1000** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1048** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1095** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-6 · step 1141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_1_log.tft'}

### Resultados de round

- Round 4-2: placement —, recompensa de combate 2.76159405708313 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.7996766567230225 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 5-2: placement 6, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 79 · rounds: 35 · achados: 51
- Ações: BUY: 15, BUY_XP: 50, EQUIP_FROM_INVENTORY: 1, MOVE_BENCH: 2, MOVE_BOARD: 11
- Estratégias: UNKNOWN: 79
- Δ ouro observado: média -2.987342 (n=79)
- Δ HP observado: média 0.0 (n=79)
- Δ nível observado: média 0.063291 (n=79)
- Recompensa média registrada: -0.001405

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-3 · step 113 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 8.0, ouro 22, nível 10, tabuleiro 9 unidades.
  - Depois: HP 8.0, ouro 18, nível 10, tabuleiro 9 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 34** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 94** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 142** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 190** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 239** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 288** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 337** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 384** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 385** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 433** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 434** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_2_log.tft'}

### Resultados de round

- Round 5-3: placement —, recompensa de combate 2.955148220062256 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate 2.9716684818267822 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate 2.935351610183716 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 6-3: placement 3, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 47 · rounds: 23 · achados: 5
- Ações: BUY: 15, BUY_XP: 22, MOVE_BENCH: 3, MOVE_BOARD: 7
- Estratégias: UNKNOWN: 47
- Δ ouro observado: média -2.425532 (n=47)
- Δ HP observado: média 0.0 (n=47)
- Δ nível observado: média 0.021277 (n=47)
- Recompensa média registrada: 0.001594

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-5 · step 69 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 9.0, ouro 2, nível 8, tabuleiro 7 unidades.
  - Depois: HP 9.0, ouro 0, nível 8, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 476** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1096** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1097** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_3_log.tft'}

### Resultados de round

- Round 3-5: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.7751004695892334 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.664036750793457 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement 7, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 58 · rounds: 28 · achados: 21
- Ações: BUY: 18, BUY_XP: 27, CRAFT_AND_EQUIP: 5, MOVE_BENCH: 4, MOVE_BOARD: 1, SELL: 3
- Estratégias: UNKNOWN: 58
- Δ ouro observado: média -2.431034 (n=58)
- Δ HP observado: média 0.0 (n=58)
- Δ nível observado: média 0.051724 (n=58)
- Recompensa média registrada: 0.000817

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-3 · step 85 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 15.0, ouro 5, nível 8, tabuleiro 8 unidades.
  - Depois: HP 15.0, ouro 1, nível 8, tabuleiro 8 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 524** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 573** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 621** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 667** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 713** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 762** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 810** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 858** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 906** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 966** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_4_log.tft'}

### Resultados de round

- Round 4-3: placement —, recompensa de combate -2.664036750793457 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.9321441650390625 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate 3.1051483154296875 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate 3.0468060970306396 (correlação; não prova causalidade).
- Round 5-3: placement 5, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 38 · rounds: 19 · achados: 37
- Ações: BUY: 9, BUY_XP: 1, MOVE_BENCH: 3, MOVE_BOARD: 25
- Estratégias: UNKNOWN: 38
- Δ ouro observado: média -0.526316 (n=38)
- Δ HP observado: média 0.0 (n=38)
- Δ nível observado: média 0.0 (n=38)
- Recompensa média registrada: 0.000541

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-1 · step 56 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 10.0, ouro 135, nível 6, tabuleiro 6 unidades.
  - Depois: HP 10.0, ouro 135, nível 6, tabuleiro 6 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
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

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 94** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 142** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 143** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 191** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 192** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 240** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 241** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 289** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 290** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 338** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_5_log.tft'}

### Resultados de round

- Round 3-1: placement —, recompensa de combate -2.864036798477173 (correlação; não prova causalidade).
- Round 3-2: placement —, recompensa de combate -2.914036750793457 (correlação; não prova causalidade).
- Round 3-3: placement —, recompensa de combate -2.6327829360961914 (correlação; não prova causalidade).
- Round 3-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 3-5: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.914036750793457 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement 8, recompensa de combate -2.8821442127227783 (correlação; não prova causalidade).

## Jogador 6

- Decisões: 86 · rounds: 37 · achados: 37
- Ações: BUY: 14, BUY_XP: 49, EQUIP_FROM_INVENTORY: 1, MOVE_BENCH: 2, MOVE_BOARD: 19, PASS: 1
- Estratégias: UNKNOWN: 86
- Δ ouro observado: média -2.639535 (n=86)
- Δ HP observado: média 0.0 (n=86)
- Δ nível observado: média 0.069767 (n=86)
- Recompensa média registrada: -0.000936

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-5 · step 122 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 29, nível 9, tabuleiro 9 unidades.
  - Depois: HP 4.0, ouro 25, nível 10, tabuleiro 9 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 710** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 756** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 804** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 851** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 897** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 954** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-3 · step 1000** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-4 · step 1046** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1092** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-5 · step 1093** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_6_log.tft'}

### Resultados de round

- Round 5-5: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate -2.78214430809021 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement 2, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 86 · rounds: 37 · achados: 41
- Ações: BUY: 15, BUY_XP: 49, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 1, MOVE_BENCH: 3, PASS: 3, SELL: 8
- Estratégias: UNKNOWN: 86
- Δ ouro observado: média -2.44186 (n=86)
- Δ HP observado: média 0.0 (n=86)
- Δ nível observado: média 0.046512 (n=86)
- Recompensa média registrada: 0.001168

### Decisões representativas

- **Round 1-3 · step 8 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 5-7 · step 101 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 56.0, ouro 0, nível 9, tabuleiro 8 unidades.
  - Depois: HP 56.0, ouro 3, nível 9, tabuleiro 8 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 6-4 · step 117 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 56.0, ouro 2, nível 10, tabuleiro 8 unidades.
  - Depois: HP 56.0, ouro 3, nível 10, tabuleiro 8 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 6-5 · step 120 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 56.0, ouro 7, nível 10, tabuleiro 8 unidades.
  - Depois: HP 56.0, ouro 11, nível 10, tabuleiro 8 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 6-5 · step 122 · SELL** — estratégia UNKNOWN; confiança high.
  - Antes: HP 56.0, ouro 7, nível 10, tabuleiro 8 unidades.
  - Depois: HP 56.0, ouro 11, nível 10, tabuleiro 8 unidades.
  - Achados relacionados: PURCHASE_REVERSED.
- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **MEDIUM · PURCHASE_REVERSED · round 1-3 · step 8** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Kobuko) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 8.
  - Evidência compacta: {'buy_step': 4, 'cost': 1, 'sale_gold_delta': 1, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 5-7 · step 101** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_CrimsonRaptor18) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 101.
  - Evidência compacta: {'buy_step': 100, 'cost': 3, 'sale_gold_delta': 3, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 6-4 · step 117** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Camille) vendida após 4 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 117.
  - Evidência compacta: {'buy_step': 113, 'cost': 1, 'sale_gold_delta': 1, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 6-5 · step 120** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Morgana) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 120.
  - Evidência compacta: {'buy_step': 119, 'cost': 4, 'sale_gold_delta': 4, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **MEDIUM · PURCHASE_REVERSED · round 6-5 · step 122** (unclassified; confiança não informada): Compra de baixo valor estratégico (DA_18_Lillia) vendida após 1 ação(ões), sem par, alternativa melhor, transição de composição ou necessidade econômica demonstrada.
  - Origem: referência não mapeada; sequência 122.
  - Evidência compacta: {'buy_step': 121, 'cost': 4, 'sale_gold_delta': 4, 'net_gold_lost': 0, 'fit_score': 0.0, 'strategic_value': 0.0}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 190** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 238** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 286** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 333** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 380** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_7_log.tft'}

### Resultados de round

- Round 5-5: placement —, recompensa de combate 3.121668577194214 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate 3.0354089736938477 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate 3.1062374114990234 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate 3.1062374114990234 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 2.9968059062957764 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement 1, recompensa de combate 3.096806049346924 (correlação; não prova causalidade).

## Jogador 8

- Decisões: 67 · rounds: 31 · achados: 9
- Ações: BUY: 11, BUY_XP: 37, MOVE_BENCH: 3, MOVE_BOARD: 14, PASS: 1, SELL: 1
- Estratégias: UNKNOWN: 67
- Δ ouro observado: média -2.507463 (n=67)
- Δ HP observado: média 0.0 (n=67)
- Δ nível observado: média 0.059701 (n=67)
- Recompensa média registrada: -0.000141

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-6 · step 97 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 23, nível 9, tabuleiro 8 unidades.
  - Depois: HP 4.0, ouro 23, nível 9, tabuleiro 9 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 10 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 141** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 189** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-7 · step 1180** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 5-1 · step 1228** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 5-3 · step 1335** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 5-6 · step 1510** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 5-6 · step 1511** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\player_8_log.tft'}

### Resultados de round

- Round 4-6: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate 2.955148220062256 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 5-6: placement 4, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
