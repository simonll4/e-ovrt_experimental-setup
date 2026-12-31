# ¿Funciona en vivo?

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../README.md) › Las siete preguntas · [cómo leer los números](../README.md#cómo-leer-los-números)

Con la cámara de la demostración, la cadena analiza 5 cuadros por segundo. En las 23 tomas del guion no descartó ninguno; en las demás pruebas a ese ritmo, 10 de unos 7.200. Desde que se le pide a la persona sacarse el casco hasta que la alerta se confirma pasan 6,2 segundos (mediana). La mayor parte es espera a propósito: la regla exige que la falta dure 4 segundos. El resto es lo que tarda la persona en sacárselo y el detector en dejar de verlo. Aparte, uno de cada cinco cuadros tardó más de 0,25 segundos de la captura al resultado, lo máximo que el equipo había estimado antes de medir; casi no cambia cuándo sale la alerta.

En 16 de 23 tomas pasó lo que decía el guion. Alertó en 14 de las 17 donde alguien quedaba sin casco, en 2 de las 6 sin chaleco, y en ninguna de las 3 donde no pasaba nada. Con una cámara IP, en cambio, una de las 2 tomas sin infracción dio dos avisos sin motivo ([RT-06](../gen2/RT-06/README.md)).

Mirar menos cuadros cuesta. Con unos 4 por segundo, un ritmo parecido al de la cámara, el F1 por escena en los clips del rodaje pasa de 0,841 a 0,746. Lo que se pierde es la falta de chaleco: de 7 episodios se detectan 2, contra 7 con todos los cuadros. La falta de casco se mantiene (23 de 26, contra 22). Con uno por segundo la pérdida es grande en las dos, y el F1 baja a 0,615.

## El camino en vivo: ritmo, integridad y demoras

*Tabla 54 del informe.*

|  | Resultado | Prueba |
|---|---|---|
| F1 con todos los cuadros (30 por segundo) | Por escena: 0,841 · por sujeto: 0,955 | [ALR-01](../gen2/ALR-01/README.md) [ALR-02](../gen2/ALR-02/README.md) |
| F1 con uno de cada 7 cuadros (unos 4 por segundo) | Por escena: 0,746 · por sujeto: 0,844 | [DEN-01](../gen2/DEN-01/README.md) [DEN-02](../gen2/DEN-02/README.md) |
| F1 con uno de cada 15 cuadros (2 por segundo) | Por escena: 0,719 · por sujeto: 0,820 | [DEN-03](../gen2/DEN-03/README.md) [DEN-04](../gen2/DEN-04/README.md) |
| F1 con uno de cada 26 cuadros (cerca de 1 por segundo) | Por escena: 0,615 · por sujeto: 0,700 | [DEN-05](../gen2/DEN-05/README.md) [DEN-06](../gen2/DEN-06/README.md) |
| Cuánto suma seguir a cada persona, en F1 | Todos los cuadros: +0,115 · uno de cada 7: +0,097 · uno de cada 15: +0,101 · uno de cada 26: +0,085 · es firme en: 2 de 4 | [DEN-07](../gen2/DEN-07/README.md) |
| De eso, cuánto es por llevar la cuenta de cada identidad por separado | Todos los cuadros: +0,073 · uno de cada 7: +0,044 · uno de cada 15: +0,058 · uno de cada 26: +0,065 · es firme en: 0 de 4 | [DEN-07](../gen2/DEN-07/README.md) |
| Volver a evaluar lo grabado, contra el vivo | Eventos perdidos: 0 · misma salida: sí | [RT-02](../gen2/RT-02/README.md) |
| Demora de la plataforma, con un detector simulado | p50: 15,8 ms · p95: 19,5 ms | [RT-01](../gen2/RT-01/README.md) |
| Demora por cuadro, con el perfil operativo | G2A (latencia por cuadro) p95: 426,5 ms | [RT-03](../gen2/RT-03/README.md) |
| De la cámara al equipo, por cuadro | p50: 65 ms | [RT-03](../gen2/RT-03/README.md) |
| De la captura al resultado, por cuadro | p95 en la prueba de demoras: 495 ms · p95 en las tomas del guion: 288 ms | [RT-03](../gen2/RT-03/README.md) [RT-04](../gen2/RT-04/README.md) |
| Cuadros analizados por segundo, con la cámara a 5 | FPS efectivos: 5,00 · descartados: 0 | [RT-04](../gen2/RT-04/README.md) |
| Cuadros analizados por segundo, con la cámara IP | Video secundario (de 10): 6,93 · descartados: 684 · video principal (de 15): 6,52 · descartados: 613 | [RT-06](../gen2/RT-06/README.md) |
| Hasta la alerta en vivo, sin casco | Desde que se le pide la acción, con la OAK-D: 6,2 s · con la cámara IP, video secundario*: 7,6 s · principal*: 6,9 s | [RT-04](../gen2/RT-04/README.md) [RT-06](../gen2/RT-06/README.md) |
| Hasta la alerta en vivo, sin chaleco | Desde que se le pide la acción, con la OAK-D: 13,2 s · con la cámara IP, video secundario*: 10,8 s · principal*: 10,4 s | [RT-04](../gen2/RT-04/README.md) [RT-06](../gen2/RT-06/README.md) |
| De la alerta a la entrega del aviso | p95: 22,9 ms · en vivo, la más lenta de las 16: 15,9 ms | [DIST-01](../gen2/DIST-01/README.md) [RT-04](../gen2/RT-04/README.md) |

Cada tramo se midió con su propio reloj, así que sus demoras no se suman. En vivo la alerta se cuenta desde que se le pide la acción a la persona, con lo que tarda en hacerla. La demora por cuadro es de tres tomas ([RT-03](../gen2/RT-03/README.md)). En una hubo unos 12 segundos en que todo tardó más, y no se encontró la causa; sin esa toma, 95 de cada 100 cuadros están listos en unos 0,3 segundos, como en las tomas del guion. Los tiempos sin chaleco salen de muy pocos avisos: 2 con la OAK-D y 3 con la cámara IP.

\* **Con la cámara IP, el tiempo hasta la alerta incluye una demora fija:** al descomprimir el video, el programa que lo lee retiene unos 11 cuadros, alrededor de 1,1 segundos con el video secundario y 0,7 con el principal ([RT-06](../gen2/RT-06/README.md)). Se encontró después de las pruebas.

## Los cuatro modelos en vivo

*§17.5.5 del informe.*

|  | Tomas que avisaron | Cuadros analizados por segundo | Descartados | De la captura al resultado, p95 (ms) | Prueba |
|---|---|---|---|---|---|
| Grounding DINO tiny, cámara a 5 fps | Sin casco: 3 · sin chaleco: 1 · tomas: 3 | 5,00 | 0 | 274 | [RT-05](../gen2/RT-05/README.md) |
| Grounding DINO tiny, cámara a 15 fps | Sin casco: 3 · sin chaleco: 1 · tomas: 3 | 5,70 | 1.493 | 416 | [RT-05](../gen2/RT-05/README.md) |
| Grounding DINO base, cámara a 5 fps | Sin casco: 3 · sin chaleco: 3 · tomas: 3 | 5,00 | 0 | 322 | [RT-05](../gen2/RT-05/README.md) |
| Grounding DINO base, cámara a 15 fps | Sin casco: 1 · sin chaleco: 1 · tomas: 1 | 4,93 | 545 | 448 | [RT-05](../gen2/RT-05/README.md) |
| YOLOE-26s, cámara a 5 fps | Sin casco: 3 · sin chaleco: 3 · tomas: 3 | 5,00 | 0 | 148 | [RT-05](../gen2/RT-05/README.md) |
| YOLOE-26s, cámara a 15 fps | Sin casco: 3 · sin chaleco: 3 · tomas: 3 | 14,99 | 0 | 124 | [RT-05](../gen2/RT-05/README.md) |
| YOLOE-26x, cámara a 5 fps | Sin casco: 1 · sin chaleco: 1 · tomas: 1 | 5,00 | 0 | 166 | [RT-05](../gen2/RT-05/README.md) |
| YOLOE-26x, cámara a 15 fps | Sin casco: 2 · sin chaleco: 2 · tomas: 2 | 14,94 | 4 | 141 | [RT-05](../gen2/RT-05/README.md) |

El mismo guion con cada modelo, una persona cerca de la cámara. Lo que la tabla muestra bien es la velocidad: con la cámara a 15 cuadros por segundo, solo los dos YOLOE siguen el ritmo. Los aciertos son pocas tomas y no ordenan los modelos; en los clips del rodaje el orden es otro.

## Las pruebas de esta pregunta

**Con la cámara y en vivo**

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [RT-01](../gen2/RT-01/README.md)<br>*medición nueva* | ¿Cuánto demora la plataforma en sí, sin contar al modelo? | 16 milésimas de segundo por cuadro en la mitad de los casos, y 20 o menos en 95 de cada 100. Mover y registrar cada cuadro cuesta poco. Lo que tarda es el modelo. |
| [RT-03](../gen2/RT-03/README.md)<br>*medición nueva*<br>*parcial* | ¿Cuánto tarda cada cuadro en vivo, desde que la cámara lo capta hasta que está analizado? | En 95 de cada 100 cuadros, 495 milésimas de segundo o menos, y se analizan 4,97 de los 5 cuadros por segundo de la cámara. A ese ritmo el análisis sigue a la cámara. En una de las tres tomas se atrasó durante unos 12 segundos, descartó 6 cuadros y se recuperó solo. |
| [RT-04](../gen2/RT-04/README.md)<br>*medición nueva* | ¿El sistema en vivo hace lo que dice el guion en cada escena? | En 16 de 23 tomas. Avisó la falta de casco en 14 de las 17 donde correspondía y la de chaleco en 2 de 6; no avisó en ninguna de las 3 sin infracción. La falta de casco sale casi siempre. No salió en tres tomas: en dos la persona llevaba una gorra, que el detector toma por casco, y en otra sostenía el casco a la altura de la cintura, donde la regla por momentos lo contó como puesto. Desde la toma siguiente se pidió que colgara al costado: la falla cuenta, pero esa pose no se volvió a probar. La de chaleco es el punto débil. Al sacárselo, a veces sigue viendo uno sobre la ropa. |
| [RT-05](../gen2/RT-05/README.md)<br>*medición nueva*<br>*parcial* | ¿Qué cambia en vivo con otro modelo o con una cámara más rápida? | Con la cámara a 15 cuadros por segundo, los dos Grounding DINO analizan unos 5 y los dos YOLOE, los 15. La falta de chaleco salió en 2 de 6 tomas con el perfil operativo y en todas con los otros tres. De cerca y con una persona, los otros modelos anduvieron mejor con el chaleco. Son muy pocas tomas, y en los clips del rodaje el orden es otro. |
| [RT-06](../gen2/RT-06/README.md)<br>*medición nueva* | ¿Funciona igual con una cámara IP común? | Sí: 5 de 6 tomas como el guion con el video secundario de la cámara y 2 de 2 con el principal. En la que falló, con dos personas muy juntas y todo puesto, avisó dos veces sin motivo. La cadena funciona también con una cámara IP, cambiando solo la configuración. Son 8 tomas, que no alcanzan para comparar las dos cámaras. Esta entrega más cuadros de los que se analizan, y los que sobran se descartan. |
| [RT-07](../gen2/RT-07/README.md)<br>*medición nueva* | ¿Reconoce un chaleco distinto, amarillo y sin bandas reflectantes? | Puesto, sí: el detector lo marcó en casi todos los cuadros y con confianza alta. Pero al sacárselo no avisó en ninguna de las 7 tomas donde correspondía. En total, 2 de 9 como el guion. Sobre la remera el detector sigue marcando un chaleco que ya no está. Qué pasa con otra ropa lo mira [RT-09](../gen2/RT-09/README.md). |
| [RT-08](../gen2/RT-08/README.md)<br>*medición nueva* | ¿Pasa lo mismo con la cámara IP? | Sí: 2 de 4 tomas como el guion con el video secundario y 1 de 2 con el principal. Otra vez falla la falta de chaleco (0 de 3). Con la misma remera, la falla se repite con otra cámara: no es de una sola. No separa cuánto pesan la ropa, el modelo y el encuadre. |
| [RT-09](../gen2/RT-09/README.md)<br>*medición nueva*<br>*parcial* | ¿De qué depende que siga viendo un chaleco que la persona ya se sacó? | Cambió con la remera y con el modelo; también pesó la pose. Con remera negra, el perfil operativo avisó en 0 de 2 tomas y Grounding DINO base, con otra persona, en 2 de 2. Con remera blanca, el operativo avisó en 2 de 2, y pidiéndole el chaleco con otra frase, en 0 de 2. Un chaleco visto de más apaga una alerta verdadera sin que nadie lo note. La remera blanca tampoco lo resuelve del todo. El mismo día, con ella puesta, falló varias veces en [RT-04](../gen2/RT-04/README.md). |

**Mirando menos cuadros, sobre los clips grabados del rodaje**

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [DEN-01](../gen2/DEN-01/README.md)<br>*repetición* | ¿Cuánto se pierde mirando uno de cada 7 cuadros (unos 4 por segundo)? | Detecta 25 de 33 episodios (F1 0,746), contra 29 con todos los cuadros. A un ritmo parecido al de la cámara en vivo, la falta de casco se sigue detectando (23 de 26, contra 22 con todos los cuadros) y la de chaleco casi se pierde (2 de 7, contra 7). |
| [DEN-02](../gen2/DEN-02/README.md)<br>*repetición* | ¿Y siguiendo a cada persona, a ese ritmo? | Detecta 27 de 33 (F1 0,844), mejor que por escena (0,746). Seguir a cada persona también ayuda con menos cuadros en la falta de casco (25 de 26). La de chaleco queda en 2 de 7, igual que por escena. |
| [DEN-03](../gen2/DEN-03/README.md)<br>*repetición* | ¿Y con uno de cada 15 (2 por segundo)? | Detecta 23 de 33 (F1 0,719). Pierde algo más que a 4 por segundo. Es la diferencia menos segura de toda la serie ([GT-02](../gen2/GT-02/README.md)). |
| [DEN-04](../gen2/DEN-04/README.md)<br>*repetición* | ¿Y siguiendo a cada persona, a 2 por segundo? | Detecta 25 de 33 (F1 0,820), mejor que por escena (0,719). La ventaja se mantiene, aunque a este ritmo ya no es firme. |
| [DEN-05](../gen2/DEN-05/README.md)<br>*repetición* | ¿Y con uno de cada 26 (cerca de 1 por segundo)? | Detecta 20 de 33 (F1 0,615). Con un cuadro por segundo la pérdida es grande, y es firme. |
| [DEN-06](../gen2/DEN-06/README.md)<br>*repetición* | ¿Y siguiendo a cada persona, a 1 por segundo? | Detecta 21 de 33 (F1 0,700), mejor que por escena (0,615). Detecta un episodio más y da menos falsas alarmas, pero a este ritmo la ventaja no es firme. No reemplaza a mirar más cuadros. |
| [DEN-07](../gen2/DEN-07/README.md)<br>*repetición* | ¿Son firmes esas diferencias, o dependen de qué clips tocaron? | Seguir a cada persona suma en los cuatro ritmos, entre +0,085 y +0,115 de F1, pero la ventaja solo es firme en 2 de 4. La ventaja va siempre en el mismo sentido, sin ser segura a todos los ritmos. Se reparte en dos partes parecidas, llevar la cuenta de cada identidad por separado y no juzgar a quien se ve con poca confianza; ninguna de las dos, sola, es firme. |

## Qué no dicen estos resultados

- Son pocas tomas por condición. Se cuentan de a una; no son porcentajes.
- Lo que otros modelos hicieron mejor en vivo fue de cerca y con una persona. En el rodaje no se repite.
- Con el perfil operativo, la alerta por falta de chaleco depende de la ropa que hay debajo ([RT-09](../gen2/RT-09/README.md)).

← [¿Qué agrega la plataforma sobre la detección?](que-agrega.md) · [¿Qué pasa en obra real?](obra-real.md) →
