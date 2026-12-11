<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: 2646580a-16c8-4a54-ad39-10136c73dcfc
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 40 / 114
- Jogadores: 8 · decisões: 415 · resultados de round: 257 · achados: 310

## Decisões PPO × Evaluator

- Contextos do Evaluator: 619
- Ações PPO: 415
- Correlações exatas: 413
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 49 · rounds: 29 · achados: 31
- Ações: CRAFT_AND_EQUIP: 3, MOVE_BOARD: 46
- Estratégias: UNKNOWN: 49
- Δ ouro observado: média 0.0 (n=49)
- Δ HP observado: média 0.0 (n=49)
- Δ nível observado: média 0.0 (n=49)
- Recompensa média registrada: 0.00059

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-5 · step 78 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 2.0, ouro 268, nível 6, tabuleiro 1 unidades.
  - Depois: HP 2.0, ouro 268, nível 6, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 2-1 · step 11 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 165** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 201** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 249** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 297** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 345** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 381** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 417** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 453** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 490** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_1_log.tft'}

### Resultados de round

- Round 4-5: placement —, recompensa de combate 2.714036703109741 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate 2.714036703109741 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement 5, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 37 · rounds: 23 · achados: 36
- Ações: MOVE_BOARD: 37
- Estratégias: UNKNOWN: 37
- Δ ouro observado: média 0.0 (n=37)
- Δ HP observado: média 0.0 (n=37)
- Δ nível observado: média 0.0 (n=37)
- Recompensa média registrada: 5.8e-05

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-6 · step 60 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 5.0, ouro 231, nível 6, tabuleiro 1 unidades.
  - Depois: HP 5.0, ouro 231, nível 6, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 2-1 · step 11 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 118** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 166** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 167** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 203** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 204** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 252** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 300** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 301** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 349** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_2_log.tft'}

### Resultados de round

- Round 3-6: placement —, recompensa de combate -2.485502004623413 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-6: placement 8, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 72 · rounds: 39 · achados: 40
- Ações: BUY: 12, BUY_XP: 2, CRAFT_AND_EQUIP: 2, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 45, MOVE_BOARD: 3, PASS: 6
- Estratégias: UNKNOWN: 72
- Δ ouro observado: média -0.569444 (n=72)
- Δ HP observado: média 0.0 (n=72)
- Δ nível observado: média 0.027778 (n=72)
- Recompensa média registrada: 0.001214

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-1 · step 113 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 19.0, ouro 333, nível 7, tabuleiro 7 unidades.
  - Depois: HP 19.0, ouro 333, nível 7, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 8 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 5, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 4, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 4, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 2-1 · step 11 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 4, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 4, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 164** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 200** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 250** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 349** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 386** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 424** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 462** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 499** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 535** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_3_log.tft'}

### Resultados de round

- Round 6-1: placement —, recompensa de combate 3.196805953979492 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 3.206237554550171 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement 2, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 51 · rounds: 39 · achados: 65
- Ações: BUY: 12, BUY_XP: 2, CRAFT_AND_EQUIP: 3, MOVE_BENCH: 5, MOVE_BOARD: 7, PASS: 22
- Estratégias: UNKNOWN: 51
- Δ ouro observado: média -0.784314 (n=51)
- Δ HP observado: média 0.0 (n=51)
- Δ nível observado: média 0.019608 (n=51)
- Recompensa média registrada: -0.00012

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-1 · step 112 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 415, nível 7, tabuleiro 7 unidades.
  - Depois: HP 100.0, ouro 415, nível 7, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 8 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 2-1 · step 11 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 5, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 5, nível 4, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 164** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 419** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 455** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 456** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 493** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 494** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 543** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 544** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 581** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_4_log.tft'}

### Resultados de round

- Round 6-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate 3.0354089736938477 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 3.0354089736938477 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 3.206237554550171 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement 1, recompensa de combate 3.0204520225524902 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 41 · rounds: 25 · achados: 27
- Ações: MOVE_BOARD: 41
- Estratégias: UNKNOWN: 41
- Δ ouro observado: média 0.0 (n=41)
- Δ HP observado: média 0.0 (n=41)
- Δ nível observado: média 0.0 (n=41)
- Recompensa média registrada: -8.1e-05

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-1 · step 66 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 14.0, ouro 221, nível 6, tabuleiro 1 unidades.
  - Depois: HP 14.0, ouro 221, nível 6, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 2-1 · step 11 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 165** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 201** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 249** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 297** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 345** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 381** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 417** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 453** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 489** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_5_log.tft'}

### Resultados de round

- Round 4-1: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate 2.714036703109741 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement 7, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 6

- Decisões: 45 · rounds: 27 · achados: 40
- Ações: MOVE_BOARD: 45
- Estratégias: UNKNOWN: 45
- Δ ouro observado: média 0.0 (n=45)
- Δ HP observado: média 0.0 (n=45)
- Δ nível observado: média 0.0 (n=45)
- Recompensa média registrada: 3.8e-05

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-3 · step 72 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 6.0, ouro 251, nível 6, tabuleiro 1 unidades.
  - Depois: HP 6.0, ouro 251, nível 6, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 2-1 · step 11 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 118** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 166** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 167** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 203** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 204** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 252** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 300** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 301** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 349** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_6_log.tft'}

### Resultados de round

- Round 4-3: placement —, recompensa de combate 2.714036703109741 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 5-3: placement 6, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 51 · rounds: 30 · achados: 32
- Ações: BUY_XP: 4, CRAFT_AND_EQUIP: 3, MOVE_BOARD: 44
- Estratégias: UNKNOWN: 51
- Δ ouro observado: média -0.313725 (n=51)
- Δ HP observado: média 0.0 (n=51)
- Δ nível observado: média 0.0 (n=51)
- Recompensa média registrada: 0.00046

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-6 · step 81 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 10.0, ouro 251, nível 7, tabuleiro 1 unidades.
  - Depois: HP 10.0, ouro 251, nível 7, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 2-1 · step 11 · CRAFT_AND_EQUIP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 165** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 202** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 254** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 302** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 354** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 392** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 430** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 468** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 505** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_7_log.tft'}

### Resultados de round

- Round 4-6: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate 2.850498914718628 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-6: placement 4, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 8

- Decisões: 69 · rounds: 37 · achados: 39
- Ações: BUY_XP: 4, CRAFT_AND_EQUIP: 3, MOVE_BOARD: 62
- Estratégias: UNKNOWN: 69
- Δ ouro observado: média -0.231884 (n=69)
- Δ HP observado: média 0.0 (n=69)
- Δ nível observado: média 0.014493 (n=69)
- Recompensa média registrada: -3.7e-05

### Decisões representativas

- **Round 1-2 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-6 · step 106 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 2.0, ouro 360, nível 7, tabuleiro 1 unidades.
  - Depois: HP 2.0, ouro 360, nível 7, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 6 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-4 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 7, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 2-1 · step 11 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 11, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 21** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 69** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 117** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 165** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 201** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 249** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 297** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 346** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 383** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 418** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 453** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 490** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\player_8_log.tft'}

### Resultados de round

- Round 5-6: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-6: placement 3, recompensa de combate -3.0 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
