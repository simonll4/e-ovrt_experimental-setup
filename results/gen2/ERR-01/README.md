# Por qué da falsas alarmas en obra real (ERR-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › ERR-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Por qué se equivoca en obra real?

**Qué dio.** En 126 de las 137 falsas alarmas el casco o el chaleco estaba puesto, y el detector no lo vio (49) o lo vio de a ratos (77).

**Qué se concluye.** El límite es que el detector no ve, o ve de a ratos, el casco o el chaleco que la persona tiene puesto. La zona que mira la regla explica 1. Esas personas ocupan poco del cuadro (la mitad mide menos de 195 píxeles de alto, sobre 1.080), pero cuánto pesa el tamaño no se midió aparte. Y 38 son de más, sobre alguien que ya tenía una.

## Los números

| Causa | Con BoT-SORT (el de la plataforma) | Con el algoritmo de la primera versión |
|---|---|---|
| **El casco o el chaleco se vio de a ratos**. Estaba puesto, pero no se lo vio lo bastante seguido para dar la falta por resuelta | 77 | 85 |
| **El casco o el chaleco no se vio**. Estaba puesto y el detector no lo encontró sobre la persona | 49 | 109 |
| **No se puede saber**. La referencia dice que en esa persona no se distingue | 6 | 21 |
| **No es una persona de la referencia**. La caja no coincide con nadie anotado | 2 | 84 |
| **Persona parcial**. La caja cubre solo una parte de alguien | 1 | 15 |
| **El casco o el chaleco quedó fuera de la zona que mira la regla** | 1 | 0 |
| **El casco o el chaleco podía ser de dos personas** | 0 | 8 |
| **La referencia marca la falta**, breve o fuera de un episodio | 1 | 1 |
| **Total** | 137 | 323 |
| **De ellas, de más sobre una persona que ya tenía una** | 38 | 93 |

Las 38 de más ya están contadas en las causas. La segunda columna es la misma cuenta con el algoritmo de seguimiento anterior.

![Las falsas alarmas de obra real por sujeto, según su causa.](capturas/figura-07-falsas-alarmas-por-causa.png)

*Las falsas alarmas de obra real por sujeto, según su causa.*

## Cómo se controló

La causa la asigna un programa. Para controlarlo se eligieron 20 alertas, hasta cinco de cada causa, y se miró el cuadro de cada una sin saber qué causa tenía. Una IA propuso qué se veía y una persona del equipo lo revisó, sin cambiar ninguna propuesta. **Coincidió con el programa en 75 % de los casos (kappa 0,561).** En las 11 donde el programa decía que el casco o el chaleco estaba puesto, se lo vio puesto en 11. En las 2 donde decía que no había nadie anotado se vio a una persona: es la misma en las dos, medio tapada por un semáforo, y la referencia no la tiene. La muestra es chica y se mira un solo cuadro, así que controla el criterio, no reemplaza a una segunda revisión completa.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las 137 falsas alarmas de ALR-08, comparadas una por una con la referencia y asignadas a una causa con un criterio escrito antes. |
| Qué se esperaba | Las mismas cantidades que en la medición con que se eligió BoT-SORT. |
| Lee las corridas de | [ALR-07](../../gen2/ALR-07/README.md) [ALR-08](../../gen2/ALR-08/README.md) |
| Cuándo se escribió | 29 de octubre de 2026, 02:42 UTC ([commit f0229fb](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f0229fb)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/f0229fb/experiments/evidencia/ERR-01/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | 29 de noviembre de 2026, 22:43 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | §17.5.4 · §18.3 · §17.5.7 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`muestra.json`](muestra.json) | Los casos elegidos para la revisión a ciegas |
| [`revision_humana.csv`](revision_humana.csv) | El resultado de la revisión a ciegas |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`ERR-01.descartada-2026-11-25T201829+0000/`](../ERR-01.descartada-2026-11-25T201829+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
