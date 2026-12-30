# Si mantiene la identidad de cada persona (SEG-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › SEG-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿El sistema sabe que una persona es la misma a lo largo del video?

**Qué dio.** En el rodaje, casi siempre: 1,16 identidades por persona. En obra real, 2,06, y el 43 % de las detecciones de persona queda sin identidad.

**Qué se concluye.** En obra real la lectura por sujeto juzga solo a una parte de lo que se detecta. Por eso esa parte se dice siempre al lado de la cifra.

## Los números

| Dónde y con qué algoritmo | Identidades por persona | Cambios de identidad | Cambios por persona y minuto | Parte del tiempo en que la persona anotada tiene identidad | Detecciones de persona sin identidad |
|---|---|---|---|---|---|
| Rodaje, BoT-SORT (el de la plataforma) | 1,16 | 7 | 0,34 | 98 % | 2 % |
| Rodaje, ByteTrack | 1,20 | 9 | 0,43 | 98 % | 2 % |
| Rodaje, el de la primera versión | 1,67 | 32 | 1,54 | 99 % | 0 % |
| Obra real, BoT-SORT (el de la plataforma) | 2,06 | 162 | 1,79 | 65 % | 43 % |
| Obra real, ByteTrack | 2,21 | 210 | 2,32 | 72 % | 34 % |
| Obra real, el de la primera versión | 7,35 | 2.012 | 22,20 | 84 % | 0 % |

Las identidades por persona se promedian sobre las personas de la referencia que tuvieron al menos una: en obra real, 145 de las 217 anotadas con BoT-SORT y 191 con el algoritmo de la primera versión. Las otras no entran: el detector no las vio, o las vio con muy poca confianza para seguirlas. Los cambios por persona y minuto se dividen por todo el tiempo anotado, también el que la persona pasó sin identidad: contando solo el tiempo con identidad, en obra real son 2,74 con BoT-SORT y 26,3 con el algoritmo de la primera versión. No son métricas de seguimiento como MOTA, IDF1 u HOTA. Esas exigen una referencia con todas las personas anotadas, y esta no lo garantiza.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las detecciones de ALR-01 y ALR-07, comparadas con las trayectorias anotadas, con tres algoritmos de seguimiento. |
| Qué se esperaba | Los mismos valores que en la medición con que se eligió BoT-SORT. |
| Lee las corridas de | [ALR-01](../../gen2/ALR-01/README.md) [ALR-07](../../gen2/ALR-07/README.md) |
| Cuándo se escribió | 29 de octubre de 2026, 02:42 UTC ([commit f0229fb](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f0229fb)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/f0229fb/experiments/evidencia/SEG-01/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | 25 de noviembre de 2026, 20:30 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | §17.5.7 · §18.6 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`SEG-01.descartada-2026-11-25T202828+0000/`](../SEG-01.descartada-2026-11-25T202828+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
