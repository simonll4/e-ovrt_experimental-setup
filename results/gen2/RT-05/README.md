# Cuatro modelos en vivo (RT-05)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › RT-05 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Qué cambia en vivo con otro modelo o con una cámara más rápida?

**Qué dio.** Con la cámara a 15 cuadros por segundo, los dos Grounding DINO analizan unos 5 y los dos YOLOE, los 15. La falta de chaleco salió en 2 de 6 tomas con el perfil operativo y en todas con los otros tres.

**Qué se concluye.** De cerca y con una persona, los otros modelos anduvieron mejor con el chaleco. Son muy pocas tomas, y en los clips del rodaje el orden es otro.

**Qué faltó.** La prueba quedó parcial. Son 19 tomas de las 24 previstas. De las 8 combinaciones de modelo y cámara, 5 tienen las 3 tomas; Grounding DINO base a 15 cuadros por segundo y YOLOE-26x en las dos velocidades quedaron con una o dos. Faltaba tiempo, y el equipo recortó donde daba el resultado por decidido. Es un recorte hecho mirando resultados: por eso esas tres combinaciones no se leen como un resultado propio. El cierre firmado menciona solo lo segundo; lo del tiempo consta en las notas de ese día.

## Los números

| Modelo | Cuadros por segundo de la cámara | Analizados por segundo | Descartados | Avisó la falta de casco | Avisó la falta de chaleco | Segundos hasta el aviso, casco (mediana) | Segundos hasta el aviso, chaleco (mediana) | De la captura al resultado, p95 (ms) |
|---|---|---|---|---|---|---|---|---|
| Grounding DINO tiny (perfil operativo) | 5 | 5,0 | 0 | 3 de 3 | 1 de 3 | 6,2 | 19,8 (un solo aviso) | 274 |
| Grounding DINO tiny (perfil operativo) | 15 | 5,7 | 1.493 | 3 de 3 | 1 de 3 | 6,0 | 10,0 (un solo aviso) | 416 |
| Grounding DINO base | 5 | 5,0 | 0 | 3 de 3 | 3 de 3 | 5,9 | 9,0 | 322 |
| Grounding DINO base | 15 | 4,9 | 545 | 1 de 1 | 1 de 1 | 6,2 (un solo aviso) | 9,6 (un solo aviso) | 448 |
| YOLOE-26s | 5 | 5,0 | 0 | 3 de 3 | 3 de 3 | 5,6 | 8,6 | 148 |
| YOLOE-26s | 15 | 15,0 | 0 | 3 de 3 | 3 de 3 | 5,7 | 8,5 | 124 |
| YOLOE-26x | 5 | 5,0 | 0 | 1 de 1 | 1 de 1 | 5,9 (un solo aviso) | 8,8 (un solo aviso) | 166 |
| YOLOE-26x | 15 | 14,9 | 4 | 2 de 2 | 2 de 2 | 5,8 | 8,6 | 141 |

La tabla cuenta si avisó, no si la alerta se cerró. En 8 de las 9 tomas con YOLOE la de chaleco seguía abierta al terminar, pocos segundos después de pedirle a la persona que se lo pusiera; con los dos Grounding DINO se cerró en las 6 tomas en que había avisado. Además, en una toma con YOLOE-26x y la cámara a 15 cuadros por segundo hubo un aviso de chaleco antes de que la persona se lo sacara.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | El guion corto (se saca el casco y después el chaleco) con cada uno de los cuatro modelos y la cámara OAK-D a 5 y a 15 cuadros por segundo. |
| Qué se esperaba | Que YOLOE analizara más cuadros y Grounding DINO avisara de forma más confiable. Lo primero se cumplió; lo segundo no. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/RT-05/prueba.yaml). Última enmienda, 5 de noviembre de 2026, 03:58 UTC ([commit f1e5578](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f1e5578)) |
| Cuándo corrió | Las tomas, el 7 de noviembre de 2026; la lectura final, el 12 de noviembre de 2026, 22:35 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | parcial |
| En el informe | Tabla 54 · §17.5.5 |
| Volver a correrla | Son tomas en vivo: hacen falta la cámara, los cascos, los chalecos y las personas. [El guion de cada escena](../../../experiments/evidencia/RT-04/escenas.json) está publicado |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles<br>[Grounding DINO base](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-base-560.yaml), con la imagen llevada a 560 píxeles<br>[YOLOE-26s](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/yoloe/yoloe-26s.yaml), con la imagen llevada a 640 píxeles<br>[YOLOE-26x](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/yoloe/yoloe-26x.yaml), con la imagen llevada a 640 píxeles |
| Umbrales de confianza | Grounding DINO tiny: caja 0,30 · texto 0,25 · superposición entre cajas 0,50<br>Grounding DINO base: caja 0,30 · texto 0,25 · superposición entre cajas 0,50<br>YOLOE-26s: confianza 0,25<br>YOLOE-26x: confianza 0,25 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml) |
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
