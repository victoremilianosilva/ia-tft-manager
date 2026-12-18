# Diagnóstico da geração da auditoria

- Execução: 20261218T180419-9de597e7
- Início: 2026-12-18T18:04:19.695185+00:00
- Atualização: 2026-12-18T18:20:35.973163+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 976.286 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-18T18:04:19.695185+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-18T18:04:19.708639+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-18T18:04:19.758547+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-md08ocec', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\.audit-build-drbx8ttf\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-md08ocec'}
| 4 | 2026-12-18T18:04:42.615936+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 1794645, 'duration_seconds': 0.000714}
| 5 | 2026-12-18T18:04:59.869643+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 454, 'input_file_count': 16, 'input_bytes': 1794645, 'duration_seconds': 17.109413}
| 6 | 2026-12-18T18:05:26.719211+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 914, 'input_file_count': 16, 'input_bytes': 1794645, 'duration_seconds': 44.420171}
| 7 | 2026-12-18T18:05:46.480732+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1376, 'input_file_count': 16, 'input_bytes': 1794645, 'duration_seconds': 63.736229}
| 8 | 2026-12-18T18:06:00.156694+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1832, 'input_file_count': 16, 'input_bytes': 1794645, 'duration_seconds': 77.689025}
| 9 | 2026-12-18T18:06:11.326603+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2270, 'input_file_count': 16, 'input_bytes': 1794645, 'duration_seconds': 89.006137}
| 10 | 2026-12-18T18:06:34.684699+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2740, 'input_file_count': 16, 'input_bytes': 1794645, 'duration_seconds': 112.200713}
| 11 | 2026-12-18T18:06:45.853512+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3178, 'input_file_count': 16, 'input_bytes': 1794645, 'duration_seconds': 123.50232}
| 12 | 2026-12-18T18:07:09.728389+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.022048}
| 13 | 2026-12-18T18:07:44.258680+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 9, 'input_bytes': 1084839325, 'duration_seconds': 0.000404}
| 14 | 2026-12-18T18:07:46.292954+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 1085928021, 'duration_seconds': 0.00039}
| 15 | 2026-12-18T18:11:07.422514+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 200.715588}
| 16 | 2026-12-18T18:11:40.501293+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 9, 'input_bytes': 705949, 'duration_seconds': 0.000434}
| 17 | 2026-12-18T18:12:00.253237+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 19.656899}
| 18 | 2026-12-18T18:12:21.082719+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 1794645, 'duration_seconds': 0.000527}
| 19 | 2026-12-18T18:13:27.743861+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 66.682203}
| 20 | 2026-12-18T18:13:33.862685+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 18, 'input_bytes': 1085986992, 'duration_seconds': 0.000389}
| 21 | 2026-12-18T18:15:57.903359+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 143.985359}
| 22 | 2026-12-18T18:16:33.526915+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 18, 'input_bytes': 1085986992, 'duration_seconds': 0.000557}
| 23 | 2026-12-18T18:16:45.747245+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 1085928021, 'duration_seconds': 0.000467}
| 24 | 2026-12-18T18:16:50.344180+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 1085928021, 'duration_seconds': 0.000405}
| 25 | 2026-12-18T18:16:53.419309+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 2.951278}
| 26 | 2026-12-18T18:17:40.272498+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 0.000598}
| 27 | 2026-12-18T18:17:46.879102+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 6.702343}
| 28 | 2026-12-18T18:17:47.905992+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 7.667632}
| 29 | 2026-12-18T18:17:49.454681+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 9.081882}
| 30 | 2026-12-18T18:17:50.981842+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 10.549205}
| 31 | 2026-12-18T18:17:53.027239+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 12.566361}
| 32 | 2026-12-18T18:17:54.067673+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 13.639712}
| 33 | 2026-12-18T18:17:55.086912+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 14.568805}
| 34 | 2026-12-18T18:17:56.104379+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 15.987482}
| 35 | 2026-12-18T18:17:56.614791+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 16.597183}
| 36 | 2026-12-18T18:17:58.148190+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 17.997932}
| 37 | 2026-12-18T18:17:59.674432+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 19.536704}
| 38 | 2026-12-18T18:18:00.693276+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 20.588933}
| 39 | 2026-12-18T18:18:01.722563+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 21.705184}
| 40 | 2026-12-18T18:18:03.258459+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 23.037037}
| 41 | 2026-12-18T18:18:38.441208+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 58.089214}
| 42 | 2026-12-18T18:19:07.464609+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 86.97177}
| 43 | 2026-12-18T18:19:20.234011+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 100.015898}
| 44 | 2026-12-18T18:19:35.513850+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 115.356127}
| 45 | 2026-12-18T18:19:42.166102+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 122.01289}
| 46 | 2026-12-18T18:19:43.690829+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 123.298955}
| 47 | 2026-12-18T18:19:45.227978+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5376, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 124.747706}
| 48 | 2026-12-18T18:19:46.294444+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 125.973036}
| 49 | 2026-12-18T18:19:47.325442+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 6144, 'input_file_count': 29, 'input_bytes': 1086149848, 'duration_seconds': 127.28871}
| 50 | 2026-12-18T18:19:47.837194+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 127.591686}
| 51 | 2026-12-18T18:20:01.549642+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000439}
| 52 | 2026-12-18T18:20:34.640545+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: temporary_store_cleanup. |

  - Detalhes: {'current_stage': 'temporary_store_cleanup', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000753}
| 53 | 2026-12-18T18:20:35.163922+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.429786}
| 54 | 2026-12-18T18:20:35.398435+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 55 | 2026-12-18T18:20:35.418159+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 56 | 2026-12-18T18:20:35.434246+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 57 | 2026-12-18T18:20:35.945429+00:00 | `atomic_publish_local` | running | Substituindo o pacote local de forma atômica. |
| 58 | 2026-12-18T18:20:35.957489+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 51, 'total_bytes': 12582962, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261218-145519-c1e7d2f7\\audit'}
