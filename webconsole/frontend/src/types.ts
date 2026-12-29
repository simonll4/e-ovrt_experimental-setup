export interface TargetStatus {
  service_url: string
  healthy: boolean
  ready: boolean
  model: ModelInfo | null
}
export interface PlaneStatus {
  service_url: string
  healthy: boolean
  ready: boolean
  model?: ModelInfo | null
}
export interface PreflightStatus {
  ready: boolean
  blockers: string[]
  media: PlaneStatus
  control: PlaneStatus
  distribution?: PlaneStatus
}
export interface ModelInfo {
  ref: string
  name: string | null
  adapter: string | null
  device: string | null
  thresholds: Record<string, number | null>
  runtime: Record<string, unknown>
}
export interface PromptClass {
  id: string
  role: string | null
  strategy?: string | null
  condition_id?: string | null
  enabled_by_default: boolean
  phrasings: Record<string, string[]>
}
export interface PromptSet {
  id: string
  description: string | null
  language: string | null
  frozen: boolean
  classes: PromptClass[]
  status?: string
  track?: string | null
}
export interface PromptClassSpec {
  id: string
  canonical?: string | null
  role?: string | null
  strategy?: string | null
  condition_id?: string | null
  enabled_by_default?: boolean
  phrasings: Record<string, string[]>
}
export interface PromptSetSummary {
  id: string
  description?: string | null
  status: string
  track?: string | null
  derives_from?: string | null
  n_classes: number
  n_phrases: number
}
export interface PromptSetDetail {
  id: string
  description?: string | null
  language?: string | null
  status?: string
  track?: string | null
  derives_from?: string | null
  changes?: string | null
  frozen_sha256?: string | null
  classes: PromptClassSpec[]
  /** Diff calculado contra el conjunto del que deriva. null si no deriva de
   *  ninguno, o si el padre ya no está en el repositorio. */
  diff?: PromptSetDiff | null
}
/** GET /api/experiments/manifests/{slug}/derive-defaults: 1:1 con las claves de
 *  `overrides`. Sin `url` de cámara a propósito (credenciales en claro). */
export interface DeriveDefaults {
  warmup_frames: number | null
  fps: number | null
  camera_id: string | null
  prompt_set_id: string | null
  stride: number | null
  max_units: number | null
  pattern_set_file: string | null
  pattern_active_ids: string[] | null
}
export interface Experiment {
  id: string
  group: string
  manifest: Record<string, unknown>
}
export interface IngestPlugin {
  id: string
  kind: string
  available: boolean
  description: string
  enabled: boolean
  /** Por qué no se puede elegir, o null si sí se puede. Distingue "la consola no
   *  lo ofrece" de "falta un SDK en el motor de detección". */
  disabled_reason?: string | null
}
export interface DatasetEntry {
  id: string
  description: string | null
  path: string
  available: boolean
}
export interface Composition {
  // `source_type` preserva el `source.type` original del manifiesto (varios tipos
  // de video mapean al plugin video_file); se manda al guardar para que el
  // round-trip no colapse el string. No se usa al lanzar (el servicio ignora).
  ingest: { plugin: string; config: Record<string, unknown>; source_type?: string | null }
  prompts: { set_id: string; active_ids: string[] | null }
  run: {
    stride?: number | null
    max_units?: number | null
    save_annotated_video?: boolean
    save_previews?: boolean
    name?: string | null
  }
  manifest_model_ref?: string | null
  confirm_target_model?: boolean
}
export interface FieldError {
  field: string
  message: string
}
export type EvidenceView = 'evidencia' | 'archivadas' | 'todas'
/** El rol MÁS FUERTE que cumple una corrida (o una ejecución) entre los
 *  resultados que cita — precedencia de `EvidenceRegistry.CLASES` en el
 *  backend. `sin_clasificar` cubre dos casos distintos: un rol del registro
 *  sin clase declarada, y una corrida que no cita ningún resultado. */
export type Clase = 'resultado' | 'instrumento' | 'ensayo' | 'plataforma' | 'sin_clasificar'
export interface EvidenceInfo {
  is_evidence: boolean
  result_ids: string[]
  collections: string[]
  clase: Clase
  reason?: string
  n_executions?: number
  executions?: string[]
}
/** Un slug del desglose de `X-Platform-Test-Slugs` (Task 8): cuántas
 *  ejecuciones sin manifiesto escribió ese slug del orquestador. */
export interface PlatformTestSlug {
  slug: string
  n: number
}
export interface EvidenceListingMeta {
  available?: boolean
  /** `X-Clasificacion-Available`: si cargó `clasificacion.yaml`, la config
   *  MUTABLE de la taxonomía. Distinta de `available` a propósito — cuando
   *  falta, el registro carga bien y TODO cae a «Fuera del registro» en
   *  silencio, que es la falla peor porque no se nota. `undefined` (cabecera
   *  ausente, p. ej. la fixture del contrato congelado) no afirma nada. */
  clasificacionAvailable?: boolean
  /** `X-Clasificacion-Roles` ("N/M"): roles del registro SIN clase sobre el
   *  total de roles del registro. Un booleano no distingue "no hay
   *  clasificación" de "hay una y es parcial": con 1 de 21 roles declarados
   *  `clasificacionAvailable` dice `true` y 1.435 corridas se muestran «Fuera
   *  del registro» sin que nada lo diga. Opcional como todas: la fixture del
   *  contrato congelado no manda ninguna cabecera. */
  rolesSinClasificar?: number
  rolesDelRegistro?: number
  archived?: number
  archivedExecutions?: number
  /** `X-Platform-Test-Count` / `X-Platform-Test-Slugs` (Task 8): ejecuciones
   *  sin manifiesto que la suite de tests escribe en `runs/` — la máquina
   *  probándose, no experimentos del catálogo. Ausentes en la fixture del
   *  contrato congelado, así que SIEMPRE opcionales: la pantalla tiene que
   *  renderizar bien sin ellas. */
  platformTestCount?: number
  platformTestSlugs?: PlatformTestSlug[]
  /** `X-Total-Executions-Count` (Task 8, ronda de arreglo 1): TODO lo que hay
   *  en disco (evidencia + archivadas) — el denominador correcto de "qué
   *  proporción es la máquina probándose". `archivedExecutions` por sí solo
   *  es casi tautológico (lo archivado es casi todo smoke por definición). */
  totalExecutions?: number
}
/** Una fila de `GET /api/runs/grupos` (Task 7): las corridas de un resultado,
 *  colapsadas. `result_id: null` es el ÚNICO grupo de las corridas que no
 *  citan ningún resultado ("Fuera del registro de evidencia").
 *
 *  `cifra`/`cifra_origen`/`fuente`/`paso` son del paso del recorrido que cita
 *  el resultado — mismo patrón que `EvidenceStep` (Entrada.tsx/Paso.tsx). Un
 *  grupo que no sostiene ningún paso del argumento (instrumento, ensayo,
 *  plataforma, sin_clasificar, o un resultado que sólo está en el respaldo)
 *  los trae en `null`: se DECLARA sin cifra, nunca se dibuja un cero. */
export interface RunGroup {
  result_id: string | null
  titulo: string | null
  /** Fallback de nombre para un grupo sin `titulo` redactado, derivado por la
   *  ÚNICA `etiqueta()` del proyecto (`evidence_archive.py`). `null` en el
   *  grupo de las corridas fuera del registro, que no tiene `result_id` del
   *  que derivar nada. */
  etiqueta: string | null
  cifra: string | null
  cifra_label: string | null
  cifra_origen: 'leida' | 'citada' | null
  fuente: string | null
  paso: number | null
  /** 1 = un resultado del archivo congelado, 2 = una prueba de la generación 2 (su
   *  cifra está en `/resultados/<id>`), null = corridas sin resultado citado. */
  generacion?: 1 | 2 | null
  clase: Clase
  n_runs: number
  last_run_at: string | null
}
export interface RunRow {
  evidence?: EvidenceInfo
  run_id: string
  /** Instante de creación, siempre presente: el backend lo reconstruye del
   *  `run_id` cuando la corrida no llegó a persistir `started_at`. */
  created_at?: string | null
  name?: string | null
  status: string
  model?: string | null
  source_type?: string | null
  prompt_set_id?: string | null
  fps_effective?: number | null
  total_detections?: number | null
  duration_seconds?: number | null
  started_at?: string | null
  bench_split?: string | null
  evaluated?: boolean
  live?: boolean
  topology?: string | null
}
/**
 * Resumen que persiste el motor de detección al terminar una corrida
 * (`media.summary.v2`).
 *
 * Estuvo tipado como `Record<string, unknown>` y eso obligaba a redeclarar un
 * par de ayudantes `num()`/`str()` en cada archivo que lo leía, solo para sacarle
 * un número o una cadena a un campo que el backend siempre manda con el mismo
 * tipo. Peor: un error de tipeo en el nombre de un campo no lo detectaba nadie y
 * se veía como un `—` en pantalla.
 *
 * Todo es opcional a propósito: mientras la corrida está en curso el resumen
 * viene incompleto, y las métricas que dependen de haber terminado no existen
 * todavía.
 */
export type RunSummary = {
  schema_version?: string
  run_id?: string
  name?: string
  status?: string
  model_name?: string
  device?: string
  prompt_set_id?: string
  source_type?: string
  started_at?: string
  units_processed?: number
  units_dropped?: number
  total_detections?: number
  detections_by_label?: Record<string, number>
  fps_effective?: number
  duration_seconds?: number
  p50_latency_ms?: number
  p95_latency_ms?: number
  gpu_memory_peak_mb?: number
  run_descriptor?: { topology?: string } & Record<string, unknown>
}

export interface RunDetail {
  run_id: string
  name?: string | null
  status: string
  started_at?: string
  model?: string
  summary?: RunSummary
  bench_split?: string | null
  evaluated?: boolean
  live?: boolean
}
export interface DetectionsPage {
  page: number
  page_size: number
  total: number
  items: Array<Record<string, unknown>>
}
export type StreamEvent =
  | { type: 'metric'; unit_id: string; fps: number; latency_total_ms: number;
      detections_count: number; gpu_memory_mb: number }
  | { type: 'detection'; unit_id: string; count: number }
  | { type: 'error'; unit_id: string | null; stage: string | null; message: string | null }
  | { type: 'state'; status: string; error: string | null }
export interface EvalClassRow {
  class_name: string
  AP50: number | null
  n_gt: number
  n_det: number
}
export interface EvalResult {
  type: string
  run_id: string
  benchmark: string
  iou_threshold: number
  evaluated_at: string
  per_class: EvalClassRow[]
  cr01_detection_recall: number | null
  mAP50: number | null
  model: string | null
  bench_split: string | null
}
export interface CompareRunEntry {
  run_id: string
  label: string
  model: string | null
  bench_split: string | null
  mAP50: number | null
  cr01_detection_recall: number | null
}
export interface CompareResult {
  runs: CompareRunEntry[]
  classes: string[]
  ap_by_class: Record<string, Array<number | null>>
  skipped: string[]
}
export interface PlatformInstance {
  name: string
  model_ref: string
  state: string // running | exited | created | absent
  ready: boolean
  is_target: boolean
}
export interface ExperimentManifestSummary {
  evidence?: EvidenceInfo
  slug: string
  experiment_id?: string | null
  description?: string | null
  group?: string | null
  /** Última ejecución consolidada en disco. */
  last_experiment_id?: string | null
  last_run_at?: string | null
  last_status?: string | null
  n_runs?: number
}
export interface ExperimentRunState {
  experiment_id: string
  status: string
  ok?: boolean
  media_run_id?: string
  control_run_id?: string
  slug?: string | null
  started_at?: string | null
  error?: string | null
}
export interface ExperimentAlert {
  alert_id: string
  condition_id: string
  severity: string
  timestamp_ms?: number | null
  message?: string | null
}
export interface DistributionOutcomeRecord {
  alert_id?: string
  outcome?: string | null
  [key: string]: unknown
}
export interface ExperimentReport {
  non_temporal: boolean
  resultados?: unknown[]
  identificacion?: Record<string, unknown>
  distribucion?: Record<string, unknown>
  distribucion_por_alerta?: Record<string, DistributionOutcomeRecord>
}
/** Un patron de riesgo actualmente confirmed/sustained en el motor del
 *  control-plane (GET /api/runs/current -> bloque `patterns`). */
export interface ActiveRiskPattern {
  pattern_id: string
  condition_id: string
  severity: string
  subject_key?: string
  state: string
  /** Tiempo de FUENTE/frame (puede ser relativo al archivo en video_file).
   *  Sirve para correlacionar con detections.jsonl, no para "hace cuanto". */
  since_timestamp_ms?: number | null
  /** Ms transcurridos reales, medidos por el control-plane con su reloj
   *  monotonico. Usar ESTE campo para mostrar "hace Ns" en la UI. */
  active_ms?: number | null
  subjects_in_evidence?: number
}
/** Snapshot del estado vivo del control-plane (GET /api/control/current,
 *  passthrough de GET /api/runs/current del control-plane). No modelamos el
 *  resto del payload (progress, etc.) porque la consola solo consume
 *  `patterns` por ahora. */
export interface ControlCurrentSnapshot {
  control_run_id: string
  status: string
  patterns: ActiveRiskPattern[]
}

/** Vocabulario de estado de la UI. Vive acá —y no en Badge.tsx— porque lo consumen
 *  runview.ts y experimentview.ts, que son lógica pura y no deben importar de un .tsx. */
export type { BadgeTone } from './palette'

export interface TraceDetection {
  label: string
  confidence: number
  bbox_norm_xyxy?: number[] | null
}
export interface TraceProgress {
  condition_id: string
  progress: number
  elapsed_ms?: number | null
  threshold_ms?: number | null
  mode?: string | null
}
export interface TraceAlert {
  condition_id: string
  severity: string
}
/** Un patron confirmed/sustained cuyo episodio sigue abierto en este frame
 *  (reconstruido de pattern_events.jsonl -- ver TraceSection). Persiste desde
 *  el frame de confirmacion hasta el de resolved, aunque frames intermedios
 *  no tengan su propia fila de progreso ni alerta. */
export interface TraceActivePattern {
  pattern_id: string
  condition_id: string
  severity: string
  subject_key: string
}
/** Estado de entrega al motor de reglas, vocabulario cerrado resuelto por el
 *  backend. `unknown` es "sin dato" (el motor de reglas no evaluó la corrida). */
export type ControlState = 'received' | 'dropped' | 'not_received' | 'unknown'

export interface TraceFrame {
  frame_index: number | null
  unit_id: string | null
  timestamp_ms: number | null
  detections: TraceDetection[] | null
  control: string
  progress: TraceProgress[]
  alert: TraceAlert[]
  /** Opcional para no romper fixtures de test viejos; el backend siempre lo
   *  manda (posiblemente []), tratar ausencia igual que []. */
  active_patterns?: TraceActivePattern[]
  /** Vocabulario cerrado + etiqueta ya traducida. Opcionales por compatibilidad
   *  con fixtures viejos; cuando faltan se derivan de `control`. */
  control_state?: ControlState
  control_reason?: string | null
  control_label?: string
}

/** Actividad de la corrida COMPLETA en arrays paralelos: el i-ésimo elemento de
 *  cada uno es el i-ésimo cuadro. Es lo que dibuja la línea de tiempo, en una
 *  sola petición en vez de paginar la traza entera. */
export interface TraceIndex {
  media_run_id: string
  control_run_id: string | null
  topology: string | null
  control_error: string | null
  totals: TraceTotals
  total: number
  unit_id: Array<string | null>
  frame_index: Array<number | null>
  timestamp_ms: Array<number | null>
  detections: number[]
  control_state: ControlState[]
  /** 1 si el cuadro tiene alerta, 0 si no. */
  alert: number[]
}

export interface ArtifactEntry {
  path: string
  name: string
  size_bytes: number
  /** Cantidad de archivos cuando la entrada es un directorio (previews/). */
  n_files: number | null
  description: string | null
}

/** Variación de un indicador contra la corrida anterior comparable. */
export interface RunDelta {
  current: number
  previous: number
  delta: number
  /** Hacia dónde es mejor moverse; null cuando subir no es ni bueno ni malo. */
  better: 'mas' | 'menos' | null
}

export interface RunComparison {
  run_id: string
  /** null cuando no hay ninguna corrida comparable: la interfaz muestra los
   *  indicadores sin variación, que no es lo mismo que variación cero. */
  previous_run_id: string | null
  matched_on: string[]
  deltas: Record<string, RunDelta>
}

/** Condición de riesgo definida en el motor de reglas (CR-01, CR-02, ...). */
export interface ConditionInfo {
  condition_id: string
  pattern_id: string | null
  pattern_set_id: string | null
  name: string | null
  display_name: string | null
  description: string | null
  severity: string | null
  enabled: boolean
}

/** Qué cambió entre un conjunto de prompts y aquel del que deriva. */
export interface PromptSetDiff {
  from: string | null
  classes_added: string[]
  classes_removed: string[]
  phrases_added: Record<string, string[]>
  phrases_removed: Record<string, string[]>
}
export interface TraceTotals {
  frames: number
  detections: number
  dropped_by_reason: Record<string, number>
  alerts: number
  received: number | null
  not_received: number | null
}
export interface TracePage {
  media_run_id: string
  control_run_id: string | null
  topology: string | null
  control_error: string | null
  totals: TraceTotals
  page: number
  page_size: number
  total: number
  frames: TraceFrame[]
}

export interface CameraPreset {
  id: string
  name: string
  plugin: string
  config: Record<string, unknown>
}
export interface PreviewDetection {
  label: string
  score: number
  bbox_norm_xyxy: [number, number, number, number]
}
export interface PreviewFrameHeader {
  seq: number
  ts: number
  width: number
  height: number
  mode: 'raw' | 'detect'
  detections: PreviewDetection[]
}
export interface PreviewStatus {
  status: 'idle' | 'streaming' | 'error'
  preview_id: string | null
  mode: string | null
  error: string | null
}
export interface PreviewStartBody {
  mode: 'raw' | 'detect'
  ingest: { plugin: string; config: Record<string, unknown> }
  prompts?: { set_inline: Record<string, unknown>; active_ids?: string[] }
  params?: { score_threshold?: number | null }
}

export interface RecordingStatus {
  // 'starting': el subproceso arrancó pero la cámara todavía no captura (la
  // OAK-D PoE tarda ~9 s en conectar). No se debe actuar la escena todavía.
  state: 'idle' | 'starting' | 'recording' | 'finished' | 'error'
  basename?: string | null
  elapsed_ms?: number
  size_bytes?: number
  duration_ms?: number
  fps?: number | null
  resolution?: string | null
  truncated?: boolean
  suspected_substream?: boolean
  error?: string | null
}

export interface StartRecordingBody {
  camera_id: string
  scenario: string
  variant: string
  max_duration_s?: number
}

export interface MasterEntry {
  name: string
  scenario: string | null
  size_bytes: number
  duration_ms: number | null
  readable: boolean
  clips: string[]
}

export interface ClipEntry {
  clip_id: string
  fps: number | null
  duration_ms: number | null
  n_frames: number | null
  resolution: string | null
  has_yaml: boolean
  master: string | null
  warnings: string[]
}

export interface GenerateClipBody {
  master: string
  marks: number[]
  scenario?: string
  clip_id?: string
}

export interface GenerateClipResult {
  clip_id: string
  info: { fps: number; duration_ms: number; n_frames: number; resolution: string }
  warnings: string[]
  regenerated: boolean
  invalidated: string[]
}
export interface ArchiveState {
  available: boolean
  message: string | null
}
export interface EvidenceMetricRow {
  nombre: string
  no_aplica: string | null
  [campo: string]: unknown
}
export interface EvidenceMetrics {
  esquema: string
  cabecera: Array<{ label: string; valor: number | null; nota?: string; entero?: boolean }>
  desgloses: Array<{
    id: string; titulo: string; nota: string | null
    columnas: string[]; filas: EvidenceMetricRow[]
  }>
}
export interface EvidenceResult {
  result_id: string
  index: string
  etiqueta: string
  titulo: string | null
  reclamo: string | null
  n_runs: number
  n_rows: number
  roles: Record<string, number>
  documents: string[]
  source_refs: string[]
  metricas: EvidenceMetrics | null
}
export interface EvidenceStep {
  n: number
  titulo: string
  claim: string
  cifra: string | null
  cifra_label: string | null
  cifra_nota: string | null
  cifra_origen: 'leida' | 'citada'
  fuente: string | null
  n_resultados: number
  indices: string[]
}
export interface EvidenceRecorrido extends ArchiveState {
  pasos: EvidenceStep[]
  // La API suma `resultados` al `respaldo` (no hay ruta `/paso` propia para él):
  // sin ruta propia, no habría de dónde leer su desglose completo.
  respaldo: { titulo: string; claim: string; n_resultados: number; resultados: EvidenceResult[] } | null
  indices: Array<{ id: string; n_results: number }>
}
export interface EvidenceStepPage extends ArchiveState {
  paso: EvidenceStep | null
  resultados: EvidenceResult[]
  /** Cuántos pasos declara `recorrido.yaml`. Opcional: una respuesta vieja no
   *  lo trae y la pantalla dice «paso N» a secas, nunca un total inventado. */
  n_pasos?: number
}
export interface ArchivedRun {
  run_id: string
  plane: 'media-plane' | 'control-plane'
  result_id: string
  role: string
  status: 'copied' | 'archived_only'
  source_ref: string
  artifact_path: string
  reason: string | null
  tiene_detalle_vivo: boolean
}
export interface EvidenceResultPage extends ArchiveState {
  result: EvidenceResult | null
  items: ArchivedRun[]
  total: number
  page: number
  page_size: number
}
export interface ArchivedRunDetail extends ArchiveState {
  run: ArchivedRun | null
  summary: Record<string, unknown> | null
  summary_source?: string | null
  substitutes: Array<{ name: string; data: unknown }>
  relations?: ArchivedRun[]
  notice: string | null
}

/** La documentación de la consola (`/api/documentacion`), leída del disco: no
 *  consulta ningún servicio y funciona con los tres planos apagados. */
export interface TerminoDef {
  id: string
  termino: string
  definicion: string
  /** Se muestra en monoespaciada: es un identificador, no una palabra. */
  mono: boolean
  nivel: string | null
  result_ids: string[]
  familia: string
  familia_titulo: string
}
export interface DocPaso {
  n: number
  titulo: string
  hizo: string
  porque: string
  quedo: string
  evidencia_href: string | null
  evidencia_label: string | null
  /** Sólo los ids que EXISTEN en el vocabulario: el servidor descarta el
   *  resto para que la pantalla no dibuje un término mudo. */
  terminos: string[]
}
export interface DocAporte {
  id: string
  termino: string
  identificador: string | null
  que_es: string
  que_suma: string
  donde: string | null
  href: string | null
  /** Del registro de evidencia, nunca del YAML. `null` = no hay registro, y
   *  entonces no se muestra número. */
  conteo: number | null
  conteo_de: string | null
}
export interface DocFamilia {
  id: string
  titulo: string
  nota: string | null
  terminos: TerminoDef[]
}
export interface DocColision {
  simbolo: string
  en_la_consola: string
  sentidos: Array<{ de: string; es: string }>
}
export interface Documentacion extends ArchiveState {
  titulo: string | null
  bajada: string | null
  metodo: DocPaso[]
  aportes: DocAporte[]
  vocabulario: DocFamilia[]
  colisiones: DocColision[]
  /** Cada término del informe con su código y cómo aparece en la implementación (plan §4.4). */
  equivalencias?: Array<{ termino: string; codigo: string | null; implementacion: string }>
  /** Índice plano por id. Es lo ÚNICO que `Termino` consulta. */
  terminos: Record<string, TerminoDef>
}

// --- Demo en vivo de la defensa (spec 2026-10-23, `/api/demo/*`) ---

export type DemoFase = 'idle' | 'preparing' | 'live' | 'finishing' | 'rendering' | 'done' | 'failed'
export type DemoEstadoChequeo = 'ok' | 'aviso' | 'error'
export interface DemoChequeo {
  id: string
  nombre: string
  estado: DemoEstadoChequeo
  detalle: string
  accion: string | null
}
export interface DemoCongeladoItem {
  id: string
  nombre: string
  ok: boolean
  esperado: unknown
  actual: unknown
}
export interface DemoCongelado {
  tag: string | null
  ok: boolean
  items: DemoCongeladoItem[]
  error?: string
}
export interface DemoMotor {
  estado: 'fresco' | 'usado' | 'desconocido' | 'reiniciando' | 'error'
  desde?: string | null
  detalle?: string
  instancia?: string
}
export interface DemoPreflight {
  listo: boolean
  items: DemoChequeo[]
  congelado: DemoCongelado
  motor: DemoMotor
  stack: 'compose' | 'nativo'
  comprobado_en: string
  /** Con `?modo=` (un modo que no es el campeón): lo que se va a mandar y su verificación. */
  modo_prompts?: DemoModoSesion | null
}
/** Modos de prompts de la demo (✎ 2026-11-01): la lista cerrada de
 *  `experiments/demo_defensa/modos.yaml`. `evidencia` dice qué representa el modo, no lo juzga. */
export type DemoModoEvidencia = 'congelada' | 'descartada' | 'extension' | 'exploratoria'
export interface DemoModoClase {
  id: string
  frases: string[]
  fuente: string
}
export interface DemoModo {
  id: string
  nombre: string
  evidencia: DemoModoEvidencia
  resumen: string | null
  nota: string | null
  por_defecto: boolean
  prompt_set: string | null
  pattern_set: string | null
  medido_en: string | null
  clases: DemoModoClase[]
  cifras: DemoCifra[]
  /** Las clases del modo no se pudieron leer: se muestra, pero no se puede elegir. */
  error: string | null
}
export interface DemoModos {
  default: string
  modos: DemoModo[]
}
/** El modo de una sesión (o del chequeo previo) que NO es el campeón. `null` = el campeón. */
export interface DemoModoSesion {
  id: string
  nombre: string
  evidencia: DemoModoEvidencia
  prompt_set: string
  clases: DemoModoClase[]
  payload_sha256: string
  payload_sha256_medido?: string | null
  constancia?: string
  medido_en: string | null
  pattern_set: { id: string; archivo: string; sha256_archivo: string }
  verificacion?: { ok: boolean; items: DemoCongeladoItem[] } | null
}
/** La cara de una tarjeta (Casco / Chaleco). */
export type DemoCara = 'ok' | 'confirmando' | 'alerta' | 'resolviendo' | 'resuelta'
export interface DemoCondicion {
  condicion: string
  nombre: string
  estado: DemoCara
  transcurrido_ms: number | null
  umbral_ms: number | null
  severidad: string | null
  alertas: number
  alerta_desde: number | null
  broker: 'recibido' | 'esperando' | 'suprimido_enfriamiento' | 'no_llego' | null
}
export interface DemoEvento {
  t: string
  evento: string
  [k: string]: unknown
}
/** Sesión de exploración (prueba RT-05): otro motor u otra cadencia de cámara, de la lista
 *  cerrada de `experiments/demo_defensa/exploracion.yaml`. `null` = la demo congelada. */
export interface DemoExploracion {
  motor: string
  modelo: string
  familia?: string | null
  camara: string
}
/** Una cámara que sirve para la demo (preset de `cameras/`, OAK-D o RTSP). Sin credenciales. */
export interface DemoCamara {
  id: string
  nombre: string
  plugin: string
  /** `host:puerto` (RTSP) o la IP (OAK-D). */
  destino: string
  por_defecto: boolean
  /** Si está activa, sin abrir la cámara: una RTSP se sondea por el puerto; la OAK-D (una sola
   *  conexión) muestra su última comprobación explícita. */
  estado: 'activa' | 'inactiva' | 'problema' | 'sin_comprobar'
  detalle: string
  medido_en: string
}

export interface DemoCamaraPaso { id: string; nombre: string; ok: boolean; detalle: string }

/** Resultado de comprobar que la cámara se ve. `en_uso`: hay una sesión o un experimento y no se
 *  abrió la OAK-D (admite una sola conexión). Un fallo es un resultado, nunca un error HTTP. */
export interface DemoCamaraChequeo {
  camara: string
  nombre: string
  plugin: string
  destino: string
  estado: 'ok' | 'falla' | 'en_uso'
  causa: string | null
  pasos: DemoCamaraPaso[]
  ayuda: string[]
  acciones: { id: 'reintentar' | 'reiniciar_motor' | string; etiqueta: string }[]
  comprobado_en: string
}

export interface DemoState {
  fase: DemoFase
  session_id: string | null
  variante?: string
  escena?: string | null
  exploracion?: DemoExploracion | null
  /** La cámara que eligió la pantalla para esta sesión (null = la OAK-D de la plantilla). */
  camara_elegida?: Pick<DemoCamara, 'id' | 'nombre' | 'plugin' | 'destino'> | null
  /** El modo de prompts de la sesión; null = el campeón (la configuración congelada). */
  modo_prompts?: DemoModoSesion | null
  stack?: 'compose' | 'nativo'
  experiment_id?: string
  ids?: Record<string, string>
  iniciada_en?: string
  transcurrido_s?: number
  en_vivo_desde?: string | null
  pasos?: Array<{ id: string; estado: 'ok' | 'en_curso' | 'pendiente' | 'error' }>
  condiciones?: DemoCondicion[]
  broker?: {
    mensajes: number
    ultimo: null | {
      topic: string
      recibido_en: string
      hace_s: number
      condition_id: string | null
      crudo: string | null
    }
  }
  camara?: {
    cuadros: number
    ultimo_cuadro_hace_s: number | null
    sin_senal: boolean
    bus_perdidos: number
  }
  metricas?: { fps?: number | null; latencia_ms?: number | null; gpu_mb?: number | null }
  ended_by?: string | null
  error?: string | null
  eventos?: DemoEvento[]
  motor: DemoMotor
}
export interface DemoLineaAlerta {
  n: number
  alert_id: string
  condition_id: string
  severity: string | null
  frame_primera_evidencia: number | null
  frame_confirmacion: number | null
  frame_resolucion: number | null
  t_primera_evidencia_ms: number | null
  t_confirmacion_ms: number | null
  t_resolucion_ms: number | null
  confirmed_wall_ms: number | null
  t_broker_ms: number | null
  broker_topic: string | null
  entrega: string | null
  tramos: { evidencia_a_confirmacion_ms: number | null; confirmacion_a_broker_ms: number | null }
}
export interface DemoResumen {
  cuadros_procesados?: number
  duracion_fuente_s?: number | null
  fps_efectivos?: number | null
  alertas?: number
  video: string | null
  cuadros_clave: Array<{ alerta: number; tipo: 'evidencia' | 'confirmacion' | 'resolucion'; archivo: string; frame_index: number }>
  log?: string[]
  faltantes: string[]
  errores: string[]
}
export interface DemoSessionDetail {
  session: {
    session_id: string
    variante: string
    fase: DemoFase
    stack: string
    experiment_id: string
    ids: Record<string, string>
    iniciada_en: string
    terminada_en: string | null
    ended_by: string | null
    error: string | null
    congelado: DemoCongelado
    /** null o ausente = el campeón. */
    modo_prompts?: DemoModoSesion | null
  } | null
  resumen: DemoResumen | null
  linea_de_tiempo: DemoLineaAlerta[]
  testigo: Array<{ recibido_en: string; topic: string; crudo: string; payload: unknown }>
  state_log: unknown[]
  respaldo: boolean
  /** El equipo donde corrió la sesión, según su propio chequeo previo. */
  equipo?: Record<string, unknown> | null
  /** El log de la sesión: sus archivos y el texto de los que se leen de corrido. */
  log?: { archivos: string[]; informe: string | null; alertas: string | null; distribucion: string | null }
}
/** Una fila de `GET /api/demo/sessions`. */
export interface DemoSesionFila {
  session_id: string
  variante: string
  fase: DemoFase
  iniciada_en: string
  ended_by: string | null
  respaldo: boolean
  escena: string | null
  exploracion: DemoExploracion | null
  /** null = el campeón. */
  modo_prompts: DemoModoSesion | null
  /** Tiene el resultado armado (video, cuadros, línea de tiempo): se puede abrir. */
  tiene_resultado?: boolean
  /** Viene de una carpeta de solo lectura (el paquete de una jornada), no de esta consola. */
  archivada?: boolean
}
export interface DemoCifra {
  prueba: string
  clave: string
  que_es: string
  valor: number | null
  unidad: string | null
  pendiente: boolean
  texto: string | null
  fuente?: string
}
export interface DemoStack {
  modo: 'compose' | 'nativo'
  contenedores: Array<Record<string, string | null>> | null
  error: string | null
  host: { presente: boolean; edad_s?: number; datos?: Record<string, unknown> }
  repos: Array<{ repo: string; commit: string | null; tag_evaluado: string; url_tag: string }>
  servicios: Record<string, string>
}

/** Generación 2 de la evidencia (doc 135): lo que devuelve `/api/gen2/*`, leído
 *  de `experiments/evidencia/` (pre-registros) y `results/gen2/` (resultados). */
export type Gen2Estado = 'sin_correr' | 'completo' | 'parcial' | 'fallido' | 'desconocida'
export interface Gen2Cifra {
  clave: string
  /** El nombre que le puso el programa de la campaña. */
  nombre: string
  /** El que muestra la consola: el de `results/evidence-vista/pruebas.yaml` o, si no hay, el del programa. */
  nombre_consola?: string
  valor: number | string | boolean | null
  unidad: string | null
  gen1: number | string | boolean | null
  ic95?: [number, number]
  n?: number
  excluye_0?: boolean
}
export interface Gen2Veredicto {
  propuesto: string
  motivo?: string | null
  referencia?: string | null
  diferencias?: Record<string, { gen2: unknown; gen1: unknown }>
  confirmado: null | { valor: string; motivo?: string; quien?: string; fecha?: string }
}
export interface Gen2Prueba {
  id: string
  titulo: string | null
  fase: string | null
  familia: string | null
  informe: string[]
  /** La pregunta del registro previo, tal cual: se cita solo en «Cómo se validó». */
  pregunta: string | null
  esperado: string | null
  /** A cuál de las siete preguntas de la consola pertenece (`preguntas.yaml`). */
  pregunta_consola?: string | null
  /** Qué midió, en una oración, en el vocabulario de la consola. */
  que_midio?: string | null
  /** `activa`, `opcional`, `pendiente_decision` o `no_se_regenera` (contraste: vale la gen 1). */
  registro: string
  no_se_regenera?: string | null
  depende_de: string[]
  gen1: {
    result_id: string | null
    doc: string | null
    relacion: string | null
    motivo: string | null
    referencia: string | null
    nota: string | null
    /** La cifra vigente de una prueba que no se regenera, tal cual el pre-registro. */
    cifras?: Array<{ clave: string; nombre: string; valor: number | string | boolean | null; unidad?: string | null }>
  }
  estado: Gen2Estado
  generado: string | null
  resumen: Gen2Cifra[]
  veredicto: Gen2Veredicto | null
}
export interface Gen2Corrida {
  estado: string
  experiment_id?: string | null
  media_run_id?: string | null
  control_run_id?: string | null
  inicio?: string
  fin?: string
  segundos?: number
  error?: string
  variantes?: Record<string, Gen2Corrida>
}
export interface Gen2Detalle extends Gen2Prueba {
  pre_registro: { texto: string | null; origen: 'copia_al_correr' | 'catalogo'; coincide_con_catalogo: boolean | null }
  resultado: Record<string, unknown> | null
  /** Las otras lecturas de la prueba (por sujeto, otra regla…), cada una con su resumen. */
  lecturas?: Array<{ nombre: string; resumen: Gen2Cifra[] }>
  /** Las tomas de una prueba en vivo: qué se esperaba de cada una y qué pasó. */
  tomas?: Gen2Toma[]
  /** El desglose que dejaron sus evaluaciones: por clip (banco de clips) o por fuente (imágenes). */
  desglose?: Gen2Desglose | null
  corridas: Record<string, Gen2Corrida> | null
  entorno: Gen2Entorno | null
  /** La GPU que registró la prueba de plataforma, cuando esta prueba no la registró. */
  gpu_de_la_plataforma?: string | null
  /** El modelo con que corrió la prueba (`configuracion.json`), o el que declara su pre-registro si no infiere. */
  modelo_de_la_prueba?: Gen2ModeloDeLaPrueba | null
  plataforma: (Gen2Entorno & { instancias?: Array<Record<string, unknown>> | null }) | null
  comandos: string | null
  archivos: { logs: string[]; evals: string[]; capturas: string[] }
}
export type Gen2Desglose =
  | { tipo: 'clips'; clips: Array<{
      clip: string; episodios: number | null; aciertos: number | null; perdidos: number | null
      falsas_alarmas: number | null; re_alertas: number | null; t_alert_ms: number | null; sdr: number | null
    }> }
  | { tipo: 'imagenes'; fuentes: Array<{
      fuente: string; map50: number | null; recall_cr01: number | null
      clases: Array<{ clase: string; ap50: number | null; n_gt: number | null }>
    }> }
/** «Ver el run» de un clip de una prueba (`/api/gen2/pruebas/<ID>/clips/<clip>`). Los conteos son los del
 *  evaluador; el estado de cada episodio y la clase de cada alerta salen de sus listas y de su ventana. */
export interface EpisodioDeClip {
  id: string
  condicion: string
  desde_ms: number
  hasta_ms: number | null
  /** null: sin la corrida en el equipo y con conteos que no permiten decirlo. */
  estado: 'acierto' | 'perdido' | 'censurado' | null
  ventana_ms: [number, number]
}
export interface AlertaDeClip {
  alert_id: string
  condicion: string
  tipo: 'acierto' | 'falsa_alarma' | 're_alerta' | 'falta_corta'
  cuadro: number | null
  ms: number | null
  motivo: string | null
  /** La causa de ERR-01 (solo falsas alarmas por sujeto en obra real). */
  causa: string | null
  caja: number[] | null
  sujeto: string | null
  primera_evidencia_ms: number | null
}
export interface ClipDePrueba {
  prueba: string
  clip: string
  tipo_clip: 'rodaje' | 'obra_real'
  lectura: string | null
  lecturas: Array<string | null>
  fps: number
  duracion_ms: number | null
  conteos: { episodios: number | null; aciertos: number | null; perdidos: number | null; falsas_alarmas: number | null
    re_alertas: number | null; faltas_cortas?: number | null; censurados: number | null } | null
  episodios: EpisodioDeClip[]
  alertas: AlertaDeClip[]
  alertas_completas: boolean
  cuadros: boolean
  cajas: boolean
  video: boolean
  faltan: string[]
  origen: { evaluacion: string | null; experiment_id: string | null; media_run_id: string | null; control_run_id: string | null }
}
export interface FalsasAlarmasErr01 {
  prueba_de_las_alertas: string
  falsas_alarmas: Array<{ alert_id: string; clip: string; condicion: string; causa: string; cuadro: number | null
    banda: string | null; iluminacion: string | null }>
}
export interface Gen2Toma {
  escena?: string | null
  session_id?: string | null
  remera?: string | null
  stream?: string | null
  motor?: string | null
  camara?: string | null
  modelo?: string | null
  encuadre?: string | null
  por_condicion?: Record<string, { esperado?: string; alertas?: number; ok?: boolean }>
  como_se_esperaba?: boolean | null
  sujeto_como_se_esperaba?: boolean | null
  alertas_antes_de_la_accion?: number | null
  ensayo_demo?: unknown
  fps_efectivos?: number | null
  alertas: Array<{
    condicion?: string | null
    accion?: string | null
    primera_evidencia_a_confirmacion_ms?: number | null
    accion_a_confirmacion_ms?: number | null
    confirmacion_a_broker_ms?: number | null
  }>
}
export interface Gen2ModeloDeLaPrueba {
  ref: string
  /** `corridas`: lo registró la prueba con su instancia ya activa; `pre_registro`: lo declara su pre-registro. */
  origen: 'corridas' | 'pre_registro'
}
export interface Gen2Entorno {
  fecha_utc?: string
  modo?: string
  host?: { nombre?: string; plataforma?: string; cpu?: string; nucleos?: number; memoria_gb?: number; python?: string }
  gpu?: string | null
  modelo_cargado?: { model?: { ref?: string } | null } | null
  repos?: Record<string, { commit: string | null; rama: string | null; archivos_sin_commitear?: number | null }>
  docker?: {
    version?: unknown
    compose_ps?: unknown
    imagenes?: Record<string, { id?: string; creada?: string; digests?: string[] } | null>
  }
}
/** Una cifra de la portada o de una pregunta, resuelta por el backend desde results/gen2
 *  (`results/evidence-vista/preguntas.yaml`). La consola solo la formatea. */
export interface CifraPregunta {
  ok: boolean
  valor: number | string | boolean | null
  /** En un conteo («k de n»), el n. */
  total?: number
  unidad?: string | null
  decimales?: number
  formato?: 'numero' | 'signo' | 'porcentaje' | 'verificado'
  etiqueta?: string
  prueba: string | null
  error?: string
}
export interface FilaPregunta {
  nombre: string
  pruebas: string[]
  /** Una celda vacía es `null`; si no, una o varias cifras. */
  celdas: Array<CifraPregunta[] | null>
  /** Una consulta para abrir los casos de esa fila en su prueba (`causa=P-no-detectado`), o nada. */
  ver?: string | null
}
export interface TablaPregunta {
  titulo: string
  informe: string | null
  columnas: string[]
  nota: string | null
  filas: FilaPregunta[]
}
export interface Pregunta {
  id: string
  titulo: string
  informe: string[]
  titular: string
  respuesta: string
  cifras: Record<string, CifraPregunta>
  tablas: TablaPregunta[]
  limites: string[]
}
export interface Proyecto {
  nombre?: string
  titulo?: string
  que_es?: string
  institucion?: string
  carrera?: string
  autores?: string[]
  enlaces?: { informe?: string | null; repositorios?: Array<{ nombre: string; url: string }> }
}
/** Una toma en vivo que cuenta en una prueba (`/api/tomas`, plan de la consola §6). */
export interface TomaEnVivo {
  session_id: string
  escena?: string | null
  remera?: string | null
  stream?: string | null
  motor?: string | null
  camara?: string | null
  modo?: string | null
  como_se_esperaba?: boolean | null
  sujeto_como_se_esperaba?: boolean | null
  /** Si la carpeta de la sesión está en este equipo: sin ella, el video no se publica. */
  disponible: boolean
}
/** Un servicio de la plataforma (plan de la consola, §7.1). */
export interface ServicioPlataforma {
  servicio: string
  /** El nombre llano, en los del núcleo. */
  nombre: string | null
  grupo: 'nucleo' | 'deteccion'
  modelo: string | null
  /** `running`, `exited`, `created`… o `ausente` si nunca se creó. */
  estado: string
  salud: string | null
  imagen: string | null
  /** La etiqueta se movió a otra construcción después de crear el contenedor, que sigue con la suya. */
  etiqueta_movida?: boolean
  /** Desde cuándo corre (ISO), si corre. */
  desde: string | null
  puerto: string | null
  activa: boolean
  orquestable: boolean
}
export interface GpuPlataforma {
  disponible: boolean
  instancia?: string
  nombre?: string
  usada_mb?: number
  total_mb?: number
  motivo?: string
}
export interface AccionPlataforma {
  t: string
  accion: string
  servicio: string | null
  resultado: 'ok' | 'error'
  detalle: string | null
  duracion_s: number
}
export interface EstadoPlataforma {
  orquestada: boolean
  nucleo: ServicioPlataforma[]
  deteccion: ServicioPlataforma[]
  activa?: string | null
  perfil_operativo?: string
  gpu: GpuPlataforma | null
  /** Qué se cortaría al detener algo (una corrida o una demo), o null. */
  en_curso: string | null
  acciones: AccionPlataforma[]
}

/** «Correr un clip» (plan de la consola, §7.2). */
export interface ClipDemostracion {
  id: string
  titulo: string
  disponible: boolean
  duracion_ms: number | null
  referencia: Array<{ condicion: string; desde_ms: number; hasta_ms: number }>
}
export interface PasoClip {
  estado: 'espera' | 'en_curso' | 'ok' | 'error'
  cuadros?: number | null
  mensajes?: number
}
export interface AlertaClip {
  alert_id: string
  condicion: string
  /** Como la cuenta el evaluador: acierto, de más (`unexpected_alerts`), re-alerta, o durante una falta demasiado
   *  corta para avisar. Las dos últimas no son falsas alarmas (ADR-011). */
  tipo?: 'acierto' | 'de_mas' | 'no_penalizada' | 'falta_corta'
  confirmada_ms: number | null
  primera_evidencia_ms: number | null
  episodio: { condicion: string; desde_ms: number; hasta_ms: number | null } | null
  /** Desde que empieza el episodio de la referencia. */
  demora_ms: number | null
  broker: { topic: string; recibido_en: string; payload: Record<string, unknown>; demora_ms: number | null } | null
}
export interface CorridaClip {
  id: string
  clip: { id: string; titulo: string }
  experiment_id: string
  fase: 'corriendo' | 'terminada' | 'fallida'
  iniciada_en: string
  terminada_en: string | null
  cuadros_esperados: number | null
  pasos: Record<'deteccion' | 'reglas' | 'distribucion' | 'broker', PasoClip>
  resultado: {
    alertas: AlertaClip[]
    sin_alerta: Array<{ condicion: string; desde_ms: number; hasta_ms: number | null }>
    evaluacion: { expected: number; observed: number; matched: number; missed: number; unexpected: number } | null
    consolidado: string | null
  } | null
  error: string | null
  demostracion: true
}
export interface VistaClips {
  clips: ClipDemostracion[]
  /** Uno de cada N cuadros del video: los cuadros por segundo, calculados del clip. */
  cadencia?: { uno_de_cada: number; cuadros_por_segundo: number | null }
  actual: CorridaClip | null
}
export interface PreparacionClip {
  listo: boolean
  items: Array<{ id: string; nombre: string; ok: boolean; detalle: string }>
}

/** Una de las diez figuras del informe (plan de la consola, §8). */
export interface FiguraInforme {
  id: string
  numero: number
  titulo: string
  preguntas: string[]
  seccion: string | null
  prueba: string | null
  pie: string | null
  /** Tiene personas o cuadros de terceros: va a la carpeta privada y no se publica. */
  privada: boolean
  solo_informe: boolean
  /** Por qué todavía no tiene fuente; una figura pendiente no se muestra. */
  pendiente: string | null
  fuente: { pantalla?: string; selector?: string; archivo?: string; recorte_arriba?: number }
  grafico: GraficoBarras | GraficoLineas | null
  destino: string | null
  disponible: boolean
  url: string | null
}
export interface GraficoBarras {
  tipo: 'barras'
  unidad: string | null
  barras: Array<{ etiqueta: string; aparte: boolean; cifra: CifraPregunta }>
}
export interface GraficoLineas {
  tipo: 'lineas'
  /** La magnitud del eje vertical; sin ella, «F1». */
  eje?: string | null
  /** Qué son las categorías del eje horizontal (p. ej. «época»), si sus etiquetas no lo dicen. */
  eje_x?: string | null
  series: string[]
  puntos: Array<{ etiqueta: string; valores: CifraPregunta[] }>
}
export interface VistaFiguras {
  figuras: FiguraInforme[]
  errores: string[]
}

export interface VistaTomas {
  pruebas: Array<{ id: string; tomas: TomaEnVivo[] }>
  /** Calibraciones, ensayos, exploraciones y tomas descartadas, con su motivo. */
  otras: Array<{
    session_id: string; escena?: string | null; iniciada_en?: string | null; disponible: boolean
    tipo: 'descartada' | 'calibracion' | 'ensayo' | 'exploracion' | 'no_evaluable' | 'sin_prueba'
    motivo: string; quien?: string | null; prueba?: string | null
  }>
}
export interface VistaPreguntas {
  available: boolean
  message?: string
  proyecto?: Proyecto
  preguntas?: Pregunta[]
  pie?: {
    pruebas: number
    desde: string | null
    hasta: string | null
    version: { commit: string; fecha: string | null; de: 'resultados' | 'repositorio' } | null
  }
  errores?: string[]
}
