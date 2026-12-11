# Diagnóstico da geração da auditoria

- Execução: 20261211T104144-3a6e8c10
- Início: 2026-12-11T10:41:44.268142+00:00
- Atualização: 2026-12-11T10:54:42.035286+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 777.767 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-11T10:41:44.268142+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-11T10:41:44.276666+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-11T10:41:44.288341+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-xbi2w5h9', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\.audit-build-p_ba46wj\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-xbi2w5h9'}
| 4 | 2026-12-11T10:41:53.477523+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 15, 'input_bytes': 1597163, 'duration_seconds': 0.001478}
| 5 | 2026-12-11T10:42:04.161793+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 422, 'input_file_count': 15, 'input_bytes': 1597163, 'duration_seconds': 11.046641}
| 6 | 2026-12-11T10:42:13.291287+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 838, 'input_file_count': 15, 'input_bytes': 1597163, 'duration_seconds': 20.12588}
| 7 | 2026-12-11T10:42:36.093958+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1283, 'input_file_count': 15, 'input_bytes': 1597163, 'duration_seconds': 42.986027}
| 8 | 2026-12-11T10:42:56.907435+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1697, 'input_file_count': 15, 'input_bytes': 1597163, 'duration_seconds': 63.808113}
| 9 | 2026-12-11T10:43:08.090234+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2115, 'input_file_count': 15, 'input_bytes': 1597163, 'duration_seconds': 74.871555}
| 10 | 2026-12-11T10:43:19.791211+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2535, 'input_file_count': 15, 'input_bytes': 1597163, 'duration_seconds': 86.374892}
| 11 | 2026-12-11T10:43:31.495612+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2958, 'input_file_count': 15, 'input_bytes': 1597163, 'duration_seconds': 98.21688}
| 12 | 2026-12-11T10:43:47.842885+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.060662}
| 13 | 2026-12-11T10:44:17.830581+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 684610974, 'duration_seconds': 0.000774}
| 14 | 2026-12-11T10:44:19.877196+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 685547243, 'duration_seconds': 0.000698}
| 15 | 2026-12-11T10:47:04.120018+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 163.960982}
| 16 | 2026-12-11T10:47:24.458340+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 660894, 'duration_seconds': 0.000715}
| 17 | 2026-12-11T10:47:47.322850+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 22.957023}
| 18 | 2026-12-11T10:48:06.644491+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 15, 'input_bytes': 1597163, 'duration_seconds': 0.001116}
| 19 | 2026-12-11T10:49:04.582571+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 57.662206}
| 20 | 2026-12-11T10:49:05.613672+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 685586949, 'duration_seconds': 0.000737}
| 21 | 2026-12-11T10:50:44.132581+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 98.626727}
| 22 | 2026-12-11T10:50:51.798933+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 685586949, 'duration_seconds': 0.000791}
| 23 | 2026-12-11T10:51:01.470592+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 685547243, 'duration_seconds': 0.000767}
| 24 | 2026-12-11T10:51:04.039860+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 685547243, 'duration_seconds': 0.000866}
| 25 | 2026-12-11T10:51:06.087351+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 1.933337}
| 26 | 2026-12-11T10:51:37.140539+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 0.00114}
| 27 | 2026-12-11T10:51:50.873184+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 13.732525}
| 28 | 2026-12-11T10:51:51.428146+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 14.685171}
| 29 | 2026-12-11T10:51:52.458003+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 15.57158}
| 30 | 2026-12-11T10:51:53.488548+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 16.777845}
| 31 | 2026-12-11T10:51:55.539815+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 18.763335}
| 32 | 2026-12-11T10:51:57.080174+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 20.260152}
| 33 | 2026-12-11T10:51:58.617197+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 21.778243}
| 34 | 2026-12-11T10:51:59.645820+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 22.819177}
| 35 | 2026-12-11T10:52:00.675108+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 23.878183}
| 36 | 2026-12-11T10:52:01.708461+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 24.88423}
| 37 | 2026-12-11T10:52:03.248397+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 26.197953}
| 38 | 2026-12-11T10:52:04.294494+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 27.544519}
| 39 | 2026-12-11T10:52:05.835716+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 29.046627}
| 40 | 2026-12-11T10:52:45.956943+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 68.931745}
| 41 | 2026-12-11T10:53:22.077744+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 105.078263}
| 42 | 2026-12-11T10:53:38.390614+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 121.538349}
| 43 | 2026-12-11T10:53:51.151705+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 133.89149}
| 44 | 2026-12-11T10:53:53.742483+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 136.905844}
| 45 | 2026-12-11T10:53:56.298674+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 139.56572}
| 46 | 2026-12-11T10:53:57.837938+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 28, 'input_bytes': 685766858, 'duration_seconds': 141.087514}
| 47 | 2026-12-11T10:53:58.873534+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 142.135861}
| 48 | 2026-12-11T10:54:12.106311+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000726}
| 49 | 2026-12-11T10:54:40.094956+00:00 | `audit_subprocess` | progress | Etapa concluída: execution_status_publication. |

  - Detalhes: {'completed_stage_count': 15, 'last_stage': 'execution_status_publication', 'duration_seconds': 0.028709}
| 50 | 2026-12-11T10:54:40.617011+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: temporary_store_cleanup. |

  - Detalhes: {'current_stage': 'temporary_store_cleanup', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000886}
| 51 | 2026-12-11T10:54:41.086515+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.557058}
| 52 | 2026-12-11T10:54:41.125031+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 53 | 2026-12-11T10:54:41.188214+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 54 | 2026-12-11T10:54:41.220041+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 55 | 2026-12-11T10:54:41.964841+00:00 | `atomic_publish_local` | running | Substituindo o pacote local de forma atômica. |
| 56 | 2026-12-11T10:54:42.012584+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 44, 'total_bytes': 8278181, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-073106-2646580a\\audit'}
