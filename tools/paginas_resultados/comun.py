"""Lo que comparten las páginas y las tablas: las rutas, la lectura de archivos y el formato de los números."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import yaml

RAIZ = Path(__file__).resolve().parents[2]
GEN2 = RAIZ / "results" / "gen2"
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()


def leer_json(ruta: Path) -> Any:
    return json.loads(ruta.read_text(encoding="utf-8"))


def leer_yaml(ruta: Path) -> dict:
    return yaml.safe_load(ruta.read_text(encoding="utf-8"))


def numero(valor: float, decimales: int) -> str:
    """1234.5 → «1.234,5»."""
    return f"{valor:,.{decimales}f}".replace(",", "~").replace(".", ",").replace("~", ".")


def formatear(valor: Any, fmt: str | None = None, unidad: str | None = None) -> str:
    if valor is None:
        return "—"
    if isinstance(valor, bool):
        return "sí" if valor else "no"
    if isinstance(valor, str):
        if valor == "ok":
            return "sí"
        partes = re.fullmatch(r"(\d+)/(\d+)(?: \(.*\))?", valor)
        return f"{partes[1]} de {partes[2]}" if partes else valor
    if fmt and fmt.startswith("%"):
        return f"{numero(valor * 100, int(fmt[1:] or 0))} %"
    if fmt:
        signo = "+" if fmt.startswith("+") and valor > 0 else ""
        texto = signo + numero(valor, int(fmt.lstrip("+")))
    elif isinstance(valor, int):
        texto = numero(valor, 0)
    else:
        texto = numero(valor, {"ms": 1, "s": 1, "fps": 2}.get(unidad or "", 3))
    return f"{texto} {unidad}" if unidad else texto


def fecha_llana(iso: str) -> str:
    a, m, d = (int(x) for x in iso[:10].split("-"))
    return f"{d} de {MESES[m - 1]} de {a}"


def momento(iso: str) -> str:
    """«2026-10-30T04:10:31+00:00» → «30 de octubre de 2026, 04:10 UTC» (todas las fechas de la evidencia están en UTC)."""
    return f"{fecha_llana(iso)}, {iso[11:16]} UTC"


def tabla(columnas: list[str], filas: list[list[Any]]) -> str:
    def fila(celdas: list[Any]) -> str:
        return "| " + " | ".join(str(c).replace("\n", " ").replace("|", "\\|") for c in celdas) + " |"

    return "\n".join([fila(columnas), "|" + "---|" * len(columnas), *(fila(f) for f in filas)])
