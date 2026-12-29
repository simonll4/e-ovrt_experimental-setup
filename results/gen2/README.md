# La evidencia, prueba por prueba

**Una carpeta por prueba: lo que se escribió antes de correr, lo que dio y con qué corrió.** Para leer los resultados conviene empezar por
[`results/README.md`](../README.md), que tiene las respuestas, las 55 pruebas en una línea cada una y cómo leer los números. Acá está el
respaldo.

Todo se corrió en el equipo donde se despliega la plataforma, en contenedores, entre el 29 de octubre y el 29 de noviembre de 2026.
`gen2` es el nombre que el código le da a esta campaña final. Lo que se midió antes, en la etapa de desarrollo, está en
[`clip_bench/`](../clip_bench/index.md), [`bench_imagenes/`](../bench_imagenes/index.md), [`bench_nivel_a/`](../bench_nivel_a/index.md) y
[`realtime/`](../realtime/index.md).

## Qué quieren decir las letras

| Letras | De qué trata | Pruebas |
|---|---|---|
| IMG | Qué detecta cada modelo en imágenes | [01](IMG-01/README.md) · [02](IMG-02/README.md) · [03](IMG-03/README.md) · [04](IMG-04/README.md) · [05](IMG-05/README.md) |
| EXT | Algo nuevo que buscar, sin entrenar | [01](EXT-01/README.md) · [02](EXT-02/README.md) |
| PER | Si a cada persona le falta algo, cuadro por cuadro | [01](PER-01/README.md) · [02](PER-02/README.md) · [03](PER-03/README.md) |
| ALR, en el rodaje | Las alertas en los clips actuados | [01](ALR-01/README.md) · [02](ALR-02/README.md) · [03](ALR-03/README.md) · [04](ALR-04/README.md) · [05](ALR-05/README.md) · [06](ALR-06/README.md) · [11](ALR-11/README.md) · [13](ALR-13/README.md) · [15](ALR-15/README.md) |
| ALR, en obra real | Las alertas en videos de obras | [07](ALR-07/README.md) · [08](ALR-08/README.md) · [09](ALR-09/README.md) · [10](ALR-10/README.md) · [12](ALR-12/README.md) · [14](ALR-14/README.md) · [16](ALR-16/README.md) · [17](ALR-17/README.md) |
| ERR | Por qué se equivoca en obra real | [01](ERR-01/README.md) · [02](ERR-02/README.md) |
| SEG | Si mantiene la identidad de cada persona | [01](SEG-01/README.md) |
| VIS | Cuadros anotados de aciertos y errores | [01](VIS-01/README.md) |
| DEN | Qué se pierde mirando menos cuadros por segundo | [01](DEN-01/README.md) · [02](DEN-02/README.md) · [03](DEN-03/README.md) · [04](DEN-04/README.md) · [05](DEN-05/README.md) · [06](DEN-06/README.md) · [07](DEN-07/README.md) |
| RT | En vivo | [01](RT-01/README.md) · [02](RT-02/README.md) · [03](RT-03/README.md) · [04](RT-04/README.md) · [05](RT-05/README.md) · [06](RT-06/README.md) · [07](RT-07/README.md) · [08](RT-08/README.md) · [09](RT-09/README.md) · [10](RT-10/README.md) |
| DIST | El envío del aviso | [01](DIST-01/README.md) |
| GT | La referencia contra la que se mide | [01](GT-01/README.md) · [02](GT-02/README.md) |
| INT | Que los datos, los modelos y las reglas son los declarados | [01](INT-01/README.md) · [02](INT-02/README.md) · [03](INT-03/README.md) |
| PLAT | El equipo y los programas | [01](PLAT-01/README.md) |

## Qué hay en la carpeta de una prueba

| Archivo | Qué tiene |
|---|---|
| `README.md` | La prueba explicada: qué se quiso saber, qué dio, los números y los archivos |
| `prueba.yaml` | Lo que se escribió antes, tal como estaba al correr. El original vive en [`experiments/evidencia/`](../../experiments/evidencia/README.md) |
| `resultado.json` | Las métricas, un resumen y el cierre: el programa lo propone y una persona lo confirma (campo `veredicto`) |
| `evals/`, `metrics.json` | Las evaluaciones, clip por clip o fuente por fuente |
| `corridas.json` | Cada corrida: identificadores en cada servicio, estado, tiempos y huella de su configuración |
| `configuracion.json` | Los modelos, los umbrales y las reglas con que corrió. En las pruebas que releen las detecciones de otra (`tipo: reuso`), `stride` vale 1 porque no se vuelven a saltear cuadros: la cadencia es la de la prueba de origen (DEN-01 para DEN-02, DEN-03 para DEN-04 y DEN-05 para DEN-06) |
| `entorno.json` | El equipo, las versiones, las imágenes de contenedor y el commit de cada repositorio. Se guarda antes de cargar el modelo de la prueba; el modelo está en `configuracion.json` |
| `comandos.txt`, `logs/` | Lo que se ejecutó, con su hora, y la salida de los programas |

`indice.json` resume las 55. Es lo que lee la consola web.

**Si no encontrás un commit de `entorno.json`.** 23 pruebas, las del 29 al 31 de octubre, guardan para dos repositorios el commit de una rama de
trabajo que se rehízo al publicarla. El contenido es el mismo, archivo por archivo, y en `main` está con otro identificador:

| Repositorio | En `entorno.json` | En `main` |
|---|---|---|
| Plano de medios | `e7092e5` · `50980c4` | `c64fe6b` · `eb49e0d` |
| Este | `f0d0168` · `d000146` · `ea8faee` | `f0229fb` · `b6a4cc0` · `0e61d24` |
| Este, solo en versiones anteriores que se guardan | `d2d6d26` · `11d0706` | `0257504` · `fdc30c3` |

En las pruebas en vivo, los cuadros por segundo se miden entre el primer y el último cuadro. El campo `fps_sobre_duracion` es la cuenta anterior,
que dividía por toda la corrida, incluido abrir y cerrar la cámara. En las pruebas con clips, el `fps_efectivos` de `corridas.json` todavía es esa
cuenta anterior: es un dato interno y ninguna página lo informa.

## Cómo cierra cada prueba

Cada una se comparó contra lo que tenía anotado de antes. Hay de dos clases: 27 **repeticiones** y 28 **mediciones nuevas**. El campo
`veredicto` de cada `resultado.json` lo dice con estas palabras:

- **Idéntica** (`identico`), en las repeticiones: ya se sabía qué tenía que dar, y dio los mismos valores, campo por campo. En los videos, la
  comparación es contra las alertas de la etapa de desarrollo evaluadas de nuevo con la referencia corregida o, en la lectura por sujeto,
  contra la medición con que se eligió BoT-SORT.
- **Equivalente, con la diferencia declarada** (`equivalente_con_diferencia`): lo mismo, con una diferencia explicada. No quedó ninguna.
- **Otra combinación** (`otra_combinacion`), en las mediciones nuevas: no hay una medición igual con que compararla. Se muestra al lado de las
  anteriores, nunca en su lugar.

Tres quedaron parciales: [RT-03](RT-03/README.md), [RT-05](RT-05/README.md) y [RT-09](RT-09/README.md).
[Qué faltó y por qué](../README.md#las-pruebas-parciales).

## Las carpetas que no son una prueba

Son versiones anteriores y registros. Se guardan como constancia; ninguna cuenta en los resultados. Cada una tiene su `README.md`.

| Carpeta | Qué es |
|---|---|
| `<ID>.descartada-<fecha>/` | La versión anterior de una prueba que se volvió a correr porque cambió lo que se había escrito. Son doce: INT-03, cuando la huella de un modelo pasó a ser la de su fuente original, y once del cambio de algoritmo de seguimiento a BoT-SORT, el 25 de noviembre |
| `<ID>/enmiendas/<fecha>/` | Lo mismo cuando solo cambió la lectura por sujeto. La lectura por escena de esa prueba sigue siendo la original. Son once |
| `PLAT-01.<nombre>/` | Los registros anteriores de la plataforma, guardados cada vez que se reconstruyó la consola web. `PLAT-01.enmienda-11-25` es la plataforma con que corrieron las pruebas del 25 de noviembre. `PLAT-01.cierre-11-18` se recuperó del historial de git, porque el 25 se registró la plataforma de nuevo sin copiarlo antes. `PLAT-01.F7-jornada-1` y `PLAT-01.hasta-etapa-5` son las plataformas con que se filmaron las tomas del 1 y del 7 de noviembre |
| `_calibraciones/` | Las calibraciones de encuadre de la cámara en la jornada del 7 de noviembre |
| `_registro/` | La salida de los lanzamientos largos y la constancia de la limpieza de rutas |
