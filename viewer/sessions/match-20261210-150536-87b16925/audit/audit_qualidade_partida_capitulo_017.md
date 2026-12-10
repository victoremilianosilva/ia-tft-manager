<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: 87b16925-fb40-4c35-8eb3-8004271b8e79
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 41 / 156
- Jogadores: 8 · decisões: 657 · resultados de round: 252 · achados: 270

## Decisões PPO × Evaluator

- Contextos do Evaluator: 156
- Ações PPO: 657
- Correlações exatas: 114
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 76 · rounds: 30 · achados: 36
- Ações: BUY: 1, BUY_XP: 3, CRAFT_AND_EQUIP: 3, MOVE_BENCH: 2, MOVE_BOARD: 61, PASS: 6
- Estratégias: UNKNOWN: 76
- Δ ouro observado: média -0.171053 (n=76)
- Δ HP observado: média 0.0 (n=76)
- Δ nível observado: média 0.026316 (n=76)
- Recompensa média registrada: 0.000146

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-5 · step 105 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 10.0, ouro 247, nível 6, tabuleiro 2 unidades.
  - Depois: HP 10.0, ouro 247, nível 6, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 9 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 152** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 211** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 393** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 506** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 608** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 658** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 659** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 721** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 722** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 786** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_1_log.tft'}

### Resultados de round

- Round 4-5: placement —, recompensa de combate 2.816297769546509 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.9821441173553467 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -2.7996766567230225 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement 5, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 2

- Decisões: 57 · rounds: 23 · achados: 38
- Ações: MOVE_BENCH: 1, MOVE_BOARD: 56
- Estratégias: UNKNOWN: 57
- Δ ouro observado: média 0.0 (n=57)
- Δ HP observado: média 0.0 (n=57)
- Δ nível observado: média 0.0 (n=57)
- Recompensa média registrada: -0.000101

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 4-5 · step 79 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 3.0, ouro 218, nível 6, tabuleiro 1 unidades.
  - Depois: HP 3.0, ouro 218, nível 6, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 34** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 94** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 95** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 155** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 156** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 216** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 276** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 277** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 337** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 397** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 445** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_2_log.tft'}

### Resultados de round

- Round 3-5: placement —, recompensa de combate -2.687049627304077 (correlação; não prova causalidade).
- Round 3-6: placement —, recompensa de combate -2.914036750793457 (correlação; não prova causalidade).
- Round 3-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-1: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.5379250049591064 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement 8, recompensa de combate -2.637049674987793 (correlação; não prova causalidade).

## Jogador 3

- Decisões: 112 · rounds: 41 · achados: 32
- Ações: BUY: 16, BUY_XP: 20, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 60, MOVE_BOARD: 1, PASS: 6
- Estratégias: UNKNOWN: 112
- Δ ouro observado: média -1.053571 (n=112)
- Δ HP observado: média 0.0 (n=112)
- Δ nível observado: média 0.0 (n=112)
- Recompensa média registrada: 0.000305

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-2 · step 155 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 90.0, ouro 320, nível 8, tabuleiro 8 unidades.
  - Depois: HP 90.0, ouro 320, nível 8, tabuleiro 8 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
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
- **Round 1-3 · step 7 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · BUY** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 9 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 0, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 587** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 636** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-2 · step 694** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 742** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 804** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 867** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-6 · step 918** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-7 · step 965** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-1 · step 1023** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-2 · step 1072** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 4-3 · step 1121** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 tank(s) posicionados atrás.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 tank(s) posicionados atrás', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_3_log.tft'}

### Resultados de round

- Round 6-2: placement —, recompensa de combate 3.196805953979492 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate 3.0354089736938477 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate 3.1562373638153076 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate 3.096806049346924 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate 3.1336748600006104 (correlação; não prova causalidade).
- Round 7-2: placement 1, recompensa de combate 3.1866142749786377 (correlação; não prova causalidade).

## Jogador 4

- Decisões: 79 · rounds: 31 · achados: 27
- Ações: BUY: 3, BUY_XP: 1, CRAFT_AND_EQUIP: 3, MOVE_BENCH: 5, MOVE_BOARD: 62, PASS: 5
- Estratégias: UNKNOWN: 79
- Δ ouro observado: média -0.113924 (n=79)
- Δ HP observado: média 0.0 (n=79)
- Δ nível observado: média 0.0 (n=79)
- Recompensa média registrada: -6e-06

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-6 · step 109 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 11.0, ouro 266, nível 6, tabuleiro 4 unidades.
  - Depois: HP 11.0, ouro 266, nível 6, tabuleiro 4 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **HIGH · TEXT_MOVE_OSCILLATION · round 2-7 · step 629** (unclassified; confiança não informada): Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: ['MOVE Board -> Board: Grompe (i:4.0) <-> LeBlanc (i:4.0)', 'MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio', 'MOVE Board -> Board: Grompe (i:4.0) <-> LeBlanc (i:4.0)', 'MOVE Board -> Board: LeBlanc (i:4.0) <-> Vazio']
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 153** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 212** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 274** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 505** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 605** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 653** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 2 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 2 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-3 · step 772** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-4 · step 833** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-5 · step 896** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_4_log.tft'}

### Resultados de round

- Round 4-6: placement —, recompensa de combate 3.0004990100860596 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement —, recompensa de combate 3.0853517055511475 (correlação; não prova causalidade).
- Round 5-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate -3.0 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate -2.7996766567230225 (correlação; não prova causalidade).
- Round 5-6: placement 4, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 5

- Decisões: 65 · rounds: 26 · achados: 27
- Ações: MOVE_BENCH: 1, MOVE_BOARD: 60, PASS: 4
- Estratégias: UNKNOWN: 65
- Δ ouro observado: média 0.0 (n=65)
- Δ HP observado: média 0.0 (n=65)
- Δ nível observado: média 0.0 (n=65)
- Recompensa média registrada: 0.000114

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-1 · step 90 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 2.0, ouro 221, nível 6, tabuleiro 1 unidades.
  - Depois: HP 2.0, ouro 221, nível 6, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 9 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 152** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 212** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 272** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 332** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 392** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 440** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 500** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 548** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 596** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 644** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_5_log.tft'}

### Resultados de round

- Round 4-1: placement —, recompensa de combate -2.7327828407287598 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate 2.714036703109741 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate -2.9821441173553467 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.7327828407287598 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement 7, recompensa de combate -3.0 (correlação; não prova causalidade).

## Jogador 6

- Decisões: 65 · rounds: 26 · achados: 40
- Ações: MOVE_BENCH: 1, MOVE_BOARD: 63, PASS: 1
- Estratégias: UNKNOWN: 65
- Δ ouro observado: média 0.0 (n=65)
- Δ HP observado: média 0.0 (n=65)
- Δ nível observado: média 0.0 (n=65)
- Recompensa média registrada: 3.7e-05

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 5-1 · step 90 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 2.0, ouro 229, nível 6, tabuleiro 1 unidades.
  - Depois: HP 2.0, ouro 229, nível 6, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 92** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 153** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 154** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 214** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: 1 carry(s) expostos na frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ 1 carry(s) expostos na frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 215** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 275** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 335** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 395** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 443** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 503** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_6_log.tft'}

### Resultados de round

- Round 4-1: placement —, recompensa de combate -2.637049674987793 (correlação; não prova causalidade).
- Round 4-2: placement —, recompensa de combate -2.949676513671875 (correlação; não prova causalidade).
- Round 4-3: placement —, recompensa de combate 2.714036703109741 (correlação; não prova causalidade).
- Round 4-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 4-5: placement —, recompensa de combate -2.7327828407287598 (correlação; não prova causalidade).
- Round 4-6: placement —, recompensa de combate -2.8251004219055176 (correlação; não prova causalidade).
- Round 4-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-1: placement 6, recompensa de combate -2.9321441650390625 (correlação; não prova causalidade).

## Jogador 7

- Decisões: 115 · rounds: 41 · achados: 41
- Ações: BUY: 13, BUY_XP: 7, CRAFT_AND_EQUIP: 6, EQUIP_FROM_INVENTORY: 2, MOVE_BENCH: 63, MOVE_BOARD: 23, PASS: 1
- Estratégias: UNKNOWN: 115
- Δ ouro observado: média -0.547826 (n=115)
- Δ HP observado: média 0.0 (n=115)
- Δ nível observado: média 0.026087 (n=115)
- Recompensa média registrada: 0.000519

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 7-2 · step 155 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 4.0, ouro 359, nível 7, tabuleiro 7 unidades.
  - Depois: HP 4.0, ouro 359, nível 7, tabuleiro 7 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 9 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 153** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 213** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 275** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 338** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 401** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 453** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 519** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 571** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-7 · step 620** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 3-1 · step 668** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_7_log.tft'}

### Resultados de round

- Round 6-2: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-3: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-5: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 6-6: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 6-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 7-1: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 7-2: placement 2, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).

## Jogador 8

- Decisões: 88 · rounds: 34 · achados: 29
- Ações: BUY: 2, BUY_XP: 14, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 1, MOVE_BENCH: 2, MOVE_BOARD: 54, PASS: 8
- Estratégias: UNKNOWN: 88
- Δ ouro observado: média -0.715909 (n=88)
- Δ HP observado: média 0.0 (n=88)
- Δ nível observado: média 0.022727 (n=88)
- Recompensa média registrada: 0.000357

### Decisões representativas

- **Round 1-1 · step 1 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 0 unidades.
  - Depois: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 6-2 · step 121 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 2.0, ouro 213, nível 7, tabuleiro 3 unidades.
  - Depois: HP 2.0, ouro 213, nível 7, tabuleiro 3 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 3 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 4 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-2 · step 5 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 7 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 8 · MOVE_BOARD** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.
- **Round 1-3 · step 9 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: nenhum associado por identidade jogador/round/step.

### Achados por jogador

- **HIGH · TEXT_MOVE_OSCILLATION · round 3-3 · step 769** (unclassified; confiança não informada): Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: ['MOVE Board -> Board: Lillia (i:8.0) <-> Vazio', 'MOVE Board -> Board: Rakan (i:2.0) <-> Lillia (i:8.0)', 'MOVE Board -> Board: Lillia (i:8.0) <-> Vazio', 'MOVE Board -> Board: Rakan (i:2.0) <-> Lillia (i:8.0)']
- **HIGH · TEXT_MOVE_OSCILLATION · round 3-3 · step 783** (unclassified; confiança não informada): Possível alternância de duas unidades; confirme identidade/estado nos snapshots estruturados.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: ['MOVE Board -> Board: Rakan (i:2.0) <-> Lillia (i:8.0)', 'MOVE Board -> Board: Lillia (i:8.0) <-> Vazio', 'MOVE Board -> Board: Rakan (i:2.0) <-> Lillia (i:8.0)', 'MOVE Board -> Board: Lillia (i:8.0) <-> Vazio']
- **LOW · TEXT_POSITION_WARNING · round 1-1 · step 33** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-2 · step 93** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-3 · step 152** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 1-4 · step 212** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-1 · step 272** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem frontline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem frontline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-2 · step 333** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-3 · step 392** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-4 · step 438** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-5 · step 495** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}
- **LOW · TEXT_POSITION_WARNING · round 2-6 · step 541** (unclassified; confiança não informada): Warning de posicionamento emitido pelo Viewer: sem backline.
  - Origem: referência não mapeada; sequência —.
  - Evidência compacta: {'line': '⚠️ sem backline', 'source': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\player_8_log.tft'}

### Resultados de round

- Round 5-2: placement —, recompensa de combate -2.9000000953674316 (correlação; não prova causalidade).
- Round 5-3: placement —, recompensa de combate 2.9617230892181396 (correlação; não prova causalidade).
- Round 5-4: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 5-5: placement —, recompensa de combate 2.9617230892181396 (correlação; não prova causalidade).
- Round 5-6: placement —, recompensa de combate -2.950000047683716 (correlação; não prova causalidade).
- Round 5-7: placement —, recompensa de combate 0.0 (correlação; não prova causalidade).
- Round 6-1: placement —, recompensa de combate -2.8499999046325684 (correlação; não prova causalidade).
- Round 6-2: placement 3, recompensa de combate -3.0 (correlação; não prova causalidade).

## Limitações e qualidade da evidência

- Nenhuma limitação adicional detectada pelos indicadores resumidos; isso não elimina limites inerentes aos logs.

## Regras de interpretação

- Fatos observados são separados de hipóteses e correlações.
- Uma recomendação do Evaluator é baseline diagnóstico, não alvo normativo.
- Resultados de combate/round são correlacionados por jogador e round; não demonstram causalidade de uma ação isolada.
- Campos ausentes permanecem indisponíveis e nunca são tratados como zero.
- Ausência de evento terminal não comprova que a partida terminou.

Os detalhes e chaves de rastreabilidade permanecem em `behavioral_report.json` e nos artefatos originais da sessão.
