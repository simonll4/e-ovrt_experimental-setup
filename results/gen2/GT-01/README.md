# Las marcas del operador contra la referencia (GT-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Cuánto se puede confiar en estas cifras?](../../preguntas/confianza.md) › GT-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿La referencia marca bien cuándo empieza cada infracción?

**Qué dio.** 32 de 33 inicios coinciden a menos de medio segundo con la marca que hizo el operador al recortar el clip, y 33 de 33 a menos de un segundo.

**Qué se concluye.** Los dos registros coinciden, pero no son del todo independientes. En la revisión de octubre de 2026 una parte de los clips se eligió porque no coincidían. Antes de corregirlos, 29 inicios estaban a menos de medio segundo de la marca y 30, a menos de uno. Cada corrección salió de mirar la imagen, no de copiar la marca ([la revisión](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/revision_dirigida_2026-10/README.md)). No reemplaza a una segunda persona anotando, que no hubo.

## Los números

| Medida | Resultado |
|---|---|
| Marcas del operador a medio segundo o menos del inicio anotado | 32 de 33 |
| Marcas del operador a un segundo o menos del inicio anotado | 33 de 33 |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las marcas del recorte de los clips del rodaje, contra los episodios de la referencia. |
| Qué se esperaba | Exactamente esa coincidencia, porque los dos registros están versionados. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 29 de octubre de 2026, 23:32 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | §17.5.7 (limitaciones) · Anexo E |
| Volver a correrla | Con los archivos publicados: compara dos registros de [`e-ovrt_datasets`](https://github.com/Pandulc/e-ovrt_datasets) |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
