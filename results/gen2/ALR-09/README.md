# Obra real, a mayor resolución (ALR-09)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › ALR-09 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Baja las falsas alarmas darle al modelo una imagen más grande?

**Qué dio.** No: por sujeto, 180 a 800 píxeles contra 179 a 560 con el mismo umbral.

**Qué se concluye.** El problema de obra real no se arregla con más resolución de entrada.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | De ellas, de casco | De ellas, de chaleco |
|---|---|---|---|---|---|
| Mirando la escena | 1 de 2 | 3 | **27** | 16 | 11 |
| Siguiendo a cada persona | 1 de 2 | 12 | **180** | 49 | 131 |

**Fuera de la tabla.** Alertas que salieron durante una falta anotada demasiado corta para avisar: siguiendo a cada persona, 4. No son aciertos ni falsas alarmas; se cuentan aparte.

La lectura por sujeto ya se había medido en noviembre, al elegir BoT-SORT, y acá dio lo mismo.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Grounding DINO tiny a 800 píxeles, con umbral de confianza 0,35, sobre los clips de obra real. |
| Qué se esperaba | Sin pronóstico. Se lee contra ALR-10 en [ERR-02](../ERR-02/README.md). |
| Cuándo se escribió | 29 de octubre de 2026, 02:42 UTC ([commit f0229fb](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f0229fb)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/f0229fb/experiments/evidencia/ALR-09/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las detecciones, el 30 de octubre de 2026; la lectura final, el 25 de noviembre de 2026, 20:02 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | §17.5.4 · §18.3 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny.yaml), con la imagen llevada a 800 píxeles |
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
