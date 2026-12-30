# El guion completo, en vivo (RT-04)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › RT-04 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿El sistema en vivo hace lo que dice el guion en cada escena?

**Qué dio.** En 16 de 23 tomas. Avisó la falta de casco en 14 de las 17 donde correspondía y la de chaleco en 2 de 6; no avisó en ninguna de las 3 sin infracción.

**Qué se concluye.** La falta de casco sale casi siempre. No salió en tres tomas: en dos la persona llevaba una gorra, que el detector toma por casco, y en otra sostenía el casco a la altura de la cintura, donde la regla por momentos lo contó como puesto. Desde la toma siguiente se pidió que colgara al costado: la falla cuenta, pero esa pose no se volvió a probar. La de chaleco es el punto débil. Al sacárselo, a veces sigue viendo uno sobre la ropa.

## Los números

| Escena | Tomas como el guion | Qué no salió |
|---|---|---|
| Se saca el casco | 2 de 3 | no avisó la falta de casco (1) |
| Se saca el casco, lejos de la cámara | 2 de 2 | — |
| Se saca el casco, en parte tapado | 1 de 1 | — |
| Se saca el chaleco | 2 de 3 | no avisó la falta de chaleco (1) |
| Se saca algo un instante (no debe avisar) | 2 de 2 | — |
| Se saca el casco, se lo pone y sigue en cuadro | 1 de 1 | — |
| Dos personas con todo puesto (no debe avisar) | 1 de 1 | — |
| Se saca el casco y el chaleco | 0 de 1 | no avisó la falta de chaleco (1) |
| Dos personas; se lo saca la primera | 1 de 1 | — |
| Dos personas que se cruzan; se lo saca la primera | 1 de 1 | — |
| Dos personas; se lo saca la segunda | 1 de 1 | — |
| Sale sin casco y vuelve a entrar | 1 de 1 | — |
| Con una gorra en lugar del casco | 0 de 2 | no avisó la falta de casco (2) |
| Con el casco en la mano | 1 de 1 | — |
| El guion corto de la demostración, casco y después chaleco | 0 de 2 | no avisó la falta de chaleco (2) |

| Medida | Resultado |
|---|---|
| Tomas como el guion, mirando la escena | 16 de 23 |
| Las mismas tomas, siguiendo a cada persona | 16 de 23 |
| Alertas antes de la acción (el guion no había abierto la infracción) | 0 |
| Sin casco: de la acción a la alerta confirmada (mediana) | 6,2 s |
| Sin chaleco: de la acción a la alerta confirmada (mediana) | 13,2 s |
| De la alerta confirmada a la entrega del aviso, la más lenta de 16 | 15,9 ms |
| De la captura al resultado por cuadro, p95 (960×540 a 5 fps) | 288,3 ms |
| Cuadros analizados por segundo, entre el primer y el último cuadro | 5,00 fps |
| Cuadros descartados (la cámara entregó más de los que se procesaron) | 0 |

Tres tomas se descartaron y se repitieron. En una el equipo no estaba listo. En las otras dos había una persona cortada en el borde del cuadro, y el sistema avisó por ella antes de la acción, tres veces en total. Es una falla conocida: a alguien que se ve a medias lo cuenta como una persona sin equipo.

![El aviso que llega por MQTT cuando se confirma una alerta.](capturas/figura-03-mensaje-del-broker.png)

*El aviso que llega por MQTT cuando se confirma una alerta.*

## Cómo se hizo

|  |  |
|---|---|
| Con qué | La cámara OAK-D, el perfil operativo y las escenas del rodaje repetidas en vivo, con dos personas del equipo y un guion que marca cada acción. |
| Qué se esperaba | Que avisaran las escenas con infracción sostenida y no las de control. Lo segundo se cumplió; lo primero, en 13 de 20 tomas. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/RT-04/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | Las tomas, el 7 de noviembre de 2026; la lectura final, el 25 de noviembre de 2026, 20:34 UTC |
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
| [`entorno.json`](entorno.json) | El equipo, las versiones y los commits de la última lectura. La plataforma del día de las tomas (7 de noviembre) está en [`PLAT-01.hasta-etapa-5`](../PLAT-01.hasta-etapa-5/) |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`enmiendas/`](enmiendas/) | Lo que decía esta prueba antes de una enmienda. No es lo vigente |
