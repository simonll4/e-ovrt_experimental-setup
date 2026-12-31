# La demora de cada cuadro en vivo (RT-03)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › RT-03 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Cuánto tarda cada cuadro en vivo, desde que la cámara lo capta hasta que está analizado?

**Qué dio.** En 95 de cada 100 cuadros, 495 milésimas de segundo o menos, y se analizan 4,97 de los 5 cuadros por segundo de la cámara.

**Qué se concluye.** A ese ritmo el análisis sigue a la cámara. En una de las tres tomas se atrasó durante unos 12 segundos, descartó 6 cuadros y se recuperó solo.

**Qué faltó.** La prueba quedó parcial. La configuración de 1080p a 30 cuadros por segundo: se retiró sin correrla. En ese equipo, a la plataforma le llegan menos de 200 megabits por segundo de la cámara, y esa configuración necesita unos 750. Se habría medido la conexión, no el sistema. El detector tampoco aprovecharía esa resolución, porque reduce cada cuadro a 560 píxeles de ancho.

## Los números

| Milésimas de segundo (p50 · p95) | Cuadros | De la cámara al equipo | Análisis del cuadro (G2A) | De la captura al resultado |
|---|---|---|---|---|
| Toma 1 | 300 | 65 · 88 | 152 · 237 | 217 · 309 |
| Toma 2 | 294 | 65 · 90 | 164 · 542 | 228 · 611 |
| Toma 3 | 300 | 66 · 87 | 150 · 201 | 218 · 273 |
| **Las tres juntas** | 894 | 65 · 89 | 154 · 427 | 220 · 495 |

| Medida | Resultado |
|---|---|
| FPS efectivos: cuadros analizados por segundo, entre el primer y el último cuadro (960×540 a 5 fps) | 4,97 fps |
| G2A (latencia por cuadro), p95 (960×540 a 5 fps) | 426,5 ms |
| De la cámara al equipo, p50 (960×540 a 5 fps) | 65,2 ms |
| De la captura al resultado, p95 (960×540 a 5 fps) | 495,3 ms |

La segunda toma tuvo unos 12 segundos en que todo tardó más, y no se encontró la causa. Las otras dos se parecen a las tomas del guion de la segunda jornada, donde 95 de cada 100 cuadros estuvieron listos en 288 milésimas de segundo o menos ([RT-04](../../gen2/RT-04/README.md)).

## Cómo se hizo

|  |  |
|---|---|
| Con qué | La cámara OAK-D a 960×540 y 5 cuadros por segundo, el perfil operativo y personas en cuadro. |
| Qué se esperaba | Sin valor pronosticado; cada toma debía tener al menos 250 cuadros. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | Las tomas, el 1 de noviembre de 2026; la lectura final, el 12 de noviembre de 2026, 22:35 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | parcial |
| En el informe | Tabla 54 · §17.5.5 |
| Volver a correrla | Son tomas en vivo: hacen falta la cámara, los cascos, los chalecos y las personas. [El guion de cada escena](../../../experiments/evidencia/RT-04/escenas.json) está publicado |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml) |
| Material | Tomas en vivo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`tomas/`](tomas/) | Las métricas de cada toma en vivo |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y los commits de la última lectura. La plataforma del día de las tomas (1 de noviembre) está en [`PLAT-01.F7-jornada-1`](../PLAT-01.F7-jornada-1/) |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
