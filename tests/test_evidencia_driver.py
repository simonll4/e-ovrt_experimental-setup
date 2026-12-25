"""Driver de evidencia de la generación 2 (tools/evidencia, doc 134).

Sin servicios: la consola es un doble en memoria que «corre» cada experimento escribiendo
los artefactos que dejaría la plataforma. El catálogo y los prompt sets son los reales.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest
import yaml

from tools.evidencia import catalogo as cat
from tools.evidencia import herramientas
from tools.evidencia.__main__ import main as cli
from tools.evidencia.comparar import proponer
from tools.evidencia.entorno import REPO, Entorno
from tools.evidencia.familias import Contexto, DependenciaIncompleta, clips
from tools.evidencia.huellas import (
    HuellaInvalida,
    armar_prompts,
    coincide,
    hash_clases,
    sha256_archivo,
    verificar_lista,
)
from tools.evidencia.registro import Carpeta, PreRegistroCambiado

CATALOGO = REPO / "experiments" / "evidencia"
V2_SHORT = {
    "set_id": "cr01_cr02_v2_short",
    "fuente": "prompts/cr01_cr02_v2_short.yaml",
    "clases": ["person", "helmet", "vest"],
    "frozen": {"prompts/cr01_cr02_v2_short.yaml": "df81fd48b6daf8924b5fb66aa1ce4acc0c880ac6ed8cd1245c6aca1babdb309a"},
}


# --- catálogo ------------------------------------------------------------------------


def test_el_catalogo_real_carga_y_tiene_las_49_pruebas():
    catalogo = cat.cargar_catalogo(CATALOGO)
    assert len(catalogo) == 55  # ✎ 11-04: RT-09 (doc 134 §13.18); ✎ 11-12: ALR-11…14 (§13.23); ✎ 11-23: RT-10 (§13.24); ✎ 11-24: IMG-05, ALR-15…17, EXT-02 (§13.25)
    # la enmienda del §13.23 (2026-11-12, después de F7): YOLOE-26s en los bancos de clips y la sensibilidad
    # de la regla a sus umbrales de EPP, sobre las mismas detecciones del campeón (sin re-inferir)
    assert {catalogo[i].receta["instancia"] for i in ("ALR-11", "ALR-12")} == {"mp-yoloe-26s"}
    assert (catalogo["ALR-13"].receta["reusa"], catalogo["ALR-14"].receta["reusa"]) == ("ALR-01", "ALR-07")
    for pid in ("ALR-13", "ALR-14"):
        patrones = [catalogo[pid].receta["control"]["patrones"],
                    *(v["control"]["patrones"] for v in catalogo[pid].receta["variantes"])]
        assert all(p.startswith("cr01_cr02_v2_sens_") for p in patrones) and len(set(patrones)) == 6
    assert {"ALR-01", "ALR-02", "IMG-01", "PER-03", "RT-04", "RT-05", "DIST-01", "GT-02"} <= set(catalogo)
    # la enmienda del doc 137 (2026-10-29)
    assert {"ALR-09", "ALR-10", "IMG-04", "ERR-01", "ERR-02", "SEG-01", "VIS-01"} <= set(catalogo)
    # la enmienda del doc 134 §13.13 (2026-11-01): la cámara IP del guion en vivo
    assert catalogo["RT-06"].fase == "F7" and catalogo["RT-06"].familia == "rodaje"
    # la del §13.14 (2026-11-01): el chaleco amarillo aparte; RT-04/05/06 fijan el de julio
    assert catalogo["RT-07"].receta["chaleco"] == "amarillo"
    assert {catalogo[i].receta["chaleco"] for i in ("RT-04", "RT-05", "RT-06")} == {"julio"}
    # §13.15: el amarillo también con la cámara IP
    assert catalogo["RT-08"].receta["chaleco"] == "amarillo" and catalogo["RT-08"].receta["fuente"] == "rtsp"
    for prueba in catalogo.values():
        assert prueba.familia in cat.FAMILIAS


def test_seleccionar_una_fase_respeta_dependencias():
    catalogo = cat.cargar_catalogo(CATALOGO)
    orden = [p.id for p in cat.seleccionar(catalogo, ["F3", "F5"])]
    assert orden.index("ALR-01") < orden.index("ALR-02")
    assert orden.index("ALR-07") < orden.index("ALR-08")
    assert orden.index("ALR-02") < orden.index("GT-02")
    assert "IMG-01" not in orden


CONTRASTES = {"ALR-03", "ALR-04", "ALR-05", "ALR-06", "IMG-02", "IMG-03", "PER-02"}


def test_los_contrastes_se_regeneran_con_sus_fases():
    # Enmienda del 2026-10-30 (doc 134 §13.10): todo se corre en la Victus.
    catalogo = cat.cargar_catalogo(CATALOGO)
    assert not [p.id for p in catalogo.values() if p.estado == "no_se_regenera"]
    for objetivo in (["todas"], ["F3", "F4", "F5"]):
        assert CONTRASTES <= {p.id for p in cat.seleccionar(catalogo, objetivo)}
    orden = [p.id for p in cat.seleccionar(catalogo, ["F3", "F5"])]
    assert orden.index("ALR-04") < orden.index("ALR-05") < orden.index("GT-02")
    assert orden.index("ALR-06") < orden.index("GT-02")
    for pid in CONTRASTES:
        assert catalogo[pid].gen1.get("cifras") or catalogo[pid].gen1.get("referencia"), pid


def test_las_pruebas_con_base_que_no_corrieron_declaran_otra_combinacion():
    # Doc 134 §13.11: `esperado` decía `otra_combinacion` desde la enmienda del 10-30, pero el driver
    # lee `gen1.relacion` (comparar.proponer) y sin la clave proponía `a_revisar`. ALR-03 y ALR-06
    # ya habían corrido en F3 cuando se vio: su pre-registro no se toca (una prueba no se re-ajusta)
    # y su veredicto lo confirma una persona. IMG-02 y PER-02 se corrigieron antes de F4.
    catalogo = cat.cargar_catalogo(CATALOGO)
    for pid in ("IMG-02", "PER-02"):
        assert catalogo[pid].gen1.get("relacion") == "otra_combinacion", pid
        assert catalogo[pid].gen1.get("motivo"), pid
        assert "otra_combinacion" in catalogo[pid].datos.get("veredictos_posibles", []), pid
    for pid in ("ALR-03", "ALR-06"):
        assert "relacion" not in catalogo[pid].gen1, f"{pid} corrió en F3 con el pre-registro sin la clave"


def test_no_se_regenera_exige_motivo_y_cifra_vigente(tmp_path):
    ruta = _prueba(tmp_path, "ALR-03", estado="no_se_regenera")
    with pytest.raises(cat.CatalogoInvalido, match="dice por qué"):
        cat.cargar_prueba(ruta)
    ruta = _prueba(tmp_path / "b", "ALR-03", estado="no_se_regenera", no_se_regenera="contraste")
    with pytest.raises(cat.CatalogoInvalido, match="cifra vigente"):
        cat.cargar_prueba(ruta)


def test_gt02_evalua_solo_las_conclusiones_de_las_campanas_que_corren():
    from tools.evidencia.familias.analisis import CHEQUEOS, chequeos_para

    receta = cat.cargar_catalogo(CATALOGO)["GT-02"].receta
    evaluables, solo_gen1 = chequeos_para(receta["campanas"])
    assert solo_gen1 == [] and set(evaluables) == set(CHEQUEOS) and len(evaluables) == 12
    parcial, faltan = chequeos_para(["T1", "G1", "R1", "R2", "R3", "R4", "R5", "R6", "I1", "I2"])
    assert sorted(faltan) == ["C2_T1>=T2", "C3_D1_prec<0.5", "C4_T1>H1", "C5_T1>B1"]
    assert len(parcial) == 8


def test_seleccionar_rechaza_objetivos_desconocidos():
    with pytest.raises(cat.CatalogoInvalido):
        cat.seleccionar(cat.cargar_catalogo(CATALOGO), ["ZZZ-99"])


def _prueba(tmp_path: Path, pid: str, **datos) -> Path:
    carpeta = tmp_path / pid
    carpeta.mkdir(parents=True)
    contenido = {"schema": "prueba.gen2.v1", "id": pid, "titulo": "t", "fase": "F3", "familia": "clips", **datos}
    (carpeta / "prueba.yaml").write_text(yaml.safe_dump(contenido, allow_unicode=True), encoding="utf-8")
    return carpeta / "prueba.yaml"


def test_prueba_con_id_distinto_de_su_carpeta_es_invalida(tmp_path):
    ruta = _prueba(tmp_path, "ALR-01")
    datos = yaml.safe_load(ruta.read_text())
    datos["id"] = "ALR-02"
    ruta.write_text(yaml.safe_dump(datos))
    with pytest.raises(cat.CatalogoInvalido, match="no coincide"):
        cat.cargar_prueba(ruta)


def test_dependencia_inexistente_es_invalida(tmp_path):
    _prueba(tmp_path, "ALR-02", depende_de=["ALR-99"])
    with pytest.raises(cat.CatalogoInvalido, match="dependencias"):
        cat.cargar_catalogo(tmp_path)


# --- huellas -------------------------------------------------------------------------


def test_prompts_salen_con_la_forma_exacta_de_la_generacion_1():
    payload, constancia = armar_prompts(V2_SHORT, REPO)
    # Transcripción literal de PROMPTS en docs/operacion/datos/81-ciclo-rodaje-runner.py
    assert payload == {
        "set_inline": {
            "id": "cr01_cr02_v2_short",
            "classes": [
                {"id": "person", "phrasings": {"default": ["person"]}},
                {"id": "helmet", "phrasings": {"default": ["helmet"]}},
                {"id": "vest", "phrasings": {"default": ["vest"]}},
            ],
        },
        "active_ids": ["person", "helmet", "vest"],
    }
    assert constancia["fuentes"]["prompts/cr01_cr02_v2_short.yaml"]["status"] == "frozen"


def test_prompts_de_dos_sets_para_e_dir():
    spec = {"set_id": "edir_v1_pair_nivel_b", "clases": [
        {"id": "person", "fuente": "prompts/eind_v1.yaml"},
        {"id": "cr01_spec", "fuente": "prompts/edir_v1.yaml"},
        {"id": "cr02_obs", "fuente": "prompts/edir_v1.yaml"}]}
    payload, _ = armar_prompts(spec, REPO)
    frases = {c["id"]: c["phrasings"]["default"] for c in payload["set_inline"]["classes"]}
    assert frases == {"person": ["person"],
                      "cr01_spec": ["construction worker without safety helmet"],
                      "cr02_obs": ["person without bright colored safety clothing"]}


def test_huella_de_prompts_que_no_coincide_no_corre():
    spec = {**V2_SHORT, "frozen": {"prompts/cr01_cr02_v2_short.yaml": "0" * 64}}
    with pytest.raises(HuellaInvalida):
        armar_prompts(spec, REPO)


def test_hash_de_clases_es_el_de_la_consola():
    from eovrt_webconsole.prompt_store import classes_sha256

    clases = [{"id": "person", "phrasings": {"default": ["person"]}}]
    assert hash_clases(clases) == classes_sha256(clases)


def test_verificar_lista_acepta_crlf_y_lo_declara(tmp_path):
    lf = tmp_path / "a.json"
    lf.write_bytes(b'{\n  "x": 1\n}\n')
    esperado = sha256_archivo(lf)
    lf.write_bytes(b'{\r\n  "x": 1\r\n}\r\n')  # lo que deja un clon con autocrlf
    (tmp_path / "otro.bin").write_bytes(b"\x00\x01")
    lista = tmp_path / "lista.sha256"
    lista.write_text(f"{esperado}  a.json\n{'0' * 64}  otro.bin\n{'1' * 64}  falta.bin\n")
    res = verificar_lista(lista, tmp_path)
    assert res["ok"] == 0 and res["ok_salvo_finales_de_linea"] == 1
    assert res["fallan"] == ["otro.bin"] and res["faltan"] == ["falta.bin"]
    assert coincide(lf, esperado) == "ok_crlf"


# --- veredictos ----------------------------------------------------------------------


class _P:
    def __init__(self, gen1=None, **datos):
        self.gen1 = gen1 or {}
        self.datos = datos


def test_veredicto_identico_tolera_redondeo_a_6_decimales():
    p = _P({"referencia": {"valores": {"f1_micro": 0.84058, "matched": 29}}})
    v = proponer({"f1_micro": 0.840580000001, "matched": 29}, p)
    assert v["propuesto"] == "identico"


def test_veredicto_a_revisar_sin_causa_declarada_y_equivalente_con_causa():
    p = _P({"referencia": {"valores": {"matched": 29}}})
    assert proponer({"matched": 28}, p)["propuesto"] == "a_revisar"
    p2 = _P({"referencia": {"valores": {"matched": 29}}}, diferencia_esperada="GT corregido")
    v = proponer({"matched": 28}, p2)
    assert v["propuesto"] == "equivalente_con_diferencia" and v["diferencias"]["matched"] == {"gen2": 28, "gen1": 29}


def test_veredicto_otra_combinacion_declarada():
    p = _P({"relacion": "otra_combinacion", "motivo": "corpus distinto"})
    assert proponer({"p95": 10}, p)["propuesto"] == "otra_combinacion"


# --- registro ------------------------------------------------------------------------


def _entorno(tmp_path: Path) -> Entorno:
    return Entorno(ws=tmp_path / "ws", repo=REPO, modo="docker", consola_url="http://consola",
                   datasets_medios="/e-ovrt_datasets")


def test_pre_registro_cambiado_frena_y_forzar_archiva(tmp_path, monkeypatch):
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ruta = _prueba(tmp_path / "cat", "ALR-01")
    prueba = cat.cargar_prueba(ruta)
    carpeta = Carpeta(_entorno(tmp_path), prueba)
    carpeta.preparar()
    carpeta.guardar_corrida("a_p1_c02", {"estado": "ok"})
    ruta.write_text(ruta.read_text() + "# cambio\n")
    prueba = cat.cargar_prueba(ruta)
    carpeta = Carpeta(_entorno(tmp_path), prueba)
    with pytest.raises(PreRegistroCambiado):
        carpeta.preparar()
    carpeta.preparar(forzar=True)
    assert carpeta.corridas() == {}
    assert any(p.name.startswith("ALR-01.descartada-") for p in carpeta.dir.parent.iterdir())


def test_veredicto_confirmado_no_se_pisa_al_reagregar(tmp_path, monkeypatch):
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    prueba = cat.cargar_prueba(_prueba(tmp_path / "cat", "ALR-01"))
    carpeta = Carpeta(_entorno(tmp_path), prueba)
    carpeta.resultado({"estado": "completo", "veredicto": {"propuesto": "identico", "confirmado": None}})
    datos = carpeta.leer("resultado.json")
    datos["veredicto"]["confirmado"] = {"valor": "identico", "quien": "x"}
    carpeta.escribir("resultado.json", datos)
    carpeta.resultado({"estado": "completo", "veredicto": {"propuesto": "identico", "confirmado": None}})
    assert carpeta.leer("resultado.json")["veredicto"]["confirmado"]["quien"] == "x"
    # La firma conservada dice sobre qué resultado se dio: la prueba se volvió a correr después de firmada.
    assert carpeta.leer("resultado.json")["veredicto"]["confirmado"]["resultado_firmado"] == datos["generado"]


def test_ruta_medios_traduce_al_montaje_del_media_plane(tmp_path):
    ent = _entorno(tmp_path)
    video = ent.datasets / "datasets/raw/clip_bench/clips/a_p1_c02.mp4"
    assert ent.ruta_medios(video) == "/e-ovrt_datasets/datasets/raw/clip_bench/clips/a_p1_c02.mp4"


# --- familia clips con una consola falsa -----------------------------------------------


class ConsolaFalsa:
    """Hace lo que haría el runner de la consola: escribe los artefactos de cada plano."""

    def __init__(self, ent: Entorno, modelo="grounding-dino/gdino-tiny-560", fallar=(), unidades=None):
        self.ent = ent
        self.modelo = modelo
        self.fallar = set(fallar)
        self.unidades = unidades
        self.manifiestos: list[dict] = []
        self.activadas: list[str] = []
        self.n = 0

    def salud(self):
        return True

    def objetivo(self):
        return {"ready": True, "model": {"ref": self.modelo}}

    def instancias(self):
        return [{"name": "mp-gdino-tiny-560", "is_target": True, "ready": True}]

    def activar(self, nombre):
        self.activadas.append(nombre)

    def correr(self, manifiesto, *, timeout_s):
        self.manifiestos.append(manifiesto)
        self.n += 1
        clip = manifiesto.get("clip_id")
        if clip in self.fallar:
            return {"ok": False, "status": "failed", "media_status": "failed", "experiment_id": f"exp_{self.n}"}
        media = manifiesto["runs"]["media"]
        media_id = media.get("reuse_run_id") or (Path(media["reuse_run_dir"]).name if media.get("reuse_run_dir") else f"run_m{self.n}")
        if not (media.get("reuse_run_id") or media.get("reuse_run_dir")):
            d = self.ent.media_runs / media_id
            d.mkdir(parents=True)
            (d / "detections.jsonl").write_text("{}\n")
            (d / "summary.json").write_text(json.dumps({"status": "succeeded", "units_processed": self.unidades or 100}))
        control_id = f"ctl_{self.n}"
        c = self.ent.control_runs / control_id
        c.mkdir(parents=True)
        (c / "alerts.jsonl").write_text("")
        return {"ok": True, "status": "succeeded", "experiment_id": f"exp_{self.n}",
                "media_run_id": media_id, "control_run_id": control_id}


@pytest.fixture
def banco(tmp_path, monkeypatch):
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    clips_dir = ent.datasets / "datasets/raw/clip_bench/clips"
    clips_dir.mkdir(parents=True)
    ent.gt_banco.mkdir(parents=True)
    filas = []
    for clip in ("a_p1_c02", "a_p1_c03"):
        (clips_dir / f"{clip}.mp4").write_bytes(b"")
        (ent.gt_banco / f"{clip}.json").write_text("{}")
        filas.append({"clip_id": clip, "file": f"../../raw/clip_bench/clips/{clip}.mp4", "fps": 30, "duration_ms": 10000})
    (ent.banco / "manifest.yaml").write_text(yaml.safe_dump({"clips": filas}))
    ent.patrones.mkdir(parents=True)
    for nombre in ("cr01_cr02_v2", "cr01_cr02_v2_subject", "cr01_cr02_hyb_or_v1"):
        shutil.copy(REPO.parent / "e-ovrt_control-plane/configs/patterns" / f"{nombre}.yaml", ent.patrones)
    ent.media_runs.mkdir(parents=True)
    ent.control_runs.mkdir(parents=True)

    def evaluar(ent_, *, alertas, gt, detecciones, patrones, salida):
        salida.parent.mkdir(parents=True, exist_ok=True)
        salida.write_text(json.dumps({"alertas": str(alertas), "detecciones": str(detecciones)}))
        return ["eovrt-control", "evaluate-alerts", str(alertas)]

    monkeypatch.setattr(clips, "evaluar_alertas", evaluar)
    monkeypatch.setattr(clips, "_agregar", lambda ctx, prueba, evals_dir, v=None: {
        "positives": {"f1_micro": 0.5, "matched": len(list(Path(evals_dir).glob("eval_*.json")))},
        "negatives": {"false_positives": 0}})
    return ent


def _correr(ent, prueba_datos, consola, catalogo_extra=(), **ctx_kw):
    catalogo = {}
    for pid, datos in [("ALR-01", prueba_datos), *catalogo_extra]:
        ruta = _prueba(ent.ws.parent / "cat" / pid, pid, **datos)
        catalogo[pid] = cat.cargar_prueba(ruta)
    ctx = Contexto(ent=ent, consola=consola, catalogo=catalogo, avisar=lambda *_: None, **ctx_kw)
    prueba = catalogo[prueba_datos.get("_id", "ALR-01")]
    carpeta = Carpeta(ent, prueba)
    carpeta.preparar()
    return clips.correr(ctx, prueba, carpeta), carpeta, ctx


RECETA_INFERENCIA = {"tipo": "inferencia", "clips": ["a_p1_c02", "a_p1_c03"], "instancia": "mp-gdino-tiny-560",
                     "modelo": "grounding-dino/gdino-tiny-560", "medios": {"prompts": V2_SHORT},
                     "control": {"patrones": "cr01_cr02_v2", "activos": ["CR-01", "CR-02"]}}


def test_inferencia_dispara_un_experimento_por_clip_con_rutas_del_media_plane(banco):
    consola = ConsolaFalsa(banco)
    salida, carpeta, _ = _correr(banco, {"receta": RECETA_INFERENCIA}, consola)
    assert salida["estado"] == "completo"
    assert len(consola.manifiestos) == 2
    m = consola.manifiestos[0]
    assert m["sequencing"] == "media_first" and m["clip_id"] == "a_p1_c02"
    assert m["ground_truth"] == str(banco.gt_banco / "a_p1_c02.json")
    media = yaml.safe_load(Path(m["runs"]["media"]["config"]).read_text())
    assert media["ingest"]["config"]["path"] == "/e-ovrt_datasets/datasets/raw/clip_bench/clips/a_p1_c02.mp4"
    assert "stride" not in media["run"]  # stride 1 = el cuerpo de la gen 1, sin la clave
    control = yaml.safe_load(Path(m["runs"]["control"]["config"]).read_text())
    assert control["patterns"]["file"].endswith("cr01_cr02_v2.yaml")
    assert m["runs"]["control"]["mode"] == "replay"
    resultado = carpeta.leer("resultado.json")
    assert resultado["estado"] == "completo" and resultado["metricas"]["f1_micro"] == 0.5
    assert (carpeta.logs / "ejemplo" / "manifest.yaml").is_file()
    # Los generados no van bajo experiments/: la consola los listaría como experimentos.
    assert "experiments" not in Path(m["runs"]["control"]["config"]).parts


def test_se_retoma_donde_quedo_y_un_fallo_deja_la_prueba_parcial(banco):
    consola = ConsolaFalsa(banco, fallar={"a_p1_c03"})
    salida, carpeta, _ = _correr(banco, {"receta": RECETA_INFERENCIA}, consola)
    assert salida["estado"] == "parcial" and salida["pendientes"] == ["a_p1_c03"]
    assert carpeta.corridas()["a_p1_c03"]["estado"] == "fallo"
    consola2 = ConsolaFalsa(banco)
    consola2.n = 100
    salida2, _, _ = _correr_de_nuevo(banco, carpeta, consola2)
    assert salida2["estado"] == "completo"
    assert [m["clip_id"] for m in consola2.manifiestos] == ["a_p1_c03"]


def _correr_de_nuevo(ent, carpeta, consola):
    ctx = Contexto(ent=ent, consola=consola, catalogo={"ALR-01": carpeta.prueba}, avisar=lambda *_: None)
    return clips.correr(ctx, carpeta.prueba, carpeta), carpeta, ctx


def test_modelo_equivocado_no_corre(banco):
    consola = ConsolaFalsa(banco, modelo="grounding-dino/gdino-base-560")
    consola.instancias = lambda: [{"name": "mp-gdino-tiny-560", "is_target": True, "ready": True}]
    with pytest.raises(Exception, match="modelo cargado"):
        _correr(banco, {"receta": RECETA_INFERENCIA}, consola)


def test_guard_de_stride(banco):
    receta = {**RECETA_INFERENCIA, "medios": {"prompts": V2_SHORT, "stride": 7}}
    consola = ConsolaFalsa(banco, unidades=100)  # 10 s a 30 fps / 7 ≈ 43, no 100
    salida, carpeta, _ = _correr(banco, {"receta": receta}, consola)
    assert salida["estado"] == "parcial"
    assert "guard de stride" in carpeta.corridas()["a_p1_c02"]["error"]
    media = yaml.safe_load(Path(consola.manifiestos[0]["runs"]["media"]["config"]).read_text())
    assert media["run"]["stride"] == 7


def test_reuso_relee_las_detecciones_de_la_prueba_de_origen(banco):
    consola = ConsolaFalsa(banco)
    _, carpeta_origen, _ = _correr(banco, {"receta": RECETA_INFERENCIA}, consola)
    origen = carpeta_origen.corridas()
    receta = {"tipo": "reuso", "reusa": "ALR-01", "clips": ["a_p1_c02", "a_p1_c03"],
              "control": {"patrones": "cr01_cr02_v2_subject", "activos": ["CR-01", "CR-02"], "track_persons": True, "tracker": {"type": "botsort"}}}
    ruta = _prueba(banco.ws.parent / "cat2" / "ALR-02", "ALR-02", receta=receta, depende_de=["ALR-01"])
    prueba = cat.cargar_prueba(ruta)
    catalogo = {"ALR-01": carpeta_origen.prueba, "ALR-02": prueba}
    consola2 = ConsolaFalsa(banco)
    consola2.n = 50
    ctx = Contexto(ent=banco, consola=consola2, catalogo=catalogo, avisar=lambda *_: None)
    carpeta = Carpeta(banco, prueba)
    carpeta.preparar()
    assert clips.correr(ctx, prueba, carpeta)["estado"] == "completo"
    m = consola2.manifiestos[0]
    assert m["runs"]["media"]["reuse_run_id"] == origen["a_p1_c02"]["media_run_id"]
    control = yaml.safe_load(Path(m["runs"]["control"]["config"]).read_text())
    assert control["input"]["track_persons"] is True


def test_reuso_pasa_el_asociador_de_la_receta_a_la_config_del_control(banco):
    """La receta dice con qué asociador se lee por sujeto, y eso es lo que recibe el plano de control."""
    consola = ConsolaFalsa(banco)
    _, carpeta_origen, _ = _correr(banco, {"receta": RECETA_INFERENCIA}, consola)
    receta = {"tipo": "reuso", "reusa": "ALR-01", "clips": ["a_p1_c02"],
              "control": {"patrones": "cr01_cr02_v2_subject", "activos": ["CR-01", "CR-02"],
                          "track_persons": True, "tracker": {"type": "bytetrack", "params": {"lost_ms": 1500}}}}
    ruta = _prueba(banco.ws.parent / "cat_bt" / "SUJ-01", "SUJ-01", receta=receta, depende_de=["ALR-01"])
    prueba = cat.cargar_prueba(ruta)
    consola2 = ConsolaFalsa(banco)
    consola2.n = 50
    ctx = Contexto(ent=banco, consola=consola2, catalogo={"ALR-01": carpeta_origen.prueba, "SUJ-01": prueba},
                   avisar=lambda *_: None)
    carpeta = Carpeta(banco, prueba)
    carpeta.preparar()
    assert clips.correr(ctx, prueba, carpeta)["estado"] == "completo"
    control = yaml.safe_load(Path(consola2.manifiestos[0]["runs"]["control"]["config"]).read_text())
    assert control["input"]["track_persons"] is True
    assert control["input"]["tracker"] == {"type": "bytetrack", "params": {"lost_ms": 1500}}


def test_la_lectura_por_sujeto_tiene_que_declarar_su_asociador():
    """Sin `tracker`, la prueba dependería del asociador por defecto del plano de control: si ese
    valor cambia, el mismo pre-registro mediría otra cosa sin que nada lo diga."""
    from tools.evidencia.familias import identidad

    assert identidad({"patrones": "cr01_cr02_v2"}, "x") == {}
    assert identidad({"track_persons": True, "tracker": {"type": "simple_iou"}}, "x") == {
        "track_persons": True, "tracker": {"type": "simple_iou"}}
    with pytest.raises(ValueError, match="tiene que declarar su asociador"):
        identidad({"track_persons": True}, "ALR-02")
    with pytest.raises(ValueError, match="sin `track_persons`"):
        identidad({"tracker": {"type": "botsort"}}, "ALR-01")


def test_reuso_exige_que_el_origen_este_completo(banco):
    receta = {"tipo": "reuso", "reusa": "ALR-01", "clips": ["a_p1_c02"],
              "control": {"patrones": "cr01_cr02_v2", "activos": ["CR-01"]}}
    ruta_o = _prueba(banco.ws.parent / "cat3" / "ALR-01", "ALR-01", receta=RECETA_INFERENCIA)
    ruta = _prueba(banco.ws.parent / "cat3" / "ALR-02", "ALR-02", receta=receta, depende_de=["ALR-01"])
    catalogo = {"ALR-01": cat.cargar_prueba(ruta_o), "ALR-02": cat.cargar_prueba(ruta)}
    ctx = Contexto(ent=banco, consola=ConsolaFalsa(banco), catalogo=catalogo, avisar=lambda *_: None)
    carpeta = Carpeta(banco, catalogo["ALR-02"])
    carpeta.preparar()
    with pytest.raises(DependenciaIncompleta):
        clips.correr(ctx, catalogo["ALR-02"], carpeta)


def test_fusion_escribe_un_directorio_reusable_con_summary(banco, monkeypatch):
    llamadas = []

    class Merge:
        @staticmethod
        def merge_detection_streams(a, b, salida, clases):
            llamadas.append((a, b, clases))
            Path(salida).write_text("{}\n")
            return {"frames": 3, "direct_hits": 1}

    monkeypatch.setattr(clips, "importar_datasets", lambda ent, modulo: Merge)
    consola = ConsolaFalsa(banco)
    _, c1, _ = _correr(banco, {"receta": RECETA_INFERENCIA}, consola)
    ruta4 = _prueba(banco.ws.parent / "cat4" / "ALR-04", "ALR-04", receta=RECETA_INFERENCIA)
    p4 = cat.cargar_prueba(ruta4)
    c4 = Carpeta(banco, p4)
    c4.preparar()
    ctx4 = Contexto(ent=banco, consola=consola, catalogo={"ALR-04": p4}, avisar=lambda *_: None)
    clips.correr(ctx4, p4, c4)
    receta = {"tipo": "fusion", "clips": ["a_p1_c02", "a_p1_c03"],
              "fusion": {"eind": "ALR-01", "edir": "ALR-04", "clases_directas": ["cr01_spec", "cr02_obs"]},
              "control": {"patrones": "cr01_cr02_hyb_or_v1", "activos": ["CR-01", "CR-02"]}}
    ruta5 = _prueba(banco.ws.parent / "cat4" / "ALR-05", "ALR-05", receta=receta, depende_de=["ALR-01", "ALR-04"])
    p5 = cat.cargar_prueba(ruta5)
    c5 = Carpeta(banco, p5)
    c5.preparar()
    ctx5 = Contexto(ent=banco, consola=consola, catalogo={"ALR-01": c1.prueba, "ALR-04": p4, "ALR-05": p5},
                    avisar=lambda *_: None)
    assert clips.correr(ctx5, p5, c5)["estado"] == "completo"
    m = consola.manifiestos[-1]
    fusion_dir = Path(m["runs"]["media"]["reuse_run_dir"])
    assert fusion_dir.name == "fusion_a_p1_c03"
    assert json.loads((fusion_dir / "summary.json").read_text())["status"] == "succeeded"
    assert llamadas[0][2] == ("cr01_spec", "cr02_obs")


# --- CLI -----------------------------------------------------------------------------


def test_cli_lista_y_verificar_sobre_el_catalogo_real(capsys, monkeypatch, tmp_path):
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path))
    monkeypatch.setenv("EOVRT_EVIDENCIA_CONSOLA", "http://127.0.0.1:9")  # nadie escucha
    assert cli(["lista", "--fase", "F1"]) == 0
    salida = capsys.readouterr().out
    assert "INT-01" in salida and "ALR-01" not in salida
    assert cli(["verificar", "INT-03", "GT-01"]) == 0
    assert "la consola no responde" in capsys.readouterr().out


def test_cli_correr_sin_consola_falla_claro_si_la_prueba_la_necesita(capsys, monkeypatch, tmp_path):
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path))
    monkeypatch.setenv("EOVRT_EVIDENCIA_CONSOLA", "http://127.0.0.1:9")
    assert cli(["correr", "ALR-01"]) == 2
    assert "la consola no responde" in capsys.readouterr().err


@pytest.mark.skipif(
    not (REPO.parent / "e-ovrt_datasets" / "datasets" / "processed" / "clip_bench" / "manifest.yaml").is_file(),
    reason="necesita el repositorio e-ovrt_datasets al lado de este",
)
def test_herramientas_clips_de_rodaje_e_internet():
    ent = Entorno(ws=REPO.parent, repo=REPO, modo="nativo", consola_url="x", datasets_medios="x")
    assert len(herramientas.clips_de(ent, "rodaje")) == 34
    assert len(herramientas.clips_de(ent, "internet")) == 13


# --- RT-04: el rodaje en vivo importado desde las sesiones de la demo -------------------

from tools.evidencia.familias import rodaje  # noqa: E402


def _sesion(ent, sesiones: Path, sid: str, escena: str, *, alertas, eventos, marcas, testigo,
            unidades=40, fase="done", exploracion=None, rtsp_url=None, chaleco=None, modo_prompts=None):
    """Una sesión de la demo. Con `rtsp_url`, la cámara elegida es una RTSP: queda en session.json
    (sin credenciales) y en la config guardada (con la clave ya redactada), y sus métricas no traen
    la hora de captura del dispositivo."""
    media_id, control_id = f"run_{sid}", f"ctl_{sid}"
    d = sesiones / sid
    (d / "config").mkdir(parents=True)
    if rtsp_url:
        (d / "config" / "media.yaml").write_text(f"ingest:\n  plugin: rtsp\n  config:\n    url: {rtsp_url}\n")
    else:
        (d / "config" / "media.yaml").write_text("ingest: {plugin: oak_d}\n")
    camara = ({"id": "rtsp_dvr_sub", "nombre": "DVR", "plugin": "rtsp", "destino": "169.254.31.140:554"}
              if rtsp_url else None)
    (d / "session.json").write_text(json.dumps({
        "session_id": sid, "escena": escena, "fase": fase, "experiment_id": f"exp_{sid}",
        "ids": {"media_run_id": media_id, "control_run_id": control_id},
        "fin_pedido_en": "2026-11-01T10:00:00+00:00", "terminada_en": "2026-11-01T10:00:12+00:00",
        "exploracion": exploracion, "camara": camara,
        **({"modo_prompts": modo_prompts} if modo_prompts else {})}))
    (d / "witness.jsonl").write_text("".join(json.dumps(m) + "\n" for m in testigo))
    if chaleco is not None:  # lo que declara rodaje.ps1 -Chaleco
        marcas = {**(marcas or {"desfase_contenedor_menos_host_ms": 0.0, "acciones": []}), "chaleco": chaleco}
    if marcas is not None:
        (d / "marcas.json").write_text("﻿" + json.dumps(marcas))  # con BOM, como PowerShell
    mr = ent.media_runs / media_id
    mr.mkdir(parents=True)
    (mr / "metrics.jsonl").write_text("".join(json.dumps({
        "unit_id": f"u{i}", "capture_wallclock_ms": 1_000_000 + 200 * i, "capture_monotonic_ns": i * 200_000_000,
        **({} if rtsp_url else {"capture_to_host_ms": 70.0}), "g2a_ms": 150.0}) + "\n" for i in range(unidades)))
    (mr / "summary.json").write_text(json.dumps({"units_processed": unidades, "fps_effective": 5.0}))
    cr = ent.control_runs / control_id
    cr.mkdir(parents=True)
    (cr / "alerts.jsonl").write_text("".join(json.dumps(a) + "\n" for a in alertas))
    (cr / "pattern_events.jsonl").write_text("".join(json.dumps(e) + "\n" for e in eventos))
    (cr / "summary.json").write_text(json.dumps({"bus_dropped_events": 0}))


class ConsolaSujeto(ConsolaFalsa):
    """La relectura por sujeto: deja una alerta CR-01 de un solo sujeto."""

    def correr(self, manifiesto, *, timeout_s):
        estado = super().correr(manifiesto, timeout_s=timeout_s)
        (self.ent.control_runs / estado["control_run_id"] / "alerts.jsonl").write_text(
            json.dumps({"condition_id": "CR-01", "subject_key": "CR-01:oak:subject_001"}) + "\n")
        return estado


def test_rodaje_importa_las_sesiones_y_las_compara_con_su_guion(tmp_path, monkeypatch):
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    ent.media_runs.mkdir(parents=True)
    ent.control_runs.mkdir(parents=True)
    ent.patrones.mkdir(parents=True)
    shutil.copy(REPO.parent / "e-ovrt_control-plane/configs/patterns/cr01_cr02_v2_subject.yaml", ent.patrones)
    sesiones = tmp_path / "sesiones"
    shutil.copy(REPO / "experiments/evidencia/RT-04/escenas.json", tmp_path / "escenas.json")
    ruta = _prueba(tmp_path / "cat", "RT-04", familia="rodaje", receta={
        "escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones),
        "sujeto": {"patrones": "cr01_cr02_v2_subject", "activos": ["CR-01", "CR-02"], "track_persons": True, "tracker": {"type": "botsort"}},
        "ensayo_demo": {"escena": "DEMO", "cr01_max_s_desde_la_accion": 6.0, "resultado_max_s": 60.0}})
    alerta = {"alert_id": "al-1", "condition_id": "CR-01", "subject_key": "CR-01:oak",
              "first_evidence_unit_id": "u10", "unit_id": "u30"}
    # P1: el actor se saca el casco en t=1.001.500 (host = contenedor) y la alerta confirma después.
    _sesion(ent, sesiones, "demo_a_P1", "P1", alertas=[alerta],
            eventos=[{"condition_id": "CR-01", "state": "resolved", "unit_id": "u38"}],
            marcas={"desfase_contenedor_menos_host_ms": 0.0, "acciones": [
                {"accion": "sacar_casco", "condicion": "CR-01", "pared_ms": 1_001_500},
                {"accion": "poner_casco", "condicion": "CR-01", "pared_ms": 1_007_000}]},
            testigo=[{"recibido_ms": 1_006_520.0, "payload": {"alert_id": "al-1", "condition_id": "CR-01",
                                                              "confirmed_wall_ms": 1_006_500.0}}])
    # P3: no debía alertar y alertó.
    _sesion(ent, sesiones, "demo_b_P3", "P3", alertas=[{**alerta, "alert_id": "al-2"}], eventos=[],
            marcas=None, testigo=[])
    # P1b (lejos): CR-01 confirma ANTES de que el actor se saque el casco (el casco puesto no se ve).
    # Para la escena «alertó», pero la alerta antes de la acción se cuenta aparte.
    _sesion(ent, sesiones, "demo_e_P1b", "P1b", alertas=[{**alerta, "alert_id": "al-3"}], eventos=[],
            marcas={"desfase_contenedor_menos_host_ms": 0.0, "acciones": [
                {"accion": "sacar_casco", "condicion": "CR-01", "pared_ms": 1_010_000},
                {"accion": "poner_casco", "condicion": "CR-01", "pared_ms": 1_024_000}]},
            testigo=[{"recibido_ms": 1_006_520.0, "payload": {"alert_id": "al-3", "condition_id": "CR-01",
                                                              "confirmed_wall_ms": 1_006_500.0}}])
    # Una sesión de la demo sin escena no es del rodaje; una fallida queda como no evaluable.
    _sesion(ent, sesiones, "demo_c", "NINGUNA", alertas=[], eventos=[], marcas=None, testigo=[])
    _sesion(ent, sesiones, "demo_d_P2", "P2", alertas=[], eventos=[], marcas=None, testigo=[], fase="failed")

    prueba = cat.cargar_prueba(ruta)
    consola = ConsolaSujeto(ent)
    ctx = Contexto(ent=ent, consola=consola, catalogo={"RT-04": prueba}, avisar=lambda *_: None)
    carpeta = Carpeta(ent, prueba)
    carpeta.preparar()
    salida = rodaje.correr(ctx, prueba, carpeta)
    # Solo 3 de las 15 escenas tienen tomas: las demás se nombran y la prueba queda «parcial».
    assert salida == {"estado": "parcial", "tomas": 3, "como_se_esperaba": 2}
    m = carpeta.leer("resultado.json")["metricas"]
    assert "P1" not in m["escenas_sin_tomas"] and "P3" not in m["escenas_sin_tomas"]
    assert {"P5", "P7a", "P7b", "P7c"} <= set(m["escenas_sin_tomas"])
    assert m["por_escena"]["P1b"]["alertas_antes_de_la_accion"] == 1 and m["alertas_antes_de_la_accion"] == 1
    assert m["por_escena"]["P1"]["alertas_antes_de_la_accion"] == 0

    tomas = {t["session_id"]: t for t in carpeta.leer("evals/tomas.json")}
    p1 = tomas["demo_a_P1"]
    assert p1["como_se_esperaba"] is True
    (a,) = p1["alertas"]
    assert a["accion_a_confirmacion_ms"] == 5000.0          # 1.006.500 − 1.001.500
    assert a["accion_a_primera_evidencia_ms"] == 500.0       # u10 = 1.002.000
    assert a["confirmacion_a_broker_ms"] == 20.0
    assert a["primera_evidencia_a_confirmacion_ms"] == 4500.0
    assert a["resuelta"] is True and a["accion_fin_a_resolucion_ms"] == 600.0  # u38 = 1.007.600
    assert p1["sujeto"]["como_se_esperaba"] is True and p1["sujeto"]["sujetos_con_alerta"] == 1
    assert tomas["demo_b_P3"]["como_se_esperaba"] is False
    # La relectura por sujeto pasó por el runner de la consola, reusando la corrida de medios.
    m = consola.manifiestos[0]
    assert m["runs"]["media"]["reuse_run_id"] == "run_demo_a_P1" and m["runs"]["control"]["mode"] == "replay"
    resultado = carpeta.leer("resultado.json")
    assert resultado["metricas"]["por_escena"]["P1"] == {"tomas": 1, "como_se_esperaba": 1, "sujeto_releidas": 1,
                                                         "sujeto_como_se_esperaba": 1, "alertas_antes_de_la_accion": 0}
    assert resultado["metricas"]["relecturas_fallidas"] == []
    assert [n["session_id"] for n in resultado["metricas"]["no_evaluables"]] == ["demo_d_P2"]
    assert resultado["metricas"]["latencia_por_cuadro"]["vidrio_a_resultado"]["p95"] == 220.0


def test_rt05_agrupa_la_exploracion_por_celda_y_rt04_no_la_cuenta(tmp_path, monkeypatch):
    """RT-05: las sesiones de exploración (otro motor u otra cámara, la misma escena DEMO) se
    agrupan por motor × cámara; RT-04 no las cuenta y RT-05 no cuenta la demo congelada."""
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    for d in (ent.media_runs, ent.control_runs, ent.patrones):
        d.mkdir(parents=True)
    shutil.copy(REPO.parent / "e-ovrt_control-plane/configs/patterns/cr01_cr02_v2_subject.yaml", ent.patrones)
    sesiones = tmp_path / "sesiones"
    shutil.copy(REPO / "experiments/evidencia/RT-04/escenas.json", tmp_path / "escenas.json")
    marcas = {"desfase_contenedor_menos_host_ms": 0.0, "acciones": [
        {"accion": "sacar_casco", "condicion": "CR-01", "pared_ms": 1_001_500},
        {"accion": "poner_casco", "condicion": "CR-01", "pared_ms": 1_007_000}]}
    cr01 = {"alert_id": "al-1", "condition_id": "CR-01", "subject_key": "CR-01:oak",
            "first_evidence_unit_id": "u10", "unit_id": "u30"}
    testigo = [{"recibido_ms": 1_006_520.0, "payload": {"alert_id": "al-1", "condition_id": "CR-01",
                                                        "confirmed_wall_ms": 1_006_500.0}}]
    yoloe = {"motor": "mp-yoloe-26s", "camara": "960x540@15", "modelo": "yoloe/yoloe-26s"}
    _sesion(ent, sesiones, "demo_e_DEMO_exp", "DEMO", alertas=[cr01], eventos=[], marcas=marcas,
            testigo=testigo, exploracion=yoloe)
    # Una alerta CR-02 que llega antes de que el guion saque el chaleco: alerta antes de la acción.
    _sesion(ent, sesiones, "demo_f_DEMO_exp", "DEMO",
            alertas=[{**cr01, "alert_id": "al-2", "condition_id": "CR-02"}], eventos=[], marcas=marcas,
            testigo=[], exploracion={"motor": "mp-gdino-tiny-560", "camara": "960x540@5",
                                     "modelo": "grounding-dino/gdino-tiny-560"})
    _sesion(ent, sesiones, "demo_g_DEMO", "DEMO", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo)

    ruta = _prueba(tmp_path / "cat", "RT-05", familia="rodaje", receta={
        "escenas": str(tmp_path / "escenas.json"), "escena": "DEMO", "sesiones": str(sesiones),
        "matriz": {"motores": ["mp-gdino-tiny-560", "mp-yoloe-26s"], "camaras": ["960x540@5", "960x540@15"],
                   "tomas_por_celda": 1}})
    prueba = cat.cargar_prueba(ruta)
    ctx = Contexto(ent=ent, consola=ConsolaSujeto(ent), catalogo={"RT-05": prueba}, avisar=lambda *_: None)
    carpeta = Carpeta(ent, prueba)
    carpeta.preparar()
    assert rodaje.correr(ctx, prueba, carpeta) == {"estado": "parcial", "tomas": 2, "celdas_completas": 2}
    celdas = carpeta.leer("resultado.json")["metricas"]["celdas"]
    assert set(celdas) == {f"{m} @ {c}" for m in ("mp-gdino-tiny-560", "mp-yoloe-26s")
                           for c in ("960x540@5", "960x540@15")}
    y = celdas["mp-yoloe-26s @ 960x540@15"]
    assert (y["tomas"], y["cr01_confirmo"], y["cr02_confirmo"], y["faltan"]) == (1, 1, 0, 0)
    assert y["accion_a_confirmacion_mediana_ms"]["CR-01"] == 5000.0 and y["modelo"] == "yoloe/yoloe-26s"
    g = celdas["mp-gdino-tiny-560 @ 960x540@5"]
    assert g["alertas_antes_de_la_accion"] == 1 and g["cr02_confirmo"] == 1
    assert celdas["mp-yoloe-26s @ 960x540@5"]["faltan"] == 1
    assert len(carpeta.leer("resultado.json")["resumen"]) == 2

    # RT-04, sobre las mismas sesiones, solo ve la de la demo congelada.
    ruta4 = _prueba(tmp_path / "cat", "RT-04", familia="rodaje", receta={
        "escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones),
        "sujeto": {"patrones": "cr01_cr02_v2_subject", "activos": ["CR-01", "CR-02"], "track_persons": True, "tracker": {"type": "botsort"}},
        "ensayo_demo": {"escena": "DEMO", "cr01_max_s_desde_la_accion": 6.0, "resultado_max_s": 60.0}})
    prueba4 = cat.cargar_prueba(ruta4)
    ctx4 = Contexto(ent=ent, consola=ConsolaSujeto(ent), catalogo={"RT-04": prueba4}, avisar=lambda *_: None)
    carpeta4 = Carpeta(ent, prueba4)
    carpeta4.preparar()
    rodaje.correr(ctx4, prueba4, carpeta4)
    assert [t["session_id"] for t in carpeta4.leer("evals/tomas.json")] == ["demo_g_DEMO"]


def test_una_sesion_con_otro_modo_de_prompts_no_entra_a_ninguna_prueba_del_rodaje(tmp_path, monkeypatch):
    """Modo de prompts (✎ 2026-11-01, modos.yaml): una sesión de /demo con E-DIR o la clase nueva no
    es un ensayo (G3) ni una toma de RT-04…RT-08, y RT-05 no la suma a su matriz, aunque además fuera
    de exploración y de la misma escena. Pero no desaparece: queda como no evaluable, con el motivo."""
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    for d in (ent.media_runs, ent.control_runs, ent.patrones):
        d.mkdir(parents=True)
    shutil.copy(REPO.parent / "e-ovrt_control-plane/configs/patterns/cr01_cr02_v2_subject.yaml", ent.patrones)
    sesiones = tmp_path / "sesiones"
    shutil.copy(REPO / "experiments/evidencia/RT-04/escenas.json", tmp_path / "escenas.json")
    marcas = {"desfase_contenedor_menos_host_ms": 0.0, "acciones": [
        {"accion": "sacar_casco", "condicion": "CR-01", "pared_ms": 1_001_500},
        {"accion": "poner_casco", "condicion": "CR-01", "pared_ms": 1_007_000}]}
    cr01 = {"alert_id": "al-1", "condition_id": "CR-01", "subject_key": "CR-01:oak",
            "first_evidence_unit_id": "u10", "unit_id": "u30"}
    testigo = [{"recibido_ms": 1_006_520.0, "payload": {"alert_id": "al-1", "condition_id": "CR-01",
                                                        "confirmed_wall_ms": 1_006_500.0}}]
    edir = {"id": "edir", "nombre": "E-DIR", "prompt_set": "edir_v1_pair_nivel_b",
            "pattern_set": {"id": "cr01_cr02_edir_v1"}, "medido_en": "ALR-04"}
    tiny = {"motor": "mp-gdino-tiny-560", "camara": "960x540@5", "modelo": "grounding-dino/gdino-tiny-560"}
    _sesion(ent, sesiones, "demo_a_DEMO", "DEMO", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo,
            chaleco="julio")
    _sesion(ent, sesiones, "demo_b_DEMO_modo-edir", "DEMO", alertas=[cr01], eventos=[], marcas=marcas,
            testigo=testigo, chaleco="julio", modo_prompts=edir)
    _sesion(ent, sesiones, "demo_c_P2_modo-clase_nueva", "P2", alertas=[], eventos=[], marcas=marcas, testigo=[],
            chaleco="amarillo", modo_prompts={**edir, "id": "clase_nueva"})
    _sesion(ent, sesiones, "demo_d_DEMO_exp", "DEMO", alertas=[cr01], eventos=[], marcas=marcas,
            testigo=testigo, chaleco="julio", exploracion=tiny)
    # Una que dijera ser de exploración y además de otro modo (la API no la deja arrancar): tampoco.
    _sesion(ent, sesiones, "demo_e_DEMO_exp_modo-edir", "DEMO", alertas=[cr01], eventos=[], marcas=marcas,
            testigo=testigo, chaleco="julio", exploracion=tiny, modo_prompts=edir)

    escenas = rodaje.cargar_escenas(cat.cargar_prueba(_prueba(tmp_path / "cat0", "RT-04", familia="rodaje", receta={
        "escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones)})))
    assert [s["session_id"] for s in rodaje.sesiones_del_rodaje(sesiones, escenas)] \
        == ["demo_a_DEMO", "demo_b_DEMO_modo-edir", "demo_c_P2_modo-clase_nueva"]
    assert [s["session_id"] for s in rodaje.sesiones_del_rodaje(sesiones, escenas, exploracion=True)] \
        == ["demo_d_DEMO_exp", "demo_e_DEMO_exp_modo-edir"]

    # RT-04 (con su criterio de ensayo, G3) y RT-07: solo la congelada es toma; las del modo, no evaluables.
    for pid, chaleco in (("RT-04", "julio"), ("RT-07", "amarillo")):
        prueba = cat.cargar_prueba(_prueba(tmp_path / f"cat_{pid}", pid, familia="rodaje", receta={
            "escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones), "chaleco": chaleco,
            "sujeto": {"patrones": "cr01_cr02_v2_subject", "activos": ["CR-01", "CR-02"], "track_persons": True, "tracker": {"type": "botsort"}},
            "ensayo_demo": {"escena": "DEMO", "cr01_max_s_desde_la_accion": 6.0, "resultado_max_s": 60.0}}))
        ctx = Contexto(ent=ent, consola=ConsolaSujeto(ent), catalogo={pid: prueba}, avisar=lambda *_: None)
        carpeta = Carpeta(ent, prueba)
        carpeta.preparar()
        rodaje.correr(ctx, prueba, carpeta)
        tomas = [t["session_id"] for t in carpeta.leer("evals/tomas.json")]
        assert not any("modo-" in sid for sid in tomas), (pid, tomas)
        no_eval = {n["session_id"]: n["motivo"] for n in carpeta.leer("resultado.json")["metricas"]["no_evaluables"]}
        assert {"demo_b_DEMO_modo-edir", "demo_c_P2_modo-clase_nueva"} <= set(no_eval), (pid, no_eval)
        assert "otro modo de prompts: 'edir'" in no_eval["demo_b_DEMO_modo-edir"]
    ensayos = carpeta.leer("resultado.json")["metricas"]["ensayos_demo"]  # RT-07: la congelada es de julio
    assert ensayos["total"] == 0

    # RT-05: la matriz pre-registrada solo ve la exploración con el set congelado.
    prueba5 = cat.cargar_prueba(_prueba(tmp_path / "cat_rt05", "RT-05", familia="rodaje", receta={
        "escenas": str(tmp_path / "escenas.json"), "escena": "DEMO", "sesiones": str(sesiones), "chaleco": "julio",
        "matriz": {"motores": ["mp-gdino-tiny-560"], "camaras": ["960x540@5"], "tomas_por_celda": 1}}))
    ctx5 = Contexto(ent=ent, consola=ConsolaSujeto(ent), catalogo={"RT-05": prueba5}, avisar=lambda *_: None)
    carpeta5 = Carpeta(ent, prueba5)
    carpeta5.preparar()
    assert rodaje.correr(ctx5, prueba5, carpeta5) == {"estado": "completo", "tomas": 1, "celdas_completas": 1}
    assert [t["session_id"] for t in carpeta5.leer("evals/tomas.json")] == ["demo_d_DEMO_exp"]
    no_eval5 = carpeta5.leer("resultado.json")["metricas"]["no_evaluables"]
    assert [n["session_id"] for n in no_eval5] == ["demo_e_DEMO_exp_modo-edir"]


class ConsolaSujetoQueFalla(ConsolaFalsa):
    """La relectura por sujeto falla como en la jornada F7 (el runner no disparaba el control)."""

    def correr(self, manifiesto, *, timeout_s):
        return {"ok": False, "experiment_id": "exp_x", "control_run_id": None, "control_status": None}


def test_una_relectura_por_sujeto_fallida_no_se_cuenta_como_resultado(tmp_path, monkeypatch):
    """Jornada F7: «las mismas tomas releídas por sujeto = 0/9» era la falla de la relectura, no un
    resultado. Ahora la toma guarda la causa, el resumen dice cuántas no se releyeron y la prueba
    queda `parcial` (veredicto no la firma). Al volver a correr, se reintenta y se completa."""
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    for d in (ent.media_runs, ent.control_runs, ent.patrones):
        d.mkdir(parents=True)
    shutil.copy(REPO.parent / "e-ovrt_control-plane/configs/patterns/cr01_cr02_v2_subject.yaml", ent.patrones)
    sesiones = tmp_path / "sesiones"
    shutil.copy(REPO / "experiments/evidencia/RT-04/escenas.json", tmp_path / "escenas.json")
    marcas = {"desfase_contenedor_menos_host_ms": 0.0, "acciones": [
        {"accion": "sacar_casco", "condicion": "CR-01", "pared_ms": 1_001_500},
        {"accion": "poner_casco", "condicion": "CR-01", "pared_ms": 1_007_000}]}
    cr01 = {"alert_id": "al-1", "condition_id": "CR-01", "subject_key": "CR-01:oak",
            "first_evidence_unit_id": "u10", "unit_id": "u30"}
    testigo = [{"recibido_ms": 1_006_520.0, "payload": {"alert_id": "al-1", "condition_id": "CR-01",
                                                        "confirmed_wall_ms": 1_006_500.0}}]
    _sesion(ent, sesiones, "demo_a_P1", "P1", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo,
            chaleco="julio")
    prueba = cat.cargar_prueba(_prueba(tmp_path / "cat", "RT-04", familia="rodaje", receta={
        "escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones), "chaleco": "julio",
        "escenas_incluidas": ["P1"],
        "sujeto": {"patrones": "cr01_cr02_v2_subject", "activos": ["CR-01", "CR-02"], "track_persons": True, "tracker": {"type": "botsort"}}}))
    carpeta = Carpeta(ent, prueba)
    carpeta.preparar()

    ctx = Contexto(ent=ent, consola=ConsolaSujetoQueFalla(ent), catalogo={"RT-04": prueba}, avisar=lambda *_: None)
    assert rodaje.correr(ctx, prueba, carpeta)["estado"] == "parcial"
    resultado = carpeta.leer("resultado.json")
    assert resultado["metricas"]["relecturas_fallidas"] == ["demo_a_P1"]
    assert resultado["metricas"]["tomas_como_se_esperaba"] == 1  # la escena sí se comportó
    fila = next(x for x in resultado["resumen"] if x["clave"] == "tomas_sujeto_como_se_esperaba")
    assert fila["valor"] == "0/0 (1 sin releer: falló la relectura)"
    assert carpeta.leer("tomas/demo_a_P1/toma.json")["sujeto_fallo"]

    ctx = Contexto(ent=ent, consola=ConsolaSujeto(ent), catalogo={"RT-04": prueba}, avisar=lambda *_: None)
    assert rodaje.correr(ctx, prueba, carpeta)["estado"] == "completo"
    resultado = carpeta.leer("resultado.json")
    assert resultado["metricas"]["relecturas_fallidas"] == []
    assert next(x for x in resultado["resumen"] if x["clave"] == "tomas_sujeto_como_se_esperaba")["valor"] == "1/1"


def test_rt06_cuenta_solo_la_camara_ip_por_stream_y_rt04_solo_la_oak_d(tmp_path, monkeypatch):
    """RT-06 (enmienda 2026-11-01): el subset del guion con la cámara IP, en sus dos streams. Importa solo
    las sesiones con cámara RTSP, del subset y con un stream del pre-registro, y agrega cada stream por
    separado; RT-04 no las cuenta."""
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    for d in (ent.media_runs, ent.control_runs, ent.patrones):
        d.mkdir(parents=True)
    shutil.copy(REPO.parent / "e-ovrt_control-plane/configs/patterns/cr01_cr02_v2_subject.yaml", ent.patrones)
    sesiones = tmp_path / "sesiones"
    shutil.copy(REPO / "experiments/evidencia/RT-04/escenas.json", tmp_path / "escenas.json")
    marcas = {"desfase_contenedor_menos_host_ms": 0.0, "acciones": [
        {"accion": "sacar_casco", "condicion": "CR-01", "pared_ms": 1_001_500},
        {"accion": "poner_casco", "condicion": "CR-01", "pared_ms": 1_007_000}]}
    cr01 = {"alert_id": "al-1", "condition_id": "CR-01", "subject_key": "CR-01:cam",
            "first_evidence_unit_id": "u10", "unit_id": "u30"}
    testigo = [{"recibido_ms": 1_006_520.0, "payload": {"alert_id": "al-1", "condition_id": "CR-01",
                                                        "confirmed_wall_ms": 1_006_500.0}}]
    url = "rtsp://admin:***@169.254.31.140:554/Streaming/Channels/{}"
    _sesion(ent, sesiones, "demo_a_P1", "P1", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo,
            rtsp_url=url.format(2), chaleco="julio")
    _sesion(ent, sesiones, "demo_b_P5", "P5", alertas=[], eventos=[], marcas=None, testigo=[], rtsp_url=url.format(2),
            chaleco="julio")
    _sesion(ent, sesiones, "demo_c_P1", "P1", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo,
            rtsp_url=url.format(1), chaleco="julio")
    # Un stream que el pre-registro no fija: otra configuración, no evaluable.
    _sesion(ent, sesiones, "demo_f_P2", "P2", alertas=[], eventos=[], marcas=None, testigo=[], rtsp_url=url.format(3),
            chaleco="julio")
    # Una escena fuera del subset (P3) con la cámara IP: no es de RT-06.
    _sesion(ent, sesiones, "demo_d_P3", "P3", alertas=[], eventos=[], marcas=None, testigo=[], rtsp_url=url.format(2),
            chaleco="julio")
    # Con la OAK-D: es de RT-04, no de RT-06.
    _sesion(ent, sesiones, "demo_e_P1", "P1", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo)

    real = cat.cargar_prueba(CATALOGO / "RT-06" / "prueba.yaml")
    receta = {**real.receta, "escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones)}
    ruta = _prueba(tmp_path / "cat", "RT-06", familia="rodaje", receta=receta)
    prueba = cat.cargar_prueba(ruta)
    consola = ConsolaSujeto(ent)  # una sola: numera sus corridas y la segunda prueba no las pisa
    ctx = Contexto(ent=ent, consola=consola, catalogo={"RT-06": prueba}, avisar=lambda *_: None)
    carpeta = Carpeta(ent, prueba)
    carpeta.preparar()
    # Faltan tomas mínimas en los dos streams: el resultado queda «parcial».
    assert rodaje.correr(ctx, prueba, carpeta) == {"estado": "parcial", "tomas": 3, "como_se_esperaba": 3}
    resultado = carpeta.leer("resultado.json")
    m = resultado["metricas"]
    tomas = {t["session_id"]: t for t in carpeta.leer("evals/tomas.json")}
    assert {sid: t["stream"] for sid, t in tomas.items()} == {
        "demo_a_P1": "secundario", "demo_b_P5": "secundario", "demo_c_P1": "principal"}
    assert [(n["session_id"], n["motivo"].startswith("otro stream")) for n in m["no_evaluables"]] == [("demo_f_P2", True)]
    sec, pri = m["por_stream"]["secundario"], m["por_stream"]["principal"]
    assert (sec["tomas"], pri["tomas"]) == (2, 1) and sec["ruta"] == "/Streaming/Channels/2"
    # Enmienda del 2026-11-05 (doc 134 §13.20): secundario P1 2, P2 2, P5 1; principal P1 1, P2 1 (sin P5).
    assert sec["faltan_tomas"] == {"P1": 1, "P2": 2, "P5": 0} and pri["faltan_tomas"] == {"P1": 0, "P2": 1}
    # Sin hora de captura: solo G2A; «vidrio → resultado» no se inventa.
    assert sec["latencia_por_cuadro"]["g2a"]["p95"] == 150.0 and not sec["latencia_por_cuadro"]["vidrio_a_resultado"].get("p95")
    claves = [r["clave"] for r in resultado["resumen"]]
    assert {"g2a_p95_ms_secundario", "g2a_p95_ms_principal", "tomas_como_se_esperaba_principal"} <= set(claves)
    assert not any(c.startswith(("vidrio_a_resultado", "ensayos_demo")) for c in claves)
    assert any("1920×1080 a 15 fps" in r["nombre"] for r in resultado["resumen"])

    # RT-04 sobre las mismas sesiones: solo la de la OAK-D.
    ruta4 = _prueba(tmp_path / "cat", "RT-04", familia="rodaje", receta={
        "escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones),
        "sujeto": {"patrones": "cr01_cr02_v2_subject", "activos": ["CR-01", "CR-02"], "track_persons": True, "tracker": {"type": "botsort"}},
        "ensayo_demo": {"escena": "DEMO", "cr01_max_s_desde_la_accion": 6.0, "resultado_max_s": 60.0}})
    prueba4 = cat.cargar_prueba(ruta4)
    ctx4 = Contexto(ent=ent, consola=consola, catalogo={"RT-04": prueba4}, avisar=lambda *_: None)
    carpeta4 = Carpeta(ent, prueba4)
    carpeta4.preparar()
    rodaje.correr(ctx4, prueba4, carpeta4)
    assert [t["session_id"] for t in carpeta4.leer("evals/tomas.json")] == ["demo_e_P1"]


def test_el_chaleco_separa_rt04_de_rt07(tmp_path, monkeypatch):
    """Enmienda del 2026-11-01 (doc 134 §13.14): CR-02 depende del chaleco. RT-04 cuenta solo las tomas
    que declararon el chaleco de julio y RT-07 solo las del amarillo; una toma sin declararlo no entra en
    ninguna. RT-07 pide sus tomas mínimas y nombra la escena que falta."""
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    for d in (ent.media_runs, ent.control_runs, ent.patrones):
        d.mkdir(parents=True)
    shutil.copy(REPO.parent / "e-ovrt_control-plane/configs/patterns/cr01_cr02_v2_subject.yaml", ent.patrones)
    sesiones = tmp_path / "sesiones"
    shutil.copy(REPO / "experiments/evidencia/RT-04/escenas.json", tmp_path / "escenas.json")
    marcas = {"desfase_contenedor_menos_host_ms": 0.0, "acciones": [
        {"accion": "sacar_casco", "condicion": "CR-01", "pared_ms": 1_001_500},
        {"accion": "poner_casco", "condicion": "CR-01", "pared_ms": 1_007_000}]}
    cr01 = {"alert_id": "al-1", "condition_id": "CR-01", "subject_key": "CR-01:oak",
            "first_evidence_unit_id": "u10", "unit_id": "u30"}
    testigo = [{"recibido_ms": 1_006_520.0, "payload": {"alert_id": "al-1", "condition_id": "CR-01",
                                                        "confirmed_wall_ms": 1_006_500.0}}]
    _sesion(ent, sesiones, "demo_a_P1", "P1", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo,
            chaleco="julio")
    _sesion(ent, sesiones, "demo_b_P1", "P1", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo,
            chaleco="amarillo")
    _sesion(ent, sesiones, "demo_c_P2", "P2", alertas=[], eventos=[], marcas=None, testigo=[], chaleco="amarillo")
    _sesion(ent, sesiones, "demo_d_DEMO", "DEMO", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo,
            chaleco="amarillo")
    # Sin declarar el chaleco (marcas sin el campo): no entra en ninguna de las dos.
    _sesion(ent, sesiones, "demo_e_P1", "P1", alertas=[cr01], eventos=[], marcas=marcas, testigo=testigo)

    consola = ConsolaSujeto(ent)  # una sola: numera sus corridas y la segunda prueba no las pisa
    resultados = {}
    for pid in ("RT-04", "RT-07"):
        real = cat.cargar_prueba(CATALOGO / pid / "prueba.yaml")
        receta = {**real.receta, "escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones)}
        prueba = cat.cargar_prueba(_prueba(tmp_path / "cat", pid, familia="rodaje", receta=receta))
        ctx = Contexto(ent=ent, consola=consola, catalogo={pid: prueba}, avisar=lambda *_: None)
        carpeta = Carpeta(ent, prueba)
        carpeta.preparar()
        rodaje.correr(ctx, prueba, carpeta)
        resultados[pid] = (carpeta.leer("resultado.json"), [t["session_id"] for t in carpeta.leer("evals/tomas.json")])

    (r4, tomas4), (r7, tomas7) = resultados["RT-04"], resultados["RT-07"]
    assert tomas4 == ["demo_a_P1"]
    assert tomas7 == ["demo_b_P1", "demo_c_P2", "demo_d_DEMO"]
    motivos4 = {n["session_id"]: n["motivo"] for n in r4["metricas"]["no_evaluables"]}
    assert motivos4["demo_b_P1"].startswith("otro chaleco: 'amarillo'")
    assert motivos4["demo_e_P1"].startswith("chaleco sin declarar")
    motivos7 = {n["session_id"]: n["motivo"] for n in r7["metricas"]["no_evaluables"]}
    assert motivos7["demo_a_P1"].startswith("otro chaleco: 'julio'") and "demo_e_P1" in motivos7
    m7 = r7["metricas"]
    assert r7["estado"] == "parcial" and m7["escenas_sin_tomas"] == ["P6"]
    assert m7["faltan_tomas"] == {"P1": 1, "P2": 2, "P6": 1, "DEMO": 2}
    assert m7["ensayos_demo"]["total"] == 1  # las DEMO con el amarillo se evalúan, pero en RT-07


def test_rt08_cuenta_la_camara_ip_con_el_chaleco_amarillo_y_rt06_rt07_no(tmp_path, monkeypatch):
    """§13.15: una toma con la cámara IP y el chaleco amarillo es de RT-08 (por stream); RT-06 la deja
    como no evaluable por el chaleco y RT-07 (OAK-D) ni la ve."""
    monkeypatch.setenv("EOVRT_EVIDENCIA_SALIDA", str(tmp_path / "salida"))
    ent = _entorno(tmp_path)
    for d in (ent.media_runs, ent.control_runs, ent.patrones):
        d.mkdir(parents=True)
    shutil.copy(REPO.parent / "e-ovrt_control-plane/configs/patterns/cr01_cr02_v2_subject.yaml", ent.patrones)
    sesiones = tmp_path / "sesiones"
    shutil.copy(REPO / "experiments/evidencia/RT-04/escenas.json", tmp_path / "escenas.json")
    url = "rtsp://admin:***@169.254.31.140:554/Streaming/Channels/{}"
    _sesion(ent, sesiones, "demo_a_P2", "P2", alertas=[], eventos=[], marcas=None, testigo=[],
            rtsp_url=url.format(2), chaleco="amarillo")
    _sesion(ent, sesiones, "demo_b_P1", "P1", alertas=[], eventos=[], marcas=None, testigo=[],
            rtsp_url=url.format(1), chaleco="amarillo")
    _sesion(ent, sesiones, "demo_c_P1", "P1", alertas=[], eventos=[], marcas=None, testigo=[],
            rtsp_url=url.format(2), chaleco="julio")

    consola = ConsolaSujeto(ent)
    res = {}
    for pid in ("RT-06", "RT-07", "RT-08"):
        real = cat.cargar_prueba(CATALOGO / pid / "prueba.yaml")
        receta = {**real.receta, "escenas": str(tmp_path / "escenas.json"), "sesiones": str(sesiones)}
        prueba = cat.cargar_prueba(_prueba(tmp_path / "cat", pid, familia="rodaje", receta=receta))
        ctx = Contexto(ent=ent, consola=consola, catalogo={pid: prueba}, avisar=lambda *_: None)
        carpeta = Carpeta(ent, prueba)
        carpeta.preparar()
        rodaje.correr(ctx, prueba, carpeta)
        res[pid] = (carpeta.leer("resultado.json"), {t["session_id"]: t.get("stream") for t in carpeta.leer("evals/tomas.json")})

    assert res["RT-08"][1] == {"demo_a_P2": "secundario", "demo_b_P1": "principal"}
    assert res["RT-06"][1] == {"demo_c_P1": "secundario"}
    motivos6 = {n["session_id"]: n["motivo"] for n in res["RT-06"][0]["metricas"]["no_evaluables"]}
    assert motivos6["demo_a_P2"].startswith("otro chaleco: 'amarillo'")
    assert res["RT-07"][1] == {}  # RT-07 es con la OAK-D
    m8 = res["RT-08"][0]["metricas"]["por_stream"]
    assert m8["secundario"]["faltan_tomas"] == {"P1": 2, "P2": 1} and m8["principal"]["faltan_tomas"] == {"P1": 0, "P2": 1}


def test_ensayo_de_la_demo_aprobado_y_reprobado():
    toma = {"alertas": [{"condicion": "CR-01", "accion_a_confirmacion_ms": 5200.0, "broker_ms": 1.0,
                         "resuelta": True}],
            "por_condicion": {"CR-02": {"ok": False}}, "bus_dropped_events": 0, "resultado_listo_s": 12.0}
    criterio = {"cr01_max_s_desde_la_accion": 6.0, "resultado_max_s": 60.0}
    assert rodaje.ensayo_demo(toma, criterio) == {"aprobado": True, "motivos": [], "cr02_en_vivo": False}
    lenta = {**toma, "alertas": [{**toma["alertas"][0], "accion_a_confirmacion_ms": 7400.0}]}
    assert rodaje.ensayo_demo(lenta, criterio)["motivos"] == ["CR-01 confirmó a 7.4 s de la acción"]
