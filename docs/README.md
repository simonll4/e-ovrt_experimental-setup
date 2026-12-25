# Documentación

Para saber qué dio el proyecto no hace falta nada de esto: está en los [resultados finales](../results/README.md). Acá están las
guías para quien quiera correr, cambiar o revisar algo.

## Cómo funciona hoy

| Si querés… | Andá a |
|---|---|
| levantar la plataforma completa | [`infra/platform/README.md`](../infra/platform/README.md) |
| usar una cámara OAK-D desde Docker en Windows | [`infra/platform/MANUAL-OAKD-WSL.md`](../infra/platform/MANUAL-OAKD-WSL.md) |
| operar la demo con cámara | [`infra/demo/README.md`](../infra/demo/README.md) |
| usar o desarrollar la consola web | [`webconsole/README.md`](../webconsole/README.md) |
| escribir un experimento | [`experiments.md`](experiments.md) |
| escribir una lista de palabras para el modelo | [`prompt-sets.md`](prompt-sets.md) |
| entender las pruebas de la campaña final y repetirlas | [`experiments/evidencia/README.md`](../experiments/evidencia/README.md) |
| ver cómo se arma cada carpeta de resultados | [`results/gen2/README.md`](../results/gen2/README.md) |

## Decisiones

| Página | Qué decide |
|---|---|
| [`prompt-strategy.md`](prompt-strategy.md) | Cómo se eligen, se congelan y se comparan las frases que se le dan al modelo |
| [`finetuning/README.md`](../finetuning/README.md) | Por qué se probó entrenar un modelo, con qué condiciones y por qué no se adoptó |

## Archivo

Planes y diseños de trabajos terminados. Explican cómo se llegó a lo de hoy, pero **no describen cómo funciona**: varias cosas
cambiaron después.

| Carpeta | Qué tiene |
|---|---|
| [`superpowers/`](superpowers/README.md) | Diseños y planes de cada parte de la consola y de las campañas, de julio y agosto de 2026 |
| [`rediseno-consola/`](rediseno-consola/README.md) | El rediseño de la consola, de agosto y septiembre de 2026 |
| [`_archive/`](_archive/) | Los diseños anteriores a julio |
| [`revision-exhaustiva-2026-07-06.md`](revision-exhaustiva-2026-07-06.md) | Una revisión completa de los repositorios, a comienzos de julio |
