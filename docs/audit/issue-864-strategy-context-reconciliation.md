# Issue #864 — Reconciliação de estratégia PPO com streaks e urgência

## Escopo

A auditoria é exclusivamente Viewer/offline e consome o trace de decisão já persistido. Ela não altera seleção de estratégia, máscaras, logits, policy, reward, labels, treino ou rollout. Evaluator e Controller permanecem apenas comparativos.

## Identidade e estado

Cada decisão confronta a identidade de `strategy_decision.head_identity` com a identidade do trace: jogador, sequência de decisão do jogador, Engine instance e episódio. O round do trace é player-relative, enquanto o round gravado no cabeçalho estratégico é o round global do Engine; esses campos não são comparados como se compartilhassem a mesma semântica.

O estado nativo persistido no próprio registro de contexto usado para montar a observação é comparado com o vetor semântico v9 da mesma decisão. A identidade do snapshot nativo é cruzada com trace e strategy head (match/episode, jogador, sequência por jogador, sequência global e Engine instance); round global e player-relative são validados separadamente:
- índice 0: HP / 100;
- índice 8: win streak / 10;
- índice 9: loss streak / 10.

A comparação usa tolerância absoluta de `1e-6`. Métricas por fato só são agregadas quando identidade e projeção daquele fato estão validadas.

## Classificações

- `consistent`: identidade, contrato e fatos comparados concordam.
- `context_missing`: falta identidade ou algum fato necessário para comprovar a entrega.
- `stale`: existe marcador explícito de stale ou a identidade da cabeça diverge da identidade do trace.
- `invalid`: contrato semântico, vetor ou valor nativo é inválido.
- `contradiction_confirmed`: fato nativo e valor semântico divergem na mesma identidade exata.

Uma contradição de projeção não significa que a estratégia selecionada esteja errada. Ausência de win streak não é convertida em zero e contexto de decisão vizinho nunca é usado para completar dados.

## Proveniência da cabeça estratégica

O relatório expõe a estratégia ativa/amostrada, status de boundary, contexto compacto (idade normalizada e reward EMA recente), contrato e dimensões do head input, features recorrentes, máscara legal, logits, probabilidades persistidas e margem entre o logit selecionado e o melhor concorrente legal.

A margem é diferença de scores (logits), não probabilidade. Estratégia amostrada não precisa ser argmax; não se infere modo de amostragem a partir da margem. Para decisões sem nova boundary, a ausência de logits é esperada e não é classificada como erro.

## Limitações e interpretação

O strategy head consome features recorrentes produzidas pelo encoder semântico, estratégia anterior e contexto compacto. HP e streaks são fatores entregues ao encoder, mas a auditoria não atribui causalidade individual a esses fatores nem define regras rígidas do tipo “streak X obriga estratégia Y”. Para explicar uma seleção, são necessários o vetor de entrada persistido, estado recorrente/proveniência, máscara, logits e identidade da boundary.

Nenhum treino, partida ao vivo ou benchmark é executado por esta auditoria. A instrumentação não é adicionada ao hot path de treinamento.

## Distinção entre streak inativo e contexto ausente

O classificador econômico anterior tratava win/loss streak abaixo de 2 como `*_context_unavailable`. Isso confundia um valor observado de 0/1 (streak inativo) com um campo não persistido. A classificação Viewer agora separa `win_streak_not_active` / `loss_streak_not_active` de `*_context_unavailable`.

Da mesma forma, `emergency_context_not_established` agora significa HP observado acima de 40; HP ausente é `emergency_context_unavailable`. Se HP está crítico, mas a oportunidade não pode ser avaliada, o resultado permanece `emergency_opportunity_evidence_incomplete`. Essa separação permite explicar os agregados históricos sem afirmar que o PPO escolheu uma estratégia errada.
