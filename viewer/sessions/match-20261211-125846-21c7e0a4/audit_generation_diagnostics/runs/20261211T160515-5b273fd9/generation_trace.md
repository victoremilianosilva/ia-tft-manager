# Diagnóstico da geração da auditoria

- Execução: 20261211T160515-5b273fd9
- Início: 2026-12-11T16:05:15.356620+00:00
- Atualização: 2026-12-11T16:16:18.112759+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 662.752 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-11T16:05:15.356620+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-11T16:05:15.356620+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-11T16:05:15.372283+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-ecocz3ah', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\.audit-build-46850xr3\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-ecocz3ah'}
| 4 | 2026-12-11T16:05:19.940760+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 15, 'input_bytes': 1517725, 'duration_seconds': 0.000397}
| 5 | 2026-12-11T16:05:27.548060+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 405, 'input_file_count': 15, 'input_bytes': 1517725, 'duration_seconds': 7.317911}
| 6 | 2026-12-11T16:05:40.731881+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 830, 'input_file_count': 15, 'input_bytes': 1517725, 'duration_seconds': 20.595286}
| 7 | 2026-12-11T16:05:49.363925+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1235, 'input_file_count': 15, 'input_bytes': 1517725, 'duration_seconds': 29.301222}
| 8 | 2026-12-11T16:06:00.009241+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1654, 'input_file_count': 15, 'input_bytes': 1517725, 'duration_seconds': 39.837279}
| 9 | 2026-12-11T16:06:07.119802+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2050, 'input_file_count': 15, 'input_bytes': 1517725, 'duration_seconds': 47.176925}
| 10 | 2026-12-11T16:06:22.845260+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2476, 'input_file_count': 15, 'input_bytes': 1517725, 'duration_seconds': 62.769952}
| 11 | 2026-12-11T16:06:37.073802+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2904, 'input_file_count': 15, 'input_bytes': 1517725, 'duration_seconds': 76.904138}
| 12 | 2026-12-11T16:06:48.276427+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.017913}
| 13 | 2026-12-11T16:07:12.157671+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 882820510, 'duration_seconds': 0.000386}
| 14 | 2026-12-11T16:07:14.187900+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 883677341, 'duration_seconds': 0.000387}
| 15 | 2026-12-11T16:09:44.238173+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 149.941669}
| 16 | 2026-12-11T16:10:09.616511+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 8, 'input_bytes': 660894, 'duration_seconds': 0.000475}
| 17 | 2026-12-11T16:10:29.384062+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 19.83169}
| 18 | 2026-12-11T16:10:43.581135+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 15, 'input_bytes': 1517725, 'duration_seconds': 0.000433}
| 19 | 2026-12-11T16:11:37.380581+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 53.883255}
| 20 | 2026-12-11T16:11:37.894906+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 883717047, 'duration_seconds': 0.000483}
| 21 | 2026-12-11T16:13:03.791531+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 85.441295}
| 22 | 2026-12-11T16:13:10.896164+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 17, 'input_bytes': 883717047, 'duration_seconds': 0.000501}
| 23 | 2026-12-11T16:13:20.542712+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 883677341, 'duration_seconds': 0.000439}
| 24 | 2026-12-11T16:13:22.584685+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 16, 'input_bytes': 883677341, 'duration_seconds': 0.000423}
| 25 | 2026-12-11T16:13:24.123216+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 1.350305}
| 26 | 2026-12-11T16:13:55.575239+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 0.000709}
| 27 | 2026-12-11T16:14:00.644309+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 4.986763}
| 28 | 2026-12-11T16:14:01.658364+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 5.758957}
| 29 | 2026-12-11T16:14:03.188908+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 7.286514}
| 30 | 2026-12-11T16:14:04.218689+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 8.50956}
| 31 | 2026-12-11T16:14:05.235841+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 9.254474}
| 32 | 2026-12-11T16:14:06.263343+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 10.719054}
| 33 | 2026-12-11T16:14:07.284059+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 11.653123}
| 34 | 2026-12-11T16:14:07.801316+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 12.241513}
| 35 | 2026-12-11T16:14:09.320110+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 13.69575}
| 36 | 2026-12-11T16:14:11.368924+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 15.351811}
| 37 | 2026-12-11T16:14:12.400202+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 16.65553}
| 38 | 2026-12-11T16:14:13.941139+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 17.981642}
| 39 | 2026-12-11T16:14:20.023690+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 24.452504}
| 40 | 2026-12-11T16:14:49.947121+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 54.289575}
| 41 | 2026-12-11T16:15:11.752626+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 75.963806}
| 42 | 2026-12-11T16:15:23.432290+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 87.817349}
| 43 | 2026-12-11T16:15:36.644682+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 101.039434}
| 44 | 2026-12-11T16:15:38.171160+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 102.18728}
| 45 | 2026-12-11T16:15:39.709181+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 103.857289}
| 46 | 2026-12-11T16:15:41.246120+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 105.188264}
| 47 | 2026-12-11T16:15:42.276106+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 28, 'input_bytes': 883896956, 'duration_seconds': 106.603626}
| 48 | 2026-12-11T16:15:42.799538+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 107.018516}
| 49 | 2026-12-11T16:15:52.941441+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000732}
| 50 | 2026-12-11T16:16:16.824344+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_persistence. |

  - Detalhes: {'current_stage': 'markdown_persistence', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000442}
| 51 | 2026-12-11T16:16:17.347339+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: temporary_store_cleanup. |

  - Detalhes: {'current_stage': 'temporary_store_cleanup', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000435}
| 52 | 2026-12-11T16:16:17.627944+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.496359}
| 53 | 2026-12-11T16:16:17.639041+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 54 | 2026-12-11T16:16:17.664195+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 55 | 2026-12-11T16:16:17.670565+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 56 | 2026-12-11T16:16:18.078723+00:00 | `atomic_publish_local` | running | Substituindo o pacote local de forma atômica. |
| 57 | 2026-12-11T16:16:18.102983+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 48, 'total_bytes': 10318543, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261211-125846-21c7e0a4\\audit'}
