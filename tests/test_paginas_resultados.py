"""Las páginas de `results/` están al día, sus enlaces existen y se entienden sin haber estado en el proyecto."""

from __future__ import annotations

import re
from collections import Counter
from csv import DictReader
from pathlib import Path

import pytest

from tools.paginas_resultados.generar import GEN2, RAIZ, paginas

NO_SE_DICE = re.compile(
    r"campe[oó]n|especialista|tribunal|jurado|generaci[oó]n [12]\b|\bdoc \d|docs/(operacion|nucleo|decisiones|informe|sintesis)|/home/"
    r"|ADR-\d|\bEPP\b|\{|\[\[",
    re.IGNORECASE,
)


@pytest.fixture(scope="module")
def generadas() -> dict[Path, str]:
    return paginas()


def test_estan_al_dia(generadas: dict[Path, str]) -> None:
    viejas = [str(r.relative_to(RAIZ)) for r, texto in generadas.items() if not r.exists() or r.read_text(encoding="utf-8") != texto]
    assert not viejas, f"correr `python -m tools.paginas_resultados`: {viejas}"


def test_hay_una_por_carpeta(generadas: dict[Path, str]) -> None:
    pruebas = {p.parent.name for p in (RAIZ / "experiments" / "evidencia").glob("*/prueba.yaml")}
    con_pagina = {r.parent.name for r in generadas if r.parent.parent == GEN2}
    assert pruebas <= con_pagina
    assert con_pagina == {p.name for p in GEN2.iterdir() if p.is_dir()}


def ancla(titulo: str) -> str:
    """El ancla que GitHub le pone a un título."""
    return re.sub(r"[^\w\- ]", "", titulo.lower()).replace(" ", "-")


def test_los_enlaces_existen(generadas: dict[Path, str]) -> None:
    rotos = []
    for ruta, texto in {**generadas, GEN2 / "README.md": (GEN2 / "README.md").read_text(encoding="utf-8")}.items():
        for destino in re.findall(r"\]\((?!https?:)([^)\s]+)\)", texto):
            archivo, _, titulo = destino.partition("#")
            apunta = (ruta.parent / archivo).resolve() if archivo else ruta
            if not apunta.exists() or (titulo and titulo not in map(ancla, re.findall(r"^#+ (.+)$", apunta.read_text(encoding="utf-8"), re.M))):
                rotos.append(f"{ruta.relative_to(RAIZ)} → {destino}")
    assert not rotos


def test_no_usan_palabras_internas(generadas: dict[Path, str]) -> None:
    dichas = [f"{r.relative_to(RAIZ)}: {m[0]}" for r, texto in generadas.items() for m in NO_SE_DICE.finditer(texto)]
    assert not dichas


def test_los_clips_suman_lo_que_dice_la_prueba(generadas: dict[Path, str]) -> None:
    def filas(nombre: str) -> list[dict[str, str]]:
        return list(DictReader(generadas[RAIZ / "results" / "tablas" / nombre].splitlines()))

    suma: dict[tuple[str, str], Counter] = {}
    for f in filas("alertas-por-clip.csv"):
        falsas = "falsas_alarmas_en_clips_con_infraccion" if int(f["infracciones"]) else "falsas_alarmas_en_clips_sin_infraccion"
        suma.setdefault((f["prueba"], f["lectura"]), Counter()).update({
            "clips": 1, "episodios": int(f["infracciones"]), "detectados": int(f["detectadas"]), falsas: int(f["falsas_alarmas"]),
            "avisos_repetidos": int(f["avisos_repetidos"])})
    columnas = ["clips", "episodios", "detectados", "falsas_alarmas_en_clips_con_infraccion", "falsas_alarmas_en_clips_sin_infraccion", "avisos_repetidos"]
    pruebas = {(f["prueba"], f["lectura"]): [int(f[c]) for c in columnas] for f in filas("alertas.csv")}
    assert pruebas == {quien: [s[c] for c in columnas] for quien, s in suma.items()}
