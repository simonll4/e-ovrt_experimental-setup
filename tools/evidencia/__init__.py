"""Driver de la evidencia de la generación 2 (docs/operacion/134 del repo `docs`).

Cada prueba del catálogo (`experiments/evidencia/<ID>/prueba.yaml`) se pre-registra antes de
correr, se ejecuta y deja su carpeta en `results/gen2/<ID>/`. Las corridas con material grabado, las
relecturas y las tomas de latencia (RT-03) pasan por el runner de experimentos de la consola
(`POST /api/experiments/run`). Las excepciones: las tomas de RT-04 a RT-09 son sesiones de `/demo`, que
se importan; DIST-01 corre dentro del contenedor de distribución; y las pruebas de integridad y de
análisis no lanzan corridas.

Corre donde corre la consola: en el deploy Docker, dentro del contenedor `console` (ver
`infra/platform/evidencia.sh` / `.ps1`); en una PC con los servicios nativos, con el venv del
repo. Solo usa la biblioteca estándar, PyYAML y los scripts de medición de los repos hermanos.
"""
