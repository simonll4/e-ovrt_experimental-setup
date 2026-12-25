# ¿Qué pasa en obra real?

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../README.md) › Las siete preguntas · [cómo leer los números](../README.md#cómo-leer-los-números)

El buen resultado del rodaje no se traslada a una obra. En 11 clips reales sin infracciones que avisar (14 minutos en total) hubo 26 falsas alarmas mirando la escena y 137 siguiendo a cada persona. Los otros dos clips tienen una infracción cada uno, y las dos lecturas detectaron 1 de 2.

Ese acierto hay que leerlo con cuidado. El evaluador mira qué falta y cuándo, no a quién señala el aviso. Siguiendo a cada persona, el que cuenta es el de un compañero que sí tenía casco y el detector no se lo vio. A quien estaba sin casco, al lado, lo vio con poca confianza y no se lo juzgó. En el otro clip fue al revés: avisó sobre la persona correcta, pero 1,6 segundos antes de lo que se cuenta como acierto.

Dicho de otro modo: en esos videos sonó sin motivo casi dos veces por minuto mirando la escena, y casi diez siguiendo a cada persona. Es lo que pasó ahí, no una tasa que se pueda prometer.

Siguiendo a cada persona da más porque cada una suma la suya: mirando la escena, el cuadro entero tiene como mucho una alerta abierta por cada falta; siguiendo a cada persona, puede haber una por cada una de las que están en el cuadro.

Cada una de esas 137 se comparó con la referencia. En 126 la persona tenía puesto lo que se le reclamaba: el detector no lo vio (49) o lo vio de a ratos (77). Esas personas ocupan poco del cuadro: la mitad mide menos de 195 píxeles de alto, sobre 1.080.

Agrandar la imagen o exigir más confianza no lo arregla: con el mismo modelo, esas variantes dan más falsas alarmas siguiendo a cada persona, entre 175 y 241, y casi las mismas mirando la escena. Con los otros tres modelos, todos esos clips también terminan en alarma.

## Falsas alarmas en los clips de obra real sin infracción

*§17.5.4 del informe.*

|  | Por escena | Por sujeto | Prueba |
|---|---|---|---|
| Perfil operativo, regla oficial | 26 | 137 | [ALR-07](../gen2/ALR-07/README.md) [ALR-08](../gen2/ALR-08/README.md) |
| Grounding DINO tiny a 800 píxeles, con umbral 0,35 | 27 | 180 | [ALR-09](../gen2/ALR-09/README.md) |
| Grounding DINO tiny a 560 píxeles, con umbral 0,35 | 25 | 179 | [ALR-10](../gen2/ALR-10/README.md) |
| Grounding DINO base | 29 | 108 | [ALR-17](../gen2/ALR-17/README.md) |
| YOLOE-26s | 23 | 223 | [ALR-12](../gen2/ALR-12/README.md) |
| YOLOE-26x | 23 | 253 | [ALR-16](../gen2/ALR-16/README.md) |
| Regla más exigente en los dos | 23 | 241 | [ALR-14](../gen2/ALR-14/README.md) |
| Regla más exigente, solo en el casco | 23 | 203 | [ALR-14](../gen2/ALR-14/README.md) |
| Regla más exigente, solo en el chaleco | 26 | 175 | [ALR-14](../gen2/ALR-14/README.md) |

Mirando la escena, la cifra no baja de unas 22 con ningún modelo, porque todos los clips terminan alertando las dos faltas. Siguiendo a cada persona, **no compara modelos**: cada uno deja sin juzgar a una parte distinta de las personas que detecta, y esa parte se midió solo con el perfil operativo. En los otros dos clips, los que tienen una infracción, hubo más: con el perfil operativo, 3 por escena y 11 por sujeto. Van aparte porque ahí sí había algo que avisar.

## Por qué, causa por causa

*§17.5.4 del informe.*

|  | Falsas alarmas por sujeto | Prueba |
|---|---|---|
| El casco o el chaleco se vio de a ratos | 77 | [ERR-01](../gen2/ERR-01/README.md) |
| El casco o el chaleco no se vio | 49 | [ERR-01](../gen2/ERR-01/README.md) |
| No es una persona de la referencia | 2 | [ERR-01](../gen2/ERR-01/README.md) |
| No se puede saber | 6 | [ERR-01](../gen2/ERR-01/README.md) |
| Persona parcial | 1 | [ERR-01](../gen2/ERR-01/README.md) |
| El casco o el chaleco podía ser de dos personas | 0 | [ERR-01](../gen2/ERR-01/README.md) |
| El casco o el chaleco quedó fuera de la zona que mira la regla | 1 | [ERR-01](../gen2/ERR-01/README.md) |
| La referencia marca la falta, breve o fuera de un episodio | 1 | [ERR-01](../gen2/ERR-01/README.md) |
| De ellas, de más sobre una persona que ya tenía una | 38 | [ERR-01](../gen2/ERR-01/README.md) |

La última fila ya está contada en las causas; no se suma.

## La identidad de una misma persona

*§18.3 del informe.*

|  | Identidades por persona | Cambios por persona y minuto | Detecciones de persona sin identidad | Prueba |
|---|---|---|---|---|
| Rodaje | 1,16 | 0,34 | 2 % | [SEG-01](../gen2/SEG-01/README.md) |
| Obra real | 2,06 | 1,79 | 43 % | [SEG-01](../gen2/SEG-01/README.md) |

Con BoT-SORT y el perfil operativo. A una detección de persona sin identidad no se la juzga por sujeto.

## Las pruebas de esta pregunta

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [ALR-07](../gen2/ALR-07/README.md)<br>*repetición* | ¿Qué pasa en videos de obra real, sin guion, mirando la escena? | 26 falsas alarmas en 11 clips donde no había infracciones que avisar (14 minutos), y 1 de los 2 episodios detectados. El buen resultado del rodaje no se traslada a una obra. Todos esos clips terminan en alarma. |
| [ALR-08](../gen2/ALR-08/README.md)<br>*repetición* | ¿Y siguiendo a cada persona? | 137 falsas alarmas en los mismos 11 clips, y 1 de los 2 episodios. Es peor que mirar la escena, porque cada persona mal vista suma su propia alarma. Y eso sin juzgar al 43 % de las detecciones de persona, que el detector ve con poca confianza. |
| [ALR-09](../gen2/ALR-09/README.md)<br>*medición nueva* | ¿Baja las falsas alarmas darle al modelo una imagen más grande? | No: por sujeto, 180 a 800 píxeles contra 179 a 560 con el mismo umbral. El problema de obra real no se arregla con más resolución de entrada. |
| [ALR-10](../gen2/ALR-10/README.md)<br>*medición nueva* | ¿Baja las falsas alarmas exigirle más confianza al detector? | Siguiendo a cada persona, al contrario: 179 contra 137. Mirando la escena casi no cambia, 25 contra 26. Al exigir más se pierden cascos y chalecos que estaban puestos, y cada uno que se pierde parece una falta. |
| [ALR-12](../gen2/ALR-12/README.md)<br>*medición nueva* | ¿Y con YOLOE-26s? | 23 falsas alarmas mirando la escena y 223 siguiendo a cada persona. Con otra familia de modelos el problema sigue. La cifra por sujeto no compara modelos ([por qué](../preguntas/obra-real.md)). |
| [ALR-14](../gen2/ALR-14/README.md)<br>*medición nueva* | ¿Y con una regla más exigente para dar por puesto el casco o el chaleco? | Empeora: por sujeto, 241 con los dos cambios, 203 solo en el casco y 175 solo en el chaleco, contra 137 de la regla oficial. Un casco o un chaleco visto con poca confianza pasa a contar como falta. En el casco, además, se achicó la zona de la cabeza, y no se midió cuánto pesa cada cambio. La regla oficial no se cambió. |
| [ALR-16](../gen2/ALR-16/README.md)<br>*medición nueva* | ¿Y con YOLOE-26x? | 23 falsas alarmas mirando la escena y 253 siguiendo a cada persona. Tampoco lo resuelve un modelo más grande de la otra familia. La cifra por sujeto no compara modelos. |
| [ALR-17](../gen2/ALR-17/README.md)<br>*medición nueva* | ¿Y con Grounding DINO base? | 29 falsas alarmas mirando la escena y 108 siguiendo a cada persona. Que por sujeto dé menos que el perfil operativo no quiere decir que avise mejor, porque cada modelo deja sin juzgar a otra parte de las personas que detecta. |
| [ERR-01](../gen2/ERR-01/README.md)<br>*repetición* | ¿Por qué se equivoca en obra real? | En 126 de las 137 falsas alarmas el casco o el chaleco estaba puesto, y el detector no lo vio (49) o lo vio de a ratos (77). El límite es que el detector no ve, o ve de a ratos, el casco o el chaleco que la persona tiene puesto. La zona que mira la regla explica 1. Esas personas ocupan poco del cuadro (la mitad mide menos de 195 píxeles de alto, sobre 1.080), pero cuánto pesa el tamaño no se midió aparte. Y 38 son de más, sobre alguien que ya tenía una. |
| [ERR-02](../gen2/ERR-02/README.md)<br>*medición nueva* | ¿Cambian las causas con una imagen más grande? | El total casi no cambia: 179 falsas alarmas a 560 píxeles y 180 a 800. Las causas sí se corren: con la imagen más grande, las de un casco o un chaleco visto de a ratos bajan de 91 a 73, las de uno que no se vio suben de 78 a 90, y las que no se pueden juzgar, de 5 a 14. La resolución de entrada no es la explicación. Lo que se había escrito antes como señal de que pesaba no ocurrió. |
| [SEG-01](../gen2/SEG-01/README.md)<br>*repetición* | ¿El sistema sabe que una persona es la misma a lo largo del video? | En el rodaje, casi siempre: 1,16 identidades por persona. En obra real, 2,06, y el 43 % de las detecciones de persona queda sin identidad. En obra real la lectura por sujeto juzga solo a una parte de lo que se detecta. Por eso esa parte se dice siempre al lado de la cifra. |
| [VIS-01](../gen2/VIS-01/README.md)<br>*medición nueva* | ¿Cómo se ven un acierto y un error? | Se armaron 21 cuadros anotados del rodaje y 22 de obra real, elegidos con una regla escrita antes. Los cuadros muestran personas y videos de terceros, así que no se publican. Acá queda el índice, con la huella de cada uno. |

## Qué no dicen estos resultados

- En obra real hay solo 2 episodios de infracción. Alcanzan para ver que falla, no para calcular un F1 que diga algo.
- Los 13 clips son de una sola obra, la construcción de un hospital, con cámaras fijas en altura. Tres son de noche; no se midieron aparte.
- Las 137 no están repartidas. 96 salen de un solo clip, que junta dos tercios del tiempo de personas anotado en esos 11 ([clip por clip](../gen2/ALR-08/README.md#clip-por-clip)).
- Con tan pocos minutos, la cantidad de falsas alarmas por hora no sirve como promesa de uso.
- El análisis de causas es del perfil operativo. Con los otros modelos solo consta que esos clips también terminan en alarma.

← [¿Funciona en vivo?](en-vivo.md) · [¿Cuánto se puede confiar en estas cifras?](confianza.md) →
