# Diagnóstico da geração da auditoria

- Execução: 20261206T011212-04434493
- Início: 2026-12-06T01:12:12.740844+00:00
- Atualização: 2026-12-06T01:41:55.304332+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 1782.563 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-06T01:12:12.740858+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-06T01:12:12.742466+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-06T01:12:12.745882+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\venv\\Scripts\\python.exe', 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a', '--out-dir', 'C:\\Users\\Victor\\AppData\\Local\\Temp\\tft-viewer-audit-data-c936644q', '--markdown-dir', 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\.audit-build-22gtf5x0\\audit'], 'working_directory': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager', 'internal_output': 'C:\\Users\\Victor\\AppData\\Local\\Temp\\tft-viewer-audit-data-c936644q'}
| 4 | 2026-12-06T01:12:13.287118+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 66, 'input_bytes': 162709665, 'duration_seconds': 0.000279}
| 5 | 2026-12-06T01:12:32.188604+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 512, 'input_file_count': 66, 'input_bytes': 162709665, 'duration_seconds': 18.803593}
| 6 | 2026-12-06T01:12:59.687065+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1011, 'input_file_count': 66, 'input_bytes': 162709665, 'duration_seconds': 46.493717}
| 7 | 2026-12-06T01:13:46.117797+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1529, 'input_file_count': 66, 'input_bytes': 162709665, 'duration_seconds': 92.903457}
| 8 | 2026-12-06T01:14:45.187783+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2038, 'input_file_count': 66, 'input_bytes': 162709665, 'duration_seconds': 152.117177}
| 9 | 2026-12-06T01:15:56.717625+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2542, 'input_file_count': 66, 'input_bytes': 162709665, 'duration_seconds': 223.548478}
| 10 | 2026-12-06T01:17:30.743469+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3043, 'input_file_count': 66, 'input_bytes': 162709665, 'duration_seconds': 317.607305}
| 11 | 2026-12-06T01:19:34.026378+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3561, 'input_file_count': 66, 'input_bytes': 162709665, 'duration_seconds': 440.633806}
| 12 | 2026-12-06T01:21:52.615204+00:00 | `audit_subprocess` | progress | Etapa concluída: player_logs. |

  - Detalhes: {'completed_stage_count': 1, 'last_stage': 'player_logs', 'duration_seconds': 579.257327}
| 13 | 2026-12-06T01:23:58.232712+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.015967}
| 14 | 2026-12-06T01:24:11.442998+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 40, 'input_bytes': 64508256, 'duration_seconds': 0.000206}
| 15 | 2026-12-06T01:24:12.458003+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_direction_pivot. |

  - Detalhes: {'current_stage': 'strategic_direction_pivot', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 2192721, 'duration_seconds': 0.000197}
| 16 | 2026-12-06T01:24:13.487383+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_direction_pivot. |

  - Detalhes: {'completed_stage_count': 4, 'last_stage': 'strategic_direction_pivot', 'duration_seconds': 1.053255}
| 17 | 2026-12-06T01:24:14.001146+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 267, 'input_bytes': 517666614, 'duration_seconds': 0.000228}
| 18 | 2026-12-06T01:26:27.344291+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 133.46938}
| 19 | 2026-12-06T01:28:30.251324+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 174, 'input_bytes': 291482841, 'duration_seconds': 0.00026}
| 20 | 2026-12-06T01:28:35.828460+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 233, 'input_bytes': 453619840, 'duration_seconds': 0.000278}
| 21 | 2026-12-06T01:29:02.255664+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 266, 'input_bytes': 517555430, 'duration_seconds': 0.000347}
| 22 | 2026-12-06T01:31:08.140919+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 125.539034}
| 23 | 2026-12-06T01:31:09.167502+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 266, 'input_bytes': 517555430, 'duration_seconds': 0.000357}
| 24 | 2026-12-06T01:31:11.717087+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 266, 'input_bytes': 517555430, 'duration_seconds': 0.00038}
| 25 | 2026-12-06T01:31:13.751932+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 266, 'input_bytes': 517555430, 'duration_seconds': 0.000279}
| 26 | 2026-12-06T01:31:19.345730+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 5.711808}
| 27 | 2026-12-06T01:31:29.995367+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 278, 'input_bytes': 519466120, 'duration_seconds': 0.00035}
| 28 | 2026-12-06T01:32:13.130933+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 42.955454}
| 29 | 2026-12-06T01:32:21.813058+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000301}
| 30 | 2026-12-06T01:32:31.483195+00:00 | `audit_subprocess` | progress | Etapa concluída: markdown_consolidation. |

  - Detalhes: {'completed_stage_count': 13, 'last_stage': 'markdown_consolidation', 'duration_seconds': 10.05382}
| 31 | 2026-12-06T01:41:55.102266+00:00 | `validate_subprocess` | running | Validando código de saída, relatório, status e telemetria. |

  - Detalhes: {'returncode': 0, 'report_exists': True, 'status_exists': True, 'telemetry_exists': True, 'report_json_valid': True}
| 32 | 2026-12-06T01:41:55.277959+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 33 | 2026-12-06T01:41:55.282146+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 34 | 2026-12-06T01:41:55.295029+00:00 | `atomic_publish_local` | running | Substituindo o pacote local de forma atômica. |
| 35 | 2026-12-06T01:41:55.301078+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 31, 'total_bytes': 3443485, 'audit_dir': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261205-160931-093b9d5a\\audit'}
