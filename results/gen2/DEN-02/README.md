# Uno de cada 7 cuadros, por sujeto (DEN-02)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › DEN-02 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Y siguiendo a cada persona, a ese ritmo?

**Qué dio.** Detecta 27 de 33 (F1 0,844), mejor que por escena (0,746).

**Qué se concluye.** Seguir a cada persona también ayuda con menos cuadros en la falta de casco (25 de 26). La de chaleco queda en 2 de 7, igual que por escena.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Siguiendo a cada persona | 27 de 33 | 4 | 0 | 3 | 0,871 | 0,818 | **0,844** |
| Siguiendo a cada persona, con el algoritmo de la primera versión | 27 de 33 | 5 | 0 | 5 | 0,844 | 0,818 | **0,831** |
| Mirando la escena, sin juzgar a quien se ve con menos de 0,70 de confianza | 26 de 33 | 6 | 0 | 3 | 0,812 | 0,788 | **0,800** |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las detecciones de DEN-01, leídas por sujeto con BoT-SORT. |
| Qué se esperaba | F1 0,844, lo medido al elegir BoT-SORT. |
| Lee las corridas de | [DEN-01](../../gen2/DEN-01/README.md) |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/DEN-02/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las detecciones, el 30 de octubre de 2026; la lectura final, el 25 de noviembre de 2026, 19:46 UTC |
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
| Cuadros que se miran | uno de cada 7 |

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
| [`DEN-02.descartada-2026-11-25T194024+0000/`](../DEN-02.descartada-2026-11-25T194024+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
