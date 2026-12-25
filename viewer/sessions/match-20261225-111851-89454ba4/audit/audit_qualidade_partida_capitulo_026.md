<!-- source: audit_ouro_excedente_ppo.md; part: 3/3 -->
## Breakdown do reward econômico por decisão

| Partida | Jogador | Rodada | Seq. jogador | Estratégia | Ação | Interest | XP | Shop opportunity | Total | Evidência | PPO aplicado | Trace consistente? | Evento causal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Limitações

- O recurso acima de 50 é uma feature factual, não um saldo-alvo ou recompensa.
- Oportunidades são reconhecidas apenas quando máscaras e evidências nativas estão disponíveis; ausência de evidência não prova ausência real de oportunidade.
- Retenção alinhada a ACCUMULATE_RESOURCES e target level futuro indica intenção/plano observável, não prova de que esperar foi a melhor decisão.
- Perda de HP, queda de força e colocação após retenção são associações temporais, não prova de causalidade.
- Gastos abaixo de 50 são descritos como gastos abaixo do teto de juros, nunca como quebra de reserva obrigatória.
- Urgência usa HP crítico como evidência; win/loss streaks são contexto estratégico e não urgência automática, especialmente sob PRESERVE_LOSS_STREAK.
- Ação proposta/selecionada permanece separada da ação executada; sem execução explícita, não há classificação de investimento.
- Ações após eliminação são explicitamente excluídas das métricas econômicas e da contagem de retenção/hoarding.
- Cobertura de action_context conta matched/ambiguous/unmatched nos registros recebidos; contextos sem qualquer evento de ação precisam ser contados pelo auditor de trilha, pois não existem nesta entrada.
- Registros inválidos, sem evidência suficiente e duplicados são contabilizados separadamente; não são silenciosamente tratados como decisões válidas.
- A entrega da feature é reconstruída do semantic v9 capturado e da fórmula do encoder; isso não prova que os pesos aprenderam a usá-la.
- Recomendações do Evaluator e Controller permanecem diagnósticos e nunca são usadas como alvo.
- Retenção justificada significa alinhamento observável com ACCUMULATE_RESOURCES e target level entregue; não prova que esperar foi a ação ótima. Ausência de oportunidade confirmada permanece inconclusiva, não justificativa.
- A recompensa econômica é factual e independente do rótulo de estratégia; o relatório cruza seus valores com a postura PPO sem criar bônus por estratégia.
- A feature de target level do plano futuro é entregue no semantic state e influencia o input do strategy head; outros campos de future_projection registrados no Viewer são metadados de auditoria, não prova de entrada direta no PPO.
- Strategic coherence mede continuidade/pivô de traits do board e não equivale, por si só, a aderência econômica à estratégia PPO. O cruzamento por estratégia é diagnóstico; não é target do Evaluator nem uma nova fórmula de reward.
