# ¿Qué detecta un modelo sin entrenar?

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../README.md) › Las siete preguntas · [cómo leer los números](../README.md#cómo-leer-los-números)

El proyecto no entrenó estos modelos: se les escribe qué buscar. Sobre 6.477 imágenes, el perfil operativo llega a un AP50 de 0,78 en personas, 0,74 en cascos, 0,55 en chalecos y 0,13 en cabezas descubiertas, en una escala de 0 a 1. El promedio (mAP50) es 0,551.

Las imágenes vienen de tres fuentes: 147 fotos de obra y dos conjuntos públicos, CHV (1.330) y SHEL5K (5.000). No todas anotan lo mismo, así que cada tipo de objeto se evalúa solo donde está anotado. Las 147 salen de un conjunto público de 196: se miró una muestra de 36 y se sacaron, por el nombre del archivo, 49 que no eran de obras. Después de la campaña se miraron las 147, y [en 18 tampoco se ve una obra](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/curation_bench_obra.md#qué-quedó-adentro).

Agregar algo nuevo es escribir otra palabra: «maquinaria» sale con 0,66. Pero no toda palabra funciona: «vehículo» casi no se detecta.

## Los modelos en el banco de imágenes

*Tabla 51 del informe.*

|  | mAP50 | Personas sin casco encontradas buscando cabezas descubiertas (recall) | Prueba |
|---|---|---|---|
| Grounding DINO tiny | 0,551 | 0,309 | [IMG-01](../gen2/IMG-01/README.md) |
| Grounding DINO base | 0,525 | 0,602 | [IMG-02](../gen2/IMG-02/README.md) |
| YOLOE-26x | 0,442 | 0,000 | [IMG-03](../gen2/IMG-03/README.md) |
| YOLOE-26s | 0,426 | 0,000 | [IMG-05](../gen2/IMG-05/README.md) |
| Grounding DINO tiny a 800 píxeles, con umbral 0,35 | 0,511 | 0,179 | [IMG-04](../gen2/IMG-04/README.md) |

La segunda columna es otra cosa que la alerta de la plataforma. Mide cuántas personas sin casco se encuentran buscando directamente cabezas descubiertas, una vía que la plataforma no usa. La última fila no se compara directamente con la primera, porque además del tamaño cambia el umbral de confianza (0,35 en lugar de 0,30). Con el mismo umbral de 0,35, a 560 píxeles da 0,508 ([IMG-04](../gen2/IMG-04/README.md)).

## Por clase, con Grounding DINO tiny

*§17.5.2 del informe.*

|  | AP50 | Prueba |
|---|---|---|
| Persona | 0,784 | [IMG-01](../gen2/IMG-01/README.md) |
| Casco | 0,735 | [IMG-01](../gen2/IMG-01/README.md) |
| Chaleco | 0,551 | [IMG-01](../gen2/IMG-01/README.md) |
| Cabeza descubierta | 0,132 | [IMG-01](../gen2/IMG-01/README.md) |

## Por clase y por fuente, con Grounding DINO tiny

*§17.5.2 del informe.*

|  | Fotos de obra | CHV | SHEL5K | Prueba |
|---|---|---|---|---|
| Persona | Partición de validación: 0,716 · partición de prueba: 0,695 | 0,862 | 0,770 | [IMG-01](../gen2/IMG-01/README.md) |
| Casco | Partición de validación: 0,789 · partición de prueba: 0,720 | 0,886 | 0,707 | [IMG-01](../gen2/IMG-01/README.md) |
| Chaleco | Partición de validación: 0,561 · partición de prueba: 0,465 | 0,553 | — | [IMG-01](../gen2/IMG-01/README.md) |
| Cabeza descubierta | Partición de validación: 0,021 · partición de prueba: 0,029 | — | 0,133 | [IMG-01](../gen2/IMG-01/README.md) |

CHV no anota cabezas descubiertas y SHEL5K no anota chalecos.

## La cabeza descubierta, fuente por fuente

*§17.5.2 del informe.*

|  | SHEL5K | Fotos de obra | Prueba |
|---|---|---|---|
| Grounding DINO tiny, el perfil operativo | AP50: 0,133 · recall: 0,308 | Recall, partición de validación: 0,486 · recall, partición de prueba: 0,280 | [IMG-01](../gen2/IMG-01/README.md) |
| Grounding DINO base | AP50: 0,400 · recall: 0,604 | Recall, partición de validación: 0,514 · recall, partición de prueba: 0,280 | [IMG-02](../gen2/IMG-02/README.md) |

La ventaja de Grounding DINO base en cabeza descubierta sale de una sola fuente, SHEL5K. Para ese modelo no son fotos nuevas, porque sus autores declaran haberlo entrenado con una colección que las incluye. Cuánto pesó no se midió. En las fotos de obra los dos encuentran casi lo mismo.

## Una clase nueva sin entrenar

*§17.5.2 del informe.*

|  | AP50 con Grounding DINO tiny | AP50 con YOLOE-26x | Prueba |
|---|---|---|---|
| Maquinaria en obra | 0,662 | 0,241 | [EXT-01](../gen2/EXT-01/README.md) [EXT-02](../gen2/EXT-02/README.md) |
| Vehículo, con maquinaria entre las clases pedidas | 0,000 | 0,091 | [EXT-01](../gen2/EXT-01/README.md) [EXT-02](../gen2/EXT-02/README.md) |
| Vehículo, sin maquinaria entre las clases pedidas | 0,026 | 0,091 | [EXT-01](../gen2/EXT-01/README.md) [EXT-02](../gen2/EXT-02/README.md) |

Con Grounding DINO, «vehículo» deja de salir si además se le pide maquinaria. Con YOLOE da lo mismo.

## Las pruebas de esta pregunta

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [IMG-01](../gen2/IMG-01/README.md)<br>*repetición* | ¿Qué detecta en imágenes el modelo que la plataforma usa por defecto? | Personas (0,78) y cascos (0,74), bien; chalecos (0,55), a medias; cabezas descubiertas (0,13), mal: buscándolas así encuentra al 31 % de las personas sin casco. El promedio es 0,551. Es una razón más para deducir la falta de casco en lugar de buscar cabezas descubiertas. |
| [IMG-02](../gen2/IMG-02/README.md)<br>*medición nueva* | ¿Detecta mejor el modelo más grande de la misma familia? | Algo menos en el promedio: 0,525 contra 0,551. Encuentra más cabezas descubiertas (0,40 contra 0,13) y peor los cascos (0,42 contra 0,74). La diferencia es demasiado chica para ordenarlos, y su ventaja en cabezas descubiertas sale de una sola fuente, SHEL5K, cuyas fotos están en una colección que sus autores declaran haber usado para entrenarlo. |
| [IMG-03](../gen2/IMG-03/README.md)<br>*repetición* | ¿Y un modelo de otra familia, YOLOE-26x? | El promedio es 0,442. Ve personas (0,78) y cascos (0,74) como el perfil operativo, mucho peor los chalecos (0,24), y ninguna cabeza descubierta. Queda atrás por el chaleco y la cabeza descubierta. |
| [IMG-04](../gen2/IMG-04/README.md)<br>*medición nueva* | ¿Detecta mejor si se le da una imagen más grande? | No: con el mismo umbral, 0,511 a 800 píxeles y 0,508 a 560. Trabajar a 560 píxeles no cuesta calidad en este banco, que exige poco en esto. Las 5.000 fotos de SHEL5K miden unos 416 píxeles y se agrandan en los dos casos. |
| [IMG-05](../gen2/IMG-05/README.md)<br>*medición nueva* | ¿Qué detecta el modelo más chico, YOLOE-26s? | El promedio es 0,426, apenas debajo del YOLOE grande (0,442); mejor que él en chalecos (0,33) y tampoco ve cabezas descubiertas. Es el más bajo de los cuatro en imágenes, por poco. |
| [EXT-01](../gen2/EXT-01/README.md)<br>*repetición* | ¿Se puede agregar algo nuevo que buscar sin entrenar nada? | Sí: con solo escribir la palabra encuentra maquinaria en obra (0,66). «Vehículo», en cambio, casi no sale (0,03), y nada si además se le pide maquinaria. Una clase nueva se agrega escribiéndola, pero hay que probar cada palabra; a veces se estorban entre sí. |
| [EXT-02](../gen2/EXT-02/README.md)<br>*medición nueva* | ¿Funciona también en la otra familia de modelos? | Sí, con menos acierto: maquinaria 0,24 contra 0,66. Vehículo da 0,09, con y sin maquinaria en la lista. Agregar una clase sin entrenar no depende de un modelo en particular. Con YOLOE no se vio que estas dos palabras se estorben, aunque «vehículo» casi no se detecta. |

## Qué no dicen estos resultados

- Cada número vale para estas imágenes y estas cuatro palabras. Con otras, el mismo modelo puede dar otra cosa.
- El promedio no pesa igual a las tres fuentes. El de chaleco sale casi todo de CHV y el de cabeza descubierta, de SHEL5K. Conviene leer el detalle por fuente.
- Una diferencia de dos o tres centésimas entre modelos no alcanza para decir cuál es mejor.
- El modelo por defecto se eligió en julio con esas mismas fotos de obra, entre otras. Para él no son material nuevo.
- Las 18 fotos que no son de obra tienen 26 de las 60 personas sin casco de esa fuente. Sin ellas, el promedio en obra cambia alrededor de una centésima y el orden de los modelos es el mismo.
- Una clase nueva se agrega sin entrenar, pero no sin probarla.

← [¿Qué se construyó?](que-se-construyo.md) · [¿Cómo conviene expresar la infracción?](como-expresar.md) →
