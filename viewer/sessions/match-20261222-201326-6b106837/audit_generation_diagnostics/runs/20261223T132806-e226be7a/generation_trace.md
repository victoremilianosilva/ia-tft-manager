# Diagnóstico da geração da auditoria

- Execução: 20261223T132806-e226be7a
- Início: 2026-12-23T13:28:06.580651+00:00
- Atualização: 2026-12-23T13:45:56.645020+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 1070.066 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-23T13:28:06.580651+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-23T13:28:06.596628+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-23T13:28:06.628188+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-o1uch8rm', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\.audit-build-xnnow416\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-o1uch8rm'}
| 4 | 2026-12-23T13:28:16.837294+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 18, 'input_bytes': 1733379, 'duration_seconds': 0.000496}
| 5 | 2026-12-23T13:28:25.981167+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 467, 'input_file_count': 18, 'input_bytes': 1733379, 'duration_seconds': 9.381572}
| 6 | 2026-12-23T13:28:39.731190+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 930, 'input_file_count': 18, 'input_bytes': 1733379, 'duration_seconds': 23.089194}
| 7 | 2026-12-23T13:28:51.421913+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1393, 'input_file_count': 18, 'input_bytes': 1733379, 'duration_seconds': 34.743791}
| 8 | 2026-12-23T13:29:02.106874+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1860, 'input_file_count': 18, 'input_bytes': 1733379, 'duration_seconds': 45.107335}
| 9 | 2026-12-23T13:29:14.344790+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2317, 'input_file_count': 18, 'input_bytes': 1733379, 'duration_seconds': 57.425042}
| 10 | 2026-12-23T13:29:32.137542+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2774, 'input_file_count': 18, 'input_bytes': 1733379, 'duration_seconds': 75.338765}
| 11 | 2026-12-23T13:29:50.420427+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3230, 'input_file_count': 18, 'input_bytes': 1733379, 'duration_seconds': 93.667459}
| 12 | 2026-12-23T13:30:01.626968+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.053249}
| 13 | 2026-12-23T13:30:41.280924+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 11, 'input_bytes': 991011794, 'duration_seconds': 0.000579}
| 14 | 2026-12-23T13:30:42.803402+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 991978243, 'duration_seconds': 0.000543}
| 15 | 2026-12-23T13:34:32.924882+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 229.946034}
| 16 | 2026-12-23T13:35:18.316779+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 11, 'input_bytes': 766930, 'duration_seconds': 0.000491}
| 17 | 2026-12-23T13:35:38.132934+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 20.149626}
| 18 | 2026-12-23T13:35:55.412261+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 18, 'input_bytes': 1733379, 'duration_seconds': 0.000503}
| 19 | 2026-12-23T13:37:04.583294+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 69.057675}
| 20 | 2026-12-23T13:37:10.712433+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 992055074, 'duration_seconds': 0.000595}
| 21 | 2026-12-23T13:41:05.269403+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 234.567024}
| 22 | 2026-12-23T13:41:47.898873+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 992055074, 'duration_seconds': 0.000593}
| 23 | 2026-12-23T13:42:03.645918+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 991978243, 'duration_seconds': 0.000471}
| 24 | 2026-12-23T13:42:07.213354+00:00 | `audit_subprocess` | progress | Etapa concluída: economic_controller_decisions. |

  - Detalhes: {'completed_stage_count': 10, 'last_stage': 'economic_controller_decisions', 'duration_seconds': 3.795875}
| 25 | 2026-12-23T13:42:07.721680+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 991978243, 'duration_seconds': 0.000481}
| 26 | 2026-12-23T13:42:11.272520+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 3.571757}
| 27 | 2026-12-23T13:43:14.188880+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 0.000557}
| 28 | 2026-12-23T13:43:15.726894+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 1.661081}
| 29 | 2026-12-23T13:43:16.758168+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 2.470579}
| 30 | 2026-12-23T13:43:17.787424+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 3.807435}
| 31 | 2026-12-23T13:43:19.330236+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 5.045621}
| 32 | 2026-12-23T13:43:20.357757+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 6.335775}
| 33 | 2026-12-23T13:43:21.375942+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 7.38465}
| 34 | 2026-12-23T13:43:22.390580+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 8.375428}
| 35 | 2026-12-23T13:43:23.926277+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 9.715774}
| 36 | 2026-12-23T13:43:24.450834+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 10.62132}
| 37 | 2026-12-23T13:43:25.988830+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 12.164859}
| 38 | 2026-12-23T13:43:27.523916+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 13.657683}
| 39 | 2026-12-23T13:43:29.069111+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 15.117439}
| 40 | 2026-12-23T13:43:30.592265+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 16.717122}
| 41 | 2026-12-23T13:43:32.117124+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 17.845673}
| 42 | 2026-12-23T13:43:58.049819+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 43.768514}
| 43 | 2026-12-23T13:44:24.448144+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 70.502852}
| 44 | 2026-12-23T13:44:37.195785+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 83.260645}
| 45 | 2026-12-23T13:44:50.489362+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 96.376149}
| 46 | 2026-12-23T13:44:54.058698+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 100.157456}
| 47 | 2026-12-23T13:44:55.589545+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 101.614123}
| 48 | 2026-12-23T13:44:57.109447+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5376, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 102.876211}
| 49 | 2026-12-23T13:44:58.140466+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 31, 'input_bytes': 992198345, 'duration_seconds': 104.260836}
| 50 | 2026-12-23T13:44:58.662761+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 104.662407}
| 51 | 2026-12-23T13:45:16.419313+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.00072}
| 52 | 2026-12-23T13:45:54.449112+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_persistence. |

  - Detalhes: {'current_stage': 'markdown_persistence', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000584}
| 53 | 2026-12-23T13:45:54.970468+00:00 | `audit_subprocess` | progress | Etapa concluída: markdown_persistence. |

  - Detalhes: {'completed_stage_count': 14, 'last_stage': 'markdown_persistence', 'duration_seconds': 0.733408}
| 54 | 2026-12-23T13:45:55.489989+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: temporary_store_cleanup. |

  - Detalhes: {'current_stage': 'temporary_store_cleanup', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000743}
| 55 | 2026-12-23T13:45:56.011487+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.829258}
| 56 | 2026-12-23T13:45:56.358033+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 57 | 2026-12-23T13:45:56.391576+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 58 | 2026-12-23T13:45:56.409779+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 59 | 2026-12-23T13:45:56.613375+00:00 | `atomic_publish_local` | running | Substituindo o pacote local de forma atômica. |
| 60 | 2026-12-23T13:45:56.645020+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 55, 'total_bytes': 12290375, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261222-201326-6b106837\\audit'}
