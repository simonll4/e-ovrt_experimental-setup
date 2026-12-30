# El estado de cada persona en video de obra real (PER-03)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Cómo conviene expresar la infracción?](../../preguntas/como-expresar.md) › PER-03 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Alcanza con mirar un cuadro para saber si a alguien le falta algo, en videos de obra real?

**Qué dio.** No: F1 0,031 en casco y 0,018 en chaleco. Encuentra una parte de las faltas (recall 0,47 y 0,32), pero de lo que marca casi nada lo es (precisión 0,016 y 0,009).

**Qué se concluye.** En obra real un cuadro suelto no decide nada. Las faltas son muy pocas, y eso explica una parte de la precisión tan baja, no toda.

## Los números

| Medida | Resultado |
|---|---|
| F1, sin casco | 0,031 |
| Precisión, sin casco | 0,016 |
| Recall, sin casco | 0,467 |
| F1, sin chaleco | 0,018 |
| Precisión, sin chaleco | 0,009 |
| Recall, sin chaleco | 0,318 |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | El perfil operativo sobre 17 clips de obra real (los 13 de las alertas y otros cuatro), dos cuadros por segundo, sin las reglas temporales. Cuenta personas en cada cuadro, no personas distintas. Las que no se alcanzaban a juzgar no están en la referencia, pero si el sistema marca una falta sobre una de ellas cuenta como error. |
| Qué se esperaba | Los mismos valores que en la etapa de desarrollo. |
| Lee las corridas de | [ALR-07](../../gen2/ALR-07/README.md) |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 31 de octubre de 2026, 01:27 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 52 (video) · §17.5.3 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Material | 17 clips de obra real, uno de cada 15 cuadros |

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
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
