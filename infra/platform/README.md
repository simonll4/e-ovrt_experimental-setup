# Levantar la plataforma completa

**Un solo archivo de Docker Compose arranca todo: el detector, las reglas, el envío de avisos, el servidor de mensajes y la consola
web.**

> Es una parte de **[E-OVRT-VDP](https://github.com/simonll4/e-ovrt-vdp)**, una plataforma experimental que mira video de
> obra y avisa cuando una persona está sin casco o sin chaleco de alta visibilidad.

La consola, el plano de control, la distribución y el servidor de mensajes quedan siempre prendidos. El detector tiene una versión por
modelo; arrancan apagadas y se prende **una por vez**, desde la página **Plataforma** de la consola.

## Qué hace falta

- **Docker** con Compose, en Linux o en Windows con WSL2.
- **Los cinco repositorios** en la misma carpeta (abajo).
- **Unos 35 GB libres** para construir la imagen del detector, que ocupa unos 13 GB. Las otras tres son livianas.
- **Para detectar de verdad**, una GPU NVIDIA con `nvidia-container-toolkit` y los pesos de los modelos. Se probó con una RTX 4060 de
  8 GB. Sin GPU, `mp-mock`, un detector simulado, permite comprobar que los servicios se hablan; lo que detecta es inventado y sus alertas
  no significan nada. Para ver confirmarse una alerta sin GPU, sin cámara y sin Docker está
  [el ejemplo del plano de control](https://github.com/Pandulc/e-ovrt_control-plane#probarlo).

## En cuatro pasos

```bash
# 1. Los repositorios, uno al lado del otro
mkdir e-ovrt && cd e-ovrt
git clone https://github.com/simonll4/e-ovrt-vdp-media-plane.git e-ovrt_media-plane
git clone https://github.com/Pandulc/e-ovrt_control-plane.git
git clone https://github.com/simonll4/e-ovrt-vdp-alert-distribution.git e-ovrt_alert-distribution
git clone https://github.com/simonll4/e-ovrt-vdp-experimental-setup.git e-ovrt_experimental-setup
git clone https://github.com/Pandulc/e-ovrt_datasets.git

# 2. Los pesos de los modelos. Son unos 4 GB, y el entorno de Python (3.11 o 3.12) para bajarlos ocupa otros 6
#    Para mp-mock no hacen falta. Pero si después vas a usar YOLOE, bajalos antes de prender cualquier detector:
#    si falta el archivo mobileclip2_b.ts, Docker crea una carpeta con ese nombre y YOLOE no carga
cd e-ovrt_media-plane
python3 -m venv .venv && source .venv/bin/activate
pip install -c constraints.txt -e ".[gpu]"
make download-models
deactivate && cd ..

# 3. Decir dónde están los repositorios y construir las cuatro imágenes
cd e-ovrt_experimental-setup/infra/platform
cp .env.example .env                 # editar EOVRT_WORKSPACE: la ruta absoluta de la carpeta e-ovrt
mkdir -p ../../cameras ../../runs ../../defensa/figuras      # si no existen, Docker las crea con otro dueño
docker compose build

# 4. Prender lo permanente
docker compose up -d mosquitto control-plane distribution console
```

Abrir **<http://localhost:8090>**. Los resultados del proyecto se ven ahí sin prender ningún modelo. Para detectar, ir a **Plataforma** y
activar `mp-mock` o un modelo.

> **Siempre con el nombre de los servicios.** `docker compose up -d` a secas arranca los nueve detectores juntos y se queda sin memoria.

### En Windows con Docker Desktop

En `.env` va la ruta de Linux del disco compartido, por ejemplo
`EOVRT_WORKSPACE=/run/desktop/mnt/host/c/Users/<usuario>/e-ovrt`. `compose.ps1` corre Compose con esa misma ruta, para que lo que monta
la consola también se encuentre:

```powershell
cd e-ovrt_experimental-setup\infra\platform
.\compose.ps1 build
.\compose.ps1 up -d --no-build --wait mosquitto control-plane distribution console
.\compose.ps1 ps -a
```

Para usar una cámara OAK-D desde los contenedores hay una [guía aparte](MANUAL-OAKD-WSL.md).

## Qué queda andando

| Qué | Dirección desde el equipo | Dentro de la red de Docker |
|---|---|---|
| Consola web | <http://localhost:8090> | `console:8090` |
| Plano de control | <http://localhost:8081/docs> | `control-plane:8081` |
| Distribución de alertas | <http://localhost:8082/docs> | `distribution:8082` |
| Servidor de mensajes MQTT (mosquitto) | `127.0.0.1:1883` | `mosquitto:1883` |
| Detector activo | no se publica; se usa desde la consola | `mp-<modelo>:8080` |
| Canal de detecciones (medios → control) | no se publica | `tcp://mp-<modelo>:5557` |
| Canal de alertas (control → distribución) | `127.0.0.1:5558` | `tcp://control-plane:5558` |

Los detectores son `mp-mock`, `mp-gdino-tiny-560` (el perfil operativo: el que usa la plataforma por defecto), `mp-gdino-base-560`,
`mp-gdino-tiny`, `mp-gdino-base` y `mp-yoloe-26s`, `-26m`, `-26l` y `-26x`.

## Un comando que deja todo listo

Una vez construidas las imágenes, `plataforma.sh` prende lo que falte, activa el modelo y comprueba que todo responda. Con todo arriba no
toca nada.

```bash
infra/platform/plataforma.sh            # deja la plataforma lista; termina con 0 solo si todo está en verde
infra/platform/plataforma.sh estado     # solo mira e informa
infra/platform/plataforma.sh construir [servicios...] [--con-media] [--recrear]
infra/platform/plataforma.sh bajar      # detiene todo sin borrar los contenedores
```

`construir` sin nombres arma la consola, el control y la distribución. El detector se pide por su nombre y con `--con-media`, por
ejemplo `plataforma.sh construir mp-mock --con-media`. La imagen es la misma para todos los modelos.

En PowerShell es `.\infra\platform\plataforma.ps1`, con `-Modelo`, `-SinModelo`, `-SinMotorFresco`, `-Forzar`, `-ConMedia` y `-Recrear`.

Lo que no hace, a propósito: no recrea un contenedor que ya existe salvo que se le pida, no construye el detector sin `--con-media` y
espacio libre, y no reinicia el detector con una demo o un experimento en curso. En un equipo sin la cámara de la demo es normal que ese
chequeo quede en aviso.

## Comprobar que funciona

1. `curl -sf localhost:8081/healthz && curl -sf localhost:8082/healthz`: responden los dos servicios.
2. <http://localhost:8090> abre y la página **Plataforma** lista los detectores.
3. Activar `mp-mock` y lanzar, desde <http://localhost:8090/#/compose>, una corrida corta con los datos `demo_v2` (son imágenes de CHV: cómo bajarlas está en
   [`e-ovrt_datasets`](https://github.com/Pandulc/e-ovrt_datasets/blob/main/datasets/scripts/download/README.md)). Termina en `succeeded`.
4. Activar `mp-gdino-tiny-560` y repetir: ahora detecta de verdad.
5. Con una cámara, el experimento [`oakd_docker_live`](../../experiments/oakd_docker_live/) recorre la cadena hasta el aviso.
   Antes hay que poner las rutas y la IP de tu equipo ([cómo](MANUAL-OAKD-WSL.md#paso-8--preset-de-cámara-y-primera-corrida)).
   `distribution_summary.json` cuenta las entregas confirmadas.

Qué versiones y qué equipo se usaron para los resultados está en [PLAT-01](../../results/gen2/PLAT-01/README.md).

## Cómo se comunican las partes

**La misma ruta en todos lados.** La consola, el control y la distribución montan la carpeta de los repositorios en la misma ruta
absoluta que tiene en el equipo. Se pasan archivos por su ruta, así que tiene que significar lo mismo para todos. Por eso alcanza con
cambiar `EOVRT_WORKSPACE` para usar otro equipo. La consola la monta de solo lectura, salvo las carpetas donde escribe
(`experiments/`, `prompts/`, `cameras/`, `runs/` y algunas de trabajo).

**El orden al lanzar.** La consola lanza primero el control, después la distribución y al final los medios. Los canales no guardan lo
que se publicó antes de que alguien escuche. El control, además, espera a que la distribución esté conectada antes de publicar la
primera alerta.

**Los nombres de servicio.** En los archivos escritos para Docker, las direcciones usan los nombres de la segunda columna (`mosquitto`,
`control-plane`). Los experimentos viejos con `127.0.0.1` son de cuando los servicios corrían sin contenedores; se conservan como
registro.

**Cambiar de modelo** es apagar un detector y prender otro. Todos escriben sus corridas en `e-ovrt_media-plane/runs/`, así que el
historial es uno solo.

Cómo se escribe un experimento está en [`docs/experiments.md`](../../docs/experiments.md).

## El servidor de mensajes

`mosquitto` recibe los avisos por MQTT, un protocolo de mensajería, con confirmación de entrega (QoS 1). Acepta conexiones sin clave y
por eso escucha solo en `127.0.0.1`.

**Con usuario y clave.** `EOVRT_MQTT_USERNAME` y `EOVRT_MQTT_PASSWORD` van en `.env`, nunca en un archivo versionado. Las usa solo la
distribución, para entregar los avisos en otro servidor que los pida. A este no alcanza con ponérselos: su chequeo de salud y la pantalla de
la demo se conectan sin clave, y sin ese chequeo no arrancan ni la distribución ni la consola.

Sin Docker se puede usar `amqtt`, escrito en Python: `pip install amqtt` y `amqtt -c infra/platform/mosquitto/amqtt.yaml`.

## Seguridad

La consola tiene acceso al Docker del equipo, que equivale a ser administrador. Se aceptó porque es un despliegue de laboratorio, de un
solo usuario y sin exposición a internet; la consola solo consulta, prende, apaga y reinicia detectores, y rechaza cualquier nombre que no
sea uno de ellos.

**Así como viene, cualquiera que esté en la misma red puede entrar, y no se le pide clave:** el Compose abre los puertos 8090, 8081 y 8082 en
todas las conexiones de red del equipo. Conviene usarlo solo en una red de confianza. Para que respondan nada más que en este equipo, alcanza con
anteponerles `127.0.0.1:` en `docker-compose.yml`, por ejemplo `"127.0.0.1:8090:8090"`.
