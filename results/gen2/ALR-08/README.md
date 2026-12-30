# Obra real, por sujeto (ALR-08)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › ALR-08 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Y siguiendo a cada persona?

**Qué dio.** 137 falsas alarmas en los mismos 11 clips, y 1 de los 2 episodios.

**Qué se concluye.** Es peor que mirar la escena, porque cada persona mal vista suma su propia alarma. Y eso sin juzgar al 43 % de las detecciones de persona, que el detector ve con poca confianza.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | De ellas, de casco | De ellas, de chaleco |
|---|---|---|---|---|---|
| Siguiendo a cada persona, con BoT-SORT (el de la plataforma) | 1 de 2 | 11 | **137** | 40 | 97 |
| Siguiendo a cada persona, con el algoritmo de la primera versión | 2 de 2 | 17 | **323** | 152 | 171 |
| Siguiendo a cada persona, con ByteTrack | 1 de 2 | 10 | **176** | 62 | 114 |
| Con el algoritmo de la primera versión, sin juzgar a quien se ve con menos de 0,70 de confianza | 1 de 2 | 6 | **74** | 11 | 63 |

**Fuera de la tabla.** Alertas que salieron durante una falta anotada demasiado corta para avisar: siguiendo a cada persona, con el algoritmo de la primera versión, 5. No son aciertos ni falsas alarmas; se cuentan aparte.

Con el algoritmo de seguimiento anterior daba 323 falsas alarmas y 2 de 2 episodios. Es lo que se publicó en la etapa de desarrollo y lo que esta prueba dio y se firmó el 31 de octubre. Con BoT-SORT deja de contar un episodio, una escena nocturna, porque el aviso sale antes de que abra la ventana: [por qué se cambió](../../README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha). El que cuenta señala a otra persona: [qué pasó en cada uno](../../preguntas/obra-real.md).

## Clip por clip

Cada clip lleva a su evaluación, con el momento de cada alerta. La misma cuenta, para todas las pruebas con clips y todas sus lecturas, está en [`alertas-por-clip.csv`](../../tablas/alertas-por-clip.csv).

| Clip | Dura | Infracciones | Detectadas | Falsas alarmas | Avisos repetidos |
|---|---|---|---|---|---|
| [`v01_c01`](evals/eval_v01_c01.json) | 0:37 | 0 | 0 | 6 | 0 |
| [`v01_c02`](evals/eval_v01_c02.json) | 0:33 | 1 | 1 | 2 | 0 |
| [`v02_c01`](evals/eval_v02_c01.json) | 0:49 | 0 | 0 | 2 | 0 |
| [`v03_c01`](evals/eval_v03_c01.json) | 0:22 | 0 | 0 | 1 | 0 |
| [`v03_c02`](evals/eval_v03_c02.json) | 1:45 | 0 | 0 | 2 | 0 |
| [`v04_c01`](evals/eval_v04_c01.json) | 0:19 | 1 | 0 | 9 | 0 |
| [`v04_c02`](evals/eval_v04_c02.json) | 0:28 | 0 | 0 | 4 | 0 |
| [`v04_c03`](evals/eval_v04_c03.json) | 0:32 | 0 | 0 | 0 | 0 |
| [`v05_c01`](evals/eval_v05_c01.json) | 1:19 | 0 | 0 | 4 | 0 |
| [`v06_c01`](evals/eval_v06_c01.json) | 6:10 | 0 | 0 | 96 | 0 |
| [`v07_c01`](evals/eval_v07_c01.json) | 0:27 | 0 | 0 | 11 | 0 |
| [`v09_c01`](evals/eval_v09_c01.json) | 0:45 | 0 | 0 | 8 | 0 |
| [`v10_c01`](evals/eval_v10_c01.json) | 0:59 | 0 | 0 | 3 | 0 |
| **Los 2 con infracción** | 0:52 | 2 | 1 | 11 | 0 |
| **Los 11 sin infracción** | 14:12 | 0 | 0 | 137 | 0 |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las mismas detecciones que ALR-07, leídas por sujeto con BoT-SORT. Las otras filas repiten la lectura con otros algoritmos de seguimiento. |
| Qué se esperaba | 137 falsas alarmas y 1 de 2 episodios, lo medido al elegir BoT-SORT. |
| Lee las corridas de | [ALR-07](../../gen2/ALR-07/README.md) |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/ALR-08/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las detecciones, el 30 de octubre de 2026; la lectura final, el 25 de noviembre de 2026, 19:40 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | §17.5.4 · §18.3 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Siguiendo a cada persona, con BoT-SORT (el de la plataforma): [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml)<br>Siguiendo a cada persona, con el algoritmo de la primera versión: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml)<br>Siguiendo a cada persona, con ByteTrack: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml)<br>Con el algoritmo de la primera versión, sin juzgar a quien se ve con menos de 0,70 de confianza: [`cr01_cr02_v2_sens_persona070_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_persona070_subject.yaml) |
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
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`ALR-08.descartada-2026-11-25T193442+0000/`](../ALR-08.descartada-2026-11-25T193442+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
