# Las plantillas de la demo con cámara

No se lanzan desde **Experimentos**: las toma la pantalla `/demo` de la consola al apretar Iniciar
(`webconsole/backend/src/eovrt_webconsole/demo/config.py`). Con ellas arma la corrida en vivo (control → distribución → medios)
y guarda las configuraciones resueltas en `defensa/sesiones/<sesión>/config/`. Cómo se opera la demo está en
[`infra/demo/README.md`](../../infra/demo/README.md).

| Archivo | Qué es |
|---|---|
| `media.template.yaml` | La cámara OAK-D a 960×540 y 5 fps, y las palabras congeladas, por referencia |
| `control.template.yaml` | La regla de la plataforma, `cr01_cr02_v2`, por escena, con el bus de alertas habilitado |
| `distribution.template.yaml` | La entrega por MQTT, con 30 s de espera entre avisos iguales de una misma cámara |
| `congelado.yaml` | Las huellas de lo que se evaluó. El chequeo previo las recalcula y, si algo cambió, la demo no arranca |
| `modos.yaml` | La lista cerrada de modos de palabras, cada uno con las huellas de lo que midió su prueba |
| `exploracion.yaml` | La lista cerrada de modelos y cadencias que usó la prueba [RT-05](../../results/gen2/RT-05/README.md). Se elige solo por la API o con `rodaje.ps1` |
| [`../demo_defensa_ensayo/`](../demo_defensa_ensayo/media.template.yaml) | La variante con la cámara de ensayo, que retransmite una grabación |

Los modos de `modos.yaml`:

| Modo | Qué cambia |
|---|---|
| `campeon` | Nada: es la configuración que se evaluó, con `person`, `helmet` y `vest`. Es el modo por defecto. El código conserva el nombre que tenía este modelo durante el desarrollo; hoy se lo llama **perfil operativo** |
| `edir` | Le pide al modelo la infracción con una frase, en vez de deducirla de lo que falta |
| `clase_nueva` | Suma `machinery` y `vehicle`, dos clases que la plataforma nunca configuró ni entrenó |
| `reflective` | Pide el chaleco como «reflective vest» en vez de «vest» |

Los marcadores `EOVRT_*` los completa la consola según el despliegue: `EOVRT_WORKSPACE`, `EOVRT_MEDIA_BUS_ENDPOINT`,
`EOVRT_ALERT_BUS_ENDPOINT`, `EOVRT_MQTT_HOST`, `EOVRT_MQTT_PORT` y `EOVRT_ENSAYO_RTSP_URL`.
