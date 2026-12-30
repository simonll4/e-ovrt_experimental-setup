# Una clase nueva sin entrenar, con YOLOE-26x (EXT-02)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué detecta un modelo sin entrenar?](../../preguntas/que-detecta.md) › EXT-02 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Funciona también en la otra familia de modelos?

**Qué dio.** Sí, con menos acierto: maquinaria 0,24 contra 0,66. Vehículo da 0,09, con y sin maquinaria en la lista.

**Qué se concluye.** Agregar una clase sin entrenar no depende de un modelo en particular. Con YOLOE no se vio que estas dos palabras se estorben, aunque «vehículo» casi no se detecta.

## Los números

| Medida | Resultado |
|---|---|
| AP50 de maquinaria en obra, una clase nueva sin entrenar | 0,241 |
| AP50 de vehículo, con maquinaria entre las clases pedidas | 0,091 |
| AP50 de vehículo, sin maquinaria entre las clases pedidas | 0,091 |
| AP50 de persona contra los trabajadores anotados de MOCS | 0,706 |

El 0,09 de vehículo son 6 aciertos sobre 76. No quiere decir que YOLOE los vea mejor que Grounding DINO, que sin maquinaria en la lista encontró 13, con muchas más cajas equivocadas.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | YOLOE-26x, con las mismas palabras e imágenes que EXT-01. |
| Qué se esperaba | Sin pronóstico; era la primera medición de una clase nueva con YOLOE. |
| Cuándo se escribió | 24 de noviembre de 2026, 04:58 UTC ([commit 818ec99](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/818ec99)) |
| Cuándo corrió | 25 de noviembre de 2026, 22:42 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 51 (extensibilidad) · §17.5.1 · §18.2 |
| Volver a correrla | Con imágenes públicas y una GPU NVIDIA: [los pasos](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## La configuración

|  |  |
|---|---|
| Modelo | [YOLOE-26x](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/yoloe/yoloe-26x.yaml), con la imagen llevada a 640 píxeles |
| Umbrales de confianza | confianza 0,25 |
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
