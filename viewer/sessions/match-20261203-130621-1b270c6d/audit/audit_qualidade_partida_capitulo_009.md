<!-- source: audit_estrategia.md; part: 1/1 -->
# Strategic Planner — recomendações

Direção atual e recomendação do planner são mantidas separadas. O planner não altera o compromisso ativo nesta fase.

> Recomendações em shadow mode são diagnósticos heurísticos. Elas não foram executadas nem alteraram a ação do PPO.

| Jogador | Round | Steps observados | Observações | Direção ativa | Decisão | Direção alvo | Âncora | Confiança | Custo de transição | Preservadas | Substituíveis | Candidatos avaliados (ID/direção/score/resultado) | Motivo |
|---|---|---|---:|---|---|---:|---:|---:|---:|---|---|---|---|

**Dados do Strategic Planner indisponíveis** nesta sessão. Logs anteriores à captura shadow continuam válidos para as demais auditorias.

Revisões estratégicas únicas: **0**.
Snapshots estratégicos observados: **0** (inclui repetições por ação).
Candidatos de âncora avaliados: **0**.


### Auditoria de KEEP — continuidade fundamentada versus persistência

- KEEP auditados: **0**
- Confiança da direção atual: 
- Motivos/path: 

| Jogador | Round | Step | Direção | Score atual | Conf. direção atual | Conf. alternativa | Score alternativa | Vantagem | Viável | Motivo | Lock | Candidato pendente | Streak | Limite PIVOT |
|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|

#### Classificação da sustentação do KEEP

- KEEP fundamentado por evidência atual: **0**
- KEEP associado principalmente à persistência/investimento: **0**
- KEEP inconclusivo por falta de evidência: **0**
- Resultados das alternativas: 

#### Distribuição por jogador/round

| Jogador | Round | Fundamentados | Persistência/investimento | Inconclusivos |
|---|---|---:|---:|---:|
| — | — | 0 | 0 | 0 |

| Jogador | Round | Step | Classificação | Viabilidade atual | Score atual | Unidades alinhadas | Board-only | Somente investimento | Lock | Candidato pendente | Alternativa | Motivos observados |
|---|---|---:|---|---|---:|---:|---:|---:|---|---|---|---|
| — | — | — | Sem revisões KEEP | — | — | — | — | — | — | — | — | — |

A classificação exige viabilidade explícita ou sinais estratégicos atuais observados para considerar KEEP fundamentado. Lock, streak e proxies de investimento são reportados separadamente; não demonstram causalidade. A ausência de alternativa gerada nunca é contada como evidência positiva da composição atual.

### Unidades preservadas — sinais estratégicos versus investimento

| Jogador | Round | Unidade | Área | Estrelas | Classificação | Sinais estratégicos | Indicadores de investimento |
|---|---|---|---|---:|---|---|---|
| — | — | Sem unidades preservadas identificáveis no snapshot | — | — | — | — | — |

Unidades preservadas com evidência observável: **0**.
Classificações são proxies do snapshot (core, traits, presença no board, estrelas, itens e cópias). Não provam que o Planner preservou por investimento anterior; custo passado não é valor estratégico por si só.

### Thresholds e histerese configurados

| Parâmetro | Valor padrão no StrategicPlannerConfig |
|---|---:|
| Score mínimo de âncora | 0.01 |
| Vantagem mínima para ADAPT | 0.10 |
| Vantagem absoluta para mudança | 0.75 |
| Vantagem relativa para mudança | 20% |
| Revisões consecutivas desbloqueado | 2 |
| Revisões consecutivas bloqueado | 3 |

CompositionDirectionPolicy possui política separada: vantagem absoluta 0.75, relativa 20% e 3 atualizações consecutivas quando bloqueada. Os valores são defaults do código; a auditoria não presume configuração customizada em runtime.

### Evolução posterior dos KEEP

| Jogador | Round | Step | Próximo round | Δ HP | Δ Ouro | Δ Board | Próximos 2 rounds Δ HP / Ouro / Board | Colocação final |
|---|---|---:|---|---:|---:|---:|---|---:|
| — | — | — | — | — | — | — | — | — |

A evolução posterior é associação temporal, não atribuição causal à recomendação shadow.


### Auditoria de INSUFFICIENT_EVIDENCE

| Jogador | Round | Step | Motivo específico | Geração de candidatos | Direção atual | Viável atual | Score atual | Score âncora | Vantagem | Mín. ADAPT | Limite PIVOT | Conf. âncora | Conf. direção atual | Âncora disponível | Filtros (considerados/gerados/catálogo ausente/planos vazios/âncora ausente) |
|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| — | — | — | Dados INSUFFICIENT_EVIDENCE indisponíveis | — | — | — | — | — | — | — | — | — | — | — | — |

**Motivos agregados:** 
**Motivos de geração agregados:** 
**Viabilidade da direção atual:** 

Confiança da âncora e confiança da direção atual são derivadas de score e não são probabilidades calibradas. Snapshots por ação podem repetir a mesma revisão; não devem ser contados como revisões independentes.


### Cobertura de âncoras por jogador/round

| Jogador | Round | Observações | INSUFFICIENT_EVIDENCE | Âncoras consideradas | Candidatos gerados | Rejeitados por custo < 4 | Sem âncora custo 4/5 | Sem unidades âncora |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| — | — | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

As contagens são observações por ação, não revisões independentes. A rejeição por custo inferior a 4 reflete o filtro atual da geração de âncoras; nenhuma direção inicial é inferida a partir desses candidatos rejeitados.
