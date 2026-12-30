# Alertas en el rodaje, con YOLOE-26s (ALR-11)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué agrega la plataforma sobre la detección?](../../preguntas/que-agrega.md) › ALR-11 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Avisa bien en el rodaje YOLOE-26s, que en vivo salió siempre como el guion?

**Qué dio.** No: F1 0,374 por escena y 0,495 por sujeto, con 7 falsas alarmas por escena en los 4 clips donde no pasa nada.

**Qué se concluye.** Lo que hizo bien en vivo, de cerca y con una persona, no se sostiene en los clips.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Mirando la escena | 17 de 33 | 41 | 7 | 0 | 0,293 | 0,515 | **0,374** |
| Siguiendo a cada persona | 23 de 33 | 37 | 8 | 2 | 0,383 | 0,697 | **0,495** |

**Fuera de la tabla.** Alertas que salieron durante una falta anotada demasiado corta para avisar: mirando la escena, 2; siguiendo a cada persona, 1. No son aciertos ni falsas alarmas; se cuentan aparte.

Una cuenta posterior a la campaña, sobre estas mismas evaluaciones, da que la diferencia con el perfil operativo es firme por escena y por sujeto, con los 30 cuadros por segundo del rodaje.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | YOLOE-26s sobre los clips del rodaje, con las mismas palabras y reglas que ALR-01. |
| Qué se esperaba | Un F1 por debajo del perfil operativo y, con BoT-SORT, menos episodios por sujeto que con el algoritmo anterior. Se cumplieron las dos cosas. |
| Cuándo se escribió | 12 de noviembre de 2026, 02:26 UTC ([commit f204b66](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f204b66)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/f204b66/experiments/evidencia/ALR-11/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las detecciones, el 12 de noviembre de 2026; la lectura final, el 25 de noviembre de 2026, 20:04 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 53 · §17.5.4 · §17.5.5 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [YOLOE-26s](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/yoloe/yoloe-26s.yaml), con la imagen llevada a 640 píxeles |
| Umbrales de confianza | confianza 0,25 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml)<br>Siguiendo a cada persona: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml), con BoT-SORT |
| Material | 34 clips del rodaje |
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
| [`entorno.json`](entorno.json) | El equipo, las versiones y los commits de la última lectura, la que siguió a cada persona (25 de noviembre). Las imágenes de contenedor con que corrió lo demás (12 de noviembre) están en [`PLAT-01.hasta-etapa-5`](../PLAT-01.hasta-etapa-5/) |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`enmiendas/`](enmiendas/) | Lo que decía esta prueba antes de una enmienda. No es lo vigente |
