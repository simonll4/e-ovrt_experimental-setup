# En vivo y releída, por escena (RT-02)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué se construyó?](../../preguntas/que-se-construyo.md) › RT-02 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Se pierde algo cuando corre en vivo? ¿Volver a evaluar lo grabado da lo mismo?

**Qué dio.** 0 eventos perdidos, y la relectura dio las mismas alertas.

**Qué se concluye.** Una corrida en vivo se puede volver a evaluar después con el mismo resultado.

## Los números

| Medida | Resultado |
|---|---|
| Vivo y relectura producen los mismos eventos y alertas | sí |
| Eventos perdidos en el bus | 0 |
| Alertas de la corrida | 1 |

El clip pasa a la velocidad del detector, no a la de una cámara. Con cámara tampoco se perdió ningún evento en las tomas de RT-04 a RT-09.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Un clip del rodaje que pasa en vivo por toda la cadena y después se relee desde lo guardado, por escena. |
| Qué se esperaba | Ningún evento perdido y la misma salida. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 31 de octubre de 2026, 01:37 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | §17.5.5 · Tabla 54 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml) |
| Material | Un clip del rodaje, leído de un archivo y enviado por el camino del vivo, sin descartar cuadros |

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
