# Diagnóstico da geração da auditoria

- Execução: 20261230T122935-d984032e
- Início: 2026-12-30T12:29:35.686866+00:00
- Atualização: 2026-12-30T12:54:19.777025+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 1484.086 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-30T12:29:35.686866+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-30T12:29:35.694823+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-30T12:29:35.707713+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-saef03gx', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\.audit-build-nblcdccg\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-saef03gx'}
| 4 | 2026-12-30T12:29:51.544139+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 0.000651}
| 5 | 2026-12-30T12:30:01.767674+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 481, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 10.167822}
| 6 | 2026-12-30T12:30:21.595590+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 956, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 30.047607}
| 7 | 2026-12-30T12:30:35.814032+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1443, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 44.351866}
| 8 | 2026-12-30T12:30:50.495038+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1928, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 59.154212}
| 9 | 2026-12-30T12:31:01.141629+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2405, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 69.96184}
| 10 | 2026-12-30T12:31:24.010197+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2884, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 92.547058}
| 11 | 2026-12-30T12:31:46.817928+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3364, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 115.630067}
| 12 | 2026-12-30T12:32:03.637996+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.027678}
| 13 | 2026-12-30T12:32:54.901894+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 12, 'input_bytes': 1156412477, 'duration_seconds': 0.000737}
| 14 | 2026-12-30T12:32:56.926447+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_direction_pivot. |

  - Detalhes: {'current_stage': 'strategic_direction_pivot', 'records_processed': 0, 'input_file_count': 12, 'input_bytes': 1156412477, 'duration_seconds': 0.000415}
| 15 | 2026-12-30T12:32:57.450021+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 0.000447}
| 16 | 2026-12-30T12:33:06.073716+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 8.832034}
| 17 | 2026-12-30T12:33:07.088657+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 56, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 9.836284}
| 18 | 2026-12-30T12:33:08.106813+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 108, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 10.841005}
| 19 | 2026-12-30T12:33:09.142602+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 159, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 11.839612}
| 20 | 2026-12-30T12:33:10.169463+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 202, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 12.837608}
| 21 | 2026-12-30T12:33:11.191191+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 228, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 13.829002}
| 22 | 2026-12-30T12:33:12.214604+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 258, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 14.846756}
| 23 | 2026-12-30T12:33:13.234856+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 286, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 15.885915}
| 24 | 2026-12-30T12:33:14.256613+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 314, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 16.901085}
| 25 | 2026-12-30T12:33:15.275696+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 337, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 17.918418}
| 26 | 2026-12-30T12:33:16.292196+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 367, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 18.910843}
| 27 | 2026-12-30T12:33:17.326952+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 389, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 19.919813}
| 28 | 2026-12-30T12:33:18.356455+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 417, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 20.932859}
| 29 | 2026-12-30T12:33:19.386418+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 442, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 21.92519}
| 30 | 2026-12-30T12:33:20.409379+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 468, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 23.000051}
| 31 | 2026-12-30T12:33:21.440726+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 490, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 23.990363}
| 32 | 2026-12-30T12:33:22.464584+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 516, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 24.997953}
| 33 | 2026-12-30T12:33:23.502930+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 538, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 26.047401}
| 34 | 2026-12-30T12:33:24.525196+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 571, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 27.054397}
| 35 | 2026-12-30T12:33:25.535095+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 593, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 28.056892}
| 36 | 2026-12-30T12:33:26.561207+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 614, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 29.08738}
| 37 | 2026-12-30T12:33:27.581430+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 638, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 30.08993}
| 38 | 2026-12-30T12:33:28.606653+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 661, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 31.109307}
| 39 | 2026-12-30T12:33:29.631969+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 690, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 32.105921}
| 40 | 2026-12-30T12:33:30.663233+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 710, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 33.096582}
| 41 | 2026-12-30T12:33:31.687960+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 733, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 34.141653}
| 42 | 2026-12-30T12:33:32.706485+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 755, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 35.250985}
| 43 | 2026-12-30T12:33:33.731859+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 778, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 36.328127}
| 44 | 2026-12-30T12:33:43.402040+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 779, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 45.808542}
| 45 | 2026-12-30T12:33:44.419984+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 886, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 46.797143}
| 46 | 2026-12-30T12:33:45.439368+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 967, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 47.813918}
| 47 | 2026-12-30T12:33:46.460057+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1048, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 48.813473}
| 48 | 2026-12-30T12:33:47.491110+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1084, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 49.86833}
| 49 | 2026-12-30T12:33:48.517696+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1116, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 50.898848}
| 50 | 2026-12-30T12:33:49.534426+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1154, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 51.901043}
| 51 | 2026-12-30T12:33:50.551805+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1190, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 53.13426}
| 52 | 2026-12-30T12:33:51.587186+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1222, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 54.176584}
| 53 | 2026-12-30T12:33:52.616770+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1260, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 55.233204}
| 54 | 2026-12-30T12:33:53.635151+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1290, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 56.220493}
| 55 | 2026-12-30T12:33:54.668018+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1316, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 57.256626}
| 56 | 2026-12-30T12:33:55.681956+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1351, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 58.306464}
| 57 | 2026-12-30T12:33:56.703205+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1379, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 59.316748}
| 58 | 2026-12-30T12:33:57.718873+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1411, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 60.414845}
| 59 | 2026-12-30T12:33:58.736383+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1446, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 61.511238}
| 60 | 2026-12-30T12:33:59.753698+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1473, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 62.561877}
| 61 | 2026-12-30T12:34:01.273341+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1501, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 63.638386}
| 62 | 2026-12-30T12:34:02.308376+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1542, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 64.69797}
| 63 | 2026-12-30T12:34:03.323676+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1566, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 65.806563}
| 64 | 2026-12-30T12:34:04.352640+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1598, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 66.863554}
| 65 | 2026-12-30T12:34:05.400331+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1634, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 67.901828}
| 66 | 2026-12-30T12:34:06.418745+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1664, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 68.892371}
| 67 | 2026-12-30T12:34:07.443404+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1694, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 70.03731}
| 68 | 2026-12-30T12:34:08.475882+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1726, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 71.112095}
| 69 | 2026-12-30T12:34:10.009358+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1758, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 72.385593}
| 70 | 2026-12-30T12:34:11.034649+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1789, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 73.505937}
| 71 | 2026-12-30T12:34:25.252054+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1803, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 88.089953}
| 72 | 2026-12-30T12:34:26.283770+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1825, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 89.102465}
| 73 | 2026-12-30T12:34:27.297160+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1841, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 90.138365}
| 74 | 2026-12-30T12:34:28.328363+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1858, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 91.13043}
| 75 | 2026-12-30T12:34:29.352519+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1870, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 92.145754}
| 76 | 2026-12-30T12:34:30.389024+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1877, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 93.233494}
| 77 | 2026-12-30T12:34:31.411334+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1884, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 94.238652}
| 78 | 2026-12-30T12:34:32.945798+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1890, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 95.32614}
| 79 | 2026-12-30T12:34:33.981491+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1897, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 96.411405}
| 80 | 2026-12-30T12:34:35.008706+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1904, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 97.477443}
| 81 | 2026-12-30T12:34:36.036883+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1909, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 98.545006}
| 82 | 2026-12-30T12:34:37.072318+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1916, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 99.555808}
| 83 | 2026-12-30T12:34:38.100389+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1922, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 100.557541}
| 84 | 2026-12-30T12:34:39.122230+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1927, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 101.649419}
| 85 | 2026-12-30T12:34:40.142641+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1934, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 102.686036}
| 86 | 2026-12-30T12:34:41.172897+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1940, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 103.711229}
| 87 | 2026-12-30T12:34:42.186979+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1947, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 105.028456}
| 88 | 2026-12-30T12:34:43.708661+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1954, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 106.111679}
| 89 | 2026-12-30T12:34:44.723850+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1961, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 107.242338}
| 90 | 2026-12-30T12:34:45.747705+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1968, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 108.324123}
| 91 | 2026-12-30T12:34:46.769429+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1973, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 109.375419}
| 92 | 2026-12-30T12:34:47.785214+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1979, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 110.387457}
| 93 | 2026-12-30T12:34:48.814926+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1985, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 111.438413}
| 94 | 2026-12-30T12:34:49.849541+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1991, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 112.631854}
| 95 | 2026-12-30T12:34:50.879965+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1997, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 113.656534}
| 96 | 2026-12-30T12:34:52.413638+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2003, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 114.777373}
| 97 | 2026-12-30T12:34:53.431343+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2009, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 115.866055}
| 98 | 2026-12-30T12:34:54.460496+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2015, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 116.873022}
| 99 | 2026-12-30T12:34:55.478239+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2021, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 117.90729}
| 100 | 2026-12-30T12:34:56.506355+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2026, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 119.049148}
| 101 | 2026-12-30T12:34:57.538817+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2032, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 120.086811}
| 102 | 2026-12-30T12:34:58.569072+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2038, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 121.160866}
| 103 | 2026-12-30T12:34:59.584106+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2043, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 122.17416}
| 104 | 2026-12-30T12:35:01.107089+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2048, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 123.563998}
| 105 | 2026-12-30T12:35:02.137586+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2055, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 124.644787}
| 106 | 2026-12-30T12:37:56.569198+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 299.202544}
| 107 | 2026-12-30T12:39:00.772679+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 12, 'input_bytes': 812093, 'duration_seconds': 0.000496}
| 108 | 2026-12-30T12:39:20.096872+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 19.470106}
| 109 | 2026-12-30T12:39:41.930595+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 0.000659}
| 110 | 2026-12-30T12:40:25.746193+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 1, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 43.661783}
| 111 | 2026-12-30T12:40:26.797227+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 50, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 44.662655}
| 112 | 2026-12-30T12:40:27.310880+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 88, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 45.6723}
| 113 | 2026-12-30T12:40:28.343886+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 124, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 46.65963}
| 114 | 2026-12-30T12:40:29.375786+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 161, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 47.656415}
| 115 | 2026-12-30T12:40:30.397756+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 186, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 48.665924}
| 116 | 2026-12-30T12:40:31.433542+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 217, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 49.658842}
| 117 | 2026-12-30T12:40:32.456315+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 254, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 50.658639}
| 118 | 2026-12-30T12:40:33.488649+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 282, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 51.683138}
| 119 | 2026-12-30T12:40:34.506774+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 314, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 52.679908}
| 120 | 2026-12-30T12:40:35.539778+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 348, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 53.671956}
| 121 | 2026-12-30T12:40:36.555893+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 376, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 54.688408}
| 122 | 2026-12-30T12:40:37.571903+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 408, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 55.711669}
| 123 | 2026-12-30T12:40:38.585095+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 445, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 56.72531}
| 124 | 2026-12-30T12:40:39.611512+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 478, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 57.74485}
| 125 | 2026-12-30T12:40:40.639165+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 508, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 58.749091}
| 126 | 2026-12-30T12:40:41.671092+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 513, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 59.76366}
| 127 | 2026-12-30T12:40:42.686284+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 545, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 60.755089}
| 128 | 2026-12-30T12:40:43.705731+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 576, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 61.75396}
| 129 | 2026-12-30T12:40:44.722768+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 607, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 62.777688}
| 130 | 2026-12-30T12:40:45.750208+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 642, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 63.7775}
| 131 | 2026-12-30T12:40:46.781393+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 673, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 64.796289}
| 132 | 2026-12-30T12:40:47.818980+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 706, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 65.797271}
| 133 | 2026-12-30T12:40:48.833191+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 738, 'input_file_count': 19, 'input_bytes': 1839099, 'duration_seconds': 66.799083}
| 134 | 2026-12-30T12:41:23.339560+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 101.706352}
| 135 | 2026-12-30T12:41:35.590215+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 0.000595}
| 136 | 2026-12-30T12:46:48.308589+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 312.653012}
| 137 | 2026-12-30T12:47:41.091741+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 0.00064}
| 138 | 2026-12-30T12:47:42.126341+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 50, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 1.003064}
| 139 | 2026-12-30T12:47:43.160963+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 92, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 2.024587}
| 140 | 2026-12-30T12:47:44.188922+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 131, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 3.022013}
| 141 | 2026-12-30T12:47:45.216456+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 168, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 4.045392}
| 142 | 2026-12-30T12:47:46.241832+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 197, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 5.053594}
| 143 | 2026-12-30T12:47:47.273057+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 241, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 6.054464}
| 144 | 2026-12-30T12:47:48.305557+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 282, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 7.078303}
| 145 | 2026-12-30T12:47:49.333247+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 313, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 8.078819}
| 146 | 2026-12-30T12:47:50.364128+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 340, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 9.105828}
| 147 | 2026-12-30T12:47:51.395108+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 371, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 10.107432}
| 148 | 2026-12-30T12:47:51.912434+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 397, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 11.106418}
| 149 | 2026-12-30T12:47:53.447023+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 423, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 12.147527}
| 150 | 2026-12-30T12:47:53.970848+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 449, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 13.147168}
| 151 | 2026-12-30T12:47:55.001412+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 477, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 14.158381}
| 152 | 2026-12-30T12:47:56.029070+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 512, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 15.157934}
| 153 | 2026-12-30T12:47:57.060886+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 541, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 16.158977}
| 154 | 2026-12-30T12:47:58.081941+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 585, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 17.158328}
| 155 | 2026-12-30T12:47:59.097237+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 621, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 18.172883}
| 156 | 2026-12-30T12:48:00.124378+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 654, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 19.196089}
| 157 | 2026-12-30T12:48:01.155924+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 687, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 20.197864}
| 158 | 2026-12-30T12:48:02.186852+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 723, 'input_file_count': 21, 'input_bytes': 1157529139, 'duration_seconds': 21.198125}
| 159 | 2026-12-30T12:48:03.217079+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 0.000688}
| 160 | 2026-12-30T12:48:04.250461+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 539, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 0.989664}
| 161 | 2026-12-30T12:48:05.284025+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 1162, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 1.992035}
| 162 | 2026-12-30T12:48:06.308139+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 1447, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 2.995807}
| 163 | 2026-12-30T12:48:07.336679+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 0.000628}
| 164 | 2026-12-30T12:48:08.368123+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 376, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 1.000474}
| 165 | 2026-12-30T12:48:09.396378+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 673, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 1.998058}
| 166 | 2026-12-30T12:48:10.427766+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 1266, 'input_file_count': 20, 'input_bytes': 1157439483, 'duration_seconds': 2.996017}
| 167 | 2026-12-30T12:48:11.457438+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 3.715369}
| 168 | 2026-12-30T12:49:35.411382+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 0.000563}
| 169 | 2026-12-30T12:49:36.950135+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 1.731763}
| 170 | 2026-12-30T12:49:39.500519+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 4.330492}
| 171 | 2026-12-30T12:49:41.540833+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 6.288064}
| 172 | 2026-12-30T12:49:43.578311+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 8.150689}
| 173 | 2026-12-30T12:49:44.608346+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 9.381722}
| 174 | 2026-12-30T12:49:46.645067+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 11.086897}
| 175 | 2026-12-30T12:49:47.662402+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 12.275357}
| 176 | 2026-12-30T12:49:48.693595+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 13.363497}
| 177 | 2026-12-30T12:49:50.216783+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 14.815827}
| 178 | 2026-12-30T12:49:52.249116+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 16.762827}
| 179 | 2026-12-30T12:49:54.299065+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 18.883301}
| 180 | 2026-12-30T12:49:56.344911+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 20.769633}
| 181 | 2026-12-30T12:49:58.394326+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 22.886984}
| 182 | 2026-12-30T12:49:59.428963+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 24.040953}
| 183 | 2026-12-30T12:50:45.195129+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 69.776136}
| 184 | 2026-12-30T12:51:11.733303+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 96.049841}
| 185 | 2026-12-30T12:51:26.476934+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 111.293728}
| 186 | 2026-12-30T12:51:43.234323+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 127.65617}
| 187 | 2026-12-30T12:51:47.312747+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 131.953068}
| 188 | 2026-12-30T12:51:48.851291+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5376, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 133.542424}
| 189 | 2026-12-30T12:51:50.390688+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 135.244295}
| 190 | 2026-12-30T12:51:52.435611+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5888, 'input_file_count': 32, 'input_bytes': 1157647142, 'duration_seconds': 136.811898}
| 191 | 2026-12-30T12:51:52.961848+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 137.647336}
| 192 | 2026-12-30T12:52:16.349728+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_preparation. |

  - Detalhes: {'current_stage': 'markdown_preparation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000689}
| 193 | 2026-12-30T12:53:47.235865+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_persistence. |

  - Detalhes: {'current_stage': 'markdown_persistence', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000694}
| 194 | 2026-12-30T12:53:47.766968+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: execution_status_publication. |

  - Detalhes: {'current_stage': 'execution_status_publication', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000807}
| 195 | 2026-12-30T12:53:48.285200+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: temporary_store_cleanup. |

  - Detalhes: {'current_stage': 'temporary_store_cleanup', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000676}
| 196 | 2026-12-30T12:53:48.807577+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.994955}
| 197 | 2026-12-30T12:53:49.690071+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 198 | 2026-12-30T12:53:49.728090+00:00 | `export_ppo_evidence` | running | Exportando logits, probabilidades, máscaras e reconciliação PPO do SQLite. |

  - Detalhes: {'sqlite_exists': True}
| 199 | 2026-12-30T12:54:19.547596+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 200 | 2026-12-30T12:54:19.555837+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 201 | 2026-12-30T12:54:19.743961+00:00 | `atomic_publish_local` | running | Substituindo os pacotes locais de auditoria e exportação. |
| 202 | 2026-12-30T12:54:19.766991+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 41, 'total_bytes': 11955726, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\audit', 'ppo_export_status': 'completed', 'ppo_export_file_count': 2, 'ppo_export_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\audit_exports'}
