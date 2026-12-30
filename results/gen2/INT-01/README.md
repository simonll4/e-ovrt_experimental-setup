# Las imágenes son las declaradas (INT-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Cuánto se puede confiar en estas cifras?](../../preguntas/confianza.md) › INT-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Las imágenes del banco son las declaradas?

**Qué dio.** Sí: las 6.477 coinciden con su huella, y el banco se vuelve a armar idéntico a partir de los archivos de sus cuatro partes.

**Qué se concluye.** Los resultados en imágenes se obtuvieron sobre el banco publicado.

## Los números

| Medida | Resultado |
|---|---|
| Huellas de las imágenes del banco | sí |
| Verificador de las partes del banco, sin errores (no llegó a comparar: ver la nota) | sí |
| Banco armado desde los archivos de sus cuatro partes | sí |

Una parte de lo previsto no se hizo en el equipo final: volver a generar los archivos de CHV y SHEL5K desde las anotaciones convertidas. Faltaba ese paso intermedio; el chequeo lo salteó y aun así figura como «sí». Se había comprobado el 19 de agosto, en la etapa de desarrollo. No cambia la conclusión: si esos archivos fueran otros, el banco armado no daría la huella publicada.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | La lista de huellas del banco de imágenes, [`bench_v3`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/bench_v3.md). |
| Qué se esperaba | Todas iguales. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 29 de octubre de 2026, 23:33 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Anexo E.1 · Anexo E.2 |
| Volver a correrla | Con las imágenes y los pesos bajados de su fuente: [pasos 2 y 3](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
