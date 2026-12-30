# Uno de cada 26 cuadros, por sujeto (DEN-06)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › DEN-06 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Y siguiendo a cada persona, a 1 por segundo?

**Qué dio.** Detecta 21 de 33 (F1 0,700), mejor que por escena (0,615).

**Qué se concluye.** Detecta un episodio más y da menos falsas alarmas, pero a este ritmo la ventaja no es firme. No reemplaza a mirar más cuadros.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Siguiendo a cada persona | 21 de 33 | 6 | 0 | 8 | 0,778 | 0,636 | **0,700** |
| Siguiendo a cada persona, con el algoritmo de la primera versión | 21 de 33 | 8 | 0 | 2 | 0,724 | 0,636 | **0,677** |
| Mirando la escena, sin juzgar a quien se ve con menos de 0,70 de confianza | 20 de 33 | 10 | 0 | 0 | 0,667 | 0,606 | **0,635** |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las detecciones de DEN-05, leídas por sujeto con BoT-SORT. |
| Qué se esperaba | F1 0,700, lo medido al elegir BoT-SORT. |
| Lee las corridas de | [DEN-05](../../gen2/DEN-05/README.md) |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/DEN-06/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las detecciones, el 30 de octubre de 2026; la lectura final, el 25 de noviembre de 2026, 19:57 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 54 · §17.5.5 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Siguiendo a cada persona: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml), con BoT-SORT<br>Siguiendo a cada persona, con el algoritmo de la primera versión: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml)<br>Mirando la escena, sin juzgar a quien se ve con menos de 0,70 de confianza: [`cr01_cr02_v2_sens_persona070`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_persona070.yaml) |
| Material | 34 clips del rodaje |
| Cuadros que se miran | uno de cada 26 |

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
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`DEN-06.descartada-2026-11-25T195156+0000/`](../DEN-06.descartada-2026-11-25T195156+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
