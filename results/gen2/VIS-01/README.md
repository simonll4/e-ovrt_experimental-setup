# Cuadros anotados de aciertos y errores (VIS-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué pasa en obra real?](../../preguntas/obra-real.md) › VIS-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Cómo se ven un acierto y un error?

**Qué dio.** Se armaron 21 cuadros anotados del rodaje y 22 de obra real, elegidos con una regla escrita antes.

**Qué se concluye.** Los cuadros muestran personas y videos de terceros, así que no se publican. Acá queda el índice, con la huella de cada uno.

## Los números

| Medida | Resultado |
|---|---|
| Cuadros de aciertos en el rodaje | 7 |
| Cuadros de falsas alarmas en el rodaje | 9 |
| Cuadros de episodios perdidos en el rodaje | 5 |
| Cuadros de aciertos en obra real | 1 |
| Cuadros de episodios perdidos en obra real | 1 |
| Cuadros de la muestra de falsas alarmas de obra real | 20 |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las alertas de ALR-01, ALR-02 y ALR-08, dibujadas sobre su cuadro. |
| Qué se esperaba | Sin valores. Se fijó antes qué cuadros se elegían, para no elegirlos a mano. |
| Lee las corridas de | [ALR-01](../../gen2/ALR-01/README.md) [ALR-02](../../gen2/ALR-02/README.md) [ALR-07](../../gen2/ALR-07/README.md) [ALR-08](../../gen2/ALR-08/README.md) [ERR-01](../../gen2/ERR-01/README.md) |
| Cuándo se escribió | 29 de octubre de 2026, 02:42 UTC ([commit f0229fb](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f0229fb)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/f0229fb/experiments/evidencia/VIS-01/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | 25 de noviembre de 2026, 20:32 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | §17.5.4 · §18.3 · Anexo E |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`indice_cuadros.json`](indice_cuadros.json) | El índice de los cuadros anotados, con sus huellas |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`VIS-01.descartada-2026-11-25T203112+0000/`](../VIS-01.descartada-2026-11-25T203112+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
