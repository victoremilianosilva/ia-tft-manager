# Diagnóstico da geração da auditoria

- Execução: 20261228T132642-d2d33703
- Início: 2026-12-28T13:26:42.020156+00:00
- Atualização: 2026-12-28T13:49:09.381962+00:00
- Estado: **completed**
- Fase: `atomic_publish_local`
- Duração: 1347.356 s

## Eventos

| # | Horário | Fase | Estado | Evento |
|---:|---|---|---|---|
| 1 | 2026-12-28T13:26:42.020156+00:00 | `initializing` | started | Geração da auditoria iniciada. |
| 2 | 2026-12-28T13:26:42.035816+00:00 | `prepare_staging` | running | Preparando diretórios temporários. |
| 3 | 2026-12-28T13:26:42.051482+00:00 | `audit_subprocess` | running | Executando scripts/audit_viewer_match.py. |

  - Detalhes: {'command': ['C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\.venv\\Scripts\\python.exe', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\scripts\\audit_viewer_match.py', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008', '--out-dir', 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-1mqvzy59', '--markdown-dir', 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\.audit-build-dxv81xq0\\audit'], 'working_directory': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager', 'internal_output': 'C:\\Users\\cilio\\AppData\\Local\\Temp\\tft-viewer-audit-data-1mqvzy59'}
| 4 | 2026-12-28T13:26:51.221092+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 0.00052}
| 5 | 2026-12-28T13:27:03.912221+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 458, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 12.850279}
| 6 | 2026-12-28T13:27:19.674623+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 910, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 28.693096}
| 7 | 2026-12-28T13:27:36.399101+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1372, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 45.289526}
| 8 | 2026-12-28T13:27:50.579577+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 1842, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 59.229423}
| 9 | 2026-12-28T13:28:02.237526+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2296, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 71.298957}
| 10 | 2026-12-28T13:28:23.509337+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 2750, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 92.163703}
| 11 | 2026-12-28T13:28:34.145589+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: player_logs. |

  - Detalhes: {'current_stage': 'player_logs', 'records_processed': 3204, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 103.093257}
| 12 | 2026-12-28T13:28:54.987201+00:00 | `audit_subprocess` | progress | Etapa concluída: player_logs. |

  - Detalhes: {'completed_stage_count': 1, 'last_stage': 'player_logs', 'duration_seconds': 124.134798}
| 13 | 2026-12-28T13:28:55.510051+00:00 | `audit_subprocess` | progress | Etapa concluída: issue_deduplication. |

  - Detalhes: {'completed_stage_count': 2, 'last_stage': 'issue_deduplication', 'duration_seconds': 0.035457}
| 14 | 2026-12-28T13:29:54.430658+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: composition_diagnostics. |

  - Detalhes: {'current_stage': 'composition_diagnostics', 'records_processed': 0, 'input_file_count': 12, 'input_bytes': 1110504491, 'duration_seconds': 0.00058}
| 15 | 2026-12-28T13:29:56.475219+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 0.000427}
| 16 | 2026-12-28T13:30:04.593462+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 8.080601}
| 17 | 2026-12-28T13:30:05.622883+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 57, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 9.079796}
| 18 | 2026-12-28T13:30:06.665684+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 114, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 10.072619}
| 19 | 2026-12-28T13:30:07.699323+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 163, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 11.078035}
| 20 | 2026-12-28T13:30:08.729260+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 201, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 12.10237}
| 21 | 2026-12-28T13:30:09.760478+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 232, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 13.254438}
| 22 | 2026-12-28T13:30:10.806674+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 262, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 14.252001}
| 23 | 2026-12-28T13:30:11.839099+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 290, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 15.253676}
| 24 | 2026-12-28T13:30:12.868815+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 322, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 16.255674}
| 25 | 2026-12-28T13:30:13.886352+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 347, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 17.264035}
| 26 | 2026-12-28T13:30:14.913555+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 371, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 18.26212}
| 27 | 2026-12-28T13:30:15.973045+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 397, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 19.284775}
| 28 | 2026-12-28T13:30:17.006993+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 426, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 20.331955}
| 29 | 2026-12-28T13:30:18.037078+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 447, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 21.384486}
| 30 | 2026-12-28T13:30:19.069293+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 477, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 22.437278}
| 31 | 2026-12-28T13:30:20.084553+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 501, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 23.476699}
| 32 | 2026-12-28T13:30:21.111078+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 526, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 24.484942}
| 33 | 2026-12-28T13:30:22.155282+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 547, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 25.499969}
| 34 | 2026-12-28T13:30:23.188626+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 577, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 26.49471}
| 35 | 2026-12-28T13:30:24.220451+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 601, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 27.531394}
| 36 | 2026-12-28T13:30:25.250670+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 625, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 28.566593}
| 37 | 2026-12-28T13:30:26.283394+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 651, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 29.564408}
| 38 | 2026-12-28T13:30:27.313691+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 670, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 30.6071}
| 39 | 2026-12-28T13:30:28.391201+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 697, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 31.642109}
| 40 | 2026-12-28T13:30:29.422438+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 717, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 32.634169}
| 41 | 2026-12-28T13:30:30.454222+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 745, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 33.668571}
| 42 | 2026-12-28T13:30:39.129908+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 760, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 42.552043}
| 43 | 2026-12-28T13:30:40.166666+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 877, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 43.568713}
| 44 | 2026-12-28T13:30:41.198807+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 972, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 44.57905}
| 45 | 2026-12-28T13:30:42.229235+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1032, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 45.591558}
| 46 | 2026-12-28T13:30:43.260096+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1060, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 46.594683}
| 47 | 2026-12-28T13:30:44.290995+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1092, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 47.633973}
| 48 | 2026-12-28T13:30:45.322196+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1132, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 48.684551}
| 49 | 2026-12-28T13:30:46.356474+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1167, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 49.765076}
| 50 | 2026-12-28T13:30:47.384793+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1199, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 50.81507}
| 51 | 2026-12-28T13:30:48.411942+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1231, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 51.885685}
| 52 | 2026-12-28T13:30:49.438995+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1262, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 52.951959}
| 53 | 2026-12-28T13:30:50.467031+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1291, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 53.939263}
| 54 | 2026-12-28T13:30:51.492535+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1318, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 54.949694}
| 55 | 2026-12-28T13:30:52.521020+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1342, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 55.958435}
| 56 | 2026-12-28T13:30:54.055420+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1377, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 57.08481}
| 57 | 2026-12-28T13:30:55.084409+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1409, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 58.182526}
| 58 | 2026-12-28T13:30:56.113237+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1437, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 59.17306}
| 59 | 2026-12-28T13:30:57.143053+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1473, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 60.259619}
| 60 | 2026-12-28T13:30:58.174141+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1507, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 61.372551}
| 61 | 2026-12-28T13:30:59.201798+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1535, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 62.435853}
| 62 | 2026-12-28T13:31:00.230794+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1567, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 63.466523}
| 63 | 2026-12-28T13:31:01.259092+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1598, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 64.496498}
| 64 | 2026-12-28T13:31:02.287282+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1630, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 65.616554}
| 65 | 2026-12-28T13:31:03.315097+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1662, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 66.661172}
| 66 | 2026-12-28T13:31:04.342383+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1694, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 67.693911}
| 67 | 2026-12-28T13:31:05.367706+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1726, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 68.805177}
| 68 | 2026-12-28T13:31:24.107270+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1760, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 87.383334}
| 69 | 2026-12-28T13:31:25.135769+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1779, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 88.382085}
| 70 | 2026-12-28T13:31:26.163320+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1798, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 89.519815}
| 71 | 2026-12-28T13:31:27.190239+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1814, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 90.540254}
| 72 | 2026-12-28T13:31:28.216623+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1827, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 91.610761}
| 73 | 2026-12-28T13:31:29.245294+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1833, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 92.68278}
| 74 | 2026-12-28T13:31:30.272215+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1840, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 93.713332}
| 75 | 2026-12-28T13:31:31.284371+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1846, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 94.814206}
| 76 | 2026-12-28T13:31:32.818072+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1853, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 95.895829}
| 77 | 2026-12-28T13:31:33.832051+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1861, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 96.967664}
| 78 | 2026-12-28T13:31:34.859694+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1866, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 98.018588}
| 79 | 2026-12-28T13:31:35.888288+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1873, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 99.096765}
| 80 | 2026-12-28T13:31:36.916760+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1879, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 100.132923}
| 81 | 2026-12-28T13:31:37.947398+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1883, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 101.127251}
| 82 | 2026-12-28T13:31:38.976842+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1890, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 102.212136}
| 83 | 2026-12-28T13:31:40.006069+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1897, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 103.320513}
| 84 | 2026-12-28T13:31:41.542580+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1903, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 104.655586}
| 85 | 2026-12-28T13:31:42.571364+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1910, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 105.764475}
| 86 | 2026-12-28T13:31:43.601602+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1916, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 106.8154}
| 87 | 2026-12-28T13:31:44.613797+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1923, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 107.952296}
| 88 | 2026-12-28T13:31:45.642241+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1929, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 109.051313}
| 89 | 2026-12-28T13:31:46.669528+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1935, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 110.136507}
| 90 | 2026-12-28T13:31:47.698224+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1941, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 111.131054}
| 91 | 2026-12-28T13:31:48.723764+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1946, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 112.227934}
| 92 | 2026-12-28T13:31:50.257589+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1953, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 113.348566}
| 93 | 2026-12-28T13:31:51.284133+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1960, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 114.425975}
| 94 | 2026-12-28T13:31:52.298605+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1966, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 115.55002}
| 95 | 2026-12-28T13:31:53.325489+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1971, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 116.681978}
| 96 | 2026-12-28T13:31:54.354253+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1979, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 117.744076}
| 97 | 2026-12-28T13:31:55.381246+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1985, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 118.846838}
| 98 | 2026-12-28T13:31:56.411065+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1990, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 119.894984}
| 99 | 2026-12-28T13:31:57.944123+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 1997, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 121.007177}
| 100 | 2026-12-28T13:31:58.957682+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: integrated_correlation. |

  - Detalhes: {'current_stage': 'integrated_correlation', 'records_processed': 2004, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 122.147497}
| 101 | 2026-12-28T13:34:48.036316+00:00 | `audit_subprocess` | progress | Etapa concluída: integrated_correlation. |

  - Detalhes: {'completed_stage_count': 5, 'last_stage': 'integrated_correlation', 'duration_seconds': 291.109926}
| 102 | 2026-12-28T13:35:51.347711+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: decision_context_audit. |

  - Detalhes: {'current_stage': 'decision_context_audit', 'records_processed': 0, 'input_file_count': 12, 'input_bytes': 803883, 'duration_seconds': 0.000493}
| 103 | 2026-12-28T13:36:12.645564+00:00 | `audit_subprocess` | progress | Etapa concluída: decision_context_audit. |

  - Detalhes: {'completed_stage_count': 6, 'last_stage': 'decision_context_audit', 'duration_seconds': 21.190143}
| 104 | 2026-12-28T13:36:31.453707+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 0, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 0.000498}
| 105 | 2026-12-28T13:37:17.073603+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 1, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 45.637101}
| 106 | 2026-12-28T13:37:18.607690+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 49, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 46.706095}
| 107 | 2026-12-28T13:37:19.666739+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 88, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 47.700909}
| 108 | 2026-12-28T13:37:20.189837+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 126, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 48.718336}
| 109 | 2026-12-28T13:37:22.298334+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 146, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 50.125874}
| 110 | 2026-12-28T13:37:22.820712+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 152, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 51.148441}
| 111 | 2026-12-28T13:37:23.853585+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 184, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 52.163874}
| 112 | 2026-12-28T13:37:24.882793+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 220, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 53.158476}
| 113 | 2026-12-28T13:37:25.895693+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 258, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 54.180276}
| 114 | 2026-12-28T13:37:26.922975+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 290, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 55.193812}
| 115 | 2026-12-28T13:37:27.938661+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 324, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 56.198359}
| 116 | 2026-12-28T13:37:28.968276+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 358, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 57.229189}
| 117 | 2026-12-28T13:37:29.996071+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 391, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 58.215637}
| 118 | 2026-12-28T13:37:31.024205+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 422, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 59.235881}
| 119 | 2026-12-28T13:37:32.052380+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 451, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 60.253063}
| 120 | 2026-12-28T13:37:33.080975+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 477, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 61.258385}
| 121 | 2026-12-28T13:37:34.109917+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 512, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 62.288816}
| 122 | 2026-12-28T13:37:35.123266+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 513, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 63.364079}
| 123 | 2026-12-28T13:37:36.182678+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 542, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 64.375186}
| 124 | 2026-12-28T13:37:37.211619+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 578, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 65.396782}
| 125 | 2026-12-28T13:37:38.289233+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 614, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 66.409905}
| 126 | 2026-12-28T13:37:38.811017+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 650, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 67.401339}
| 127 | 2026-12-28T13:37:39.840750+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 684, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 68.416149}
| 128 | 2026-12-28T13:37:41.373173+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: action_evaluator_decisions. |

  - Detalhes: {'current_stage': 'action_evaluator_decisions', 'records_processed': 719, 'input_file_count': 19, 'input_bytes': 1821209, 'duration_seconds': 69.446125}
| 129 | 2026-12-28T13:38:06.202752+00:00 | `audit_subprocess` | progress | Etapa concluída: action_evaluator_decisions. |

  - Detalhes: {'completed_stage_count': 7, 'last_stage': 'action_evaluator_decisions', 'duration_seconds': 94.629241}
| 130 | 2026-12-28T13:38:13.814531+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: end_to_end_decision_trace. |

  - Detalhes: {'current_stage': 'end_to_end_decision_trace', 'records_processed': 0, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 0.000501}
| 131 | 2026-12-28T13:42:29.625191+00:00 | `audit_subprocess` | progress | Etapa concluída: end_to_end_decision_trace. |

  - Detalhes: {'completed_stage_count': 8, 'last_stage': 'end_to_end_decision_trace', 'duration_seconds': 255.50334}
| 132 | 2026-12-28T13:43:16.836806+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 0, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 0.000485}
| 133 | 2026-12-28T13:43:17.869637+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 59, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 0.99974}
| 134 | 2026-12-28T13:43:18.897890+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 91, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 2.002921}
| 135 | 2026-12-28T13:43:19.927527+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 134, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 3.007704}
| 136 | 2026-12-28T13:43:20.957953+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 180, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 4.00216}
| 137 | 2026-12-28T13:43:21.985640+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 211, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 5.028185}
| 138 | 2026-12-28T13:43:23.013732+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 244, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 6.122717}
| 139 | 2026-12-28T13:43:24.046730+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 285, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 7.129666}
| 140 | 2026-12-28T13:43:25.077411+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 320, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 8.115212}
| 141 | 2026-12-28T13:43:26.092791+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 356, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 9.124843}
| 142 | 2026-12-28T13:43:26.600499+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 398, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 10.119795}
| 143 | 2026-12-28T13:43:27.631723+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 444, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 11.116345}
| 144 | 2026-12-28T13:43:29.167473+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 479, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 12.202565}
| 145 | 2026-12-28T13:43:29.689836+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 525, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 13.204748}
| 146 | 2026-12-28T13:43:31.226829+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 565, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 14.224888}
| 147 | 2026-12-28T13:43:31.749781+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 608, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 15.223656}
| 148 | 2026-12-28T13:43:32.781310+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 656, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 16.220122}
| 149 | 2026-12-28T13:43:33.811747+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: planner_controller_coverage. |

  - Detalhes: {'current_stage': 'planner_controller_coverage', 'records_processed': 695, 'input_file_count': 21, 'input_bytes': 1111602495, 'duration_seconds': 17.214833}
| 150 | 2026-12-28T13:43:34.841777+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 0.000626}
| 151 | 2026-12-28T13:43:35.872275+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 585, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 1.001767}
| 152 | 2026-12-28T13:43:36.933669+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 1190, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 2.002201}
| 153 | 2026-12-28T13:43:37.962819+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: economic_controller_decisions. |

  - Detalhes: {'current_stage': 'economic_controller_decisions', 'records_processed': 1533, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 3.016173}
| 154 | 2026-12-28T13:43:38.470765+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 0, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 0.000802}
| 155 | 2026-12-28T13:43:39.501098+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 351, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 0.992797}
| 156 | 2026-12-28T13:43:40.516949+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 710, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 1.994278}
| 157 | 2026-12-28T13:43:41.535764+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: strategic_planner_decisions. |

  - Detalhes: {'current_stage': 'strategic_planner_decisions', 'records_processed': 1424, 'input_file_count': 20, 'input_bytes': 1111521817, 'duration_seconds': 2.994386}
| 158 | 2026-12-28T13:43:42.057036+00:00 | `audit_subprocess` | progress | Etapa concluída: strategic_planner_decisions. |

  - Detalhes: {'completed_stage_count': 11, 'last_stage': 'strategic_planner_decisions', 'duration_seconds': 3.465567}
| 159 | 2026-12-28T13:44:58.743537+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 0, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 0.000482}
| 160 | 2026-12-28T13:45:00.284604+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 256, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 1.725107}
| 161 | 2026-12-28T13:45:01.823159+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 512, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 2.941896}
| 162 | 2026-12-28T13:45:03.384453+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 768, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 4.884297}
| 163 | 2026-12-28T13:45:04.921015+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1024, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 6.438789}
| 164 | 2026-12-28T13:45:06.973217+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1280, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 8.297984}
| 165 | 2026-12-28T13:45:08.496089+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1536, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 9.832392}
| 166 | 2026-12-28T13:45:09.508199+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 1792, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 10.941727}
| 167 | 2026-12-28T13:45:11.051028+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2048, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 12.554402}
| 168 | 2026-12-28T13:45:13.588940+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2560, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 15.179928}
| 169 | 2026-12-28T13:45:15.633361+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 2816, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 17.103408}
| 170 | 2026-12-28T13:45:17.170807+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3072, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 18.410538}
| 171 | 2026-12-28T13:45:18.692458+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3328, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 19.795169}
| 172 | 2026-12-28T13:45:20.724688+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3584, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 21.859877}
| 173 | 2026-12-28T13:45:58.869534+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 3840, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 60.169977}
| 174 | 2026-12-28T13:46:29.822253+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4096, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 91.291077}
| 175 | 2026-12-28T13:46:45.033385+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4352, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 106.458782}
| 176 | 2026-12-28T13:47:01.294930+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4608, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 122.626337}
| 177 | 2026-12-28T13:47:06.877813+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 4864, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 128.068235}
| 178 | 2026-12-28T13:47:08.410004+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5120, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 129.555729}
| 179 | 2026-12-28T13:47:09.973886+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5376, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 131.213219}
| 180 | 2026-12-28T13:47:11.508050+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: artifact_coverage. |

  - Detalhes: {'current_stage': 'artifact_coverage', 'records_processed': 5632, 'input_file_count': 31, 'input_bytes': 1111720694, 'duration_seconds': 132.65193}
| 181 | 2026-12-28T13:47:12.028090+00:00 | `audit_subprocess` | progress | Etapa concluída: artifact_coverage. |

  - Detalhes: {'completed_stage_count': 12, 'last_stage': 'artifact_coverage', 'duration_seconds': 133.444514}
| 182 | 2026-12-28T13:47:33.898138+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_consolidation. |

  - Detalhes: {'current_stage': 'markdown_consolidation', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000715}
| 183 | 2026-12-28T13:48:32.556870+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: markdown_persistence. |

  - Detalhes: {'current_stage': 'markdown_persistence', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000873}
| 184 | 2026-12-28T13:48:33.080928+00:00 | `audit_subprocess` | progress | Etapa de auditoria em execução: execution_status_publication. |

  - Detalhes: {'current_stage': 'execution_status_publication', 'records_processed': 0, 'input_file_count': 0, 'input_bytes': 0, 'duration_seconds': 0.000615}
| 185 | 2026-12-28T13:48:33.602569+00:00 | `audit_subprocess` | progress | Etapa concluída: temporary_store_cleanup. |

  - Detalhes: {'completed_stage_count': 16, 'last_stage': 'temporary_store_cleanup', 'duration_seconds': 0.418895}
| 186 | 2026-12-28T13:48:33.968884+00:00 | `validate_subprocess` | running | Validando código de saída, status e telemetria. |

  - Detalhes: {'returncode': 0, 'status_exists': True, 'telemetry_exists': True}
| 187 | 2026-12-28T13:48:34.007728+00:00 | `export_ppo_evidence` | running | Exportando logits, probabilidades, máscaras e reconciliação PPO do SQLite. |

  - Detalhes: {'sqlite_exists': True}
| 188 | 2026-12-28T13:49:09.034570+00:00 | `validate_deliverables` | running | Validando entregáveis obrigatórios. |
| 189 | 2026-12-28T13:49:09.042597+00:00 | `build_bundle_manifest` | running | Indexando tamanhos e metadados estruturais do pacote. |
| 190 | 2026-12-28T13:49:09.356338+00:00 | `atomic_publish_local` | running | Substituindo os pacotes locais de auditoria e exportação. |
| 191 | 2026-12-28T13:49:09.366102+00:00 | `atomic_publish_local` | completed | Pacote de auditoria gerado e persistido. |

  - Detalhes: {'file_count': 60, 'total_bytes': 20343426, 'audit_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\audit', 'ppo_export_status': 'completed', 'ppo_export_file_count': 2, 'ppo_export_dir': 'C:\\Users\\cilio\\Desktop\\Ideia louca\\ia-tft-manager\\viewer\\sessions\\match-20261228-100959-9e18b008\\audit_exports'}
