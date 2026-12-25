# ¿Qué se construyó?

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../README.md) › Las siete preguntas · [cómo leer los números](../README.md#cómo-leer-los-números)

Se construyó la cadena entera. Un servicio detecta personas, cascos y chalecos en cada cuadro; otro aplica las reglas y confirma una alerta cuando la falta se sostiene; un tercero entrega el aviso. Una consola web maneja todo y guarda lo que pasó.

En las dos corridas de control en vivo no se perdió ningún evento, y volver a evaluar lo guardado dio exactamente las mismas alertas. Por eso cualquier resultado se puede revisar después.

La misma plataforma se probó con cuatro modelos y **ninguno gana en todo**: la segunda tabla los muestra escenario por escenario.

## La plataforma que corrió la campaña

*Anexo B del informe.*

|  | Resultado | Prueba |
|---|---|---|
| Despliegue en contenedores verificado | Configuración válida: sí · servicios arriba: sí · detección lista: sí | [PLAT-01](../gen2/PLAT-01/README.md) |
| Procesador | AMD Ryzen 5 8645HS w/ Radeon 760M Graphics | [PLAT-01](../gen2/PLAT-01/README.md) |
| GPU | NVIDIA GeForce RTX 4060 Laptop GPU, 610.88, 8188 MiB | [PLAT-01](../gen2/PLAT-01/README.md) |
| Volver a evaluar lo grabado, contra el vivo | Eventos perdidos: 0 · misma salida: sí | [RT-02](../gen2/RT-02/README.md) |
| De la alerta a la entrega del aviso | p95: 22,9 ms | [DIST-01](../gen2/DIST-01/README.md) |
| Volver a evaluar lo grabado, contra el vivo, siguiendo a cada persona | Eventos perdidos: 0 · misma salida: sí | [RT-10](../gen2/RT-10/README.md) |

## Los cuatro modelos, escenario por escenario

*§17.5.1 del informe.*

|  | Grounding DINO tiny | Grounding DINO base | YOLOE-26s | YOLOE-26x | Prueba |
|---|---|---|---|---|---|
| Imágenes: mAP50 | 0,551 | 0,525 | 0,426 | 0,442 | [IMG-01](../gen2/IMG-01/README.md) [IMG-02](../gen2/IMG-02/README.md) [IMG-05](../gen2/IMG-05/README.md) [IMG-03](../gen2/IMG-03/README.md) |
| Imágenes: AP50 de chaleco | 0,551 | 0,577 | 0,328 | 0,241 | [IMG-01](../gen2/IMG-01/README.md) [IMG-02](../gen2/IMG-02/README.md) [IMG-05](../gen2/IMG-05/README.md) [IMG-03](../gen2/IMG-03/README.md) |
| Imágenes: AP50 de cabeza descubierta | 0,132 | 0,396 | 0,000 | 0,000 | [IMG-01](../gen2/IMG-01/README.md) [IMG-02](../gen2/IMG-02/README.md) [IMG-05](../gen2/IMG-05/README.md) [IMG-03](../gen2/IMG-03/README.md) |
| Imágenes: AP50 de una clase nueva sin entrenar (maquinaria) | 0,662 | — | — | 0,241 | [EXT-01](../gen2/EXT-01/README.md) [EXT-02](../gen2/EXT-02/README.md) |
| Rodaje: F1 mirando la escena | 0,841 | 0,676 | 0,374 | 0,356 | [ALR-01](../gen2/ALR-01/README.md) [ALR-03](../gen2/ALR-03/README.md) [ALR-11](../gen2/ALR-11/README.md) [ALR-15](../gen2/ALR-15/README.md) |
| Rodaje: F1 siguiendo a cada persona | 0,955 | 0,882 | 0,495 | 0,421 | [ALR-02](../gen2/ALR-02/README.md) [ALR-03](../gen2/ALR-03/README.md) [ALR-11](../gen2/ALR-11/README.md) [ALR-15](../gen2/ALR-15/README.md) |
| Obra real: falsas alarmas por sujeto en los clips sin infracción | 137 | 108 | 223 | 253 | [ALR-08](../gen2/ALR-08/README.md) [ALR-17](../gen2/ALR-17/README.md) [ALR-12](../gen2/ALR-12/README.md) [ALR-16](../gen2/ALR-16/README.md) |
| En vivo, OAK-D a 5 fps: tomas que avisaron | Sin casco: 3 · sin chaleco: 1 · tomas: 3 | Sin casco: 3 · sin chaleco: 3 · tomas: 3 | Sin casco: 3 · sin chaleco: 3 · tomas: 3 | Sin casco: 1 · sin chaleco: 1 · tomas: 1 | [RT-05](../gen2/RT-05/README.md) |
| En vivo, OAK-D a 15 fps: tomas que avisaron | Sin casco: 3 · sin chaleco: 1 · tomas: 3 | Sin casco: 1 · sin chaleco: 1 · tomas: 1 | Sin casco: 3 · sin chaleco: 3 · tomas: 3 | Sin casco: 2 · sin chaleco: 2 · tomas: 2 | [RT-05](../gen2/RT-05/README.md) |
| En vivo, OAK-D a 15 fps: cuadros analizados por segundo | 5,70 | 4,93 | 14,99 | 14,94 | [RT-05](../gen2/RT-05/README.md) |
| En vivo, OAK-D a 5 fps: de la captura al resultado, p95 (ms) | 274 | 322 | 148 | 166 | [RT-05](../gen2/RT-05/README.md) |

Cada fila mide algo distinto. Una raya es una combinación que no se midió. Las falsas alarmas por sujeto de obra real **no sirven para comparar modelos**: cada uno deja sin juzgar a una parte distinta de las personas que detecta. En vivo son pocas tomas, de cerca y con una persona.

## Las pruebas de esta pregunta

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [PLAT-01](../gen2/PLAT-01/README.md)<br>*repetición* | ¿En qué equipo y con qué programas se obtuvieron los resultados? | La plataforma completa, levantada en contenedores en una notebook con una placa NVIDIA RTX 4060. Los servicios arriba, el detector listo y la configuración válida. Queda registrado con qué se obtuvo cada resultado. |
| [RT-02](../gen2/RT-02/README.md)<br>*repetición* | ¿Se pierde algo cuando corre en vivo? ¿Volver a evaluar lo grabado da lo mismo? | 0 eventos perdidos, y la relectura dio las mismas alertas. Una corrida en vivo se puede volver a evaluar después con el mismo resultado. |
| [RT-10](../gen2/RT-10/README.md)<br>*repetición* | ¿Pasa lo mismo cuando el sistema sigue a cada persona? | Sí: 0 eventos perdidos y las mismas 2 alertas, con las mismas identidades. Releer por sujeto una toma en vivo equivale a haberla leído así en el momento. |
| [DIST-01](../gen2/DIST-01/README.md)<br>*medición nueva* | ¿Cuánto tarda en salir el aviso una vez confirmada la alerta? | En 95 de cada 100 de las 339 entregas, 22,9 milésimas de segundo o menos. Enviar el aviso no demora la alerta; la espera la pone la regla. |

## Qué no dicen estos resultados

- Es un prototipo experimental. No se demostró que sirva para cuidar una obra.
- Las demoras de cada tramo se midieron con relojes distintos y no se suman.

[¿Qué detecta un modelo sin entrenar?](que-detecta.md) →
