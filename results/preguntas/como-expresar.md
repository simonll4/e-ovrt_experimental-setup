# ¿Cómo conviene expresar la infracción?

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../README.md) › Las siete preguntas · [cómo leer los números](../README.md#cómo-leer-los-números)

Se compararon dos formas de buscar una infracción. **Deducirla** (estrategia indirecta, E-IND): encontrar a la persona, el casco y el chaleco, y ver qué falta sobre cada persona. **Pedirla directamente** (estrategia directa, E-DIR): escribirle al modelo «persona sin casco».

En imágenes, para la falta de casco, deducir da un F1 de 0,546 y pedirla, 0,188. Para la falta de chaleco la diferencia es chica y la comparación quedó abierta. La plataforma usa la primera forma.

En video de obra real, decidir mirando un solo cuadro no alcanza: de lo que se marca como infracción, casi nada lo es.

## Estado por persona

*Tabla 52 del informe.*

|  | Deducir la falta (E-IND) | Pedirla directamente (E-DIR) | Prueba |
|---|---|---|---|
| Imágenes de SHEL5K, sin casco | F1: 0,546 | F1: 0,188 | [PER-01](../gen2/PER-01/README.md) |
| Fotos de obra, sin casco | F1: 0,408 | F1: 0,189 | [PER-01](../gen2/PER-01/README.md) |
| Fotos de obra, sin chaleco | F1: 0,479 | F1: 0,418 | [PER-01](../gen2/PER-01/README.md) |
| Video de obra real, sin casco | P: 0,016 · R: 0,467 · F1: 0,031 | — | [PER-03](../gen2/PER-03/README.md) |
| Video de obra real, sin chaleco | P: 0,009 · R: 0,318 · F1: 0,018 | — | [PER-03](../gen2/PER-03/README.md) |

P, R y F1 son precisión, recall y F1, contando persona por persona. En video no se midió la forma directa.

## Las pruebas de esta pregunta

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [PER-01](../gen2/PER-01/README.md)<br>*repetición* | ¿Conviene pedirle al modelo «persona sin casco», o buscar persona y casco y deducir la falta? | Para la falta de casco, deducir da más del doble en las dos fuentes: F1 0,546 contra 0,188 y 0,408 contra 0,189. Para el chaleco la diferencia es chica (0,479 contra 0,418). La plataforma busca por separado y deduce. Para el chaleco la comparación quedó abierta. |
| [PER-02](../gen2/PER-02/README.md)<br>*medición nueva* | ¿Se repite con el modelo más grande de la familia? | Sí: para la falta de casco, F1 0,495 contra 0,166 en SHEL5K y 0,426 contra 0,182 en obra. Que convenga deducir la falta de casco se repite con el modelo más grande de la familia. |
| [PER-03](../gen2/PER-03/README.md)<br>*repetición* | ¿Alcanza con mirar un cuadro para saber si a alguien le falta algo, en videos de obra real? | No: F1 0,031 en casco y 0,018 en chaleco. Encuentra una parte de las faltas (recall 0,47 y 0,32), pero de lo que marca casi nada lo es (precisión 0,016 y 0,009). En obra real un cuadro suelto no decide nada. Las faltas son muy pocas, y eso explica una parte de la precisión tan baja, no toda. |

## Qué no dicen estos resultados

- Para la falta de chaleco hay una sola fuente de imágenes y los intervalos se superponen. No hay una forma ganadora.
- Para la falta de casco, la diferencia clara es la de SHEL5K. En las fotos de obra apunta para el mismo lado, pero son solo 28 personas sin casco, 11 de ellas en fotos que no son de obra, y los intervalos también se superponen. Sin esas fotos la conclusión es la misma.
- En video de obra real las infracciones son muy pocas. Eso explica una parte de la precisión tan baja, no toda.
- La forma directa se descartó por una exigencia de precisión escrita antes de medir.

← [¿Qué detecta un modelo sin entrenar?](que-detecta.md) · [¿Qué agrega la plataforma sobre la detección?](que-agrega.md) →
