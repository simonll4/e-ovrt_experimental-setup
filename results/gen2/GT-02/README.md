# Si las conclusiones dependen de la anotación (GT-02)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Cuánto se puede confiar en estas cifras?](../../preguntas/confianza.md) › GT-02 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Cambiarían las conclusiones si la anotación estuviera un poco corrida?

**Qué dio.** Moviendo al azar los bordes de los episodios hasta medio segundo, 10 de las 12 comparaciones se sostienen siempre. Las otras dos, en el 98 % y el 73 % de los casos.

**Qué se concluye.** Casi todas las comparaciones aguantan medio segundo más o menos. La excepción es que 4 cuadros por segundo sean mejores que 2.

## Los números

| Conclusión | En qué parte de las referencias simuladas se sostiene |
|---|---|
| Seguir a cada persona supera a la escena, con todos los cuadros | 100 % |
| El perfil operativo no queda debajo de Grounding DINO base | 100 % |
| Pedir la infracción directamente no llega a la precisión exigida | 100 % |
| Deducir la falta supera a sumar las dos formas | 100 % |
| Deducir la falta supera a buscar cabezas descubiertas | 100 % |
| Seguir a cada persona supera a la escena, uno de cada 7 cuadros | 100 % |
| Seguir a cada persona supera a la escena, uno de cada 15 cuadros | 100 % |
| Seguir a cada persona supera a la escena, uno de cada 26 cuadros | 100 % |
| Todos los cuadros dan al menos lo mismo que uno de cada 7 | 98,2 % |
| Uno de cada 7 cuadros supera a uno de cada 15 | 73,1 % |
| Uno de cada 15 cuadros supera a uno de cada 26 | 100 % |
| En obra real, mirando la escena hay menos falsas alarmas que siguiendo a cada persona | 100 % |

Con los bordes corridos hasta dos segundos, las que comparan cantidades de cuadros se sostienen menos (la más débil, en el 61 % de los casos). Las demás, en el 95 % o más. En la de obra real solo se mueven faltas más cortas que el mínimo, que cambian unas pocas falsas alarmas: la diferencia entre las dos lecturas es mucho mayor.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las alertas de 14 lecturas de la campaña, vueltas a evaluar contra miles de referencias con los bordes movidos. |
| Qué se esperaba | Las 12 comparaciones, con la fracción en que se sostiene cada una. |
| Lee las corridas de | [ALR-01](../../gen2/ALR-01/README.md) [ALR-02](../../gen2/ALR-02/README.md) [ALR-03](../../gen2/ALR-03/README.md) [ALR-04](../../gen2/ALR-04/README.md) [ALR-05](../../gen2/ALR-05/README.md) [ALR-06](../../gen2/ALR-06/README.md) [ALR-07](../../gen2/ALR-07/README.md) [ALR-08](../../gen2/ALR-08/README.md) [DEN-01](../../gen2/DEN-01/README.md) [DEN-02](../../gen2/DEN-02/README.md) [DEN-03](../../gen2/DEN-03/README.md) [DEN-04](../../gen2/DEN-04/README.md) [DEN-05](../../gen2/DEN-05/README.md) [DEN-06](../../gen2/DEN-06/README.md) |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/GT-02/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | 25 de noviembre de 2026, 20:28 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | §17.5.7 (limitaciones) |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`GT-02.descartada-2026-11-25T202050+0000/`](../GT-02.descartada-2026-11-25T202050+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
