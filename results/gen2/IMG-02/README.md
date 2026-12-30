# Imágenes, con Grounding DINO base (IMG-02)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué detecta un modelo sin entrenar?](../../preguntas/que-detecta.md) › IMG-02 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Detecta mejor el modelo más grande de la misma familia?

**Qué dio.** Algo menos en el promedio: 0,525 contra 0,551. Encuentra más cabezas descubiertas (0,40 contra 0,13) y peor los cascos (0,42 contra 0,74).

**Qué se concluye.** La diferencia es demasiado chica para ordenarlos, y su ventaja en cabezas descubiertas sale de una sola fuente, SHEL5K, cuyas fotos están en una colección que sus autores declaran haber usado para entrenarlo.

## Los números

| AP50 | Total | Fotos de obra, validación (85) | Fotos de obra, prueba (62) | CHV (1.330) | SHEL5K (5.000) |
|---|---|---|---|---|---|
| Persona | **0,707** | 0,707 | 0,620 | 0,782 | 0,693 |
| Casco | **0,420** | 0,546 | 0,623 | 0,447 | 0,413 |
| Chaleco | **0,577** | 0,568 | 0,598 | 0,576 | — |
| Cabeza descubierta | **0,396** | 0,010 | 0,045 | — | 0,400 |
| Promedio de los cuatro (mAP50) | **0,525** |  |  |  |  |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Grounding DINO base, con las mismas imágenes y las mismas cuatro palabras que IMG-01. |
| Qué se esperaba | Valores parecidos a los de la etapa de desarrollo, no idénticos, porque se corrigió cómo se cargan los pesos de este modelo. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/IMG-02/prueba.yaml). Última enmienda, 30 de octubre de 2026, 18:59 UTC ([commit 0e61d24](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/0e61d24)) |
| Cuándo corrió | 30 de octubre de 2026, 22:41 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 51 |
| Volver a correrla | Con imágenes públicas y una GPU NVIDIA: [los pasos](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO base](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-base-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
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
