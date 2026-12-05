# Publicação privada das auditorias do Viewer

A publicação é exclusiva do aplicativo desktop Viewer. O treinamento PPO, Trainer, rollouts, checkpoints e `scripts/train_main.py` não importam nem executam o publicador.

## Fluxo obrigatório: auditar primeiro, publicar depois

1. O Viewer encerra a partida (ou registra uma interrupção/falha) e fecha todos os writers.
2. Ao clicar em **Gerar auditoria completa e publicar**, o Viewer executa `scripts/audit_viewer_match.py` sobre a sessão finalizada.
3. A auditoria integral é persistida em `<sessão>/audit/`: relatório estruturado `audit_report.json`, cobertura `artifact_coverage.json`, relatório comportamental `behavioral_report.json`, documento consolidado Markdown, versão HTML e todos os capítulos Markdown produzidos pelo analisador.
4. `audit_bundle_manifest.json` lista cada arquivo do pacote de auditoria com tamanho e SHA-256. O manifesto raiz da sessão é atualizado depois da geração dos relatórios.
5. Somente após essas etapas o Viewer calcula o inventário final e publica todos os arquivos da sessão, incluindo a pasta `audit/`, em um único snapshot Git.
6. Antes de declarar sucesso, o Viewer lê novamente a referência da branch, o commit e a árvore recursiva no GitHub, conferindo se todos os caminhos e SHAs enviados estão presentes. Só então informa o snapshot, o manifesto e o ponteiro `sessions/<match_id>/latest.json`.

A publicação percorre recursivamente a pasta da sessão. Portanto, não envia apenas os logs brutos: inclui também todos os documentos, capítulos, HTML, JSON estruturados e manifestos da auditoria. Se a geração da auditoria falhar ou faltar um entregável obrigatório, a publicação é bloqueada. Os arquivos locais são preservados para correção e nova tentativa.

Ao fechar o Viewer com uma sessão ainda não publicada, o aplicativo registra a interrupção (quando aplicável), fecha os writers/engine, executa a auditoria completa e tenta publicar antes de encerrar a janela. Se a publicação falhar, a janela permanece aberta para nova tentativa; o usuário pode optar explicitamente por fechar mantendo os arquivos apenas localmente.

Os arquivos são divididos em partes de até 1 MiB. Arquivos UTF-8 continuam como texto legível; arquivos que não formam UTF-8 válido são armazenados em Base64, identificado no manifesto. Os bytes originais são preservados. O publicador valida o repositório como privado antes de enviar qualquer blob e bloqueia arquivos temporários, links simbólicos e sessões com manifesto inválido.

## 1. Destino privado

O repositório de código `victoremilianosilva/ia-tft-manager` é público e nunca será usado para armazenar logs de partidas.

O destino dedicado é [`victoremilianosilva/ia-tft-logs`](https://github.com/victoremilianosilva/ia-tft-logs). Ele deve permanecer privado e com a branch de publicação configurada. A integração GitHub do ChatGPT precisa continuar autorizada a ler esse repositório para que os arquivos publicados possam ser consultados nesta conversa.

## 2. Token do Viewer

Crie um token fine-grained com acesso somente ao repositório privado `ia-tft-logs` e permissão `Contents: Read and write`. O token é usado pelo Viewer para criar blobs, árvores e commits.

Configure estas variáveis no processo que inicia o Viewer:

| Variável | Uso |
|---|---|
| `TFT_VIEWER_AUDIT_GITHUB_REPOSITORY` | Opcional; padrão `victoremilianosilva/ia-tft-logs` |
| `TFT_VIEWER_AUDIT_GITHUB_TOKEN` | Token fine-grained com `Contents: Read and write` |
| `TFT_VIEWER_AUDIT_GITHUB_BRANCH` | Opcional; branch padrão `main` |

Exemplo no PowerShell:

```powershell
$env:TFT_VIEWER_AUDIT_GITHUB_TOKEN = "..."
$env:TFT_VIEWER_AUDIT_GITHUB_BRANCH = "main"
python -m viewer.main
```

O token não deve ser colocado em arquivos versionados nem compartilhado. O Viewer não o escreve nos logs.

## 3. Operação

1. Carregue o checkpoint e execute a partida no Viewer.
2. Aguarde o encerramento ou feche a janela para registrar uma interrupção.
3. Para a sessão atual, clique em **Gerar auditoria completa e publicar**. Se estiver fechando a janela com uma sessão não publicada, o mesmo pipeline é iniciado automaticamente.
4. Para uma auditoria já gerada, abra **Auditoria completa…**, selecione a pasta da sessão e clique em **Publicar auditoria existente**. Esse caminho valida o manifesto e os hashes do pacote existente e publica os arquivos sem executar novamente o analisador.
5. A interface mostra o progresso da validação e do upload. Na publicação de auditoria existente, nenhuma fase de análise é repetida.
6. Confirme a mensagem final: ela apresenta Match, quantidade de arquivos da sessão, quantidade de arquivos da auditoria, partes, snapshot, manifesto e `latest.json`.

Para localizar uma sessão, consulte `sessions/<match_id>/latest.json`. Ele informa o `snapshot_id` e o caminho de `publication_manifest.json`. O manifesto lista todos os arquivos da sessão e suas partes, incluindo o pacote `audit/`. Dentro dele, `audit_bundle_manifest.json` permite conferir individualmente os documentos da auditoria.

## Integridade e retenção

- Cada parte possui no máximo 1 MiB de bytes originais.
- O manifesto de publicação registra tamanho e SHA-256 dos arquivos e de cada parte.
- O manifesto do pacote de auditoria registra tamanho e SHA-256 de cada relatório/documento gerado.
- Cada publicação cria um commit no repositório privado. Os dados permanecem no histórico Git; não existe expiração automática nesta implementação.
- O tamanho do repositório cresce conforme as partidas publicadas. Use o repositório dedicado apenas para auditorias e acompanhe seu tamanho.
- Repetir a publicação mantém o mesmo `snapshot_id` quando conteúdo e revisão de origem são iguais.

## Isolamento

A geração e a publicação são executadas em uma thread de background do Viewer e não bloqueiam a interface. `viewer/audit_pipeline.py` coordena a auditoria completa; `viewer/audit_publication.py` só é chamado depois que todos os entregáveis foram persistidos. PPO, Trainer, rollout, rewards, checkpoints e entrypoints de treinamento não executam essa funcionalidade.
