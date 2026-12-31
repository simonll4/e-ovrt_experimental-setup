# Otro chaleco, con la cámara IP (RT-08)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › RT-08 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Pasa lo mismo con la cámara IP?

**Qué dio.** Sí: 2 de 4 tomas como el guion con el video secundario y 1 de 2 con el principal. Otra vez falla la falta de chaleco (0 de 3).

**Qué se concluye.** Con la misma remera, la falla se repite con otra cámara: no es de una sola. No separa cuánto pesan la ropa, el modelo y el encuadre.

## Los números

| Escena | Video de la cámara | Tomas como el guion | Qué no salió |
|---|---|---|---|
| Se saca el casco | secundario | 2 de 2 | — |
| Se saca el chaleco | secundario | 0 de 2 | no avisó la falta de chaleco (2) |
| Se saca el casco | principal | 1 de 1 | — |
| Se saca el chaleco | principal | 0 de 1 | no avisó la falta de chaleco (1) |

| Medida | Resultado |
|---|---|
| Tomas como el guion, mirando la escena, video secundario | 2 de 4 |
| Las mismas tomas, siguiendo a cada persona, video secundario | 2 de 4 |
| Alertas antes de la acción (el guion no había abierto la infracción), video secundario | 0 |
| Sin casco: de la acción a la alerta confirmada (mediana), video secundario | 7,3 s |
| De la alerta confirmada a la entrega del aviso, la más lenta de 2, video secundario | 15,8 ms |
| Cuadros analizados por segundo, entre el primer y el último cuadro, video secundario | 7,03 fps |
| Cuadros descartados (la cámara entregó más de los que se procesaron), video secundario | 466 |
| G2A (latencia por cuadro), p95 (cámara IP, 768×432 a 10 fps), video secundario, sin la demora al descomprimir (unos 1,1 s) | 358,0 ms |
| Tomas como el guion, mirando la escena, video principal | 1 de 2 |
| Las mismas tomas, siguiendo a cada persona, video principal | 1 de 2 |
| Alertas antes de la acción (el guion no había abierto la infracción), video principal | 0 |
| Sin casco: de la acción a la alerta confirmada (mediana), video principal | 6,6 s |
| De la alerta confirmada a la entrega del aviso, la única que hubo, video principal | 14,5 ms |
| Cuadros analizados por segundo, entre el primer y el último cuadro, video principal | 6,50 fps |
| Cuadros descartados (la cámara entregó más de los que se procesaron), video principal | 615 |
| G2A (latencia por cuadro), p95 (cámara IP, 1920×1080 a 15 fps), video principal, sin la demora al descomprimir (unos 0,7 s) | 334,5 ms |

**Al G2A de esta tabla le falta una demora.** Al descomprimir el video de esta cámara, el programa que lo lee retiene unos 11 cuadros: alrededor de 1,1 segundos con el video secundario y 0,7 con el principal. El tiempo de la acción a la alerta sí la incluye. Se encontró después de las pruebas ([cómo se calculó y cómo evitarla](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/usage.md#la-fuente)). La demora completa desde la captura no se puede medir: el video no trae la hora de cada cuadro.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | La cámara IP, el perfil operativo y el mismo chaleco amarillo. |
| Qué se esperaba | Lo mismo que en RT-07 si el efecto era de la prenda. |
| Cuándo se escribió | 1 de noviembre de 2026, 18:44 UTC ([commit e8719b9](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e8719b9)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e8719b9/experiments/evidencia/RT-08/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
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
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y los commits de la última lectura. La plataforma del día de las tomas (1 de noviembre) está en [`PLAT-01.F7-jornada-1`](../PLAT-01.F7-jornada-1/) |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`enmiendas/`](enmiendas/) | Lo que decía esta prueba antes de una enmienda. No es lo vigente |
