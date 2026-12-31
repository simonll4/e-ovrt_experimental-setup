# Resultados finales

<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->

**Qué se midió en el proyecto y qué dio.** El proyecto prueba si una cámara puede avisar que una persona está sin casco o sin chaleco de alta visibilidad en una obra, con modelos a los que se les escribe qué buscar en lugar de entrenarlos. Si es tu primera vez acá, empezá por la [portada del proyecto](https://github.com/simonll4/e-ovrt-vdp).

Son **55 pruebas**, cada una escrita antes de correrla, hechas entre el 29 de octubre y el 29 de noviembre de 2026 en el equipo donde se despliega la plataforma. 52 quedaron completas y a 3 [les faltó una parte](#las-pruebas-parciales).

Ir a: [las siete respuestas](#las-siete-respuestas) · [cómo leer los números](#cómo-leer-los-números) · [las 55 pruebas](#las-55-pruebas) · [de una tabla del informe a la prueba](#de-una-tabla-del-informe-a-la-prueba) · [cómo citar un resultado](#cómo-citar-un-resultado) · [qué no dicen](#qué-no-dicen-estos-resultados) · [qué cambió desde la etapa de desarrollo](#qué-cambió-desde-la-etapa-de-desarrollo) · [qué hay en cada carpeta](#qué-hay-en-cada-carpeta)

## Las siete respuestas

Se midió sobre tres materiales: [un banco de 6.477 imágenes](https://github.com/simonll4/e-ovrt-vdp/blob/main/plataforma/05-metodo-experimental.md#el-banco-de-imágenes-bench_v3); **el rodaje**, 34 clips actuados con un guion, donde una persona se saca y se pone el casco o el chaleco; y **obra real**, 13 clips de internet de la construcción de un hospital, 11 de ellos sin ninguna infracción que avisar. Además, tomas en vivo con cámara.

| Pregunta | Respuesta corta |
|---|---|
| **[¿Qué se construyó?](preguntas/que-se-construyo.md)** | Una plataforma completa, en contenedores: cámara, detector, reglas y envío del aviso. En las corridas de control en vivo no se perdió ningún evento entre los servicios, y volver a evaluar lo grabado dio las mismas alertas. |
| **[¿Qué detecta un modelo sin entrenar?](preguntas/que-detecta.md)** | Personas y cascos, bien; chalecos, a medias; cabezas descubiertas, mal: encuentra 3 de cada 10. Algo nuevo, como maquinaria, se agrega escribiendo la palabra. |
| **[¿Cómo conviene expresar la infracción?](preguntas/como-expresar.md)** | Conviene buscar por separado a la persona y al casco, y deducir lo que falta. Pedirle al modelo directamente «persona sin casco» da mucho peor. |
| **[¿Qué agrega la plataforma sobre la detección?](preguntas/que-agrega.md)** | Convierte miles de detecciones en unas pocas alertas. En el rodaje detecta 29 de 33 infracciones mirando la escena y 32 siguiendo a cada persona, sin falsas alarmas en los 4 clips donde no pasa nada. |
| **[¿Funciona en vivo?](preguntas/en-vivo.md)** | Sigue el ritmo de la cámara: en las 23 tomas del guion analizó sus 5 cuadros por segundo sin descartar ninguno, y avisa unos 6 segundos después de pedirle a la persona que se saque el casco. Avisó 14 de 17 faltas de casco y solo 2 de 6 de chaleco. |
| **[¿Qué pasa en obra real?](preguntas/obra-real.md)** | Todavía no sirve para una obra. En 14 minutos de video sin infracciones que avisar dio 26 falsas alarmas mirando la escena y 137 siguiendo a cada persona. En 126 de esas 137 el casco o el chaleco estaba, y el detector no lo vio o lo vio de a ratos. De las 2 infracciones que había en otros clips, avisó 1. |
| **[¿Cuánto se puede confiar en estas cifras?](preguntas/confianza.md)** | Las 55 pruebas se escribieron antes de correrlas. En 27 ya se sabía qué tenían que dar: 22 repiten en el equipo final un resultado conocido y 5 son controles. Las otras 28 son mediciones nuevas. Cada clip de la referencia lo anotó una sola persona, sin una segunda que la controle. |

Aparte se probó si convenía **entrenar** uno de los modelos con fotos de obra. Ninguno de los dos entrenamientos cumplió todo lo que se había exigido antes de medir, y no se adoptó: está en [`finetuning/`](../finetuning/README.md).

## Qué hay en cada carpeta

| Carpeta | Qué tiene | Estado |
|---|---|---|
| [`gen2/`](gen2/README.md) | La evidencia: una carpeta por prueba, con lo que se escribió antes, lo que dio y con qué corrió | vigente |
| [`preguntas/`](preguntas/) | Las siete respuestas, con las tablas del informe | vigente |
| [`tablas/`](tablas/README.md) | Las mismas cifras en archivos CSV, para una planilla | vigente |
| [`evidence-vista/`](evidence-vista/) | Los textos y las tablas que muestra la consola web | vigente |
| [`index.md`](index.md), [`ejes/`](ejes/00-indice.md) | El índice de la etapa de desarrollo y sus lecturas cruzadas | archivo |
| [`clip_bench/`](clip_bench/index.md), [`bench_imagenes/`](bench_imagenes/index.md), [`bench_nivel_a/`](bench_nivel_a/index.md), [`realtime/`](realtime/index.md) | Los resultados de la etapa de desarrollo: alertas en clips, imágenes, estado por persona y en vivo | archivo |
| [`evidence-runs.md`](evidence-runs.md), `evidence-runs.yaml`, `evidence-runs/` | El inventario de las corridas de la etapa de desarrollo; las corridas no se publican | archivo |

## Cómo leer los números

| Palabra | Qué quiere decir |
|---|---|
| **Episodio** | Una infracción con principio y fin en el video. Es lo que hay que avisar, una sola vez. |
| **Falsa alarma** | Una alerta que no corresponde a ninguna infracción de la referencia, o que sale antes o después de tiempo. Para ser un acierto tiene que salir entre 4 y 10 segundos después de que empieza la falta de casco, o entre 7 y 20 si es de chaleco, con medio segundo de tolerancia. Si sale durante una falta anotada demasiado corta para avisar, se cuenta aparte; con la configuración de la plataforma no pasó nunca. |
| **Por escena / por sujeto** | Las dos formas de leer lo mismo. Por escena, el sistema mira el cuadro entero y alcanza cuando hay una persona. Por sujeto, sigue a cada persona y le lleva la cuenta por separado. |
| **Precisión y recall** | Precisión: de lo que avisó, qué parte era cierto. Recall: de lo que tenía que avisar, qué parte avisó. |
| **F1** | Junta precisión y recall en un número de 0 a 1. En las alertas se suman los aciertos, las falsas alarmas y las perdidas de todos los clips que tienen alguna infracción y se calcula una sola vez; no es el promedio de los clips. No cuenta las falsas alarmas de los clips donde no pasa nada ni los avisos repetidos, que van en su propia columna. |
| **Aviso repetido** | Un aviso más por una infracción que ya se había avisado. No es una falsa alarma, pero molesta. |
| **AP50 y mAP50** | Qué tan bien encuentra el modelo un tipo de objeto en imágenes, de 0 a 1. Un acierto pide que la caja del modelo y la anotada se superpongan en la mitad o más (IoU de 0,5). El total promedia las fuentes de imágenes según cuántos objetos anotados tiene cada una. El mAP50 es el promedio de los cuatro tipos (persona, casco, chaleco y cabeza descubierta). |
| **p50 y p95** | La mitad de los casos, o 95 de cada 100, tardaron eso o menos. |
| **fps** | Cuadros por segundo. |
| **G2A** | La latencia por cuadro, desde que la plataforma lo lee hasta que el detector termina de analizarlo, con la espera en la cola incluida. No cuenta lo que el cuadro tarda en llegar desde la cámara ni la regla, que decide sobre varios segundos. |
| **CR-01 y CR-02** | Las dos condiciones que se evalúan: persona sin casco (la alerta se confirma a los 4 segundos) y persona sin chaleco de alta visibilidad (a los 7). |
| **Perfil operativo** | El modelo que la plataforma usa por defecto, Grounding DINO tiny, elegido con un criterio escrito antes de medir. Los otros tres (Grounding DINO base, YOLOE-26s y YOLOE-26x) se midieron para comparar. |
| **Repetición / medición nueva** | Repetición: ya se sabía qué tenía que dar, y la prueba comprobó que en el equipo final da lo mismo, campo por campo (la evidencia la llama «idéntica»). Medición nueva: no había una medición igual con que compararla («otra combinación»). |
| **Firme** | Una diferencia es firme cuando no depende de qué clips tocaron. Se sortean los clips miles de veces, y el intervalo del 95 % de los resultados no incluye el cero. |

## Las 55 pruebas

Cada código lleva a la página de su prueba: qué se esperaba, todos los números, cuándo se escribió y los archivos. Las letras dicen de qué trata: IMG, imágenes · EXT, clases nuevas · PER, estado de cada persona · ALR, alertas en los clips · DEN, menos cuadros por segundo · RT, en vivo · DIST, envío del aviso · ERR, causas de error · SEG, identidad de cada persona · VIS, cuadros anotados · GT, la referencia · INT, integridad de los datos · PLAT, el equipo. Debajo del código dice si es una **repetición** o una **medición nueva**. Las mismas cifras, para ordenar en una planilla, están en [`tablas/`](tablas/README.md).

### ¿Qué se construyó?

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [PLAT-01](gen2/PLAT-01/README.md)<br>*repetición* | ¿En qué equipo y con qué programas se obtuvieron los resultados? | La plataforma completa, levantada en contenedores en una notebook con una placa NVIDIA RTX 4060. Los servicios arriba, el detector listo y la configuración válida. Queda registrado con qué se obtuvo cada resultado. |
| [RT-02](gen2/RT-02/README.md)<br>*repetición* | ¿Se pierde algo cuando corre en vivo? ¿Volver a evaluar lo grabado da lo mismo? | 0 eventos perdidos, y la relectura dio las mismas alertas. Una corrida en vivo se puede volver a evaluar después con el mismo resultado. |
| [RT-10](gen2/RT-10/README.md)<br>*repetición* | ¿Pasa lo mismo cuando el sistema sigue a cada persona? | Sí: 0 eventos perdidos y las mismas 2 alertas, con las mismas identidades. Releer por sujeto una toma en vivo equivale a haberla leído así en el momento. |
| [DIST-01](gen2/DIST-01/README.md)<br>*medición nueva* | ¿Cuánto tarda en salir el aviso una vez confirmada la alerta? | En 95 de cada 100 de las 339 entregas, 22,9 milésimas de segundo o menos. Enviar el aviso no demora la alerta; la espera la pone la regla. |

### ¿Qué detecta un modelo sin entrenar?

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [IMG-01](gen2/IMG-01/README.md)<br>*repetición* | ¿Qué detecta en imágenes el modelo que la plataforma usa por defecto? | Personas (0,78) y cascos (0,74), bien; chalecos (0,55), a medias; cabezas descubiertas (0,13), mal: buscándolas así encuentra al 31 % de las personas sin casco. El promedio es 0,551. Es una razón más para deducir la falta de casco en lugar de buscar cabezas descubiertas. |
| [IMG-02](gen2/IMG-02/README.md)<br>*medición nueva* | ¿Detecta mejor el modelo más grande de la misma familia? | Algo menos en el promedio: 0,525 contra 0,551. Encuentra más cabezas descubiertas (0,40 contra 0,13) y peor los cascos (0,42 contra 0,74). La diferencia es demasiado chica para ordenarlos, y su ventaja en cabezas descubiertas sale de una sola fuente, SHEL5K, cuyas fotos están en una colección que sus autores declaran haber usado para entrenarlo. |
| [IMG-03](gen2/IMG-03/README.md)<br>*repetición* | ¿Y un modelo de otra familia, YOLOE-26x? | El promedio es 0,442. Ve personas (0,78) y cascos (0,74) como el perfil operativo, mucho peor los chalecos (0,24), y ninguna cabeza descubierta. Queda atrás por el chaleco y la cabeza descubierta. |
| [IMG-04](gen2/IMG-04/README.md)<br>*medición nueva* | ¿Detecta mejor si se le da una imagen más grande? | No: con el mismo umbral, 0,511 a 800 píxeles y 0,508 a 560. Trabajar a 560 píxeles no cuesta calidad en este banco, que exige poco en esto. Las 5.000 fotos de SHEL5K miden unos 416 píxeles y se agrandan en los dos casos. |
| [IMG-05](gen2/IMG-05/README.md)<br>*medición nueva* | ¿Qué detecta el modelo más chico, YOLOE-26s? | El promedio es 0,426, apenas debajo del YOLOE grande (0,442); mejor que él en chalecos (0,33) y tampoco ve cabezas descubiertas. Es el más bajo de los cuatro en imágenes, por poco. |
| [EXT-01](gen2/EXT-01/README.md)<br>*repetición* | ¿Se puede agregar algo nuevo que buscar sin entrenar nada? | Sí: con solo escribir la palabra encuentra maquinaria en obra (0,66). «Vehículo», en cambio, casi no sale (0,03), y nada si además se le pide maquinaria. Una clase nueva se agrega escribiéndola, pero hay que probar cada palabra; a veces se estorban entre sí. |
| [EXT-02](gen2/EXT-02/README.md)<br>*medición nueva* | ¿Funciona también en la otra familia de modelos? | Sí, con menos acierto: maquinaria 0,24 contra 0,66. Vehículo da 0,09, con y sin maquinaria en la lista. Agregar una clase sin entrenar no depende de un modelo en particular. Con YOLOE no se vio que estas dos palabras se estorben, aunque «vehículo» casi no se detecta. |

### ¿Cómo conviene expresar la infracción?

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [PER-01](gen2/PER-01/README.md)<br>*repetición* | ¿Conviene pedirle al modelo «persona sin casco», o buscar persona y casco y deducir la falta? | Para la falta de casco, deducir da más del doble en las dos fuentes: F1 0,546 contra 0,188 y 0,408 contra 0,189. Para el chaleco la diferencia es chica (0,479 contra 0,418). La plataforma busca por separado y deduce. Para el chaleco la comparación quedó abierta. |
| [PER-02](gen2/PER-02/README.md)<br>*medición nueva* | ¿Se repite con el modelo más grande de la familia? | Sí: para la falta de casco, F1 0,495 contra 0,166 en SHEL5K y 0,426 contra 0,182 en obra. Que convenga deducir la falta de casco se repite con el modelo más grande de la familia. |
| [PER-03](gen2/PER-03/README.md)<br>*repetición* | ¿Alcanza con mirar un cuadro para saber si a alguien le falta algo, en videos de obra real? | No: F1 0,031 en casco y 0,018 en chaleco. Encuentra una parte de las faltas (recall 0,47 y 0,32), pero de lo que marca casi nada lo es (precisión 0,016 y 0,009). En obra real un cuadro suelto no decide nada. Las faltas son muy pocas, y eso explica una parte de la precisión tan baja, no toda. |

### ¿Qué agrega la plataforma sobre la detección?

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [ALR-01](gen2/ALR-01/README.md)<br>*repetición* | ¿Cuántas infracciones del rodaje detecta mirando la escena entera? | 29 de 33, con 7 falsas alarmas en los clips con infracción y 0 en los 4 clips donde no pasa nada (F1 0,841). Es el resultado principal de la lectura por escena, la que se usa cuando hay una persona en cuadro. |
| [ALR-02](gen2/ALR-02/README.md)<br>*repetición* | ¿Mejora si el sistema sigue a cada persona en vez de mirar la escena? | Sí: detecta 32 de 33 y baja a 2 las falsas alarmas (F1 0,955 contra 0,841). La mejora tiene dos partes parecidas, llevar la cuenta de cada identidad por separado y no juzgar a quien se ve con poca confianza ([DEN-07](gen2/DEN-07/README.md)). |
| [ALR-03](gen2/ALR-03/README.md)<br>*medición nueva* | ¿Avisa mejor con el modelo más grande de la familia? | No: F1 0,676 por escena y 0,882 por sujeto, contra 0,841 y 0,955 del perfil operativo. Un modelo más grande no avisa mejor: por escena se le escapan 9 episodios, contra 4. |
| [ALR-04](gen2/ALR-04/README.md)<br>*repetición* | ¿Y si se le pide directamente «persona sin casco», de punta a punta? | Detecta 6 de 33, todas de casco, y da 35 falsas alarmas en los clips con infracción (precisión 0,15). Queda muy por debajo de la precisión de 0,5 que se había exigido antes de medir, y se descartó. |
| [ALR-05](gen2/ALR-05/README.md)<br>*repetición* | ¿Mejora sumar las dos formas, deducir la falta y además pedirla? | No: detecta 13 de 33 (F1 0,325), contra 29 de la forma deducida sola. La forma directa marca sin casco a personas que lo tienen puesto. Eso dispara la alerta antes de tiempo y tapa la verdadera. |
| [ALR-06](gen2/ALR-06/README.md)<br>*medición nueva* | ¿Sirve buscar cabezas descubiertas para avisar la falta de casco? | No: detecta 13 de 26 faltas de casco, con 24 falsas alarmas. Deduciendo la falta desde las mismas detecciones se detectan 19 de esas 26, con 9. Incluso con el modelo que más cabezas descubiertas encuentra en imágenes, conviene deducir la falta. |
| [ALR-11](gen2/ALR-11/README.md)<br>*medición nueva* | ¿Avisa bien en el rodaje YOLOE-26s, que en vivo salió siempre como el guion? | No: F1 0,374 por escena y 0,495 por sujeto, con 7 falsas alarmas por escena en los 4 clips donde no pasa nada. Lo que hizo bien en vivo, de cerca y con una persona, no se sostiene en los clips. |
| [ALR-13](gen2/ALR-13/README.md)<br>*medición nueva* | ¿Mejora exigir más confianza para dar por puesto el casco o el chaleco? | No: por escena, F1 0,730 exigiendo más en los dos, 0,771 solo en el casco y 0,795 solo en el chaleco, contra 0,841 de la regla oficial. Las seis lecturas quedan por debajo de la regla oficial, que no se cambió. |
| [ALR-15](gen2/ALR-15/README.md)<br>*medición nueva* | ¿Y el YOLOE grande, que en imágenes ve los cascos como el perfil operativo? | Tampoco: F1 0,356 por escena y 0,421 por sujeto, con 6 falsas alarmas por escena en los 4 clips donde no pasa nada. Queda lejos del perfil operativo y no se distingue de YOLOE-26s. Ver bien el casco en imágenes sueltas no alcanza para alertar bien en video. |

### ¿Funciona en vivo?

**Con la cámara y en vivo**

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [RT-01](gen2/RT-01/README.md)<br>*medición nueva* | ¿Cuánto demora la plataforma en sí, sin contar al modelo? | 16 milésimas de segundo por cuadro en la mitad de los casos, y 20 o menos en 95 de cada 100. Mover y registrar cada cuadro cuesta poco. Lo que tarda es el modelo. |
| [RT-03](gen2/RT-03/README.md)<br>*medición nueva*<br>*parcial* | ¿Cuánto tarda cada cuadro en vivo, desde que la cámara lo capta hasta que está analizado? | En 95 de cada 100 cuadros, 495 milésimas de segundo o menos, y se analizan 4,97 de los 5 cuadros por segundo de la cámara. A ese ritmo el análisis sigue a la cámara. En una de las tres tomas se atrasó durante unos 12 segundos, descartó 6 cuadros y se recuperó solo. |
| [RT-04](gen2/RT-04/README.md)<br>*medición nueva* | ¿El sistema en vivo hace lo que dice el guion en cada escena? | En 16 de 23 tomas. Avisó la falta de casco en 14 de las 17 donde correspondía y la de chaleco en 2 de 6; no avisó en ninguna de las 3 sin infracción. La falta de casco sale casi siempre. No salió en tres tomas: en dos la persona llevaba una gorra, que el detector toma por casco, y en otra sostenía el casco a la altura de la cintura, donde la regla por momentos lo contó como puesto. Desde la toma siguiente se pidió que colgara al costado: la falla cuenta, pero esa pose no se volvió a probar. La de chaleco es el punto débil. Al sacárselo, a veces sigue viendo uno sobre la ropa. |
| [RT-05](gen2/RT-05/README.md)<br>*medición nueva*<br>*parcial* | ¿Qué cambia en vivo con otro modelo o con una cámara más rápida? | Con la cámara a 15 cuadros por segundo, los dos Grounding DINO analizan unos 5 y los dos YOLOE, los 15. La falta de chaleco salió en 2 de 6 tomas con el perfil operativo y en todas con los otros tres. De cerca y con una persona, los otros modelos anduvieron mejor con el chaleco. Son muy pocas tomas, y en los clips del rodaje el orden es otro. |
| [RT-06](gen2/RT-06/README.md)<br>*medición nueva* | ¿Funciona igual con una cámara IP común? | Sí: 5 de 6 tomas como el guion con el video secundario de la cámara y 2 de 2 con el principal. En la que falló, con dos personas muy juntas y todo puesto, avisó dos veces sin motivo. La cadena funciona también con una cámara IP, cambiando solo la configuración. Son 8 tomas, que no alcanzan para comparar las dos cámaras. Esta entrega más cuadros de los que se analizan, y los que sobran se descartan. |
| [RT-07](gen2/RT-07/README.md)<br>*medición nueva* | ¿Reconoce un chaleco distinto, amarillo y sin bandas reflectantes? | Puesto, sí: el detector lo marcó en casi todos los cuadros y con confianza alta. Pero al sacárselo no avisó en ninguna de las 7 tomas donde correspondía. En total, 2 de 9 como el guion. Sobre la remera el detector sigue marcando un chaleco que ya no está. Qué pasa con otra ropa lo mira [RT-09](gen2/RT-09/README.md). |
| [RT-08](gen2/RT-08/README.md)<br>*medición nueva* | ¿Pasa lo mismo con la cámara IP? | Sí: 2 de 4 tomas como el guion con el video secundario y 1 de 2 con el principal. Otra vez falla la falta de chaleco (0 de 3). Con la misma remera, la falla se repite con otra cámara: no es de una sola. No separa cuánto pesan la ropa, el modelo y el encuadre. |
| [RT-09](gen2/RT-09/README.md)<br>*medición nueva*<br>*parcial* | ¿De qué depende que siga viendo un chaleco que la persona ya se sacó? | Cambió con la remera y con el modelo; también pesó la pose. Con remera negra, el perfil operativo avisó en 0 de 2 tomas y Grounding DINO base, con otra persona, en 2 de 2. Con remera blanca, el operativo avisó en 2 de 2, y pidiéndole el chaleco con otra frase, en 0 de 2. Un chaleco visto de más apaga una alerta verdadera sin que nadie lo note. La remera blanca tampoco lo resuelve del todo. El mismo día, con ella puesta, falló varias veces en [RT-04](gen2/RT-04/README.md). |

**Mirando menos cuadros, sobre los clips grabados del rodaje**

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [DEN-01](gen2/DEN-01/README.md)<br>*repetición* | ¿Cuánto se pierde mirando uno de cada 7 cuadros (unos 4 por segundo)? | Detecta 25 de 33 episodios (F1 0,746), contra 29 con todos los cuadros. A un ritmo parecido al de la cámara en vivo, la falta de casco se sigue detectando (23 de 26, contra 22 con todos los cuadros) y la de chaleco casi se pierde (2 de 7, contra 7). |
| [DEN-02](gen2/DEN-02/README.md)<br>*repetición* | ¿Y siguiendo a cada persona, a ese ritmo? | Detecta 27 de 33 (F1 0,844), mejor que por escena (0,746). Seguir a cada persona también ayuda con menos cuadros en la falta de casco (25 de 26). La de chaleco queda en 2 de 7, igual que por escena. |
| [DEN-03](gen2/DEN-03/README.md)<br>*repetición* | ¿Y con uno de cada 15 (2 por segundo)? | Detecta 23 de 33 (F1 0,719). Pierde algo más que a 4 por segundo. Es la diferencia menos segura de toda la serie ([GT-02](gen2/GT-02/README.md)). |
| [DEN-04](gen2/DEN-04/README.md)<br>*repetición* | ¿Y siguiendo a cada persona, a 2 por segundo? | Detecta 25 de 33 (F1 0,820), mejor que por escena (0,719). La ventaja se mantiene, aunque a este ritmo ya no es firme. |
| [DEN-05](gen2/DEN-05/README.md)<br>*repetición* | ¿Y con uno de cada 26 (cerca de 1 por segundo)? | Detecta 20 de 33 (F1 0,615). Con un cuadro por segundo la pérdida es grande, y es firme. |
| [DEN-06](gen2/DEN-06/README.md)<br>*repetición* | ¿Y siguiendo a cada persona, a 1 por segundo? | Detecta 21 de 33 (F1 0,700), mejor que por escena (0,615). Detecta un episodio más y da menos falsas alarmas, pero a este ritmo la ventaja no es firme. No reemplaza a mirar más cuadros. |
| [DEN-07](gen2/DEN-07/README.md)<br>*repetición* | ¿Son firmes esas diferencias, o dependen de qué clips tocaron? | Seguir a cada persona suma en los cuatro ritmos, entre +0,085 y +0,115 de F1, pero la ventaja solo es firme en 2 de 4. La ventaja va siempre en el mismo sentido, sin ser segura a todos los ritmos. Se reparte en dos partes parecidas, llevar la cuenta de cada identidad por separado y no juzgar a quien se ve con poca confianza; ninguna de las dos, sola, es firme. |

### ¿Qué pasa en obra real?

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [ALR-07](gen2/ALR-07/README.md)<br>*repetición* | ¿Qué pasa en videos de obra real, sin guion, mirando la escena? | 26 falsas alarmas en 11 clips donde no había infracciones que avisar (14 minutos), y 1 de los 2 episodios detectados. El buen resultado del rodaje no se traslada a una obra. Todos esos clips terminan en alarma. |
| [ALR-08](gen2/ALR-08/README.md)<br>*repetición* | ¿Y siguiendo a cada persona? | 137 falsas alarmas en los mismos 11 clips, y 1 de los 2 episodios. Es peor que mirar la escena, porque cada persona mal vista suma su propia alarma. Y eso sin juzgar al 43 % de las detecciones de persona, que el detector ve con poca confianza. |
| [ALR-09](gen2/ALR-09/README.md)<br>*medición nueva* | ¿Baja las falsas alarmas darle al modelo una imagen más grande? | No: por sujeto, 180 a 800 píxeles contra 179 a 560 con el mismo umbral. El problema de obra real no se arregla con más resolución de entrada. |
| [ALR-10](gen2/ALR-10/README.md)<br>*medición nueva* | ¿Baja las falsas alarmas exigirle más confianza al detector? | Siguiendo a cada persona, al contrario: 179 contra 137. Mirando la escena casi no cambia, 25 contra 26. Al exigir más se pierden cascos y chalecos que estaban puestos, y cada uno que se pierde parece una falta. |
| [ALR-12](gen2/ALR-12/README.md)<br>*medición nueva* | ¿Y con YOLOE-26s? | 23 falsas alarmas mirando la escena y 223 siguiendo a cada persona. Con otra familia de modelos el problema sigue. La cifra por sujeto no compara modelos ([por qué](preguntas/obra-real.md)). |
| [ALR-14](gen2/ALR-14/README.md)<br>*medición nueva* | ¿Y con una regla más exigente para dar por puesto el casco o el chaleco? | Empeora: por sujeto, 241 con los dos cambios, 203 solo en el casco y 175 solo en el chaleco, contra 137 de la regla oficial. Un casco o un chaleco visto con poca confianza pasa a contar como falta. En el casco, además, se achicó la zona de la cabeza, y no se midió cuánto pesa cada cambio. La regla oficial no se cambió. |
| [ALR-16](gen2/ALR-16/README.md)<br>*medición nueva* | ¿Y con YOLOE-26x? | 23 falsas alarmas mirando la escena y 253 siguiendo a cada persona. Tampoco lo resuelve un modelo más grande de la otra familia. La cifra por sujeto no compara modelos. |
| [ALR-17](gen2/ALR-17/README.md)<br>*medición nueva* | ¿Y con Grounding DINO base? | 29 falsas alarmas mirando la escena y 108 siguiendo a cada persona. Que por sujeto dé menos que el perfil operativo no quiere decir que avise mejor, porque cada modelo deja sin juzgar a otra parte de las personas que detecta. |
| [ERR-01](gen2/ERR-01/README.md)<br>*repetición* | ¿Por qué se equivoca en obra real? | En 126 de las 137 falsas alarmas el casco o el chaleco estaba puesto, y el detector no lo vio (49) o lo vio de a ratos (77). El límite es que el detector no ve, o ve de a ratos, el casco o el chaleco que la persona tiene puesto. La zona que mira la regla explica 1. Esas personas ocupan poco del cuadro (la mitad mide menos de 195 píxeles de alto, sobre 1.080), pero cuánto pesa el tamaño no se midió aparte. Y 38 son de más, sobre alguien que ya tenía una. |
| [ERR-02](gen2/ERR-02/README.md)<br>*medición nueva* | ¿Cambian las causas con una imagen más grande? | El total casi no cambia: 179 falsas alarmas a 560 píxeles y 180 a 800. Las causas sí se corren: con la imagen más grande, las de un casco o un chaleco visto de a ratos bajan de 91 a 73, las de uno que no se vio suben de 78 a 90, y las que no se pueden juzgar, de 5 a 14. La resolución de entrada no es la explicación. Lo que se había escrito antes como señal de que pesaba no ocurrió. |
| [SEG-01](gen2/SEG-01/README.md)<br>*repetición* | ¿El sistema sabe que una persona es la misma a lo largo del video? | En el rodaje, casi siempre: 1,16 identidades por persona. En obra real, 2,06, y el 43 % de las detecciones de persona queda sin identidad. En obra real la lectura por sujeto juzga solo a una parte de lo que se detecta. Por eso esa parte se dice siempre al lado de la cifra. |
| [VIS-01](gen2/VIS-01/README.md)<br>*medición nueva* | ¿Cómo se ven un acierto y un error? | Se armaron 21 cuadros anotados del rodaje y 22 de obra real, elegidos con una regla escrita antes. Los cuadros muestran personas y videos de terceros, así que no se publican. Acá queda el índice, con la huella de cada uno. |

### ¿Cuánto se puede confiar en estas cifras?

| Prueba | Qué se quiso saber | Qué dio y qué se concluye |
|---|---|---|
| [GT-01](gen2/GT-01/README.md)<br>*repetición* | ¿La referencia marca bien cuándo empieza cada infracción? | 32 de 33 inicios coinciden a menos de medio segundo con la marca que hizo el operador al recortar el clip, y 33 de 33 a menos de un segundo. Los dos registros coinciden, pero no son del todo independientes. En la revisión de octubre de 2026 una parte de los clips se eligió porque no coincidían. Antes de corregirlos, 29 inicios estaban a menos de medio segundo de la marca y 30, a menos de uno. Cada corrección salió de mirar la imagen, no de copiar la marca ([la revisión](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/revision_dirigida_2026-10/README.md)). No reemplaza a una segunda persona anotando, que no hubo. |
| [GT-02](gen2/GT-02/README.md)<br>*medición nueva* | ¿Cambiarían las conclusiones si la anotación estuviera un poco corrida? | Moviendo al azar los bordes de los episodios hasta medio segundo, 10 de las 12 comparaciones se sostienen siempre. Las otras dos, en el 98 % y el 73 % de los casos. Casi todas las comparaciones aguantan medio segundo más o menos. La excepción es que 4 cuadros por segundo sean mejores que 2. |
| [INT-01](gen2/INT-01/README.md)<br>*repetición* | ¿Las imágenes del banco son las declaradas? | Sí: las 6.477 coinciden con su huella, y el banco se vuelve a armar idéntico a partir de los archivos de sus cuatro partes. Los resultados en imágenes se obtuvieron sobre el banco publicado. |
| [INT-02](gen2/INT-02/README.md)<br>*repetición* | ¿Los videos y su referencia son los declarados? | Sí: los 47 videos y los 189 archivos de la referencia coinciden con su huella. Los resultados en video se obtuvieron sobre la referencia corregida y publicada. |
| [INT-03](gen2/INT-03/README.md)<br>*repetición* | ¿Los modelos, las palabras y las reglas son los declarados? | Sí: los 33 archivos de los modelos (los pesos y su configuración), las listas de palabras y las reglas coinciden con su huella. La campaña arrancó con los modelos, las palabras y las reglas declarados. Es una verificación del punto de partida: con qué corrió cada prueba está en su página. Después se cambió el algoritmo que sigue a las personas ([por qué](README.md#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha)). |

## Las pruebas parciales

Las otras 52 se hicieron como estaban escritas. A estas tres les faltó una parte.

| Prueba | Qué faltó | Por qué |
|---|---|---|
| [RT-03](gen2/RT-03/README.md) | La configuración de 1080p a 30 cuadros por segundo: se retiró sin correrla. | En ese equipo, a la plataforma le llegan menos de 200 megabits por segundo de la cámara, y esa configuración necesita unos 750. Se habría medido la conexión, no el sistema. El detector tampoco aprovecharía esa resolución, porque reduce cada cuadro a 560 píxeles de ancho. |
| [RT-05](gen2/RT-05/README.md) | Son 19 tomas de las 24 previstas. De las 8 combinaciones de modelo y cámara, 5 tienen las 3 tomas; Grounding DINO base a 15 cuadros por segundo y YOLOE-26x en las dos velocidades quedaron con una o dos. | Faltaba tiempo, y el equipo recortó donde daba el resultado por decidido. Es un recorte hecho mirando resultados: por eso esas tres combinaciones no se leen como un resultado propio. El cierre firmado menciona solo lo segundo; lo del tiempo consta en las notas de ese día. |
| [RT-09](gen2/RT-09/README.md) | La otra frase para el chaleco («reflective vest») con la remera negra. | La falla con la remera negra ya estaba documentada, y esa frase había dado peor con la blanca. Con la negra no se midió en vivo. |

## De una tabla del informe a la prueba

| Tabla | Qué muestra | Pruebas |
|---|---|---|
| Tabla 51 | Qué detecta cada modelo en imágenes | [EXT-01](gen2/EXT-01/README.md) [EXT-02](gen2/EXT-02/README.md) [IMG-01](gen2/IMG-01/README.md) [IMG-02](gen2/IMG-02/README.md) [IMG-03](gen2/IMG-03/README.md) [IMG-04](gen2/IMG-04/README.md) [IMG-05](gen2/IMG-05/README.md) |
| Tabla 52 | Deducir la falta o pedirla, persona por persona | [PER-01](gen2/PER-01/README.md) [PER-02](gen2/PER-02/README.md) [PER-03](gen2/PER-03/README.md) |
| Tabla 53 | Alertas por episodio en el rodaje y, en el texto que la sigue, en obra real | [ALR-01](gen2/ALR-01/README.md) [ALR-02](gen2/ALR-02/README.md) [ALR-03](gen2/ALR-03/README.md) [ALR-04](gen2/ALR-04/README.md) [ALR-05](gen2/ALR-05/README.md) [ALR-06](gen2/ALR-06/README.md) [ALR-07](gen2/ALR-07/README.md) [ALR-11](gen2/ALR-11/README.md) [ALR-15](gen2/ALR-15/README.md) |
| Tabla 54 | El camino en vivo: ritmo, demoras y entrega del aviso | [DEN-01](gen2/DEN-01/README.md) [DEN-02](gen2/DEN-02/README.md) [DEN-03](gen2/DEN-03/README.md) [DEN-04](gen2/DEN-04/README.md) [DEN-05](gen2/DEN-05/README.md) [DEN-06](gen2/DEN-06/README.md) [DEN-07](gen2/DEN-07/README.md) [DIST-01](gen2/DIST-01/README.md) [RT-01](gen2/RT-01/README.md) [RT-02](gen2/RT-02/README.md) [RT-03](gen2/RT-03/README.md) [RT-04](gen2/RT-04/README.md) [RT-05](gen2/RT-05/README.md) [RT-06](gen2/RT-06/README.md) [RT-07](gen2/RT-07/README.md) [RT-08](gen2/RT-08/README.md) [RT-09](gen2/RT-09/README.md) [RT-10](gen2/RT-10/README.md) |
| Tabla B.1 | El equipo | [PLAT-01](gen2/PLAT-01/README.md) |
| Tabla B.3 | El despliegue | [PLAT-01](gen2/PLAT-01/README.md) |
| Tabla B.6 | Los pesos de los modelos | [INT-03](gen2/INT-03/README.md) |

## Cómo citar un resultado

Con el código de la prueba y el commit en que quedó firmada la evidencia, [`07b6a23`](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/tree/07b6a23/results/gen2), del 29 de noviembre de 2026. Por ejemplo: «E-OVRT-VDP, prueba ALR-01, F1 0,841, commit 07b6a23», con el enlace a [su carpeta en ese commit](https://github.com/simonll4/e-ovrt-vdp-experimental-setup/tree/07b6a23/results/gen2/ALR-01). Ese enlace muestra siempre lo mismo, aunque el repositorio cambie. El archivo que vale es `resultado.json`; estas páginas se arman desde él.

## Qué no dicen estos resultados

- **No es un sistema listo para una obra.** En video real da demasiadas falsas alarmas ([qué pasa en obra real](preguntas/obra-real.md)).
- El rodaje son escenas actuadas, casi siempre con una sola persona. Permite medir con precisión, no prometer lo mismo en una obra.
- **Los videos no son material nuevo.** Son los mismos 47 de la etapa de desarrollo; no se guardó una parte aparte para el final. El modelo, las palabras y las reglas se fijaron antes de grabar el rodaje. El algoritmo que sigue a las personas, en cambio, se eligió sobre estos mismos videos.
- En 27 de las 55 pruebas ya se sabía qué tenían que dar. Muestran que el resultado se repite en otro equipo, no que se lo haya vuelto a descubrir.
- En vivo son pocas tomas. Se cuentan de a una; no dan porcentajes.
- Cada clip de la referencia lo anotó una sola persona, sin una segunda anotación que la controle. En octubre, antes de la campaña, ocho se corrigieron con resultados a la vista ([cuánto pesó](preguntas/confianza.md#qué-no-dicen-estos-resultados)).
- Los cuatro modelos no quedan ordenados del mejor al peor. Cada prueba mide otra cosa y ninguno gana en todas.

## El algoritmo de seguimiento se cambió con la campaña en marcha

Siguiendo a cada persona, el sistema necesita un algoritmo que reconozca a la misma persona de un cuadro al otro. El primero era propio y no tenía una justificación escrita. El 23 de noviembre, **con la campaña ya empezada y sus resultados por sujeto firmados desde el 31 de octubre**, se lo comparó con cuatro publicados, usados con los valores de sus autores, y se lo reemplazó por BoT-SORT.

La regla se escribió antes de medir a SORT, OC-SORT y BoT-SORT; el algoritmo anterior y ByteTrack ya se habían medido. Primero, no detectar menos episodios que el anterior, sumando el rodaje y la obra real. Entre los que cumplen, el mejor F1 en el rodaje. Si empatan, menos falsas alarmas en obra real. OC-SORT daba menos falsas alarmas, pero detectaba un episodio menos, y ByteTrack empató en el rodaje.

| Algoritmo | Episodios detectados, de 35 | F1 en el rodaje | Falsas alarmas en obra real | Detecciones de persona sin identidad |
|---|---|---|---|---|
| El de la primera versión | 33 | 0,899 | 323 | 0 % |
| SORT | 32 | 0,882 | 229 | 10 % |
| OC-SORT | 32 | 0,955 | 98 | 54 % |
| ByteTrack | 33 | 0,955 | 176 | 34 % |
| **BoT-SORT** | 33 | 0,955 | 137 | 43 % |

**Una variante daba menos falsas alarmas, y no era candidata.** El algoritmo de la primera versión, sin juzgar a nadie visto con menos de 0,70 de confianza, detecta los mismos 33 episodios, da el mismo F1 en el rodaje y 74 falsas alarmas en obra real. Se midió para otra cosa: separar cuánto de la mejora viene de seguir mejor a la gente y cuánto de no juzgarla. Juzga todavía menos que BoT-SORT: deja afuera el 62 % de las detecciones de persona, contra el 43 %. Y ese 0,70 lo habríamos elegido nosotros, sobre los mismos videos con los que se mide; el de BoT-SORT es el que publicaron sus autores. Con dos infracciones reales no se puede medir cuántas faltas se pierden por no juzgar.

**Mirando a quién señala cada aviso, la regla habría elegido a ByteTrack.** La cuenta de episodios compara la falta y el momento, no a la persona. Con la campaña cerrada se revisó aviso por aviso: el único acierto de BoT-SORT en obra real es de un compañero que sí tenía casco, y ByteTrack tiene además uno para quien no lo tenía. Contado así, el anterior y ByteTrack quedan en 33 y BoT-SORT en 32. Lo que se concluye es lo mismo: en el rodaje dan igual, y en obra real avisan de más los dos.

El 25 de noviembre se volvieron a leer por sujeto 22 pruebas, sobre las mismas detecciones. Lo que se lee por escena no cambió. La campaña repitió tres de estas filas ([ALR-02](gen2/ALR-02/README.md), [ALR-08](gen2/ALR-08/README.md), [SEG-01](gen2/SEG-01/README.md)); SORT y OC-SORT se midieron solo al elegir.

El cambio tuvo un costo. A quien no tiene identidad no se lo juzga, y BoT-SORT no le da una a nadie hasta que el detector lo ve con confianza alta. El anterior se la daba a todos, aunque la regla tampoco juzga a quien se ve con muy poca. Además, en obra real deja de contar uno de los dos episodios, una escena nocturna: BoT-SORT sigue a la persona sin casco y avisa, pero 1,6 segundos antes de que abra la ventana en que se espera el aviso. El anterior lo acertaba porque a esa misma persona le había cambiado la identidad, y la cuenta había vuelto a empezar. Los resultados firmados antes no se borraron: [rodaje](gen2/ALR-02.descartada-2026-11-25T192448+0000) y [obra real](gen2/ALR-08.descartada-2026-11-25T193442+0000).

## Qué cambió desde la etapa de desarrollo

Antes de la campaña final hubo una etapa de desarrollo (julio a septiembre de 2026), en otro equipo. Ahí se armó la plataforma, se eligió el modelo y se midió por primera vez, sobre los mismos videos. Sus resultados se conservan, pero algunos cambiaron. Si encontrás una de las cifras de la izquierda en otra página, la vigente es la de la derecha.

| Resultado | Etapa de desarrollo | Final | Por qué cambió |
|---|---|---|---|
| Alertas en el rodaje, por escena (F1) | 0,789 | [0,841](gen2/ALR-01/README.md) | En octubre se [revisó la referencia](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/registry/revision_dirigida_2026-10/README.md) de ocho clips y se corrigió. El detector y la regla son los mismos. |
| Alertas en el rodaje, por sujeto (F1) | 0,930 | [0,955](gen2/ALR-02/README.md) | La misma corrección la bajó a 0,899. Después, con la campaña en marcha, se [reemplazó el algoritmo que sigue a las personas](#el-algoritmo-de-seguimiento-se-cambió-con-la-campaña-en-marcha). |
| Falsas alarmas en obra real, por sujeto | 323 | [137](gen2/ALR-08/README.md) | El mismo reemplazo: BoT-SORT no juzga a una persona hasta que el detector la ve con confianza alta. Aparte, detecta un episodio menos, porque a esa persona la avisa antes de tiempo. |
| En cuántas cadencias es firme la ventaja de seguir a cada persona | 4 de 4 | [2 de 4](gen2/DEN-07/README.md) | Las dos correcciones anteriores. La ventaja sigue en las cuatro, pero es menos segura de lo que se había dicho. |
| Rodaje con Grounding DINO base, por escena (F1) | 0,704 | [0,676](gen2/ALR-03/README.md) | La referencia corregida, y una parte de los pesos de ese modelo que la biblioteca no cargaba, sin avisar. Se detectó al verificar las huellas ([INT-03](gen2/INT-03/README.md)) y se arregló antes de la campaña. |
| YOLOE en vivo | ninguna alerta confiable en 3 tomas, con YOLOE-26x | [6 de 6 tomas como el guion con YOLOE-26s](gen2/RT-05/README.md), y 3 de 3 con YOLOE-26x en una serie que quedó incompleta | Cambiaron el equipo, la configuración de la cámara y la escena, con la persona cerca. En los clips del rodaje sigue lejos del perfil operativo. |
| Cuadros por segundo en vivo | 1,2 a 4,4 | [5 de 5](gen2/RT-04/README.md) | Otro equipo y otra configuración de cámara, y una cuenta corregida: antes se dividía por toda la corrida, incluido abrir y cerrar la cámara. |
| Entrega del aviso (p95) | 64,5 ms | [22,9 ms](gen2/DIST-01/README.md) | Otro equipo y otro servidor de mensajes. |
