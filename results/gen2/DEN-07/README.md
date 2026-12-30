# Qué tan firmes son esas diferencias (DEN-07)

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

[Resultados finales](../../README.md) › [¿Funciona en vivo?](../../preguntas/en-vivo.md) › DEN-07 · [cómo leer los números](../../README.md#cómo-leer-los-números)

**Se quiso saber.** ¿Son firmes esas diferencias, o dependen de qué clips tocaron?

**Qué dio.** Seguir a cada persona suma en los cuatro ritmos, entre +0,085 y +0,115 de F1, pero la ventaja solo es firme en 2 de 4.

**Qué se concluye.** La ventaja va siempre en el mismo sentido, sin ser segura a todos los ritmos. Se reparte en dos partes parecidas, llevar la cuenta de cada identidad por separado y no juzgar a quien se ve con poca confianza; ninguna de las dos, sola, es firme.

## Los números

| Diferencia de F1 (intervalo del 95 %) | Todos los cuadros (30 por segundo) | Uno de cada 7 (4) | Uno de cada 15 (2) | Uno de cada 26 (1) |
|---|---|---|---|---|
| Seguir a cada persona contra mirar la escena | +0,115 (de 0,011 a 0,233) **firme** | +0,097 (de 0,008 a 0,201) **firme** | +0,101 (de -0,024 a 0,222) | +0,085 (de -0,016 a 0,190) |
| Primera parte: llevar la cuenta de cada identidad por separado | +0,073 (de 0,000 a 0,160) | +0,044 (de 0,000 a 0,104) | +0,058 (de -0,056 a 0,165) | +0,065 (de -0,035 a 0,174) |
| Segunda parte: no juzgar a quien se ve con poca confianza | +0,042 (de -0,058 a 0,149) | +0,054 (de -0,049 a 0,165) | +0,043 (de 0,000 a 0,119) | +0,020 (de 0,000 a 0,043) |
| BoT-SORT contra el algoritmo de la primera versión | +0,057 (de 0,000 a 0,128) | +0,013 (de 0,000 a 0,040) | +0,007 (de -0,086 a 0,080) | +0,023 (de -0,060 a 0,111) |

| Lo que se pierde al mirar menos cuadros | Uno de cada 7 (4) | Uno de cada 15 (2) | Uno de cada 26 (1) |
|---|---|---|---|
| Mirando la escena | -0,094 (de -0,204 a 0,018) | -0,122 (de -0,242 a 0,000) | -0,225 (de -0,393 a -0,049) **firme** |
| Siguiendo a cada persona | -0,111 (de -0,209 a -0,031) **firme** | -0,136 (de -0,243 a -0,050) **firme** | -0,255 (de -0,400 a -0,130) **firme** |

«Firme» quiere decir que el intervalo del 95 % no incluye el cero. «Sin juzgar a quien se ve con poca confianza» es la lectura por escena que ignora a las personas detectadas con menos de 0,70, para separar los dos efectos. El sorteo es de clips, que son tomas repetidas de 13 escenas del guion. En una cuenta posterior que sorteó escenas enteras, la ventaja de seguir a cada persona quedó firme en un ritmo de los cuatro, el de unos 4 cuadros por segundo; corrigiendo por las 22 comparaciones que se miraron, en ninguno. Va siempre para el mismo lado, pero no es un efecto establecido.

![El F1 según cuántos cuadros por segundo se miran, por escena y por sujeto.](capturas/figura-08-f1-segun-cuadros-por-segundo.png)

*El F1 según cuántos cuadros por segundo se miran, por escena y por sujeto.*

## Cómo se hizo

|  |  |
|---|---|
| Con qué | Los 30 clips del rodaje con episodios, sorteados 10.000 veces, siempre los mismos para las dos lecturas que se comparan. |
| Qué se esperaba | Los mismos valores que en la medición con que se eligió BoT-SORT. |
| Lee las corridas de | [ALR-01](../../gen2/ALR-01/README.md) [ALR-02](../../gen2/ALR-02/README.md) [DEN-01](../../gen2/DEN-01/README.md) [DEN-02](../../gen2/DEN-02/README.md) [DEN-03](../../gen2/DEN-03/README.md) [DEN-04](../../gen2/DEN-04/README.md) [DEN-05](../../gen2/DEN-05/README.md) [DEN-06](../../gen2/DEN-06/README.md) |
| Cuándo se escribió | 27 de octubre de 2026, 02:21 UTC ([commit e5dc258](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/e5dc258)) · [cómo decía entonces](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/blob/e5dc258/experiments/evidencia/DEN-07/prueba.yaml). Última enmienda, 24 de noviembre de 2026, 03:36 UTC ([commit 77d155a](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/commit/77d155a)) |
| Cuándo corrió | 25 de noviembre de 2026, 20:18 UTC |
| Frente a la medición anterior | **Idéntica.** Repitió, campo por campo, los valores que la prueba tenía anotados de antes. Quiere decir que el cálculo se reproduce, no que la cifra sea igual a la que se publicó en la etapa de desarrollo. |
| Estado | completa |
| En el informe | Tabla 54 (fila «Identidad») · §17.5.5 |
| Volver a correrla | Con los archivos publicados: sale de la carpeta `evals/` de las pruebas que lee |

## Los archivos

| Archivo | Qué tiene |
|---|---|
| [`prueba.yaml`](prueba.yaml) | Lo que se escribió antes de correr, completo ([cómo leerlo](../../../experiments/evidencia/README.md#cómo-leer-un-pruebayaml)) |
| [`resultado.json`](resultado.json) | Todas las métricas y el cierre firmado |
| [`evals/`](evals/) | Las evaluaciones, clip por clip o fuente por fuente |
| [`entorno.json`](entorno.json) | El equipo, las versiones y el commit de cada repositorio |
| [`comandos.txt`](comandos.txt) | Los comandos ejecutados, con su hora |
| [`DEN-07.descartada-2026-11-25T201822+0000/`](../DEN-07.descartada-2026-11-25T201822+0000/) | Una versión anterior de esta prueba, guardada al volver a correrla. No es la vigente |
