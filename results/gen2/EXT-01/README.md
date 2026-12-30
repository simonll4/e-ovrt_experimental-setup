# Una clase nueva sin entrenar (EXT-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué detecta un modelo sin entrenar?](../../preguntas/que-detecta.md) › EXT-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Se puede agregar algo nuevo que buscar sin entrenar nada?

**Qué dio.** Sí: con solo escribir la palabra encuentra maquinaria en obra (0,66). «Vehículo», en cambio, casi no sale (0,03), y nada si además se le pide maquinaria.

**Qué se concluye.** Una clase nueva se agrega escribiéndola, pero hay que probar cada palabra; a veces se estorban entre sí.

## Los números

| Medida | Resultado |
|---|---|
| AP50 de maquinaria en obra, una clase nueva sin entrenar | 0,662 |
| AP50 de vehículo, con maquinaria entre las clases pedidas | 0,000 |
| AP50 de vehículo, sin maquinaria entre las clases pedidas | 0,026 |
| AP50 de persona contra los trabajadores anotados de MOCS | 0,610 |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | El perfil operativo, con palabras que nunca se habían usado en el proyecto, sobre fotos de obra anotadas. |
| Qué se esperaba | Los mismos valores que en la etapa de desarrollo. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 30 de octubre de 2026, 22:06 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 51 (extensibilidad) · §17.5.3 |
| Volver a correrla | Con imágenes públicas y una GPU NVIDIA: [los pasos](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» · «machinery» · «vehicle» · «excavator» · «dump truck» · «tower crane» ([lista](../../../prompts/clase_nueva_v1.yaml)) |
| Material | Las 147 fotos de obra del banco, que tienen máquinas y vehículos anotados, y las de validación de [MOCS](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/license_registry.md), que solo anota personas |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
