# Fine-tuning E-OVRT-VDP

**Se probó si convenía entrenar uno de los modelos con fotos de obra. No se adoptó.**

Fueron dos entrenamientos de YOLOE-26s con 2.946 imágenes, cada uno medido una sola vez contra el banco `bench_v3`, con condiciones
escritas antes: tenía que ganar en la clase más difícil (la cabeza descubierta) sin olvidar lo que ya sabía.

| Entrenamiento | Qué se ajustó | Qué ganó | Qué perdió |
|---|---|---|---|
| Primero (T1) | Solo una parte mínima del modelo, 3.096 parámetros | Cabeza descubierta, AP50 de 0,000 a 0,045. Se pedía subir 0,050 | Persona, −11,6 %. El tope era −10 % |
| Segundo (T2) | El modelo completo | Cabeza descubierta, AP50 de 0,000 a 0,091. Cumple | Persona, −49,7 %; casco, −40,6 %; chaleco, −65,6 %. No cumple |

Ninguno cumplió todo, así que la plataforma sigue con los modelos sin entrenar.

**Cuántas personas sin casco encuentra cada uno.** De las 5.308 del banco, el modelo sin entrenar encuentra a 1, el primero a 1.109 y el
segundo a 29. El segundo tiene más AP50 por cómo se calcula: con tan pocos aciertos, alcanza con que la caja más segura sea correcta para
dar 0,091, el valor más bajo posible en ese caso. En las fotos de SHEL5K, que no es una de las fuentes del entrenamiento
(al menos 11 de sus fotos están repetidas en ellas), el primero encuentra a 1.099 de 5.248. Su AP50 queda bajo porque dibuja la parte de arriba de la cabeza, como las fotos del entrenamiento, y SHEL5K marca la
cabeza entera.

El punto de partida es YOLOE-26s medido en agosto por el mismo camino que los modelos entrenados: mAP50 0,419, persona 0,784, casco
0,629 y chaleco 0,264. Las caídas se calculan contra esa medición. La prueba final [IMG-05](../results/gen2/IMG-05/README.md) lo midió por
otro camino, el de la plataforma: 0,426, persona 0,721, casco 0,654 y chaleco 0,328. No se aisló por qué difieren por clase. Para citar
el modelo sin entrenar, vale IMG-05.

**Por qué no alcanzó.** El primero cambió muy poco del modelo: quedó a 0,0045 de la ganancia pedida y perdió en personas algo más de lo
permitido. El segundo lo cambió casi entero, 10,35 millones de parámetros, con las mismas 2.946 imágenes. Dejó de mejorar después de la
primera vuelta por los datos y se cortó solo en la 16 de 60. Cumplió la ganancia pedida, que se medía con el AP50, y olvidó buena parte de lo que sabía, también en fotos
generales: en COCO, el mAP50 bajó de 0,435 a 0,125 (−71 %, con un tope de −10 %). Lo medido vale para YOLOE-26s con estas imágenes; no
dice que entrenar no sirva.

**Por qué no se siguió.** Por dos reglas escritas antes de conocer el resultado del segundo. Era el último que se iba a medir contra el
banco, para no probar hasta que alguno saliera bien por azar. Y un tercero, con Grounding DINO, solo se corría si uno de los anteriores
cumplía todas las condiciones.

| | Condiciones, escritas antes | Resultado |
|---|---|---|
| Primero | [`t1_yoloe26s_bench_v3_protocol.json`](manifests/t1_yoloe26s_bench_v3_protocol.json) | [`t1_go_no_go_1167640.json`](manifests/t1_go_no_go_1167640.json) |
| Segundo | [`t2_yoloe26s_protocol.json`](manifests/t2_yoloe26s_protocol.json) y [`t2_coco_retention_protocol.json`](manifests/t2_coco_retention_protocol.json) | [`t2_go_no_go_1167982.json`](manifests/t2_go_no_go_1167982.json) |

Las curvas de los dos entrenamientos están en [`curvas/`](curvas/README.md).

T1 y T2 son acá los dos entrenamientos; no tienen relación con la corrida «T1» de los videos, de la etapa de desarrollo.

## El cuaderno de trabajo

[`cuaderno.md`](cuaderno.md) tiene las notas de la etapa, para quien quiera el detalle: cómo fue cada jornada, qué hay en cada carpeta, cómo se
lanzaron los trabajos en el clúster y las reglas. La «regla 7» que citan los archivos de `manifests/` es una de ellas.
