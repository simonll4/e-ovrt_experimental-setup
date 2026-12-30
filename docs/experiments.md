# Cómo se escribe un experimento

Un experimento es un archivo que dice qué se corre: qué video o imágenes, qué modelo, qué palabras se le dan y con qué parámetros.
Viven en [`experiments/`](../experiments/README.md), que dice cuáles están vigentes. Se arman y se lanzan desde la
[consola web](../webconsole/README.md), que resuelve las referencias y le manda a cada servicio su pedido. El archivo no se le puede
mandar tal cual a un servicio: la API de cada uno tiene su propio formato (por ejemplo, la del
[plano de medios](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/docs/usage.md)).

Hay dos formatos:

- **De un solo servicio** (§1): una corrida del plano de medios. Alcanza para saber qué detecta un modelo.
- **De toda la plataforma** (§2): compone medios, control y, si se quiere, distribución. Es el que llega hasta la alerta.

Las 55 pruebas de la campaña final son otra cosa: se declaran en
[`experiments/evidencia/`](../experiments/evidencia/README.md) y el programa que las corre arma estos archivos por ellas.

## 1. De un solo servicio

```yaml
run:
  scenario: DBE                # DBE = en diferido, sobre archivos; EBE = en vivo. Es una etiqueta de la corrida
  name: <nombre_corrida>
  description: "..."
  # max_units: 50              # opcional: corta a esa cantidad de imágenes o cuadros
experiment:                    # opcional; queda en el summary.json de la corrida
  id: <id_experimento>
source:
  ref: <dataset>               # → e-ovrt_media-plane/configs/datasets/<dataset>.yaml
model:
  ref: <familia>/<variante>    # → e-ovrt_media-plane/configs/models/<...>.yaml
  device: cuda                 # lo que se escribe acá pisa lo del catálogo
prompts:
  ref: <lista_de_palabras>     # → e-ovrt_experimental-setup/prompts/<lista>.yaml
  active_ids: [person, helmet, vest]
# opcionales, del plano de medios: topology, transport, rate_control, postprocess, outputs, logging, debug
```

`run`, `source`, `model` y `prompts` son obligatorios. Cada `ref` se busca en un lugar distinto:

| Referencia | Dónde se busca | Cómo se encuentra |
|---|---|---|
| `prompts.ref` | `prompts/` de este repositorio | se sube desde el manifiesto hasta la carpeta que contiene `prompts/` |
| `model.ref` | `configs/models/` del plano de medios | relativo a ese repositorio, o en `EOVRT_MEDIA_CATALOG_ROOT` |
| `source.ref` | `configs/datasets/` del plano de medios | igual que `model.ref` |

Los repositorios tienen que estar en carpetas hermanas. El catálogo de hoy es:

- **modelos:** `grounding-dino/{gdino-tiny, gdino-base, gdino-tiny-560, gdino-base-560}`,
  `yoloe/{yoloe-26s, yoloe-26m, yoloe-26l, yoloe-26x, yoloe-26s-ft-t1, yoloe-26s-ft-t2}` y `mock`, un detector simulado que no
  necesita pesos ni GPU. El sufijo `-560` es la resolución de entrada; `-ft-` son los del [ajuste fino](../finetuning/README.md);
- **datos:** `demo_v2`, `bench_v2_val` y `bench_v2_test`.

`mock_chv.yaml`, los dos `video_annotated*.yaml` y cuatro de `bench_v2/` (los de MM-GDINO) piden datos o modelos que se retiraron
del catálogo. Se conservan porque describen corridas hechas; no se pueden volver a lanzar tal cual.

## 2. De toda la plataforma

Un manifiesto (`manifest.yaml`) con el formato `experiment.manifest.v1`, que apunta a la configuración de cada servicio:

```yaml
schema_version: experiment.manifest.v1
slug: <slug>                     # = nombre de la carpeta
experiment_id: <id> | null
runs:
  media:
    service: media-plane
    config: /ruta/absoluta/al/media.yaml
    mode: run
  control:
    service: control-plane
    config: /ruta/absoluta/al/control.yaml
    mode: live                   # en vivo: escucha las detecciones. replay: relee el archivo de una corrida
  distribution:                  # opcional
    service: alert-distribution
    config: /ruta/absoluta/al/distribution.yaml
    mode: live                   # tiene que coincidir con el del control
    endpoint: tcp://control-plane:5558
    idle_timeout_ms: 300000
sequencing: control_first
report: {}                       # se completa al terminar
frozen: {}
clip_id: <clip> | null           # si hay referencia anotada contra la cual evaluar
ground_truth: <ruta> | null
derives_from: <slug>             # opcional: de qué experimento sale
changes: "<qué cambia>"
```

[`experiments/oakd_docker_live/`](../experiments/oakd_docker_live/) es un ejemplo completo, con los tres servicios.

Lo que conviene saber antes de escribir uno:

- **Las rutas son absolutas.** Cada servicio abre el archivo por su cuenta, y todos ven los repositorios en la misma ruta. Al usar
  uno de los ejemplos hay que cambiar esas rutas por las propias.
- **El orden no se elige.** La consola lanza primero el control, después la distribución (que necesita el identificador de la
  corrida de control) y al final los medios. Los mensajes van por un canal que no guarda lo anterior a la suscripción: si los medios
  empezaran antes, el control perdería cuadros.
- **Son dos canales distintos.** Las detecciones viajan de medios a control por el puerto `5557`; las alertas, de control a
  distribución, por el `5558`. El segundo viene apagado (`alert_bus.enabled: false`); al lanzar en vivo con distribución, la consola
  lo prende y el control espera a que la distribución escuche antes de publicar.
- **La consola completa sola** `control.input` y `media.bus`. No hace falta escribirlos.
- **El modelo no va en `media.yaml`.** Es el que tiene cargado el servicio de medios en ese momento.

## 3. Correr y evaluar

Con la plataforma levantada ([`infra/platform/`](../infra/platform/README.md)) se elige el experimento en
`http://localhost:8090/#/experiments` y se lanza. Para
trabajar con un solo servicio, sin Docker:

```bash
# 1) el servicio de medios, desde su repositorio
cd ../e-ovrt_media-plane && source .venv/bin/activate
EOVRT_MODEL_REF=mock make serve          # o grounding-dino/gdino-tiny-560, yoloe/yoloe-26s…

# 2) la consola, en otra terminal
cd ../e-ovrt_experimental-setup/webconsole && make serve
```

Las salidas (`detections.jsonl`, `summary.json`, `metrics.jsonl` y los cuadros de muestra) quedan en `runs/<run_id>/` de cada
servicio. La consola junta las de un mismo experimento en `runs/` de este repositorio.

Una corrida sobre imágenes anotadas se evalúa desde el plano de medios. **Hay que decirle contra qué referencia**: sin eso usa la de
un banco anterior. El banco `bench_v3` se evalúa fuente por fuente; por ejemplo, para SHEL5K:

```bash
cd ../e-ovrt_media-plane && source .venv/bin/activate
B=../e-ovrt_datasets/datasets/processed/coco/bench/curated
python -m eovrt_media.tools.evaluate --run runs/<run_id> \
    --bench-coco $B/bench_stratum_shel5k.json --person-gt $B/person_gt_shel5k.json   # AP por clase y recall de «persona sin casco»
python -m eovrt_media.tools.inspect_runs compare runs/                                # comparar corridas
```

Las alertas en video se evalúan contra los episodios anotados con `eovrt-control evaluate-alerts`, del
[plano de control](https://github.com/Pandulc/e-ovrt_control-plane).

## 4. Agregar un experimento

1. Copiar uno vigente con otro nombre.
2. Ajustar las referencias. Una lista de palabras nueva se escribe como explica [`prompt-sets.md`](prompt-sets.md).
3. Lanzarlo desde la consola. Si algo está mal, lo dice antes de correr y señala el campo.

## Anexo: la matriz `bench_v2/`

Doce manifiestos de junio y julio de 2026: seis modelos sobre las dos mitades (`val` y `test`) de un banco anterior, de 196 imágenes.
**Es archivo**: el banco vigente es `bench_v3` y los resultados son los de las pruebas IMG de la
[campaña final](../results/preguntas/que-detecta.md). Los nombres se leen así: `b2_<g|y>_e<N>_<modelo>_<val|test>.yaml`, con `g` para
la familia Grounding DINO e `y` para YOLOE.
