# Publicação privada das auditorias do Viewer

Este fluxo é **exclusivo do aplicativo desktop Viewer**. O treinamento PPO, `Trainer`, rollouts, checkpoints e `scripts/train_main.py` não importam nem executam o publicador.

**Importante:** o repositório `victoremilianosilva/ia-tft-manager` é público. Por isso, os bundles de partidas não devem ser publicados como Artifacts nele. O destino obrigatório é um repositório GitHub **privado** dedicado às auditorias. O workflow deste repositório é um modelo para copiar para esse destino privado.

## Fluxo

1. O Viewer encerra a partida (ou registra uma falha) e fecha os writers.
2. Ao clicar em **Publicar auditoria**, o Viewer valida `viewer_artifacts.manifest.json`, empacota todos os arquivos da pasta da sessão e confere novamente cada SHA-256.
3. O bundle ZIP é enviado em uma thread de background para um bucket privado compatível com S3. O SDK executa multipart upload e retries de partes durante a operação.
4. O Viewer envia um `repository_dispatch` para o repositório privado com apenas `match_id`, chave do objeto, SHA-256, tamanho e revisão.
5. O workflow instalado no repositório privado baixa o bundle, valida tamanho, hash, inventário e manifesto da sessão, e publica o ZIP como Artifact privado.

Os bytes originais dos arquivos de sessão não são reserializados nem resumidos. O inventário interno registra tamanho e SHA-256 de cada arquivo. Arquivos temporários `.tmp`/`.temp`, links simbólicos, partes órfãs e sessões com manifesto inválido bloqueiam a publicação.

## 1. Criar o destino privado

Crie um repositório GitHub privado dedicado, por exemplo `ia-tft-manager-audits`. Não use o repositório público do projeto como destino.

Depois que a PR que contém este código estiver incorporada em `new-arquiteture`, copie o arquivo `.github/workflows/viewer-audit-artifact.yml` do projeto para o repositório privado, no mesmo caminho `.github/workflows/viewer-audit-artifact.yml`. O workflow do destino privado faz checkout do código público em `new-arquiteture` apenas para executar o verificador; o bundle e o Artifact ficam no repositório privado.

O workflow precisa estar na branch padrão do repositório privado para receber `repository_dispatch`.

## 2. Armazenamento privado

Crie um bucket privado em AWS S3 ou Cloudflare R2. Não habilite acesso público.

Para R2, use:
- Endpoint: `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`
- Região: `auto`
- Bucket: nome do bucket privado
- Access key/secret: credenciais S3 do R2

Use credenciais separadas:
- **Viewer publisher:** permissão de escrita no prefixo de auditorias, incluindo multipart upload.
- **GitHub Actions:** somente leitura (`GetObject`) no mesmo prefixo.

Configure estas variáveis no processo que inicia o Viewer:

| Variável | Uso |
|---|---|
| `TFT_VIEWER_AUDIT_S3_BUCKET` | Nome do bucket |
| `TFT_VIEWER_AUDIT_S3_ENDPOINT_URL` | Endpoint S3; vazio para AWS S3 padrão |
| `TFT_VIEWER_AUDIT_S3_REGION` | Região AWS ou `auto` no R2 |
| `TFT_VIEWER_AUDIT_S3_ACCESS_KEY_ID` | Access key de escrita do Viewer |
| `TFT_VIEWER_AUDIT_S3_SECRET_ACCESS_KEY` | Secret key de escrita do Viewer |
| `TFT_VIEWER_AUDIT_GITHUB_REPOSITORY` | Repositório privado `owner/name` |
| `TFT_VIEWER_AUDIT_GITHUB_TOKEN` | Token fine-grained para disparar `repository_dispatch` |
| `TFT_VIEWER_AUDIT_OBJECT_PREFIX` | Opcional; padrão `tft-viewer-audits` |

O token fine-grained do Viewer deve ter acesso somente ao repositório privado de auditoria e permissão **Contents: Read and write**, necessária para `repository_dispatch`. Nunca coloque esse token em arquivos versionados ou logs. O código não o imprime.

No PowerShell, defina as variáveis antes de iniciar o Viewer:

```powershell
$env:TFT_VIEWER_AUDIT_S3_BUCKET = "meu-bucket-privado"
$env:TFT_VIEWER_AUDIT_S3_ENDPOINT_URL = "https://<ACCOUNT_ID>.r2.cloudflarestorage.com"
$env:TFT_VIEWER_AUDIT_S3_REGION = "auto"
$env:TFT_VIEWER_AUDIT_S3_ACCESS_KEY_ID = "..."
$env:TFT_VIEWER_AUDIT_S3_SECRET_ACCESS_KEY = "..."
$env:TFT_VIEWER_AUDIT_GITHUB_REPOSITORY = "victoremilianosilva/ia-tft-manager-audits"
$env:TFT_VIEWER_AUDIT_GITHUB_TOKEN = "..."
python -m viewer.main
```

Instale a dependência somente no ambiente do Viewer:

```powershell
python -m pip install -r viewer/requirements.txt
```

## 3. Secrets do repositório privado

Cadastre no repositório privado de auditoria:

- `VIEWER_AUDIT_S3_BUCKET`
- `VIEWER_AUDIT_S3_ENDPOINT_URL`
- `VIEWER_AUDIT_S3_REGION`
- `VIEWER_AUDIT_S3_ACCESS_KEY_ID` (credencial somente leitura)
- `VIEWER_AUDIT_S3_SECRET_ACCESS_KEY` (credencial somente leitura)

Opcionalmente, cadastre a variável `TFT_VIEWER_AUDIT_OBJECT_PREFIX` se tiver alterado o prefixo padrão no Viewer. O valor precisa ser idêntico nos dois lados.

## 4. Como acessar a auditoria

Depois de clicar em **Publicar auditoria** no Viewer:

1. Abra o repositório privado de auditoria e entre em **Actions**.
2. Abra a execução **Viewer audit artifact publication** correspondente ao `match_id`.
3. Baixe o Artifact `viewer-audit-<match_id>`.

A integração do GitHub no ChatGPT precisa ter acesso ao repositório privado de auditoria. Com essa permissão, ela pode listar e baixar o Artifact; assim os arquivos completos chegam à auditoria sem anexos manuais no chat.

## Retenção, retries e custos

O GitHub Actions Artifact fica retido por 14 dias. O bucket privado é a cópia durável; configure nele uma regra de lifecycle e orçamento compatíveis com o volume de sessões. O upload usa multipart e retries durante a operação. Se a publicação falhar após o upload e antes do dispatch, repetir a ação reutiliza a chave baseada no SHA-256. Uma interrupção completa do processo exige repetir o upload; não há retomada de partes entre reinicializações do Viewer.

O Viewer só publica quando o usuário aciona o botão, depois que os logs foram finalizados. O upload ocorre em background e não bloqueia o engine nem altera os dados da partida.

## Falhas

- Configuração ausente: a publicação é recusada antes do upload; os logs locais permanecem intactos.
- Manifesto, parte ou hash inválido: o bundle não é enviado.
- Falha de upload: o evento GitHub não é disparado.
- Falha de `repository_dispatch`: o objeto permanece no bucket; a mensagem do Viewer informa a falha. A publicação pode ser repetida.
- Falha de download/verificação no Actions: o workflow falha e nenhum Artifact é publicado.
