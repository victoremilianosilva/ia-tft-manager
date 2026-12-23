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
