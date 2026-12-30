# Imágenes, a mayor resolución (IMG-04)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué detecta un modelo sin entrenar?](../../preguntas/que-detecta.md) › IMG-04 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Detecta mejor si se le da una imagen más grande?

**Qué dio.** No: con el mismo umbral, 0,511 a 800 píxeles y 0,508 a 560.

**Qué se concluye.** Trabajar a 560 píxeles no cuesta calidad en este banco, que exige poco en esto. Las 5.000 fotos de SHEL5K miden unos 416 píxeles y se agrandan en los dos casos.

## Los números

| AP50 | Total | Fotos de obra, validación (85) | Fotos de obra, prueba (62) | CHV (1.330) | SHEL5K (5.000) |
|---|---|---|---|---|---|
| Persona | **0,711** | 0,717 | 0,629 | 0,786 | 0,697 |
| Casco | **0,668** | 0,798 | 0,806 | 0,887 | 0,626 |
| Chaleco | **0,540** | 0,495 | 0,402 | 0,544 | — |
| Cabeza descubierta | **0,123** | 0,107 | 0,026 | — | 0,124 |
| Promedio de los cuatro (mAP50) | **0,511** |  |  |  |  |

| Con el mismo umbral (0,35) | 800 píxeles | 560 píxeles |
|---|---|---|
| Persona | 0,711 | 0,710 |
| Casco | 0,668 | 0,666 |
| Chaleco | 0,540 | 0,551 |
| Cabeza descubierta | 0,123 | 0,106 |
| Promedio de los cuatro (mAP50) | 0,511 | 0,508 |

Donde las fotos son más grandes, en CHV, tampoco cambia: las diferencias por tipo de objeto son de una centésima o menos. En las 147 fotos de obra se mueven más, unas a favor y otras en contra, pero son pocas cajas para concluir algo.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Grounding DINO tiny a 800 píxeles, contra las detecciones de IMG-01 filtradas con el mismo umbral de confianza (0,35). |
| Qué se esperaba | Sin pronóstico. Se informa al lado de las otras, no en su lugar. |
| Lee las corridas de | [IMG-01](../../gen2/IMG-01/README.md) |
| Cuándo se escribió | 29 de octubre de 2026, 02:42 UTC ([commit f0229fb](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f0229fb)) |
| Cuándo corrió | 30 de octubre de 2026, 23:10 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 51 · §17.5.2 |
| Volver a correrla | Con imágenes públicas y una GPU NVIDIA: [los pasos](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny.yaml), con la imagen llevada a 800 píxeles |
| Umbrales de confianza | caja 0,35 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» · «bare head» ([lista](../../../prompts/cr01_cr02_bench_v2.yaml)) |
| Material | [El banco de 6.477 imágenes](https://github.com/simonll4/e-ovrt-vdp/blob/main/plataforma/05-metodo-experimental.md#el-banco-de-imágenes-bench_v3), de tres fuentes |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`comparador/`](comparador/) | La medición con que se compara |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
