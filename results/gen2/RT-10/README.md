# En vivo y releída, por sujeto (RT-10)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué se construyó?](../../preguntas/que-se-construyo.md) › RT-10 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Pasa lo mismo cuando el sistema sigue a cada persona?

**Qué dio.** Sí: 0 eventos perdidos y las mismas 2 alertas, con las mismas identidades.

**Qué se concluye.** Releer por sujeto una toma en vivo equivale a haberla leído así en el momento.

## Los números

| Medida | Resultado |
|---|---|
| Vivo y relectura producen los mismos eventos y alertas | sí |
| Eventos perdidos en el bus | 0 |
| Alertas de la corrida | 2 |

No mide cuánto tarda la lectura por sujeto en vivo.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Un clip del rodaje con dos personas que se cruzan, en vivo y releído, por sujeto con BoT-SORT. |
| Qué se esperaba | Ningún evento perdido y la misma salida. |
| Cuándo se escribió | 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | 25 de noviembre de 2026, 20:38 UTC |
| Frente a la medición anterior | **Idéntica.** Es una prueba nueva, sin medición anterior. Lo anotado de antes era lo que tenía que dar (ningún evento perdido y la misma salida), y es lo que dio. |
| Estado | completa |
| En el informe | §17.5.5 · Tabla 54 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Siguiendo a cada persona: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml), con BoT-SORT |
| Material | Un clip del rodaje con dos personas que se cruzan, leído de un archivo y enviado por el camino del vivo, sin descartar cuadros |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
