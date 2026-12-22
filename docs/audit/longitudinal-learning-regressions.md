# Auditoria longitudinal de aprendizado e regressões

## Objetivo e limites

A auditoria compara partidas de múltiplas sessões e checkpoints sem confundir
resultado realizado com qualidade ex-ante da decisão. É uma ferramenta de
observabilidade offline: não altera PPO, rewards, checkpoints ou decisões.
O Evaluator permanece estritamente como referência comparativa; sua recomendação
nunca é injetada no treinamento.

## Entrada reproduzível

Execute a partir da raiz do repositório:

```bash
python -m viewer.longitudinal_audit <diretório-dos-runs> --output audit_longitudinal.md
```

Cada diretório de run precisa conter o `run_manifest.json` já produzido pelo
treinamento e um resumo compacto de sessão com um destes nomes:

- `longitudinal_session_summary.json`
- `behavioral_report.json`
- `audit_behavioral_report.json`

Os dois últimos usam o contrato do relatório comportamental do Viewer:
`session_metadata`, `decision_timeline`, `round_outcome_timeline` e
`action_evaluator_decision_metrics`. O primeiro aceita o mesmo formato e pode
incluir `longitudinal_metrics` com métricas finais já calculadas. Nenhum log
JSONL/SQLite bruto é necessário ou copiado para o relatório. O comando só lê os
artefatos; a saída é Markdown atômica e concisa.

## Compatibilidade

A identidade de experimento considera algoritmo, arquitetura da policy,
dimensões de ação, contrato semântico, contrato de reward, máscara de ação,
módulo do engine, hashes dos catálogos, features de runtime e configuração de
treinamento. Seed e opções operacionais de resume/output são excluídas para
permitir replicações equivalentes. Diferenças relevantes criam grupos
separados. Identidades incompletas são excluídas do pooling e aparecem na seção
de sessões não comparáveis; não são tratadas como compatíveis por padrão.

Checkpoint e seed são mantidos como dimensões de proveniência em cada sessão.
A agregação não presume que checkpoints diferentes sejam equivalentes: a
compatibilidade de arquitetura/contratos/configuração apenas define se as
métricas respondem ao mesmo experimento.

## Métricas e incerteza

O relatório agrega por partida: colocação, sobrevivência, força do tabuleiro,
ouro final, compras, pares e reward observado. Cada métrica informa seu próprio
n e, quando há ao menos duas observações, intervalo de confiança de 95%
aproximado para a média. Taxas usam intervalo de Wilson. Campos ausentes
permanecem indisponíveis, nunca zero.

A seção ex-ante é separada: distribuição/diversidade de ações e estratégias,
entropia normalizada, transições e estabilidade estratégica/ações, concordância
PPO × Evaluator e perfis de ações/estratégias por contexto. A adaptação
contextual é estimada pela distância de variação total entre distribuições de
ações em contextos distintos com amostra mínima; isso mede mudança de política
condicionada ao contexto, não se a decisão é correta nem se maior diferença é
sempre desejável.

Quando o resumo contém dados por rodada, o relatório calcula médias de ouro,
gasto, nível e rerolls ao longo da partida. Também acompanha mudanças de
composição observadas no timeline. Campos inexistentes ficam indisponíveis,
sem inferir trajetória a partir de saldo final.

## Regressões e interpretação

Dentro de cada grupo compatível, o auditor compara janelas cronológicas
iniciais e recentes, exigindo pelo menos três observações válidas por janela.
Sinaliza candidatos a regressão/distribuição para colocação, sobrevivência,
força, ouro final e trajetória econômica, compras, pares, composição, rewards,
concordância, entropia/diversidade, estabilidade e adaptação contextual. Para
métricas de comportamento, queda de diversidade/estabilidade/adaptação pode ser
sinalizada como possível colapso; o indicador é diagnóstico, não uma meta de
maximização. Limiares são explícitos no código e resultados incluem médias,
delta e amostra. Compras, ouro, gasto e mudanças de composição são tratados
como mudanças de distribuição, sem direção universalmente boa.

O relatório também gera agregados estratificados por checkpoint e seed dentro
de cada grupo compatível. Isso permite comparar proveniência separadamente do
pool geral e evita interpretar um checkpoint/seed específico como amostra
equivalente ao conjunto inteiro.

Uma regressão candidata não prova que uma mudança de código causou a diferença.
Considere seed, checkpoint, tamanho da amostra, configuração e incerteza antes
de atribuir causa. A auditoria não usa vitória/derrota como substituto da
qualidade de cada decisão.

## Política de artefatos

Versionar somente código, testes e esta documentação. Resumos de sessão e
relatórios gerados são entradas/saídas locais; não adicionar JSONL, SQLite,
checkpoints ou grandes dumps ao Git.
