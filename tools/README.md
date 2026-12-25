# Los programas

| Qué | Para qué | Estado |
|---|---|---|
| [`evidencia/`](evidencia/) | Corre las 55 pruebas de la campaña final y guarda lo que dieron en [`results/gen2/`](../results/gen2/README.md). Se usa desde [`infra/platform/`](../infra/platform/README.md): [cómo repetir una prueba](../experiments/evidencia/README.md#repetir-una-prueba) | vigente |
| [`paginas_resultados/`](paginas_resultados/) | Escribe las páginas de [`results/`](../results/README.md) desde la evidencia. `python -m tools.paginas_resultados` las actualiza; con `--comprobar` dice si están al día | vigente |
| [`evidence_archive/`](evidence_archive/), `evidence_runs.py` | El inventario de las corridas de la etapa de desarrollo | archivo |
| [`talert_campaign/`](talert_campaign/), `t_alert_notification_campaign.py` | La medición de la entrega del aviso en la etapa de desarrollo | archivo |

Se corren desde la raíz del repositorio, con [su entorno](../README.md). Las pruebas de código están en [`tests/`](../tests/).
