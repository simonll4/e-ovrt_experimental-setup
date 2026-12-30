# Alertas en el rodaje, con YOLOE-26x (ALR-15)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué agrega la plataforma sobre la detección?](../../preguntas/que-agrega.md) › ALR-15 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Y el YOLOE grande, que en imágenes ve los cascos como el perfil operativo?

**Qué dio.** Tampoco: F1 0,356 por escena y 0,421 por sujeto, con 6 falsas alarmas por escena en los 4 clips donde no pasa nada.

**Qué se concluye.** Queda lejos del perfil operativo y no se distingue de YOLOE-26s. Ver bien el casco en imágenes sueltas no alcanza para alertar bien en video.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Mirando la escena | 16 de 33 | 41 | 6 | 0 | 0,281 | 0,485 | **0,356** |
| Siguiendo a cada persona | 20 de 33 | 42 | 7 | 2 | 0,323 | 0,606 | **0,421** |

Una cuenta posterior a la campaña, sobre estas mismas evaluaciones, da que la diferencia con el perfil operativo es firme por escena y por sujeto, con los 30 cuadros por segundo del rodaje.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | YOLOE-26x sobre los clips del rodaje, con las mismas palabras y reglas que ALR-01. |
| Qué se esperaba | Un F1 por debajo del perfil operativo. Se cumplió. |
| Cuándo se escribió | 24 de noviembre de 2026, 04:58 UTC ([commit 818ec99](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/818ec99)) |
| Cuándo corrió | 25 de noviembre de 2026, 21:07 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 53 · §17.5.1 · §17.5.4 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [YOLOE-26x](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/yoloe/yoloe-26x.yaml), con la imagen llevada a 640 píxeles |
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
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
