# En vivo con otro chaleco (RT-07)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › RT-07 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Reconoce un chaleco distinto, amarillo y sin bandas reflectantes?

**Qué dio.** Puesto, sí: el detector lo marcó en casi todos los cuadros y con confianza alta. Pero al sacárselo no avisó en ninguna de las 7 tomas donde correspondía. En total, 2 de 9 como el guion.

**Qué se concluye.** Sobre la remera el detector sigue marcando un chaleco que ya no está. Qué pasa con otra ropa lo mira [RT-09](../../gen2/RT-09/README.md).

## Los números

| Escena | Tomas como el guion | Qué no salió |
|---|---|---|
| Se saca el casco | 2 de 2 | — |
| Se saca el chaleco | 0 de 3 | no avisó la falta de chaleco (3) |
| Se saca el casco y el chaleco | 0 de 1 | no avisó la falta de chaleco (1) |
| El guion corto de la demostración, casco y después chaleco | 0 de 3 | no avisó la falta de chaleco (3) |

| Medida | Resultado |
|---|---|
| Tomas como el guion, mirando la escena | 2 de 9 |
| Las mismas tomas, siguiendo a cada persona | 2 de 9 |
| Alertas antes de la acción (el guion no había abierto la infracción) | 0 |
| Sin casco: de la acción a la alerta confirmada (mediana) | 6,5 s |
| De la alerta confirmada a la entrega del aviso, la más lenta de 6 | 23,9 ms |
| De la captura al resultado por cuadro, p95 (960×540 a 5 fps) | 287,7 ms |
| Cuadros analizados por segundo, entre el primer y el último cuadro | 4,99 fps |
| Cuadros descartados (la cámara entregó más de los que se procesaron) | 4 |

Que no haya falsas alarmas con el chaleco puesto no alcanza para decir que lo reconoce, porque el chaleco que marca de más sobre la remera también apaga la alerta. Lo que los distingue es la confianza. En las cinco tomas en que no se lo saca (dos de esta prueba y tres de [RT-08](../../gen2/RT-08/README.md)) la mediana fue de 0,86 a 0,89; la del falso, con esta cámara, de 0,56 a 0,75.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | La cámara OAK-D, el perfil operativo y el chaleco amarillo, con una remera lisa y oscura debajo. |
| Qué se esperaba | Sin un pronóstico fuerte. Podía no reconocer el chaleco, o reconocerlo y avisar al sacárselo. |
| Cuándo se escribió | 1 de noviembre de 2026, 18:38 UTC ([commit 363977c](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/363977c)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/363977c/experiments/evidencia/RT-07/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las tomas, el 1 de noviembre de 2026; la lectura final, el 25 de noviembre de 2026, 20:35 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 54 · §17.5.5 |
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
| [`entorno.json`](entorno.json) | El equipo, las versiones y los commits de la última lectura. La plataforma del día de las tomas (1 de noviembre) está en [`PLAT-01.F7-jornada-1`](../PLAT-01.F7-jornada-1/) |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`enmiendas/`](enmiendas/) | Lo que decía esta prueba antes de una enmienda. No es lo vigente |
