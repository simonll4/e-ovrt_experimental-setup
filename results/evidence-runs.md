# Runs canónicos de evidencia

Generado de forma determinista desde `evidence-runs.yaml` (2026-08-13).

Son las corridas de la **etapa de desarrollo**. Los resultados finales del proyecto están en [`README.md`](README.md). La carpeta `evidence-runs/` pesa 120 MB y no se publica: acá queda qué corridas respaldan cada resultado.

**1436 runs únicos**: 440 del media-plane y 996 del control-plane. Estados: `copied`=1392, `archived_only`=44, `missing`=0, `conflict`=0.

Campañas con artefactos: **16**. Controles T1 en estado `archived_only`: **34**.

## Interpretación

El conjunto incluye resultados principales, contrastes, resultados negativos y validaciones citadas. Un directorio original fuera de esta lista no es evidencia canónica por el solo hecho de existir.

Cobertura por colección (las relaciones pueden solaparse): dbe_datasets=92, dbe_video=685, ebe_realtime=674, compartidos=15.

## Cobertura por resultado

| Colección | Resultado | Runs | Media | Control | `archived_only` |
|---|---|---:|---:|---:|---:|
| dbe_datasets | `bench_imagenes/clase_nueva` | 5 | 5 | 0 | 0 |
| dbe_datasets | `bench_imagenes/confirmacion_b5` | 6 | 6 | 0 | 0 |
| dbe_datasets | `bench_imagenes/gdino560` | 2 | 2 | 0 | 0 |
| dbe_datasets | `bench_imagenes/modelos_crudos` | 6 | 6 | 0 | 6 |
| dbe_datasets | `bench_imagenes/seleccion_s1` | 20 | 20 | 0 | 0 |
| dbe_datasets | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` | 18 | 18 | 0 | 0 |
| dbe_datasets | `bench_nivel_a/edir_vs_eind` | 18 | 18 | 0 | 0 |
| dbe_datasets | `bench_nivel_a/na1_gdinotiny560_v2short_video` | 17 | 17 | 0 | 0 |
| dbe_datasets | `bench_nivel_a/replica_base560` | 18 | 18 | 0 | 0 |
| dbe_video | `clip_bench/b1_gdinobase560_barehead_scene` | 68 | 34 | 34 | 0 |
| dbe_video | `clip_bench/d1_gdinotiny560_edirpair_scene` | 68 | 34 | 34 | 0 |
| dbe_video | `clip_bench/g1_gdinotiny560_v2short_subject` | 68 | 34 | 34 | 0 |
| dbe_video | `clip_bench/h1_gdinotiny560_hybor_scene` | 102 | 68 | 34 | 0 |
| dbe_video | `clip_bench/i1_gdinotiny560_v2short_scene_internet` | 26 | 13 | 13 | 0 |
| dbe_video | `clip_bench/i2_gdinotiny560_v2short_subject_internet` | 26 | 13 | 13 | 0 |
| dbe_video | `clip_bench/r1_gdinotiny560_v2short_scene_s7` | 68 | 34 | 34 | 0 |
| dbe_video | `clip_bench/r2_gdinotiny560_v2short_subject_s7` | 68 | 34 | 34 | 0 |
| dbe_video | `clip_bench/r3_gdinotiny560_v2short_scene_s15` | 68 | 34 | 34 | 0 |
| dbe_video | `clip_bench/r4_gdinotiny560_v2short_subject_s15` | 68 | 34 | 34 | 0 |
| dbe_video | `clip_bench/r5_gdinotiny560_v2short_scene_s26` | 68 | 34 | 34 | 0 |
| dbe_video | `clip_bench/r6_gdinotiny560_v2short_subject_s26` | 68 | 34 | 34 | 0 |
| dbe_video | `clip_bench/t1_gdinotiny560_v2short_scene` | 68 | 34 | 34 | 34 |
| dbe_video | `clip_bench/t2_gdinobase560_v2short_scene` | 68 | 34 | 34 | 0 |
| ebe_realtime | `realtime/bus_live_paridad` | 3 | 1 | 2 | 3 |
| ebe_realtime | `realtime/claqueta_reloj_externo` | 8 | 4 | 4 | 0 |
| ebe_realtime | `realtime/decimado_empirico` | 544 | 0 | 544 | 0 |
| ebe_realtime | `realtime/descarte_irregular` | 76 | 76 | 0 | 0 |
| ebe_realtime | `realtime/frt5_roundtrip_pil` | 23 | 23 | 0 | 0 |
| ebe_realtime | `realtime/g2a_single_host` | 1 | 1 | 0 | 1 |
| ebe_realtime | `realtime/gdino560` | 2 | 2 | 0 | 0 |
| ebe_realtime | `realtime/l0` | 2 | 1 | 1 | 0 |
| ebe_realtime | `realtime/matriz_modelo_fuente` | 24 | 24 | 0 | 0 |
| ebe_realtime | `realtime/regresion_g1_live` | 4 | 2 | 2 | 0 |
| ebe_realtime | `realtime/rodaje_seis_corridas` | 12 | 6 | 6 | 0 |
| ebe_realtime | `realtime/t_alert_notification` | 6 | 3 | 3 | 0 |

## Inventario completo

| Plano | Run | Estado | Resultados / roles |
|---|---|---|---|
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c02_20260805T164236Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c02_20260805T164738Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c02_20260805T165035Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c03_20260805T164236Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c03_20260805T164739Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c03_20260805T165035Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c04_20260805T164237Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c04_20260805T164739Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c04_20260805T165036Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c05_20260805T164237Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c05_20260805T164740Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c05_20260805T165036Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c06_20260805T164238Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c06_20260805T164740Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c06_20260805T165037Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c07_20260805T164238Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c07_20260805T164741Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c07_20260805T165037Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c08_20260805T164239Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c08_20260805T164742Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c08_20260805T165038Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c09_20260805T164239Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c09_20260805T164742Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c09_20260805T165038Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c10_20260805T164240Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c10_20260805T164743Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c10_20260805T165039Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c11_20260805T164241Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c11_20260805T164743Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c11_20260805T165040Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c12_20260805T164241Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c12_20260805T164744Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p1_c12_20260805T165040Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c01_20260805T164242Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c01_20260805T164744Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c01_20260805T165041Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c02_20260805T164242Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c02_20260805T164745Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c02_20260805T165041Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c03_20260805T164243Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c03_20260805T164745Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c03_20260805T165042Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c04_20260805T164243Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c04_20260805T164746Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c04_20260805T165042Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c05_20260805T164244Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c05_20260805T164747Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p2_c05_20260805T165043Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p3_c01_20260805T164244Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p3_c01_20260805T164747Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p3_c01_20260805T165044Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p3_c02_20260805T164245Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p3_c02_20260805T164748Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p3_c02_20260805T165045Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p4_c01_20260805T164245Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p4_c01_20260805T164748Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p4_c01_20260805T165045Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p4_c02_20260805T164246Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p4_c02_20260805T164749Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p4_c02_20260805T165046Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p5_c01_20260805T164247Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p5_c01_20260805T164749Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p5_c01_20260805T165046Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p5_c02_20260805T164247Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p5_c02_20260805T164750Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p5_c02_20260805T165047Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p6_c01_20260805T164248Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p6_c01_20260805T164750Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p6_c01_20260805T165047Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p6_c02_20260805T164248Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p6_c02_20260805T164751Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p6_c02_20260805T165048Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c01_20260805T164249Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c01_20260805T164752Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c01_20260805T165049Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c02_20260805T164250Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c02_20260805T164752Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c02_20260805T165049Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c03_20260805T164250Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c03_20260805T164753Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c03_20260805T165050Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c04_20260805T164251Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c04_20260805T164753Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p7_c04_20260805T165050Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p8_c01_20260805T164251Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p8_c01_20260805T164754Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p8_c01_20260805T165051Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c01_20260805T164252Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c01_20260805T164754Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c01_20260805T165052Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c02_20260805T164253Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c02_20260805T164755Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c02_20260805T165052Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c03_20260805T164253Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c03_20260805T164755Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c03_20260805T165053Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c06_20260805T164254Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c06_20260805T164756Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c06_20260805T165053Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c08_20260805T164254Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c08_20260805T164756Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_scene_a_p9_c08_20260805T165054Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c02_20260805T164255Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c02_20260805T164757Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c02_20260805T165054Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c03_20260805T164255Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c03_20260805T164758Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c03_20260805T165055Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c04_20260805T164256Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c04_20260805T164758Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c04_20260805T165055Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c05_20260805T164257Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c05_20260805T164759Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c05_20260805T165056Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c06_20260805T164257Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c06_20260805T164759Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c06_20260805T165056Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c07_20260805T164258Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c07_20260805T164800Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c07_20260805T165057Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c08_20260805T164258Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c08_20260805T164800Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c08_20260805T165057Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c09_20260805T164259Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c09_20260805T164801Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c09_20260805T165058Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c10_20260805T164259Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c10_20260805T164801Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c10_20260805T165059Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c11_20260805T164300Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c11_20260805T164802Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c11_20260805T165059Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c12_20260805T164300Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c12_20260805T164802Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p1_c12_20260805T165100Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c01_20260805T164301Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c01_20260805T164803Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c01_20260805T165100Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c02_20260805T164302Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c02_20260805T164804Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c02_20260805T165101Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c03_20260805T164302Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c03_20260805T164804Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c03_20260805T165101Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c04_20260805T164303Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c04_20260805T164805Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c04_20260805T165102Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c05_20260805T164303Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c05_20260805T164805Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p2_c05_20260805T165102Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p3_c01_20260805T164304Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p3_c01_20260805T164806Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p3_c01_20260805T165103Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p3_c02_20260805T164304Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p3_c02_20260805T164807Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p3_c02_20260805T165103Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p4_c01_20260805T164305Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p4_c01_20260805T164807Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p4_c01_20260805T165104Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p4_c02_20260805T164305Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p4_c02_20260805T164808Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p4_c02_20260805T165105Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p5_c01_20260805T164306Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p5_c01_20260805T164808Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p5_c01_20260805T165106Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p5_c02_20260805T164307Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p5_c02_20260805T164809Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p5_c02_20260805T165106Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p6_c01_20260805T164307Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p6_c01_20260805T164809Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p6_c01_20260805T165107Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p6_c02_20260805T164308Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p6_c02_20260805T164810Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p6_c02_20260805T165108Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c01_20260805T164308Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c01_20260805T164810Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c01_20260805T165108Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c02_20260805T164309Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c02_20260805T164811Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c02_20260805T165109Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c03_20260805T164309Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c03_20260805T164812Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c03_20260805T165109Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c04_20260805T164310Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c04_20260805T164812Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p7_c04_20260805T165110Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p8_c01_20260805T164311Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p8_c01_20260805T164813Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p8_c01_20260805T165111Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c01_20260805T164312Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c01_20260805T164813Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c01_20260805T165111Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c02_20260805T164312Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c02_20260805T164814Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c02_20260805T165112Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c03_20260805T164313Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c03_20260805T164814Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c03_20260805T165112Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c06_20260805T164313Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c06_20260805T164815Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c06_20260805T165113Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c08_20260805T164314Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c08_20260805T164815Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j12_subject_a_p9_c08_20260805T165114Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c02_20260805T164116Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c02_20260805T164702Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c02_20260805T164956Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c03_20260805T164116Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c03_20260805T164703Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c03_20260805T164956Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c04_20260805T164117Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c04_20260805T164704Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c04_20260805T164957Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c05_20260805T164117Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c05_20260805T164704Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c05_20260805T164957Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c06_20260805T164118Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c06_20260805T164705Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c06_20260805T164958Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c07_20260805T164119Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c07_20260805T164953Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c07_20260805T164958Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c08_20260805T164119Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c08_20260805T164705Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c08_20260805T164959Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c09_20260805T164120Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c09_20260805T164954Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c09_20260805T165000Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c10_20260805T164120Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c10_20260805T164706Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c10_20260805T165000Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c11_20260805T164121Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c11_20260805T164706Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c11_20260805T165001Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c12_20260805T164122Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c12_20260805T164707Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p1_c12_20260805T165001Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c01_20260805T164122Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c01_20260805T164707Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c01_20260805T165002Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c02_20260805T164123Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c02_20260805T164708Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c02_20260805T165002Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c03_20260805T164123Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c03_20260805T164709Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c03_20260805T165003Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c04_20260805T164124Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c04_20260805T164709Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c04_20260805T165003Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c05_20260805T164124Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c05_20260805T164710Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p2_c05_20260805T165004Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p3_c01_20260805T164125Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p3_c01_20260805T164710Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p3_c01_20260805T165005Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p3_c02_20260805T164125Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p3_c02_20260805T164711Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p3_c02_20260805T165005Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p4_c01_20260805T164126Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p4_c01_20260805T164711Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p4_c01_20260805T165006Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p4_c02_20260805T164126Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p4_c02_20260805T164712Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p4_c02_20260805T165006Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p5_c01_20260805T164127Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p5_c01_20260805T164712Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p5_c01_20260805T165007Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p5_c02_20260805T164128Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p5_c02_20260805T164713Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p5_c02_20260805T165007Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p6_c01_20260805T164128Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p6_c01_20260805T164713Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p6_c01_20260805T165008Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p6_c02_20260805T164129Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p6_c02_20260805T164714Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p6_c02_20260805T165008Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c01_20260805T164129Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c01_20260805T164715Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c01_20260805T165009Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c02_20260805T164130Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c02_20260805T164715Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c02_20260805T165010Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c03_20260805T164130Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c03_20260805T164716Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c03_20260805T165010Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c04_20260805T164131Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c04_20260805T164716Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p7_c04_20260805T165011Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p8_c01_20260805T164132Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p8_c01_20260805T164717Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p8_c01_20260805T165011Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c01_20260805T164132Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c01_20260805T164717Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c01_20260805T165012Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c02_20260805T164133Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c02_20260805T164718Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c02_20260805T165012Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c03_20260805T164133Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c03_20260805T164719Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c03_20260805T165013Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c06_20260805T164134Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c06_20260805T164719Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c06_20260805T165013Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c08_20260805T164134Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c08_20260805T164720Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_scene_a_p9_c08_20260805T165014Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c02_20260805T164135Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c02_20260805T164720Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c02_20260805T165014Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c03_20260805T164136Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c03_20260805T164721Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c03_20260805T165015Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c04_20260805T164137Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c04_20260805T164721Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c04_20260805T165015Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c05_20260805T164137Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c05_20260805T164722Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c05_20260805T165016Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c06_20260805T164138Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c06_20260805T164723Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c06_20260805T165017Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c07_20260805T164139Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c07_20260805T164954Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c07_20260805T165017Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c08_20260805T164139Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c08_20260805T164723Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c08_20260805T165018Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c09_20260805T164140Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c09_20260805T164955Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c09_20260805T165018Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c10_20260805T164140Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c10_20260805T164724Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c10_20260805T165019Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c11_20260805T164141Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c11_20260805T164724Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c11_20260805T165019Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c12_20260805T164142Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c12_20260805T164725Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p1_c12_20260805T165020Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c01_20260805T164142Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c01_20260805T164725Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c01_20260805T165020Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c02_20260805T164143Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c02_20260805T164726Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c02_20260805T165021Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c03_20260805T164143Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c03_20260805T164726Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c03_20260805T165021Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c04_20260805T164144Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c04_20260805T164727Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c04_20260805T165022Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c05_20260805T164145Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c05_20260805T164728Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p2_c05_20260805T165023Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p3_c01_20260805T164145Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p3_c01_20260805T164728Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p3_c01_20260805T165023Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p3_c02_20260805T164146Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p3_c02_20260805T164729Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p3_c02_20260805T165024Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p4_c01_20260805T164146Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p4_c01_20260805T164729Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p4_c01_20260805T165024Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p4_c02_20260805T164147Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p4_c02_20260805T164730Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p4_c02_20260805T165025Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p5_c01_20260805T164147Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p5_c01_20260805T164730Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p5_c01_20260805T165025Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p5_c02_20260805T164148Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p5_c02_20260805T164731Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p5_c02_20260805T165026Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p6_c01_20260805T164149Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p6_c01_20260805T164732Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p6_c01_20260805T165027Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p6_c02_20260805T164150Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p6_c02_20260805T164732Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p6_c02_20260805T165027Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c01_20260805T164150Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c01_20260805T164733Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c01_20260805T165028Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c02_20260805T164151Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c02_20260805T164733Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c02_20260805T165028Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c03_20260805T164151Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c03_20260805T164734Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c03_20260805T165029Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c04_20260805T164152Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c04_20260805T164734Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p7_c04_20260805T165030Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p8_c01_20260805T164153Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p8_c01_20260805T164735Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p8_c01_20260805T165031Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c01_20260805T164153Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c01_20260805T164736Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c01_20260805T165031Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c02_20260805T164154Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c02_20260805T164736Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c02_20260805T165032Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c03_20260805T164154Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c03_20260805T164737Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c03_20260805T165033Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c06_20260805T164155Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c06_20260805T164737Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c06_20260805T165034Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c08_20260805T164155Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c08_20260805T164738Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_j7_subject_a_p9_c08_20260805T165034Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c02_20260805T164156Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c03_20260805T164156Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c04_20260805T164157Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c05_20260805T164158Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c06_20260805T164158Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c07_20260805T164159Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c08_20260805T164159Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c09_20260805T164200Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c10_20260805T164200Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c11_20260805T164201Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p1_c12_20260805T164201Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p2_c01_20260805T164202Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p2_c02_20260805T164202Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p2_c03_20260805T164203Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p2_c04_20260805T164204Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p2_c05_20260805T164204Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p3_c01_20260805T164205Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p3_c02_20260805T164205Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p4_c01_20260805T164206Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p4_c02_20260805T164206Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p5_c01_20260805T164207Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p5_c02_20260805T164207Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p6_c01_20260805T164208Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p6_c02_20260805T164209Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p7_c01_20260805T164209Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p7_c02_20260805T164210Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p7_c03_20260805T164210Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p7_c04_20260805T164211Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p8_c01_20260805T164211Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p9_c01_20260805T164212Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p9_c02_20260805T164212Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p9_c03_20260805T164213Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p9_c06_20260805T164213Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_scene_a_p9_c08_20260805T164214Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c02_20260805T164215Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c03_20260805T164215Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c04_20260805T164216Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c05_20260805T164217Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c06_20260805T164217Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c07_20260805T164218Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c08_20260805T164219Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c09_20260805T164220Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c10_20260805T164221Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c11_20260805T164221Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p1_c12_20260805T164222Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p2_c01_20260805T164222Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p2_c02_20260805T164223Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p2_c03_20260805T164223Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p2_c04_20260805T164224Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p2_c05_20260805T164225Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p3_c01_20260805T164225Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p3_c02_20260805T164226Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p4_c01_20260805T164226Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p4_c02_20260805T164227Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p5_c01_20260805T164227Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p5_c02_20260805T164228Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p6_c01_20260805T164229Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p6_c02_20260805T164229Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p7_c01_20260805T164230Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p7_c02_20260805T164230Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p7_c03_20260805T164231Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p7_c04_20260805T164232Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p8_c01_20260805T164233Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p9_c01_20260805T164233Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p9_c02_20260805T164234Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p9_c03_20260805T164234Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p9_c06_20260805T164235Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s12_subject_a_p9_c08_20260805T164235Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c02_20260805T164010Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c03_20260805T164037Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c04_20260805T164038Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c05_20260805T164038Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c06_20260805T164039Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c07_20260805T164039Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c08_20260805T164040Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c09_20260805T164040Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c10_20260805T164041Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c11_20260805T164042Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p1_c12_20260805T164042Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p2_c01_20260805T164043Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p2_c02_20260805T164043Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p2_c03_20260805T164044Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p2_c04_20260805T164044Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p2_c05_20260805T164045Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p3_c01_20260805T164046Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p3_c02_20260805T164046Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p4_c01_20260805T164047Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p4_c02_20260805T164048Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p5_c01_20260805T164048Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p5_c02_20260805T164049Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p6_c01_20260805T164050Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p6_c02_20260805T164050Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p7_c01_20260805T164051Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p7_c02_20260805T164052Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p7_c03_20260805T164052Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p7_c04_20260805T164053Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p8_c01_20260805T164053Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p9_c01_20260805T164054Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p9_c02_20260805T164054Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p9_c03_20260805T164055Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p9_c06_20260805T164056Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_scene_a_p9_c08_20260805T164056Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c02_20260805T164011Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c03_20260805T164057Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c04_20260805T164057Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c05_20260805T164058Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c06_20260805T164059Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c07_20260805T164059Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c08_20260805T164100Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c09_20260805T164100Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c10_20260805T164101Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c11_20260805T164101Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p1_c12_20260805T164102Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p2_c01_20260805T164103Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p2_c02_20260805T164103Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p2_c03_20260805T164104Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p2_c04_20260805T164104Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p2_c05_20260805T164105Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p3_c01_20260805T164105Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p3_c02_20260805T164106Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p4_c01_20260805T164106Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p4_c02_20260805T164107Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p5_c01_20260805T164108Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p5_c02_20260805T164108Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p6_c01_20260805T164109Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p6_c02_20260805T164110Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p7_c01_20260805T164110Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p7_c02_20260805T164111Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p7_c03_20260805T164111Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p7_c04_20260805T164112Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p8_c01_20260805T164112Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p9_c01_20260805T164113Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p9_c02_20260805T164114Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p9_c03_20260805T164114Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p9_c06_20260805T164115Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/c101_s7dec_subject_a_p9_c08_20260805T164115Z/` | `copied` | `realtime/decimado_empirico` (control_replay_empirico) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c02_20260804T170741Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c03_20260804T171011Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c04_20260804T171344Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c05_20260804T171558Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c06_20260804T171751Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c07_20260804T171926Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c08_20260804T172122Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c09_20260804T172315Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c10_20260804T172526Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c11_20260804T172726Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p1_c12_20260804T172921Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p2_c01_20260804T173209Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p2_c02_20260804T173502Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p2_c03_20260804T173756Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p2_c04_20260804T174110Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p2_c05_20260804T174410Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p3_c01_20260804T174535Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p3_c02_20260804T174701Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p4_c01_20260804T174919Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p4_c02_20260804T175144Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p5_c01_20260804T175444Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p5_c02_20260804T175846Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p6_c01_20260804T180204Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p6_c02_20260804T180622Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p7_c01_20260804T180910Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p7_c02_20260804T181145Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p7_c03_20260804T181417Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p7_c04_20260804T181649Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p8_c01_20260804T182024Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p9_c01_20260804T182226Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p9_c02_20260804T182423Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p9_c03_20260804T182613Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p9_c06_20260804T182806Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_b1_barehead_a_p9_c08_20260804T182951Z/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c02_20260803T211742Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c02_20260804T020403Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c03_20260803T211910Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c03_20260804T020550Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c04_20260803T212123Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c04_20260804T020814Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c05_20260803T212256Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c05_20260804T020955Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c06_20260803T212447Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c06_20260804T021200Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c07_20260803T212617Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c07_20260804T021355Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c08_20260803T212814Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c08_20260804T021626Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c09_20260803T212955Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c09_20260804T021850Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c10_20260803T213152Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c10_20260804T022233Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c11_20260803T213336Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c11_20260804T022620Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p1_c12_20260803T213519Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p1_c12_20260804T023106Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p2_c01_20260803T213830Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p2_c01_20260804T023855Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p2_c02_20260803T214123Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p2_c02_20260804T024957Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p2_c03_20260803T214358Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p2_c03_20260804T025253Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p2_c04_20260803T214657Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p2_c04_20260804T025608Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p2_c05_20260803T214944Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p2_c05_20260804T025910Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p3_c01_20260803T215103Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p3_c01_20260804T030039Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p3_c02_20260803T215222Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p3_c02_20260804T030206Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p4_c01_20260803T215430Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p4_c01_20260804T030423Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p4_c02_20260803T215653Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p4_c02_20260804T030648Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p5_c01_20260803T215948Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p5_c01_20260804T030949Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p5_c02_20260803T220355Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p5_c02_20260804T031352Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p6_c01_20260803T220702Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p6_c01_20260804T031712Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p6_c02_20260803T221101Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p6_c02_20260804T032132Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p7_c01_20260803T221332Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p7_c01_20260804T032419Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p7_c02_20260803T221630Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p7_c02_20260804T032654Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p7_c03_20260803T221851Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p7_c03_20260804T032925Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p7_c04_20260803T222144Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p7_c04_20260804T033156Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p8_c01_20260803T222531Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p8_c01_20260804T033537Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p9_c01_20260803T222752Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p9_c01_20260804T033742Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p9_c02_20260803T222951Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p9_c02_20260804T033941Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p9_c03_20260803T223139Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p9_c03_20260804T034130Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p9_c06_20260803T223322Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p9_c06_20260804T034322Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--control_bench_rodaje_a_p9_c08_20260803T223501Z/` | `archived_only` | `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_bench_rodaje_a_p9_c08_20260804T034507Z/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c02_20260804T060925Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c03_20260804T061100Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c04_20260804T152247Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c05_20260804T152418Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c06_20260804T152558Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c07_20260804T152721Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c08_20260804T152858Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c09_20260804T153036Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c10_20260804T153231Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c11_20260804T153420Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p1_c12_20260804T153604Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p2_c01_20260804T153831Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p2_c02_20260804T154108Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p2_c03_20260804T154341Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p2_c04_20260804T154634Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p2_c05_20260804T154914Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p3_c01_20260804T155029Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p3_c02_20260804T155144Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p4_c01_20260804T155343Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p4_c02_20260804T155549Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p5_c01_20260804T155826Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p5_c02_20260804T160157Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p6_c01_20260804T160450Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p6_c02_20260804T160835Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p7_c01_20260804T161059Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p7_c02_20260804T161313Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p7_c03_20260804T161522Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p7_c04_20260804T161733Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p8_c01_20260804T162044Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p9_c01_20260804T162231Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p9_c02_20260804T162414Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p9_c03_20260804T162549Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p9_c06_20260804T162728Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_d1_edir_a_p9_c08_20260804T162905Z/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_ebe_p1_live_20260725T201020Z_8dc1c2/` | `copied` | `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| control-plane | `evidence-runs/artifacts/control-plane/control_ebe_p2_live_20260725T201145Z_caacb3/` | `copied` | `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| control-plane | `evidence-runs/artifacts/control-plane/control_ebe_p3_live_20260725T201247Z_c246e1/` | `copied` | `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c02_20260804T190710Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c03_20260804T190710Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c04_20260804T190711Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c05_20260804T190712Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c06_20260804T190712Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c07_20260804T190713Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c08_20260804T190714Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c09_20260804T190714Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c10_20260804T190715Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c11_20260804T190716Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p1_c12_20260804T190717Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p2_c01_20260804T190717Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p2_c02_20260804T190718Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p2_c03_20260804T190719Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p2_c04_20260804T190720Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p2_c05_20260804T190720Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p3_c01_20260804T190721Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p3_c02_20260804T190722Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p4_c01_20260804T190722Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p4_c02_20260804T190723Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p5_c01_20260804T190724Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p5_c02_20260804T190725Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p6_c01_20260804T190725Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p6_c02_20260804T190726Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p7_c01_20260804T190727Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p7_c02_20260804T190728Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p7_c03_20260804T190729Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p7_c04_20260804T190730Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p8_c01_20260804T190730Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p9_c01_20260804T190731Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p9_c02_20260804T190732Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p9_c03_20260804T190732Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p9_c06_20260804T190733Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_g1_subject_a_p9_c08_20260804T190734Z/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c02_20260804T165142Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c03_20260804T165143Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c04_20260804T165143Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c05_20260804T165144Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c06_20260804T165145Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c07_20260804T165146Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c08_20260804T165146Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c09_20260804T165147Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c10_20260804T165148Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c11_20260804T165148Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p1_c12_20260804T165149Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p2_c01_20260804T165150Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p2_c02_20260804T165151Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p2_c03_20260804T165151Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p2_c04_20260804T165152Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p2_c05_20260804T165153Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p3_c01_20260804T165154Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p3_c02_20260804T165154Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p4_c01_20260804T165155Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p4_c02_20260804T165156Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p5_c01_20260804T165156Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p5_c02_20260804T165157Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p6_c01_20260804T165158Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p6_c02_20260804T165159Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p7_c01_20260804T165200Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p7_c02_20260804T165201Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p7_c03_20260804T165202Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p7_c04_20260804T165202Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p8_c01_20260804T165203Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p9_c01_20260804T165204Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p9_c02_20260804T165205Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p9_c03_20260804T165205Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p9_c06_20260804T165206Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_h1_hybor_a_p9_c08_20260804T165207Z/` | `copied` | `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v01_c01_20260809T053738Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v01_c02_20260809T053955Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v02_c01_20260809T054324Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v03_c01_20260809T054457Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v03_c02_20260809T055218Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v04_c01_20260809T055342Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v04_c02_20260809T055611Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v04_c03_20260809T055910Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v05_c01_20260809T060656Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v06_c01_20260809T063637Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v07_c01_20260809T063843Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v09_c01_20260809T064154Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_scene_v10_c01_20260809T064603Z/` | `copied` | `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v01_c01_20260809T064608Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v01_c02_20260809T064609Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v02_c01_20260809T064611Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v03_c01_20260809T064612Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v03_c02_20260809T064613Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v04_c01_20260809T064614Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v04_c02_20260809T064615Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v04_c03_20260809T064616Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v05_c01_20260809T064618Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v06_c01_20260809T064629Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v07_c01_20260809T064640Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v09_c01_20260809T064642Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_internet_subject_v10_c01_20260809T064644Z/` | `copied` | `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_live_cr01_cr02_20260723T024608Z_7e0673/` | `copied` | `realtime/l0` (ensayo_ebe_1a1) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c02_20260805T035118Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c03_20260805T035126Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c04_20260805T035139Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c05_20260805T035147Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c06_20260805T035158Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c07_20260805T035207Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c08_20260805T035217Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c09_20260805T035228Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c10_20260805T035240Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c11_20260805T035251Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p1_c12_20260805T035301Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p2_c01_20260805T035316Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p2_c02_20260805T035331Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p2_c03_20260805T035347Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p2_c04_20260805T035404Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p2_c05_20260805T035420Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p3_c01_20260805T035429Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p3_c02_20260805T035437Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p4_c01_20260805T035450Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p4_c02_20260805T035503Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p5_c01_20260805T035519Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p5_c02_20260805T035540Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p6_c01_20260805T035556Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p6_c02_20260805T035617Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p7_c01_20260805T035632Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p7_c02_20260805T035646Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p7_c03_20260805T035701Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p7_c04_20260805T035713Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p8_c01_20260805T035732Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p9_c01_20260805T035743Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p9_c02_20260805T035755Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p9_c03_20260805T035806Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p9_c06_20260805T035816Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_a_p9_c08_20260805T035827Z/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c02_20260805T040438Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c03_20260805T040439Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c04_20260805T040440Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c05_20260805T040440Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c06_20260805T040441Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c07_20260805T040441Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c08_20260805T040442Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c09_20260805T040442Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c10_20260805T040443Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c11_20260805T040443Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p1_c12_20260805T040444Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p2_c01_20260805T040444Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p2_c02_20260805T040445Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p2_c03_20260805T040445Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p2_c04_20260805T040446Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p2_c05_20260805T040446Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p3_c01_20260805T040447Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p3_c02_20260805T040447Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p4_c01_20260805T040448Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p4_c02_20260805T040448Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p5_c01_20260805T040449Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p5_c02_20260805T040449Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p6_c01_20260805T040450Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p6_c02_20260805T040450Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p7_c01_20260805T040451Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p7_c02_20260805T040451Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p7_c03_20260805T040452Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p7_c04_20260805T040452Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p8_c01_20260805T040453Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p9_c01_20260805T040453Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p9_c02_20260805T040454Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p9_c03_20260805T040454Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p9_c06_20260805T040455Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s15_subject_a_p9_c08_20260805T040455Z/` | `copied` | `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c02_20260805T035850Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c03_20260805T035859Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c04_20260805T035910Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c05_20260805T035916Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c06_20260805T035925Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c07_20260805T035931Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c08_20260805T035940Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c09_20260805T035949Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c10_20260805T035957Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c11_20260805T040006Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p1_c12_20260805T040015Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p2_c01_20260805T040027Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p2_c02_20260805T040040Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p2_c03_20260805T040052Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p2_c04_20260805T040105Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p2_c05_20260805T040117Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p3_c01_20260805T040124Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p3_c02_20260805T040131Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p4_c01_20260805T040141Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p4_c02_20260805T040152Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p5_c01_20260805T040204Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p5_c02_20260805T040219Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p6_c01_20260805T040231Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p6_c02_20260805T040246Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p7_c01_20260805T040257Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p7_c02_20260805T040307Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p7_c03_20260805T040318Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p7_c04_20260805T040326Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p8_c01_20260805T040339Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p9_c01_20260805T040347Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p9_c02_20260805T040356Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p9_c03_20260805T040404Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p9_c06_20260805T040413Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_a_p9_c08_20260805T040419Z/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c02_20260805T040456Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c03_20260805T040456Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c04_20260805T040457Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c05_20260805T040457Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c06_20260805T040458Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c07_20260805T040458Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c08_20260805T040459Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c09_20260805T040459Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c10_20260805T040500Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c11_20260805T040500Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p1_c12_20260805T040501Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p2_c01_20260805T040501Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p2_c02_20260805T040502Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p2_c03_20260805T040502Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p2_c04_20260805T040503Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p2_c05_20260805T040503Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p3_c01_20260805T040504Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p3_c02_20260805T040504Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p4_c01_20260805T040505Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p4_c02_20260805T040505Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p5_c01_20260805T040506Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p5_c02_20260805T040506Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p6_c01_20260805T040507Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p6_c02_20260805T040507Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p7_c01_20260805T040508Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p7_c02_20260805T040508Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p7_c03_20260805T040509Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p7_c04_20260805T040509Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p8_c01_20260805T040510Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p9_c01_20260805T040510Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p9_c02_20260805T040511Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p9_c03_20260805T040511Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p9_c06_20260805T040512Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s26_subject_a_p9_c08_20260805T040512Z/` | `copied` | `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c02_20260805T033742Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c03_20260805T033759Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c04_20260805T033824Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c05_20260805T033842Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c06_20260805T033903Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c07_20260805T033921Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c08_20260805T033940Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c09_20260805T034001Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c10_20260805T034025Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c11_20260805T034046Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p1_c12_20260805T034106Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p2_c01_20260805T034137Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p2_c02_20260805T034208Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p2_c03_20260805T034239Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p2_c04_20260805T034311Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p2_c05_20260805T034342Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p3_c01_20260805T034358Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p3_c02_20260805T034413Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p4_c01_20260805T034436Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p4_c02_20260805T034458Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p5_c01_20260805T034527Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p5_c02_20260805T034605Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p6_c01_20260805T034636Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p6_c02_20260805T034717Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p7_c01_20260805T034743Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p7_c02_20260805T034808Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p7_c03_20260805T034833Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p7_c04_20260805T034857Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p8_c01_20260805T034932Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p9_c01_20260805T034951Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p9_c02_20260805T035009Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p9_c03_20260805T035028Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p9_c06_20260805T035046Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_a_p9_c08_20260805T035103Z/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c02_20260805T040420Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c03_20260805T040420Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c04_20260805T040421Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c05_20260805T040421Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c06_20260805T040422Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c07_20260805T040422Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c08_20260805T040423Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c09_20260805T040423Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c10_20260805T040424Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c11_20260805T040424Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p1_c12_20260805T040425Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p2_c01_20260805T040425Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p2_c02_20260805T040426Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p2_c03_20260805T040427Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p2_c04_20260805T040427Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p2_c05_20260805T040428Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p3_c01_20260805T040428Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p3_c02_20260805T040429Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p4_c01_20260805T040429Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p4_c02_20260805T040430Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p5_c01_20260805T040430Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p5_c02_20260805T040431Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p6_c01_20260805T040432Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p6_c02_20260805T040432Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p7_c01_20260805T040433Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p7_c02_20260805T040433Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p7_c03_20260805T040434Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p7_c04_20260805T040435Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p8_c01_20260805T040435Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p9_c01_20260805T040436Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p9_c02_20260805T040436Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p9_c03_20260805T040437Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p9_c06_20260805T040437Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_rt_s7_subject_a_p9_c08_20260805T040438Z/` | `copied` | `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_control) |
| control-plane | `evidence-runs/artifacts/control-plane/control_talert_integrated_a_p1_c08_20260813T051703Z_21e369/` | `copied` | `realtime/t_alert_notification` (validacion_integrada_distribucion) |
| control-plane | `evidence-runs/artifacts/control-plane/control_talert_integrated_a_p1_c08_20260813T051718Z_362334/` | `copied` | `realtime/t_alert_notification` (validacion_integrada_distribucion) |
| control-plane | `evidence-runs/artifacts/control-plane/control_talert_integrated_a_p1_c08_20260813T051736Z_200a27/` | `copied` | `realtime/t_alert_notification` (validacion_integrada_distribucion) |
| control-plane | `evidence-runs/artifacts/control-plane/control_yoloe_p1_live_20260725T201820Z_2a56b5/` | `copied` | `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| control-plane | `evidence-runs/artifacts/control-plane/control_yoloe_p2_live_20260725T201916Z_b5cc5b/` | `copied` | `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| control-plane | `evidence-runs/artifacts/control-plane/control_yoloe_p3_live_20260725T202012Z_fa1c9e/` | `copied` | `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--e2e_live_control/` | `archived_only` | `realtime/bus_live_paridad` (control_live_y_replay) |
| control-plane | `evidence-runs/artifacts/archived-only/control-plane--e2e_replay_control/` | `archived_only` | `realtime/bus_live_paridad` (control_live_y_replay) |
| control-plane | `evidence-runs/artifacts/control-plane/smoke_claqueta_20260805T171426Z_cada33/` | `copied` | `realtime/claqueta_reloj_externo` (claqueta_y_guards_negativos) |
| control-plane | `evidence-runs/artifacts/control-plane/smoke_claqueta_20260805T172632Z_fd7b16/` | `copied` | `realtime/claqueta_reloj_externo` (claqueta_y_guards_negativos) |
| control-plane | `evidence-runs/artifacts/control-plane/smoke_claqueta_20260805T173014Z_843122/` | `copied` | `realtime/claqueta_reloj_externo` (claqueta_y_guards_negativos) |
| control-plane | `evidence-runs/artifacts/control-plane/smoke_claqueta_20260805T173350Z_b9c64e/` | `copied` | `realtime/claqueta_reloj_externo` (claqueta_y_guards_negativos) |
| control-plane | `evidence-runs/artifacts/control-plane/smoke_ebe_a_20260805T003533Z_1593d8/` | `copied` | `realtime/regresion_g1_live` (smoke_ebe_post_cambios) |
| control-plane | `evidence-runs/artifacts/control-plane/smoke_ebe_b_20260805T003713Z_ff0134/` | `copied` | `realtime/regresion_g1_live` (smoke_ebe_post_cambios) |
| media-plane | `evidence-runs/artifacts/archived-only/media-plane--run_20260709_163954_dbe_grounding_dino_051ede/` | `archived_only` | `bench_imagenes/modelos_crudos` (benchmark_modelos) |
| media-plane | `evidence-runs/artifacts/archived-only/media-plane--run_20260709_164055_dbe_grounding_dino_6d555e/` | `archived_only` | `bench_imagenes/modelos_crudos` (benchmark_modelos) |
| media-plane | `evidence-runs/artifacts/archived-only/media-plane--run_20260709_164157_dbe_yoloe_63052a/` | `archived_only` | `bench_imagenes/modelos_crudos` (benchmark_modelos) |
| media-plane | `evidence-runs/artifacts/archived-only/media-plane--run_20260709_164244_dbe_yoloe_248407/` | `archived_only` | `bench_imagenes/modelos_crudos` (benchmark_modelos) |
| media-plane | `evidence-runs/artifacts/archived-only/media-plane--run_20260709_164330_dbe_yoloe_574ee2/` | `archived_only` | `bench_imagenes/modelos_crudos` (benchmark_modelos) |
| media-plane | `evidence-runs/artifacts/archived-only/media-plane--run_20260709_164447_dbe_yoloe_a15cbe/` | `archived_only` | `bench_imagenes/modelos_crudos` (benchmark_modelos) |
| media-plane | `evidence-runs/artifacts/archived-only/media-plane--run_20260710_062654_dbe_mock_757a73/` | `archived_only` | `realtime/bus_live_paridad` (media_live_e2e) |
| media-plane | `evidence-runs/artifacts/archived-only/media-plane--run_20260710_144331_dbe_mock_47e4b2/` | `archived_only` | `realtime/g2a_single_host` (instrumentacion_g2a) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_012730_dbe_yoloe_9abb7e/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_012741_dbe_yoloe_9f50cc/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_012752_dbe_yoloe_c066e6/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_012815_dbe_yoloe_d6a6d6/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_012904_dbe_yoloe_4b7a63/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_012915_dbe_yoloe_40104c/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_012926_dbe_yoloe_ebe945/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_012950_dbe_yoloe_2f6c51/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013041_dbe_yoloe_45abd1/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013053_dbe_yoloe_e29e95/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013104_dbe_yoloe_7f5546/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013127_dbe_yoloe_282cbf/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013243_dbe_yoloe_50f230/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013254_dbe_yoloe_f7c397/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013305_dbe_yoloe_5aceca/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013328_dbe_yoloe_48ea16/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013411_dbe_grounding_dino_440abb/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013422_dbe_grounding_dino_ff2d1d/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013434_dbe_grounding_dino_06c5b3/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013457_dbe_grounding_dino_78ac52/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013540_dbe_grounding_dino_b71f54/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013551_dbe_grounding_dino_b9e434/` | `copied` | `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013602_dbe_grounding_dino_869833/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_013626_dbe_grounding_dino_cb725c/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/matriz_modelo_fuente` (benchmark_realtime) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_015241_dbe_yoloe_d43dc5/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_015304_dbe_yoloe_017e19/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_020952_dbe_grounding_dino_de0bae/` | `copied` | `bench_imagenes/gdino560` (contraste_resolucion); `realtime/gdino560` (contraste_resolucion) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_021021_dbe_grounding_dino_120bf5/` | `copied` | `bench_imagenes/gdino560` (contraste_resolucion); `realtime/gdino560` (contraste_resolucion) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023108_dbe_yoloe_5fb53c/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023118_dbe_yoloe_685fc4/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023147_dbe_yoloe_affeb2/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023157_dbe_yoloe_fea98c/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023227_dbe_yoloe_d9bac1/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023237_dbe_yoloe_46f9be/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023338_dbe_yoloe_a06d0e/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023348_dbe_yoloe_843f74/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023420_dbe_grounding_dino_e44f11/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023440_dbe_grounding_dino_8819f7/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023517_dbe_grounding_dino_07105b/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023532_dbe_grounding_dino_8d528e/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023611_dbe_grounding_dino_4d9dcd/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023631_dbe_grounding_dino_89c787/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023713_dbe_grounding_dino_735826/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023728_dbe_grounding_dino_2ac334/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023804_dbe_grounding_dino_a07093/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023824_dbe_grounding_dino_50e7a4/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_023904_dbe_grounding_dino_173aa4/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_024014_dbe_grounding_dino_0bd288/` | `copied` | `bench_imagenes/seleccion_s1` (seleccion_modelos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_024636_dbe_grounding_dino_d4b938/` | `copied` | `realtime/l0` (ensayo_ebe_1a1) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_035251_dbe_grounding_dino_0225e1/` | `copied` | `bench_imagenes/confirmacion_b5` (confirmacion_estratos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_041205_dbe_grounding_dino_f91bed/` | `copied` | `bench_imagenes/confirmacion_b5` (confirmacion_estratos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_041634_dbe_grounding_dino_a86693/` | `copied` | `bench_imagenes/confirmacion_b5` (confirmacion_estratos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_043046_dbe_grounding_dino_cc967f/` | `copied` | `bench_imagenes/confirmacion_b5` (confirmacion_estratos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_135128_dbe_yoloe_ce6f98/` | `copied` | `bench_imagenes/confirmacion_b5` (confirmacion_estratos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_140220_dbe_yoloe_965857/` | `copied` | `bench_imagenes/confirmacion_b5` (confirmacion_estratos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_213421_dbe_grounding_dino_d2b397/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_214059_dbe_grounding_dino_ffe69a/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_214234_dbe_grounding_dino_6d0a5a/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260723_215516_dbe_grounding_dino_0d0abb/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_133342_dbe_grounding_dino_9463ea/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_154742_dbe_grounding_dino_96116b/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_175051_dbe_grounding_dino_5be0c9/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_175846_dbe_grounding_dino_a06c51/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_183026_dbe_grounding_dino_7c72c9/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_192138_dbe_grounding_dino_2bb893/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_194332_dbe_grounding_dino_b3aa92/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_195420_dbe_grounding_dino_7cf932/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_201020_dbe_grounding_dino_0ca90e/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_201145_dbe_grounding_dino_0eb1fd/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_201247_dbe_grounding_dino_12394a/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_201820_dbe_yoloe_210d40/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_201916_dbe_yoloe_73535e/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260725_202012_dbe_yoloe_e2bfe1/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/rodaje_seis_corridas` (rodaje_ebe_final) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_041353_dbe_grounding_dino_23683e/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_041440_dbe_grounding_dino_e7eae1/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_041531_dbe_grounding_dino_205a44/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_041624_dbe_grounding_dino_9eb4e6/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_041717_dbe_grounding_dino_dab6f8/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_041809_dbe_grounding_dino_675ea6/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_041905_dbe_grounding_dino_63b61e/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_041957_dbe_grounding_dino_21e398/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_042049_dbe_grounding_dino_0bbac3/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_042141_dbe_grounding_dino_c041a3/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_042233_dbe_grounding_dino_26c547/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_042324_dbe_grounding_dino_82b0eb/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_042416_dbe_grounding_dino_b0d01d/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_042508_dbe_grounding_dino_31af3f/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_042600_dbe_grounding_dino_aab369/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_042653_dbe_grounding_dino_bfe8ea/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_044110_dbe_grounding_dino_3d3d13/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_050005_dbe_grounding_dino_9fddb7/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_050205_dbe_grounding_dino_29b0bf/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_050406_dbe_grounding_dino_4e813c/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_050604_dbe_grounding_dino_448724/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_051002_dbe_grounding_dino_e0a58e/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_051210_dbe_grounding_dino_78baf6/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_051319_dbe_grounding_dino_a299c0/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_051428_dbe_grounding_dino_14dd83/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_051723_dbe_grounding_dino_47c2b6/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_051832_dbe_grounding_dino_496f6c/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_051941_dbe_grounding_dino_1c9ce7/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_222424_dbe_grounding_dino_599d5b/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_223425_dbe_grounding_dino_33563c/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_223648_dbe_grounding_dino_de5768/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_223921_dbe_grounding_dino_f8820f/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_224146_dbe_grounding_dino_ec021b/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_224425_dbe_grounding_dino_421cc5/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_224650_dbe_grounding_dino_0f76ca/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_224910_dbe_grounding_dino_b59fe1/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260727_225143_dbe_grounding_dino_258401/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_001328_dbe_grounding_dino_ea3470/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_001544_dbe_grounding_dino_0e017f/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_001757_dbe_grounding_dino_e92a6a/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_002010_dbe_grounding_dino_e3d553/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_002223_dbe_grounding_dino_f27649/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_002440_dbe_grounding_dino_5eb4c0/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_002653_dbe_grounding_dino_966269/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_002906_dbe_grounding_dino_86c4e3/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_003207_dbe_grounding_dino_e60e13/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_003422_dbe_grounding_dino_d98693/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_003635_dbe_grounding_dino_0c7eb7/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_003848_dbe_grounding_dino_c5a2d9/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_004101_dbe_grounding_dino_a8dda4/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_004318_dbe_grounding_dino_4afc44/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_004538_dbe_grounding_dino_fa386c/` | `copied` | `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260728_004753_dbe_grounding_dino_5fd207/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/frt5_roundtrip_pil` (bloques_ab) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_211225_dbe_grounding_dino_1e06f3/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_211742_dbe_grounding_dino_deab2e/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_211911_dbe_grounding_dino_2bf142/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_212124_dbe_grounding_dino_a5c044/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_212256_dbe_grounding_dino_05a719/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_212447_dbe_grounding_dino_b7b892/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_212618_dbe_grounding_dino_830803/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_212815_dbe_grounding_dino_3ba937/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_212955_dbe_grounding_dino_5befaa/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_213152_dbe_grounding_dino_572437/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_213337_dbe_grounding_dino_26ede2/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_213520_dbe_grounding_dino_16be26/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_213831_dbe_grounding_dino_4772d5/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_214124_dbe_grounding_dino_804784/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_214359_dbe_grounding_dino_f96ccd/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_214658_dbe_grounding_dino_285484/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_214944_dbe_grounding_dino_a1a188/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_215103_dbe_grounding_dino_8b44b7/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_215222_dbe_grounding_dino_e589f1/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_215431_dbe_grounding_dino_9cdb35/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_215654_dbe_grounding_dino_edcc9d/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_215949_dbe_grounding_dino_829648/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_220356_dbe_grounding_dino_df2127/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_220703_dbe_grounding_dino_9b798c/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_221102_dbe_grounding_dino_b3e9db/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_221333_dbe_grounding_dino_427af9/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_221631_dbe_grounding_dino_c43e7e/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_221852_dbe_grounding_dino_70647d/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_222145_dbe_grounding_dino_d353ba/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_222532_dbe_grounding_dino_c6adb7/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_222753_dbe_grounding_dino_28f628/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_222952_dbe_grounding_dino_a5ac2a/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_223140_dbe_grounding_dino_9daec7/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_223323_dbe_grounding_dino_ae4707/` | `copied` | `clip_bench/g1_gdinotiny560_v2short_subject` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media); `clip_bench/t1_gdinotiny560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_233328_dbe_grounding_dino_6397f7/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_233423_dbe_grounding_dino_bc372d/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_233458_dbe_grounding_dino_bafe97/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_233543_dbe_grounding_dino_7fd207/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_233628_dbe_grounding_dino_78ce79/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_233708_dbe_grounding_dino_d8eabf/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_233748_dbe_grounding_dino_ef2954/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_233843_dbe_grounding_dino_98f8ec/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_233918_dbe_grounding_dino_2c60d0/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_234003_dbe_grounding_dino_81f574/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_234028_dbe_grounding_dino_5fa568/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_234108_dbe_grounding_dino_9ef81a/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_234138_dbe_grounding_dino_4c609d/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_234219_dbe_grounding_dino_26a1ea/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_234244_dbe_grounding_dino_ef47af/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260803_235834_dbe_grounding_dino_5fadac/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_001039_dbe_grounding_dino_95acba/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_002150_dbe_grounding_dino_e33350/` | `copied` | `bench_nivel_a/d1_gdinotiny560_edir_vs_eind` (campaign_media); `bench_nivel_a/edir_vs_eind` (nivel_a_primaria) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005204_dbe_grounding_dino_9cdf75/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005234_dbe_grounding_dino_a6a4d6/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005304_dbe_grounding_dino_da473d/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005334_dbe_grounding_dino_9b8421/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005404_dbe_grounding_dino_89be40/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005439_dbe_grounding_dino_5ab7c9/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005514_dbe_grounding_dino_4b6a92/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005544_dbe_grounding_dino_16a068/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005604_dbe_grounding_dino_accc8d/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005624_dbe_grounding_dino_94f5f1/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005644_dbe_grounding_dino_e28bbd/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005705_dbe_grounding_dino_a9f87c/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005725_dbe_grounding_dino_218791/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005745_dbe_grounding_dino_329b96/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_005805_dbe_grounding_dino_f0b357/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_011930_dbe_grounding_dino_57e81e/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_013521_dbe_grounding_dino_ecf2e9/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_014811_dbe_grounding_dino_720df5/` | `copied` | `bench_nivel_a/replica_base560` (nivel_a_replica) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_020047_dbe_grounding_dino_5d9df4/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_020403_dbe_grounding_dino_b4b4b6/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_020550_dbe_grounding_dino_20c01e/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_020815_dbe_grounding_dino_e55533/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_020956_dbe_grounding_dino_ea9a17/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_021200_dbe_grounding_dino_acda99/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_021355_dbe_grounding_dino_e9cda5/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_021626_dbe_grounding_dino_66c7d0/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_021851_dbe_grounding_dino_7fc42b/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_022234_dbe_grounding_dino_2120f1/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_022621_dbe_grounding_dino_cc0c29/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_023106_dbe_grounding_dino_135705/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_023855_dbe_grounding_dino_fecfbf/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_024958_dbe_grounding_dino_8d488a/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_025253_dbe_grounding_dino_eb7e5e/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_025609_dbe_grounding_dino_1f59bc/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_025910_dbe_grounding_dino_0cc20e/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_030040_dbe_grounding_dino_c98980/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_030206_dbe_grounding_dino_d2afcc/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_030424_dbe_grounding_dino_8d618a/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_030649_dbe_grounding_dino_fd0314/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_030950_dbe_grounding_dino_dd1b2e/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_031353_dbe_grounding_dino_c3f8f0/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_031713_dbe_grounding_dino_47e176/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_032132_dbe_grounding_dino_9c6627/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_032420_dbe_grounding_dino_9035a4/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_032655_dbe_grounding_dino_9d59d9/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_032926_dbe_grounding_dino_9d95f1/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_033156_dbe_grounding_dino_afff48/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_033538_dbe_grounding_dino_313e69/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_033743_dbe_grounding_dino_02e2ff/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_033941_dbe_grounding_dino_338b9c/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_034130_dbe_grounding_dino_4d10da/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_034323_dbe_grounding_dino_2d222f/` | `copied` | `clip_bench/t2_gdinobase560_v2short_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_060632_dbe_grounding_dino_4473ac/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_060925_dbe_grounding_dino_36a757/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_152018_dbe_grounding_dino_8a493e/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_152247_dbe_grounding_dino_16b072/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_152418_dbe_grounding_dino_161e16/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_152559_dbe_grounding_dino_94b2e4/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_152721_dbe_grounding_dino_da693c/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_152858_dbe_grounding_dino_3cd89d/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_153037_dbe_grounding_dino_d5b2f1/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_153231_dbe_grounding_dino_9d63ca/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_153420_dbe_grounding_dino_c8f1e4/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_153605_dbe_grounding_dino_6a16ad/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_153832_dbe_grounding_dino_8bd73e/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_154108_dbe_grounding_dino_6725aa/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_154341_dbe_grounding_dino_409ac7/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_154634_dbe_grounding_dino_0743bc/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_154915_dbe_grounding_dino_984a8f/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_155030_dbe_grounding_dino_be7a21/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_155144_dbe_grounding_dino_50d048/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_155343_dbe_grounding_dino_c05269/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_155550_dbe_grounding_dino_f5e51c/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_155826_dbe_grounding_dino_697482/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_160157_dbe_grounding_dino_a2e3aa/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_160451_dbe_grounding_dino_93a3ac/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_160836_dbe_grounding_dino_ff2865/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_161059_dbe_grounding_dino_6f7a96/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_161314_dbe_grounding_dino_49e574/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_161523_dbe_grounding_dino_ee5a3e/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_161734_dbe_grounding_dino_755975/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_162045_dbe_grounding_dino_cb3883/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_162231_dbe_grounding_dino_2b8b79/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_162414_dbe_grounding_dino_5a9451/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_162549_dbe_grounding_dino_75b54e/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_162728_dbe_grounding_dino_ba9caf/` | `copied` | `clip_bench/d1_gdinotiny560_edirpair_scene` (campaign_media); `clip_bench/h1_gdinotiny560_hybor_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_170308_dbe_grounding_dino_fc727c/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_170742_dbe_grounding_dino_f68c90/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_171011_dbe_grounding_dino_3bfb1b/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_171345_dbe_grounding_dino_f3bd27/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_171558_dbe_grounding_dino_822cb3/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_171751_dbe_grounding_dino_868604/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_171927_dbe_grounding_dino_7d361e/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_172122_dbe_grounding_dino_fa5adb/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_172315_dbe_grounding_dino_5b2380/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_172527_dbe_grounding_dino_a8f56b/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_172726_dbe_grounding_dino_2a1902/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_172922_dbe_grounding_dino_82654c/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_173209_dbe_grounding_dino_f9b258/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_173503_dbe_grounding_dino_73c458/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_173757_dbe_grounding_dino_3cb83a/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_174111_dbe_grounding_dino_4fd7a9/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_174410_dbe_grounding_dino_8b2bc6/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_174536_dbe_grounding_dino_ed3987/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_174701_dbe_grounding_dino_01be38/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_174919_dbe_grounding_dino_88b0e4/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_175145_dbe_grounding_dino_4e8b61/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_175444_dbe_grounding_dino_79dbd4/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_175847_dbe_grounding_dino_74a7ed/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_180205_dbe_grounding_dino_e3d7d0/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_180623_dbe_grounding_dino_b5dcc4/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_180910_dbe_grounding_dino_6bf703/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_181146_dbe_grounding_dino_3d64bb/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_181418_dbe_grounding_dino_cbb862/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_181649_dbe_grounding_dino_cdd44f/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_182025_dbe_grounding_dino_889f6c/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_182226_dbe_grounding_dino_484678/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_182424_dbe_grounding_dino_9b72f1/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_182613_dbe_grounding_dino_124b65/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260804_182806_dbe_grounding_dino_f0da83/` | `copied` | `clip_bench/b1_gdinobase560_barehead_scene` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_003425_dbe_grounding_dino_6d4253/` | `copied` | `realtime/descarte_irregular` (distribucion_live) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_003533_dbe_grounding_dino_3246e1/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/regresion_g1_live` (smoke_ebe_post_cambios) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_003713_dbe_grounding_dino_70ace4/` | `copied` | `realtime/descarte_irregular` (distribucion_live); `realtime/regresion_g1_live` (smoke_ebe_post_cambios) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_030630_dbe_grounding_dino_8ae17c/` | `copied` | `bench_imagenes/clase_nueva` (extensibilidad_y_contraste_negativo) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_030726_dbe_grounding_dino_37c041/` | `copied` | `bench_imagenes/clase_nueva` (extensibilidad_y_contraste_negativo) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_030810_dbe_grounding_dino_8593f0/` | `copied` | `bench_imagenes/clase_nueva` (extensibilidad_y_contraste_negativo) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_031006_dbe_grounding_dino_082b63/` | `copied` | `bench_imagenes/clase_nueva` (extensibilidad_y_contraste_negativo) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_031106_dbe_grounding_dino_446e27/` | `copied` | `bench_imagenes/clase_nueva` (extensibilidad_y_contraste_negativo) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_033712_dbe_grounding_dino_53cb6f/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_033743_dbe_grounding_dino_a1fb31/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_033759_dbe_grounding_dino_c978e1/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_033824_dbe_grounding_dino_1c2c3f/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_033842_dbe_grounding_dino_d42d95/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_033903_dbe_grounding_dino_7ea186/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_033922_dbe_grounding_dino_915bf0/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_033940_dbe_grounding_dino_29d62a/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034001_dbe_grounding_dino_1a50cf/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034026_dbe_grounding_dino_883260/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034046_dbe_grounding_dino_8d1d84/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034107_dbe_grounding_dino_c1b2d5/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034137_dbe_grounding_dino_2a07d4/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034208_dbe_grounding_dino_17601f/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034239_dbe_grounding_dino_9b3297/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034312_dbe_grounding_dino_6d9a2b/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034342_dbe_grounding_dino_c60b5d/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034359_dbe_grounding_dino_4266ac/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034413_dbe_grounding_dino_3ee0fc/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034436_dbe_grounding_dino_c919a4/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034458_dbe_grounding_dino_854844/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034527_dbe_grounding_dino_465a46/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034606_dbe_grounding_dino_49a1ac/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034636_dbe_grounding_dino_001878/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034717_dbe_grounding_dino_91e375/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034744_dbe_grounding_dino_11cb91/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034808_dbe_grounding_dino_a37d2f/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034833_dbe_grounding_dino_48927e/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034858_dbe_grounding_dino_6e3c1d/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034932_dbe_grounding_dino_ef73d3/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_034951_dbe_grounding_dino_adaff7/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035009_dbe_grounding_dino_63e001/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035028_dbe_grounding_dino_3d2844/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035047_dbe_grounding_dino_18d218/` | `copied` | `clip_bench/r1_gdinotiny560_v2short_scene_s7` (campaign_media); `clip_bench/r2_gdinotiny560_v2short_subject_s7` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035103_dbe_grounding_dino_3b6761/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035118_dbe_grounding_dino_fc0631/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035127_dbe_grounding_dino_f6f7c4/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035139_dbe_grounding_dino_b75117/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035148_dbe_grounding_dino_cb5789/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035158_dbe_grounding_dino_89d3fb/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035207_dbe_grounding_dino_3a773c/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035217_dbe_grounding_dino_4f8516/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035228_dbe_grounding_dino_3a9568/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035241_dbe_grounding_dino_b195b3/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035251_dbe_grounding_dino_0926f8/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035302_dbe_grounding_dino_8910e1/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035316_dbe_grounding_dino_0f3c30/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035331_dbe_grounding_dino_b3de1d/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035347_dbe_grounding_dino_b20f1a/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035404_dbe_grounding_dino_e3072f/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035421_dbe_grounding_dino_e23368/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035429_dbe_grounding_dino_e419f5/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035438_dbe_grounding_dino_40f8d9/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035450_dbe_grounding_dino_271495/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035503_dbe_grounding_dino_d020a4/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035520_dbe_grounding_dino_7b68c5/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035540_dbe_grounding_dino_fa8ee8/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035557_dbe_grounding_dino_8d6e18/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035617_dbe_grounding_dino_d32a7d/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035632_dbe_grounding_dino_3fbfaa/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035647_dbe_grounding_dino_16dd42/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035701_dbe_grounding_dino_fdbbc8/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035714_dbe_grounding_dino_7a50f5/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035732_dbe_grounding_dino_b84fcd/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035743_dbe_grounding_dino_366a34/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035756_dbe_grounding_dino_92a6a9/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035806_dbe_grounding_dino_e7eb4c/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035817_dbe_grounding_dino_930a10/` | `copied` | `clip_bench/r3_gdinotiny560_v2short_scene_s15` (campaign_media); `clip_bench/r4_gdinotiny560_v2short_subject_s15` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035838_dbe_grounding_dino_1a3447/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035851_dbe_grounding_dino_2f8cfb/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035859_dbe_grounding_dino_7d1bd8/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035910_dbe_grounding_dino_a7112a/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035916_dbe_grounding_dino_8542b6/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035925_dbe_grounding_dino_b75913/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035932_dbe_grounding_dino_df0856/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035941_dbe_grounding_dino_2e16d2/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035949_dbe_grounding_dino_ab4acc/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_035958_dbe_grounding_dino_9f9036/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040006_dbe_grounding_dino_2304cc/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040015_dbe_grounding_dino_a56f82/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040027_dbe_grounding_dino_e30d74/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040040_dbe_grounding_dino_cd1f74/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040053_dbe_grounding_dino_f89be6/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040105_dbe_grounding_dino_336343/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040118_dbe_grounding_dino_d26b5e/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040124_dbe_grounding_dino_a724ca/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040131_dbe_grounding_dino_3510c7/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040141_dbe_grounding_dino_8b6849/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040152_dbe_grounding_dino_1c4c6b/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040205_dbe_grounding_dino_5b7459/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040219_dbe_grounding_dino_30fed7/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040232_dbe_grounding_dino_9623fc/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040246_dbe_grounding_dino_8dcab8/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040257_dbe_grounding_dino_231b3f/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040307_dbe_grounding_dino_32ac9b/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040318_dbe_grounding_dino_9a6c26/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040326_dbe_grounding_dino_453152/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040339_dbe_grounding_dino_fc2287/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040348_dbe_grounding_dino_4012a6/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040356_dbe_grounding_dino_54f008/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040405_dbe_grounding_dino_e02d5b/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_040413_dbe_grounding_dino_71e75d/` | `copied` | `clip_bench/r5_gdinotiny560_v2short_scene_s26` (campaign_media); `clip_bench/r6_gdinotiny560_v2short_subject_s26` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_171426_dbe_grounding_dino_0c2cbe/` | `copied` | `realtime/claqueta_reloj_externo` (claqueta_y_guards_negativos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_172632_dbe_grounding_dino_f4fc5f/` | `copied` | `realtime/claqueta_reloj_externo` (claqueta_y_guards_negativos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_173014_dbe_grounding_dino_376f78/` | `copied` | `realtime/claqueta_reloj_externo` (claqueta_y_guards_negativos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260805_173354_dbe_grounding_dino_780a1c/` | `copied` | `realtime/claqueta_reloj_externo` (claqueta_y_guards_negativos) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260806_225305_dbe_grounding_dino_a0c8eb/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260806_225459_dbe_grounding_dino_ae4844/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260806_225644_dbe_grounding_dino_5e7d32/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260806_225839_dbe_grounding_dino_9a6d03/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_053403_dbe_grounding_dino_30c227/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_053738_dbe_grounding_dino_a31637/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_053955_dbe_grounding_dino_434ca8/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_054325_dbe_grounding_dino_74c2fa/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_054457_dbe_grounding_dino_31f00e/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_055220_dbe_grounding_dino_11b4f6/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_055343_dbe_grounding_dino_1db026/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_055612_dbe_grounding_dino_4992fe/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_055911_dbe_grounding_dino_8b9247/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_060658_dbe_grounding_dino_59670a/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_063646_dbe_grounding_dino_75ccb4/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_063844_dbe_grounding_dino_edbcc0/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260809_064155_dbe_grounding_dino_6e107a/` | `copied` | `bench_nivel_a/na1_gdinotiny560_v2short_video` (campaign_media); `clip_bench/i1_gdinotiny560_v2short_scene_internet` (campaign_media); `clip_bench/i2_gdinotiny560_v2short_subject_internet` (campaign_media) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260813_051703_dbe_grounding_dino_1d5e83/` | `copied` | `realtime/t_alert_notification` (validacion_integrada_distribucion) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260813_051718_dbe_grounding_dino_5135ac/` | `copied` | `realtime/t_alert_notification` (validacion_integrada_distribucion) |
| media-plane | `evidence-runs/artifacts/media-plane/run_20260813_051736_dbe_grounding_dino_6fac85/` | `copied` | `realtime/t_alert_notification` (validacion_integrada_distribucion) |

## Archivo versionable

Contiene 10983 archivos curados. Los JSONL se comprimen de forma determinista; `archive-files.json` conserva hashes y tamaños de origen/destino.
No contiene imágenes, videos, previews, presets de cámara ni credenciales.

## Verificación

```bash
python3 tools/evidence_runs.py --check
python3 tools/evidence_runs.py --check --archive-only
```
