# Uno de cada 15 cuadros, por escena (DEN-03)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › DEN-03 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Y con uno de cada 15 (2 por segundo)?

**Qué dio.** Detecta 23 de 33 (F1 0,719).

**Qué se concluye.** Pierde algo más que a 4 por segundo. Es la diferencia menos segura de toda la serie ([GT-02](../../gen2/GT-02/README.md)).

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Mirando la escena | 23 de 33 | 8 | 0 | 3 | 0,742 | 0,697 | **0,719** |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las condiciones de ALR-01, con uno de cada 15 cuadros. |
| Qué se esperaba | Los mismos valores que daban las alertas de la etapa de desarrollo con la referencia corregida. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 30 de octubre de 2026, 21:59 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 54 (densidad) · §17.5.5 |
| Volver a correrla | Hacen falta los videos, que [no se publican](https://github.com/simonll4/e-ovrt-vdp/blob/main/evidencia/material-de-video.md). Lo que se midió sobre ellos se puede revisar en los archivos de abajo |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml) |
| Material | 34 clips del rodaje |
| Cuadros que se miran | uno de cada 15 |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`metrics.json`](metrics.json) | Las métricas del evaluador |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
