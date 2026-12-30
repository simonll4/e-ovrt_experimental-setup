# Obra real, exigiendo más confianza al detector (ALR-10)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › ALR-10 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Baja las falsas alarmas exigirle más confianza al detector?

**Qué dio.** Siguiendo a cada persona, al contrario: 179 contra 137. Mirando la escena casi no cambia, 25 contra 26.

**Qué se concluye.** Al exigir más se pierden cascos y chalecos que estaban puestos, y cada uno que se pierde parece una falta.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | De ellas, de casco | De ellas, de chaleco |
|---|---|---|---|---|---|
| Mirando la escena | 1 de 2 | 3 | **25** | 14 | 11 |
| Siguiendo a cada persona | 1 de 2 | 10 | **179** | 54 | 125 |

**Fuera de la tabla.** Alertas que salieron durante una falta anotada demasiado corta para avisar: siguiendo a cada persona, 1. No son aciertos ni falsas alarmas; se cuentan aparte.

La lectura por sujeto ya se había medido en noviembre, al elegir BoT-SORT, y acá dio lo mismo.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las detecciones de ALR-07 filtradas con un umbral de 0,35 en lugar de 0,30. |
| Qué se esperaba | Menos falsas alarmas. Por sujeto pasó lo contrario. |
| Lee las corridas de | [ALR-07](../../gen2/ALR-07/README.md) |
| Cuándo se escribió | 29 de octubre de 2026, 02:42 UTC ([commit f0229fb](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f0229fb)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/f0229fb/experiments/evidencia/ALR-10/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | 25 de noviembre de 2026, 20:07 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | §17.5.4 · §18.3 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,35 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml)<br>Siguiendo a cada persona: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml), con BoT-SORT |
| Material | 13 clips de obra real |
| Cuadros que se miran | todos (30 por segundo) |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`metrics.json`](metrics.json) | Las métricas del evaluador |
| [`variantes/`](variantes/) | Las otras lecturas de la misma prueba |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y los commits de la última lectura, la que siguió a cada persona (25 de noviembre). Las imágenes de contenedor con que corrió lo demás (30 y 31 de octubre) están en [`PLAT-01.hasta-F6`](../PLAT-01.hasta-F6/) |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`enmiendas/`](enmiendas/) | Lo que decía esta prueba antes de una enmienda. No es lo vigente |
