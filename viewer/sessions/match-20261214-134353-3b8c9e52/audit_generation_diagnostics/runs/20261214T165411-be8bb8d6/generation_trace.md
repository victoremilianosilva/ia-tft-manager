# Diagnóstico da geração da auditoria

- Execução: 20261214T165411-be8bb8d6
- Início: 2026-12-14T16:54:11.244056+00:00
- Atualização: 2026-12-14T17:05:44.004789+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 692.756 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-14T16:54:11.244056+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-14T16:54:11.252356+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-14T16:54:11.252356+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-fcq6kyq1', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\.audit-build-xsqjvy9y\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-fcq6kyq1'}
| 4 | 2026-12-14T16:54:25.490702+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 15, 'input_bytes': 1676322, 'duration_seconds': 0.000406}
| 5 | 2026-12-14T16:54:38.213252+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 489, 'input_file_count': 15, 'input_bytes': 1676322, 'duration_seconds': 12.755002}
| 6 | 2026-12-14T16:54:44.333914+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 943, 'input_file_count': 15, 'input_bytes': 1676322, 'duration_seconds': 18.631759}
| 7 | 2026-12-14T16:55:01.627591+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1431, 'input_file_count': 15, 'input_bytes': 1676322, 'duration_seconds': 35.820706}
| 8 | 2026-12-14T16:55:19.412961+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1920, 'input_file_count': 15, 'input_bytes': 1676322, 'duration_seconds': 54.057308}
| 9 | 2026-12-14T16:55:29.588705+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2372, 'input_file_count': 15, 'input_bytes': 1676322, 'duration_seconds': 63.788884}
| 10 | 2026-12-14T16:55:35.187582+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2823, 'input_file_count': 15, 'input_bytes': 1676322, 'duration_seconds': 69.768326}
| 11 | 2026-12-14T16:55:46.374713+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3277, 'input_file_count': 15, 'input_bytes': 1676322, 'duration_seconds': 81.058266}
| 12 | 2026-12-14T16:55:54.000784+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.042575}
| 13 | 2026-12-14T16:56:16.903770+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 911043013, 'duration_seconds': 0.000394}
| 14 | 2026-12-14T16:56:18.438688+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_direction_pivot. |

  - Detalhes: {'current_stage': 'strategic_direction_pivot', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 911043013, 'duration_seconds': 0.000359}
| 15 | 2026-12-14T16:56:18.946972+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 912053282, 'duration_seconds': 0.0004}
| 16 | 2026-12-14T16:58:38.171436+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 139.153112}
| 17 | 2026-12-14T16:58:58.515592+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 666053, 'duration_seconds': 0.000488}
| 18 | 2026-12-14T16:59:13.773516+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 15.308538}
| 19 | 2026-12-14T16:59:29.543787+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 15, 'input_bytes': 1676322, 'duration_seconds': 0.000508}
| 20 | 2026-12-14T17:00:12.691110+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 42.978517}
| 21 | 2026-12-14T17:00:13.212270+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 912112253, 'duration_seconds': 0.000647}
| 22 | 2026-12-14T17:01:56.837228+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 103.808054}
| 23 | 2026-12-14T17:02:26.327209+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 912112253, 'duration_seconds': 0.000494}
| 24 | 2026-12-14T17:02:35.994078+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 912053282, 'duration_seconds': 0.000543}
| 25 | 2026-12-14T17:02:38.038893+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 912053282, 'duration_seconds': 0.000398}
| 26 | 2026-12-14T17:02:39.573843+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 1.272099}
| 27 | 2026-12-14T17:03:06.464233+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 0.000485}
| 28 | 2026-12-14T17:03:11.529617+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 5.379063}
| 29 | 2026-12-14T17:03:13.066458+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 6.559534}
| 30 | 2026-12-14T17:03:14.094916+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 7.674559}
| 31 | 2026-12-14T17:03:14.616896+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 8.478396}
| 32 | 2026-12-14T17:03:16.657673+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 10.133439}
| 33 | 2026-12-14T17:03:18.192927+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 11.809658}
| 34 | 2026-12-14T17:03:19.728954+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 13.481489}
| 35 | 2026-12-14T17:03:21.262688+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 15.051165}
| 36 | 2026-12-14T17:03:22.291978+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 16.039167}
| 37 | 2026-12-14T17:03:23.324292+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 16.935466}
| 38 | 2026-12-14T17:03:23.847458+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 17.30162}
| 39 | 2026-12-14T17:03:24.885953+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 18.505158}
| 40 | 2026-12-14T17:03:25.917981+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 19.413826}
| 41 | 2026-12-14T17:03:26.948390+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 20.393522}
| 42 | 2026-12-14T17:03:49.803912+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 43.420947}
| 43 | 2026-12-14T17:04:24.178123+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 77.851378}
| 44 | 2026-12-14T17:04:34.855592+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 88.668052}
| 45 | 2026-12-14T17:04:47.580916+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 101.201021}
| 46 | 2026-12-14T17:04:58.772700+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 112.541384}
| 47 | 2026-12-14T17:04:59.789050+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 113.50871}
| 48 | 2026-12-14T17:05:01.830285+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5376, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 115.361098}
| 49 | 2026-12-14T17:05:03.364678+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 116.781515}
| 50 | 2026-12-14T17:05:04.393536+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 6400, 'input_file_count': 28, 'input_bytes': 912272897, 'duration_seconds': 118.276863}
| 51 | 2026-12-14T17:05:04.916804+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 118.492031}
| 52 | 2026-12-14T17:05:15.081420+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000849}
| 53 | 2026-12-14T17:05:42.514734+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_persistence. |

  - Detalhes: {'current_stage': 'markdown_persistence', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000509}
| 54 | 2026-12-14T17:05:43.038889+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.434656}
| 55 | 2026-12-14T17:05:43.356460+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 56 | 2026-12-14T17:05:43.372455+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 57 | 2026-12-14T17:05:43.388284+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 58 | 2026-12-14T17:05:43.975660+00:00 | `atomic_publish_local` | running | Substituindo o pacote local de forma atômica. |
| 59 | 2026-12-14T17:05:43.991561+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 48, 'total_bytes': 11350876, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261214-134353-3b8c9e52\\audit'}
