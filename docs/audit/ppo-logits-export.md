# Offline PPO decision logits export

Use this tool against a completed local Viewer session. It opens viewer_session.sqlite3 read-only through ViewerSQLiteAuditReader, validates schema/integrity/session identity, and exports a compact filtered diagnostic set. Do not commit the SQLite database or WAL/SHM files.

From the repository root in PowerShell:

```powershell
.\.venv\Scripts\python.exe scripts\export_ppo_decision_logits.py viewer\sessions\match-20261222-201326-6b106837
```

The default output directory is viewer/sessions/<match>/ppo_logits_export/. Use --out-dir to choose another location, --expected-match-id to pin the session identity, --gold-min to change the high-gold threshold, and --critical-hp to change the critical-health threshold.

Outputs:

- ppo_decision_logits.jsonl: filtered decisions with full action vectors, masks, strategy evidence, context, and event-reconciliation status.
- ppo_decision_logits.csv: compact comparison of BUY_XP/REROLL legality, logits/probabilities, selected action, strategy and executed action.
- ppo_decision_logits.md: counts, evidence coverage and unmatched/ambiguous decision identities.

The action head is read from the persisted policy_output.distributions entry named type; its mask is the mask applied to the logits. Strategy evidence is read from policy_output.strategy_decision and, when available, the sampled neural trace. Older sessions may not persist strategy logits or masks; the exporter reports that as missing/partial rather than re-running the policy or reconstructing probabilities.

Event reconciliation uses the exact player/engine/player-decision identity. A legacy fallback is accepted only when the player/decision sequence maps to exactly one event. Missing and ambiguous matches are explicit. The tool never uses Evaluator or EconomicController recommendations as policy labels.

This is an offline export only: it does not load a checkpoint, recompute inference, alter masks/rewards/weights, instrument the training hot path, or require a new Viewer match, benchmark, or training run.


## Estratégia: proveniência da cabeça

Nas sessões capturadas com a nova instrumentação Viewer, cada fronteira estratégica persiste:
- logits pré-máscara e logits/probabilidades/máscara efetivamente usados na seleção;
- vetor concatenado exato consumido por `strategy_head` (`strategy_head_input`, contrato `tft.ppo.strategy-head-input.v1`);
- projeção recorrente, estratégia anterior e contexto de idade/resultado que compõem esse vetor;
- estado da captura (`sampled_at_boundary` ou `retained_previous_strategy`) e metadados de continuidade/reset da GRU.

O exportador mostra a cobertura da proveniência e uma tabela estratégia amostrada na fronteira → ação PPO selecionada. A tabela inclui apenas fronteiras com nova amostragem; decisões que mantêm a estratégia anterior não são contabilizadas como novas escolhas estratégicas.

A captura do vetor exato permite conferir a entrada da cabeça com o checkpoint correspondente. Ela não torna automaticamente reproduzível toda a história anterior da GRU: a proveniência do estado recorrente, identidade e reset continua explícita nos metadados. Sessões antigas sem esses campos permanecem `not_persisted` ou `context_missing`; nunca são completadas por inferência retroativa.

RewardManager não é reconstruído a partir de logs Viewer sem identidade de transição e proveniência do rollout. O relatório não atribui causalidade nem usa o Evaluator como fonte de rótulos.


## PPO rollout → RewardManager provenance (opt-in)

Training already receives the native per-player reward carriers `rewards`, `action_rewards`, `combat_rewards`, and `placement_rewards`. The transition builder validates those immutable arrays and copies only the four tiny [lobby, player] scalar carriers into one compact owner, avoiding retention of the much larger native auto-reset snapshot. RolloutBuffer retains the compact owner alongside the exact decision/next-state identities and native ActionContext. No tensor copy, host/device transfer, or per-action serialization is added.

The opt-in versioned transition sidecar (`tft.native-rollout-transition` v4; default remains v3) validates that all four reward arrays are finite, contiguous float32 [lobby, player] carriers and that:

`total = action + combat + placement`

The ActionOutcomeEvent remains the authoritative per-player evidence for RewardManager subterms (economic, strategic coherence, opportunity cost, acquisition, item assignment, unit progression, board quality and action efficiency). The rollout accessor validates its event ID and source player-decision sequence against the exact PPO decision identity. The strategy source is resolved by RolloutBuffer's same-agent/same-episode boundary index; no nearest-time, cross-player or cross-episode matching is permitted.

To persist a diagnostic artifact, opt in explicitly before running the usual training command in PowerShell:

```powershell
$env:TFT_PPO_ROLLOUT_AUDIT_PATH = "artifacts\audit\ppo_rollout_strategy_reward.jsonl"
# Execute the usual training command.
```

At each completed update boundary, after temporal attribution has been finalized, the exporter appends JSONL transition records and a Markdown per-update summary. The JSONL distinguishes native reward components from the final PPO reward after temporal attribution, preserves the action event's RewardManager evidence, links each action row to its exact strategy boundary, and separates requested from effective action/execution status. It also includes causal TemporalEvents when they explicitly reference the ActionOutcomeEvent.

When `TFT_PPO_ROLLOUT_AUDIT_PATH` is unset, the exporter is not imported or called, no reward carrier is copied into RolloutBuffer, and no audit file is written. The Evaluator is never accessed. This is diagnostic evidence, not a reward change or causal claim; only the three native top-level reward components are decomposed in the PPO carrier, while individual RewardManager terms are retained from their versioned ActionOutcomeEvent evidence.


Each rollout JSONL row is also bound to the existing training-run manifest:
manifest/identity hashes, source revision, native Engine artifact hash, seed,
initial policy-state hash and policy architecture version. The policy update
index used to collect the rollout is recorded. A per-update checkpoint hash is
explicitly unavailable in this artifact: computing it would require copying and
hashing the full model state on the training path, which this audit deliberately
avoids. The manifest binding and update index must not be misrepresented as a
per-update checkpoint hash.


The Viewer export report also groups the full action-type probability vectors by
the strategy recorded as active in each decision context, including decisions
that retain the previous strategy. For each action type it reports the number
of legal decisions, mean probability conditional on legality, selection count
and mean probability when selected. This is distinct from the same-step
strategy-boundary → selected-action count table. It lets the audit compare
economic action preferences under `PRESERVE_WIN_STREAK`,
`EMERGENCY_INVESTMENT`, and the other strategies without treating an illegal
action's masked zero as a low policy preference.


For fresh strategy boundaries with complete evidence, the report compares the
selected strategy's captured probability and pre-mask logit against the
strongest other legal strategy. This exposes the decision margin behind a
choice such as `PRESERVE_WIN_STREAK` versus `EMERGENCY_INVESTMENT`. It is
policy-output evidence, not feature attribution or proof that a particular
context field caused the choice; the exact head input is retained so a later
offline sensitivity analysis can be performed without fabricating inputs.


## Estratégia ativa: integridade e reconciliação do filtro

A distribuição condicionada é agrupada somente quando a identidade da estratégia ativa
é válida no catálogo e sua origem está explícita: `selected_at_boundary` para uma
nova amostragem válida ou `retained_previous` para a estratégia persistida. Registros
com estratégia desconhecida ou identidade inválida permanecem no JSONL/contexto de
auditoria, mas não contaminam médias condicionadas; são contabilizados separadamente.
Não há propagação da estratégia de uma decisão vizinha.

O relatório reconcilia o total de linhas canônicas do SQLite, contextos com identidade
utilizável, registros exportados e exclusões pelo filtro. Cada exclusão recebe uma
categoria explícita (ouro abaixo do limiar sem BUY_XP/REROLL legal, máscara ausente ou
inválida, HP crítico sem ação econômica legal ou ouro indisponível). Isso evita
confundir o conjunto filtrado com a cobertura total de contextos e não tenta reconstruir
distribuições ausentes. Os logits, probabilidades e máscaras são apenas os valores
persistidos no instante da inferência; nenhuma inferência é executada novamente.


A seção `Contextos individuais excluídos do JSONL` lista a identidade de cada
contexto com identidade válida que não passou pelo filtro, junto da classificação
exata aplicada. Contextos sem identidade são contados separadamente, pois não há
chave confiável para listá-los. O estado `stale` não é inferido: só pode ser afirmado
quando a sessão contém marcador explícito de temporalidade/proveniência que o prove;
caso contrário, a limitação fica declarada como não verificável.


## Validação matemática e reconciliação do relatório

O exportador valida as duas cabeças de forma independente. Para a cabeça de ações, compara as probabilidades persistidas com o Softmax dos logits pós-máscara, verifica soma unitária, probabilidade zero em ações ilegais, entropia, ação selecionada e probabilidade selecionada. Quando a probabilidade não foi persistida, ela pode ser reconstruída offline exclusivamente dos logits e da máscara capturados; isso não executa novamente a política.

A semântica de seleção usa o campo deterministic persistido no contexto: decisões determinísticas são verificadas contra o argmax mascarado; decisões estocásticas são verificadas apenas quanto à legalidade da ação e consistência da probabilidade selecionada. Ausência desse campo não autoriza inferir o modo.

A cabeça estratégica tem validação Softmax separada, incluindo máscara, soma, entropia e identidade da estratégia selecionada. Suas probabilidades nunca são usadas para preencher a distribuição da cabeça de ações.

O relatório diferencia total canônico de contextos SQLite, contextos com identidade utilizável, decisões exportadas após o filtro, decisões excluídas com classificação individual e evidência incompleta, inválida ou reconstruída. Assim, a diferença entre contextos canônicos e linhas JSONL filtradas não é tratada como perda de dados. Registros sem identidade são contados separadamente. Nenhuma classificação stale é inferida sem marcador temporal explícito.


## Contrato de ações e leitura das probabilidades

O catálogo de ações é derivado de `action_contract.py` (`tft.ppo-action.v1`), atualmente com nove ações, incluindo `EQUIP_FROM_INVENTORY` e `CRAFT_AND_EQUIP`. O exportador também aceita vetores históricos de sete posições somente quando logits e máscara têm a mesma largura; ele não pode classificar um vetor de nove posições como inválido por usar um catálogo legado.

A auditoria deve distinguir:
- logits pós-máscara persistidos;
- logits pré-máscara, quando capturados;
- máscara booleana e ações legalmente disponíveis;
- probabilidades persistidas, quando existirem;
- probabilidades reconstruídas offline por Softmax dos logits pós-máscara quando o vetor não foi persistido.

Probabilidade reconstruída não deve ser descrita no Markdown como probabilidade originalmente capturada pela policy. O relatório identifica explicitamente a origem usada.