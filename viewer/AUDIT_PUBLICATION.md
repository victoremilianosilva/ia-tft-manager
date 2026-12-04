# Publicação privada das auditorias do Viewer

A publicação é **exclusiva do aplicativo desktop Viewer**. O treinamento PPO, `Trainer`, rollouts, checkpoints e `scripts/train_main.py` não importam nem executam o publicador.

## Fluxo

1. O Viewer encerra a partida e finaliza os writers.
2. Ao clicar em **Publicar auditoria**, o Viewer valida `viewer_artifacts.manifest.json` e calcula o inventário SHA-256 dos arquivos da sessão.
3. O Viewer envia os arquivos diretamente para um repositório GitHub **privado**, usando a Git Database API. Não há bucket, S3, R2, servidor externo, GitHub Actions ou dependência adicional.
4. Os arquivos são divididos em partes de até 192 KiB. Arquivos UTF-8 continuam como texto legível; arquivos com bytes que não formam UTF-8 são armazenados em Base64, identificado no manifesto.
5. Um único commit publica as partes, `publication_manifest.json` e o ponteiro `sessions/<match_id>/latest.json`.

Os bytes originais são preservados. O manifesto contém o tamanho e SHA-256 de cada arquivo e de cada parte. O publicador valida o repositório como privado **antes de enviar qualquer blob** e bloqueia arquivos temporários, links simbólicos e sessões com manifesto inválido.

## 1. Criar o destino privado

O repositório de código `victoremilianosilva/ia-tft-manager` é público e **nunca será usado para armazenar logs de partidas**.

O destino já está criado e inicializado: [`victoremilianosilva/ia-tft-logs`](https://github.com/victoremilianosilva/ia-tft-logs). Ele é privado, possui branch `main` e é o repositório padrão do publicador. A integração GitHub do ChatGPT precisa continuar autorizada a ler esse repositório para que os arquivos publicados possam ser consultados nesta conversa.

## 2. Token do Viewer

Crie um token fine-grained com acesso **somente ao repositório privado `ia-tft-logs`** e permissão `Contents: Read and write`. O token é usado pelo Viewer para criar blobs, árvores e commits. O nome do repositório já é o padrão no código; só configure `TFT_VIEWER_AUDIT_GITHUB_REPOSITORY` se quiser substituir o destino.

Configure estas variáveis no processo que inicia o Viewer:

| Variável | Uso |
|---|---|
| `TFT_VIEWER_AUDIT_GITHUB_REPOSITORY` | Opcional; padrão `victoremilianosilva/ia-tft-logs` |
| `TFT_VIEWER_AUDIT_GITHUB_TOKEN` | Token fine-grained com `Contents: Read and write` |
| `TFT_VIEWER_AUDIT_GITHUB_BRANCH` | Opcional; branch padrão do repositório, normalmente `main` |

Exemplo no PowerShell:

```powershell
$env:TFT_VIEWER_AUDIT_GITHUB_TOKEN = "..."
$env:TFT_VIEWER_AUDIT_GITHUB_BRANCH = "main"
python -m viewer.main
```

O token não deve ser colocado em arquivos versionados nem compartilhado. O Viewer não o escreve nos logs.

## 3. Publicar e consultar

1. Execute a partida no Viewer e aguarde o encerramento.
2. Clique em **Publicar auditoria**.
3. O Viewer valida os dados, publica os blobs e cria um commit no repositório privado.
4. O resultado informa o caminho do manifesto e o ponteiro `latest.json`.

Para localizar uma sessão, consulte `sessions/<match_id>/latest.json`. Ele informa o `snapshot_id` e o caminho de `publication_manifest.json`. O manifesto lista os caminhos de todas as partes e o modo de reconstrução de cada arquivo.

Com a integração GitHub autorizada no repositório privado, a auditoria pode ler o ponteiro, o manifesto e os arquivos de texto diretamente. Não é necessário anexar ZIP ou JSONL no chat.

## Retenção e limites

- Cada parte tem no máximo 192 KiB de bytes originais. Isso mantém os arquivos individuais pequenos e legíveis pelo conector.
- O conteúdo original é preservado por concatenação das partes; entradas não UTF-8 são representadas em Base64.
- Cada publicação cria um commit no repositório privado. Os dados permanecem no histórico Git; não existe expiração automática nesta implementação.
- O tamanho do repositório cresce conforme as partidas publicadas. Use o repositório dedicado apenas para auditorias e acompanhe seu tamanho.
- Repetir a publicação mantém o mesmo `snapshot_id` quando o conteúdo e a revisão de origem são iguais.

## Isolamento

O botão **Publicar auditoria** continua habilitado somente após a sessão terminar ou falhar. A publicação roda na thread de background do Viewer e não bloqueia o engine. `viewer/audit_publication.py` é importado sob demanda pela interface; PPO, Trainer, rollout, rewards, checkpoints e entrypoints de treinamento não executam essa funcionalidade.
