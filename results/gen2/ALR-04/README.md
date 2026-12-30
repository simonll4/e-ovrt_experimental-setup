# Alertas pidiendo la infracción directamente (ALR-04)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué agrega la plataforma sobre la detección?](../../preguntas/que-agrega.md) › ALR-04 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Y si se le pide directamente «persona sin casco», de punta a punta?

**Qué dio.** Detecta 6 de 33, todas de casco, y da 35 falsas alarmas en los clips con infracción (precisión 0,15).

**Qué se concluye.** Queda muy por debajo de la precisión de 0,5 que se había exigido antes de medir, y se descartó.

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Mirando la escena | 6 de 33 | 35 | 2 | 2 | 0,146 | 0,182 | **0,162** |

**Fuera de la tabla.** Alertas que salieron durante una falta anotada demasiado corta para avisar: mirando la escena, 1. No son aciertos ni falsas alarmas; se cuentan aparte.

Las frases se pidieron juntas y la de chaleco no recibió ninguna caja. Por eso los 7 episodios de chaleco perdidos hablan de cómo se armó el pedido, no de lo que el modelo ve. El descarte no depende de eso: un control posterior, hecho en el equipo de desarrollo con cada frase por separado y menos cuadros por segundo, tampoco pasó de 0,15 de precisión.

No se calculó si la diferencia con [ALR-01](../../gen2/ALR-01/README.md) es firme. Son 33 episodios, y una de uno o dos conviene leerla como un empate.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | El perfil operativo con frases que describen la infracción entera, sobre los clips del rodaje. |
| Qué se esperaba | Los mismos valores que daban las alertas de la etapa de desarrollo con la referencia corregida. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/ALR-04/prueba.yaml). Última enmienda, 30 de octubre de 2026, 02:35 UTC ([commit b6a4cc0](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/b6a4cc0)) |
| Cuándo corrió | 30 de octubre de 2026, 06:43 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 53 · §17.5.4 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» ([lista](../../../prompts/eind_v1.yaml))<br>«construction worker without safety helmet» · «person without bright colored safety clothing» ([lista](../../../prompts/edir_v1.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_edir_v1`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_edir_v1.yaml) |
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
