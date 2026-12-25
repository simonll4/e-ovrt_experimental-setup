# La consola web

**Muestra los resultados del proyecto, lanza los experimentos y corre la demo con cámara.**

> Es una parte de **[E-OVRT-VDP](https://github.com/simonll4/e-ovrt-vdp)**, una plataforma experimental que mira video de
> obra y avisa cuando una persona está sin casco o sin chaleco de alta visibilidad.

Para ver los resultados no necesita ningún servicio: los lee de este repositorio. Con
[`e-ovrt_datasets`](https://github.com/Pandulc/e-ovrt_datasets) clonado al lado muestra, además, qué se esperaba en cada clip. Para lanzar algo
habla por HTTP con los otros tres servicios (medios, control y distribución). No detecta ni decide alertas.

## Abrirla

Solo para ver los resultados, con Python 3.11 o posterior y Node 20 o posterior:

```bash
make install        # una vez: entorno de Python y dependencias de las pantallas
make serve          # arma las pantallas y abre http://localhost:8090
```

`make install` usa el `python3` del equipo. Si es anterior a 3.11, alcanza con el entorno de la raíz del repositorio, el que se arma con
`requirements-dev.txt` ([paso 1](../README.md#probarlo)):

```bash
(cd frontend && npm install && npm run build)
cd backend && ../../.venv/bin/uvicorn eovrt_webconsole.app:create_app --factory --port 8090
```

Para lanzar corridas y usar la cámara conviene levantar la plataforma completa, que ya la incluye:
[`infra/platform/`](../infra/platform/README.md).

## Qué hay en cada pantalla

Las direcciones van después de `http://localhost:8090/#`.

| Grupo | Pantalla | Dirección | Qué muestra | Necesita servicios |
|---|---|---|---|---|
| Evidencia | Inicio | `/` | Las siete preguntas del proyecto, con su respuesta. Cada una abre su página, con la tabla, las figuras y los límites | no |
| | Pruebas | `/resultados` | Las 55 pruebas. Cada una abre su detalle, y ahí cada clip muestra qué se esperaba y qué pasó | no |
| | Tomas en vivo | `/demo/sesiones` | Las sesiones con cámara guardadas. Tienen caras, así que existen solo en el equipo donde se grabaron | no |
| Demostrar | Plataforma | `/platform` | Qué está prendido, y el botón para cambiar de modelo | sí |
| | Correr un clip | `/correr-clip` | Un clip por toda la cadena, de la detección al aviso | sí |
| | Demo con cámara | `/demo` | La demo en vivo. [Cómo se opera](../infra/demo/README.md) | sí |
| Al pie del Inicio | Cómo leer | `/documentacion` | Los términos, en palabras comunes | no |
| | Archivo | `/archivo` | La etapa de desarrollo | no |

Quedan fuera de la barra, pero siguen andando, las pantallas de trabajo del equipo: `/corridas`, `/compose` (nueva corrida), `/experiments`,
`/compare`, `/prompts`, `/catalog`, `/cameras` y `/clips`.

En un clon recién bajado hay cosas que no aparecen, porque no se publican. La pantalla lo avisa:

- los videos y los cuadros anotados;
- las corridas completas de las pruebas finales, con sus alertas y las cajas de cada cuadro. De cada clip se ven igual las cuentas y las falsas
  alarmas, que están en la evaluación;
- las corridas originales de la etapa de desarrollo (`results/evidence-runs/`).

## Cómo funciona

- **`backend/`** es un servidor en FastAPI. Lee los archivos del repositorio, habla con los servicios y entrega las pantallas ya armadas.
- **`frontend/`** son las pantallas, en React.

**Los resultados.** Las cifras salen de `results/gen2/`, y los textos, de `results/evidence-vista/*.yaml`. Los textos no llevan cifras
escritas a mano: nombran el campo y la consola pone el valor.

**Lanzar un experimento.** La consola manda la configuración a cada servicio en orden (control, distribución y medios), sigue el estado,
evalúa las alertas si hay una referencia anotada y junta todo en `runs/<experimento>/`. Un experimento terminado se puede volver a abrir
después de reiniciarla. El formato está en [`docs/experiments.md`](../docs/experiments.md).

**Cambiar de modelo.** Con la plataforma en Docker, la consola prende y apaga las instancias del plano de medios. Sin Docker habla con el
único servicio que se le indique.

**Las cámaras.** Las direcciones con su clave viven en `cameras/`, que no se publica. Al guardar un experimento la clave se reemplaza por
`***`, y hay que volver a ponerla para lanzarlo de nuevo.

### Las listas de palabras

`/prompts` crea y edita las listas de `prompts/`, con tres garantías:

1. **Se valida antes de escribir.** Una lista mal armada devuelve un error que dice qué campo falló; nunca queda a medias en el disco.
2. **Una lista congelada no se edita ni se borra.** Al congelarla se guarda la huella de su contenido, y cualquier intento de cambiarla se
   rechaza.
3. **El estado cambia solo con acciones explícitas:** pedir el congelamiento, confirmarlo o derivar una lista nueva de otra.

La consola nunca hace commits. Lo que cambia queda en la carpeta, para revisarlo.

| Pedido | Qué hace |
|---|---|
| `GET /api/prompt-sets` | las lista, con su estado |
| `GET /api/prompt-sets/{id}` | una, completa |
| `POST /api/prompt-sets` | crea una nueva, editable |
| `PUT /api/prompt-sets/{id}` · `DELETE /api/prompt-sets/{id}` | edita o borra una que no esté congelada |
| `POST /api/prompt-sets/{id}/freeze-request` · `…/freeze` | pide el congelamiento y lo confirma |
| `POST /api/prompt-sets/{id}/derive` | crea una nueva a partir de otra |

Con la consola abierta, el resto de los pedidos está en <http://localhost:8090/docs>.

## Configuración

Todo es opcional.

| Variable | Para qué | Si no se define |
|---|---|---|
| `EOVRT_CONSOLE_SERVICE_URL` | dónde está el plano de medios | `http://localhost:8080` |
| `EOVRT_CONSOLE_CONTROL_SERVICE_URL` | dónde está el plano de control | `http://localhost:8081` |
| `EOVRT_CONSOLE_DISTRIBUTION_SERVICE_URL` | dónde está la distribución | `http://localhost:8082` |
| `EOVRT_CONSOLE_COMPOSE_DIR` | la carpeta del Docker Compose, para prender y apagar modelos | no maneja Docker |
| `EOVRT_CONSOLE_REPO_ROOT` | la raíz de este repositorio | la busca sola |
| `EOVRT_CONSOLE_WORKSPACES_EXTRA` | otras carpetas donde buscar las corridas originales de una prueba | ninguna |
| `EOVRT_CONSOLE_DEMO_SESSIONS_EXTRA` | otras carpetas con sesiones en vivo guardadas | ninguna |
| `EOVRT_CONSOLE_DISTRIBUTION_TRANSPORT` | `subprocess` llama a la distribución como programa en lugar de por HTTP; es un respaldo | `http` |

Las demás están en `backend/src/eovrt_webconsole/settings.py`.

## Trabajar en el código

```bash
make dev-backend    # servidor en :8090, se recarga al guardar
make dev-frontend   # pantallas en :5173, en otra terminal
make test           # las pruebas del servidor y las de las pantallas
make lint           # el estilo del servidor
make smoke          # con el servidor prendido, comprueba que responda
```

[Cuántas tienen que pasar](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/verificacion.md).

`frontend/src/__tests__/contrato/` fija qué pide cada pantalla y qué se puede hacer en ella, sin mirar su aspecto. Tiene que seguir pasando
después de cualquier rediseño.
