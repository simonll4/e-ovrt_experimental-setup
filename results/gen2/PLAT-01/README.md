# Con qué equipo y qué programas corrió la campaña (PLAT-01)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Qué se construyó?](../../preguntas/que-se-construyo.md) › PLAT-01 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿En qué equipo y con qué programas se obtuvieron los resultados?

**Qué dio.** La plataforma completa, levantada en contenedores en una notebook con una placa NVIDIA RTX 4060. Los servicios arriba, el detector listo y la configuración válida.

**Qué se concluye.** Queda registrado con qué se obtuvo cada resultado.

## Los números

| Medida | Resultado |
|---|---|
| La consola responde | sí |
| El motor de detección está listo | sí |
| La configuración del despliegue es válida | sí |
| Los servicios están arriba | sí |
| La GPU está identificada | sí |

`plataforma.json` guarda además la huella de los seis archivos con que se arma el despliegue. La del `Dockerfile` de distribución se tomó de una copia con fin de línea de Windows: convertido a ese formato, el del repositorio da la misma.

![La consola con los servicios de la plataforma arriba.](capturas/figura-01-plataforma.png)

*La consola con los servicios de la plataforma arriba.*

## Cómo se hizo

|  |  |
|---|---|
| Con qué | El despliegue de [`infra/platform/`](../../../infra/platform/README.md). `plataforma.json` guarda la huella de cada imagen y `logs/` el registro del armado. |
| Qué se esperaba | Que la consola respondiera, el detector quedara listo y todo coincidiera con lo que declara el repositorio. |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) |
| Cuándo corrió | 29 de noviembre de 2026, 22:41 UTC |
| Frente a la medición anterior | **Idéntica.** Los archivos con que se arma el despliegue son los que declara el repositorio: todas las huellas coinciden. No compara resultados. |
| Estado | completa |
| En el informe | Tabla B.1 · Tabla B.3 · §17.6.4 |
| Volver a correrla | Levantando la plataforma: [los pasos](../../../infra/platform/README.md) |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`plataforma.json`](plataforma.json) | Las imágenes de contenedor y sus huellas |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`logs/`](logs/) | Según la prueba, un ejemplo de la configuración enviada a los servicios, la salida del programa o las dos cosas |
| [`PLAT-01.F7-jornada-1/`](../PLAT-01.F7-jornada-1/) | Un registro anterior de la plataforma |
| [`PLAT-01.cierre-11-18/`](../PLAT-01.cierre-11-18/) | Un registro anterior de la plataforma |
| [`PLAT-01.cierre-F6/`](../PLAT-01.cierre-F6/) | Un registro anterior de la plataforma |
| [`PLAT-01.enmienda-11-25/`](../PLAT-01.enmienda-11-25/) | Un registro anterior de la plataforma |
| [`PLAT-01.etapa-6/`](../PLAT-01.etapa-6/) | Un registro anterior de la plataforma |
| [`PLAT-01.hasta-F6/`](../PLAT-01.hasta-F6/) | Un registro anterior de la plataforma |
| [`PLAT-01.hasta-etapa-5/`](../PLAT-01.hasta-etapa-5/) | Un registro anterior de la plataforma |
