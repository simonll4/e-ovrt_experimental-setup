# Alertas en el rodaje, por sujeto (ALR-02)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué agrega la plataforma sobre la detección?](../../preguntas/que-agrega.md) › ALR-02 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Mejora si el sistema sigue a cada persona en vez de mirar la escena?

**Qué dio.** Sí: detecta 32 de 33 y baja a 2 las falsas alarmas (F1 0,955 contra 0,841).

**Qué se concluye.** La mejora tiene dos partes parecidas, llevar la cuenta de cada identidad por separado y no juzgar a quien se ve con poca confianza ([DEN-07](../../gen2/DEN-07/README.md)).

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Siguiendo a cada persona, con BoT-SORT (el de la plataforma) | 32 de 33 | 2 | 0 | 8 | 0,941 | 0,970 | **0,955** |
| Siguiendo a cada persona, con el algoritmo de la primera versión | 31 de 33 | 5 | 0 | 11 | 0,861 | 0,939 | **0,899** |
| Siguiendo a cada persona, con ByteTrack | 32 de 33 | 2 | 0 | 8 | 0,941 | 0,970 | **0,955** |
| Con el algoritmo de la primera versión, sin juzgar a quien se ve con menos de 0,70 de confianza | 32 de 33 | 2 | 0 | 10 | 0,941 | 0,970 | **0,955** |
| Mirando la escena, sin juzgar a quien se ve con menos de 0,70 de confianza | 30 de 33 | 5 | 0 | 8 | 0,857 | 0,909 | **0,882** |

En la etapa de desarrollo se publicó 0,930. La referencia corregida la bajó a 0,899 (31 de 33), que es lo que esta prueba dio y se firmó el 31 de octubre. El 25 de noviembre se volvió a leer con BoT-SORT y pasó a 0,955: [por qué se cambió](../../README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha).

## Clip por clip

Cada clip lleva a su evaluación, con el momento de cada alerta. La misma cuenta, para todas las pruebas con clips y todas sus lecturas, está en [`alertas-por-clip.csv`](../../tablas/alertas-por-clip.csv).

| Clip | Dura | Infracciones | Detectadas | Falsas alarmas | Avisos repetidos |
|---|---|---|---|---|---|
| [`a_p1_c02`](evals/eval_a_p1_c02.json) | 0:37 | 1 | 1 | 0 | 1 |
| [`a_p1_c03`](evals/eval_a_p1_c03.json) | 0:21 | 1 | 1 | 0 | 0 |
| [`a_p1_c04`](evals/eval_a_p1_c04.json) | 0:31 | 1 | 1 | 0 | 0 |
| [`a_p1_c05`](evals/eval_a_p1_c05.json) | 0:22 | 1 | 1 | 0 | 0 |
| [`a_p1_c06`](evals/eval_a_p1_c06.json) | 0:25 | 1 | 1 | 0 | 0 |
| [`a_p1_c07`](evals/eval_a_p1_c07.json) | 0:21 | 1 | 1 | 0 | 0 |
| [`a_p1_c08`](evals/eval_a_p1_c08.json) | 0:24 | 1 | 1 | 0 | 1 |
| [`a_p1_c09`](evals/eval_a_p1_c09.json) | 0:24 | 1 | 1 | 0 | 0 |
| [`a_p1_c10`](evals/eval_a_p1_c10.json) | 0:29 | 1 | 1 | 0 | 0 |
| [`a_p1_c11`](evals/eval_a_p1_c11.json) | 0:26 | 1 | 1 | 0 | 0 |
| [`a_p1_c12`](evals/eval_a_p1_c12.json) | 0:25 | 1 | 1 | 0 | 0 |
| [`a_p2_c01`](evals/eval_a_p2_c01.json) | 0:36 | 1 | 1 | 0 | 1 |
| [`a_p2_c02`](evals/eval_a_p2_c02.json) | 0:38 | 1 | 1 | 0 | 0 |
| [`a_p2_c03`](evals/eval_a_p2_c03.json) | 0:38 | 1 | 1 | 0 | 0 |
| [`a_p2_c04`](evals/eval_a_p2_c04.json) | 0:42 | 1 | 1 | 0 | 1 |
| [`a_p2_c05`](evals/eval_a_p2_c05.json) | 0:40 | 1 | 1 | 1 | 1 |
| [`a_p3_c01`](evals/eval_a_p3_c01.json) | 0:18 | 0 | 0 | 0 | 0 |
| [`a_p3_c02`](evals/eval_a_p3_c02.json) | 0:19 | 0 | 0 | 0 | 0 |
| [`a_p4_c01`](evals/eval_a_p4_c01.json) | 0:30 | 1 | 1 | 0 | 0 |
| [`a_p4_c02`](evals/eval_a_p4_c02.json) | 0:32 | 1 | 1 | 0 | 0 |
| [`a_p5_c01`](evals/eval_a_p5_c01.json) | 0:39 | 0 | 0 | 0 | 0 |
| [`a_p5_c02`](evals/eval_a_p5_c02.json) | 0:53 | 0 | 0 | 0 | 0 |
| [`a_p6_c01`](evals/eval_a_p6_c01.json) | 0:43 | 2 | 2 | 0 | 1 |
| [`a_p6_c02`](evals/eval_a_p6_c02.json) | 0:57 | 2 | 2 | 0 | 1 |
| [`a_p7_c01`](evals/eval_a_p7_c01.json) | 0:36 | 1 | 1 | 0 | 0 |
| [`a_p7_c02`](evals/eval_a_p7_c02.json) | 0:34 | 1 | 0 | 1 | 0 |
| [`a_p7_c03`](evals/eval_a_p7_c03.json) | 0:33 | 1 | 1 | 0 | 1 |
| [`a_p7_c04`](evals/eval_a_p7_c04.json) | 0:33 | 1 | 1 | 0 | 0 |
| [`a_p8_c01`](evals/eval_a_p8_c01.json) | 0:47 | 2 | 2 | 0 | 0 |
| [`a_p9_c01`](evals/eval_a_p9_c01.json) | 0:27 | 1 | 1 | 0 | 0 |
| [`a_p9_c02`](evals/eval_a_p9_c02.json) | 0:26 | 1 | 1 | 0 | 0 |
| [`a_p9_c03`](evals/eval_a_p9_c03.json) | 0:24 | 1 | 1 | 0 | 0 |
| [`a_p9_c06`](evals/eval_a_p9_c06.json) | 0:25 | 1 | 1 | 0 | 0 |
| [`a_p9_c08`](evals/eval_a_p9_c08.json) | 0:23 | 1 | 1 | 0 | 0 |
| **Los 30 con infracción** | 15:44 | 33 | 32 | 2 | 8 |
| **Los 4 sin infracción** | 2:09 | 0 | 0 | 0 | 0 |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las mismas detecciones que ALR-01, leídas siguiendo a cada persona con BoT-SORT. Las otras filas repiten la lectura con otros algoritmos de seguimiento. |
| Qué se esperaba | F1 0,955, lo medido al elegir BoT-SORT con una regla escrita antes de medirlo. |
| Lee las corridas de | [ALR-01](../../gen2/ALR-01/README.md) |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/ALR-02/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las detecciones, el 30 de octubre de 2026; la lectura final, el 25 de noviembre de 2026, 19:34 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 53 · §17.5.4 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Siguiendo a cada persona, con BoT-SORT (el de la plataforma): [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml)<br>Siguiendo a cada persona, con el algoritmo de la primera versión: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml)<br>Siguiendo a cada persona, con ByteTrack: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml)<br>Con el algoritmo de la primera versión, sin juzgar a quien se ve con menos de 0,70 de confianza: [`cr01_cr02_v2_sens_persona070_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_persona070_subject.yaml)<br>Mirando la escena, sin juzgar a quien se ve con menos de 0,70 de confianza: [`cr01_cr02_v2_sens_persona070`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_persona070.yaml) |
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
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`ALR-02.descartada-2026-11-25T192448+0000/`](../ALR-02.descartada-2026-11-25T192448+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
