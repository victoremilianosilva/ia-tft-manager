<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: 093b9d5a-53fb-42fa-bbcc-d262c01aa908
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 45 / 177
- Jogadores: 8 · decisões: 725 · resultados de round: 282 · achados: 317

## Decisões PPO × Evaluator

- Contextos do Evaluator: 688
- Ações PPO: 725
- Correlações exatas: 613
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 96 · rounds: 37 · achados: 43
- Ações: BUY: 1, BUY_XP: 9, EQUIP_FROM_INVENTORY: 1, MOVE_BENCH: 2, MOVE_BOARD: 66, PASS: 17
- Estratégias: UNKNOWN: 96
- Δ ouro observado: média -0.385417 (n=96)
- Δ HP observado: média 0.0 (n=96)
- Δ nível observado: média 0.020833 (n=96)
- Recompensa média registrada: 0.0

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-5 · step 153 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 3.0, ouro 286, nível 7, tabuleiro 2 unidades.
  - Depois: HP 3.0, ouro 286, nível 7, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 12 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 13 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 14 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 15 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 56** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 127** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 186** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 187** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 257** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 408** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 409** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 537** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 538** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 597** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 598** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 716** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_1_log.tft'}

### Resultados de round

- Round 5-5: placement —, recompensa de combate 2.850498914718628 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate -2.6251003742218018 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate -2.7496767044067383 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate -2.832144260406494 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate -2.7496767044067383 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement 4, recompensa de combate -2.7496767044067383 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 72 · rounds: 26 · achados: 38
- Ações: BUY_XP: 6, MOVE_BENCH: 1, MOVE_BOARD: 50, PASS: 15
- Estratégias: UNKNOWN: 72
- Δ ouro observado: média -0.333333 (n=72)
- Δ HP observado: média 0.0 (n=72)
- Δ nível observado: média 0.027778 (n=72)
- Recompensa média registrada: 0.0

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-1 · step 122 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 226, nível 7, tabuleiro 1 unidades.
  - Depois: HP 4.0, ouro 226, nível 7, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 12 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 13 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 14 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 22 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 56** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 57** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 116** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 186** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 187** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 246** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 247** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 306** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 365** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 424** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 425** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 496** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_2_log.tft'}

### Resultados de round

- Round 4-1: placement —, recompensa de combate -2.637049674987793 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.637049674987793 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement 8, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 111 · rounds: 45 · achados: 47
- Ações: BUY: 1, BUY_XP: 21, CRAFT_AND_EQUIP: 2, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 2, MOVE_BOARD: 70, PASS: 13
- Estratégias: UNKNOWN: 111
- Δ ouro observado: média -0.783784 (n=111)
- Δ HP observado: média 0.0 (n=111)
- Δ nível observado: média 0.018018 (n=111)
- Recompensa média registrada: 0.0

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-6 · step 176 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 56.0, ouro 348, nível 8, tabuleiro 2 unidades.
  - Depois: HP 56.0, ouro 348, nível 8, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 12 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 13 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 22 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 23 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **HIGH · TEXT_MOVE_OSCILLATION · round 5-2 · step 1626** (unclassified; confiança não informada): Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: ['MOVE Board -> Board: Rengar (i:6.0) <-> Vazio', 'MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0)', 'MOVE Board -> Board: Rengar (i:6.0) <-> Vazio', 'MOVE Board -> Board: Rengar (i:6.0) <-> Akali (i:2.0)']
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 56** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 103** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 173** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 232** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 302** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 383** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 442** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 512** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 585** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 659** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 718** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_3_log.tft'}

### Resultados de round

- Round 6-6: placement —, recompensa de combate 2.9853515625 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate -2.799999952316284 (correlação; não prova causalidade).
- Round 7-2: placement —, recompensa de combate 3.0562374591827393 (correlação; não prova causalidade).
- Round 7-3: placement —, recompensa de combate 2.946805953979492 (correlação; não prova causalidade).
- Round 7-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-5: placement —, recompensa de combate 2.946805953979492 (correlação; não prova causalidade).
- Round 7-6: placement 1, recompensa de combate 3.0562374591827393 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 94 · rounds: 38 · achados: 39
- Ações: BUY_XP: 19, CRAFT_AND_EQUIP: 2, EQUIP_FROM_INVENTORY: 1, MOVE_BENCH: 1, MOVE_BOARD: 59, PASS: 12
- Estratégias: UNKNOWN: 94
- Δ ouro observado: média -0.808511 (n=94)
- Δ HP observado: média 0.0 (n=94)
- Δ nível observado: média 0.042553 (n=94)
- Recompensa média registrada: 0.0

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-6 · step 156 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 10.0, ouro 230, nível 8, tabuleiro 1 unidades.
  - Depois: HP 10.0, ouro 230, nível 8, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 12 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 22 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 23 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 24 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 56** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 91** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 161** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 220** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 279** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 338** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 395** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 454** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 522** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 595** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 669** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 732** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_4_log.tft'}

### Resultados de round

- Round 5-6: placement —, recompensa de combate 2.8004989624023438 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate 2.9117231369018555 (correlação; não prova causalidade).
- Round 6-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 2.9117231369018555 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate -2.832144260406494 (correlação; não prova causalidade).
- Round 6-6: placement 3, recompensa de combate -2.832144260406494 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 81 · rounds: 30 · achados: 31
- Ações: BUY_XP: 14, CRAFT_AND_EQUIP: 3, MOVE_BENCH: 1, MOVE_BOARD: 51, PASS: 12
- Estratégias: UNKNOWN: 81
- Δ ouro observado: média -0.691358 (n=81)
- Δ HP observado: média 0.0 (n=81)
- Δ nível observado: média 0.012346 (n=81)
- Recompensa média registrada: 0.0

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-5 · step 133 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 9.0, ouro 191, nível 7, tabuleiro 1 unidades.
  - Depois: HP 9.0, ouro 191, nível 7, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 12 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 13 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 14 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 22 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 56** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 115** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 185** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 244** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 315** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 374** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 436** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 507** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 570** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 644** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 707** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 767** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_5_log.tft'}

### Resultados de round

- Round 4-5: placement —, recompensa de combate -2.637049674987793 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.637049674987793 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate 2.850498914718628 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement 6, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).

## Jogador 6

- Decisões: 75 · rounds: 27 · achados: 40
- Ações: BUY_XP: 9, MOVE_BENCH: 1, MOVE_BOARD: 49, PASS: 16
- Estratégias: UNKNOWN: 75
- Δ ouro observado: média -0.48 (n=75)
- Δ HP observado: média 0.0 (n=75)
- Δ nível observado: média 0.026667 (n=75)
- Recompensa média registrada: 0.0

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-2 · step 125 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 7.0, ouro 189, nível 7, tabuleiro 1 unidades.
  - Depois: HP 7.0, ouro 189, nível 7, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 12 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 13 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 14 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 22 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 56** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 57** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 116** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 186** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 245** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 246** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 305** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 386** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 387** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 446** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 505** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 564** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_6_log.tft'}

### Resultados de round

- Round 4-2: placement —, recompensa de combate -2.637049674987793 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate 2.714036703109741 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.637049674987793 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 5-2: placement 7, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 110 · rounds: 45 · achados: 43
- Ações: BUY: 1, BUY_XP: 28, CRAFT_AND_EQUIP: 2, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 2, MOVE_BOARD: 65, PASS: 10
- Estratégias: UNKNOWN: 110
- Δ ouro observado: média -1.054545 (n=110)
- Δ HP observado: média 0.0 (n=110)
- Δ nível observado: média 0.027273 (n=110)
- Recompensa média registrada: 0.0

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-6 · step 176 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 18.0, ouro 342, nível 9, tabuleiro 2 unidades.
  - Depois: HP 18.0, ouro 342, nível 9, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 12 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 13 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 14 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 22 · BUY_XP** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 4, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **HIGH · TEXT_MOVE_OSCILLATION · round 3-5 · step 1003** (unclassified; confiança não informada): Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: ['MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0)', 'MOVE Board -> Board: Akali (i:2.0) <-> Vazio', 'MOVE Board -> Board: Azuporã (i:8.0) <-> Akali (i:2.0)', 'MOVE Board -> Board: Akali (i:2.0) <-> Vazio']
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 56** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 115** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 185** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 244** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 315** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 374** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 432** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 506** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 574** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 635** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 704** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_7_log.tft'}

### Resultados de round

- Round 6-6: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 3.006237506866455 (correlação; não prova causalidade).
- Round 7-2: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 7-3: placement —, recompensa de combate -2.75 (correlação; não prova causalidade).
- Round 7-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-5: placement —, recompensa de combate -2.75 (correlação; não prova causalidade).
- Round 7-6: placement 2, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).

## Jogador 8

- Decisões: 86 · rounds: 34 · achados: 35
- Ações: BUY_XP: 17, CRAFT_AND_EQUIP: 3, MOVE_BENCH: 1, MOVE_BOARD: 53, PASS: 12
- Estratégias: UNKNOWN: 86
- Δ ouro observado: média -0.790698 (n=86)
- Δ HP observado: média 0.0 (n=86)
- Δ nível observado: média 0.034884 (n=86)
- Recompensa média registrada: 0.0

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-2 · step 145 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 13.0, ouro 219, nível 8, tabuleiro 1 unidades.
  - Depois: HP 13.0, ouro 219, nível 8, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-1 · step 2 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 12 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 13 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 14 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 22 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 23 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 44** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 103** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 162** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 232** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 291** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 350** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 411** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 479** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 542** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 605** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 668** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 730** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\player_8_log.tft'}

### Resultados de round

- Round 5-2: placement —, recompensa de combate -2.714036703109741 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -2.675100326538086 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate -2.7640366554260254 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-2: placement 5, recompensa de combate -2.699676513671875 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Auditoria de cobertura incompleta; parte dos campos/artefatos não foi validada.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
