# Experimentos

Lo que se declara **antes** de correr. Los resultados están en [`results/`](../results/README.md).

| Carpeta o archivo | Qué es | Estado |
|---|---|---|
| [`evidencia/`](evidencia/README.md) | Las 55 pruebas de la campaña final: qué se quiso saber, con qué y qué se esperaba | vigente |
| [`demo_defensa/`](demo_defensa/README.md), `demo_defensa_ensayo/` | Las plantillas de la demo con cámara, que usa la pantalla `/demo` de la consola | vigente |
| `oakd_docker_live/` | La cadena completa con la cámara OAK-D: detectar, aplicar la regla y avisar | vigente |
| `mock.yaml`, `gdino.yaml`, `yoloe.yaml`, `yoloe_video.yaml` | Corridas cortas de muestra, solo de detección. `mock.yaml` no necesita pesos ni GPU, pero sí las imágenes de CHV (se bajan con un script de [`e-ovrt_datasets`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/scripts/download/README.md)) | vigente |
| `ebe_oakd_live/`, `ebe_p1_live/` … `ebe_p3_live/`, `yoloe_p1_live/` … `yoloe_p3_live/`, `rt-01/` | Las tomas en vivo de julio, de la etapa de desarrollo. `rt-01/` no es la prueba RT-01 de la campaña final | archivo |
| `t_alert_notification/` | La primera medición de la entrega de avisos, de agosto. La vigente es [DIST-01](../results/gen2/DIST-01/README.md) | archivo |
| `diag_riesgo_activo/` | Un diagnóstico de la consola, sin resultados | archivo |
| `bench_v2/`, `mock_chv.yaml`, `video_annotated.yaml`, `video_annotated_gdino.yaml` | Corridas de junio y julio. Usan datos o modelos que ya no están en el catálogo, así que no se pueden volver a lanzar tal cual | archivo |
| [`_archive/`](_archive/README.md) | Lo que se retiró antes | archivo |

El formato de los archivos, cómo lanzarlos y cómo agregar uno están en [`docs/experiments.md`](../docs/experiments.md).
