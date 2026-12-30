# Los modelos y las reglas son los declarados (INT-03)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Cuánto se puede confiar en estas cifras?](../../preguntas/confianza.md) › INT-03 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Los modelos, las palabras y las reglas son los declarados?

**Qué dio.** Sí: los 33 archivos de los modelos (los pesos y su configuración), las listas de palabras y las reglas coinciden con su huella.

**Qué se concluye.** La campaña arrancó con los modelos, las palabras y las reglas declarados. Es una verificación del punto de partida: con qué corrió cada prueba está en su página. Después se cambió el algoritmo que sigue a las personas ([por qué](../../README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha)).

## Los números

| Medida | Resultado |
|---|---|
| Pesos de los modelos | sí |
| Huella de la lista de palabras cr01_cr02_v2_short | sí |
| Huella de la lista de palabras eind_v1 | sí |
| Huella de la lista de palabras edir_v1 | sí |
| Huella de la lista de palabras cr01_cr02_bench_v2 | sí |
| Huella de la lista de palabras clase_nueva_v1 | sí |
| Huella de las reglas cr01_cr02_v2 | sí |
| Huella de las reglas cr01_cr02_v2_subject | sí |
| Huella de las reglas cr01_cr02_edir_v1 | sí |
| Huella de las reglas cr01_cr02_hyb_or_v1 | sí |
| Huella de las reglas cr01_bare_head_v1 | sí |
| Catálogos de modelo leídos | sí |

La primera vez que se corrió, un archivo no coincidía. La huella anotada era la de una copia guardada durante el desarrollo, no la del archivo publicado: se cambió la huella esperada por la de la fuente y se verificó de nuevo antes de medir. Al buscar la causa apareció, además, que la biblioteca no cargaba una parte de los pesos de Grounding DINO base, sin avisar; también se corrigió antes de medir.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Los modelos descargados de sus fuentes originales, los dos pesos del ajuste fino propio y las configuraciones congeladas del repositorio. |
| Qué se esperaba | Todos iguales. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/INT-03/prueba.yaml). Última enmienda, 30 de octubre de 2026, 02:35 UTC ([commit b6a4cc0](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/b6a4cc0)) |
| Cuándo corrió | 30 de octubre de 2026, 02:55 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Anexo E.2 · Tabla B.6 |
| Volver a correrla | Con las imágenes y los pesos bajados de su fuente: [pasos 2 y 3](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`INT-03.descartada-2026-10-30T025539+0000/`](../INT-03.descartada-2026-10-30T025539+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
