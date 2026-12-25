# Los resultados en tablas

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

Las cifras de [las páginas de resultados](../README.md), en archivos para abrir con una planilla o leer desde un programa. Salen de la misma evidencia, [`gen2/`](../gen2/README.md), y no agregan nada nuevo. Los decimales van con punto y las columnas se separan con coma.

| Archivo | Qué tiene | Filas |
|---|---|---|
| [`alertas.csv`](alertas.csv) | Las alertas en los clips, del rodaje y de obra real: una fila por prueba y por lectura, con el modelo, las palabras y las reglas | 55 |
| [`alertas-por-clip.csv`](alertas-por-clip.csv) | Lo mismo, abierto clip por clip | 1429 |
| [`imagenes.csv`](imagenes.csv) | El banco de imágenes: una fila por modelo y por fuente | 30 |
| [`todas-las-cifras.csv`](todas-las-cifras.csv) | Las cifras de resumen de todas las pruebas, una por fila | 940 |

## Las columnas que piden explicación

| Columna | Qué es |
|---|---|
| `lectura` | Una misma corrida se puede leer de varias maneras, por ejemplo mirando la escena o siguiendo a cada persona |
| `pixeles` | A cuántos píxeles de lado se llevó la imagen antes de dársela al modelo |
| `un_cuadro_de_cada` | 1 quiere decir todos los cuadros del video, 30 por segundo |
| `episodios` | Las infracciones que hay en la referencia de esos clips |
| `falsas_alarmas_en_clips_con_infraccion` | Entran en la precisión y en el F1 |
| `falsas_alarmas_en_clips_sin_infraccion` | No entran en la precisión ni en el F1 |
| `avisos_repetidos` | Avisos de más sobre una infracción ya avisada. No entran en la precisión ni en el F1 |
| `ap50_*` | El AP50 de cada tipo de objeto. Una celda vacía es algo que esa fuente no tiene anotado |
