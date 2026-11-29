"""CLI del driver de evidencia de la generación 2 (doc 134).

    python -m tools.evidencia lista [--fase F3]
    python -m tools.evidencia verificar [ID|FASE ...]        # sin correr nada
    python -m tools.evidencia correr ID|FASE|todas [...] [--solo a_p1_c02,...] [--reagregar] [--forzar | --enmienda]
    python -m tools.evidencia vivo RT-03 --toma t1 --config 960x540@5 [--unidades 250]
    python -m tools.evidencia descartar RT-04|...|RT-09 <session_id> --motivo "..." --quien NOMBRE
    python -m tools.evidencia calibrar [--sesion ID] [--aceptar --motivo "..." --quien NOMBRE] [--listar]  # encuadre
    python -m tools.evidencia estado [ID|FASE ...]
    python -m tools.evidencia veredicto ID identico|equivalente_con_diferencia|otra_combinacion --motivo "..." --quien NOMBRE [--parcial]
    python -m tools.evidencia indice
    python -m tools.evidencia limpiar-rutas [--simular] [--desde RUTA]   # antes de cada commit
    python -m tools.evidencia revision-ciega pagina|cerrar [--csv RUTA]   # ERR-01, asistida por Claude

En la Victus se invoca con `infra/platform/evidencia.sh` (o `.ps1`), que lo corre dentro del
contenedor de la consola.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import traceback
from pathlib import Path

from . import calibracion, revision_ciega, rutas
from .catalogo import CatalogoInvalido, cargar_catalogo, seleccionar
from .consola import Consola, ConsolaError
from .entorno import detectar, foto
from .familias import FAMILIAS, Contexto
from .familias.figuras import carpeta_cuadros
from .huellas import HuellaInvalida, armar_prompts
from .registro import Carpeta, PreRegistroCambiado, ahora, escribir_json

VEREDICTOS = ("identico", "equivalente_con_diferencia", "otra_combinacion")
SIN_CONSOLA = {"integridad", "analisis", "figuras"}  # no disparan corridas


def _avisar(texto: str) -> None:
    print(texto, flush=True)


class Candado:
    """Un solo driver a la vez sobre `results/gen2/` (dos campañas cruzadas se pisarían)."""

    def __init__(self, ruta: Path) -> None:
        self.ruta = ruta

    def __enter__(self):
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        if self.ruta.is_file():
            try:
                datos = json.loads(self.ruta.read_text())
                os.kill(int(datos["pid"]), 0)
            except (ValueError, KeyError, ProcessLookupError, PermissionError, OSError):
                pass  # candado viejo: el proceso ya no existe
            else:
                raise SystemExit(f"hay otro driver corriendo (pid {datos['pid']} desde {datos.get('desde')}); "
                                 f"si no es así, borrá {self.ruta}")
        self.ruta.write_text(json.dumps({"pid": os.getpid(), "desde": ahora()}))
        return self

    def __exit__(self, *exc):
        try:
            self.ruta.unlink()
        except FileNotFoundError:
            pass


def _contexto(args, catalogo) -> Contexto:
    ent = detectar()
    return Contexto(
        ent=ent,
        consola=Consola(ent.consola_url, avisar=_avisar),
        catalogo=catalogo,
        avisar=_avisar,
        forzar=getattr(args, "forzar", False),
        enmienda=getattr(args, "enmienda", False),
        solo=[s for s in (getattr(args, "solo", "") or "").split(",") if s] or None,
        reagregar=getattr(args, "reagregar", False),
    )


def _estado_prueba(ent, prueba) -> dict:
    carpeta = Carpeta(ent, prueba)
    resultado = carpeta.leer("resultado.json") or {}
    corridas = carpeta.corridas()
    veredicto = resultado.get("veredicto") or {}
    return {
        "id": prueba.id,
        "fase": prueba.fase,
        "familia": prueba.familia,
        "registro": prueba.estado,
        "estado": resultado.get("estado", "sin_correr"),
        "corridas_ok": sum(1 for c in corridas.values() if c.get("estado") == "ok"),
        "corridas": len(corridas),
        "veredicto": (veredicto.get("confirmado") or {}).get("valor") or veredicto.get("propuesto"),
        "confirmado": bool(veredicto.get("confirmado")),
        # solo si pasa: la prueba se volvió a correr después de firmada y la firma es del resultado anterior
        **({"firma_anterior_a_la_corrida": True} if (veredicto.get("confirmado") or {}).get("resultado_firmado") else {}),
    }


def escribir_indice(ent, catalogo) -> Path:
    """`results/gen2/indice.json`: lo que la consola muestra en «Resultados» (doc 135)."""
    filas = []
    for prueba in sorted(catalogo.values(), key=lambda p: (p.fase, p.id)):
        carpeta = Carpeta(ent, prueba)
        resultado = carpeta.leer("resultado.json") or {}
        filas.append({
            **_estado_prueba(ent, prueba),
            "titulo": prueba.titulo,
            "informe": prueba.datos.get("informe") or [],
            "pregunta": prueba.datos.get("pregunta"),
            "gen1": {k: prueba.gen1.get(k) for k in ("result_id", "doc", "relacion") if prueba.gen1.get(k)},
            "resumen": resultado.get("resumen") or [],
            "generado": resultado.get("generado"),
        })
    ruta = ent.resultados / "indice.json"
    escribir_json(ruta, {"schema": "indice.gen2.v1", "generado": ahora(), "pruebas": filas})
    return ruta


def cmd_lista(args) -> int:
    ent = detectar()
    catalogo = cargar_catalogo(ent.catalogo)
    for p in sorted(catalogo.values(), key=lambda p: (p.fase, p.id)):
        if args.fase and p.fase != args.fase:
            continue
        e = _estado_prueba(ent, p)
        marca = "" if p.estado == "activa" else f" [{p.estado}]"
        print(f"{p.fase}  {p.id:8} {p.familia:13} {e['estado']:11} {e['veredicto'] or '':27} {p.titulo}{marca}")
    return 0


def _verificar_prueba(ctx: Contexto, prueba) -> list[str]:
    """Lo que se puede comprobar sin disparar nada: familia, prompts congelados, pattern sets,
    insumos en disco y dependencias."""
    errores = []
    r = prueba.receta
    if prueba.familia not in FAMILIAS:
        errores.append(f"familia sin implementar: {prueba.familia}")
    specs = []
    if isinstance(r.get("medios"), dict) and r["medios"].get("prompts"):
        specs.append(r["medios"]["prompts"])
    if r.get("prompts"):
        specs.append(r["prompts"] if "clases" in r["prompts"] else None)
    if (r.get("eind") or {}).get("prompts"):
        specs.append(r["eind"]["prompts"])
    for spec in filter(None, specs):
        try:
            armar_prompts(spec, ctx.ent.repo)
        except (HuellaInvalida, FileNotFoundError, KeyError) as exc:
            errores.append(f"prompts: {exc}")
    for spec in [r.get("control"), *[v.get("control") for v in r.get("variantes") or []]]:
        if spec and not (ctx.ent.patrones / f"{spec['patrones']}.yaml").is_file():
            errores.append(f"pattern set inexistente: {spec['patrones']}")
    if prueba.familia == "clips" and r.get("tipo", "inferencia") == "inferencia":
        from .herramientas import clips_de, ruta_video  # noqa: PLC0415

        faltan = [c for c in clips_de(ctx.ent, r["clips"]) if not ruta_video(ctx.ent, c).is_file()]
        if faltan:
            errores.append(f"faltan {len(faltan)} videos del banco: {faltan[:5]}")
    for e in r.get("estratos") or []:
        if "imagenes" in e and not (ctx.ent.datasets / e["imagenes"]).is_dir():
            errores.append(f"falta la carpeta de imágenes {e['imagenes']}")
    pendientes = [dep for dep in prueba.depende_de
                  if (Carpeta(ctx.ent, ctx.catalogo[dep]).leer("resultado.json") or {}).get("estado") != "completo"]
    if pendientes:
        errores.append(f"depende de {', '.join(pendientes)}, todavía sin completar (se resuelve al correr la fase)")
    return errores


def cmd_verificar(args) -> int:
    ent = detectar()
    catalogo = cargar_catalogo(ent.catalogo)
    ctx = _contexto(args, catalogo)
    pruebas = seleccionar(catalogo, args.objetivos or ["todas"])
    print(f"modo {ent.modo} · workspace {ent.ws} · consola {ent.consola_url} · "
          f"media ve los datasets en {ent.datasets_medios}")
    malas = 0
    for p in pruebas:
        errores = _verificar_prueba(ctx, p)
        bloqueantes = [e for e in errores if "se resuelve al correr" not in e]
        malas += bool(bloqueantes)
        print(f"  {p.id:8} {'OK' if not bloqueantes else 'FALLA'}")
        for e in errores:
            print(f"           - {e}")
    if ctx.consola.salud():
        objetivo = ctx.consola.objetivo()
        print(f"consola OK · modelo cargado: {(objetivo.get('model') or {}).get('ref')} · listo: {objetivo.get('ready')}")
    else:
        print("⚠ la consola no responde: `correr` no va a poder disparar nada")
    return 1 if malas else 0


def _correr_una(ctx: Contexto, prueba) -> dict:
    carpeta = Carpeta(ctx.ent, prueba)
    carpeta.preparar(forzar=ctx.forzar, enmienda=ctx.enmienda)
    objetivo = None
    try:
        objetivo = ctx.consola.objetivo()
    except (ConsolaError, OSError):
        pass
    carpeta.escribir("entorno.json", foto(ctx.ent, objetivo=objetivo, servicio_gpu=prueba.receta.get("instancia")))
    carpeta.comando(f"python -m tools.evidencia {' '.join(sys.argv[1:])}")
    salida = FAMILIAS[prueba.familia](ctx, prueba, carpeta)
    _anotar_modelo_de_la_prueba(carpeta)
    return salida


def _anotar_modelo_de_la_prueba(carpeta: Carpeta) -> None:
    """La foto del entorno se toma antes de que la prueba active su modelo: su `modelo_cargado` es el que
    había al empezar (en una prueba que cambia de modelo, el de la anterior). Al terminar se deja dicho, y
    se suma el que usaron las corridas (`configuracion.json`), para que nadie lea uno por el otro."""
    entorno = carpeta.leer("entorno.json")
    if not isinstance(entorno, dict):
        return
    cargado = (carpeta.leer("configuracion.json") or {}).get("modelo_cargado")
    entorno["modelo_cargado_es"] = "el que estaba cargado al empezar, antes de activar el de la prueba"
    entorno["modelo_de_la_prueba"] = ((cargado or {}).get("model") or {}).get("ref") if isinstance(cargado, dict) else None
    carpeta.escribir("entorno.json", entorno)


def _correr(args, opciones: dict | None = None) -> int:
    ent = detectar()
    catalogo = cargar_catalogo(ent.catalogo)
    ctx = _contexto(args, catalogo)
    if opciones:
        ctx.opciones.update(opciones)
    pruebas = seleccionar(catalogo, args.objetivos)
    if any(p.familia not in SIN_CONSOLA for p in pruebas) and not ctx.consola.salud():
        print(f"la consola no responde en {ent.consola_url}", file=sys.stderr)
        return 2
    fallas = 0
    with Candado(ent.resultados / ".driver.lock"):
        for prueba in pruebas:
            _avisar(f"== {prueba.id} — {prueba.titulo}")
            try:
                salida = _correr_una(ctx, prueba)
                _avisar(f"   {prueba.id}: {json.dumps(salida, ensure_ascii=False)}")
                if salida.get("estado") != "completo":
                    fallas += 1
            except PreRegistroCambiado as exc:
                _avisar(f"   {prueba.id}: {exc}")
                fallas += 1
            except Exception as exc:  # noqa: BLE001 - una prueba rota no frena a las demás
                fallas += 1
                _avisar(f"   {prueba.id}: ERROR {type(exc).__name__}: {exc}")
                carpeta = Carpeta(ent, prueba)
                carpeta.comando(f"ERROR {type(exc).__name__}: {exc}")
                (carpeta.dir / "logs").mkdir(parents=True, exist_ok=True)
                (carpeta.dir / "logs" / "ultimo_error.txt").write_text(traceback.format_exc(), encoding="utf-8")
                if getattr(args, "parar", False):
                    break
            finally:
                escribir_indice(ent, catalogo)
    return 1 if fallas else 0


def cmd_correr(args) -> int:
    return _correr(args)


def cmd_vivo(args) -> int:
    args.objetivos = [args.prueba]
    return _correr(args, {"toma": args.toma, "config": args.config, "unidades": args.unidades,
                          "sin_reinicio": args.sin_reinicio})


def cmd_estado(args) -> int:
    ent = detectar()
    catalogo = cargar_catalogo(ent.catalogo)
    for p in seleccionar(catalogo, args.objetivos or ["todas"]):
        e = _estado_prueba(ent, p)
        conf = " (confirmado)" if e["confirmado"] else ""
        if e.get("firma_anterior_a_la_corrida"):
            conf = " (confirmado sobre el resultado anterior: volver a firmar)"
        print(f"{p.fase}  {p.id:8} {e['estado']:11} corridas {e['corridas_ok']}/{e['corridas']:<4} "
              f"veredicto: {e['veredicto'] or '—'}{conf}")
    return 0


def _faltante(resultado: dict) -> dict:
    """Lo que una prueba `parcial` no tiene: configuraciones, escenas o tomas pre-registradas que no
    se corrieron. Es lo que `veredicto --parcial` deja escrito en `confirmado.faltante`."""
    m = resultado.get("metricas") or {}
    faltante = {}
    if resultado.get("configs_sin_tomas"):
        faltante["configs_sin_tomas"] = resultado["configs_sin_tomas"]
    if m.get("escenas_sin_tomas"):
        faltante["escenas_sin_tomas"] = m["escenas_sin_tomas"]
    faltan = {e: n for e, n in (m.get("faltan_tomas") or {}).items() if n}
    for nombre, s in (m.get("por_stream") or {}).items():
        faltan.update({f"{nombre}:{e}": n for e, n in (s.get("faltan_tomas") or {}).items() if n})
    if faltan:
        faltante["faltan_tomas"] = faltan
    return faltante


def _relecturas_fallidas(resultado: dict) -> list[str]:
    m = resultado.get("metricas") or {}
    fallidas = list(m.get("relecturas_fallidas") or [])
    for s in (m.get("por_stream") or {}).values():
        fallidas += list(s.get("relecturas_fallidas") or [])
    return fallidas


def cmd_veredicto(args) -> int:
    ent = detectar()
    catalogo = cargar_catalogo(ent.catalogo)
    if args.prueba not in catalogo:
        raise SystemExit(f"no existe la prueba {args.prueba}")
    carpeta = Carpeta(ent, catalogo[args.prueba])
    resultado = carpeta.leer("resultado.json")
    if not resultado:
        raise SystemExit(f"{args.prueba} no corrió: no hay veredicto que confirmar")
    parcial = resultado.get("estado") != "completo"
    confirmado = {"valor": args.valor, "motivo": args.motivo, "quien": args.quien, "fecha": ahora()}
    if parcial:
        # Una prueba parcial se firma solo a propósito (`--parcial`): cuando lo que falta no se va a
        # correr y el motivo dice por qué (doc 134 §13.17). Una relectura fallida no es eso: se
        # corrige y se vuelve a correr.
        fallidas = _relecturas_fallidas(resultado)
        if fallidas:
            raise SystemExit(f"{args.prueba}: la relectura por sujeto falló en {len(fallidas)} tomas "
                             f"({', '.join(fallidas[:3])}): eso se corrige y se vuelve a correr, no se firma")
        faltante = _faltante(resultado)
        if not args.parcial:
            raise SystemExit(f"{args.prueba} está {resultado.get('estado')!r} (falta: {faltante or 'sin detalle'}): "
                             "no hay veredicto que confirmar. Si lo que falta no se va a correr, "
                             "`--parcial` con el motivo (doc 134 §13.17)")
        confirmado.update({"parcial": True, "faltante": faltante})
    resultado.setdefault("veredicto", {})["confirmado"] = confirmado
    carpeta.escribir("resultado.json", resultado)
    carpeta.comando(f"veredicto confirmado{' (prueba parcial)' if parcial else ''}: "
                    f"{args.valor} ({args.quien}): {args.motivo}")
    escribir_indice(ent, catalogo)
    print(f"{args.prueba}: veredicto {args.valor} confirmado por {args.quien}"
          + (" (prueba parcial)" if parcial else ""))
    return 0


def cmd_descartar(args) -> int:
    """Una toma que falló por algo ajeno a lo que se mide (alguien cruzó el cuadro, se cortó la
    cámara) se saca del agregado — con motivo y firma, y queda listada como no evaluable."""
    ent = detectar()
    catalogo = cargar_catalogo(ent.catalogo)
    carpeta = Carpeta(ent, catalogo[args.prueba])
    descartes = carpeta.leer("descartes.json") or {}
    descartes[args.session_id] = {"motivo": args.motivo, "quien": args.quien, "fecha": ahora()}
    carpeta.escribir("descartes.json", descartes)
    carpeta.comando(f"descartar {args.session_id} ({args.quien}): {args.motivo}")
    print(f"{args.prueba}: {args.session_id} descartada; volvé a correr `correr {args.prueba}` para re-agregar")
    return 0


def cmd_limpiar_rutas(args) -> int:
    """Antes de cada commit de `results/gen2/`: el workspace sale de todas las rutas (rutas.py)."""
    ent = detectar()
    informe = rutas.limpiar(ent.resultados, args.desde or str(ent.ws), simular=args.simular)
    print(f"{informe['reemplazos']} reemplazos en {informe['archivos']} archivos")
    for clave, texto in (("rotos", "dejarían de parsear"), ("restos", "siguen nombrando al usuario"),
                         ("binarios", "binarios con la ruta o el usuario")):
        for rel in informe[clave]:
            print(f"  ⚠ {texto}: {rel}")
    if informe["rotos"] or informe["restos"] or informe["binarios"]:
        print("no se escribió nada", file=sys.stderr)
        return 1
    print("escrito; constancia en _registro/limpieza_rutas.json" if informe["escrito"]
          else "simulado: no se escribió nada" if args.simular else "nada que limpiar")
    return 0


def cmd_revision_ciega(args) -> int:
    """La revisión ciega de ERR-01 asistida por Claude (revision_ciega.py)."""
    ent = detectar()
    carpeta = carpeta_cuadros(Contexto(ent=ent, consola=None, catalogo={}), "VIS-01")
    if not (carpeta / revision_ciega.CSV_CIEGO).is_file():
        raise SystemExit(f"no está {carpeta / revision_ciega.CSV_CIEGO}: primero `correr VIS-01`")
    try:
        if args.accion == "pagina":
            ruta, cuadros, propuestas = revision_ciega.pagina(carpeta)
            print(f"{ruta}: {cuadros} cuadros, {propuestas} con propuesta de Claude")
            print("abrila con doble clic desde el Explorador (defensa/figuras/VIS-01/revision.html)")
            return 0
        destino = Carpeta(ent, cargar_catalogo(ent.catalogo)["ERR-01"]).dir / "revision_humana.csv"
        completo = Path(args.csv) if args.csv else carpeta / revision_ciega.COMPLETO
        informe = revision_ciega.cerrar(carpeta, completo, destino)
    except revision_ciega.RevisionInvalida as exc:
        print(f"revisión inválida: {exc}", file=sys.stderr)
        return 1
    print(f"{informe['cuadros']} cuadros confirmados ({informe['con_propuesta_ia']} con propuesta de Claude, "
          f"{informe['cambios_de_la_persona']} cambiados por la persona) → {informe['destino']}")
    print("ahora: correr ERR-01")
    return 0


def cmd_calibrar(args) -> int:
    """La calibración de encuadre (calibracion.py, doc 134 §13.19): mide la última sesión `CAL` (o
    la pedida) contra los criterios pre-registrados, deja la constancia en
    `results/gen2/_calibraciones/` y la vigente de su cámara. Sale 0 si el encuadre sirve para
    lanzar tomas (pasó, o se aceptó con motivo y firma)."""
    ent = detectar()
    spec = calibracion.cargar_spec(ent.repo)
    sesiones_dir = Path(args.sesiones) if args.sesiones else ent.repo / "defensa" / "sesiones"
    sesiones = calibracion.sesiones_cal(sesiones_dir)
    if args.listar:
        vigente = calibracion.leer_vigente(ent)
        for plugin, r in sorted((vigente.get("por_camara") or {}).items()):
            sirve, detalle = calibracion.vigencia(r, spec)
            print(f"{plugin:8} {r.get('session_id')}  ok={r.get('ok')} aceptada={r.get('aceptada')}  "
                  f"→ {'sirve' if sirve else 'NO sirve'}: {detalle}")
        print(f"sesiones de calibración en {sesiones_dir}: {len(sesiones)}")
        return 0
    if args.sesion:
        sesion = next((s for s in sesiones if s.get("session_id") == args.sesion), None)
        if sesion is None:
            raise SystemExit(f"no hay una sesión de calibración {args.sesion!r} en {sesiones_dir}")
    elif sesiones:
        sesion = sesiones[-1]
    else:
        raise SystemExit(f"no hay ninguna sesión de calibración en {sesiones_dir} "
                         "(rodaje.ps1 -Calibrar -Altura <m>)")
    if sesion.get("fase") != "done":
        raise SystemExit(f"{sesion.get('session_id')} terminó en {sesion.get('fase')!r}: repetir la calibración")
    try:
        evaluacion = calibracion.evaluar(ent, sesion, spec)
    except calibracion.CalibracionInvalida as exc:
        print(f"calibración inválida: {exc}", file=sys.stderr)
        return 1
    if args.aceptar:
        if not args.motivo or not args.quien:
            raise SystemExit("--aceptar pide --motivo y --quien (queda firmado en la constancia)")
        if evaluacion["ok"]:
            print("la calibración pasó: no hace falta aceptarla")
        else:
            evaluacion["aceptada"] = {"motivo": args.motivo, "quien": args.quien, "fecha": ahora()}
    ruta = calibracion.guardar(ent, evaluacion)
    print(calibracion.informe(evaluacion))
    print(f"constancia: {ruta}\nvigente ({evaluacion['camara']['plugin']}): {ruta.parent / calibracion.VIGENTE}")
    return 0 if (evaluacion["ok"] or evaluacion.get("aceptada")) else 1


def cmd_indice(_args) -> int:
    ent = detectar()
    print(escribir_indice(ent, cargar_catalogo(ent.catalogo)))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m tools.evidencia", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("lista")
    p.add_argument("--fase")
    p.set_defaults(f=cmd_lista)
    p = sub.add_parser("verificar")
    p.add_argument("objetivos", nargs="*")
    p.set_defaults(f=cmd_verificar)
    p = sub.add_parser("correr")
    p.add_argument("objetivos", nargs="+", help="IDs (ALR-01), fases (F3) o 'todas'")
    p.add_argument("--solo", help="subconjunto de claves (clips, estratos, trabajos) separadas por coma")
    p.add_argument("--reagregar", action="store_true", help="no dispara corridas: re-agrega lo que ya existe")
    p.add_argument("--forzar", action="store_true", help="archiva la carpeta si el pre-registro cambió")
    p.add_argument("--enmienda", action="store_true",
                   help="el pre-registro cambió solo en una lectura derivada (variantes, relectura por "
                        "sujeto): archiva lo que había dado y rehace solo eso")
    p.add_argument("--parar", action="store_true", help="frena en la primera prueba que falle")
    p.set_defaults(f=cmd_correr)
    p = sub.add_parser("vivo", help="una toma de latencia con la OAK-D (RT-03); el rodaje (RT-04) va por rodaje.ps1")
    p.add_argument("prueba", choices=["RT-03"])
    p.add_argument("--toma", required=True)
    p.add_argument("--config", required=True)
    p.add_argument("--unidades", type=int)
    p.add_argument("--sin-reinicio", action="store_true", help="nativo: el media-plane ya se reinició a mano")
    p.add_argument("--forzar", action="store_true")
    p.set_defaults(f=cmd_vivo)
    p = sub.add_parser("estado")
    p.add_argument("objetivos", nargs="*")
    p.set_defaults(f=cmd_estado)
    p = sub.add_parser("veredicto")
    p.add_argument("prueba")
    p.add_argument("valor", choices=VEREDICTOS)
    p.add_argument("--motivo", required=True)
    p.add_argument("--quien", required=True)
    p.add_argument("--parcial", action="store_true",
                   help="firma una prueba parcial: lo que falta no se va a correr y el motivo dice por qué "
                        "(queda en confirmado.faltante; doc 134 §13.17)")
    p.set_defaults(f=cmd_veredicto)
    p = sub.add_parser("indice")
    p.set_defaults(f=cmd_indice)
    p = sub.add_parser("limpiar-rutas", help="antes de commitear results/gen2/: el workspace pasa a $EOVRT_WORKSPACE")
    p.add_argument("--desde", help="la ruta a reemplazar (default: el workspace de esta máquina)")
    p.add_argument("--simular", action="store_true", help="informa sin escribir")
    p.set_defaults(f=cmd_limpiar_rutas)
    p = sub.add_parser("revision-ciega", help="la revisión ciega de ERR-01 asistida por Claude: página y cierre")
    p.add_argument("accion", choices=["pagina", "cerrar"])
    p.add_argument("--csv", help="cerrar: el CSV que bajó la página (default: defensa/figuras/VIS-01/"
                                 "revision_ciega_completa.csv)")
    p.set_defaults(f=cmd_revision_ciega)
    p = sub.add_parser("descartar", help="saca una toma del rodaje en vivo (RT-04 a RT-09) del agregado, con motivo")
    p.add_argument("prueba", choices=["RT-04", "RT-05", "RT-06", "RT-07", "RT-08", "RT-09"])
    p.add_argument("session_id")
    p.add_argument("--motivo", required=True)
    p.add_argument("--quien", required=True)
    p.set_defaults(f=cmd_descartar)
    p = sub.add_parser("calibrar", help="la calibración de encuadre: mide la última sesión CAL contra "
                                        "experiments/demo_defensa/calibracion.json y deja la vigente por cámara")
    p.add_argument("--sesion", help="una sesión CAL en particular (default: la última)")
    p.add_argument("--aceptar", action="store_true",
                   help="acepta una calibración que NO pasó, con --motivo y --quien (p. ej. el control del encuadre "
                        "del 11-01 en RT-09): las tomas quedan marcadas con encuadre no_ok")
    p.add_argument("--motivo")
    p.add_argument("--quien")
    p.add_argument("--listar", action="store_true", help="las vigentes por cámara, sin medir nada")
    p.add_argument("--sesiones", help=argparse.SUPPRESS)  # otra carpeta de sesiones (tests)
    p.set_defaults(f=cmd_calibrar)
    args = ap.parse_args(argv)
    try:
        return args.f(args)
    except CatalogoInvalido as exc:
        print(f"catálogo inválido: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
