# En vivo con una cámara IP (RT-06)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › RT-06 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Funciona igual con una cámara IP común?

**Qué dio.** Sí: 5 de 6 tomas como el guion con el video secundario de la cámara y 2 de 2 con el principal. En la que falló, con dos personas muy juntas y todo puesto, avisó dos veces sin motivo.

**Qué se concluye.** La cadena funciona también con una cámara IP, cambiando solo la configuración. Son 8 tomas, que no alcanzan para comparar las dos cámaras. Esta entrega más cuadros de los que se analizan, y los que sobran se descartan.

## Los números

| Escena | Video de la cámara | Tomas como el guion | Qué no salió |
|---|---|---|---|
| Se saca el casco | secundario | 2 de 2 | — |
| Se saca el chaleco | secundario | 2 de 2 | — |
| Dos personas con todo puesto (no debe avisar) | secundario | 1 de 2 | avisó la falta de casco sin motivo (1); avisó la falta de chaleco sin motivo (1) |
| Se saca el casco | principal | 1 de 1 | — |
| Se saca el chaleco | principal | 1 de 1 | — |

| Medida | Resultado |
|---|---|
| Tomas como el guion, mirando la escena, video secundario | 5 de 6 |
| Las mismas tomas, siguiendo a cada persona, video secundario | 5 de 6 |
| Alertas antes de la acción (el guion no había abierto la infracción), video secundario | 2 |
| Sin casco: de la acción a la alerta confirmada (mediana), video secundario | 7,6 s |
| Sin chaleco: de la acción a la alerta confirmada (mediana), video secundario | 10,8 s |
| De la alerta confirmada a la entrega del aviso, la más lenta de 6, video secundario | 15,5 ms |
| Cuadros analizados por segundo, entre el primer y el último cuadro, video secundario | 6,93 fps |
| Cuadros descartados (la cámara entregó más de los que se procesaron), video secundario | 684 |
| G2A (latencia por cuadro), p95 (cámara IP, 768×432 a 10 fps), video secundario, sin la demora al descomprimir (unos 1,1 s) | 361,1 ms |
| Tomas como el guion, mirando la escena, video principal | 2 de 2 |
| Las mismas tomas, siguiendo a cada persona, video principal | 2 de 2 |
| Alertas antes de la acción (el guion no había abierto la infracción), video principal | 0 |
| Sin casco: de la acción a la alerta confirmada (mediana), video principal | 6,9 s |
| Sin chaleco: de la acción a la alerta confirmada (mediana), video principal | 10,4 s |
| De la alerta confirmada a la entrega del aviso, la más lenta de 2, video principal | 14,9 ms |
| Cuadros analizados por segundo, entre el primer y el último cuadro, video principal | 6,52 fps |
| Cuadros descartados (la cámara entregó más de los que se procesaron), video principal | 613 |
| G2A (latencia por cuadro), p95 (cámara IP, 1920×1080 a 15 fps), video principal, sin la demora al descomprimir (unos 0,7 s) | 328,5 ms |

**Al G2A de esta tabla le falta una demora.** Al descomprimir el video de esta cámara, el programa que lo lee retiene unos 11 cuadros: alrededor de 1,1 segundos con el video secundario y 0,7 con el principal. El tiempo de la acción a la alerta sí la incluye. Se encontró después de las pruebas ([cómo se calculó y cómo evitarla](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/usage.md#la-fuente)). La demora completa desde la captura no se puede medir: el video no trae la hora de cada cuadro.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Una cámara IP conectada por red, con tres escenas del guion, en sus dos calidades de video. |
| Qué se esperaba | Lo mismo que con la OAK-D en esas escenas: aviso sin casco y sin chaleco, y ninguno con todo puesto. Se cumplió en 7 de 8 tomas. |
| Cuándo se escribió | 1 de noviembre de 2026, 18:38 UTC ([commit 363977c](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/363977c)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/363977c/experiments/evidencia/RT-06/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las tomas, el 7 de noviembre de 2026; la lectura final, el 25 de noviembre de 2026, 20:34 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 54 · §17.5.5 · §17.3.10 |
| Volver a correrla | Son tomas en vivo: hacen falta la cámara, los cascos, los chalecos y las personas. [El guion de cada escena](../../../experiments/evidencia/RT-04/escenas.json) está publicado |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml)<br>Siguiendo a cada persona: [`cr01_cr02_v2_subject`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2_subject.yaml), con BoT-SORT |
| Material | Tomas en vivo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`tomas/`](tomas/) | Las métricas de cada toma en vivo |
| [`descartes.json`](descartes.json) | Las tomas descartadas y por qué |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y los commits de la última lectura. La plataforma del día de las tomas (7 de noviembre) está en [`PLAT-01.hasta-etapa-5`](../PLAT-01.hasta-etapa-5/) |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`enmiendas/`](enmiendas/) | Lo que decía esta prueba antes de una enmienda. No es lo vigente |
