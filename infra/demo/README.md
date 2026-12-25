# La demo en vivo: cómo se prepara y cómo se opera

La pantalla `/demo` de la consola muestra la cadena completa funcionando con una cámara: la detección, la regla, la entrega de
la alerta y el mensaje que llega. Corre siempre con la configuración que se evaluó, y antes de empezar comprueba sus huellas.
Durante la corrida se ven solo dos tarjetas, Casco y Chaleco. El video con las detecciones, los cuadros clave y la línea de
tiempo se arman **al terminar**, en el Resultado.

Esta guía es para operar la demo en el equipo del proyecto: un HP Victus con Windows, Docker Desktop y WSL. Antes hay que tener
[la plataforma levantada](../platform/README.md). Para verla **sin cámara**, alcanza con
[la cámara de ensayo](#2-la-cadena-sin-cámara-g1).

Los controles que la demo tiene que pasar se llaman **G1** (la cadena sin cámara), **G3** (cinco ensayos seguidos con la cámara)
y **G4** (un ensayo general en la sala). G2 fue el desarrollo de la pantalla.

## La pantalla

**Dos modos.** Por defecto, `/demo` vive **dentro de la consola** (barra lateral, migas y botones Iniciar · Finalizar ·
Evidencia · Proyectar), para preparar, ensayar y revisar sin salir de ella. Con **`P`** (o el botón Proyectar) pasa a la
**proyección**: `http://localhost:8090/#/demo?proyectar=1`, oscura, con letra grande, sin el armazón y sin consultas globales. Es
lo que se proyecta, con el navegador en F11. `P` vuelve a la consola. Al ir y volver del Resultado se conservan el modo y la
variante.

**Cámara de la demo.** Antes de iniciar, la tarjeta **Cámara** deja:

- **Ver el estado de cada cámara, siempre.** Se actualiza sola cada 5 s mientras la pantalla está en Listo: *Activa*, *Sin
  respuesta*, *Con problemas* o *Sin comprobar*. Una cámara IP se sondea por el puerto, que es liviano. La OAK-D **no se sondea
  sola**, porque abrirla ocupa su única conexión: su estado es el de la última comprobación explícita, con su antigüedad (vale
  15 min).
- **Elegir** entre las cámaras guardadas en `cameras/` (OAK-D y RTSP). Se recuerda en el navegador y la proyección usa la misma.
  Con la OAK-D manda la plantilla (960×540 a 5 fps, lo medido) y de lo guardado solo se toma la dirección; una RTSP usa lo que
  dice su archivo.
- **Comprobar** que se ve, con la causa y cómo arreglarlo. RTSP: puerto más `ffprobe` (resolución y cuadros por segundo). OAK-D:
  la prueba de `oakd_probe.py` en un proceso aparte dentro del motor activo; con una sesión o un experimento en curso no se abre,
  porque admite una sola conexión. Si falla, ofrece acciones (volver a comprobar, o reiniciar el motor cuando la causa es una
  cámara ocupada) y los pasos físicos del inyector PoE.
- **Ver la cámara**: vista previa en vivo para encuadrar, sin modelo (imagen directa). Al iniciar se corta sola, y **durante la
  corrida la consola no recibe video, solo telemetría** (medido: unos 7 KiB/s de JSON, 0 imágenes, 0 WebSockets). Los cuadros se
  guardan en el motor y el video con las detecciones se arma al terminar. Cortar la vista de la OAK-D reinicia el motor, que
  después de usar esa cámara queda «usado».
- Las credenciales de una cámara RTSP no viajan al navegador ni se guardan: al cerrar la sesión se tachan en `config/`.

**Teclas** (en proyección, todo por teclado): `I` iniciar · `F` `F` finalizar (dos veces en menos de 2 s) · `E` / `Esc` capa de
evidencia · `R` respaldo nivel 1 · `L` (en el Resultado) volver a Listo, solo con el motor fresco · `P` proyectar / volver a la
consola.

**Scripts:** `demo.ps1` (PowerShell, el camino principal en el equipo de la demo) y `demo.sh` (los mismos comandos desde WSL; el
chequeo que mira WSL —ruta a la cámara sin `via`, ARP, memoria de la VM— solo se ve desde ahí). El equipo de la demo no tiene los
servicios instalados fuera de Docker: `native-up` y `native-down` solo lo dicen.

Para dejar **toda la plataforma** lista (núcleo, modelo activo, motor fresco y los dos chequeos previos) hay un solo comando,
`infra/platform/plataforma.sh` (`plataforma.ps1` en PowerShell): ver
[«Un comando que deja todo listo»](../platform/README.md#un-comando-que-deja-todo-listo). `demo.ps1 up` hace la parte de la demo.

---

## 1. Preparación (una vez, después de un `git pull`), nunca el día de la demo

Si cambiaron la consola o el plano de control, hay que reconstruir sus imágenes y recrear los contenedores:

```powershell
cd <workspace>\e-ovrt_experimental-setup
.\infra\platform\compose.ps1 build console control-plane
.\infra\platform\compose.ps1 up -d --no-build console control-plane
```

Ese `up -d` **recrea** los dos contenedores. En el equipo de la demo, recrear la consola tiró una vez el adaptador de red de WSL:
si después **ningún** puerto responde, Inicio → Reiniciar Windows
([diagnóstico](../platform/MANUAL-OAKD-WSL.md#diagnóstico)). Por eso se hace en la preparación.

Después:

```powershell
.\infra\demo\demo.ps1 up       # núcleo + mp-gdino-tiny-560 + motor fresco (no recrea nada)
.\infra\demo\demo.ps1 check    # chequeo del host -> defensa\sesiones\preflight_host.json
```

y abrir `http://localhost:8090/#/demo` (F11). Con todo en verde, la tecla `I` funciona.

## 2. La cadena sin cámara (G1)

```powershell
.\infra\demo\demo.ps1 smoke
```

Levanta `mediamtx` y un `ffmpeg` que retransmite el clip `a_p1_c04.mp4` (una persona se queda sin casco: la alerta sale a los
~7 s) como `rtsp://mediamtx:8554/ensayo`; corre una sesión con la variante de ensayo; espera un CR-01 confirmado **y** su mensaje
en el testigo MQTT; la finaliza; revisa que el Resultado tenga video y apaga la cámara. Termina en `SMOKE G1 EN VERDE` o
`EN ROJO`.

Para verlo en pantalla: `demo.ps1 camara-ensayo on` y `http://localhost:8090/#/demo?variante=ensayo` (la pantalla anuncia «la
entrada es una grabación; todo lo demás corre en vivo»).

Hace falta el clip en `e-ovrt_datasets/datasets/raw/clip_bench/clips/`. Los videos no están en git. Con otro video propio, ver el
[plan B de cámara](#4-el-ensayo-general-en-la-sala-g4).

## 3. Los ensayos con la OAK-D (G3)

Escenario: pared o fondo liso, una sola persona en cuadro, cámara a 960×540 a 5 fps (ya en la plantilla), cable directo al equipo.
Guion: entrar con casco y chaleco → sacarse el casco (CR-01 confirma unos 4 s después de que la cabeza queda descubierta) →
ponérselo (se resuelve a los 2 s) → sacarse el chaleco (la regla de CR-02 pide 7 s sin verlo) → ponérselo → `F` `F`. Contado desde
la orden de sacárselo, en la campaña el aviso del casco tardó 6,2 s de mediana. El del chaleco tardó 13,2 s y salió en 2 de 6 tomas
([RT-04](../../results/gen2/RT-04/README.md)).

**La remera se elige al ensayar.** Con algunas, el detector ve un chaleco que no está y la alerta del chaleco no sale; pasó con
una negra lisa ([RT-09](../../results/gen2/RT-09/README.md)).

**Un ensayo se aprueba** si CR-01 confirma dentro de los 6 s desde que se saca el casco (en las tomas dirigidas por voz se cuenta
desde el tono, así que hay que sacárselo apenas suena), el testigo recibe el mensaje, la alerta se resuelve al ponerse el casco, `bus_dropped_events = 0` (lo muestra el indicador de cámara si no es cero), nada se cae y el Resultado
está listo menos de 60 s después de `F` `F`. Tienen que ser **5 seguidos**. CR-02 queda en vivo solo si pasa 4 de 5.

Después de cada `F` `F` la consola reinicia sola el motor, porque con la OAK-D conviene una sola corrida por vida del proceso; `L`
vuelve a Listo cuando quedó fresco (~20–30 s).

**También se puede ensayar con las tomas dirigidas por voz** de la campaña final. Con la cámara ya ubicada, primero se calibra el
encuadre: `infra\platform\rodaje.ps1 -Calibrar -Altura <m> -Cerca <m> -Lejos <m>` y después
`infra\platform\evidencia.ps1 calibrar`. Con la calibración aprobada,
`infra\platform\rodaje.ps1 -Escena DEMO -Chaleco julio -Remera '<la que se usa>' -Proposito ensayo` corre este mismo guion por
`/demo`, lo dice por voz con la hora real de cada acción y cierra con el equivalente de `F` `F`. Con `-Proposito ensayo` la sesión
no entra a ninguna prueba: el criterio de arriba se revisa a mano en el Resultado. RT-04 ya está firmada y no hay que volver a
correrla. Las demás escenas (P1…P9) también corren por `/demo`, con los mismos parámetros.

## 4. El ensayo general en la sala (G4)

- Al terminar, marcar esa sesión como **respaldo nivel 1** (tecla `R`):
  `.\infra\demo\demo.ps1 respaldo demo_AAAAMMDDTHHMMSSZ` (el id está en la dirección del Resultado).
- **Respaldo nivel 2:** grabación de pantalla del ensayo general, un mp4 en `C:`, en una pestaña abierta de antemano (no depende
  de WSL ni de Docker).
- **Plan B de cámara:** una grabación propia, retransmitida por la cámara de ensayo:
  `$env:EOVRT_ENSAYO_DIR=<carpeta>; $env:EOVRT_ENSAYO_CLIP=<archivo.mp4>` y `demo.ps1 camara-ensayo on`,
  `/demo?variante=ensayo`.

## 5. El día

| Cuándo | Qué |
|---|---|
| T−60 | Inicio → **Reiniciar** (no Apagar). Trípode, cinta, PoE, cargador. `demo.ps1 up`, `demo.ps1 check` (y `demo.sh check` desde WSL para la ruta y el ARP de la cámara). La red de la sede no puede usar `172.20.x.x` |
| T−30 | Corrida de verificación completa: un ciclo de CR-01, `F` `F`, revisar el Resultado. El motor se reinicia solo |
| T−10 | `/demo` en Listo y todo en verde, **en proyección (`P`)**, F11, notificaciones y suspensión desactivadas, la pestaña del nivel 2 abierta |
| T0 | Se proyecta. Dos intentos fallidos → respaldo, sin depurar en público |

Si una corrida queda colgada: `demo.ps1 reset` (reinicia control y distribución sin recrearlos, y el motor). **Nunca**
`docker compose up -d` el día de la demo.

---

## Decisiones de implementación

- **Lectura por escena** (`cr01_cr02_v2`): hay una sola persona en cuadro.
- **Sin límite práctico de tiempo**: la sesión pasa un tope de 6 h al ejecutor (no infinito: el mismo valor viaja al cliente HTTP
  de la distribución). Cada espera del cierre en cascada tiene 30 s y el cierre entero 120 s; si se vencen, la sesión queda
  `failed` y el Resultado se arma igual.
- **Cierre por quien opera** (`RunHooks.ended_by = "operator"`): el `stopped` del plano de medios es el fin normal; el experimento
  queda `succeeded` con `ended_by: operator`. El «Detener» de la consola no cambia.
- **La distribución no lleva `idle_timeout_ms`**: cierra con el `run_finished` que el plano de control republica en el bus de
  alertas (`zmq_source.py`). Un tope por inactividad cortaba la distribución en medio de una demo larga sin alertas.
- **`bus.wait_for_subscriber_ms: 10000`** en las dos plantillas de medios: el bus espera al suscriptor antes de emitir.
- **Lo amarillo no frena la tecla `I`**; solo lo rojo. Un chequeo del host de más de 15 min es lo normal en plena presentación (la
  demo puede llegar 30 min después de T−10).
- **Motor fresco** = lo reinició esta consola y el plano de medios no tiene corridas nuevas desde entonces. Sin reinicio registrado
  (por ejemplo, si se reinició la consola) cuenta como rojo: `demo.ps1 restart-motor` lo resuelve. El reinicio usa
  `docker compose restart`, que no recrea.
- **Las cifras en pantalla** se leen en el momento de `results/gen2/<ID>/resultado.json` (ALR-01 `f1`, ALR-07 y ALR-08
  `falsas_alarmas`, RT-03); si no existen, dice «cifra pendiente». No hay ningún número escrito en la pantalla.
- **No se toca lo medido**: `comparar_corridas_control.py` compara dos corridas del plano de control. Prueba hecha el 2026-10-26 con
  el clip `a_p1_c04` (por escena y por sujeto): los campos que difieren antes y después del cambio son exactamente los 27 que
  difieren entre dos corridas del mismo código (id de corrida y relojes); todo lo demás, idéntico.

## Archivos de una sesión (`defensa/sesiones/<id>/`, fuera de git: tiene caras)

`session.json` (ids, horarios, stack, huellas de lo congelado, `ended_by`) · `config/` (lo que se mandó a cada servicio) ·
`preflight.json` · `state_log.jsonl` (cada estado mostrado, para que la pantalla se pueda reproducir) · `witness.jsonl` (el testigo
MQTT) · `resultado/` (`video.mp4`, `cuadros/`, `linea_de_tiempo.json`, `resumen.json`, `log/`). **Nunca a una carpeta compartida.**
