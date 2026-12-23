# Diagnóstico da geração da auditoria

- Execução: 20261223T102239-cad653aa
- Início: 2026-12-23T10:22:39.635837+00:00
- Atualização: 2026-12-23T10:46:33.976001+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 1434.333 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-23T10:22:39.635837+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-23T10:22:39.651601+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-23T10:22:39.679015+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-a_0rskbs', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\.audit-build-dumwzs7_\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-a_0rskbs'}
| 4 | 2026-12-23T10:22:50.903102+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 18, 'input_bytes': 1728660, 'duration_seconds': 0.000567}
| 5 | 2026-12-23T10:23:03.135857+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 467, 'input_file_count': 18, 'input_bytes': 1728660, 'duration_seconds': 11.970233}
| 6 | 2026-12-23T10:23:20.386632+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 930, 'input_file_count': 18, 'input_bytes': 1728660, 'duration_seconds': 29.445427}
| 7 | 2026-12-23T10:23:37.626204+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1393, 'input_file_count': 18, 'input_bytes': 1728660, 'duration_seconds': 46.299303}
| 8 | 2026-12-23T10:23:52.904155+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1860, 'input_file_count': 18, 'input_bytes': 1728660, 'duration_seconds': 61.902635}
| 9 | 2026-12-23T10:24:12.187015+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2317, 'input_file_count': 18, 'input_bytes': 1728660, 'duration_seconds': 80.878766}
| 10 | 2026-12-23T10:24:40.593664+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2774, 'input_file_count': 18, 'input_bytes': 1728660, 'duration_seconds': 109.501842}
| 11 | 2026-12-23T10:25:09.023231+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3230, 'input_file_count': 18, 'input_bytes': 1728660, 'duration_seconds': 138.127723}
| 12 | 2026-12-23T10:25:24.762919+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.044779}
| 13 | 2026-12-23T10:26:21.069372+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 11, 'input_bytes': 991007075, 'duration_seconds': 0.000687}
| 14 | 2026-12-23T10:26:23.611674+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_direction_pivot. |

  - Detalhes: {'current_stage': 'strategic_direction_pivot', 'records_processed': 0, 'input_file_count': 11, 'input_bytes': 991007075, 'duration_seconds': 0.00066}
| 15 | 2026-12-23T10:26:24.120407+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 991973524, 'duration_seconds': 0.000697}
| 16 | 2026-12-23T10:31:50.647536+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 326.617385}
| 17 | 2026-12-23T10:32:50.514504+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 11, 'input_bytes': 762211, 'duration_seconds': 0.00066}
| 18 | 2026-12-23T10:33:09.749180+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 19.252421}
| 19 | 2026-12-23T10:33:30.519325+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 18, 'input_bytes': 1728660, 'duration_seconds': 0.000677}
| 20 | 2026-12-23T10:35:13.414554+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 102.480014}
| 21 | 2026-12-23T10:35:20.042324+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 992042514, 'duration_seconds': 0.000464}
| 22 | 2026-12-23T10:41:05.455737+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 345.074047}
| 23 | 2026-12-23T10:41:49.653278+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 992042514, 'duration_seconds': 0.00075}
| 24 | 2026-12-23T10:42:04.386430+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 991973524, 'duration_seconds': 0.000481}
| 25 | 2026-12-23T10:42:07.947751+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 991973524, 'duration_seconds': 0.000483}
| 26 | 2026-12-23T10:42:11.519701+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 3.352485}
| 27 | 2026-12-23T10:43:26.837873+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 0.009174}
| 28 | 2026-12-23T10:43:32.501197+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 5.666294}
| 29 | 2026-12-23T10:43:34.040789+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 7.172993}
| 30 | 2026-12-23T10:43:36.108503+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 9.158416}
| 31 | 2026-12-23T10:43:38.145635+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 11.131473}
| 32 | 2026-12-23T10:43:39.670657+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 12.603693}
| 33 | 2026-12-23T10:43:40.702103+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 13.981034}
| 34 | 2026-12-23T10:43:42.236992+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 15.277103}
| 35 | 2026-12-23T10:43:43.763331+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 17.017023}
| 36 | 2026-12-23T10:43:45.317436+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 18.213199}
| 37 | 2026-12-23T10:43:47.851935+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 21.089349}
| 38 | 2026-12-23T10:43:49.892629+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 22.992527}
| 39 | 2026-12-23T10:43:51.919101+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 24.853343}
| 40 | 2026-12-23T10:43:53.456013+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 26.677166}
| 41 | 2026-12-23T10:43:55.499946+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 28.487309}
| 42 | 2026-12-23T10:44:22.372571+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 55.583271}
| 43 | 2026-12-23T10:44:53.845083+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 86.882356}
| 44 | 2026-12-23T10:45:07.659770+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 100.688326}
| 45 | 2026-12-23T10:45:22.395320+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 115.290737}
| 46 | 2026-12-23T10:45:25.994621+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 119.33455}
| 47 | 2026-12-23T10:45:28.044185+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 120.930445}
| 48 | 2026-12-23T10:45:29.063415+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5376, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 122.240061}
| 49 | 2026-12-23T10:45:30.598251+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 31, 'input_bytes': 992193626, 'duration_seconds': 123.951087}
| 50 | 2026-12-23T10:45:31.104435+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 124.39544}
| 51 | 2026-12-23T10:45:50.405112+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000733}
| 52 | 2026-12-23T10:46:31.597519+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_persistence. |

  - Detalhes: {'current_stage': 'markdown_persistence', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000455}
| 53 | 2026-12-23T10:46:32.613257+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: temporary_store_cleanup. |

  - Detalhes: {'current_stage': 'temporary_store_cleanup', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000697}
| 54 | 2026-12-23T10:46:33.629179+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.695844}
| 55 | 2026-12-23T10:46:33.643719+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 56 | 2026-12-23T10:46:33.675207+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 57 | 2026-12-23T10:46:33.691017+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 58 | 2026-12-23T10:46:33.944057+00:00 | `atomic_publish_local` | running | Substituindo o pacote local de forma atômica. |
| 59 | 2026-12-23T10:46:33.964037+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 55, 'total_bytes': 12046024, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\audit'}
