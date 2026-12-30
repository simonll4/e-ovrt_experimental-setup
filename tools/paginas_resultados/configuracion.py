"""Con qué corrió cada prueba, y las mismas cifras en tablas CSV.

Nada se escribe a mano. El modelo, las palabras, las reglas y el material salen de `prueba.yaml`, lo que se escribió antes; los umbrales, de
`configuracion.json`, lo que informó el detector al correr. Una prueba que relee las detecciones de otra toma de ella el modelo y las palabras.
"""

from __future__ import annotations

import csv
import io
import re
from pathlib import Path
from typing import Any

from .comun import GEN2, RAIZ, formatear, leer_json, leer_yaml, numero, tabla

MODELOS = "https://github.com/simonll4/e-ovrt-vdp-media-plane/blob/main/configs/models"
REGLAS = "https://github.com/Pandulc/e-ovrt_control-plane/blob/main/configs/patterns"


class Configuraciones:
    def __init__(self, ev: Any) -> None:
        self.ev, self.textos = ev, ev.textos["configuracion"]
        self.receta, self.escrita, self.corrida = {}, {}, {}
        self.umbrales: dict[str, dict[str, float]] = {}
        for id_ in ev.pruebas:
            prueba, archivo = leer_yaml(GEN2 / id_ / "prueba.yaml"), GEN2 / id_ / "configuracion.json"
            self.receta[id_], self.escrita[id_] = prueba.get("receta") or {}, prueba.get("config") or {}
            self.corrida[id_] = leer_json(archivo) if archivo.exists() else {}
            modelo = (self.corrida[id_].get("modelo_cargado") or {}).get("model") or {}
            if modelo and self.umbrales.setdefault(modelo["ref"], modelo["thresholds"]) != modelo["thresholds"]:
                raise SystemExit(f"{id_}: {modelo['ref']} corrió con otros umbrales que en las demás pruebas")
        self.instancias = {r["instancia"]: r["modelo"] for r in self.receta.values() if "instancia" in r and "modelo" in r}

    # -- qué usó cada prueba

    def origenes(self, id_: str) -> list[str]:
        """Las pruebas cuyas detecciones lee: ella misma, si corrió el modelo."""
        receta = self.receta[id_]
        if "fusion" in receta:
            return [receta["fusion"]["eind"], receta["fusion"]["edir"]]
        return self.origenes(receta["reusa"]) if "reusa" in receta and "modelo" not in receta else [id_]

    def modelos(self, id_: str) -> list[str]:
        receta = self.receta[id_]
        if motores := receta.get("motores") or (receta.get("matriz") or {}).get("motores"):
            return [self.instancias[m] for m in motores]
        refs = [self.receta[o].get("modelo") or self.escrita[o].get("modelo") for o in self.origenes(id_)]
        return [m for m in dict.fromkeys(refs) if m in self.textos["modelos"]]

    def palabras(self, id_: str) -> dict[str, list[str]]:
        """Archivo de cada lista → lo que se le escribe al modelo."""
        pedidas: dict[str, list[str]] = {}
        for origen in self.origenes(id_):
            receta = self.receta[origen]
            listas = [receta.get("prompts"), (receta.get("medios") or {}).get("prompts"), (receta.get("eind") or {}).get("prompts"), receta.get("edir")]
            for lista in filter(None, listas):
                pedidas.setdefault(lista.get("fuente"), []) if lista.get("fuente") else None
                for clase in lista.get("clases") or lista.get("variantes") or []:
                    es_dict = isinstance(clase, dict)
                    archivo = pedidas.setdefault((clase.get("fuente") if es_dict else None) or lista["fuente"], [])
                    archivo.append(clase["id"] if es_dict else clase)
        for nombre in re.findall(r"cr01_cr02_\w+", str(self.escrita[id_].get("prompt_set", ""))) if not pedidas else []:
            if (RAIZ / "prompts" / f"{nombre}.yaml").exists():
                pedidas[f"prompts/{nombre}.yaml"] = []
        salida = {}
        for archivo, ids in pedidas.items():
            clases = [c for c in leer_yaml(RAIZ / archivo)["prompt_set"]["classes"] if (c["id"] in ids if ids else c.get("enabled_by_default", True))]
            salida[archivo] = [c["phrasings"]["default"][0] for c in clases]
        return salida

    def lecturas(self, id_: str) -> list[tuple[str | None, str, str | None]]:
        """Nombre, reglas y algoritmo de seguimiento de la lectura principal y de las otras."""

        def una(nombre: str | None, control: dict) -> tuple[str | None, str, str | None]:
            return nombre, control["patrones"], (control.get("tracker") or {}).get("type")

        receta = self.receta[id_]
        salida = [una(None, receta["control"])] if receta.get("control") else []
        if not salida and (escritas := self.escrita[id_].get("pattern_set")):
            salida.append((None, escritas.split()[0], None))
        if "patrones" in (receta.get("sujeto") or {}):
            salida.append(una("sujeto", receta["sujeto"]))
        return salida + [una(v["nombre"], v["control"]) for v in receta.get("variantes") or [] if "control" in v]

    def un_cuadro_de_cada(self, id_: str) -> int:
        return (self.receta[self.origenes(id_)[0]].get("medios") or {}).get("stride") or 1

    def umbral(self, id_: str, ref: str, caja: float | None = None) -> str:
        """Los umbrales que actúan en ese modelo. Un filtrado posterior de las detecciones (`caja`) manda sobre el del modelo."""
        caja = caja or self.receta[id_].get("umbral")
        propios = self.umbrales.get(ref, {}) | ({"box": caja} if caja else {})
        return " · ".join(f"{nombre} {numero(propios[k], 2)}" for k, nombre in self.textos["umbrales"].get(ref.split("/")[0], {}).items())

    def material(self, id_: str) -> str:
        if grupo := self.receta[id_].get("clips"):
            return f"{len(self.corrida[id_]['clips'])} {self.textos['clips'][grupo]}"
        return self.textos["material"].get(id_) or self.textos["material"][id_.split("-")[0]]

    # -- la tabla de la página

    def tabla(self, id_: str, base: str) -> str | None:
        """`base` es el camino desde la página hasta `results/`. Sin modelo propio ni de otra prueba no hay tabla."""
        if not (modelos := self.modelos(id_)):
            return None
        t, nombres = self.textos, self.ev.nombres_de_lecturas(id_)

        def modelo(ref: str) -> str:
            nombre, pixeles = t["modelos"][ref]
            return f"[{nombre}]({MODELOS}/{ref}.yaml)" + (f", con la imagen llevada a {pixeles} píxeles" if pixeles else "")

        def regla(nombre: str | None, patrones: str, seguimiento: str | None) -> str:
            con = t["seguimiento"].get(seguimiento, "")
            texto = f"{nombres[nombre]}: [`{patrones}`]({REGLAS}/{patrones}.yaml)"
            return texto + (f", con {con}" if con and con not in nombres[nombre] else "")

        umbrales = {ref: self.umbral(id_, ref) for ref in modelos}
        varios = len(set(umbrales.values())) > 1
        filas = [["Modelo", "<br>".join(modelo(m) for m in modelos)]]
        if any(umbrales.values()):
            filas.append(["Umbrales de confianza", "<br>".join(dict.fromkeys(f"{t['modelos'][m][0]}: {u}" if varios else u for m, u in umbrales.items()))])
        filas.append(["Qué se le pide", "<br>".join(
            " · ".join(f"«{p}»" for p in frases) + f" ([lista]({base}../{archivo}))" for archivo, frases in self.palabras(id_).items())])
        if lecturas := self.lecturas(id_):
            filas.append(["Reglas", "<br>".join(regla(*x) for x in lecturas)])
        filas.append(["Material", self.ev.texto(self.material(id_), base, id_)])
        if self.receta[id_].get("clips"):
            cada = self.un_cuadro_de_cada(id_)
            filas.append(["Cuadros que se miran", "todos (30 por segundo)" if cada == 1 else f"uno de cada {cada}"])
        return tabla(["", ""], filas)

    # -- las tablas para ordenar o descargar

    def modelo_en_csv(self, id_: str) -> list[Any]:
        modelos = self.modelos(id_)
        return [" + ".join(self.textos["modelos"][m][0] for m in modelos), " + ".join(str(self.textos["modelos"][m][1] or "") for m in modelos),
                " + ".join(self.umbral(id_, m).replace(",", ".") for m in modelos)]

    def csv_de_alertas(self) -> str:
        filas = []
        for id_ in self.ev.pruebas:
            if "clips" not in self.receta[id_] or id_.split("-")[0] not in ("ALR", "DEN"):
                continue
            nombres = self.ev.nombres_de_lecturas(id_)
            for lectura, patrones, seguimiento in self.lecturas(id_):
                c = self.ev.cifras(id_, lectura)
                filas.append([
                    id_, nombres[lectura], self.textos["clips"][self.receta[id_]["clips"]], *self.modelo_en_csv(id_),
                    " + ".join(Path(a).stem for a in self.palabras(id_)), patrones, self.textos["seguimiento"].get(seguimiento, ""),
                    self.un_cuadro_de_cada(id_), c["clips"], c["clips_neg"], c["episodios_evaluables"], c["aciertos"], c["perdidos"],
                    c["falsas_alarmas_en_positivos"], c["falsas_alarmas"], c["re_alertas"], c["precision"], c["recall"], c["f1"]])
        return en_csv(["prueba", "lectura", "material", "modelo", "pixeles", "umbrales", "palabras", "reglas", "seguimiento", "un_cuadro_de_cada",
                       "clips", "clips_sin_infraccion", "episodios", "detectados", "perdidos", "falsas_alarmas_en_clips_con_infraccion",
                       "falsas_alarmas_en_clips_sin_infraccion", "avisos_repetidos", "precision", "recall", "f1"], filas)

    def csv_por_clip(self) -> str:
        """Las mismas pruebas y lecturas que `csv_de_alertas`, abiertas clip por clip."""
        filas = []
        for id_ in self.ev.pruebas:
            if "clips" not in self.receta[id_] or id_.split("-")[0] not in ("ALR", "DEN"):
                continue
            nombres = self.ev.nombres_de_lecturas(id_)
            for lectura, *_ in self.lecturas(id_):
                filas += [[id_, nombres[lectura], *clip.values()] for clip in por_clip(self.ev.carpeta(id_, lectura))]
        return en_csv(["prueba", "lectura", "clip", "segundos", "infracciones", "detectadas", "falsas_alarmas", "avisos_repetidos"], filas)

    def csv_de_imagenes(self) -> str:
        filas, clases = [], self.ev.textos["clases"]
        for id_ in (i for i in self.ev.pruebas if i.startswith("IMG-")):
            resultado = leer_json(GEN2 / id_ / "resultado.json")
            medidas = [(id_, self.modelo_en_csv(id_), resultado["metricas"])]
            if comparador := resultado.get("comparador"):
                de = self.receta[id_]["comparador"]
                umbral = self.umbral(de["de"], self.modelos(de["de"])[0], de["umbral"])
                otro = self.modelo_en_csv(de["de"])[:2] + [umbral.replace(",", ".")]
                medidas.append((f"{id_} (comparación)", otro, comparador["metricas"]))
            for nombre, modelo, m in medidas:
                for clave, fuente in self.ev.textos["fuentes"].items():
                    if any(f"{clave}.{c}" in m for c in clases):
                        filas.append([nombre, *modelo, fuente, *(m.get(f"{clave}.{c}", "") for c in clases), ""])
                filas.append([nombre, *modelo, "Total (6.477)", *(m[f"ap50_{c}"] for c in clases), m["mAP50"]])
        return en_csv(["prueba", "modelo", "pixeles", "umbrales", "fuente", *(f"ap50_{n.lower().replace(' ', '_')}" for n in clases.values()), "map50"], filas)

    def csv_de_cifras(self) -> str:
        """Todas las cifras de resumen de las 55, una por fila."""
        ocultas, filas = set(self.ev.textos["cifras_que_no_se_muestran"]), []
        for id_, prueba in self.ev.pruebas.items():
            nombres = self.ev.nombres_de_lecturas(id_)
            resumenes = [("", prueba["resumen"]), *((nombres[x["nombre"]], x["resumen"]) for x in prueba["lecturas"] or [])]
            for lectura, resumen in resumenes:
                for f in resumen:
                    if f["clave"] not in ocultas and f["valor"] is not None:
                        valor = f["valor"] if isinstance(f["valor"], (int, float)) and not isinstance(f["valor"], bool) else formatear(f["valor"])
                        filas.append([id_, lectura, self.ev.rotulo(f["nombre_consola"] or f["nombre"]), valor, f["unidad"] or ""])
        return en_csv(["prueba", "lectura", "medida", "valor", "unidad"], filas)


def por_clip(carpeta: Path) -> list[dict[str, Any]]:
    """Lo que dio cada clip en una lectura, desde sus evaluaciones."""
    evaluaciones = {ruta.stem.removeprefix("eval_"): leer_json(ruta) for ruta in sorted((carpeta / "evals").glob("eval_*.json"))}
    return [{"clip": clip, "segundos": round(e["observed_duration_ms"] / 1000, 1), "infracciones": e["expected_alerts_count"],
             "detectadas": e["matched_alerts_count"], "falsas_alarmas": e["unexpected_alerts_count"], "avisos_repetidos": e["re_alerts_count"]}
            for clip, e in evaluaciones.items()]


def en_csv(columnas: list[str], filas: list[list[Any]]) -> str:
    """Los decimales van con punto, como los espera una planilla o un programa."""
    salida = io.StringIO(newline="")
    escritor = csv.writer(salida, lineterminator="\n")
    escritor.writerow(columnas)
    escritor.writerows(filas)
    return salida.getvalue()
