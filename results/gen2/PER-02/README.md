# Deducir la falta o pedirla, con Grounding DINO base (PER-02)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Cómo conviene expresar la infracción?](../../preguntas/como-expresar.md) › PER-02 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Se repite con el modelo más grande de la familia?

**Qué dio.** Sí: para la falta de casco, F1 0,495 contra 0,166 en SHEL5K y 0,426 contra 0,182 en obra.

**Qué se concluye.** Que convenga deducir la falta de casco se repite con el modelo más grande de la familia.

## Los números

| Qué y dónde | F1 deduciendo la falta | F1 pidiendo la infracción directamente |
|---|---|---|
| Falta de casco, SHEL5K | 0,495 | 0,166 |
| Falta de casco, fotos de obra | 0,426 | 0,182 |
| Falta de chaleco, fotos de obra | 0,543 | 0,389 |

Como en [PER-01](../../gen2/PER-01/README.md), en las fotos de obra son solo 28 personas sin casco y los intervalos se superponen. La pregunta escrita antes de correr era si la dificultad viene de la capacidad del codificador de texto. Esta prueba no la responde: los dos modelos usan el mismo tipo de codificador, y lo que cambia es la parte visual y los datos con que se entrenaron.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Grounding DINO base, con las mismas imágenes y el mismo cálculo que PER-01. |
| Qué se esperaba | La misma conclusión, con valores algo distintos, porque se corrigió cómo se cargan los pesos de este modelo. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/PER-02/prueba.yaml). Última enmienda, 30 de octubre de 2026, 18:59 UTC ([commit 0e61d24](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/0e61d24)) |
| Cuándo corrió | 31 de octubre de 2026, 01:01 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | completa |
| En el informe | Tabla 52 |
| Volver a correrla | Con imágenes públicas y una GPU NVIDIA: [los pasos](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO base](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-base-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/eind_v1.yaml))<br>«person without hard hat» · «construction worker without safety helmet» · «person with bare head on construction site» · «person without safety vest» · «construction worker without reflective vest» · «person without bright colored safety clothing» ([lista](../../../prompts/edir_v1.yaml)) |
| Material | SHEL5K (5.000 imágenes) y las 147 fotos de obra |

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
