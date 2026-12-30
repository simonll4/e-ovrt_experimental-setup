# Uno de cada 7 cuadros, por escena (DEN-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › DEN-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Cuánto se pierde mirando uno de cada 7 cuadros (unos 4 por segundo)?

**Qué dio.** Detecta 25 de 33 episodios (F1 0,746), contra 29 con todos los cuadros.

**Qué se concluye.** A un ritmo parecido al de la cámara en vivo, la falta de casco se sigue detectando (23 de 26, contra 22 con todos los cuadros) y la de chaleco casi se pierde (2 de 7, contra 7).

## Los números

| Lectura | Episodios detectados | Falsas alarmas en los clips con infracción | Falsas alarmas en los clips sin infracción | Avisos repetidos | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| Mirando la escena | 25 de 33 | 9 | 0 | 3 | 0,735 | 0,758 | **0,746** |

Los cuadros se saltean con un paso fijo, siempre los mismos. No es igual que perderlos porque el modelo no da abasto: en vivo se tira el más viejo y los huecos salen desparejos. En un control posterior, fuera de las 55 pruebas, se eligieron con los huecos reales de las tomas que descartaron, en la misma cantidad: el F1 medio cambió dos centésimas o menos. Con la cámara de la demostración casi no hay descarte ([RT-04](../../gen2/RT-04/README.md)).

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Las condiciones de ALR-01, con uno de cada 7 cuadros. |
| Qué se esperaba | Los mismos valores que daban las alertas de la etapa de desarrollo con la referencia corregida. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 30 de octubre de 2026, 21:51 UTC |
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
| Cuadros que se miran | uno de cada 7 |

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
