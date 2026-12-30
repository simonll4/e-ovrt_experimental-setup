# Imágenes, con el perfil operativo (IMG-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué detecta un modelo sin entrenar?](../../preguntas/que-detecta.md) › IMG-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Qué detecta en imágenes el modelo que la plataforma usa por defecto?

**Qué dio.** Personas (0,78) y cascos (0,74), bien; chalecos (0,55), a medias; cabezas descubiertas (0,13), mal: buscándolas así encuentra al 31 % de las personas sin casco. El promedio es 0,551.

**Qué se concluye.** Es una razón más para deducir la falta de casco en lugar de buscar cabezas descubiertas.

## Los números

| AP50 | Total | Fotos de obra, validación (85) | Fotos de obra, prueba (62) | CHV (1.330) | SHEL5K (5.000) |
|---|---|---|---|---|---|
| Persona | **0,784** | 0,716 | 0,695 | 0,862 | 0,770 |
| Casco | **0,735** | 0,789 | 0,720 | 0,886 | 0,707 |
| Chaleco | **0,551** | 0,561 | 0,465 | 0,553 | — |
| Cabeza descubierta | **0,132** | 0,021 | 0,029 | — | 0,133 |
| Promedio de los cuatro (mAP50) | **0,551** |  |  |  |  |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Grounding DINO tiny, con las imágenes llevadas a 560 píxeles y cuatro palabras (persona, casco, chaleco, cabeza descubierta), sobre el banco de 6.477 imágenes. |
| Qué se esperaba | Los mismos valores que en la etapa de desarrollo, fuente por fuente. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 30 de octubre de 2026, 22:23 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 51 |
| Volver a correrla | Con imágenes públicas y una GPU NVIDIA: [los pasos](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» · «bare head» ([lista](../../../prompts/cr01_cr02_bench_v2.yaml)) |
| Material | [El banco de 6.477 imágenes](https://github.com/simonll4/e-ovrt-vdp/blob/main/plataforma/05-metodo-experimental.md#el-banco-de-imágenes-bench_v3), de tres fuentes |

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
