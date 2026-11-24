import { afterEach, describe, expect, it, vi } from 'vitest'
import { MemoryRouter } from 'react-router-dom'
import { cleanup, render, screen } from '../test-utils'
import CatalogPage from '../pages/CatalogPage'
import { umbralesQueActuan } from '../umbrales'

// Lo que informa el servicio de medios para CUALQUIER modelo: los cuatro umbrales del esquema.
const CUATRO = { box: 0.3, text: 0.25, confidence: 0.25, iou: 0.5 }

describe('umbralesQueActuan: solo los umbrales que usa el adaptador', () => {
  it('Grounding DINO: caja, texto e IoU de su NMS, sin la confianza', () => {
    expect(umbralesQueActuan('grounding_dino', CUATRO)).toEqual([['box', 0.3], ['text', 0.25], ['iou', 0.5]])
    expect(umbralesQueActuan('grounding_dino_hf', CUATRO).map(([k]) => k)).toEqual(['box', 'text', 'iou'])
  })

  it('YOLOE: solo la confianza (cabeza de extremo a extremo, sin NMS)', () => {
    expect(umbralesQueActuan('yoloe', CUATRO)).toEqual([['confidence', 0.25]])
    expect(umbralesQueActuan('yoloe_ultralytics', CUATRO)).toEqual([['confidence', 0.25]])
  })

  it('mock: ninguno', () => {
    expect(umbralesQueActuan('mock', CUATRO)).toEqual([])
  })

  it('normaliza el nombre del adaptador como el media-plane (minúsculas, sin espacios)', () => {
    expect(umbralesQueActuan('  YOLOE ', CUATRO)).toEqual([['confidence', 0.25]])
  })

  it('adaptador desconocido o ausente: muestra todos los que tienen valor', () => {
    expect(umbralesQueActuan('otro', { ...CUATRO, iou: null }).map(([k]) => k)).toEqual(['box', 'text', 'confidence'])
    expect(umbralesQueActuan(null, CUATRO)).toHaveLength(4)
  })

  it('descarta los nulos y tolera umbrales ausentes', () => {
    expect(umbralesQueActuan('grounding_dino', { box: 0.3, text: null })).toEqual([['box', 0.3]])
    expect(umbralesQueActuan('yoloe', undefined)).toEqual([])
  })
})

const json = (body: unknown) =>
  new Response(JSON.stringify(body), { status: 200, headers: { 'Content-Type': 'application/json' } })

/** Responde /api/target con el modelo dado; el resto de los catálogos, vacíos. */
function servir(model: Record<string, unknown>) {
  vi.stubGlobal('fetch', vi.fn((input: RequestInfo | URL) => {
    const url = new URL(String(input), 'http://localhost')
    if (url.pathname === '/api/target') {
      return Promise.resolve(json({ service_url: 'http://mp:8080', healthy: true, ready: true, model }))
    }
    return Promise.resolve(json([]))
  }))
}

afterEach(() => { cleanup(); vi.unstubAllGlobals() })

const montar = () => render(<MemoryRouter initialEntries={['/catalog']}><CatalogPage /></MemoryRouter>)

describe('Catálogos → «Modelo en uso» muestra el perfil limpio', () => {
  it('con YOLOE muestra la confianza y no caja, texto ni solapamiento', async () => {
    servir({ ref: 'yoloe/yoloe-26s', name: 'yoloe', adapter: 'yoloe', device: 'cuda', thresholds: { ...CUATRO, box: 0.35 }, runtime: {} })
    montar()
    expect(await screen.findByText('yoloe/yoloe-26s')).toBeTruthy()
    expect(screen.getByText('Confianza mínima')).toBeTruthy()
    expect(screen.queryByText('Umbral de caja')).toBeNull()
    expect(screen.queryByText('Umbral de texto')).toBeNull()
    expect(screen.queryByText('Solapamiento máximo')).toBeNull()
  })

  it('con Grounding DINO muestra caja, texto y solapamiento, y no la confianza', async () => {
    servir({ ref: 'grounding-dino/gdino-tiny-560', name: 'grounding_dino', adapter: 'grounding_dino', device: 'cuda', thresholds: CUATRO, runtime: {} })
    montar()
    expect(await screen.findByText('grounding-dino/gdino-tiny-560')).toBeTruthy()
    expect(screen.getByText('Umbral de caja')).toBeTruthy()
    expect(screen.getByText('Umbral de texto')).toBeTruthy()
    expect(screen.getByText('Solapamiento máximo')).toBeTruthy()
    expect(screen.queryByText('Confianza mínima')).toBeNull()
  })
})
