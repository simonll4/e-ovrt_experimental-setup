"""`correr <ID> --enmienda`: rehacer solo una lectura derivada de una prueba que ya corrió.

Hasta el 2026-11-23 un pre-registro cambiado tenía una sola salida, `--forzar`: archivar la carpeta y
empezar de cero. Alcanza para una relectura (minutos), pero no para una prueba cuya lectura por sujeto es
una variante de horas de inferencia (ALR-09, ALR-11, ALR-12), ni para las tomas en vivo, que llevan
descartes firmados a mano. La enmienda del asociador (ADR-021, doc 134 §13.24) cambia justo eso: la
relectura por sujeto, y nada más.

Invariantes que estos tests fijan:
  - **Se rehace solo lo que cambió.** La inferencia y las variantes que no cambiaron no se vuelven a correr.
  - **Lo anterior no se borra:** queda en `enmiendas/<fecha>/`, con el pre-registro viejo y su resultado.
  - **El veredicto no se hereda:** el resultado archivado se lleva su firma; lo rehecho se firma de nuevo.
  - **Si cambió algo más que la lectura derivada, no es una enmienda:** se rechaza y pide `--forzar`.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest
import yaml
from test_evidencia_driver import (  # noqa: F401 — `banco` es un fixture
    RECETA_INFERENCIA,
    ConsolaFalsa,
    ConsolaSujeto,
    _entorno,
    _prueba,
    _sesion,
    banco,
)

from tools.evidencia import catalogo as cat
from tools.evidencia.entorno import REPO
from tools.evidencia.familias import Contexto, analisis, clips, errores, rodaje, vivo
from tools.evidencia.registro import Carpeta, PreRegistroCambiado

SUJETO = {"patrones": "cr01_cr02_v2_subject", "activos": ["CR-01", "CR-02"], "track_persons": True}
ANTERIOR = {**SUJETO, "tracker": {"type": "simple_iou"}}
BOTSORT = {**SUJETO, "tracker": {"type": "botsort"}}
ESCENA_B = {"patrones": "cr01_cr02_hyb_or_v1", "activos": ["CR-01"]}


def _reescribir(ruta: Path, **cambios) -> None:
    datos = yaml.safe_load(ruta.read_text(encoding="utf-8"))
    datos.update(cambios)
    ruta.write_text(yaml.safe_dump(datos, allow_unicode=True), encoding="utf-8")


def _clips_con_variantes(ent, variantes):
    receta = {**RECETA_INFERENCIA, "variantes": variantes}
    ruta = _prueba(ent.ws.parent / "cat" / "ALR-09", "ALR-09", receta=receta)
    prueba = cat.cargar_prueba(ruta)
    consola = ConsolaFalsa(ent)
    ctx = Contexto(ent=ent, consola=consola, catalogo={"ALR-09": prueba}, avisar=lambda *_: None)
    carpeta = Carpeta(ent, prueba)
    carpeta.preparar()
    assert clips.correr(ctx, prueba, carpeta)["estado"] == "completo"
    return ruta, consola


def test_la_enmienda_rehace_solo_la_variante_que_cambio(banco):  # noqa: F811
    ruta, consola = _clips_con_variantes(banco, [{"nombre": "sujeto", "control": ANTERIOR},
                                                 {"nombre": "otra_regla", "control": ESCENA_B}])
    antes = len(consola.manifiestos)
    assert antes == 6  # 2 clips × (inferencia + 2 variantes)
    carpeta = Carpeta(banco, cat.cargar_prueba(ruta))
    resultado = carpeta.leer("resultado.json")
    resultado["veredicto"]["confirmado"] = {"valor": "otra_combinacion", "quien": "equipo"}
    carpeta.escribir("resultado.json", resultado)
    corrida_previa = carpeta.corridas()["a_p1_c02"]

    # La enmienda: `sujeto` cambia de asociador y se agrega una variante.
    _reescribir(ruta, receta={**RECETA_INFERENCIA, "variantes": [
        {"nombre": "sujeto", "control": BOTSORT},
        {"nombre": "otra_regla", "control": ESCENA_B},
        {"nombre": "sujeto_bytetrack", "control": {**SUJETO, "tracker": {"type": "bytetrack"}}}]})
    prueba = cat.cargar_prueba(ruta)
    carpeta = Carpeta(banco, prueba)
    with pytest.raises(PreRegistroCambiado, match="--enmienda"):
        carpeta.preparar()
    carpeta.preparar(enmienda=True)

    (archivo,) = (carpeta.dir / "enmiendas").iterdir()
    assert yaml.safe_load((archivo / "prueba.yaml").read_text())["receta"]["variantes"][0]["control"] == ANTERIOR
    assert json.loads((archivo / "resultado.json").read_text())["veredicto"]["confirmado"]["valor"] == "otra_combinacion"
    assert not (carpeta.dir / "resultado.json").exists(), "lo rehecho se vuelve a firmar"
    assert (archivo / "variantes" / "sujeto" / "evals" / "eval_a_p1_c02.json").is_file()
    assert not (carpeta.dir / "variantes" / "sujeto").exists()
    assert (carpeta.dir / "variantes" / "otra_regla" / "evals" / "eval_a_p1_c02.json").is_file()
    retiradas = json.loads((archivo / "corridas_retiradas.json").read_text())
    assert set(retiradas) == {"a_p1_c02", "a_p1_c03"} and set(retiradas["a_p1_c02"]) == {"sujeto"}
    assert "--enmienda" in (carpeta.dir / "comandos.txt").read_text()

    ctx = Contexto(ent=banco, consola=consola, catalogo={"ALR-09": prueba}, avisar=lambda *_: None, enmienda=True)
    assert clips.correr(ctx, prueba, carpeta)["estado"] == "completo"
    nuevos = consola.manifiestos[antes:]
    assert len(nuevos) == 4, "2 clips × (la variante que cambió + la nueva); ni la inferencia ni `otra_regla`"
    assert all(m["runs"]["media"].get("reuse_run_id") for m in nuevos), "son relecturas: no hay inferencia nueva"
    asociadores = sorted(yaml.safe_load(Path(m["runs"]["control"]["config"]).read_text())["input"]["tracker"]["type"]
                         for m in nuevos)
    assert asociadores == ["botsort", "botsort", "bytetrack", "bytetrack"]
    ahora = carpeta.corridas()["a_p1_c02"]
    assert ahora["media_run_id"] == corrida_previa["media_run_id"]
    assert ahora["variantes"]["otra_regla"] == corrida_previa["variantes"]["otra_regla"]
    assert ahora["variantes"]["sujeto"]["control_run_id"] != corrida_previa["variantes"]["sujeto"]["control_run_id"]
    resultado = carpeta.leer("resultado.json")
    assert resultado["estado"] == "completo" and resultado["veredicto"]["confirmado"] is None
    assert set(resultado["variantes"]) == {"sujeto", "otra_regla", "sujeto_bytetrack"}


def test_la_enmienda_de_una_prueba_de_inferencia_no_toca_el_modelo_cargado(banco):  # noqa: F811
    """Encontrado en el ensayo del 2026-11-23: al enmendar ALR-09 el driver pedía la instancia de su
    modelo aunque no quedara nada por inferir. En la Victus habría cambiado el modelo de la GPU."""
    ruta, _ = _clips_con_variantes(banco, [{"nombre": "sujeto", "control": ANTERIOR}])
    carpeta = Carpeta(banco, cat.cargar_prueba(ruta))
    modelo_registrado = carpeta.leer("configuracion.json")["modelo_cargado"]
    assert modelo_registrado
    _reescribir(ruta, receta={**RECETA_INFERENCIA, "variantes": [{"nombre": "sujeto", "control": BOTSORT}]})
    prueba = cat.cargar_prueba(ruta)
    carpeta = Carpeta(banco, prueba)
    carpeta.preparar(enmienda=True)
    otro = ConsolaFalsa(banco, modelo="mock")  # hay otro modelo cargado: a la relectura no le importa
    otro.n = 100
    ctx = Contexto(ent=banco, consola=otro, catalogo={"ALR-09": prueba}, avisar=lambda *_: None, enmienda=True)
    assert clips.correr(ctx, prueba, carpeta)["estado"] == "completo"
    assert otro.activadas == [], "no se activa ninguna instancia"
    assert len(otro.manifiestos) == 2 and all(m["runs"]["media"].get("reuse_run_id") for m in otro.manifiestos)
    assert carpeta.leer("configuracion.json")["modelo_cargado"] == modelo_registrado


def test_la_enmienda_retira_una_variante_que_el_pre_registro_ya_no_trae(banco):  # noqa: F811
    ruta, consola = _clips_con_variantes(banco, [{"nombre": "sujeto", "control": ANTERIOR},
                                                 {"nombre": "otra_regla", "control": ESCENA_B}])
    antes = len(consola.manifiestos)
    _reescribir(ruta, receta={**RECETA_INFERENCIA, "variantes": [{"nombre": "sujeto", "control": ANTERIOR}]})
    prueba = cat.cargar_prueba(ruta)
    carpeta = Carpeta(banco, prueba)
    carpeta.preparar(enmienda=True)
    ctx = Contexto(ent=banco, consola=consola, catalogo={"ALR-09": prueba}, avisar=lambda *_: None, enmienda=True)
    assert clips.correr(ctx, prueba, carpeta)["estado"] == "completo"
    assert len(consola.manifiestos) == antes, "no hay nada que correr: solo se retira y se vuelve a agregar"
    assert set(carpeta.leer("resultado.json")["variantes"]) == {"sujeto"}
    assert "otra_regla" not in carpeta.corridas()["a_p1_c02"]["variantes"]


def test_si_cambio_algo_mas_que_las_variantes_no_es_una_enmienda(banco):  # noqa: F811
    ruta, _ = _clips_con_variantes(banco, [{"nombre": "sujeto", "control": ANTERIOR}])
    _reescribir(ruta, receta={**RECETA_INFERENCIA, "control": ESCENA_B,
                              "variantes": [{"nombre": "sujeto", "control": BOTSORT}]})
    carpeta = Carpeta(banco, cat.cargar_prueba(ruta))
    with pytest.raises(PreRegistroCambiado, match=r"cambió\s+también \['control'\].*--forzar"):
        carpeta.preparar(enmienda=True)
    assert not (carpeta.dir / "enmiendas").exists(), "una enmienda rechazada no toca nada"
    assert carpeta.leer("resultado.json")["estado"] == "completo"


def test_un_cambio_de_texto_solo_actualiza_la_copia_del_pre_registro(banco):  # noqa: F811
    """La pregunta o el título pueden precisarse sin rehacer nada: la receta es la misma."""
    ruta, consola = _clips_con_variantes(banco, [{"nombre": "sujeto", "control": ANTERIOR}])
    antes = len(consola.manifiestos)
    _reescribir(ruta, titulo="el mismo, mejor dicho")
    prueba = cat.cargar_prueba(ruta)
    carpeta = Carpeta(banco, prueba)
    carpeta.preparar(enmienda=True)
    ctx = Contexto(ent=banco, consola=consola, catalogo={"ALR-09": prueba}, avisar=lambda *_: None, enmienda=True)
    assert clips.correr(ctx, prueba, carpeta)["estado"] == "completo"
    assert len(consola.manifiestos) == antes
    assert "el mismo, mejor dicho" in (carpeta.dir / "prueba.yaml").read_text(encoding="utf-8")


def test_una_familia_sin_lecturas_derivadas_no_admite_enmienda(tmp_path, monkeypatch):
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    ruta = _prueba(tmp_path / "cat", "SEG-01", familia="analisis", receta={"bancos": {"rodaje": "ALR-01"}})
    Carpeta(ent, cat.cargar_prueba(ruta)).preparar()
    _reescribir(ruta, receta={"bancos": {"rodaje": "ALR-01"}, "asociadores": {"botsort": {"type": "botsort"}}})
    with pytest.raises(PreRegistroCambiado, match="no tiene lecturas derivadas.*--forzar"):
        Carpeta(ent, cat.cargar_prueba(ruta)).preparar(enmienda=True)


def test_la_enmienda_de_las_tomas_rehace_la_relectura_por_sujeto_y_conserva_los_descartes(tmp_path, monkeypatch):
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    ent.media_runs.mkdir(parents=True)
    ent.control_runs.mkdir(parents=True)
    ent.patrones.mkdir(parents=True)
    shutil.copy(REPO.parent / "e-ovrt_control-plane/configs/patterns/cr01_cr02_v2_subject.yaml", ent.patrones)
    sesiones = tmp_path / "sesiones"
    shutil.copy(REPO / "experiments/evidencia/RT-04/escenas.json", tmp_path / "escenas.json")
    receta = {"escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones), "sujeto": ANTERIOR}
    ruta = _prueba(tmp_path / "cat", "RT-04", familia="rodaje", receta=receta)
    alerta = {"alert_id": "al-1", "condition_id": "CR-01", "subject_key": "CR-01:oak",
              "first_evidence_unit_id": "u10", "unit_id": "u30"}
    for sid in ("demo_a_P1", "demo_b_P1"):
        _sesion(ent, sesiones, sid, "P1", alertas=[alerta], eventos=[], marcas=None, testigo=[])
    prueba = cat.cargar_prueba(ruta)
    consola = ConsolaSujeto(ent)
    carpeta = Carpeta(ent, prueba)
    carpeta.preparar()
    carpeta.escribir("descartes.json", {"demo_b_P1": {"motivo": "alguien cruzó el cuadro", "quien": "equipo"}})
    rodaje.correr(Contexto(ent=ent, consola=consola, catalogo={"RT-04": prueba}, avisar=lambda *_: None), prueba, carpeta)
    assert len(consola.manifiestos) == 1, "la descartada no se relee"
    control_antes = carpeta.corridas()["demo_a_P1"]["sujeto"]["control_run_id"]

    _reescribir(ruta, receta={**receta, "sujeto": BOTSORT})
    prueba = cat.cargar_prueba(ruta)
    carpeta = Carpeta(ent, prueba)
    carpeta.preparar(enmienda=True)
    (archivo,) = (carpeta.dir / "enmiendas").iterdir()
    assert json.loads((archivo / "corridas_retiradas.json").read_text())["demo_a_P1"]["control_run_id"] == control_antes
    assert carpeta.leer("descartes.json")["demo_b_P1"]["motivo"] == "alguien cruzó el cuadro"
    rodaje.correr(Contexto(ent=ent, consola=consola, catalogo={"RT-04": prueba}, avisar=lambda *_: None, enmienda=True),
                  prueba, carpeta)
    assert len(consola.manifiestos) == 2, "se relee la toma que cuenta, una vez"
    config = yaml.safe_load(Path(consola.manifiestos[1]["runs"]["control"]["config"]).read_text())
    assert config["input"]["tracker"] == {"type": "botsort"} and config["input"]["track_persons"] is True
    assert carpeta.corridas()["demo_a_P1"]["sujeto"]["control_run_id"] != control_antes
    assert [n["session_id"] for n in carpeta.leer("resultado.json")["metricas"]["no_evaluables"]] == ["demo_b_P1"]


# --- las otras piezas de la enmienda del asociador ---------------------------------------------


def test_una_campana_del_remuestreo_puede_ser_la_variante_de_una_prueba(tmp_path, monkeypatch):
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    ruta = _prueba(tmp_path / "cat", "ALR-02", receta={"tipo": "reuso"})
    prueba = cat.cargar_prueba(ruta)
    carpeta = Carpeta(ent, prueba)
    carpeta.preparar()
    carpeta.resultado({"estado": "completo"})
    fila = {"matched_alerts_count": 1, "missed_alerts_count": 0, "unexpected_alerts_count": 0,
            "applicability_state": "computed", "scenario_id": "a_p1_c02"}
    carpeta.escribir("evals/eval_a_p1_c02.json", fila)
    carpeta.escribir("variantes/escena_persona_070/evals/eval_a_p1_c02.json", {**fila, "matched_alerts_count": 0,
                                                                              "missed_alerts_count": 1})
    ctx = Contexto(ent=ent, consola=None, catalogo={"ALR-02": prueba}, avisar=lambda *_: None)
    assert analisis._cargar_evals(ctx, "ALR-02")["a_p1_c02"]["matched"] == 1
    variante = analisis._cargar_evals(ctx, {"prueba": "ALR-02", "variante": "escena_persona_070"})
    assert variante["a_p1_c02"] == {"matched": 0, "missed": 1, "fp": 0, "t_alert": None, "aplicable": True}
    with pytest.raises(FileNotFoundError, match="no_existe"):
        analisis._cargar_evals(ctx, {"prueba": "ALR-02", "variante": "no_existe"})


def test_una_identidad_provisional_no_cuenta_como_un_track():
    """Una persona sin track informado recibe una identidad de un solo cuadro (`untracked_…`). Contarla
    inflaría los cambios de identidad con algo que el asociador nunca siguió: se saca y se cuenta aparte."""
    pytest.importorskip("numpy")
    cuadros = {0: {"personas": {"subject_001": ([0, 0, 10, 10], 0.9), "untracked_0_1": ([50, 0, 60, 10], 0.4)}},
               1: {"personas": {"subject_001": ([0, 0, 10, 10], 0.9)}},
               2: {"personas": {"untracked_2_0": ([0, 0, 10, 10], 0.5)}}}
    assert errores._sin_provisionales(cuadros) == (4, 2)
    assert [sorted(c["personas"]) for c in cuadros.values()] == [["subject_001"], ["subject_001"], []]
    referencia = {f: [("p1", [0, 0, 10, 10], {}, False)] for f in range(3)}
    res = errores.fragmentacion_clip(referencia, cuadros, 30.0)
    assert res["tracks_por_persona"] == [1] and res["cambios_de_identidad"] == 0
    assert res["cobertura"] == pytest.approx(2 / 3, abs=1e-4), "el cuadro sin identidad baja la cobertura"


def test_la_paridad_por_sujeto_usa_el_mismo_arnes_que_la_de_escena():
    assert vivo._PRUEBAS["RT-10"] is vivo._PRUEBAS["RT-02"]
