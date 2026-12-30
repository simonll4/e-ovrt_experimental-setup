# Cuánto tarda la entrega del aviso (DIST-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué se construyó?](../../preguntas/que-se-construyo.md) › DIST-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Cuánto tarda en salir el aviso una vez confirmada la alerta?

**Qué dio.** En 95 de cada 100 de las 339 entregas, 22,9 milésimas de segundo o menos.

**Qué se concluye.** Enviar el aviso no demora la alerta; la espera la pone la regla.

## Los números

| Medida | Resultado |
|---|---|
| De la alerta a la entrega confirmada, p95 | 22,9 ms |
| Primera entrega de cada corrida, p95 | 15,9 ms |
| Avisos entregados | 339 |

Fueron 686 alertas: 339 se entregaron y las otras 347 las retuvo la propia distribución, que no repite el aviso de una misma falta en una misma cámara hasta que pasan 30 segundos. Quedan registradas igual. Se midió el 31 de octubre, así que las alertas por sujeto son las del algoritmo de seguimiento anterior; no se repitió, porque la demora de la entrega no depende de él.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las alertas de las corridas de clips del perfil operativo, entregadas por MQTT (un protocolo de mensajería) hasta que el servidor de mensajes confirma que las recibió. |
| Qué se esperaba | Decenas de milésimas de segundo. |
| Lee las corridas de | [ALR-01](../../gen2/ALR-01/README.md) [ALR-02](../../gen2/ALR-02/README.md) [ALR-07](../../gen2/ALR-07/README.md) [ALR-08](../../gen2/ALR-08/README.md) [DEN-01](../../gen2/DEN-01/README.md) [DEN-02](../../gen2/DEN-02/README.md) [DEN-03](../../gen2/DEN-03/README.md) [DEN-04](../../gen2/DEN-04/README.md) [DEN-05](../../gen2/DEN-05/README.md) [DEN-06](../../gen2/DEN-06/README.md) |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/DIST-01/prueba.yaml). Última enmienda, 30 de octubre de 2026, 02:35 UTC ([commit b6a4cc0](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/b6a4cc0)) |
| Cuándo corrió | 31 de octubre de 2026, 01:34 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 54 · §17.5.5 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
