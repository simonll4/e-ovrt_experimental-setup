# Los videos y la referencia son los declarados (INT-02)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Cuánto se puede confiar en estas cifras?](../../preguntas/confianza.md) › INT-02 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Los videos y su referencia son los declarados?

**Qué dio.** Sí: los 47 videos y los 189 archivos de la referencia coinciden con su huella.

**Qué se concluye.** Los resultados en video se obtuvieron sobre la referencia corregida y publicada.

## Los números

| Medida | Resultado |
|---|---|
| Videos contra su manifiesto | sí |
| Referencia y anotaciones del banco | sí |
| Validación de la referencia de cada clip | sí |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las huellas de [`clip_bench`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/clip_bench.md). |
| Qué se esperaba | Todos iguales. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 29 de octubre de 2026, 23:34 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Anexo E · §17.5.4 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
