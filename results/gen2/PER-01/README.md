# Deducir la falta o pedirla, persona por persona (PER-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Cómo conviene expresar la infracción?](../../preguntas/como-expresar.md) › PER-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Conviene pedirle al modelo «persona sin casco», o buscar persona y casco y deducir la falta?

**Qué dio.** Para la falta de casco, deducir da más del doble en las dos fuentes: F1 0,546 contra 0,188 y 0,408 contra 0,189. Para el chaleco la diferencia es chica (0,479 contra 0,418).

**Qué se concluye.** La plataforma busca por separado y deduce. Para el chaleco la comparación quedó abierta.

## Los números

| Qué y dónde | F1 deduciendo la falta | F1 pidiendo la infracción directamente |
|---|---|---|
| Falta de casco, SHEL5K | 0,546 | 0,188 |
| Falta de casco, fotos de obra | 0,408 | 0,189 |
| Falta de chaleco, fotos de obra | 0,479 | 0,418 |

En SHEL5K la diferencia es clara. En las fotos de obra apunta para el mismo lado, pero son solo 28 personas sin casco y los intervalos se superponen.

## Cómo se hizo

|  |  |
|---|---|
| Con qué | El perfil operativo, persona por persona, sobre SHEL5K y las fotos de obra. Los umbrales se ajustan en la mitad de las imágenes y se mide en la otra mitad. La forma directa se probó con varias frases y se informa la que mejor dio en la mitad donde se mide, lo que la favorece: para la falta de casco en las fotos de obra, la mitad de ajuste elegía otra frase, que daba menos. |
| Qué se esperaba | Los mismos valores que en la etapa de desarrollo. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | Las detecciones, el 30 de octubre de 2026; la lectura final, el 31 de octubre de 2026, 00:03 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 52 |
| Volver a correrla | Con imágenes públicas y una GPU NVIDIA: [los pasos](../../../experiments/evidencia/README.md#repetir-una-prueba) |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles |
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
