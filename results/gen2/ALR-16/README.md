# Obra real, con YOLOE-26x (ALR-16)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › ALR-16 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Y con YOLOE-26x?

**Qué dio.** 23 falsas alarmas mirando la escena y 253 siguiendo a cada persona.

**Qué se concluye.** Tampoco lo resuelve un modelo más grande de la otra familia. La cifra por sujeto no compara modelos.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | De ellas, de casco | De ellas, de chaleco |
|---|---|---|---|---|---|
| Mirando la escena | 1 de 2 | 3 | **23** | 12 | 11 |
| Siguiendo a cada persona | 1 de 2 | 15 | **253** | 103 | 150 |

**Fuera de la tabla.** Alertas que salieron durante una falta anotada demasiado corta para avisar: mirando la escena, 1; siguiendo a cada persona, 3. No son aciertos ni falsas alarmas; se cuentan aparte.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | YOLOE-26x sobre los clips de obra real, con las mismas palabras y reglas. |
| Qué se esperaba | Más falsas alarmas que con el perfil operativo por sujeto. Se cumplió. |
| Cuándo se escribió | 24 de noviembre de 2026, 04:58 UTC ([commit 818ec99](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/818ec99)) |
| Cuándo corrió | 25 de noviembre de 2026, 21:29 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | §17.5.1 · §17.5.4 · §18.3 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [YOLOE-26x](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/yoloe/yoloe-26x.yaml), con la imagen llevada a 640 píxeles |
| Umbrales de confianza | confianza 0,25 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml)<br>Siguiendo a cada persona: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml), con BoT-SORT |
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
