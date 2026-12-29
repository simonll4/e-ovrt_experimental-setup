# ¿Qué agrega la plataforma sobre la detección?

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../README.md) › Las siete preguntas · [cómo leer los números](../README.md#cómo-leer-los-números)

Un modelo que detecta en cada cuadro no es una alarma: puede ver el casco en un cuadro y perderlo en el siguiente. Las reglas esperan a que la falta se sostenga (4 segundos sin casco, 7 sin chaleco) y recién entonces avisan. Mientras la falta sigue, no avisan de nuevo en cada cuadro.

En el rodaje, con una referencia de 33 episodios, mirar la escena detecta 29 y da 7 falsas alarmas (F1 0,841); seguir a cada persona detecta 32 y da 2 (F1 0,955). En los 4 clips sin infracción, unos 2 minutos en total, no hubo ninguna falsa alarma. Aparte, cada lectura repitió 8 avisos de una infracción que ya había avisado: pasa cuando el detector cree ver el casco o el chaleco por unos segundos y después lo pierde. No cuentan como falsas alarmas.

También se probaron otras formas de buscar la infracción, otros modelos y reglas más exigentes. En el rodaje, ninguna supera al perfil operativo.

## Alerta por episodio en el rodaje

*Tabla 53 del informe.*

|  | Recall | Precisión | F1 | Demora de la alerta, desde el inicio del episodio | Cobertura del episodio (SDR) | Falsas alarmas en los clips sin infracción | Prueba |
|---|---|---|---|---|---|---|---|
| Perfil operativo, por escena | 0,879 | 0,806 | 0,841 | 5,39 s | 0,690 | 0 | [ALR-01](../gen2/ALR-01/README.md) |
| Grounding DINO base, por escena | 0,727 | 0,632 | 0,676 | 5,00 s | 0,811 | 0 | [ALR-03](../gen2/ALR-03/README.md) |
| Grounding DINO base, por sujeto | 0,909 | 0,857 | 0,882 | 5,00 s | 0,811 | 0 | [ALR-03](../gen2/ALR-03/README.md) |
| Pedir la infracción directamente (E-DIR) | 0,182 | 0,146 | 0,162 | 6,57 s | 0,211 | 2 | [ALR-04](../gen2/ALR-04/README.md) |
| Sumar las dos formas (E-HYB) | 0,394 | 0,277 | 0,325 | 6,96 s | 0,732 | 2 | [ALR-05](../gen2/ALR-05/README.md) |
| Perfil operativo, por sujeto | 0,970 | 0,941 | 0,955 | 5,35 s | 0,690 | 0 | [ALR-02](../gen2/ALR-02/README.md) |
| Buscar cabezas descubiertas | 0,394 | 0,351 | 0,371 | 4,03 s | 0,939 | 1 | [ALR-06](../gen2/ALR-06/README.md) |
| YOLOE-26s, por escena | 0,515 | 0,293 | 0,374 | 4,43 s | 0,963 | 7 | [ALR-11](../gen2/ALR-11/README.md) |
| YOLOE-26s, por sujeto | 0,697 | 0,383 | 0,495 | 4,64 s | 0,963 | 8 | [ALR-11](../gen2/ALR-11/README.md) |
| YOLOE-26x, por escena | 0,485 | 0,281 | 0,356 | 3,92 s | 0,946 | 6 | [ALR-15](../gen2/ALR-15/README.md) |
| YOLOE-26x, por sujeto | 0,606 | 0,323 | 0,421 | 3,97 s | 0,946 | 7 | [ALR-15](../gen2/ALR-15/README.md) |
| Regla más exigente en los dos, por escena | 0,818 | 0,659 | 0,730 | 4,78 s | 0,844 | 2 | [ALR-13](../gen2/ALR-13/README.md) |
| Regla más exigente en los dos, por sujeto | 0,939 | 0,775 | 0,849 | 4,70 s | 0,844 | 2 | [ALR-13](../gen2/ALR-13/README.md) |
| Regla más exigente, solo en el casco, por escena | 0,818 | 0,730 | 0,771 | 5,36 s | 0,765 | 0 | [ALR-13](../gen2/ALR-13/README.md) |
| Regla más exigente, solo en el casco, por sujeto | 0,939 | 0,912 | 0,925 | 5,22 s | 0,765 | 0 | [ALR-13](../gen2/ALR-13/README.md) |
| Regla más exigente, solo en el chaleco, por escena | 0,879 | 0,725 | 0,795 | 4,85 s | 0,769 | 2 | [ALR-13](../gen2/ALR-13/README.md) |
| Regla más exigente, solo en el chaleco, por sujeto | 0,970 | 0,800 | 0,877 | 4,84 s | 0,769 | 2 | [ALR-13](../gen2/ALR-13/README.md) |

El F1 no cuenta las falsas alarmas de los clips sin infracción, que van en la última columna, ni los avisos repetidos, que están en la página de cada prueba. La demora incluye la espera que exige la regla y promedia casco y chaleco, que esperan distinto (4 y 7 segundos). La cobertura (SDR) es la parte del episodio en que el detector mostró la falta de forma sostenida. En dos filas, los 7 episodios de chaleco cuentan como perdidos sin que se los haya puesto a prueba: buscar cabezas descubiertas mira solo la falta de casco, y al pedir la infracción directamente la frase del chaleco no recibió ninguna caja ([ALR-04](../gen2/ALR-04/README.md)).

## Los algoritmos que siguen a cada persona

*§17.5.4 del informe.*

|  | Rodaje: F1 | Obra real: falsas alarmas en los clips sin infracción | Obra real: identidades por persona | Obra real: detecciones de persona sin identidad | Prueba |
|---|---|---|---|---|---|
| BoT-SORT, el de la plataforma | 0,955 | 137 | 2,06 | 43 % | [ALR-02](../gen2/ALR-02/README.md) [ALR-08](../gen2/ALR-08/README.md) [SEG-01](../gen2/SEG-01/README.md) |
| ByteTrack | 0,955 | 176 | 2,21 | 34 % | [ALR-02](../gen2/ALR-02/README.md) [ALR-08](../gen2/ALR-08/README.md) [SEG-01](../gen2/SEG-01/README.md) |
| El de la primera versión | 0,899 | 323 | 7,35 | 0 % | [ALR-02](../gen2/ALR-02/README.md) [ALR-08](../gen2/ALR-08/README.md) [SEG-01](../gen2/SEG-01/README.md) |
| El de la primera versión, sin juzgar a la persona vista con menos de 0,70 de confianza | 0,955 | 74 | — | — | [ALR-02](../gen2/ALR-02/README.md) [ALR-08](../gen2/ALR-08/README.md) |

Son las mismas detecciones, leídas con cada algoritmo de seguimiento. BoT-SORT no le da una identidad a una persona hasta que el detector la ve con confianza alta, y a quien no tiene identidad no se lo juzga. La última fila aplica esa exigencia al algoritmo anterior y llega a lo mismo en el rodaje: la mejora frente a él viene de ahí, no de asociar mejor. A todos les da una identidad, pero en obra real deja sin juzgar al 62 % de las detecciones de persona ([por qué no se eligió](../README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha)). Con BoT-SORT, el 43 % de las detecciones de persona queda sin identidad y sin juzgar. Una parte son tan dudosas que la regla no las juzgaría con ningún algoritmo.

## Las pruebas de esta pregunta

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [ALR-01](../gen2/ALR-01/README.md)<br>*repetición* | ¿Cuántas infracciones del rodaje detecta mirando la escena entera? | 29 de 33, con 7 falsas alarmas en los clips con infracción y 0 en los 4 clips donde no pasa nada (F1 0,841). Es el resultado principal de la lectura por escena, la que se usa cuando hay una persona en cuadro. |
| [ALR-02](../gen2/ALR-02/README.md)<br>*repetición* | ¿Mejora si el sistema sigue a cada persona en vez de mirar la escena? | Sí: detecta 32 de 33 y baja a 2 las falsas alarmas (F1 0,955 contra 0,841). La mejora tiene dos partes parecidas, llevar la cuenta de cada identidad por separado y no juzgar a quien se ve con poca confianza ([DEN-07](../gen2/DEN-07/README.md)). |
| [ALR-03](../gen2/ALR-03/README.md)<br>*medición nueva* | ¿Avisa mejor con el modelo más grande de la familia? | No: F1 0,676 por escena y 0,882 por sujeto, contra 0,841 y 0,955 del perfil operativo. Un modelo más grande no avisa mejor: por escena se le escapan 9 episodios, contra 4. |
| [ALR-04](../gen2/ALR-04/README.md)<br>*repetición* | ¿Y si se le pide directamente «persona sin casco», de punta a punta? | Detecta 6 de 33, todas de casco, y da 35 falsas alarmas en los clips con infracción (precisión 0,15). Queda muy por debajo de la precisión de 0,5 que se había exigido antes de medir, y se descartó. |
| [ALR-05](../gen2/ALR-05/README.md)<br>*repetición* | ¿Mejora sumar las dos formas, deducir la falta y además pedirla? | No: detecta 13 de 33 (F1 0,325), contra 29 de la forma deducida sola. La forma directa marca sin casco a personas que lo tienen puesto. Eso dispara la alerta antes de tiempo y tapa la verdadera. |
| [ALR-06](../gen2/ALR-06/README.md)<br>*medición nueva* | ¿Sirve buscar cabezas descubiertas para avisar la falta de casco? | No: detecta 13 de 26 faltas de casco, con 24 falsas alarmas. Deduciendo la falta desde las mismas detecciones se detectan 19 de esas 26, con 9. Incluso con el modelo que más cabezas descubiertas encuentra en imágenes, conviene deducir la falta. |
| [ALR-11](../gen2/ALR-11/README.md)<br>*medición nueva* | ¿Avisa bien en el rodaje YOLOE-26s, que en vivo salió siempre como el guion? | No: F1 0,374 por escena y 0,495 por sujeto, con 7 falsas alarmas por escena en los 4 clips donde no pasa nada. Lo que hizo bien en vivo, de cerca y con una persona, no se sostiene en los clips. |
| [ALR-13](../gen2/ALR-13/README.md)<br>*medición nueva* | ¿Mejora exigir más confianza para dar por puesto el casco o el chaleco? | No: por escena, F1 0,730 exigiendo más en los dos, 0,771 solo en el casco y 0,795 solo en el chaleco, contra 0,841 de la regla oficial. Las seis lecturas quedan por debajo de la regla oficial, que no se cambió. |
| [ALR-15](../gen2/ALR-15/README.md)<br>*medición nueva* | ¿Y el YOLOE grande, que en imágenes ve los cascos como el perfil operativo? | Tampoco: F1 0,356 por escena y 0,421 por sujeto, con 6 falsas alarmas por escena en los 4 clips donde no pasa nada. Queda lejos del perfil operativo y no se distingue de YOLOE-26s. Ver bien el casco en imágenes sueltas no alcanza para alertar bien en video. |

## Qué no dicen estos resultados

- Seguir a cada persona mejora en las cuatro cadencias medidas, pero la ventaja solo es firme en 2 de 4 ([DEN-07](../gen2/DEN-07/README.md)). Esa cuenta sortea clips, que son tomas repetidas de 13 escenas. Sorteando escenas enteras queda firme en una sola, la de unos 4 cuadros por segundo, y corrigiendo por las 22 comparaciones que se miraron, en ninguna.
- Entre modelos, la ventaja del perfil operativo es firme con 30 cuadros por segundo: se calculó después de la campaña, sobre las mismas evaluaciones. Con 15 o menos no se distingue de Grounding DINO base. Entre los dos YOLOE la diferencia no es firme. Entre formas de buscar la infracción y entre reglas no se calculó, y las diferencias de un episodio o dos conviene leerlas como un empate.
- El evaluador empareja el aviso con la infracción por la falta y el momento, no por la persona. Se revisó aparte, aviso por aviso: en el rodaje ([ALR-02](../gen2/ALR-02/README.md)), los 32 aciertos por sujeto señalan a quien estaba en falta, aunque en 29 había una sola persona en cuadro: no alcanza para decir que distingue quién está en falta entre varias. En obra real, el único acierto señala a otra persona ([ver](obra-real.md)).
- Cada clip de la referencia lo anotó una sola persona, sin doble anotación.
- El algoritmo que sigue a cada persona [se cambió con la campaña en marcha](../README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha), y se eligió sobre estos mismos clips.
- El rodaje son escenas actuadas. En obra real el resultado es otro ([ver](obra-real.md)).

← [¿Cómo conviene expresar la infracción?](como-expresar.md) · [¿Funciona en vivo?](en-vivo.md) →
