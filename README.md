# IA TFT Manager

## PyTorch `torch.compile` — configuração no Windows

A GRU da política usa `torch.compile` por padrão. A compilação é lazy: o PyTorch prepara o caminho compilado na primeira chamada da GRU, quando já conhece os formatos e dispositivos dos tensores.

No Windows, o backend Inductor pode precisar do compilador C++ da Microsoft (`cl.exe`) para gerar kernels otimizados de CPU. Ter o Visual Studio Build Tools instalado não basta: o ambiente de desenvolvimento precisa estar carregado no terminal que executa o Python.

Se `cl.exe` não estiver disponível no `PATH`, o treinamento agora desativa automaticamente a compilação da GRU e continua em modo eager, sem falhar na primeira chamada. Para usar o caminho compilado, inicialize o ambiente MSVC conforme as etapas abaixo.

### 1. Instalar/verificar o compilador C++

Instale o **Visual Studio Build Tools** pelo [site oficial](https://visualstudio.microsoft.com/visual-cpp-build-tools/), caso ainda não esteja instalado.

No Visual Studio Installer, confirme a carga de trabalho **Desenvolvimento para desktop com C++** e os componentes:
- MSVC C++ x64/x86 Build Tools (v143 no VS 2022 ou a versão correspondente à instalação atual).
- Windows 10 ou Windows 11 SDK.

Não é necessário reinstalar o Visual Studio se esses componentes já estiverem presentes.

### 2. Abrir um terminal com o ambiente MSVC carregado

A opção mais simples é abrir **Developer Command Prompt** / **x64 Native Tools Command Prompt** pelo menu Iniciar do Visual Studio.

Também é possível inicializar o ambiente a partir de um CMD comum. Ajuste o caminho conforme a edição e a versão instaladas:

```cmd
call "C:\Program Files (x86)\Microsoft Visual Studio\18\BuildTools\Common7\Tools\VsDevCmd.bat" -arch=x64
```

Exemplo para uma instalação Visual Studio 2026 Build Tools na versão 18. Para Visual Studio 2022, o diretório normalmente começa em `...Microsoft Visual Studio\2022\BuildTools\...`.

**Mantenha esse mesmo terminal aberto** durante os testes e a execução do profiler. Se abrir outro terminal, carregue o ambiente novamente.

### 3. Confirmar que o compilador está acessível

No CMD já inicializado:

```cmd
where cl
cl
```

`where cl` deve mostrar o caminho do `cl.exe`, e `cl` deve imprimir a versão do compilador. Se não encontrar o comando, execute novamente o `VsDevCmd.bat` ou verifique no Visual Studio Installer se os componentes MSVC e Windows SDK estão instalados.

### 4. Validar o TorchInductor isoladamente

Ative o ambiente virtual do projeto e execute o teste abaixo no mesmo CMD:

```cmd
.venv\Scripts\activate
python -c "import torch; f=torch.compile(lambda x: x.sin() * x.cos()); x=torch.randn(512); y=f(x); print('Torch compile OK:', torch.allclose(y, x.sin() * x.cos()))"
```

O resultado esperado é:

```text
Torch compile OK: True
```

Esse teste força uma compilação real na CPU sem iniciar o treinamento. A primeira execução pode demorar enquanto o Inductor gera os kernels.

### 5. Executar o profiler com a GRU compilada

A compilação está habilitada por padrão no profiler. Não passe `--no-compile-gru` quando quiser medir a implementação compilada.

Exemplo no CMD (comando em uma única linha):

```cmd
python scripts/profile_training_pipeline.py --output-dir "artifacts\profiles\gru-cpu-compiled" --report "artifacts\profiles\gru-cpu-compiled\profile.json" --seed 20261210 --repeats 3 --updates 2 --lobbies 1 2 4 --rollout-steps 16 --batch-size 256 --ppo-epochs 4 --device cpu
```

Para executar no computador com GPU NVIDIA, use `--device cuda` (desde que a instalação do PyTorch tenha suporte CUDA e o ambiente esteja configurado corretamente).

O profiler também aceita:
- `--no-compile-gru`: desativa a compilação e usa a GRU eager, útil para comparação.
- `--gru-compile-mode default|reduce-overhead|max-autotune|max-autotune-no-cudagraphs`: seleciona o modo do compilador.

### 6. Compilação inicial, aquecimento e cache

- `torch.compile` compila sob demanda, na primeira chamada compatível da GRU. Por isso, o primeiro treinamento pode incluir o custo de compilação.
- O Inductor mantém cache de código compilado. Execuções posteriores podem reutilizá-lo, inclusive em novos processos, desde que ambiente, versão do PyTorch, dispositivo, modo e especializações de entrada sejam compatíveis.
- Cache não é garantia de que toda compilação será eliminada: novas formas de tensor ou mudanças de configuração podem gerar novas especializações.
- Para comparar desempenho sustentado, separe o custo frio (primeira compilação) do tempo após aquecimento. Não compare uma execução fria com outra aquecida como se fossem equivalentes.
- No modo compilado, o profiler não instala hooks de medição por célula GRU, pois eles podem introduzir graph breaks e distorcer o caminho compilado. Use os tempos inclusivos de `policy.evaluate_actions`, `ppo.update` e do treinamento.

### 7. Variáveis de ambiente

A configuração também pode ser controlada por variáveis de ambiente:

| Variável | Padrão | Descrição |
| --- | --- | --- |
| `TFT_GRU_COMPILE` | `1` | `0` desativa a compilação; `1` habilita. Também aceita `true/false`, `yes/no` e `on/off`. |
| `TFT_GRU_COMPILE_MODE` | `default` | Modo passado ao `nn.Module.compile()`. |
| `TFT_GRU_SEQUENCE_COMPILE` | `0` | `1` habilita a compilação lazy do replay recorrente completo usado no PPO; desligado por padrão. |
| `TFT_GRU_SEQUENCE_COMPILE_MODE` | `default` | Modo passado a `torch.compile()` para o replay recorrente completo. |

Para desativar a compilação em uma sessão CMD:

```cmd
set TFT_GRU_COMPILE=0
```

Para voltar ao padrão compilado:

```cmd
set TFT_GRU_COMPILE=1
```

O replay recorrente completo usado no treinamento PPO é controlado separadamente, pois o benchmark mediu um custo de compilação inicial alto (cerca de 154 segundos no CPU Windows testado). Ele continua em eager por padrão.

Para habilitar experimentalmente:

```cmd
set TFT_GRU_SEQUENCE_COMPILE=1
```

Para voltar ao caminho eager:

```cmd
set TFT_GRU_SEQUENCE_COMPILE=0
```

Se a compilação da sequência falhar na preparação ou na primeira execução, a policy desativa esse caminho para a instância atual e repete a chamada em eager. Essa opção não altera pesos, nomes do state dict, otimizador ou formato dos checkpoints.

A alteração vale para os processos iniciados naquele terminal. O argumento `--no-compile-gru` do profiler também desativa a compilação para aquela execução.
