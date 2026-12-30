# Imágenes, con YOLOE-26s (IMG-05)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué detecta un modelo sin entrenar?](../../preguntas/que-detecta.md) › IMG-05 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Qué detecta el modelo más chico, YOLOE-26s?

**Qué dio.** El promedio es 0,426, apenas debajo del YOLOE grande (0,442); mejor que él en chalecos (0,33) y tampoco ve cabezas descubiertas.

**Qué se concluye.** Es el más bajo de los cuatro en imágenes, por poco.

## Los números

| AP50 | Total | Fotos de obra, validación (85) | Fotos de obra, prueba (62) | CHV (1.330) | SHEL5K (5.000) |
|---|---|---|---|---|---|
| Persona | **0,721** | 0,623 | 0,629 | 0,790 | 0,708 |
| Casco | **0,654** | 0,617 | 0,626 | 0,803 | 0,627 |
| Chaleco | **0,328** | 0,273 | 0,171 | 0,333 | — |
| Cabeza descubierta | **0,000** | 0,000 | 0,000 | — | 0,000 |
| Promedio de los cuatro (mAP50) | **0,426** |  |  |  |  |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | YOLOE-26s a 640 píxeles, con las mismas imágenes y palabras que IMG-01. |
| Qué se esperaba | Un promedio cercano a 0,42 y por debajo de los otros tres. Se cumplió. Por tipo de objeto, en cambio, personas dio menos de lo previsto (se esperaba 0,78), y chalecos y cascos, más (se esperaba 0,26 y 0,63). |
| Cuándo se escribió | 24 de noviembre de 2026, 04:58 UTC ([commit 818ec99](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/818ec99)) |
| Cuándo corrió | 25 de noviembre de 2026, 22:49 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 51 · §17.5.1 |
| Volver a correrla | Con imágenes públicas y una GPU NVIDIA: [los pasos](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## La configuración

|  |  |
|---|---|
| Modelo | [YOLOE-26s](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/yoloe/yoloe-26s.yaml), con la imagen llevada a 640 píxeles |
| Umbrales de confianza | confianza 0,25 |
| Qué se le pide | «person» · «helmet» · «vest» · «bare head» ([lista](../../../prompts/cr01_cr02_bench_v2.yaml)) |
| Material | [El banco de 6.477 imágenes](https://github.com/simonll4/e-ovrt-vdp/blob/main/plataforma/05-metodo-experimental.md#el-banco-de-imágenes-bench_v3), de tres fuentes |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
