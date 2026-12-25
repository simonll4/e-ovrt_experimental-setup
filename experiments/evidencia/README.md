# Las 55 pruebas de la campaña final

**Cada prueba se escribió antes de correrla.** Hay una carpeta por prueba, con un archivo: `prueba.yaml`. Lo que dio está en
[`results/gen2/`](../../results/gen2/README.md), en una carpeta con el mismo nombre, y explicado en
[los resultados finales](../../results/README.md).

| Si querés… | Andá a |
|---|---|
| saber qué dio cada prueba | [las 55, en una línea cada una](../../results/README.md) |
| entender un `prueba.yaml` | [Cómo leerlo](#cómo-leer-un-pruebayaml) |
| comprobar que se escribió antes | [Cómo comprobarlo](#cómo-comprobar-que-se-escribió-antes) |
| repetir una prueba en tu equipo | [Qué hace falta](#repetir-una-prueba) |
| ver de dónde salió un valor esperado | [los archivos de referencia](referencias/README.md) |
| saber cómo se organizó la campaña | [el cuaderno](CUADERNO.md) |

## Cómo leer un `prueba.yaml`

| Campo | Qué dice |
|---|---|
| `titulo`, `pregunta` | Qué se quiso saber |
| `informe` | La tabla del informe que la usa |
| `config`, `receta` | Con qué: modelo, palabras, reglas, datos y las huellas de esos archivos |
| `gen1` | Lo que había antes para comparar: los valores de la etapa de desarrollo o los de la medición con que se eligió el algoritmo de seguimiento |
| `esperado` | Qué se esperaba que diera |
| `veredictos_posibles` | Cómo podía cerrar: idéntica, equivalente con la diferencia declarada, u otra combinación |

Están escritos para el equipo, con sus abreviaturas, y no se corrigen porque son la constancia de lo que se dijo antes de medir. Las que más
aparecen:

| Dice | Es |
|---|---|
| `gen1`, `gen2`, «generación 1», «generación 2» | La etapa de desarrollo y la campaña final |
| «campeón» | El modelo que la plataforma usa por defecto. Hoy se lo llama perfil operativo |
| «la Victus» | El equipo donde se despliega la plataforma y se corrieron las pruebas |
| «GT» · «estrato» | La referencia anotada · cada una de las fuentes del banco de imágenes |
| «asociador» | El algoritmo que sigue a cada persona de un cuadro al otro |
| E-IND · E-DIR | Deducir la falta, buscando a la persona y al casco · pedirle al modelo la infracción directamente |
| T1, G1, R2 y parecidos | Corridas de la etapa de desarrollo. `receta.campanas`, en [GT-02](GT-02/prueba.yaml), dice qué prueba repite a cada una |
| G3 | El ensayo general de la demostración |
| «doc 134», ADR-021, F-RT1 | Un documento, una decisión y un hallazgo del cuaderno interno del equipo, que no se publica |
| `docs/operacion/…` | Un archivo de ese cuaderno. Los valores que se tomaron de ahí están copiados al lado, en `valores`, y los archivos de donde salen, en [`referencias/`](referencias/README.md) |

## Cómo comprobar que se escribió antes

La fecha está en el historial de git, y la de la corrida, en el resultado:

```bash
git log --format='%h %cI' -- experiments/evidencia/IMG-01/prueba.yaml           # cuándo se escribió
grep -m1 '"generado"' results/gen2/IMG-01/resultado.json                        # cuándo corrió
diff experiments/evidencia/IMG-01/prueba.yaml results/gen2/IMG-01/prueba.yaml   # el que se usó es el mismo
```

El programa que corre las pruebas copia `prueba.yaml` a la carpeta del resultado. Si el original cambia después, se niega a seguir sobre esa
carpeta: hay que archivar lo anterior (la carpeta entera, o solo la lectura que se reemplaza), que queda a la vista. La página de cada prueba muestra las dos fechas y enlaza el commit.

Pasó dos veces, y en las dos la corrida anterior sigue publicada:

- **INT-03, el 30 de octubre.** La primera corrida encontró un archivo distinto de lo anotado: la huella esperada era la de una copia
  propia y no la del archivo publicado. Se corrigió y se verificó de nuevo ([qué pasó](../../results/gen2/INT-03/README.md)).
- **22 pruebas, el 23 de noviembre.** Se cambió el algoritmo que sigue a las personas y se volvió a leer lo que dependía de él
  ([por qué, y qué cambió](../../results/README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha)).

## Repetir una prueba

Con datos públicos se pueden repetir nueve, desde cero:

| Prueba | Qué mide | Imágenes que hay que bajar | Valor publicado |
|---|---|---|---|
| IMG-01 | Qué detecta Grounding DINO tiny en 6.477 imágenes | CHV, SHEL5K y Construction Site Safety, versión 27 | mAP50 0,551 |
| IMG-02 | Lo mismo, con Grounding DINO base | las mismas | mAP50 0,525 |
| IMG-03 | Lo mismo, con YOLOE-26x | las mismas | mAP50 0,442 |
| IMG-04 | Grounding DINO tiny a 800 píxeles. Lee también la salida de IMG-01, que tiene que correr antes en la misma carpeta | las mismas | mAP50 0,511 |
| IMG-05 | Lo mismo que IMG-01, con YOLOE-26s | las mismas | mAP50 0,426 |
| PER-01 | Si a cada persona le falta el casco o el chaleco, con Grounding DINO tiny | SHEL5K y Construction Site Safety, versión 27 | F1 sin casco, fotos de obra: 0,408 deduciéndolo y 0,189 pidiéndolo |
| PER-02 | Lo mismo, con Grounding DINO base | las mismas | 0,426 y 0,182 |
| EXT-01 | Una clase nueva sin entrenar, con Grounding DINO tiny | MOCS y Construction Site Safety, versión 27 | AP50 de maquinaria 0,662 |
| EXT-02 | Lo mismo, con YOLOE-26x | las mismas | AP50 de maquinaria 0,241 |

Son cinco pasos, en este orden. Hace falta una GPU NVIDIA y tener los cinco repositorios en la misma carpeta.

1. **Las imágenes.** Se bajan con los scripts de
   [`e-ovrt_datasets`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/scripts/download/README.md), que también dice cómo
   verificarlas por huella. Construction Site Safety y MOCS piden una clave gratuita de Roboflow.
2. **Los pesos de los modelos.** Son unos 4 GB, y el entorno de Python que hace falta para bajarlos (3.11 o 3.12) ocupa otros 6. Se verifican
   contra [la lista de huellas](INT-03/modelos.sha256), que incluye también los dos modelos del ajuste fino. Desde la carpeta que tiene los
   repositorios:

```bash
cd e-ovrt_media-plane
python3 -m venv .venv && source .venv/bin/activate
pip install -c constraints.txt -e ".[gpu]"
make download-models
sha256sum -c --ignore-missing --quiet ../e-ovrt_experimental-setup/experiments/evidencia/INT-03/modelos.sha256
```

3. **La plataforma**, con [estos pasos](../../infra/platform/README.md). Va después de los pesos: si se prende un detector y falta el archivo
   `mobileclip2_b.ts`, Docker crea una carpeta con ese nombre y los modelos YOLOE no cargan.
4. **Correrla**, con la salida en una carpeta propia para no pisar la publicada. Desde cualquier carpeta:

```bash
export EOVRT_WORKSPACE=/ruta/a/e-ovrt       # la misma que está en el archivo .env: la terminal no lo lee
SALIDA="${EOVRT_WORKSPACE:?falta definirla}/e-ovrt_experimental-setup/runs/mi-repeticion"
for orden in verificar correr; do
  docker exec -e EOVRT_EVIDENCIA_SALIDA="$SALIDA" eovrt-console-1 \
    sh -c 'cd "$EOVRT_CONSOLE_REPO_ROOT" && python -m tools.evidencia "$@"' sh "$orden" IMG-01
done
```

5. **Comparar con lo publicado**, desde la raíz de este repositorio:

```bash
python3 - <<'PY'
import json
for carpeta in ("runs/mi-repeticion/results/gen2", "results/gen2"):
    resumen = json.load(open(f"{carpeta}/IMG-01/resultado.json"))["resumen"]
    print(carpeta, {f["clave"]: round(f["valor"], 3) for f in resumen})
PY
```

En la campaña, con una RTX 4060 de 8 GB, cada IMG tardó entre 6 y 22 minutos; cada PER, casi una hora, y cada EXT, un par de minutos.
IMG-01, IMG-03, PER-01 y EXT-01 se corrieron en dos equipos con esa misma placa y dieron lo mismo. Con otra no se probó, y puede haber
diferencias chicas.

**Casi todas las demás necesitan los videos**, que no se publican: 34 clips propios, en los que aparecen los integrantes del proyecto, y 13 recortes de
videos de YouTube que no se redistribuyen. [Material de video](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md)
dice cómo pedir los propios y de dónde salen los otros. Sin los videos se puede revisar todo lo que se midió sobre ellos: la referencia
anotada está en [`e-ovrt_datasets`](https://github.com/Pandulc/e-ovrt_datasets/tree/main/datasets/processed/clip_bench) y la evaluación de
cada clip, en la carpeta `evals/` de cada prueba. Hay dos excepciones. Las tomas en vivo (RT-03 a RT-09) no se repiten con los videos:
necesitan una cámara y personas que actúen el guion, y no dan lo mismo dos veces. INT-01, INT-03 y PLAT-01 no usan video: comprueban
las imágenes, los pesos y las configuraciones, y el equipo.

## El cuaderno de la campaña

[`CUADERNO.md`](CUADERNO.md) tiene las notas con que el equipo organizó y corrió todo: las fases, las enmiendas y el guion de las jornadas con
cámara. Es archivo, y **sus comandos escriben sobre los resultados publicados**: para repetir una prueba, los pasos son los de arriba.
