# Si agrandar la imagen cambia las causas (ERR-02)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › ERR-02 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Cambian las causas con una imagen más grande?

**Qué dio.** El total casi no cambia: 179 falsas alarmas a 560 píxeles y 180 a 800. Las causas sí se corren: con la imagen más grande, las de un casco o un chaleco visto de a ratos bajan de 91 a 73, las de uno que no se vio suben de 78 a 90, y las que no se pueden juzgar, de 5 a 14.

**Qué se concluye.** La resolución de entrada no es la explicación. Lo que se había escrito antes como señal de que pesaba no ocurrió.

## Los números

| Causa | 560 píxeles | 800 píxeles |
|---|---|---|
| **El casco o el chaleco se vio de a ratos**. Estaba puesto, pero no se lo vio lo bastante seguido para dar la falta por resuelta | 91 | 73 |
| **El casco o el chaleco no se vio**. Estaba puesto y el detector no lo encontró sobre la persona | 78 | 90 |
| **No se puede saber**. La referencia dice que en esa persona no se distingue | 5 | 14 |
| **No es una persona de la referencia**. La caja no coincide con nadie anotado | 2 | 0 |
| **Persona parcial**. La caja cubre solo una parte de alguien | 1 | 2 |
| **El casco o el chaleco quedó fuera de la zona que mira la regla** | 0 | 0 |
| **El casco o el chaleco podía ser de dos personas** | 1 | 0 |
| **La referencia marca la falta**, breve o fuera de un episodio | 1 | 1 |
| **Total** | 179 | 180 |
| **De ellas, de más sobre una persona que ya tenía una** | 57 | 56 |

Estas cuentas ya se habían hecho en noviembre, al elegir BoT-SORT, y acá dieron lo mismo.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las falsas alarmas de ALR-09 y ALR-10, clasificadas con el criterio de ERR-01. |
| Qué se esperaba | Sin valores. Se dijo antes qué contaría como señal: que a 800 píxeles bajaran las de un casco o un chaleco no visto en personas de menos de 120 píxeles de alto. |
| Lee las corridas de | [ALR-09](../../gen2/ALR-09/README.md) [ALR-10](../../gen2/ALR-10/README.md) |
| Cuándo se escribió | 29 de octubre de 2026, 02:42 UTC ([commit f0229fb](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f0229fb)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/f0229fb/experiments/evidencia/ERR-02/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | 25 de noviembre de 2026, 20:20 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | §17.5.4 · §18.3 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`ERR-02.descartada-2026-11-25T201941+0000/`](../ERR-02.descartada-2026-11-25T201941+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
