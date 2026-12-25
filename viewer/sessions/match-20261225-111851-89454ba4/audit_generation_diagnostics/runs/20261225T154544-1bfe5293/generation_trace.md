# Diagnóstico da geração da auditoria

- Execução: 20261225T154544-1bfe5293
- Início: 2026-12-25T15:45:44.526617+00:00
- Atualização: 2026-12-25T16:04:53.417531+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 1148.891 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-25T15:45:44.526629+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-25T15:45:44.528614+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-25T15:45:44.532370+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4', '--out-dir', 'C:\\Users\\Victor\\AppData\\Local\\Temp\\tft-viewer-audit-data-03pxjmoz', '--markdown-dir', 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\.audit-build-nbabyr9e\\audit'], 'working_directory': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager', 'internal_output': 'C:\\Users\\Victor\\AppData\\Local\\Temp\\tft-viewer-audit-data-03pxjmoz'}
| 4 | 2026-12-25T15:45:46.577047+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 0.00027}
| 5 | 2026-12-25T15:45:59.295743+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 608, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 12.906433}
| 6 | 2026-12-25T15:46:09.455126+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1237, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 22.896862}
| 7 | 2026-12-25T15:46:20.673617+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1845, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 34.007998}
| 8 | 2026-12-25T15:46:36.892357+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2455, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 50.110571}
| 9 | 2026-12-25T15:46:51.605128+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3061, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 65.079311}
| 10 | 2026-12-25T15:47:14.450261+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3671, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 87.679395}
| 11 | 2026-12-25T15:47:36.828703+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 4276, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 110.290797}
| 12 | 2026-12-25T15:47:46.451560+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: issue_deduplication. |

  - Detalhes: {'current_stage': 'issue_deduplication', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000181}
| 13 | 2026-12-25T15:47:46.973735+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.015804}
| 14 | 2026-12-25T15:48:36.758659+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 11, 'input_bytes': 1940480783, 'duration_seconds': 0.000231}
| 15 | 2026-12-25T15:48:38.303100+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 0.000235}
| 16 | 2026-12-25T15:48:41.870389+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 3.514875}
| 17 | 2026-12-25T15:48:42.887283+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 82, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 4.525677}
| 18 | 2026-12-25T15:48:43.909889+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 159, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 5.530598}
| 19 | 2026-12-25T15:48:44.940981+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 236, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 6.533904}
| 20 | 2026-12-25T15:48:45.976222+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 311, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 7.541779}
| 21 | 2026-12-25T15:48:46.999163+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 359, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 8.54585}
| 22 | 2026-12-25T15:48:48.017426+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 414, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 9.588955}
| 23 | 2026-12-25T15:48:49.043371+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 465, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 10.596354}
| 24 | 2026-12-25T15:48:50.074991+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 509, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 11.614133}
| 25 | 2026-12-25T15:48:50.602038+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 561, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 12.625598}
| 26 | 2026-12-25T15:48:51.628671+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 609, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 13.638564}
| 27 | 2026-12-25T15:48:52.668401+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 660, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 14.645983}
| 28 | 2026-12-25T15:48:53.696765+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 709, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 15.691352}
| 29 | 2026-12-25T15:48:54.713678+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 760, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 16.728045}
| 30 | 2026-12-25T15:48:55.742002+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 804, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 17.741863}
| 31 | 2026-12-25T15:48:56.772650+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 852, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 18.770314}
| 32 | 2026-12-25T15:48:57.797024+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 902, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 19.771068}
| 33 | 2026-12-25T15:48:58.832637+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 950, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 20.778092}
| 34 | 2026-12-25T15:48:59.852947+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 995, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 21.803739}
| 35 | 2026-12-25T15:49:00.880647+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1040, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 22.810466}
| 36 | 2026-12-25T15:49:01.899346+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1084, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 23.823466}
| 37 | 2026-12-25T15:49:02.918134+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1124, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 24.824895}
| 38 | 2026-12-25T15:49:03.937887+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1168, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 25.84052}
| 39 | 2026-12-25T15:49:04.955837+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1219, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 26.849213}
| 40 | 2026-12-25T15:49:05.981814+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1265, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 27.856236}
| 41 | 2026-12-25T15:49:06.997002+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1306, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 28.909932}
| 42 | 2026-12-25T15:49:08.016688+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1343, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 29.94929}
| 43 | 2026-12-25T15:49:15.086932+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1344, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 36.705655}
| 44 | 2026-12-25T15:49:16.111868+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1501, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 37.746267}
| 45 | 2026-12-25T15:49:17.134837+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1659, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 38.749016}
| 46 | 2026-12-25T15:49:18.160867+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1760, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 39.821538}
| 47 | 2026-12-25T15:49:19.181973+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1816, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 40.91195}
| 48 | 2026-12-25T15:49:20.205040+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1875, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 41.981434}
| 49 | 2026-12-25T15:49:21.232798+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1944, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 43.077066}
| 50 | 2026-12-25T15:49:22.245897+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2012, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 44.144611}
| 51 | 2026-12-25T15:49:23.284115+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2083, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 45.164646}
| 52 | 2026-12-25T15:49:24.311998+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2147, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 46.231359}
| 53 | 2026-12-25T15:49:25.331588+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2212, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 47.261617}
| 54 | 2026-12-25T15:49:26.381658+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2263, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 48.297704}
| 55 | 2026-12-25T15:49:27.414085+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2327, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 49.346474}
| 56 | 2026-12-25T15:49:28.443924+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2382, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 50.38441}
| 57 | 2026-12-25T15:49:29.460275+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2449, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 51.423861}
| 58 | 2026-12-25T15:49:30.483847+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2520, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 52.470768}
| 59 | 2026-12-25T15:49:31.514295+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2567, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 53.500571}
| 60 | 2026-12-25T15:49:32.532100+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2621, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 54.500598}
| 61 | 2026-12-25T15:49:33.569198+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2688, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 55.552819}
| 62 | 2026-12-25T15:49:35.101196+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2768, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 56.658273}
| 63 | 2026-12-25T15:49:36.125554+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2836, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 57.672274}
| 64 | 2026-12-25T15:49:37.140886+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2885, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 58.673042}
| 65 | 2026-12-25T15:49:38.168186+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2936, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 59.708454}
| 66 | 2026-12-25T15:49:47.767694+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2940, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 69.629369}
| 67 | 2026-12-25T15:49:48.784528+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2965, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 70.661148}
| 68 | 2026-12-25T15:49:49.809541+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2989, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 71.66398}
| 69 | 2026-12-25T15:49:50.832191+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3008, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 72.770552}
| 70 | 2026-12-25T15:49:51.848773+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3017, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 73.829876}
| 71 | 2026-12-25T15:49:53.380576+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3026, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 74.941827}
| 72 | 2026-12-25T15:49:54.409623+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3034, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 76.004144}
| 73 | 2026-12-25T15:49:55.434793+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3044, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 77.083475}
| 74 | 2026-12-25T15:49:56.453892+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3053, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 78.164611}
| 75 | 2026-12-25T15:49:57.482511+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3063, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 79.291729}
| 76 | 2026-12-25T15:49:58.511489+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3071, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 80.360615}
| 77 | 2026-12-25T15:49:59.536431+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3078, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 81.460625}
| 78 | 2026-12-25T15:50:00.553128+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3086, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 82.543003}
| 79 | 2026-12-25T15:50:02.080308+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3096, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 83.663287}
| 80 | 2026-12-25T15:50:03.107439+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3105, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 84.721344}
| 81 | 2026-12-25T15:50:04.132627+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3113, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 85.793219}
| 82 | 2026-12-25T15:50:05.163317+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3121, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 86.830766}
| 83 | 2026-12-25T15:50:06.197041+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3129, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 87.901365}
| 84 | 2026-12-25T15:50:07.230839+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3137, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 89.020732}
| 85 | 2026-12-25T15:50:08.262607+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3145, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 90.10124}
| 86 | 2026-12-25T15:50:09.285336+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3152, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 91.205264}
| 87 | 2026-12-25T15:50:10.312648+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3162, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 92.308601}
| 88 | 2026-12-25T15:50:11.332563+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3170, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 93.325455}
| 89 | 2026-12-25T15:50:12.865953+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3179, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 94.424144}
| 90 | 2026-12-25T15:50:13.881676+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3188, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 95.546957}
| 91 | 2026-12-25T15:50:14.901143+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 3195, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 96.653422}
| 92 | 2026-12-25T15:52:27.671071+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 229.622997}
| 93 | 2026-12-25T15:53:22.078562+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 11, 'input_bytes': 774927, 'duration_seconds': 0.000275}
| 94 | 2026-12-25T15:53:33.795759+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 11.524578}
| 95 | 2026-12-25T15:53:48.593859+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 0.00026}
| 96 | 2026-12-25T15:54:17.593653+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 1, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 28.806089}
| 97 | 2026-12-25T15:54:18.624197+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 89, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 29.815382}
| 98 | 2026-12-25T15:54:19.646447+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 168, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 30.820196}
| 99 | 2026-12-25T15:54:20.673252+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 239, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 31.828537}
| 100 | 2026-12-25T15:54:21.702687+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 310, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 32.832674}
| 101 | 2026-12-25T15:54:22.733391+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 384, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 33.841785}
| 102 | 2026-12-25T15:54:23.764503+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 458, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 34.841997}
| 103 | 2026-12-25T15:54:25.312263+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 513, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 36.680882}
| 104 | 2026-12-25T15:54:26.343046+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 589, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 37.694534}
| 105 | 2026-12-25T15:54:27.373423+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 657, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 38.703129}
| 106 | 2026-12-25T15:54:28.404300+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 734, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 39.708072}
| 107 | 2026-12-25T15:54:29.447683+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 806, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 40.713718}
| 108 | 2026-12-25T15:54:30.470140+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 872, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 41.72399}
| 109 | 2026-12-25T15:54:31.501679+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 942, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 42.741024}
| 110 | 2026-12-25T15:54:32.525208+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 1011, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 43.74678}
| 111 | 2026-12-25T15:54:33.553796+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 1064, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 44.752495}
| 112 | 2026-12-25T15:54:34.572929+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 1122, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 45.766714}
| 113 | 2026-12-25T15:54:35.606209+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 1189, 'input_file_count': 18, 'input_bytes': 2749207, 'duration_seconds': 46.770348}
| 114 | 2026-12-25T15:54:59.001491+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 70.549184}
| 115 | 2026-12-25T15:55:06.109202+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 0.000287}
| 116 | 2026-12-25T15:59:35.104123+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 269.193375}
| 117 | 2026-12-25T16:00:19.648296+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 0.000276}
| 118 | 2026-12-25T16:00:20.662137+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 98, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 1.010455}
| 119 | 2026-12-25T16:00:21.683511+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 175, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 2.013435}
| 120 | 2026-12-25T16:00:22.704440+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 257, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 3.02707}
| 121 | 2026-12-25T16:00:23.727605+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 335, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 4.037112}
| 122 | 2026-12-25T16:00:24.756722+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 408, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 5.040867}
| 123 | 2026-12-25T16:00:25.790574+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 484, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 6.048385}
| 124 | 2026-12-25T16:00:26.828638+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 563, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 7.058461}
| 125 | 2026-12-25T16:00:27.846571+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 636, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 8.064397}
| 126 | 2026-12-25T16:00:28.873893+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 714, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 9.065323}
| 127 | 2026-12-25T16:00:29.899509+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 792, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 10.076991}
| 128 | 2026-12-25T16:00:30.931717+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 856, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 11.087454}
| 129 | 2026-12-25T16:00:31.956756+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 932, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 12.090513}
| 130 | 2026-12-25T16:00:32.986638+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 1011, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 13.090849}
| 131 | 2026-12-25T16:00:34.009259+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 1092, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 14.094007}
| 132 | 2026-12-25T16:00:35.046926+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 1171, 'input_file_count': 20, 'input_bytes': 1942532837, 'duration_seconds': 15.094226}
| 133 | 2026-12-25T16:00:35.562014+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 0.000232}
| 134 | 2026-12-25T16:00:36.084048+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 1024, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 0.71807}
| 135 | 2026-12-25T16:00:37.103021+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 1926, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 1.719537}
| 136 | 2026-12-25T16:00:38.126403+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 2471, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 2.719953}
| 137 | 2026-12-25T16:00:38.647986+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 0.000404}
| 138 | 2026-12-25T16:00:39.672076+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 578, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 1.00166}
| 139 | 2026-12-25T16:00:40.693801+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 1112, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 2.003995}
| 140 | 2026-12-25T16:00:41.710892+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 2136, 'input_file_count': 19, 'input_bytes': 1942455063, 'duration_seconds': 2.907771}
| 141 | 2026-12-25T16:00:42.228362+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 3.452675}
| 142 | 2026-12-25T16:01:49.565174+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 0.000275}
| 143 | 2026-12-25T16:01:51.093671+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 1.350999}
| 144 | 2026-12-25T16:01:52.131002+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 2.351957}
| 145 | 2026-12-25T16:01:54.173496+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 4.244632}
| 146 | 2026-12-25T16:01:55.696893+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 6.166546}
| 147 | 2026-12-25T16:01:57.724164+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 7.890133}
| 148 | 2026-12-25T16:01:58.738823+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2304, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 9.255326}
| 149 | 2026-12-25T16:02:00.783617+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 11.159368}
| 150 | 2026-12-25T16:02:02.831707+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 13.045516}
| 151 | 2026-12-25T16:02:04.363245+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 14.479929}
| 152 | 2026-12-25T16:02:05.399940+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 15.879919}
| 153 | 2026-12-25T16:02:06.922342+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 17.235907}
| 154 | 2026-12-25T16:02:08.461646+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 18.6902}
| 155 | 2026-12-25T16:02:09.489181+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 19.709588}
| 156 | 2026-12-25T16:02:35.356461+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 45.836952}
| 157 | 2026-12-25T16:02:54.655426+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5376, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 64.921195}
| 158 | 2026-12-25T16:03:03.831815+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 74.296155}
| 159 | 2026-12-25T16:03:11.967640+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5888, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 82.200058}
| 160 | 2026-12-25T16:03:21.124348+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 6144, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 91.31754}
| 161 | 2026-12-25T16:03:28.749729+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 6400, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 99.25667}
| 162 | 2026-12-25T16:03:36.392535+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 6656, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 106.44167}
| 163 | 2026-12-25T16:03:37.416470+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 7168, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 107.88012}
| 164 | 2026-12-25T16:03:38.946094+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 7680, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 109.336955}
| 165 | 2026-12-25T16:03:40.484426+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 8192, 'input_file_count': 31, 'input_bytes': 1942668820, 'duration_seconds': 110.773072}
| 166 | 2026-12-25T16:03:41.000315+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 111.140027}
| 167 | 2026-12-25T16:03:55.665550+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000294}
| 168 | 2026-12-25T16:04:31.186809+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_persistence. |

  - Detalhes: {'current_stage': 'markdown_persistence', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000228}
| 169 | 2026-12-25T16:04:31.714581+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: temporary_store_cleanup. |

  - Detalhes: {'current_stage': 'temporary_store_cleanup', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000295}
| 170 | 2026-12-25T16:04:32.165519+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.340594}
| 171 | 2026-12-25T16:04:32.175062+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 172 | 2026-12-25T16:04:32.248204+00:00 | `export_ppo_evidence` | running | Exportando logits, probabilidades, máscaras e reconciliação PPO do SQLite. |

  - Detalhes: {'sqlite_exists': True}
| 173 | 2026-12-25T16:04:53.286298+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 174 | 2026-12-25T16:04:53.289078+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 175 | 2026-12-25T16:04:53.408057+00:00 | `atomic_publish_local` | running | Substituindo os pacotes locais de auditoria e exportação. |
| 176 | 2026-12-25T16:04:53.414156+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 68, 'total_bytes': 16960080, 'audit_dir': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\audit', 'ppo_export_status': 'completed', 'ppo_export_file_count': 2, 'ppo_export_dir': 'C:\\Users\\Victor\\Desktop\\dev\\Projects\\ia-tft-manager\\viewer\\sessions\\match-20261225-111851-89454ba4\\audit_exports'}
