# Obra real, por escena (ALR-07)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › ALR-07 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Qué pasa en videos de obra real, sin guion, mirando la escena?

**Qué dio.** 26 falsas alarmas en 11 clips donde no había infracciones que avisar (14 minutos), y 1 de los 2 episodios detectados.

**Qué se concluye.** El buen resultado del rodaje no se traslada a una obra. Todos esos clips terminan en alarma.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | De ellas, de casco | De ellas, de chaleco |
|---|---|---|---|---|---|
| Mirando la escena | 1 de 2 | 3 | **26** | 15 | 11 |

Los videos son de terceros y no se redistribuyen; acá están solo sus resultados.

## Clip por clip

Cada clip lleva a su evaluación, con el momento de cada alerta. La misma cuenta, para todas las pruebas con clips y todas sus lecturas, está en [`alertas-por-clip.csv`](../../tablas/alertas-por-clip.csv).

| Clip | Dura | Infracciones | Detectadas | Falsas alarmas | Avisos repetidos |
|---|---|---|---|---|---|
| [`v01_c01`](evals/eval_v01_c01.json) | 0:37 | 0 | 0 | 2 | 0 |
| [`v01_c02`](evals/eval_v01_c02.json) | 0:33 | 1 | 1 | 1 | 0 |
| [`v02_c01`](evals/eval_v02_c01.json) | 0:49 | 0 | 0 | 4 | 0 |
| [`v03_c01`](evals/eval_v03_c01.json) | 0:22 | 0 | 0 | 2 | 0 |
| [`v03_c02`](evals/eval_v03_c02.json) | 1:45 | 0 | 0 | 2 | 0 |
| [`v04_c01`](evals/eval_v04_c01.json) | 0:19 | 1 | 0 | 2 | 0 |
| [`v04_c02`](evals/eval_v04_c02.json) | 0:28 | 0 | 0 | 3 | 0 |
| [`v04_c03`](evals/eval_v04_c03.json) | 0:32 | 0 | 0 | 2 | 0 |
| [`v05_c01`](evals/eval_v05_c01.json) | 1:19 | 0 | 0 | 2 | 0 |
| [`v06_c01`](evals/eval_v06_c01.json) | 6:10 | 0 | 0 | 3 | 0 |
| [`v07_c01`](evals/eval_v07_c01.json) | 0:27 | 0 | 0 | 2 | 0 |
| [`v09_c01`](evals/eval_v09_c01.json) | 0:45 | 0 | 0 | 2 | 0 |
| [`v10_c01`](evals/eval_v10_c01.json) | 0:59 | 0 | 0 | 2 | 0 |
| **Los 2 con infracción** | 0:52 | 2 | 1 | 3 | 0 |
| **Los 11 sin infracción** | 14:12 | 0 | 0 | 26 | 0 |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | El perfil operativo, con las mismas palabras y reglas que en el rodaje, sobre 13 clips públicos de internet. |
| Qué se esperaba | Las mismas 26 falsas alarmas que en la etapa de desarrollo. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 30 de octubre de 2026, 09:07 UTC |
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
| Material | 13 clips de obra real |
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
