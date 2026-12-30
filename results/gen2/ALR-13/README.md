# Una regla más exigente, en el rodaje (ALR-13)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué agrega la plataforma sobre la detección?](../../preguntas/que-agrega.md) › ALR-13 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Mejora exigir más confianza para dar por puesto el casco o el chaleco?

**Qué dio.** No: por escena, F1 0,730 exigiendo más en los dos, 0,771 solo en el casco y 0,795 solo en el chaleco, contra 0,841 de la regla oficial.

**Qué se concluye.** Las seis lecturas quedan por debajo de la regla oficial, que no se cambió.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Regla más exigente en los dos, por escena | 27 de 33 | 14 | 2 | 2 | 0,659 | 0,818 | **0,730** |
| Regla más exigente en los dos, por sujeto | 31 de 33 | 9 | 2 | 3 | 0,775 | 0,939 | **0,849** |
| Más exigente solo con el casco, por escena | 27 de 33 | 10 | 0 | 6 | 0,730 | 0,818 | **0,771** |
| Más exigente solo con el casco, por sujeto | 31 de 33 | 3 | 0 | 7 | 0,912 | 0,939 | **0,925** |
| Más exigente solo con el chaleco, por escena | 29 de 33 | 11 | 2 | 4 | 0,725 | 0,879 | **0,795** |
| Más exigente solo con el chaleco, por sujeto | 32 de 33 | 8 | 2 | 4 | 0,800 | 0,970 | **0,877** |

Las lecturas por sujeto ya se habían medido en noviembre, al elegir BoT-SORT, y acá dieron lo mismo.

No se calculó si la diferencia con [ALR-01](../../gen2/ALR-01/README.md) es firme. Son 33 episodios, y una de uno o dos conviene leerla como un empate.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las detecciones de ALR-01, releídas con reglas que piden más confianza al casco (y miran una zona más chica de la cabeza) y al chaleco. |
| Qué se esperaba | Un F1 igual o mejor en el rodaje, con el costo en obra real ([ALR-14](../../gen2/ALR-14/README.md)). No se cumplió: el F1 bajó en las seis lecturas. |
| Lee las corridas de | [ALR-01](../../gen2/ALR-01/README.md) |
| Cuándo se escribió | 12 de noviembre de 2026, 02:26 UTC ([commit f204b66](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f204b66)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/f204b66/experiments/evidencia/ALR-13/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las detecciones, el 30 de octubre de 2026; la lectura final, el 25 de noviembre de 2026, 20:13 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | §17.5.4 · §17.5.7 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Regla más exigente en los dos, por escena: [`cr01_cr02_v2_sens_c`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_c.yaml)<br>Regla más exigente en los dos, por sujeto: [`cr01_cr02_v2_sens_c_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_c_subject.yaml), con BoT-SORT<br>Más exigente solo con el casco, por escena: [`cr01_cr02_v2_sens_casco`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_casco.yaml)<br>Más exigente solo con el casco, por sujeto: [`cr01_cr02_v2_sens_casco_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_casco_subject.yaml), con BoT-SORT<br>Más exigente solo con el chaleco, por escena: [`cr01_cr02_v2_sens_chaleco`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_chaleco.yaml)<br>Más exigente solo con el chaleco, por sujeto: [`cr01_cr02_v2_sens_chaleco_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_sens_chaleco_subject.yaml), con BoT-SORT |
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
