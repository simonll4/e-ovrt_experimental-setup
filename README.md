# e-ovrt-vdp-experimental-setup

**Los experimentos y sus resultados, la consola web que los muestra y el despliegue de la plataforma completa.**

> Es una parte de **[E-OVRT-VDP](https://github.com/simonll4/e-ovrt-vdp)**, una plataforma experimental que mira video de
> obra y avisa cuando una persona está sin casco o sin chaleco de alta visibilidad.
>
> [Qué es el proyecto](https://github.com/simonll4/e-ovrt-vdp) ·
> [Resultados finales](results/README.md) ·
> [Levantar la plataforma completa](infra/platform/README.md) ·
> [El informe](https://github.com/simonll4/e-ovrt-vdp/blob/main/informe/README.md)

Acá se escribe qué se va a probar y con qué configuración, se corre y se guarda lo que dio. La consola web lo muestra. También es
el punto de partida para levantar todo: un solo archivo de Docker Compose arranca los tres servicios, la consola y el servidor de
mensajes. No detecta ni decide alertas: eso lo hacen los otros repositorios.

| Si querés… | Andá a |
|---|---|
| saber qué dio el proyecto | [los resultados finales](results/README.md) |
| verificar una prueba, o repetirla | [las 55 pruebas](experiments/evidencia/README.md) |
| levantar la plataforma en tu equipo | [el despliegue](infra/platform/README.md) |
| recorrer los resultados en pantalla | [la consola web](webconsole/README.md) |
| saber cómo se le dice al modelo qué buscar | [las listas de palabras](docs/prompt-sets.md) |
| ver qué pasó al entrenar un modelo con fotos de obra | [el ajuste fino](finetuning/README.md) |

## Dónde encaja

| Repositorio | Qué hace | Puerto |
|---|---|---|
| [e-ovrt-vdp](https://github.com/simonll4/e-ovrt-vdp) | La portada: qué es el proyecto, cómo funciona y qué resultados dio | — |
| [e-ovrt-vdp-media-plane](https://github.com/simonll4/e-ovrt-vdp-media-plane) | Plano de medios: recibe video o imágenes y detecta personas, cascos y chalecos | `:8080` |
| [e-ovrt_control-plane](https://github.com/Pandulc/e-ovrt_control-plane) | Plano de control: aplica las reglas y confirma la alerta cuando la falta se sostiene | `:8081` |
| [e-ovrt-vdp-alert-distribution](https://github.com/simonll4/e-ovrt-vdp-alert-distribution) | Distribución: entrega cada alerta confirmada por MQTT | `:8082` |
| **[e-ovrt-vdp-experimental-setup](https://github.com/simonll4/e-ovrt-vdp-experimental-setup)** | **Experimentos, resultados, consola web y despliegue de la plataforma completa** ← este repositorio | `:8090` |
| [e-ovrt_datasets](https://github.com/Pandulc/e-ovrt_datasets) | Datos: bancos de evaluación, anotaciones de referencia y los scripts que los arman | — |

## Probarlo

Para leer los resultados no hace falta instalar nada. Para ejecutar algo, los repositorios van uno al lado del otro en la misma
carpeta. Con Python 3.11 y Node 20 o posterior, sin GPU ni cámara. Si tu equipo tiene otra versión de Python, [`uv`](https://docs.astral.sh/uv/) consigue la que
hace falta: en lugar de `python3.11 -m venv .venv`, `uv venv --python 3.11 --seed .venv`.

```bash
mkdir e-ovrt && cd e-ovrt
git clone https://github.com/simonll4/e-ovrt-vdp-experimental-setup.git e-ovrt_experimental-setup
git clone https://github.com/Pandulc/e-ovrt_control-plane.git
git clone https://github.com/simonll4/e-ovrt-vdp-alert-distribution.git e-ovrt_alert-distribution
git clone https://github.com/Pandulc/e-ovrt_datasets.git      # qué se esperaba en cada video: la consola lo muestra
cd e-ovrt_experimental-setup

# 1. Comprobar que las páginas de resultados salen de la evidencia guardada: responde «al día»
python3.11 -m venv .venv && .venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m tools.paginas_resultados --comprobar

# 2. Abrir la consola con los resultados, sin ningún servicio prendido: http://localhost:8090
cd webconsole && make install && make serve
```

`make install` arma otro entorno, con el `python3` del equipo. Si es anterior a 3.11, la consola se abre
[con el del paso 1](webconsole/README.md#abrirla).

Las pruebas de código se corren desde la raíz con `.venv/bin/python -m pytest tests/` y `.venv/bin/python -m pytest finetuning/tests/`; las de la
consola, con `make test` desde `webconsole/`. [Cuántas tienen que pasar](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/verificacion.md).

Para detectar de verdad hacen falta Docker, los pesos de los modelos y, salvo con el detector simulado, una GPU NVIDIA. Los pasos
están en [`infra/platform/`](infra/platform/README.md).

## Qué hay en cada carpeta

| Carpeta | Qué tiene | Estado |
|---|---|---|
| `results/` | Los resultados: las respuestas, las 55 pruebas con su evidencia y, como archivo, los de la etapa de desarrollo | vigente |
| `experiments/` | Lo que se declara antes de correr: las 55 pruebas de la campaña final (`evidencia/`) y las configuraciones de las corridas anteriores | vigente |
| `prompts/` | Las listas de palabras que se le dan al modelo. Las congeladas no se modifican | vigente |
| `webconsole/` | La consola web: servidor en Python y pantallas en React | vigente |
| `infra/` | El despliegue con Docker Compose (`platform/`), la imagen de la consola y la guía de la demo con cámara | vigente |
| `tools/` | Los programas: el que corre las pruebas y el que escribe las páginas de resultados. También los de la etapa de desarrollo | [qué es cada uno](tools/README.md) |
| `tests/` | Las pruebas de código de `tools/` | vigente |
| `finetuning/` | El ajuste fino: recetas, trabajos del clúster y qué dieron los dos entrenamientos | terminado; no se adoptó |
| `docs/` | Los formatos de los experimentos y de las listas de palabras, y el archivo de diseños | [índice](docs/README.md) |
| `defensa/` | Los programas que arman videos ilustrativos, de la etapa de desarrollo. Lo que producen no se publica | archivo |

`runs/` (lo que escribe cada corrida) y `cameras/` (la configuración de las cámaras, con sus claves) existen solo en cada equipo.

## Cómo funciona

**Una prueba, de punta a punta.** Primero se escribe `experiments/evidencia/<ID>/prueba.yaml`: qué se quiere saber, con qué datos y
modelo, y qué se espera. Después `tools/evidencia/` la corre a través de la consola, por el mismo camino que usaría una persona, y
deja el resultado en `results/gen2/<ID>/`. Si lo escrito cambió, se niega a seguir sobre la misma carpeta. Una persona confirma el
cierre. Las páginas de `results/` se generan desde ahí; ninguna cifra se copia a mano.

**Un experimento es un manifiesto.** El archivo dice qué configuración usa cada servicio, y la consola los lanza en este orden:
control, distribución y medios. Quien escucha tiene que estar listo antes de que alguien hable; si no, se perderían mensajes.
Control y distribución leen y escriben carpetas compartidas, y por eso todo el conjunto ve los archivos en la misma ruta. El formato
está en [`docs/experiments.md`](docs/experiments.md).

**Las palabras son parte del experimento.** Los modelos buscan lo que se les escribe. La lista que usa la plataforma,
[`cr01_cr02_v2_short`](prompts/cr01_cr02_v2_short.yaml), tiene tres: `person`, `helmet` y `vest`. La falta de casco o de chaleco no se
le pide al modelo: la deduce el plano de control.

**Qué no se versiona.** Los videos, las imágenes, los pesos y las detecciones completas de cada corrida. Acá están las métricas, las
evaluaciones clip por clip, las configuraciones y las huellas. De dónde sale cada video y cómo pedir los propios está en
[el material de video](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md).

## Documentación

[`docs/README.md`](docs/README.md) ordena las guías vigentes, las de cada carpeta y el archivo.

## Licencia

El código, la documentación, los catálogos de experimento y los resultados de este repositorio se distribuyen bajo licencia MIT (ver
[`LICENSE`](LICENSE)).

La licencia no alcanza al material de video ni a los conjuntos de datos que los experimentos consumen: no se versionan acá y cada
fuente conserva sus propios términos, registrados en el
[repositorio de datos](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/license_registry.md).
