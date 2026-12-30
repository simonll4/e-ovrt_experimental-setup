# Imágenes, con YOLOE-26x (IMG-03)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué detecta un modelo sin entrenar?](../../preguntas/que-detecta.md) › IMG-03 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Y un modelo de otra familia, YOLOE-26x?

**Qué dio.** El promedio es 0,442. Ve personas (0,78) y cascos (0,74) como el perfil operativo, mucho peor los chalecos (0,24), y ninguna cabeza descubierta.

**Qué se concluye.** Queda atrás por el chaleco y la cabeza descubierta.

## Los números

| AP50 | Total | Fotos de obra, validación (85) | Fotos de obra, prueba (62) | CHV (1.330) | SHEL5K (5.000) |
|---|---|---|---|---|---|
| Persona | **0,784** | 0,634 | 0,718 | 0,785 | 0,785 |
| Casco | **0,742** | 0,799 | 0,726 | 0,888 | 0,715 |
| Chaleco | **0,241** | 0,182 | 0,182 | 0,243 | — |
| Cabeza descubierta | **0,000** | 0,000 | 0,000 | — | 0,000 |
| Promedio de los cuatro (mAP50) | **0,442** |  |  |  |  |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | YOLOE-26x a 640 píxeles, con las mismas imágenes y palabras que IMG-01. |
| Qué se esperaba | Los mismos valores que en la etapa de desarrollo. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/IMG-03/prueba.yaml). Última enmienda, 30 de octubre de 2026, 02:35 UTC ([commit b6a4cc0](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/b6a4cc0)) |
| Cuándo corrió | 30 de octubre de 2026, 22:48 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 51 |
| Volver a correrla | Con imágenes públicas y una GPU NVIDIA: [los pasos](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## La configuración

|  |  |
|---|---|
| Modelo | [YOLOE-26x](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/yoloe/yoloe-26x.yaml), con la imagen llevada a 640 píxeles |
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
