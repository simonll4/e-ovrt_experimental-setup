# De dónde salen los valores esperados

Muchos `prueba.yaml` citan, en `fuente`, un archivo de `docs/operacion/datos/…`: el cuaderno interno del equipo, que no se publica. Acá están
copiados los archivos que citan. La carpeta y el nombre son los mismos, así que se encuentran por el final de la ruta.

| Archivo | Qué trae | Quién lo cita |
|---|---|---|
| [`148-tracker-propio-vs-bytetrack/referencias.json`](148-tracker-propio-vs-bytetrack/referencias.json) | La medición con que se eligió el algoritmo de seguimiento, del 23 de noviembre: lo que cada prueba por sujeto tenía que repetir | ALR-02, 03, 08, 09, 10, 13 y 14; DEN-02, 04, 06 y 07; ERR-01, ERR-02 y SEG-01 |
| [`134-piloto-gt02-sensibilidad-bordes/gt02_todas_gt_corregido.json`](134-piloto-gt02-sensibilidad-bordes/gt02_todas_gt_corregido.json) | Las alertas de la etapa de desarrollo, evaluadas contra la referencia corregida en octubre, y qué pasa al mover los bordes de cada episodio | ALR-01, 03, 04, 05, 06 y 07; DEN-01, 03 y 05; GT-02 |
| [`94-piloto-clase-nueva/resultados.json`](94-piloto-clase-nueva/resultados.json) | La primera vez que se agregó una clase sin entrenar, en agosto | EXT-01 |

**No son resultados.** Son mediciones anteriores a la campaña final, con las que se comparó cada prueba. Lo que dio cada una está en
[los resultados finales](../../../results/README.md).

En el segundo archivo, `T1`, `D1`, `R1` y parecidos son corridas de la etapa de desarrollo: [GT-02](../GT-02/prueba.yaml) dice qué prueba repite a
cada una. Los nombres de clip son los de la [referencia anotada](https://github.com/Pandulc/e-ovrt_datasets/tree/main/datasets/processed/clip_bench).

La lista de huellas de los modelos que cita INT-03 está al lado de esa prueba: [`INT-03/modelos.sha256`](../INT-03/modelos.sha256).
