# La demora propia de la plataforma (RT-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › RT-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Cuánto demora la plataforma en sí, sin contar al modelo?

**Qué dio.** 16 milésimas de segundo por cuadro en la mitad de los casos, y 20 o menos en 95 de cada 100.

**Qué se concluye.** Mover y registrar cada cuadro cuesta poco. Lo que tarda es el modelo.

## Los números

| Medida | Resultado |
|---|---|
| G2A (latencia por cuadro), p50, con detector simulado | 15,8 ms |
| G2A (latencia por cuadro), p95, con detector simulado | 19,5 ms |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | La cadena completa en vivo, con un detector simulado que no calcula nada. |
| Qué se esperaba | Decenas de milésimas de segundo. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 31 de octubre de 2026, 01:34 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 54 · §17.5.5 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Un detector simulado](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/mock.yaml) |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Material | Un clip del rodaje, 300 cuadros |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
