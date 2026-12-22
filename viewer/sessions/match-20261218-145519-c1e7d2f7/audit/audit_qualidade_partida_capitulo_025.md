<!-- source: audit_relatorio_comportamental.md; part: 1/1 -->
# Relatório comportamental explicável

Síntese por partida, jogador e decisão. O relatório distingue observações diretas, correlações e limitações; não altera a política PPO.

## Resumo da partida

- Match: c1e7d2f7-5dc6-40dc-9d58-542160b61762
- Execução da auditoria: — (completa: —)
- Término registrado: completed
- Motivo do término: engine_finished
- Último round/step: 41 / 136
- Jogadores: 8 · decisões: 792 · resultados de round: 256 · achados: 496

## Decisões PPO × Evaluator

- Contextos do Evaluator: 761
- Ações PPO: 790
- Correlações exatas: 761
- A recomendação do Evaluator é usada somente como baseline observacional, nunca como verdade absoluta ou target de treinamento.

## Jogador 1

- Decisões: 99 · rounds: 33 · achados: 62
- Ações: BUY: 16, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 3, MOVE_BENCH: 29, PASS: 33, SELL: 11
- Estratégias: UNKNOWN: 99
- Δ ouro observado: média 3.141414 (n=99)
- Δ HP observado: média -1.010101 (n=99)
- Δ nível observado: média 0.040404 (n=99)
- Recompensa média registrada: -0.051563

### Decisões representativas

- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-2 · step 6 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-3 · step 9 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-4 · step 12 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 6, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-1 · step 15 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 6, nível 4, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 12, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-2 · step 18 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 9, nível 4, tabuleiro 4 unidades.
  - Depois: HP 95.0, ouro 14, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-3 · step 21 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 95.0, ouro 14, nível 4, tabuleiro 4 unidades.
  - Depois: HP 89.0, ouro 21, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-4 · step 24 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 89.0, ouro 18, nível 4, tabuleiro 4 unidades.
  - Depois: HP 89.0, ouro 25, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.

### Achados por jogador

- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-1 · step 3** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 4.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-2 · step 6** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 6.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-3 · step 9** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 9.
  - Evidência compacta: {'action': [3, 0, 0, 21, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-4 · step 12** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 12.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-1 · step 15** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 15.
  - Evidência compacta: {'action': [3, 0, 0, 22, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-2 · step 18** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 18.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-3 · step 21** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 21.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-4 · step 24** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 24.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-5 · step 27** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 27.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-6 · step 30** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 30.
  - Evidência compacta: {'action': [3, 0, 0, 23, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-7 · step 33** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 33.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 3-1 · step 36** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 36.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}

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

- Decisões: 128 · rounds: 41 · achados: 87
- Ações: BUY: 14, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 4, MOVE_BENCH: 54, PASS: 42, SELL: 7
- Estratégias: UNKNOWN: 128
- Δ ouro observado: média 2.9375 (n=128)
- Δ HP observado: média -0.554688 (n=128)
- Δ nível observado: média 0.039062 (n=128)
- Recompensa média registrada: 0.309791

### Decisões representativas

- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-3 · step 9 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-4 · step 12 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 6, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-1 · step 15 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 4, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 9, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-2 · step 18 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 7, nível 4, tabuleiro 4 unidades.
  - Depois: HP 100.0, ouro 14, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-3 · step 21 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 11, nível 4, tabuleiro 4 unidades.
  - Depois: HP 100.0, ouro 19, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-4 · step 24 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 17, nível 4, tabuleiro 4 unidades.
  - Depois: HP 100.0, ouro 24, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.

### Achados por jogador

- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-1 · step 3** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 4.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-2 · step 6** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 6.
  - Evidência compacta: {'action': [3, 0, 0, 21, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-3 · step 9** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 9.
  - Evidência compacta: {'action': [3, 0, 0, 22, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-4 · step 12** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 12.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-1 · step 15** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 15.
  - Evidência compacta: {'action': [3, 0, 0, 23, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-2 · step 18** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 18.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-3 · step 21** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 21.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-4 · step 24** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 24.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-5 · step 27** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 27.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-6 · step 30** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 30.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-7 · step 33** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 33.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 3-1 · step 36** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 36.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}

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

- Decisões: 103 · rounds: 33 · achados: 61
- Ações: BUY: 24, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 4, MOVE_BENCH: 22, PASS: 29, SELL: 17
- Estratégias: UNKNOWN: 103
- Δ ouro observado: média 2.543689 (n=103)
- Δ HP observado: média -0.970874 (n=103)
- Δ nível observado: média 0.038835 (n=103)
- Recompensa média registrada: 0.008354

### Decisões representativas

- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-3 · step 9 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-4 · step 12 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 6, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-1 · step 15 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 4, tabuleiro 3 unidades.
  - Depois: HP 94.0, ouro 7, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-2 · step 18 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 94.0, ouro 4, nível 4, tabuleiro 4 unidades.
  - Depois: HP 94.0, ouro 10, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-3 · step 21 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 94.0, ouro 5, nível 4, tabuleiro 4 unidades.
  - Depois: HP 94.0, ouro 12, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-4 · step 24 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 94.0, ouro 9, nível 4, tabuleiro 4 unidades.
  - Depois: HP 94.0, ouro 15, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.

### Achados por jogador

- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-1 · step 3** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 4.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-2 · step 6** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 6.
  - Evidência compacta: {'action': [3, 0, 0, 21, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-3 · step 9** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 9.
  - Evidência compacta: {'action': [3, 0, 0, 22, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-4 · step 12** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 12.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-1 · step 15** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 15.
  - Evidência compacta: {'action': [3, 0, 0, 23, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-2 · step 18** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 18.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-3 · step 21** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 21.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-4 · step 24** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 24.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-5 · step 27** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 27.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-6 · step 30** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 30.
  - Evidência compacta: {'action': [3, 0, 0, 24, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-7 · step 33** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 33.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 3-1 · step 36** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 36.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}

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

- Decisões: 77 · rounds: 26 · achados: 34
- Ações: BUY: 23, MOVE_BENCH: 16, PASS: 24, SELL: 14
- Estratégias: UNKNOWN: 77
- Δ ouro observado: média 2.38961 (n=77)
- Δ HP observado: média -1.298701 (n=77)
- Δ nível observado: média 0.051948 (n=77)
- Recompensa média registrada: -0.138447

### Decisões representativas

- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-3 · step 9 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-4 · step 12 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 6, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-1 · step 15 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 5, nível 4, tabuleiro 3 unidades.
  - Depois: HP 96.0, ouro 10, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-2 · step 18 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 96.0, ouro 5, nível 4, tabuleiro 4 unidades.
  - Depois: HP 91.0, ouro 11, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-3 · step 21 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 91.0, ouro 9, nível 4, tabuleiro 4 unidades.
  - Depois: HP 91.0, ouro 16, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-4 · step 24 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 91.0, ouro 13, nível 4, tabuleiro 4 unidades.
  - Depois: HP 91.0, ouro 19, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.

### Achados por jogador

- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-1 · step 3** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 4.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-2 · step 6** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 6.
  - Evidência compacta: {'action': [3, 0, 0, 21, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-3 · step 9** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 9.
  - Evidência compacta: {'action': [3, 0, 0, 22, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-4 · step 12** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 12.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-1 · step 15** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 15.
  - Evidência compacta: {'action': [3, 0, 0, 23, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-2 · step 18** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 18.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-3 · step 21** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 21.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-4 · step 24** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 24.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-5 · step 27** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 27.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-6 · step 30** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 30.
  - Evidência compacta: {'action': [3, 0, 0, 24, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-7 · step 33** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 33.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 3-1 · step 36** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 36.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}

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

- Decisões: 63 · rounds: 21 · achados: 46
- Ações: BUY: 12, MOVE_BENCH: 29, PASS: 18, SELL: 4
- Estratégias: UNKNOWN: 63
- Δ ouro observado: média 2.349206 (n=63)
- Δ HP observado: média -1.587302 (n=63)
- Δ nível observado: média 0.063492 (n=63)
- Recompensa média registrada: -0.453703

### Decisões representativas

- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-3 · step 9 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-4 · step 12 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 5, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-1 · step 15 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 4, tabuleiro 4 unidades.
  - Depois: HP 94.0, ouro 7, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-2 · step 18 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 94.0, ouro 4, nível 4, tabuleiro 4 unidades.
  - Depois: HP 89.0, ouro 10, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-3 · step 21 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 89.0, ouro 10, nível 4, tabuleiro 4 unidades.
  - Depois: HP 84.0, ouro 17, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-4 · step 24 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 84.0, ouro 17, nível 4, tabuleiro 4 unidades.
  - Depois: HP 84.0, ouro 24, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.

### Achados por jogador

- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-1 · step 3** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 4.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-2 · step 6** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 6.
  - Evidência compacta: {'action': [3, 0, 0, 21, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-3 · step 9** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 9.
  - Evidência compacta: {'action': [3, 0, 0, 22, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-4 · step 12** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 12.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-1 · step 15** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 15.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-2 · step 18** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 18.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-3 · step 21** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 70.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-4 · step 24** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 24.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-5 · step 27** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 27.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-6 · step 30** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 30.
  - Evidência compacta: {'action': [3, 0, 0, 23, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-7 · step 33** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 33.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 3-1 · step 36** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 36.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}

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

- Decisões: 131 · rounds: 40 · achados: 84
- Ações: BUY: 18, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 9, MOVE_BENCH: 50, PASS: 36, SELL: 11
- Estratégias: UNKNOWN: 131
- Δ ouro observado: média 2.870229 (n=131)
- Δ HP observado: média -0.763359 (n=131)
- Δ nível observado: média 0.038168 (n=131)
- Recompensa média registrada: 0.146089

### Decisões representativas

- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-3 · step 9 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-4 · step 12 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 5, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-1 · step 15 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 4, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 8, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-2 · step 18 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 5, nível 4, tabuleiro 4 unidades.
  - Depois: HP 100.0, ouro 12, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-3 · step 21 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 10, nível 4, tabuleiro 4 unidades.
  - Depois: HP 100.0, ouro 18, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-4 · step 24 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 18, nível 4, tabuleiro 4 unidades.
  - Depois: HP 100.0, ouro 25, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.

### Achados por jogador

- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-1 · step 3** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 4.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-2 · step 6** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 6.
  - Evidência compacta: {'action': [3, 0, 0, 21, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-3 · step 9** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 9.
  - Evidência compacta: {'action': [3, 0, 0, 22, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-4 · step 12** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 12.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-1 · step 15** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 15.
  - Evidência compacta: {'action': [3, 0, 0, 23, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-2 · step 18** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 18.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-3 · step 21** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 21.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-4 · step 24** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 82.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-5 · step 27** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 27.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-6 · step 30** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 30.
  - Evidência compacta: {'action': [3, 0, 0, 24, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-7 · step 33** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 33.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 3-1 · step 36** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 36.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}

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

- Decisões: 63 · rounds: 21 · achados: 49
- Ações: BUY: 15, MOVE_BENCH: 23, PASS: 18, SELL: 7
- Estratégias: UNKNOWN: 63
- Δ ouro observado: média 2.206349 (n=63)
- Δ HP observado: média -1.587302 (n=63)
- Δ nível observado: média 0.063492 (n=63)
- Recompensa média registrada: -0.380798

### Decisões representativas

- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-3 · step 9 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-4 · step 12 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 3, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 7, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-1 · step 15 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 5, nível 4, tabuleiro 3 unidades.
  - Depois: HP 94.0, ouro 10, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-2 · step 18 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 94.0, ouro 7, nível 4, tabuleiro 4 unidades.
  - Depois: HP 88.0, ouro 13, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-3 · step 21 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 88.0, ouro 10, nível 4, tabuleiro 4 unidades.
  - Depois: HP 83.0, ouro 17, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-4 · step 24 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 83.0, ouro 14, nível 4, tabuleiro 4 unidades.
  - Depois: HP 83.0, ouro 21, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.

### Achados por jogador

- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-1 · step 3** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 4.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-2 · step 6** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 6.
  - Evidência compacta: {'action': [3, 0, 0, 21, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-3 · step 9** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 9.
  - Evidência compacta: {'action': [3, 0, 0, 22, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-4 · step 12** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 12.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-1 · step 15** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 15.
  - Evidência compacta: {'action': [3, 0, 0, 23, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-2 · step 18** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 18.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-3 · step 21** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 21.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-4 · step 24** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 24.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-5 · step 27** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 27.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-6 · step 30** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 30.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-7 · step 33** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 33.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 3-1 · step 36** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 36.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}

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

- Decisões: 128 · rounds: 41 · achados: 73
- Ações: BUY: 27, CRAFT_AND_EQUIP: 7, EQUIP_FROM_INVENTORY: 4, MOVE_BENCH: 34, PASS: 41, SELL: 15
- Estratégias: UNKNOWN: 128
- Δ ouro observado: média 2.796875 (n=128)
- Δ HP observado: média -0.78125 (n=128)
- Δ nível observado: média 0.039062 (n=128)
- Recompensa média registrada: 0.170527

### Decisões representativas

- **Round 1-1 · step 3 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 0, nível 2, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 2, nível 3, tabuleiro 1 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-2 · step 6 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 1, nível 3, tabuleiro 1 unidades.
  - Depois: HP 100.0, ouro 3, nível 3, tabuleiro 2 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-3 · step 9 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 2, nível 3, tabuleiro 2 unidades.
  - Depois: HP 100.0, ouro 5, nível 3, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 1-4 · step 12 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 4, nível 3, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 8, nível 4, tabuleiro 3 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-1 · step 15 · MOVE_BENCH** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 6, nível 4, tabuleiro 3 unidades.
  - Depois: HP 100.0, ouro 12, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-2 · step 18 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 9, nível 4, tabuleiro 4 unidades.
  - Depois: HP 100.0, ouro 17, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-3 · step 21 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 100.0, ouro 14, nível 4, tabuleiro 4 unidades.
  - Depois: HP 95.0, ouro 20, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.
- **Round 2-4 · step 24 · PASS** — estratégia UNKNOWN; confiança high.
  - Antes: HP 95.0, ouro 17, nível 4, tabuleiro 4 unidades.
  - Depois: HP 95.0, ouro 23, nível 4, tabuleiro 4 unidades.
  - Achados relacionados: ACTION_PARAMETER_MASK_MISMATCH.

### Achados por jogador

- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-1 · step 3** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 4.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-2 · step 6** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 6.
  - Evidência compacta: {'action': [3, 0, 0, 21, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-3 · step 9** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 9.
  - Evidência compacta: {'action': [3, 0, 0, 22, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 1-4 · step 12** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 12.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-1 · step 15** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 15.
  - Evidência compacta: {'action': [3, 0, 0, 23, 0, 0], 'action_name': 'MOVE_BENCH', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-2 · step 18** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 18.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-3 · step 21** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 21.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-4 · step 24** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 24.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-5 · step 27** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 27.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-6 · step 30** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 30.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 2-7 · step 33** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 33.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}
- **HIGH · ACTION_PARAMETER_MASK_MISMATCH · round 3-1 · step 36** (unclassified; confiança não informada): Parâmetros da ação não correspondem à máscara condicional capturada.
  - Origem: referência não mapeada; sequência 36.
  - Evidência compacta: {'action': [6, 0, 0, 0, 0, 0], 'action_name': 'PASS', 'legal_action_audit': {'field_count': 0}}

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
