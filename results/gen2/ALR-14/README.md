# Una regla más exigente, en obra real (ALR-14)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › ALR-14 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Y con una regla más exigente para dar por puesto el casco o el chaleco?

**Qué dio.** Empeora: por sujeto, 241 con los dos cambios, 203 solo en el casco y 175 solo en el chaleco, contra 137 de la regla oficial.

**Qué se concluye.** Un casco o un chaleco visto con poca confianza pasa a contar como falta. En el casco, además, se achicó la zona de la cabeza, y no se midió cuánto pesa cada cambio. La regla oficial no se cambió.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | De ellas, de casco | De ellas, de chaleco |
|---|---|---|---|---|---|
| Regla más exigente en los dos, por escena | 1 de 2 | 3 | **23** | 12 | 11 |
| Regla más exigente en los dos, por sujeto | 1 de 2 | 11 | **241** | 106 | 135 |
| Más exigente solo con el casco, por escena | 1 de 2 | 3 | **23** | 12 | 11 |
| Más exigente solo con el casco, por sujeto | 1 de 2 | 10 | **203** | 106 | 97 |
| Más exigente solo con el chaleco, por escena | 1 de 2 | 3 | **26** | 15 | 11 |
| Más exigente solo con el chaleco, por sujeto | 1 de 2 | 12 | **175** | 40 | 135 |

**Fuera de la tabla.** Alertas que salieron durante una falta anotada demasiado corta para avisar: regla más exigente en los dos, por sujeto, 4; más exigente solo con el casco, por sujeto, 3; más exigente solo con el chaleco, por sujeto, 1. No son aciertos ni falsas alarmas; se cuentan aparte.

Las lecturas por sujeto ya se habían medido en noviembre, al elegir BoT-SORT, y acá dieron lo mismo.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las detecciones de ALR-07, releídas con las reglas más exigentes de ALR-13. |
| Qué se esperaba | Más falsas alarmas, sobre todo por el casco. Se cumplió por sujeto. Por escena no, pero ahí la cifra está en su piso y no ordena. |
| Lee las corridas de | [ALR-07](../../gen2/ALR-07/README.md) |
| Cuándo se escribió | 12 de noviembre de 2026, 02:26 UTC ([commit f204b66](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f204b66)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/f204b66/experiments/evidencia/ALR-14/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las detecciones, el 30 de octubre de 2026; la lectura final, el 25 de noviembre de 2026, 20:18 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | §17.5.4 · §18.3 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Regla más exigente en los dos, por escena: [`cr01_cr02_v2_sens_c`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_c.yaml)<br>Regla más exigente en los dos, por sujeto: [`cr01_cr02_v2_sens_c_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_c_subject.yaml), con BoT-SORT<br>Más exigente solo con el casco, por escena: [`cr01_cr02_v2_sens_casco`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_casco.yaml)<br>Más exigente solo con el casco, por sujeto: [`cr01_cr02_v2_sens_casco_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_casco_subject.yaml), con BoT-SORT<br>Más exigente solo con el chaleco, por escena: [`cr01_cr02_v2_sens_chaleco`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_chaleco.yaml)<br>Más exigente solo con el chaleco, por sujeto: [`cr01_cr02_v2_sens_chaleco_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_chaleco_subject.yaml), con BoT-SORT |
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
| [`entorno.json`](entorno.json) | El equipo, las versiones y los commits de la última lectura, la que siguió a cada persona (25 de noviembre). Las imágenes de contenedor con que corrió lo demás (12 de noviembre) están en [`PLAT-01.hasta-etapa-5`](../PLAT-01.hasta-etapa-5/) |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`enmiendas/`](enmiendas/) | Lo que decía esta prueba antes de una enmienda. No es lo vigente |
