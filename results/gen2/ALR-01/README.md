# Alertas en el rodaje, por escena (ALR-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué agrega la plataforma sobre la detección?](../../preguntas/que-agrega.md) › ALR-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Cuántas infracciones del rodaje detecta mirando la escena entera?

**Qué dio.** 29 de 33, con 7 falsas alarmas en los clips con infracción y 0 en los 4 clips donde no pasa nada (F1 0,841).

**Qué se concluye.** Es el resultado principal de la lectura por escena, la que se usa cuando hay una persona en cuadro.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Mirando la escena | 29 de 33 | 7 | 0 | 8 | 0,806 | 0,879 | **0,841** |

En la etapa de desarrollo esta cifra se publicó como 0,789. Cambió porque en octubre de 2026 se [revisó la referencia](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/revision_dirigida_2026-10/README.md) de ocho clips; el detector y la regla son los mismos.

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
| [`a_p7_c01`](evals/eval_a_p7_c01.json) | 0:36 | 1 | 0 | 1 | 0 |
| [`a_p7_c02`](evals/eval_a_p7_c02.json) | 0:34 | 1 | 1 | 1 | 0 |
| [`a_p7_c03`](evals/eval_a_p7_c03.json) | 0:33 | 1 | 1 | 1 | 1 |
| [`a_p7_c04`](evals/eval_a_p7_c04.json) | 0:33 | 1 | 1 | 0 | 0 |
| [`a_p8_c01`](evals/eval_a_p8_c01.json) | 0:47 | 2 | 1 | 1 | 0 |
| [`a_p9_c01`](evals/eval_a_p9_c01.json) | 0:27 | 1 | 1 | 0 | 0 |
| [`a_p9_c02`](evals/eval_a_p9_c02.json) | 0:26 | 1 | 1 | 0 | 0 |
| [`a_p9_c03`](evals/eval_a_p9_c03.json) | 0:24 | 1 | 1 | 0 | 0 |
| [`a_p9_c06`](evals/eval_a_p9_c06.json) | 0:25 | 1 | 0 | 1 | 0 |
| [`a_p9_c08`](evals/eval_a_p9_c08.json) | 0:23 | 1 | 0 | 1 | 0 |
| **Los 30 con infracción** | 15:44 | 33 | 29 | 7 | 8 |
| **Los 4 sin infracción** | 2:09 | 0 | 0 | 0 | 0 |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | El perfil operativo sobre los 34 clips del rodaje, todos los cuadros. Tres palabras (persona, casco, chaleco) y las reglas `cr01_cr02_v2`. |
| Qué se esperaba | F1 0,841, el valor que daban las alertas de la etapa de desarrollo con la referencia ya corregida. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 30 de octubre de 2026, 04:10 UTC |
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
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml) |
| Material | 34 clips del rodaje |
| Cuadros que se miran | todos (30 por segundo) |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`metrics.json`](metrics.json) | Las métricas del evaluador |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
