# Alertas buscando cabezas descubiertas (ALR-06)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué agrega la plataforma sobre la detección?](../../preguntas/que-agrega.md) › ALR-06 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Sirve buscar cabezas descubiertas para avisar la falta de casco?

**Qué dio.** No: detecta 13 de 26 faltas de casco, con 24 falsas alarmas. Deduciendo la falta desde las mismas detecciones se detectan 19 de esas 26, con 9.

**Qué se concluye.** Incluso con el modelo que más cabezas descubiertas encuentra en imágenes, conviene deducir la falta.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Buscando cabezas descubiertas | 13 de 33 | 24 | 1 | 1 | 0,351 | 0,394 | **0,371** |
| Deduciendo la falta, con las mismas detecciones | 26 de 33 | 13 | 0 | 1 | 0,667 | 0,788 | **0,722** |

La lectura principal busca solo la falta de casco, y los 7 episodios sin chaleco le cuentan como perdidos. Por eso los dos F1 de la tabla no miden lo mismo.

No se calculó si la diferencia con [ALR-01](../../gen2/ALR-01/README.md) es firme. Son 33 episodios, y una de uno o dos conviene leerla como un empate.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Grounding DINO base, pidiéndole además «cabeza descubierta», sobre los clips del rodaje. |
| Qué se esperaba | Un valor distinto del de la etapa de desarrollo, porque se corrigió cómo se cargan los pesos de este modelo. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/ALR-06/prueba.yaml). Última enmienda, 30 de octubre de 2026, 02:35 UTC ([commit b6a4cc0](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/b6a4cc0)) |
| Cuándo corrió | 30 de octubre de 2026, 08:06 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 53 · §17.5.4 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO base](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-base-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» · «bare head» ([lista](../../../prompts/cr01_cr02_bench_v2.yaml)) |
| Reglas | Buscando cabezas descubiertas: [`cr01_bare_head_v1`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_bare_head_v1.yaml)<br>Deduciendo la falta, con las mismas detecciones: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml) |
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
