# Diagnóstico da geração da auditoria

- Execução: 20261210T181241-f1cd4262
- Início: 2026-12-10T18:12:41.904936+00:00
- Atualização: 2026-12-10T18:20:46.981835+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 485.078 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-10T18:12:41.904936+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-10T18:12:41.904936+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-10T18:12:41.904936+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-mgjvce0l', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\.audit-build-tok7xibc\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-mgjvce0l'}
| 4 | 2026-12-10T18:12:45.475605+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 15, 'input_bytes': 1886832, 'duration_seconds': 0.000394}
| 5 | 2026-12-10T18:12:54.115900+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 459, 'input_file_count': 15, 'input_bytes': 1886832, 'duration_seconds': 8.458124}
| 6 | 2026-12-10T18:13:00.709036+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 906, 'input_file_count': 15, 'input_bytes': 1886832, 'duration_seconds': 14.958838}
| 7 | 2026-12-10T18:13:22.035488+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1393, 'input_file_count': 15, 'input_bytes': 1886832, 'duration_seconds': 36.163365}
| 8 | 2026-12-10T18:13:33.187893+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1854, 'input_file_count': 15, 'input_bytes': 1886832, 'duration_seconds': 47.385498}
| 9 | 2026-12-10T18:13:41.319648+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2306, 'input_file_count': 15, 'input_bytes': 1886832, 'duration_seconds': 55.823618}
| 10 | 2026-12-10T18:13:49.953838+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2758, 'input_file_count': 15, 'input_bytes': 1886832, 'duration_seconds': 64.172013}
| 11 | 2026-12-10T18:14:06.211072+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3249, 'input_file_count': 15, 'input_bytes': 1886832, 'duration_seconds': 80.4755}
| 12 | 2026-12-10T18:14:18.908231+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.027401}
| 13 | 2026-12-10T18:14:47.337986+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 633061122, 'duration_seconds': 0.000391}
| 14 | 2026-12-10T18:14:49.380505+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_direction_pivot. |

  - Detalhes: {'current_stage': 'strategic_direction_pivot', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 633061122, 'duration_seconds': 0.00037}
| 15 | 2026-12-10T18:14:49.887330+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 634292848, 'duration_seconds': 0.000382}
| 16 | 2026-12-10T18:17:06.113571+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 136.163738}
| 17 | 2026-12-10T18:17:25.466180+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 655106, 'duration_seconds': 0.000521}
| 18 | 2026-12-10T18:17:28.017096+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 2.292052}
| 19 | 2026-12-10T18:17:45.749574+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 15, 'input_bytes': 1886832, 'duration_seconds': 0.000389}
| 20 | 2026-12-10T18:18:08.088509+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 634324925, 'duration_seconds': 0.000501}
| 21 | 2026-12-10T18:18:35.016808+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 27.090633}
| 22 | 2026-12-10T18:18:36.541265+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 634324925, 'duration_seconds': 0.000566}
| 23 | 2026-12-10T18:18:37.570668+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 634292848, 'duration_seconds': 0.000685}
| 24 | 2026-12-10T18:18:38.587835+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 634292848, 'duration_seconds': 0.000406}
| 25 | 2026-12-10T18:18:40.120097+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 1.429393}
| 26 | 2026-12-10T18:19:09.053706+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 0.000426}
| 27 | 2026-12-10T18:19:12.100678+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 3.177823}
| 28 | 2026-12-10T18:19:12.623498+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 3.883727}
| 29 | 2026-12-10T18:19:13.651742+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 4.836628}
| 30 | 2026-12-10T18:19:14.677513+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 5.565594}
| 31 | 2026-12-10T18:19:16.199115+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 7.127796}
| 32 | 2026-12-10T18:19:17.719673+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 8.768874}
| 33 | 2026-12-10T18:19:18.754897+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 9.656225}
| 34 | 2026-12-10T18:19:19.264497+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 10.540018}
| 35 | 2026-12-10T18:19:19.774666+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 11.118569}
| 36 | 2026-12-10T18:19:21.310389+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 12.310769}
| 37 | 2026-12-10T18:19:21.818697+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 12.940028}
| 38 | 2026-12-10T18:19:22.847593+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 14.034569}
| 39 | 2026-12-10T18:19:24.385071+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 15.558753}
| 40 | 2026-12-10T18:19:25.415539+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 16.750204}
| 41 | 2026-12-10T18:19:46.230927+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 37.254537}
| 42 | 2026-12-10T18:20:12.127637+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 63.217008}
| 43 | 2026-12-10T18:20:17.256033+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 68.358023}
| 44 | 2026-12-10T18:20:18.795632+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 69.736115}
| 45 | 2026-12-10T18:20:19.827087+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 70.936407}
| 46 | 2026-12-10T18:20:20.856460+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 71.871522}
| 47 | 2026-12-10T18:20:21.886745+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 28, 'input_bytes': 634512463, 'duration_seconds': 73.171897}
| 48 | 2026-12-10T18:20:22.408435+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 73.396627}
| 49 | 2026-12-10T18:20:33.083671+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000557}
| 50 | 2026-12-10T18:20:46.322223+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: temporary_store_cleanup. |

  - Detalhes: {'current_stage': 'temporary_store_cleanup', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000386}
| 51 | 2026-12-10T18:20:46.843535+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.365511}
| 52 | 2026-12-10T18:20:46.875252+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 53 | 2026-12-10T18:20:46.908835+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 54 | 2026-12-10T18:20:46.914854+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 55 | 2026-12-10T18:20:46.952467+00:00 | `atomic_publish_local` | running | Substituindo o pacote local de forma atômica. |
| 56 | 2026-12-10T18:20:46.970202+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 44, 'total_bytes': 7924181, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261210-150536-87b16925\\audit'}
