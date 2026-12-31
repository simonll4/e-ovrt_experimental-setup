"""Páginas de lectura de los resultados finales, armadas desde la evidencia.

    .venv/bin/python -m tools.paginas_resultados              escribe las páginas
    .venv/bin/python -m tools.paginas_resultados --comprobar  termina con 1 si alguna quedó vieja
    .venv/bin/python -m tools.paginas_resultados --registro   relee de git cuándo se escribió cada prueba

Escribe `results/README.md`, `results/preguntas/<pregunta>.md`, `results/tablas/`, y un README en cada carpeta de
`results/gen2/`. La evidencia solo se lee: toda cifra sale de `results/gen2/` por el mismo camino que usa la consola, y el
texto humano está en `textos.yaml`, con marcadores en lugar de números.

Un marcador es `{clave|formato}`: la clave de una cifra de la prueba de la página. Con prefijo toma la de otra lectura
(`{sujeto:f1|3}`), la de otra prueba (`{ALR-01:f1|3}`) o la de otra lectura de otra prueba (`{ALR-10/sujeto:f1|3}`).
`{campana:pruebas}` es una cuenta de toda la campaña. `{a+b}` suma. El formato es la cantidad de decimales, `%` (porcentaje) o `+3` (con signo).

Un enlace es `[[destino|texto]]`, con destino a una prueba (`[[ALR-01]]`), a una pregunta (`[[obra-real|por qué]]`) o a un
archivo del repositorio, desde su raíz (`[[infra/platform/README.md|el despliegue]]`).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
from collections import Counter
from csv import DictReader
from pathlib import Path
from typing import Any

from .comun import GEN2, RAIZ, fecha_llana, formatear, leer_json, leer_yaml, momento, tabla
from .configuracion import Configuraciones, por_clip

AQUI = Path(__file__).resolve().parent
GITHUB = "https://github.com/simonll4/e-ovrt-vdp-experimental-setup"
AVISO = (
    "<!-- Página generada desde la evidencia con `python -m tools.paginas_resultados`. "
    "El texto se edita en tools/paginas_resultados/textos.yaml; las cifras salen de results/gen2/. -->"
)
MARCADOR = re.compile(
    r"\{(?:(?P<id>[A-Z]+-\d{2})(?:/(?P<lec>[a-z0-9_]+))?:|(?P<propia>[a-z0-9_]+):)?(?P<clave>[^{}|]+)(?:\|(?P<fmt>[^{}]+))?\}"
)
ENLACE = re.compile(r"\[\[(?P<destino>[^\]|]+)(?:\|(?P<texto>[^\]]+))?\]\]")
PRUEBA = re.compile(r"[A-Z]+-\d{2}")
CLAVE = {"CR-01": "cr01", "CR-02": "cr02"}
FALTA = {"CR-01": "la falta de casco", "CR-02": "la falta de chaleco"}


# ---------------------------------------------------------------- lectura de la evidencia


class Evidencia:
    def __init__(self) -> None:
        sys.path.insert(0, str(RAIZ / "webconsole" / "backend" / "src"))
        from eovrt_webconsole.gen2 import Gen2
        from eovrt_webconsole.preguntas import Preguntas

        gen2 = Gen2(RAIZ)
        self.pruebas: dict[str, dict] = {p["id"]: gen2.prueba(p["id"]) for p in gen2.pruebas()}
        vista = Preguntas(RAIZ, gen2).vista()
        if vista["errores"]:
            raise SystemExit(f"preguntas.yaml no resuelve: {vista['errores']}")
        self.preguntas: dict[str, dict] = {q["id"]: q for q in vista["preguntas"]}
        self.pie = vista["pie"]
        self.textos = leer_yaml(AQUI / "textos.yaml")
        self.registro = leer_json(AQUI / "registro_previo.json")
        self._extras: dict[tuple[str, str | None], dict] = {}
        self.configuraciones = Configuraciones(self)
        clases = Counter(self.clase(i) for i in self.pruebas)
        parciales = [i for i in self.pruebas if self.es_parcial(i)]
        self.campana = {"pruebas": len(self.pruebas), "completas": len(self.pruebas) - len(parciales), "parciales": len(parciales),
                        "repeticiones": clases["repetición"], "nuevas": clases["medición nueva"],
                        "v06_falsas": leer_json(GEN2 / "ALR-08" / "evals" / "eval_v06_c01.json")["unexpected_alerts_count"]}

    def es_parcial(self, id_: str) -> bool:
        return bool(self.pruebas[id_]["veredicto"]["confirmado"].get("parcial"))

    def de_la_pregunta(self, qid: str) -> list[str]:
        """Las pruebas de una pregunta, en el orden en que están escritas en textos.yaml."""
        return [i for i in self.textos["pruebas"] if self.pruebas[i]["pregunta_consola"] == qid]

    def nombres_de_lecturas(self, id_: str) -> dict[str | None, str]:
        """La lectura principal (None) y las otras, dichas como en las tablas."""
        t, control = self.textos["lecturas"], self.configuraciones.receta[id_].get("control") or {}
        principal = "Siguiendo a cada persona" if control.get("track_persons") else "Mirando la escena"
        otras = [x["nombre"] for x in self.pruebas[id_]["lecturas"] or []] or [x[0] for x in self.configuraciones.lecturas(id_) if x[0]]
        return {None: t.get(f"{id_}.principal", principal)} | {n: t[n] for n in otras}

    def clase(self, id_: str) -> str:
        """«repetición» si ya había un valor con que compararla; si no, «medición nueva»."""
        return self.textos["clase"][self.pruebas[id_]["veredicto"]["confirmado"]["valor"]]

    # -- cifras de una lectura

    def carpeta(self, id_: str, lectura: str | None = None) -> Path:
        return GEN2 / id_ / "variantes" / lectura if lectura else GEN2 / id_

    def cifras(self, id_: str, lectura: str | None = None) -> dict[str, Any]:
        prueba = self.pruebas[id_]
        if lectura is None:
            filas = prueba["resumen"]
        else:
            filas = next(x["resumen"] for x in prueba["lecturas"] if x["nombre"] == lectura)
        return {f["clave"]: f["valor"] for f in filas} | self.extras(id_, lectura)

    def extras(self, id_: str, lectura: str | None = None) -> dict[str, Any]:
        """Cuentas chicas sobre los archivos de la prueba que el resumen no trae: clips, minutos, tomas."""
        if (id_, lectura) in self._extras:
            return self._extras[id_, lectura]
        e: dict[str, Any] = {}
        evals = self.carpeta(id_, lectura) / "evals"
        por_clip = [leer_json(p) for p in sorted(evals.glob("eval_*.json"))]
        if por_clip and "unexpected_alerts" in por_clip[0]:
            negativos = [d for d in por_clip if not d["expected_alerts_count"]]
            aciertos = aciertos_por_condicion(por_clip)
            por_condicion = leer_json(self.carpeta(id_, lectura) / "metrics.json")["by_condition"]
            e |= {
                "clips": len(por_clip),
                "clips_neg": len(negativos),
                "minutos_neg": sum(d["observed_duration_ms"] for d in negativos) / 60000,
                "perdidos": sum(d["missed_alerts_count"] for d in por_clip),
                # El resumen de la prueba suma estas alertas solo en los clips con infracción: acá van todas.
                "en_faltas_cortas": sum(d["sub_threshold_count"] for d in por_clip),
            }
            for codigo, clave in CLAVE.items():
                e[f"{clave}_episodios"] = por_condicion.get(codigo, {}).get("episodes", 0)
                e[f"{clave}_fa_neg"] = sum(a["condition_id"] == codigo for d in negativos for a in d["unexpected_alerts"])
                e[f"{clave}_fa_pos"] = sum(a["condition_id"] == codigo for d in por_clip for a in d["unexpected_alerts"]) - e[f"{clave}_fa_neg"]
                if aciertos is not None:
                    e[f"{clave}_aciertos"] = aciertos[codigo]
        if (evals / "tomas.json").exists():
            condiciones = [t["por_condicion"] for t in leer_json(evals / "tomas.json")]
            for codigo, clave in CLAVE.items():
                debian = [c[codigo]["ok"] for c in condiciones if c.get(codigo, {}).get("esperado") == "alerta"]
                e |= {f"{clave}_ok": sum(debian), f"{clave}_de": len(debian)}
            quietas = [c for c in condiciones if all(x["esperado"] == "sin_alerta" for x in c.values())]
            e |= {"tomas": len(condiciones), "quietas_de": len(quietas), "quietas_ok": sum(all(x["ok"] for x in c.values()) for c in quietas)}
        resultado = leer_json(GEN2 / id_ / "resultado.json")
        if id_ == "DEN-07":
            b = leer_json(evals / "bootstrap.json")["bootstrap"]
            pares = [b[p] for p in self.textos["contrastes"]["sujeto"]]
            e |= {"sujeto_excluye": sum(p["excluye_0"] for p in pares), "sujeto_min": min(p["obs"] for p in pares),
                  "sujeto_max": max(p["obs"] for p in pares)}
        elif id_ == "DIST-01":
            e |= {"suprimidas": resultado["metricas"]["suprimidas"], "alertas": resultado["metricas"]["entregadas"] + resultado["metricas"]["suprimidas"]}
        elif id_ == "ERR-01":
            e |= revision_a_ciegas(id_)
        elif id_ == "GT-02":
            valores = [f["valor"] for f in self.pruebas[id_]["resumen"]]
            dos_segundos = {k: v for k, v in resultado["metricas"].items() if k.startswith("J2000.")}
            e |= {"conclusiones": len(valores), "conclusiones_firmes": sum(v == 1 for v in valores),
                  "ritmos_2s": min(v for k, v in dos_segundos.items() if ".C7" in k),
                  "resto_2s": min(v for k, v in dos_segundos.items() if ".C7" not in k)}
        elif id_.startswith("INT-"):
            contados = [c.get("coinciden") or c["total"] for c in resultado["chequeos"] if c.get("total") and c["ok"]]
            e |= {f"coinciden_{i}": n for i, n in enumerate(contados, 1)}
        elif id_ == "PER-03":
            e["clips_leidos"] = resultado["clips"]
        elif id_ in ("PER-01", "PER-02"):
            obra = leer_json(evals / "metrics.json")["strata"]["bench_obra"]["conditions"]["CR-01"]["arms"]["eind"]
            e["obra_sin_casco"] = obra["metrics"]["n_gt_positive"]
        elif id_ == "IMG-04":
            e["comparador_map50"] = resultado["comparador"]["metricas"]["mAP50"]
        elif id_ == "RT-05":
            for celda in resultado["metricas"]["celdas"].values():
                clave = celda["motor"].removeprefix("mp-").replace("-", "_")
                for sufijo, campo in (("ok", "como_se_esperaba"), ("de", "tomas"), ("cr02", "cr02_confirmo")):
                    e[f"{clave}_{sufijo}"] = e.get(f"{clave}_{sufijo}", 0) + celda[campo]
        elif id_ == "RT-09":
            for g in resultado["metricas"]["grupos"]:
                if g["escena"] == "P2":
                    clave = f"{g['motor'].removeprefix('mp-').replace('-', '_')}_{g['modo']}_{g['remera'].split()[0]}"
                    e |= {clave: g["cr02_como_el_guion"], f"{clave}_de": g["tomas"]}
        self._extras[id_, lectura] = e
        return e

    # -- texto con marcadores y enlaces

    def texto(self, plantilla: str, base: str, id_: str | None = None) -> str:
        """Resuelve los marcadores y los enlaces. `base` es el camino desde la página hasta `results/`."""

        def cifra(m: re.Match) -> str:
            if m["propia"] == "campana":
                return formatear(self.campana[m["clave"]], m["fmt"])
            de, lectura = (m["id"], m["lec"]) if m["id"] else (id_, m["propia"])
            if de is None:
                raise KeyError(f"marcador sin prueba: {m[0]}")
            valores = [self.cifras(de, lectura)[c] for c in m["clave"].split("+")]
            return formatear(sum(valores) if len(valores) > 1 else valores[0], m["fmt"])

        def enlace(m: re.Match) -> str:
            destino = m["destino"]
            if destino in self.pruebas:
                ruta = f"gen2/{destino}/README.md"
            elif destino in self.preguntas:
                ruta = f"preguntas/{destino}.md"
            elif (RAIZ / destino.split("#")[0]).exists() and not PRUEBA.fullmatch(destino):
                ruta = destino.removeprefix("results/") if destino.startswith("results/") else f"../{destino}"
            else:
                raise KeyError(f"enlace a {destino}")
            return f"[{m['texto'] or destino}]({base}{ruta})"

        try:
            return ENLACE.sub(enlace, MARCADOR.sub(cifra, " ".join(plantilla.split())))
        except (KeyError, StopIteration) as err:
            raise SystemExit(f"{id_ or 'texto'}: no resuelve {err} en «{plantilla[:90]}…»") from err

    def rotulo(self, texto: str) -> str:
        """Un rótulo de la consola dicho para quien llega de afuera (`renombrar` de textos.yaml). Solo palabras enteras."""
        for viejo, nuevo in self.textos["renombrar"]:
            antes, despues = r"(?<!\w)" if viejo[0].isalnum() else "", r"(?!\w)" if viejo[-1].isalnum() else ""
            texto = re.sub(antes + re.escape(viejo) + despues, nuevo, texto)
        es_palabra = re.match(r"[a-zñáéíóú]{3}", texto)  # «mAP50» y «p95» quedan como están
        return texto[:1].upper() + texto[1:] if es_palabra else texto


# ---------------------------------------------------------------- piezas de Markdown


def enlaces(ids: list[str], base: str) -> str:
    return " ".join(f"[{i}]({base}gen2/{i}/README.md)" for i in ids) or "—"


def cifra_de_tabla(c: dict) -> str:
    """Una cifra de una tabla del informe, con las mismas reglas de formato que la consola."""
    valor = c.get("valor")
    if not c.get("ok") or valor is None:
        return "—"
    if c.get("total") is not None:
        texto = f"{valor} de {c['total']}"
    elif isinstance(valor, (int, float)) and not isinstance(valor, bool):
        d = c.get("decimales")
        if c.get("formato") == "porcentaje":
            texto = formatear(valor, f"%{d or 0}")
        else:
            signo = "+" if c.get("formato") == "signo" else ""
            texto = formatear(valor, f"{signo}{d}" if d is not None else None, c.get("unidad"))
    else:
        texto = formatear(valor)
    return f"{c['etiqueta']}: {texto}" if c.get("etiqueta") else texto


# ---------------------------------------------------------------- los números de cada prueba


def numeros(ev: Evidencia, id_: str) -> list[str]:
    familia = id_.split("-")[0]
    metricas = leer_json(GEN2 / id_ / "resultado.json").get("metricas") or {}
    if id_ == "DEN-07":
        return numeros_intervalos(ev)
    if familia in ("ALR", "DEN"):
        return [numeros_alertas(ev, id_), *nota_faltas_cortas(ev, id_)]
    if familia == "IMG":
        return numeros_imagenes(ev, id_, metricas)
    if id_ in ("PER-01", "PER-02"):
        c = ev.cifras(id_)
        filas = [[nombre, formatear(c[f"{k}/f1_eind"], "3"), formatear(c[f"{k}/f1_edir"], "3")]
                 for k, nombre in ev.textos["estado_por_persona"].items()]
        return [tabla(["Qué y dónde", "F1 deduciendo la falta", "F1 pidiendo la infracción directamente"], filas)]
    if familia == "ERR":
        columnas = ev.textos["lecturas_de_errores"][id_]
        filas = [[f"**{nombre}**{detalle}", *(metricas[f"{p}.{k}"] for p in columnas)] for k, (nombre, detalle) in ev.textos["causas"].items()]
        return [tabla(["Causa", *columnas.values()], filas)]
    if id_ == "SEG-01":
        medidas, c = ev.textos["identidad"]["medidas"], ev.cifras(id_)
        filas = [[nombre, *(formatear(c[f"{prefijo}{m}"], fmt) for m, (_, fmt) in medidas.items())]
                 for prefijo, nombre in ev.textos["identidad"]["filas"].items()]
        return [tabla(["Dónde y con qué algoritmo", *(n for n, _ in medidas.values())], filas)]
    if id_ == "GT-02":
        filas = [[ev.rotulo(f["nombre_consola"]), formatear(f["valor"], "%" if f["valor"] == 1 else "%1")] for f in ev.pruebas[id_]["resumen"]]
        return [tabla(["Conclusión", "En qué parte de las referencias simuladas se sostiene"], filas)]
    if id_ == "RT-05":
        return [numeros_modelos_en_vivo(ev, metricas["celdas"].values())]
    if id_ == "RT-09":
        t = ev.textos
        filas = [[t["perfiles"][g["motor"]], t["frases_del_chaleco"][g["modo"]], g["remera"], t["escenas"][g["escena"]],
                  f"{g['cr02_como_el_guion']} de {g['tomas']}"] for g in metricas["grupos"]]
        return [tabla(["Modelo", "Cómo se le pide el chaleco", "Remera", "Escena", "El aviso de chaleco salió como el guion"], filas)]
    ocultas = set(ev.textos["cifras_que_no_se_muestran"])

    def rotulo(f: dict) -> str:
        nombre = ev.rotulo(f["nombre_consola"] or f["nombre"])
        if f["clave"].startswith("confirmacion_a_broker_p95_ms"):  # con tan pocas entregas, ese percentil es la más lenta
            stream = f["clave"].removeprefix("confirmacion_a_broker_p95_ms").strip("_")
            entregas = (metricas["por_stream"][stream] if stream else metricas)["confirmacion_a_broker"]
            if entregas["p95"] == entregas["max"]:
                nombre = nombre.replace(", p95", f", la más lenta de {entregas['n']}" if entregas["n"] > 1 else ", la única que hubo")
        return nombre

    filas = [[rotulo(f), formatear(f["valor"], None, f["unidad"])] for f in ev.pruebas[id_]["resumen"]
             if f["clave"] not in ocultas and f["valor"] is not None]
    antes = [numeros_escenas(ev, id_)] if (GEN2 / id_ / "evals" / "tomas.json").exists() else [numeros_por_toma(id_)] if id_ == "RT-03" else []
    return [*antes, tabla(["Medida", "Resultado"], filas)]


def numeros_alertas(ev: Evidencia, id_: str) -> str:
    obra = ev.pruebas[id_]["pregunta_consola"] == "obra-real"
    filas = []
    for lectura, nombre in ev.nombres_de_lecturas(id_).items():
        c = ev.cifras(id_, lectura)
        fila = [nombre, f"{c['aciertos']} de {c['episodios_evaluables']}", c["falsas_alarmas_en_positivos"]]
        if obra:
            fila += [f"**{c['falsas_alarmas']}**", c["cr01_fa_neg"], c["cr02_fa_neg"]]
        else:
            fila += [c["falsas_alarmas"], c["re_alertas"], formatear(c["precision"], "3"), formatear(c["recall"], "3"), f"**{formatear(c['f1'], '3')}**"]
        filas.append(fila)
    comunes = ["Lectura", "Episodios detectados", "Falsas alarmas en los clips con infracción", "Falsas alarmas en los clips sin infracción"]
    return tabla([*comunes, "De ellas, de casco", "De ellas, de chaleco"] if obra else [*comunes, "Avisos repetidos", "Precisión", "Recall", "F1"], filas)


def nota_faltas_cortas(ev: Evidencia, id_: str) -> list[str]:
    """Las alertas que la tabla no cuenta por salir durante una falta más corta que el mínimo, si las hubo."""
    casos = [(nombre, n) for lectura, nombre in ev.nombres_de_lecturas(id_).items() if (n := ev.cifras(id_, lectura)["en_faltas_cortas"])]
    if not casos:
        return []
    detalle = "; ".join(f"{nombre[0].lower()}{nombre[1:]}, {n}" for nombre, n in casos)
    return [f"**Fuera de la tabla.** Alertas que salieron durante una falta anotada demasiado corta para avisar: {detalle}. "
            "No son aciertos ni falsas alarmas; se cuentan aparte."]


def clip_por_clip(id_: str) -> str:
    """La lectura principal, abierta clip por clip, con el total de los que tienen infracción y el de los que no."""
    clips = por_clip(GEN2 / id_)

    def fila(nombre: str, cuales: list[dict[str, Any]]) -> list[Any]:
        suma = {k: sum(c[k] for c in cuales) for k in ("segundos", "infracciones", "detectadas", "falsas_alarmas", "avisos_repetidos")}
        minutos, segundos = divmod(int(suma.pop("segundos") + 0.5), 60)
        return [nombre, f"{minutos}:{segundos:02}", *suma.values()]

    filas = [fila(f"[`{c['clip']}`](evals/eval_{c['clip']}.json)", [c]) for c in clips]
    for que, cuales in (("con infracción", [c for c in clips if c["infracciones"]]), ("sin infracción", [c for c in clips if not c["infracciones"]])):
        filas.append(fila(f"**Los {len(cuales)} {que}**", cuales))
    return tabla(["Clip", "Dura", "Infracciones", "Detectadas", "Falsas alarmas", "Avisos repetidos"], filas)


def numeros_imagenes(ev: Evidencia, id_: str, metricas: dict) -> list[str]:
    clases, fuentes = ev.textos["clases"], ev.textos["fuentes"]
    filas = [[nombre, f"**{formatear(metricas[f'ap50_{c}'], '3')}**", *(formatear(metricas.get(f"{f}.{c}"), "3") for f in fuentes)]
             for c, nombre in clases.items()]
    filas.append(["Promedio de los cuatro (mAP50)", f"**{formatear(metricas['mAP50'], '3')}**", *("" for _ in fuentes)])
    salida = [tabla(["AP50", "Total", *fuentes.values()], filas)]
    if comparador := leer_json(GEN2 / id_ / "resultado.json").get("comparador"):
        filas = [[nombre, formatear(metricas[k], "3"), formatear(comparador["metricas"][k], "3")]
                 for k, nombre in [*((f"ap50_{c}", n) for c, n in clases.items()), ("mAP50", "Promedio de los cuatro (mAP50)")]]
        salida.append(tabla(["Con el mismo umbral (0,35)", "800 píxeles", "560 píxeles"], filas))
    return salida


def numeros_intervalos(ev: Evidencia) -> list[str]:
    b, t = leer_json(GEN2 / "DEN-07" / "evals" / "bootstrap.json")["bootstrap"], ev.textos["contrastes"]

    def celda(par: str) -> str:
        p = b[par]
        return (f"{formatear(p['obs'], '+3')} (de {formatear(p['ic95'][0], '3')} a {formatear(p['ic95'][1], '3')})"
                + (" **firme**" if p["excluye_0"] else ""))

    def filas(cuales: dict[str, str]) -> list[list[str]]:
        return [[nombre, *(celda(p) for p in t[k])] for k, nombre in cuales.items()]

    return [tabla(["Diferencia de F1 (intervalo del 95 %)", *t["cadencias"]], filas(t["filas"])),
            tabla(["Lo que se pierde al mirar menos cuadros", *t["cadencias"][1:]], filas(t["filas_perdida"]))]


def numeros_modelos_en_vivo(ev: Evidencia, celdas: Any) -> str:
    filas = []
    for c in celdas:
        n = c["tomas"]
        segundos = [formatear(c["accion_a_confirmacion_mediana_ms"][k] / 1000, "1") + (" (un solo aviso)" if c[f"{corta}_confirmo"] == 1 else "")
                    for k, corta in CLAVE.items()]
        filas.append([ev.textos["perfiles"][c["motor"]], c["camara"].split("@")[1], formatear(c["fps_efectivos_media"], "1"),
                      formatear(c["cuadros_descartados"]),
                      f"{c['cr01_confirmo']} de {n}", f"{c['cr02_confirmo']} de {n}", *segundos,
                      formatear(c["latencia_por_cuadro"]["vidrio_a_resultado"]["p95"], "0")])
    return tabla(["Modelo", "Cuadros por segundo de la cámara", "Analizados por segundo", "Descartados", "Avisó la falta de casco",
                  "Avisó la falta de chaleco", "Segundos hasta el aviso, casco (mediana)", "Segundos hasta el aviso, chaleco (mediana)",
                  "De la captura al resultado, p95 (ms)"], filas)


def percentil(valores: list[float], q: float) -> float:
    """El valor más chico que alcanza a esa parte de los casos, como lo calcula la evidencia."""
    return sorted(valores)[max(0, math.ceil(q * len(valores)) - 1)]


def numeros_por_toma(id_: str) -> str:
    """Las demoras de cada toma y las de todas juntas, desde la serie cuadro por cuadro."""
    series = {ruta.parent.name: leer_json(ruta) for ruta in sorted((GEN2 / id_ / "tomas").glob("*/series.json"))}
    tramos = ("captura_a_host", "g2a", "vidrio_a_resultado")
    juntas = {k: [v for toma in series.values() for v in toma[k]] for k in tramos}

    def fila(nombre: str, toma: dict[str, list[float]]) -> list[Any]:
        return [nombre, len(toma["g2a"]), *(f"{formatear(percentil(toma[k], 0.5), '0')} · {formatear(percentil(toma[k], 0.95), '0')}" for k in tramos)]

    filas = [fila(f"Toma {n}", toma) for n, toma in enumerate(series.values(), 1)] + [fila("**Las tres juntas**", juntas)]
    return tabla(["Milésimas de segundo (p50 · p95)", "Cuadros", "De la cámara al equipo", "Análisis del cuadro (G2A)", "De la captura al resultado"], filas)


def aciertos_por_condicion(por_clip: list[dict]) -> Counter | None:
    """Los aciertos de cada falta. El evaluador los cuenta por clip: si en uno con las dos faltas acertó una sola, no se sabe cuál."""
    aciertos: Counter = Counter()
    for d in por_clip:
        faltas, n = list(d["effective_matching_windows"]), d["matched_alerts_count"]
        if len(faltas) == 1:
            aciertos[faltas[0]] += n
        elif n == d["expected_alerts_count"] == len(faltas):
            aciertos.update(faltas)
        elif n:
            return None
    return aciertos


def revision_a_ciegas(id_: str) -> dict[str, Any]:
    """Cuánto coincidió la causa asignada con lo que se vio en el cuadro sin saberla, y su kappa."""
    causa = {x["n"]: x["causa"] for x in leer_json(GEN2 / id_ / "muestra.json")}
    with (GEN2 / id_ / "revision_humana.csv").open(encoding="utf-8", newline="") as archivo:
        vistos = {int(f["n"]): "no es persona" if f["es_persona"] == "no" else f["epp_visible"] for f in DictReader(archivo)}

    def esperado(c: str) -> str:
        return "no es persona" if c.startswith("F-") else {"U": "no_se_puede", "V": "no"}.get(c, "si")

    n = len(vistos)
    a, b = Counter(esperado(causa[i]) for i in vistos), Counter(vistos.values())
    acuerdo, azar = sum(esperado(causa[i]) == v for i, v in vistos.items()) / n, sum(a[k] * b[k] for k in a) / n**2
    puesto, nadie = [i for i in vistos if causa[i].startswith("P-")], [i for i in vistos if causa[i] == "F-sin-persona"]
    return {"revisadas": n, "acuerdo": acuerdo, "kappa": (acuerdo - azar) / (1 - azar), "revisadas_puesto": len(puesto),
            "revisadas_puesto_ok": sum(vistos[i] == "si" for i in puesto), "revisadas_nadie": len(nadie),
            "revisadas_nadie_era_alguien": sum(vistos[i] != "no es persona" for i in nadie)}


def numeros_escenas(ev: Evidencia, id_: str) -> str:
    """Las tomas en vivo, escena por escena: cuántas salieron como el guion y qué no salió."""
    grupos: dict[tuple, list[dict]] = {}
    for toma in leer_json(GEN2 / id_ / "evals" / "tomas.json"):
        grupos.setdefault((toma.get("stream"), toma["escena"]), []).append(toma)
    orden = list(ev.textos["escenas"])
    filas = []
    for (stream, escena), tomas in sorted(grupos.items(), key=lambda g: (g[0][0] == "principal", orden.index(g[0][1]))):
        problemas: dict[str, int] = {}
        for toma in tomas:
            for codigo, c in toma["por_condicion"].items():
                if not c["ok"]:
                    que = f"no avisó {FALTA[codigo]}" if c["esperado"] == "alerta" else f"avisó {FALTA[codigo]} sin motivo"
                    problemas[que] = problemas.get(que, 0) + 1
        filas.append([ev.textos["escenas"][escena], *([stream] if stream else []),
                      f"{sum(bool(x['como_se_esperaba']) for x in tomas)} de {len(tomas)}",
                      "; ".join(f"{q} ({n})" for q, n in problemas.items()) or "—"])
    con_stream = any(stream for stream, _ in grupos)
    return tabla(["Escena", *(["Video de la cámara"] if con_stream else []), "Tomas como el guion", "Qué no salió"], filas)


# ---------------------------------------------------------------- páginas


def tabla_de_pruebas(ev: Evidencia, qid: str, base: str) -> str:
    """Las pruebas de una pregunta. Las de `subgrupos` van en una tabla por grupo, con su título."""

    def una(ids: list[str]) -> str:
        filas = []
        for id_ in ids:
            t = ev.textos["pruebas"][id_]
            rotulos = [ev.clase(id_), *(["parcial"] if ev.es_parcial(id_) else [])]
            filas.append([enlaces([id_], base) + "".join(f"<br>*{r}*" for r in rotulos), ev.texto(t["pregunta"], base, id_),
                          f"{ev.texto(t['dio'], base, id_)} {ev.texto(t['concluye'], base, id_)}"])
        return tabla(["Prueba", "Qué se quiso saber", "Qué dio y qué se concluye"], filas)

    ids = ev.de_la_pregunta(qid)
    if not (grupos := ev.textos["subgrupos"].get(qid)):
        return una(ids)
    return "\n\n".join(f"**{titulo}**\n\n{una([i for i in ids if i.startswith(letras)])}" for letras, titulo in grupos.items())


def cuando_corrio(id_: str, generado: str) -> str:
    """La fecha de la lectura y, si es anterior, la de las tomas o detecciones que lee."""
    corridas = GEN2 / id_ / "corridas.json"
    dias = sorted(set(re.findall(r'"run_(\d{4})(\d\d)(\d\d)_', corridas.read_text(encoding="utf-8")))) if corridas.exists() else []
    if dias and (dia := "-".join(dias[-1])) < generado[:10]:
        return f"{'Las tomas' if id_.startswith('RT-') else 'Las detecciones'}, el {fecha_llana(dia)}; la lectura final, el {momento(generado)}"
    return momento(generado)


def pagina_de_prueba(ev: Evidencia, id_: str) -> str:
    prueba, t, registro, base = ev.pruebas[id_], ev.textos["pruebas"][id_], ev.registro[id_], "../../"
    q, confirmado, carpeta = ev.preguntas[prueba["pregunta_consola"]], prueba["veredicto"]["confirmado"], GEN2 / id_
    dicho = {k: ev.texto(v, base, id_) for k, v in t.items()}
    partes = [
        f"# {ev.textos['nombres'][id_]} ({id_})", AVISO,
        f"[Resultados finales]({base}README.md) › [{q['titulo']}]({base}preguntas/{q['id']}.md) › {id_} · "
        f"[cómo leer los números]({base}README.md#cómo-leer-los-números)",
        f"**Se quiso saber.** {dicho['pregunta']}", f"**Qué dio.** {dicho['dio']}", f"**Qué se concluye.** {dicho['concluye']}",
    ]
    if "falto" in t:
        partes.append(f"**Qué faltó.** La prueba quedó parcial. {dicho['falto']} {dicho['falto_por']}")
    partes += ["## Los números", *numeros(ev, id_)]
    if "nota" in t:
        partes.append(dicho["nota"])
    if id_ in ev.textos["sin_intervalo"]["pruebas"]:
        partes.append(ev.texto(ev.textos["sin_intervalo"]["texto"], base, id_))
    if id_ in ev.textos["clip_por_clip"]["pruebas"]:
        partes += ["## Clip por clip", ev.texto(ev.textos["clip_por_clip"]["texto"], base, id_), clip_por_clip(id_)]
    for imagen in sorted((carpeta / "capturas").glob("*.png")):
        pie = ev.textos["figuras"][imagen.name]
        partes.append(f"![{pie}](capturas/{imagen.name})\n\n*{pie}*")

    def commit(c: dict) -> str:
        return f"{momento(c['fecha'])} ([commit {c['commit']}]({GITHUB}/commit/{c['commit']}))"

    escrita = commit(registro["escrita"])
    if "enmienda" in registro:
        original = f"{GITHUB}/blob/{registro['escrita']['commit']}/experiments/evidencia/{id_}/prueba.yaml"
        escrita += f" · [cómo decía entonces]({original}). Última enmienda, {commit(registro['enmienda'])}"
    if "control" in t:
        partes += ["## Cómo se controló", dicho["control"]]
    lee = leer_yaml(carpeta / "prueba.yaml").get("depende_de")
    repetirla = next(que for quienes, que in ev.textos["repetir"] if id_ in quienes or id_.split("-")[0] in quienes)
    partes += ["## Cómo se hizo", tabla(["", ""], [
        ["Con qué", dicho["con"]],
        ["Qué se esperaba", dicho["esperaba"]],
        *([["Lee las corridas de", enlaces(lee, base)]] if lee else []),
        ["Cuándo se escribió", escrita],
        ["Cuándo corrió", cuando_corrio(id_, prueba["generado"])],
        ["Frente a la medición anterior", ev.textos["concordancia_propia"].get(id_, ev.textos["concordancia"][confirmado["valor"]])],
        ["Estado", "parcial" if ev.es_parcial(id_) else "completa"],
        ["En el informe", re.sub(r", F-[\d.]+", "", " · ".join(prueba["informe"]))],
        ["Volver a correrla", ev.texto(repetirla, base, id_)],
    ])]
    if configuracion := ev.configuraciones.tabla(id_, base):
        partes += ["## La configuración", configuracion]
    descripciones = ev.textos["archivos"] | next((propios for quienes, propios in ev.textos["archivos_propios"] if id_ in quienes), {})
    archivos = [[f"[`{n}`]({n})", ev.texto(que, base, id_)] for n, que in descripciones.items() if (carpeta / n.rstrip("/")).exists()]
    anterior = ev.textos["version_anterior_propia"].get(id_, ev.textos["version_anterior"])
    archivos += [[f"[`{p.name}/`](../{p.name}/)", anterior] for p in sorted(GEN2.glob(f"{id_}.*"))]
    partes += ["## Los archivos", tabla(["Archivo", "Qué tiene"], archivos)]
    return "\n\n".join(partes) + "\n"


def pagina_de_pregunta(ev: Evidencia, qid: str) -> str:
    q, t, base = ev.preguntas[qid], ev.textos["preguntas"][qid], "../"
    partes = [f"# {q['titulo']}", AVISO,
              f"[Resultados finales]({base}README.md) › Las siete preguntas · [cómo leer los números]({base}README.md#cómo-leer-los-números)",
              *(ev.texto(p, base) for p in t["respuesta"])]
    for i, tb in enumerate(q["tablas"]):
        partes += [f"## {ev.rotulo(tb['titulo'])}", *([f"*{tb['informe']} del informe.*"] if tb.get("informe") else [])]
        filas = [[ev.rotulo(f["nombre"]), *(ev.rotulo(" · ".join(cifra_de_tabla(c) for c in celda or []) or "—") for celda in f["celdas"]),
                  enlaces(f["pruebas"], base)] for f in tb["filas"]]
        partes.append(tabla(["", *(ev.rotulo(c) for c in tb["columnas"]), "Prueba"], filas))
        nota = (t.get("notas") or {}).get(i) or []
        partes += [ev.texto(parrafo, base) for parrafo in ([nota] if isinstance(nota, str) else nota)]
    partes += ["## Las pruebas de esta pregunta", tabla_de_pruebas(ev, qid, base),
               "## Qué no dicen estos resultados", "\n".join(f"- {ev.texto(x, base)}" for x in t["limites"])]
    orden = list(ev.preguntas)
    i = orden.index(qid)
    partes.append(" · ".join([
        *([f"← [{ev.preguntas[orden[i - 1]]['titulo']}]({orden[i - 1]}.md)"] if i else []),
        *([f"[{ev.preguntas[orden[i + 1]]['titulo']}]({orden[i + 1]}.md) →"] if i + 1 < len(orden) else []),
    ]))
    return "\n\n".join(partes) + "\n"


def pagina_principal(ev: Evidencia) -> str:
    t, n = ev.textos["principal"], len(ev.pruebas)
    parciales = [i for i in ev.pruebas if ev.es_parcial(i)]
    desde, hasta = fecha_llana(ev.pie["desde"]), fecha_llana(ev.pie["hasta"])
    if desde[-4:] == hasta[-4:]:
        desde = desde[: -len(" de 2026")]
    partes = [
        "# Resultados finales", AVISO, ev.texto(t["que_es"], ""),
        f"Son **{n} pruebas**, cada una escrita antes de correrla, hechas entre el {desde} y el {hasta} en el equipo donde se despliega la "
        f"plataforma. {n - len(parciales)} quedaron completas y a {len(parciales)} [les faltó una parte](#las-pruebas-parciales).",
        t["ir_a"],
        "## Las siete respuestas", ev.texto(t["antes_de_las_respuestas"], ""),
        tabla(["Pregunta", "Respuesta corta"],
              [[f"**[{q['titulo']}](preguntas/{i}.md)**", ev.texto(ev.textos["preguntas"][i]["corta"], "")] for i, q in ev.preguntas.items()]),
        ev.texto(t["ajuste_fino"], ""),
        "## Qué hay en cada carpeta", tabla(["Carpeta", "Qué tiene", "Estado"], t["carpetas"]),
        "## Cómo leer los números", tabla(["Palabra", "Qué quiere decir"], [[f"**{k}**", v] for k, v in t["glosario"].items()]),
        f"## Las {n} pruebas", t["antes_de_las_pruebas"],
    ]
    for qid, q in ev.preguntas.items():
        partes += [f"### {q['titulo']}", tabla_de_pruebas(ev, qid, "")]
    filas = [[enlaces([i], ""), *(ev.texto(ev.textos["pruebas"][i][k], "", i) for k in ("falto", "falto_por"))] for i in parciales]
    partes += ["## Las pruebas parciales", ev.texto(t["antes_de_las_parciales"], ""), tabla(["Prueba", "Qué faltó", "Por qué"], filas)]
    del_informe: dict[str, list[str]] = {}
    for id_, p in ev.pruebas.items():
        for x in p["informe"]:
            if m := re.match(r"Tabla (\d+|B\.\d+)", x):
                del_informe.setdefault(m[1], []).append(id_)
    filas = [[f"Tabla {k}", ev.textos["tablas_del_informe"][k], enlaces(ids, "")]
             for k, ids in sorted(del_informe.items(), key=lambda kv: (not kv[0].isdigit(), kv[0]))]
    partes += ["## De una tabla del informe a la prueba", tabla(["Tabla", "Qué muestra", "Pruebas"], filas)]
    partes += ["## Cómo citar un resultado", ev.texto(t["como_citar"], "")]
    partes += ["## Qué no dicen estos resultados", "\n".join(f"- {ev.texto(x, '')}" for x in t["limites"])]
    c = t["cambio_de_algoritmo"]
    partes += ["## El algoritmo de seguimiento se cambió con la campaña en marcha", *(ev.texto(x, "") for x in c["texto"]),
               tabla(c["columnas"], c["filas"]), *(ev.texto(x, "") for x in c["despues"])]
    partes += ["## Qué cambió desde la etapa de desarrollo", ev.texto(t["antes_de_los_cambios"], ""),
               tabla(["Resultado", "Etapa de desarrollo", "Final", "Por qué cambió"],
                     [[c["que"], c["antes"], ev.texto(c["final"], ""), ev.texto(c["por_que"], "")] for c in t["cambios"]])]
    return "\n\n".join(partes) + "\n"


def pagina_de_otra_carpeta(ev: Evidencia, nombre: str) -> str:
    """Una carpeta de `gen2/` que no es una prueba: qué es y dónde está lo vigente."""
    id_ = m[0] if (m := PRUEBA.match(nombre)) else None
    resto = nombre.removeprefix(id_ or "")
    que_es = next(que for comienzo, que in ev.textos["carpetas_que_no_son_pruebas"] if resto.startswith(comienzo))
    vigente = f" Lo vigente está en [{id_}](../{id_}/README.md)." if id_ else ""
    return "\n\n".join([f"# `{nombre}`", AVISO, f"**Esta carpeta no es un resultado: se guarda como constancia.**{vigente}",
                        ev.texto(que_es.replace("{id}", id_ or ""), "../../")]) + "\n"


def tablas(ev: Evidencia) -> dict[Path, str]:
    c, carpeta = ev.configuraciones, RAIZ / "results" / "tablas"
    archivos = {"alertas.csv": c.csv_de_alertas(), "alertas-por-clip.csv": c.csv_por_clip(), "imagenes.csv": c.csv_de_imagenes(),
                "todas-las-cifras.csv": c.csv_de_cifras()}
    t = ev.textos["tablas"]
    filas = [[f"[`{n}`]({n})", t["archivos"][n], len(texto.splitlines()) - 1] for n, texto in archivos.items()]
    columnas = [[f"`{k}`", v] for k, v in t["columnas"].items()]
    indice = "\n\n".join(["# Los resultados en tablas", AVISO, ev.texto(t["que_es"], "../"), tabla(["Archivo", "Qué tiene", "Filas"], filas),
                          "## Las columnas que piden explicación", tabla(["Columna", "Qué es"], columnas)]) + "\n"
    return {carpeta / "README.md": indice} | {carpeta / n: texto for n, texto in archivos.items()}


def paginas() -> dict[Path, str]:
    ev = Evidencia()
    if distintas := set(ev.pruebas) ^ set(ev.textos["pruebas"]):
        raise SystemExit(f"textos.yaml y el catálogo no tienen las mismas pruebas: {sorted(distintas)}")
    resultado = {RAIZ / "results" / "README.md": pagina_principal(ev)}
    resultado |= {RAIZ / "results" / "preguntas" / f"{q}.md": pagina_de_pregunta(ev, q) for q in ev.preguntas}
    resultado |= {GEN2 / i / "README.md": pagina_de_prueba(ev, i) for i in ev.pruebas}
    otras = [p for p in sorted(GEN2.iterdir()) if p.is_dir() and p.name not in ev.pruebas]
    resultado |= {p / "README.md": pagina_de_otra_carpeta(ev, p.name) for p in otras}
    return resultado | tablas(ev)


# ---------------------------------------------------------------- cuándo se escribió cada prueba


def leer_registro() -> dict[str, dict]:
    """El primer y el último commit de cada pre-registro, y la comprobación de que son anteriores a la corrida."""
    salida = {}
    for ruta in sorted((RAIZ / "experiments" / "evidencia").glob("*/prueba.yaml")):
        id_ = ruta.parent.name
        log = subprocess.run(["git", "log", "--format=%h %cd", "--date=format-local:%Y-%m-%dT%H:%M:%S+00:00", "--", str(ruta)],
                             cwd=RAIZ, env={"TZ": "UTC", "PATH": "/usr/bin:/bin"}, capture_output=True, text=True, check=True)
        commits = [dict(zip(("commit", "fecha"), linea.split(" ", 1))) for linea in log.stdout.splitlines()]
        corrida = leer_json(GEN2 / id_ / "resultado.json")["generado"]
        if commits[0]["fecha"] >= corrida:
            raise SystemExit(f"{id_}: el pre-registro ({commits[0]['fecha']}) no es anterior a la corrida ({corrida})")
        salida[id_] = {"escrita": commits[-1]} | ({"enmienda": commits[0]} if len(commits) > 1 else {})
    return salida


def main() -> int:
    ap = argparse.ArgumentParser(prog="python -m tools.paginas_resultados", description=__doc__.splitlines()[0])
    ap.add_argument("--comprobar", action="store_true", help="no escribe; termina con 1 si alguna página quedó vieja")
    ap.add_argument("--registro", action="store_true", help="relee de git cuándo se escribió cada prueba")
    args = ap.parse_args()
    if args.registro:
        (AQUI / "registro_previo.json").write_text(json.dumps(leer_registro(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    todas = paginas()
    viejas = [(r, c) for r, c in todas.items() if not r.exists() or r.read_text(encoding="utf-8") != c]
    if args.comprobar:
        for ruta, _ in viejas:
            print(f"vieja: {ruta.relative_to(RAIZ)}")
        if not viejas:
            print(f"{len(todas)} páginas al día")
        return 1 if viejas else 0
    for ruta, contenido in viejas:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(contenido, encoding="utf-8")
    print(f"{len(viejas)} páginas escritas")
    return 0
