# Diagnóstico da geração da auditoria

- Execução: 20261230T105508-a7e74a5f
- Início: 2026-12-30T10:55:08.352115+00:00
- Atualização: 2026-12-30T11:20:32.971697+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 1524.617 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-30T10:55:08.352115+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-30T10:55:08.358640+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-30T10:55:08.380520+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-kofh0_ep', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\.audit-build-2q21af5t\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-kofh0_ep'}
| 4 | 2026-12-30T10:55:27.188941+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 0.000718}
| 5 | 2026-12-30T10:55:38.337758+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 481, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 10.723972}
| 6 | 2026-12-30T10:55:59.247040+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 956, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 31.718368}
| 7 | 2026-12-30T10:56:13.982017+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1443, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 46.418941}
| 8 | 2026-12-30T10:56:29.209874+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1928, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 61.750738}
| 9 | 2026-12-30T10:56:40.888629+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2405, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 73.435312}
| 10 | 2026-12-30T10:57:04.217601+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2884, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 96.99517}
| 11 | 2026-12-30T10:57:29.580911+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3364, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 122.210866}
| 12 | 2026-12-30T10:57:46.772816+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.030242}
| 13 | 2026-12-30T10:58:44.329617+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 12, 'input_bytes': 1156411714, 'duration_seconds': 0.000648}
| 14 | 2026-12-30T10:58:46.359915+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_direction_pivot. |

  - Detalhes: {'completed_stage_count': 4, 'last_stage': 'strategic_direction_pivot', 'duration_seconds': 0.171705}
| 15 | 2026-12-30T10:58:46.881730+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 0.00046}
| 16 | 2026-12-30T10:58:56.575314+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 9.928548}
| 17 | 2026-12-30T10:58:57.592929+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 50, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 10.874017}
| 18 | 2026-12-30T10:58:58.626484+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 97, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 11.87391}
| 19 | 2026-12-30T10:58:59.705994+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 144, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 12.86923}
| 20 | 2026-12-30T10:59:00.762933+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 185, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 13.878735}
| 21 | 2026-12-30T10:59:01.794337+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 221, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 15.034043}
| 22 | 2026-12-30T10:59:02.843221+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 251, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 16.028447}
| 23 | 2026-12-30T10:59:03.907395+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 277, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 17.058184}
| 24 | 2026-12-30T10:59:04.972475+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 310, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 18.100869}
| 25 | 2026-12-30T10:59:06.024118+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 331, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 19.118451}
| 26 | 2026-12-30T10:59:07.073127+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 359, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 20.124163}
| 27 | 2026-12-30T10:59:08.096079+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 382, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 21.118133}
| 28 | 2026-12-30T10:59:08.642617+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 410, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 22.141012}
| 29 | 2026-12-30T10:59:09.661498+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 429, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 23.138986}
| 30 | 2026-12-30T10:59:10.695319+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 456, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 24.186602}
| 31 | 2026-12-30T10:59:12.227114+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 484, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 25.386897}
| 32 | 2026-12-30T10:59:13.267063+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 508, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 26.391118}
| 33 | 2026-12-30T10:59:14.283901+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 534, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 27.474661}
| 34 | 2026-12-30T10:59:15.329347+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 564, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 28.467678}
| 35 | 2026-12-30T10:59:16.378966+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 589, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 29.610196}
| 36 | 2026-12-30T10:59:17.427441+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 614, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 30.665466}
| 37 | 2026-12-30T10:59:18.460016+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 639, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 31.810838}
| 38 | 2026-12-30T10:59:19.474742+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 665, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 32.828398}
| 39 | 2026-12-30T10:59:20.518890+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 694, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 33.825413}
| 40 | 2026-12-30T10:59:21.549349+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 715, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 34.873027}
| 41 | 2026-12-30T10:59:22.583262+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 739, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 35.895597}
| 42 | 2026-12-30T10:59:23.647336+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 760, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 36.965545}
| 43 | 2026-12-30T10:59:34.829996+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 779, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 48.114379}
| 44 | 2026-12-30T10:59:35.897648+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 887, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 49.219431}
| 45 | 2026-12-30T10:59:36.964204+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 978, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 50.233167}
| 46 | 2026-12-30T10:59:37.983292+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1052, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 51.299927}
| 47 | 2026-12-30T10:59:39.027953+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1088, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 52.293652}
| 48 | 2026-12-30T10:59:40.060229+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1116, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 53.288343}
| 49 | 2026-12-30T10:59:41.090784+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1154, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 54.351958}
| 50 | 2026-12-30T10:59:42.135943+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1185, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 55.363687}
| 51 | 2026-12-30T10:59:43.181995+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1218, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 56.405831}
| 52 | 2026-12-30T10:59:44.289535+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1249, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 57.513619}
| 53 | 2026-12-30T10:59:45.324313+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1276, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 58.539717}
| 54 | 2026-12-30T10:59:46.341578+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1308, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 59.606315}
| 55 | 2026-12-30T10:59:47.372851+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1339, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 60.64209}
| 56 | 2026-12-30T10:59:48.402992+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1371, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 61.704279}
| 57 | 2026-12-30T10:59:49.464552+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1397, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 62.695063}
| 58 | 2026-12-30T10:59:50.501731+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1427, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 63.761887}
| 59 | 2026-12-30T10:59:51.525898+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1459, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 64.850451}
| 60 | 2026-12-30T10:59:52.571144+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1483, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 65.903547}
| 61 | 2026-12-30T10:59:53.596298+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1522, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 67.046359}
| 62 | 2026-12-30T10:59:54.626403+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1550, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 68.070816}
| 63 | 2026-12-30T10:59:56.165741+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1574, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 69.209594}
| 64 | 2026-12-30T10:59:56.690468+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1606, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 70.209454}
| 65 | 2026-12-30T10:59:57.721331+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1634, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 71.20445}
| 66 | 2026-12-30T10:59:58.756836+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1662, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 72.257533}
| 67 | 2026-12-30T11:00:00.290074+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1698, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 73.401332}
| 68 | 2026-12-30T11:00:01.315711+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1726, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 74.476453}
| 69 | 2026-12-30T11:00:02.345023+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1754, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 75.792841}
| 70 | 2026-12-30T11:00:03.373049+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1785, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 76.884273}
| 71 | 2026-12-30T11:00:21.166981+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1803, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 94.328347}
| 72 | 2026-12-30T11:00:22.198811+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1824, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 95.340626}
| 73 | 2026-12-30T11:00:23.225448+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1839, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 96.354817}
| 74 | 2026-12-30T11:00:24.239410+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1856, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 97.37844}
| 75 | 2026-12-30T11:00:25.258318+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1869, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 98.373607}
| 76 | 2026-12-30T11:00:26.288732+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1876, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 99.452429}
| 77 | 2026-12-30T11:00:27.320165+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1883, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 100.775634}
| 78 | 2026-12-30T11:00:28.853474+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1890, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 101.911834}
| 79 | 2026-12-30T11:00:29.886130+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1897, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 103.036328}
| 80 | 2026-12-30T11:00:30.905528+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1904, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 104.373209}
| 81 | 2026-12-30T11:00:32.456345+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1911, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 105.515553}
| 82 | 2026-12-30T11:00:33.486012+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1917, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 106.563172}
| 83 | 2026-12-30T11:00:34.517082+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1923, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 107.737308}
| 84 | 2026-12-30T11:00:35.551564+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1929, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 108.767292}
| 85 | 2026-12-30T11:00:36.588670+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1935, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 109.793655}
| 86 | 2026-12-30T11:00:37.605060+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1941, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 110.875135}
| 87 | 2026-12-30T11:00:38.622689+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1946, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 111.965949}
| 88 | 2026-12-30T11:00:39.653705+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1952, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 113.039257}
| 89 | 2026-12-30T11:00:40.685822+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1957, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 114.092516}
| 90 | 2026-12-30T11:00:41.727183+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1963, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 115.137568}
| 91 | 2026-12-30T11:00:42.763676+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1968, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 116.306874}
| 92 | 2026-12-30T11:00:44.304675+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1973, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 117.403116}
| 93 | 2026-12-30T11:00:45.342595+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1978, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 118.607652}
| 94 | 2026-12-30T11:00:46.370885+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1983, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 119.675016}
| 95 | 2026-12-30T11:00:47.400558+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1988, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 120.708832}
| 96 | 2026-12-30T11:00:48.416784+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1994, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 121.760675}
| 97 | 2026-12-30T11:00:49.446664+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2000, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 122.837773}
| 98 | 2026-12-30T11:00:50.492627+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2005, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 123.852518}
| 99 | 2026-12-30T11:00:51.515435+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2011, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 124.920185}
| 100 | 2026-12-30T11:00:53.048515+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2018, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 126.106767}
| 101 | 2026-12-30T11:00:54.079912+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2023, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 127.129176}
| 102 | 2026-12-30T11:00:55.109390+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2027, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 128.298297}
| 103 | 2026-12-30T11:00:56.133672+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2033, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 129.372399}
| 104 | 2026-12-30T11:00:57.164977+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2039, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 130.561987}
| 105 | 2026-12-30T11:00:58.182044+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2044, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 131.624853}
| 106 | 2026-12-30T11:00:59.202505+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2048, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 132.654344}
| 107 | 2026-12-30T11:01:00.738626+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2055, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 133.793872}
| 108 | 2026-12-30T11:04:04.668337+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 318.016014}
| 109 | 2026-12-30T11:05:12.974977+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 12, 'input_bytes': 811330, 'duration_seconds': 0.000473}
| 110 | 2026-12-30T11:05:32.364630+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 19.611203}
| 111 | 2026-12-30T11:05:53.767373+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 0.000724}
| 112 | 2026-12-30T11:06:39.593913+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 1, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 45.990337}
| 113 | 2026-12-30T11:06:40.610152+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 48, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 47.00026}
| 114 | 2026-12-30T11:06:41.620742+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 85, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 48.029763}
| 115 | 2026-12-30T11:06:42.642240+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 123, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 49.033027}
| 116 | 2026-12-30T11:06:43.664551+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 161, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 50.035751}
| 117 | 2026-12-30T11:06:44.718456+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 191, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 51.035845}
| 118 | 2026-12-30T11:06:45.744166+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 227, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 52.040461}
| 119 | 2026-12-30T11:06:46.807389+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 261, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 53.052248}
| 120 | 2026-12-30T11:06:47.328851+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 294, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 54.040825}
| 121 | 2026-12-30T11:06:48.362946+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 331, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 55.047253}
| 122 | 2026-12-30T11:06:49.376639+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 360, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 56.040709}
| 123 | 2026-12-30T11:06:50.395079+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 394, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 57.051581}
| 124 | 2026-12-30T11:06:51.412017+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 432, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 58.056439}
| 125 | 2026-12-30T11:06:52.442826+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 469, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 59.147783}
| 126 | 2026-12-30T11:06:53.976168+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 502, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 60.16316}
| 127 | 2026-12-30T11:06:55.006867+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 513, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 61.369148}
| 128 | 2026-12-30T11:06:56.036057+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 546, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 62.388959}
| 129 | 2026-12-30T11:06:57.064986+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 580, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 63.381467}
| 130 | 2026-12-30T11:06:58.092764+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 616, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 64.397863}
| 131 | 2026-12-30T11:06:59.168142+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 647, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 65.398316}
| 132 | 2026-12-30T11:06:59.684306+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 683, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 66.400961}
| 133 | 2026-12-30T11:07:01.231610+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 717, 'input_file_count': 19, 'input_bytes': 1838336, 'duration_seconds': 67.418909}
| 134 | 2026-12-30T11:07:31.323052+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 97.537689}
| 135 | 2026-12-30T11:07:38.440187+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 0.000558}
| 136 | 2026-12-30T11:12:24.035918+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 285.594186}
| 137 | 2026-12-30T11:13:18.026671+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 0.000636}
| 138 | 2026-12-30T11:13:19.057305+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 56, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 0.99678}
| 139 | 2026-12-30T11:13:20.087546+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 104, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 1.985458}
| 140 | 2026-12-30T11:13:21.126827+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 153, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 2.991913}
| 141 | 2026-12-30T11:13:22.153126+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 199, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 3.985644}
| 142 | 2026-12-30T11:13:23.197530+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 242, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 5.009861}
| 143 | 2026-12-30T11:13:24.243190+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 281, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 5.996626}
| 144 | 2026-12-30T11:13:25.267872+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 314, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 7.011846}
| 145 | 2026-12-30T11:13:25.787708+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 357, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 8.004844}
| 146 | 2026-12-30T11:13:26.816142+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 389, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 9.015905}
| 147 | 2026-12-30T11:13:27.845502+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 431, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 10.044047}
| 148 | 2026-12-30T11:13:28.876060+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 472, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 11.045719}
| 149 | 2026-12-30T11:13:29.896392+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 505, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 12.04497}
| 150 | 2026-12-30T11:13:30.925702+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 542, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 13.070786}
| 151 | 2026-12-30T11:13:31.947586+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 583, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 14.157767}
| 152 | 2026-12-30T11:13:32.977387+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 621, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 15.162792}
| 153 | 2026-12-30T11:13:34.001291+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 658, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 16.163414}
| 154 | 2026-12-30T11:13:35.027582+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 697, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 17.231022}
| 155 | 2026-12-30T11:13:36.061922+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 734, 'input_file_count': 21, 'input_bytes': 1157528015, 'duration_seconds': 18.234975}
| 156 | 2026-12-30T11:13:36.595756+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 0.000537}
| 157 | 2026-12-30T11:13:37.662157+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 576, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 0.996036}
| 158 | 2026-12-30T11:13:38.683072+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 1192, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 1.998136}
| 159 | 2026-12-30T11:13:39.709565+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 1471, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 3.048995}
| 160 | 2026-12-30T11:13:40.732670+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 0.000628}
| 161 | 2026-12-30T11:13:41.763635+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 283, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 1.001409}
| 162 | 2026-12-30T11:13:42.832289+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 502, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 2.004239}
| 163 | 2026-12-30T11:13:43.875099+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 841, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 2.998892}
| 164 | 2026-12-30T11:13:44.928019+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 1466, 'input_file_count': 20, 'input_bytes': 1157438720, 'duration_seconds': 4.000218}
| 165 | 2026-12-30T11:13:45.446981+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 4.539324}
| 166 | 2026-12-30T11:15:09.903526+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 0.000581}
| 167 | 2026-12-30T11:15:11.953716+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 1.862883}
| 168 | 2026-12-30T11:15:13.037661+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 2.905527}
| 169 | 2026-12-30T11:15:15.086048+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 4.804254}
| 170 | 2026-12-30T11:15:16.636067+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 6.610608}
| 171 | 2026-12-30T11:15:18.181839+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 8.354616}
| 172 | 2026-12-30T11:15:19.737836+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 9.544331}
| 173 | 2026-12-30T11:15:21.311986+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 11.260873}
| 174 | 2026-12-30T11:15:22.334445+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 12.443479}
| 175 | 2026-12-30T11:15:23.864858+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 13.573886}
| 176 | 2026-12-30T11:15:25.413442+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 15.145264}
| 177 | 2026-12-30T11:15:27.450951+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 17.324693}
| 178 | 2026-12-30T11:15:29.541574+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 19.465436}
| 179 | 2026-12-30T11:15:31.590062+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 21.278612}
| 180 | 2026-12-30T11:15:33.669599+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 23.502861}
| 181 | 2026-12-30T11:15:34.762851+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 24.505166}
| 182 | 2026-12-30T11:16:26.556056+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 76.319897}
| 183 | 2026-12-30T11:16:56.056252+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 106.071908}
| 184 | 2026-12-30T11:17:12.305788+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 122.182185}
| 185 | 2026-12-30T11:17:28.614351+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 138.786348}
| 186 | 2026-12-30T11:17:35.206900+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 145.321721}
| 187 | 2026-12-30T11:17:37.767334+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5376, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 147.748421}
| 188 | 2026-12-30T11:17:40.824653+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 150.556102}
| 189 | 2026-12-30T11:17:42.872973+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5888, 'input_file_count': 31, 'input_bytes': 1157632889, 'duration_seconds': 152.993408}
| 190 | 2026-12-30T11:17:43.902721+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 153.849811}
| 191 | 2026-12-30T11:18:10.849290+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000568}
| 192 | 2026-12-30T11:19:44.759764+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_persistence. |

  - Detalhes: {'current_stage': 'markdown_persistence', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000717}
| 193 | 2026-12-30T11:19:45.793707+00:00 | `audit_subprocess` | progress | Etapa concluída: markdown_persistence. |

  - Detalhes: {'completed_stage_count': 14, 'last_stage': 'markdown_persistence', 'duration_seconds': 1.063929}
| 194 | 2026-12-30T11:19:46.330724+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: temporary_store_cleanup. |

  - Detalhes: {'current_stage': 'temporary_store_cleanup', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000871}
| 195 | 2026-12-30T11:19:46.870713+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.909944}
| 196 | 2026-12-30T11:19:47.429365+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 197 | 2026-12-30T11:19:47.468244+00:00 | `export_ppo_evidence` | running | Exportando logits, probabilidades, máscaras e reconciliação PPO do SQLite. |

  - Detalhes: {'sqlite_exists': True}
| 198 | 2026-12-30T11:20:32.560306+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 199 | 2026-12-30T11:20:32.570588+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 200 | 2026-12-30T11:20:32.935267+00:00 | `atomic_publish_local` | running | Substituindo os pacotes locais de auditoria e exportação. |
| 201 | 2026-12-30T11:20:32.961622+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 61, 'total_bytes': 21519617, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\audit', 'ppo_export_status': 'completed', 'ppo_export_file_count': 1, 'ppo_export_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261230-074552-ff1b8d0f\\audit_exports'}
