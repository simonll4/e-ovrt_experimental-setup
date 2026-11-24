// Qué umbrales del modelo actúan, según el adaptador cargado.
//
// El servicio de medios (`GET /api/model`, que el BFF reexpone en `/api/target`) informa
// los cuatro umbrales del esquema de configuración para CUALQUIER modelo, actúen o no:
// con YOLOE también trae caja y texto, y con Grounding DINO también la confianza. La
// consola muestra solo los que el adaptador usa, para que el perfil se lea limpio
// (decisión del 2026-11-22; que el servicio deje de informarlos queda pendiente).
//
//   - Grounding DINO: caja y texto (post-proceso de Hugging Face) y el IoU de la NMS por
//     clase que aplica el adaptador (`grounding_dino_adapter.py`).
//   - YOLOE-26: solo la confianza. Su cabeza es de extremo a extremo (uno a uno): Ultralytics
//     no corre NMS, así que el IoU que recibe no interviene; caja y texto no le llegan.
//   - mock: ninguno.
//
// Un adaptador desconocido muestra todos los que vengan con valor: es preferible mostrar de
// más que esconder uno que actúa. Los nombres siguen a `create_adapter()` del media-plane,
// que también acepta los alias `grounding_dino_hf` y `yoloe_ultralytics`.

const UMBRALES_POR_ADAPTADOR: Record<string, readonly string[]> = {
  grounding_dino: ['box', 'text', 'iou'],
  grounding_dino_hf: ['box', 'text', 'iou'],
  yoloe: ['confidence'],
  yoloe_ultralytics: ['confidence'],
  mock: [],
}

/** Los umbrales que actúan en el adaptador, en orden de lectura y sin los nulos. */
export function umbralesQueActuan(
  adapter: string | null | undefined,
  thresholds: Record<string, number | null> | null | undefined,
): Array<[string, number]> {
  const todos = Object.entries(thresholds ?? {}).filter(
    (e): e is [string, number] => e[1] != null,
  )
  const claves = UMBRALES_POR_ADAPTADOR[(adapter ?? '').trim().toLowerCase()]
  if (!claves) return todos
  const valor = new Map(todos)
  return claves.filter((k) => valor.has(k)).map((k) => [k, valor.get(k) as number])
}
