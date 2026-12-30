import { useEffect, useRef, useState, type ReactNode } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { NAV_GROUPS, destinoActivo, type NavItem } from '../nav'
import { Dialog, IconClose, IconExpand, IconMenu, enfocarCuandoAparezca } from './ui'
import { IconTema } from './ui/icons'
import Breadcrumbs from './Breadcrumbs'
import { GlosarioProvider } from './Glosario'
import TargetBadge from './TargetBadge'
import LiveRunPill from './LiveRunPill'
import { PARAM_PROYECTAR, esProyeccion } from './demo/proyeccion'
import { useServiceHealth, type ServiceHealth, type ServiceStatus } from '../api/queries/platform'
import { useTema } from '../tema'

const COLLAPSE_KEY = 'eovrt-sidebar-collapsed'
/** Desde acá la barra lateral es persistente; debajo pasa a cajón. */
export const DESKTOP_QUERY = '(min-width: 1024px)'

/** `matchMedia` como estado. Sin `matchMedia` (jsdom) se asume escritorio:
 *  es el modo en que todos los destinos están en el DOM sin abrir nada. */
function useMediaQuery(query: string): boolean {
  const leer = () =>
    typeof window !== 'undefined' && typeof window.matchMedia === 'function'
      ? window.matchMedia(query).matches
      : true
  const [coincide, setCoincide] = useState(leer)
  useEffect(() => {
    if (typeof window.matchMedia !== 'function') return
    const mql = window.matchMedia(query)
    const cambio = () => setCoincide(mql.matches)
    cambio()
    if (typeof mql.addEventListener === 'function') {
      mql.addEventListener('change', cambio)
      return () => mql.removeEventListener('change', cambio)
    }
    mql.addListener(cambio)
    return () => mql.removeListener(cambio)
  }, [query])
  return coincide
}

const statusText = (s: ServiceStatus) =>
  s === 'ok' ? 'operativo' : s === 'down' ? 'sin respuesta' : 'verificando…'

const enfocarEncabezado = () => enfocarCuandoAparezca('#contenido h1')

/** Un servicio en la barra: el nombre del informe completo en el `title` y en el lector de pantalla; `corto`, si no
 *  entra en los 214 px de la barra («Módulo de distribución» se cortaba en «Módulo de distrib…»). */
function Servicio({ nombre, corto, puerto, estado }: { nombre: string; corto?: string; puerto: string; estado: ServiceStatus }) {
  const tip = `${nombre} — ${statusText(estado)}`
  return (
    <div className="eo-service" title={tip}>
      <span
        className={`eo-service__dot eo-service__dot--${estado}`}
        aria-hidden="true"
        style={{
          background: estado === 'ok' ? 'var(--ok)' : estado === 'down' ? 'var(--er)' : 'var(--nt)',
        }}
      />
      <span className="eo-service__label">{corto ?? nombre}</span>
      <code>{puerto}</code>
      <span className={estado === 'down' ? 'eo-service__state eo-service__state--down' : 'eo-service__state'}>
        <span className="eo-sr">{nombre}: </span>
        {statusText(estado)}
      </span>
      <span className="eo-tip" aria-hidden="true" data-tip={tip} />
    </div>
  )
}

/** El selector de tema (plan §10): el claro es el de por defecto; el botón activa el oscuro y
 *  la elección queda recordada en este navegador. */
function SelectorTema() {
  const [tema, elegir] = useTema()
  const oscuro = tema === 'oscuro'
  return (
    <button
      type="button"
      className="eo-sidebar__tema"
      aria-pressed={oscuro}
      onClick={() => elegir(oscuro ? 'claro' : 'oscuro')}
    >
      <IconTema />
      <span>Tema oscuro</span>
      <span className="eo-tip" aria-hidden="true" data-tip="Tema oscuro" />
    </button>
  )
}

/** La búsqueda con el modo presentación prendido o apagado (plan §7.3: `?proyectar=1`, tecla P). */
function conPresentacion(search: string, prender: boolean): string {
  const params = new URLSearchParams(search)
  if (prender) params.set(PARAM_PROYECTAR, '1')
  else params.delete(PARAM_PROYECTAR)
  const query = params.toString()
  return query ? `?${query}` : ''
}

/** Una tecla escrita en un campo no es un atajo. */
function escribiendo(destino: EventTarget | null): boolean {
  const el = destino as HTMLElement | null
  return Boolean(el && (el.isContentEditable || ['INPUT', 'TEXTAREA', 'SELECT'].includes(el.tagName)))
}

/** Entra al modo presentación (plan §7.3): sin barra lateral y con letra grande, en cualquier pantalla. */
function BotonPresentacion() {
  const { pathname, search } = useLocation()
  return (
    <Link className="eo-sidebar__tema" to={`${pathname}${conPresentacion(search, true)}`}>
      <IconExpand />
      <span>Modo presentación <kbd>P</kbd></span>
      <span className="eo-tip" aria-hidden="true" data-tip="Modo presentación" />
    </Link>
  )
}

/** El modo presentación: la pantalla sin la barra lateral, con letra grande y una franja con los destinos
 *  de «Demostrar», que conservan el modo. Sigue el tema elegido (el claro por defecto). */
function Presentacion({ children }: { children: ReactNode }) {
  const { pathname, search } = useLocation()
  const demostrar = NAV_GROUPS.find((g) => g.title === 'Demostrar')?.items ?? []
  return (
    <div className="eo-presentacion">
      <nav className="eo-presentacion__nav" aria-label="Demostrar">
        <b className="eo-presentacion__marca">E-OVRT-VDP</b>
        {demostrar.map((item) => (
          <Link key={item.to} to={`${item.to}${conPresentacion('', true)}`}
            aria-current={destinoActivo(item, pathname) ? 'page' : undefined}>
            {item.label}
          </Link>
        ))}
        <Link className="eo-presentacion__salir" to={`${pathname}${conPresentacion(search, false)}`}>
          Volver a la consola <kbd>P</kbd>
        </Link>
      </nav>
      <main className="eo-content eo-presentacion__contenido" id="contenido">{children}</main>
    </div>
  )
}

/** Un destino de la barra: icono, nombre y, colapsada, su tooltip. */
function Destino({ item, onNavigate }: { item: NavItem; onNavigate: () => void }) {
  const { pathname } = useLocation()
  const Icon = item.icon
  const activo = destinoActivo(item, pathname)
  return (
    <Link
      to={item.to}
      /* El nombre accesible es el completo aunque se muestre la
         etiqueta corta: el contenido visible ganaría si no. */
      aria-label={item.label}
      aria-current={activo ? 'page' : undefined}
      onClick={onNavigate}
      className={activo ? 'eo-sidebar__link eo-sidebar__link--active' : 'eo-sidebar__link'}
    >
      {Icon && <Icon />}
      <span className="eo-sidebar__link-label">{item.short ?? item.label}</span>
      <span className="eo-tip" aria-hidden="true" data-tip={item.label} />
    </Link>
  )
}

/** El contenido de la navegación: el mismo en la barra persistente y en el
 *  cajón, con el mismo orden y los mismos destinos (plan de la consola, §3):
 *  Evidencia, Demostrar y, al pie, el Archivo. */
function Navegacion({
  archive,
  health,
  onNavigate,
}: {
  archive: boolean
  health: ServiceHealth
  onNavigate: () => void
}) {
  return (
    <>
      <nav className="eo-sidebar__nav" aria-label="Secciones">
        {NAV_GROUPS.map((group) => (
          <div key={group.title} className="eo-sidebar__group" role="group" aria-label={group.title}>
            <span className="eo-sidebar__group-title" aria-hidden="true">{group.title}</span>
            <div className="eo-sidebar__group-items">
              {group.items.map((item) => <Destino key={item.to} item={item} onNavigate={onNavigate} />)}
            </div>
          </div>
        ))}
        {/* «Cómo leer» y el Archivo no van en la barra (revisión del 2026-11-19): la barra es evidencia y demostración.
            Los dos están al pie del Inicio. */}
      </nav>
      {!archive && <LiveRunPill onNavigate={onNavigate} />}
      {archive ? (
        <div className="eo-sidebar__services">Archivo local · servicios no consultados</div>
      ) : (
        <div className="eo-sidebar__services" role="group" aria-label="Estado de los servicios">
          <Servicio nombre="Plano de medios" puerto=":8080" estado={health.media} />
          <Servicio nombre="Plano de control" puerto=":8081" estado={health.control} />
          <Servicio nombre="Módulo de distribución" corto="Distribución" puerto=":8082" estado={health.distribution} />
        </div>
      )}
      <SelectorTema />
      <BotonPresentacion />
    </>
  )
}

export default function Shell({ children }: { children: ReactNode }) {
  const { pathname, search } = useLocation()
  const archive = pathname === '/evidencia' || pathname.startsWith('/evidencia/')
  // La demo en vivo vive dentro de la consola; solo su modo proyección
  // (`?proyectar=1`, tecla P) va a pantalla completa, sin el armazón y sin ninguna
  // consulta global (spec 2026-10-23 §6.5; ✎ 2026-10-31, components/demo/proyeccion.ts).
  const presentando = esProyeccion(search)
  const enDemo = pathname === '/demo' || pathname.startsWith('/demo/')
  const demo = enDemo && presentando
  const navigate = useNavigate()
  const desktop = useMediaQuery(DESKTOP_QUERY)
  const [open, setOpen] = useState(false)
  // Al cerrar por navegación el foco va al encabezado del destino, no de
  // vuelta al botón de menú.
  const [restaurarFoco, setRestaurarFoco] = useState(true)
  const [collapsed, setCollapsed] = useState(() => localStorage.getItem(COLLAPSE_KEY) === '1')
  const health = useServiceHealth(!archive && !presentando)
  const menuRef = useRef<HTMLButtonElement>(null)

  useEffect(() => {
    localStorage.setItem(COLLAPSE_KEY, collapsed ? '1' : '0')
  }, [collapsed])

  // Al pasar a escritorio no puede quedar un cajón abierto con el fondo inerte.
  useEffect(() => {
    if (desktop) setOpen(false)
  }, [desktop])

  const abrirCajon = () => {
    setRestaurarFoco(true)
    setOpen(true)
  }
  const cerrarCajon = () => {
    setRestaurarFoco(true)
    setOpen(false)
  }
  const alNavegar = () => {
    if (!open) return
    setRestaurarFoco(false)
    setOpen(false)
    enfocarEncabezado()
  }

  // La tecla P entra y sale del modo presentación en cualquier pantalla; la demo tiene la suya.
  useEffect(() => {
    if (enDemo) return
    const alPulsar = (e: KeyboardEvent) => {
      if (e.key.toLowerCase() !== 'p' || e.ctrlKey || e.metaKey || e.altKey || escribiendo(e.target)) return
      e.preventDefault()
      navigate(`${pathname}${conPresentacion(search, !presentando)}`, { replace: true })
    }
    window.addEventListener('keydown', alPulsar)
    return () => window.removeEventListener('keydown', alPulsar)
  }, [enDemo, navigate, pathname, search, presentando])

  if (demo) return <GlosarioProvider>{children}</GlosarioProvider>
  if (presentando) return <GlosarioProvider><Presentacion>{children}</Presentacion></GlosarioProvider>

  return (
    <div className={desktop ? 'eo-shell eo-shell--desktop' : 'eo-shell eo-shell--compact'}>
      {/* Primera parada de Tab: evita recorrer toda la navegación en cada
          pantalla. Es un botón y no un enlace a #contenido porque el hash es
          del router. */}
      <button type="button" className="eo-skip" onClick={enfocarEncabezado}>
        Saltar al contenido
      </button>
      {desktop ? (
        <aside
          className={collapsed ? 'eo-sidebar eo-sidebar--collapsed' : 'eo-sidebar'}
          aria-label="Navegación principal"
        >
          <div className="eo-sidebar__brand">
            <b>E-OVRT-VDP</b>
            <span className="eo-sidebar__brand-sub">consola</span>
            <button
              type="button"
              className="eo-sidebar__collapse"
              aria-label={collapsed ? 'Expandir barra lateral' : 'Colapsar barra lateral'}
              aria-pressed={collapsed}
              onClick={() => setCollapsed((c) => !c)}
            >
              <svg width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="1.4" aria-hidden="true">
                <rect x="1.8" y="2.8" width="12.4" height="10.4" rx="1.6" />
                <path d="M6.4 2.8v10.4" />
              </svg>
            </button>
          </div>
          <Navegacion archive={archive} health={health} onNavigate={() => undefined} />
        </aside>
      ) : null}
      <div className="eo-main">
        {/* La barra superior es exclusiva del modo compacto: ahí la lateral es
            un cajón y esto es lo único que queda para navegar. */}
        {!desktop ? (
          <header className="eo-topbar">
            <button
              ref={menuRef}
              type="button"
              className="eo-topbar__menu"
              aria-label="Abrir navegación"
              aria-haspopup="dialog"
              aria-expanded={open}
              onClick={abrirCajon}
            >
              <IconMenu />
            </button>
            <b className="eo-topbar__brand">E-OVRT-VDP</b>
          </header>
        ) : null}
        <main className="eo-content" id="contenido">
          {/* Las migas viven en el contenido: acompañan a la pantalla. El
              estado de la instancia va en su propio contenedor, a la derecha. */}
          <div className="eo-crumbsbar">
            <div className="eo-crumbsbar__trail">
              <Breadcrumbs />
            </div>
            {!archive && (
              <div className="eo-crumbsbar__status">
                <TargetBadge />
              </div>
            )}
          </div>
          {/* El vocabulario compartido de la consola. No pide nada hasta que
              una pantalla monta su primer término marcado. */}
          <GlosarioProvider>{children}</GlosarioProvider>
        </main>
      </div>
      {!desktop ? (
        <Dialog
          open={open}
          onClose={cerrarCajon}
          label="Navegación principal"
          className="eo-drawer"
          restoreFocus={restaurarFoco}
        >
          {open && (
            <aside className="eo-sidebar eo-sidebar--drawer" aria-label="Navegación principal">
              <div className="eo-sidebar__brand">
                <b>E-OVRT-VDP</b>
                <span className="eo-sidebar__brand-sub">consola</span>
                <button
                  type="button"
                  className="eo-btn eo-btn--ghost eo-btn--icon eo-drawer__close"
                  aria-label="Cerrar navegación"
                  onClick={cerrarCajon}
                >
                  <IconClose />
                </button>
              </div>
              <Navegacion archive={archive} health={health} onNavigate={alNavegar} />
            </aside>
          )}
        </Dialog>
      ) : null}
    </div>
  )
}
