# ¿Cuánto se puede confiar en estas cifras?

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../README.md) › Las siete preguntas · [cómo leer los números](../README.md#cómo-leer-los-números)

Cada prueba se escribió antes de correrla: qué se iba a medir, con qué y qué se esperaba. Su página dice en qué commit del repositorio quedó escrita y cuándo corrió.

Eso no quiere decir que siempre se midiera a ciegas. En 27 pruebas ya se sabía qué tenían que dar: se corrieron en el equipo final para comprobar que el resultado se repite, y se repitió campo por campo. En cinco de ellas no había una cifra anterior que repetir: cuatro comprueban que los archivos y el despliegue son los declarados ([INT-01](../gen2/INT-01/README.md), [INT-02](../gen2/INT-02/README.md), [INT-03](../gen2/INT-03/README.md) y [PLAT-01](../gen2/PLAT-01/README.md)), y [RT-10](../gen2/RT-10/README.md) es nueva y tenía escrito de antes lo que debía dar. Las otras 28 son combinaciones que no se habían medido enteras. En seis de ellas ([ALR-03](../gen2/ALR-03/README.md), [ALR-09](../gen2/ALR-09/README.md), [ALR-10](../gen2/ALR-10/README.md), [ALR-13](../gen2/ALR-13/README.md), [ALR-14](../gen2/ALR-14/README.md) y [ERR-02](../gen2/ERR-02/README.md)) la lectura por sujeto ya se conocía, de cuando se eligió el algoritmo de seguimiento, y se repitió igual. Cada una dice de qué clase es.

Datos, modelos y reglas se verificaron por huella: 6.477 imágenes, 47 videos y 33 archivos de los modelos (los pesos y su configuración) son exactamente los declarados.

También se midió cuánto dependen las conclusiones de la anotación. Moviendo al azar los bordes de los episodios hasta medio segundo, 10 de las 12 comparaciones se sostienen siempre. En la de obra real solo se mueven faltas más cortas que el mínimo, que cambian unas pocas falsas alarmas: la diferencia entre las dos lecturas es mucho mayor.

## Si se reproduce

*Anexo E del informe.*

|  | Resultado | Prueba |
|---|---|---|
| Pruebas escritas antes de correr | 55 | — |
| Idénticas a lo que tenían anotado de antes | 27 | — |
| Equivalentes, con la diferencia declarada | 0 | — |
| Otra combinación, sin una medición igual con que compararlas | 28 | — |
| Imágenes que coinciden con su huella | sí | [INT-01](../gen2/INT-01/README.md) |
| Videos y referencia que coinciden con su huella | sí | [INT-02](../gen2/INT-02/README.md) |
| Pesos de los modelos y configuración congelada | sí | [INT-03](../gen2/INT-03/README.md) |

«Idéntica» quiere decir que se repitieron los valores que la prueba tenía anotados de antes, no que la cifra sea igual a la que se publicó en la etapa de desarrollo: [qué cambió](../README.md#qué-cambió-desde-la-etapa-de-desarrollo).

## Contra qué se midió

*§17.5.7 del informe.*

|  | Resultado | Prueba |
|---|---|---|
| Marcas del operador cerca del inicio de cada episodio (medio segundo) | 32 de 33 | [GT-01](../gen2/GT-01/README.md) |
| Marcas del operador cerca del inicio de cada episodio (un segundo) | 33 de 33 | [GT-01](../gen2/GT-01/README.md) |
| Seguir a cada persona supera a la escena, con bordes movidos | 100 % | [GT-02](../gen2/GT-02/README.md) |
| El perfil operativo no queda por debajo de Grounding DINO base | 100 % | [GT-02](../gen2/GT-02/README.md) |
| Pedir la infracción directamente no llega a la precisión exigida | 100 % | [GT-02](../gen2/GT-02/README.md) |
| Deducir la falta supera a sumar las dos formas | 100 % | [GT-02](../gen2/GT-02/README.md) |
| Deducir la falta supera a buscar cabezas descubiertas | 100 % | [GT-02](../gen2/GT-02/README.md) |
| Todos los cuadros dan al menos lo mismo que uno de cada 7 | 98 % | [GT-02](../gen2/GT-02/README.md) |
| Uno de cada 7 cuadros supera a uno de cada 15 | 73 % | [GT-02](../gen2/GT-02/README.md) |
| Uno de cada 15 cuadros supera a uno de cada 26 | 100 % | [GT-02](../gen2/GT-02/README.md) |

Cada porcentaje dice en qué parte de las referencias simuladas, con los bordes movidos, se sostiene la conclusión.

## Las pruebas de esta pregunta

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [GT-01](../gen2/GT-01/README.md)<br>*repetición* | ¿La referencia marca bien cuándo empieza cada infracción? | 32 de 33 inicios coinciden a menos de medio segundo con la marca que hizo el operador al recortar el clip, y 33 de 33 a menos de un segundo. Los dos registros coinciden, pero no son del todo independientes. En la revisión de octubre de 2026 una parte de los clips se eligió porque no coincidían. Antes de corregirlos, 29 inicios estaban a menos de medio segundo de la marca y 30, a menos de uno. Cada corrección salió de mirar la imagen, no de copiar la marca ([la revisión](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/revision_dirigida_2026-10/README.md)). No reemplaza a una segunda persona anotando, que no hubo. |
| [GT-02](../gen2/GT-02/README.md)<br>*medición nueva* | ¿Cambiarían las conclusiones si la anotación estuviera un poco corrida? | Moviendo al azar los bordes de los episodios hasta medio segundo, 10 de las 12 comparaciones se sostienen siempre. Las otras dos, en el 98 % y el 73 % de los casos. Casi todas las comparaciones aguantan medio segundo más o menos. La excepción es que 4 cuadros por segundo sean mejores que 2. |
| [INT-01](../gen2/INT-01/README.md)<br>*repetición* | ¿Las imágenes del banco son las declaradas? | Sí: las 6.477 coinciden con su huella, y el banco se vuelve a armar idéntico a partir de los archivos de sus cuatro partes. Los resultados en imágenes se obtuvieron sobre el banco publicado. |
| [INT-02](../gen2/INT-02/README.md)<br>*repetición* | ¿Los videos y su referencia son los declarados? | Sí: los 47 videos y los 189 archivos de la referencia coinciden con su huella. Los resultados en video se obtuvieron sobre la referencia corregida y publicada. |
| [INT-03](../gen2/INT-03/README.md)<br>*repetición* | ¿Los modelos, las palabras y las reglas son los declarados? | Sí: los 33 archivos de los modelos (los pesos y su configuración), las listas de palabras y las reglas coinciden con su huella. La campaña arrancó con los modelos, las palabras y las reglas declarados. Es una verificación del punto de partida: con qué corrió cada prueba está en su página. Después se cambió el algoritmo que sigue a las personas ([por qué](../README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha)). |

## Qué no dicen estos resultados

- Cada clip de la referencia lo anotó una sola persona. No hubo doble anotación ni medida de acuerdo entre anotadores.
- La referencia se corrigió con resultados a la vista. En octubre, antes de la campaña, se revisaron ocho clips del rodaje con ayuda de una IA que ya había visto las alertas de la etapa de desarrollo. Con las mismas alertas, el F1 por escena pasó de 0,789 a 0,841 y por sujeto, de 0,930 a 0,899 ([cómo se hizo](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md#qué-cambió-en-la-referencia-y-cuándo)).
- Los números sueltos dependen de esa referencia. Las comparaciones hechas sobre la misma referencia dependen menos.
- Las conclusiones más frágiles son las que comparan, mirando la escena, una cantidad de cuadros con la siguiente. La más débil se sostiene en el 73 % de los casos con los bordes corridos hasta medio segundo, y en el 61 % con dos segundos.
- Los videos son los mismos de la etapa de desarrollo: no se guardó una parte sin mirar para medir al final.

← [¿Qué pasa en obra real?](obra-real.md)
