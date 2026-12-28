# Issue #847 — contrato e rastreabilidade da projeção futura entregue ao PPO

## Decisão arquitetural

O contrato ativo permanece `tft.ppo.semantic-native-state.v9` (versão 9). Nenhuma nova feature foi aprovada nesta issue e nenhuma dimensão de observação/checkpoint é alterada.

A única projeção de plano futuro entregue como feature independente ao PPO é o nível-alvo da composição ativa:

- `composition_target_level_valid` e `composition_target_level_evidence_current` são combinados em um gate de validade.
- O gate ocupa `semantic_state.numeric[70]`.
- `composition_target_level` é normalizado por 10 e ocupa `semantic_state.numeric[71]`, apenas quando plano e evidência estão válidos/atuais; caso contrário ambos os valores são zero.
- Os offsets 70–71 pertencem aos 72 globals do contrato v9.
- A sequência consumida pelo strategy head é snapshot semântico → carrier numérico → semantic encoder → GRU/recurrent representation → `strategy_head`. O nível-alvo não é um argumento paralelo do head.

## Campos de projeção futura e disposição

| Campo | Origem | Estado/cobertura | Consumidor |
|---|---|---|---|
| `composition_target_level_valid` | strategic-owner observation v4 | Gate booleano; consumido em offset 70 | PPO semantic encoder |
| `composition_target_level_evidence_current` | strategic-owner observation v4 | Gate de freshness; consumido indiretamente em offset 70 | PPO semantic encoder |
| `composition_target_level` | plano nativo `native.composition-target-level.v1` | `target/10` em offset 71 somente se válido e atual; ausente/stale vira zero | PPO semantic encoder |
| `composition_target_level_evidence` | snapshot de evidência do planner | Validado na projeção; os campos brutos não são dimensões PPO independentes | Validação/proveniência |
| `opportunity_costs[].horizon_rounds` | linhas nativas de opportunity cost | Mantido em provenance; não é feature independente | Viewer/auditoria |
| `opportunity_costs[].uncertainty` | linhas nativas de opportunity cost | Mantido em provenance; não é feature independente | Viewer/auditoria |
| origem, rationale, revisão, versões e identidade do plano | strategic-owner provenance v4 | Metadados de controle/proveniência, não tensor neural | Validação/Viewer |

A cadeia não contém timestamp de parede para o plano. Freshness é lógica e usa identidade do Engine/episódio/decisão/jogador/round e `strategic_context_sequence`; não se inventa timestamp nem se reconstrói identidade.

## Diagrama de entrega

```mermaid
flowchart TD
  A["TFTEngine::get_audit_snapshot<br/>native player + strategic owner v4"] --> B["SemanticProjectionV9<br/>validates identity, plan and evidence"]
  B --> C["Native binding<br/>numeric [lobby, 8, 7960] + identity sidecar"]
  C --> D["NativePPOInputBatch<br/>aligned semantic_state"]
  D --> E["semantic_encoder<br/>global offsets 70-71"]
  E --> F["GRU / recurrent features"]
  F --> G["strategy_head"]
  B -. "plan provenance, evidence, horizon, uncertainty" .-> H["Viewer / audit only"]
  H -. "never a policy source" .-> X["Evaluator / Controller excluded"]
```

## Dimensões: 1×1 versus 7.960

Esses números descrevem coisas diferentes:

- `observation_carrier`: shape por agente `[agent, 1]`, um escalar neutro de compatibilidade/encaminhamento. A policy estrita não usa seu valor como feature semântica.
- `semantic_state.numeric`: shape por agente `[agent, 7960]`, carrier numérico semântico nativo v9. Inclui 72 globals, 42 slots × 45 features de entidade e blocos de item/anvil.
- IDs categóricos são carriers separados: `champion_ids [agent, 42]` e `trait_ids [agent, 42, 10]`; máscaras de ação também são side input separado.
- O semantic encoder não recebe os 7.960 valores crus como um único vetor plano: ele constrói uma representação de entrada de dimensão 3.304 a partir dos grupos semânticos/embeddings. Portanto 3.304 é dimensão de entrada do encoder, 7.960 é dimensão do carrier numérico e 1 é o carrier neutro legado.
- A dimensão 7.960 não é uma alteração de observação introduzida nesta issue. É o layout numérico v9 existente.

## Auditoria automatizada

`future_projection_audit.py` reconcilia, em execução de relatório e fora do hot path, a proveniência estratégica do row de projeção com o vetor numérico de 7.960 elementos. A auditoria publica status por campo (`present`, `absent`, `stale`, `invalid`), se o campo foi efetivamente consumido, offsets, identidade lógica e motivos de divergência.

A auditoria falha fechada: dimensões incorretas, identidade ausente, contrato incompatível, evidência incompleta ou valores que não correspondem aos offsets 70–71 são `invalid`; não há reparo, fallback temporal ou síntese de valores. Metadados de horizon/uncertainty são listados como Viewer-only e nunca marcados como consumidos.

## Compatibilidade e isolamento

- Semantic contract continua v9; strategic-owner source continua v4; native PPO input continua v2.
- Nenhuma alteração de pesos, dimensão, normalização, actor/critic, reward ou checkpoint migration.
- Checkpoints v9 continuam sujeitos à validação estrita existente; contratos diferentes continuam rejeitados.
- Evaluator e Controller continuam exclusivamente comparativos/diagnósticos. Não são fontes, labels, teachers, rewards ou inputs PPO.
- O relatório é opt-in por chamada de auditoria; não adiciona telemetry nem trabalho ao loop de decisão, inferência ou treinamento.

## Testes

`tests/test_future_projection_audit.py` cobre entrega atual, plano ausente, plano stale, carrier inválido/mismatch, identidade ausente, dimensão incorreta e exclusão de metadados de horizon/uncertainty do PPO. Os testes existentes de projeção nativa, semantic encoder, strategy head e checkpoint v9 continuam sendo a prova de integração entre as camadas.
