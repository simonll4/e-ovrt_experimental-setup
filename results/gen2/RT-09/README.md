# La ropa debajo del chaleco (RT-09)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › RT-09 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿De qué depende que siga viendo un chaleco que la persona ya se sacó?

**Qué dio.** Cambió con la remera y con el modelo; también pesó la pose. Con remera negra, el perfil operativo avisó en 0 de 2 tomas y Grounding DINO base, con otra persona, en 2 de 2. Con remera blanca, el operativo avisó en 2 de 2, y pidiéndole el chaleco con otra frase, en 0 de 2.

**Qué se concluye.** Un chaleco visto de más apaga una alerta verdadera sin que nadie lo note. La remera blanca tampoco lo resuelve del todo. El mismo día, con ella puesta, falló varias veces en [RT-04](../../gen2/RT-04/README.md).

**Qué faltó.** La prueba quedó parcial. La otra frase para el chaleco («reflective vest») con la remera negra. La falla con la remera negra ya estaba documentada, y esa frase había dado peor con la blanca. Con la negra no se midió en vivo.

## Los números

| Modelo | Cómo se le pide el chaleco | Remera | Escena | El aviso de chaleco salió como el guion |
|---|---|---|---|---|
| Grounding DINO base | «vest» (la oficial) | negra lisa | Se saca el chaleco | 2 de 2 |
| Grounding DINO tiny (perfil operativo) | «vest» (la oficial) | blanca lisa | Se saca el chaleco | 2 de 2 |
| Grounding DINO tiny (perfil operativo) | «vest» (la oficial) | negra lisa | Se saca el chaleco | 0 de 2 |
| Grounding DINO tiny (perfil operativo) | «reflective vest» | blanca lisa | Se saca el casco | 1 de 1 |
| Grounding DINO tiny (perfil operativo) | «reflective vest» | blanca lisa | Se saca el chaleco | 0 de 2 |

## Cómo se hizo

|  |  |
|---|---|
| Con qué | La cámara OAK-D y los chalecos reflectantes del rodaje. Se cambió la remera, el modelo o la frase que describe el chaleco. Las tomas con Grounding DINO base las hizo otra persona. |
| Qué se esperaba | Que lo decisivo fuera si el chaleco falso se ve seguido, no cuántas veces aparece. También, que con la otra frase avisara aun con la remera negra: eso no se llegó a probar. |
| Cuándo se escribió | 4 de noviembre de 2026, 12:18 UTC ([commit 42681ce](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/42681ce)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/42681ce/experiments/evidencia/RT-09/prueba.yaml). Última enmienda, 5 de noviembre de 2026, 03:58 UTC ([commit f1e5578](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/f1e5578)) |
| Cuándo corrió | Las tomas, el 7 de noviembre de 2026; la lectura final, el 12 de noviembre de 2026, 22:35 UTC |
| Frente a la medición anterior | **Otra combinación.** No hay una medición anterior de toda la prueba con que compararla: cambió el modelo, el equipo, la cámara o el material. |
| Estado | parcial |
| En el informe | Tabla 54 · §17.5.5 · §17.5.7 |
| Volver a correrla | Son tomas en vivo: hacen falta la cámara, los cascos, los chalecos y las personas. [El guion de cada escena](../../../experiments/evidencia/RT-04/escenas.json) está publicado |

## La configuración

|  |  |
|---|---|
| Modelo | [Grounding DINO tiny](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-tiny-560.yaml), con la imagen llevada a 560 píxeles<br>[Grounding DINO base](https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models/grounding-dino/gdino-base-560.yaml), con la imagen llevada a 560 píxeles |
| Umbrales de confianza | caja 0,30 · texto 0,25 · superposición entre cajas 0,50 |
| Qué se le pide | «person» · «helmet» · «vest» ([lista](../../../prompts/cr01_cr02_v2_short.yaml))<br>«person» · «helmet» · «reflective vest» ([lista](../../../prompts/cr01_cr02_v2_reflective.yaml)) |
| Reglas | Mirando la escena: [`cr01_cr02_v2`](https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns/cr01_cr02_v2.yaml) |
| Material | Tomas en vivo |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`tomas/`](tomas/) | Las métricas de cada toma en vivo |
| [`descartes.json`](descartes.json) | Las tomas descartadas y por qué |
| [`configuracion.json`](configuracion.json) | La configuración con que corrió |
| [`corridas.json`](corridas.json) | Cada corrida, con sus identificadores y tiempos |
| [`entorno.json`](entorno.json) | El equipo, las versiones y los commits de la última lectura. La plataforma del día de las tomas (7 de noviembre) está en [`PLAT-01.hasta-etapa-5`](../PLAT-01.hasta-etapa-5/) |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
