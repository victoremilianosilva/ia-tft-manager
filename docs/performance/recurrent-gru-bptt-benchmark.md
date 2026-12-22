# Benchmark isolado da memória recorrente GRU/BPTT

O script `scripts/benchmark_recurrent_memory.py` mede o custo da recorrência sem
misturá-lo ao encoder semântico, às cabeças de ação, ao ambiente nativo ou ao
restante do PPO.

Ele usa o mesmo primitivo (`torch.nn.GRUCell`) e, por padrão, o mesmo hidden
size da `TFTPolicy` (512). Cada caso mede separadamente:

- **inference_forward**: recorrência sem autograd;
- **training_forward**: forward com grafo de autograd;
- **bptt_backward**: backward da loss calculada no último estado, obrigando o
  gradiente a atravessar toda a sequência;
- **forward_plus_backward**: soma das duas fases de treinamento;
- **agent_steps_per_second** e pico de memória CUDA, quando aplicável.

O benchmark também verifica que o gradiente chega ao primeiro passo da
sequência e é finito. Isso evita publicar um resultado de backward que não
esteja realmente exercitando BPTT.

## Execução

Na raiz do repositório, com o mesmo ambiente Python/PyTorch usado no treino:

```powershell
python scripts/benchmark_recurrent_memory.py --device cpu --sequence-lengths 8,16,32,64 --batch-sizes 8,16,32 --warmup 5 --repetitions 30 --output artifacts/performance/recurrent-memory/gru-bptt-cpu.json
```

Para CUDA, se disponível:

```powershell
python scripts/benchmark_recurrent_memory.py --device cuda --sequence-lengths 8,16,32,64 --batch-sizes 8,16,32 --warmup 5 --repetitions 30 --output artifacts/performance/recurrent-memory/gru-bptt-cuda.json
```

O batch representa streams de jogadores, não lobbies. Com oito jogadores por
lobby, 8/16/32 streams correspondem a 1/2/4 lobbies. Os comprimentos são
independentes do tamanho do rollout para permitir observar a curva de custo.

## Como interpretar

1. Compare primeiro casos no mesmo dispositivo, hidden size e batch.
2. Observe a razão de custo entre comprimentos 8, 16, 32 e 64; não conclua
   linearidade a partir de uma única medição.
3. Compare inference forward com training forward para estimar o custo de
   construir o grafo.
4. Compare training forward com BPTT backward para localizar o peso relativo
   do backward temporal.
5. Não use este microbenchmark isoladamente para declarar ganho no treinamento:
   ele não inclui encoder, cabeças, máscaras, construção de minibatches,
   clipping, optimizer nem chamadas do ambiente.

## Validação integrada obrigatória

Para medir o efeito real no PPO, execute também
`scripts/profile_training_pipeline.py` com configuração, seed, máquina,
checkpoint e número de atualizações idênticos entre revisões. O relatório agora
separa:

- `recurrent_profile.gru_cell_forward_autograd`: forward recorrente com
  autograd habilitado (caminho usado no replay/otimização);
- `recurrent_profile.gru_cell_forward_no_grad`: forward sem autograd;
- `recurrent_profile.gru_cell_backward`: tempo local do backward de cada
  GRUCell, medido entre a chegada do gradiente de saída e a conclusão dos
  gradientes das entradas diferenciáveis;
- `recurrent_profile.backward_share_pct`: participação do backward no total
  medido de forward autograd + backward da GRUCell.

A métrica histórica `timings.policy.gru_cell` continua disponível como soma
dos forwards, para não quebrar comparações anteriores. Cruze o perfil recorrente
com `policy.evaluate_actions`, `policy.encode`, `ppo.compute_loss` e
`ppo.update_total`. Os tempos de GRUCell são inclusivos por nó e não devem ser
somados novamente aos tempos dos métodos-pai.

O backward por nó não representa todo o backward do PPO: encoder, cabeças,
clipping e optimizer permanecem fora dessa métrica. Os hooks também adicionam
overhead; compare somente execuções feitas com a mesma instrumentação,
configuração, seed e máquina.

Este benchmark é diagnóstico, não altera a arquitetura nem recomenda reduzir
hidden size, truncar BPTT ou mudar a semântica da memória. Qualquer otimização
posterior deve preservar a ordem temporal, os resets por jogador e a
equivalência numérica/funcional da policy.
