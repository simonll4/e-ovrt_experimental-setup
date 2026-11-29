"""La evidencia de la generación 2 (doc 135): se lee del disco, no consulta servicios."""
from __future__ import annotations

import json
from pathlib import Path

import yaml

from eovrt_webconsole.gen2 import Gen2

REPO = Path(__file__).resolve().parents[3]


def _prueba(repo: Path, pid: str, **extra) -> None:
    carpeta = repo / "experiments" / "evidencia" / pid
    carpeta.mkdir(parents=True, exist_ok=True)
    datos = {"schema": "prueba.gen2.v1", "id": pid, "titulo": f"Prueba {pid}", "fase": "F3",
             "familia": "clips", "informe": ["Tabla 53"], "pregunta": "¿Cuánto?",
             "gen1": {"result_id": "t1_x", "doc": "operacion/81",
                      "referencia": {"fuente": "gt02.json", "valores": {"f1_micro": 0.84}}}, **extra}
    (carpeta / "prueba.yaml").write_text(yaml.safe_dump(datos, allow_unicode=True), encoding="utf-8")


def _resultado(repo: Path, pid: str, **datos) -> Path:
    carpeta = repo / "results" / "gen2" / pid
    carpeta.mkdir(parents=True, exist_ok=True)
    cuerpo = {"schema": "resultado.gen2.v1", "id": pid, "estado": "completo",
              "resumen": [{"clave": "f1", "nombre": "F1", "valor": 0.84, "unidad": None, "gen1": 0.84}],
              "veredicto": {"propuesto": "identico", "confirmado": None}, **datos}
    (carpeta / "resultado.json").write_text(json.dumps(cuerpo), encoding="utf-8")
    return carpeta


def test_sin_resultados_las_pruebas_aparecen_sin_correr(client, repo):
    _prueba(repo, "ALR-01")
    _prueba(repo, "IMG-01", familia="imagenes", fase="F4")
    r = client.get("/api/gen2/pruebas")
    assert r.status_code == 200
    filas = {f["id"]: f for f in r.json()}
    assert set(filas) == {"ALR-01", "IMG-01"}
    assert filas["ALR-01"]["estado"] == "sin_correr"
    assert filas["ALR-01"]["gen1"]["result_id"] == "t1_x"
    assert filas["ALR-01"]["resumen"] == []


def test_un_contraste_que_no_se_regenera_trae_su_cifra_de_la_generacion_1(client, repo):
    _prueba(repo, "ALR-03", estado="no_se_regenera", no_se_regenera="Contraste contra el campeón.",
            gen1={"result_id": "t2_x", "doc": "operacion/84",
                  "cifras": [{"clave": "f1", "nombre": "F1 por episodio (micro)", "valor": 0.714286}]})
    fila = client.get("/api/gen2/pruebas").json()[0]
    assert fila["registro"] == "no_se_regenera"
    assert fila["estado"] == "sin_correr"
    assert fila["no_se_regenera"] == "Contraste contra el campeón."
    assert fila["gen1"]["cifras"] == [{"clave": "f1", "nombre": "F1 por episodio (micro)", "valor": 0.714286}]
    assert fila["resumen"] == []


def test_con_resultado_se_mezcla_cifra_y_veredicto(client, repo):
    _prueba(repo, "ALR-01")
    _resultado(repo, "ALR-01")
    fila = client.get("/api/gen2/pruebas").json()[0]
    assert fila["estado"] == "completo"
    assert fila["resumen"][0]["valor"] == 0.84
    assert fila["veredicto"]["propuesto"] == "identico"


def test_carpetas_con_guion_bajo_y_preregistros_invalidos_no_se_listan(client, repo):
    _prueba(repo, "ALR-01")
    (repo / "experiments" / "evidencia" / "_generados" / "x").mkdir(parents=True)
    (repo / "experiments" / "evidencia" / "_generados" / "prueba.yaml").write_text("id: ALR-09")
    malo = repo / "experiments" / "evidencia" / "ALR-02"
    malo.mkdir(parents=True)
    (malo / "prueba.yaml").write_text("id: OTRA-01\n")
    assert [f["id"] for f in client.get("/api/gen2/pruebas").json()] == ["ALR-01"]


def test_detalle_trae_preregistro_corridas_entorno_y_archivos(client, repo):
    _prueba(repo, "ALR-01")
    carpeta = _resultado(repo, "ALR-01")
    (carpeta / "corridas.json").write_text(json.dumps({"corridas": {"a_p1_c02": {
        "estado": "ok", "experiment_id": "exp_1", "media_run_id": "run_1", "control_run_id": "ctl_1"}}}))
    (carpeta / "entorno.json").write_text(json.dumps({"host": {"nombre": "victus"}, "gpu": "RTX 4060"}))
    (carpeta / "comandos.txt").write_text("[t] POST /api/experiments/run\n")
    (carpeta / "prueba.yaml").write_text(
        (repo / "experiments/evidencia/ALR-01/prueba.yaml").read_text(encoding="utf-8"), encoding="utf-8")
    (carpeta / "logs" / "ejemplo").mkdir(parents=True)
    (carpeta / "logs" / "ejemplo" / "manifest.yaml").write_text("slug: x\n")
    (carpeta / "evals").mkdir()
    (carpeta / "evals" / "eval_a_p1_c02.json").write_text("{}")
    (carpeta / "evals" / "detecciones.bin").write_bytes(b"\x00")  # no se lista: no se sirve
    r = client.get("/api/gen2/pruebas/ALR-01")
    assert r.status_code == 200
    d = r.json()
    assert d["pre_registro"]["origen"] == "copia_al_correr"
    assert d["pre_registro"]["coincide_con_catalogo"] is True
    assert d["corridas"]["a_p1_c02"]["experiment_id"] == "exp_1"
    assert d["entorno"]["gpu"] == "RTX 4060"
    assert d["comandos"].startswith("[t]")
    assert d["archivos"]["logs"] == ["logs/ejemplo/manifest.yaml"]
    assert d["archivos"]["evals"] == ["evals/eval_a_p1_c02.json"]
    assert d["archivos"]["capturas"] == []


def test_detalle_trae_las_otras_lecturas_de_la_prueba_con_su_resumen(client, repo):
    """Una prueba con `variantes` (por sujeto, otra regla) las muestra: sin esto, su cifra
    quedaba solo dentro del texto del veredicto."""
    _prueba(repo, "ALR-13")
    sujeto = [{"clave": "f1", "nombre": "F1", "valor": 0.763, "unidad": None, "gen1": None}]
    _resultado(repo, "ALR-13", variantes={"combinada_sujeto": {"metricas": {"f1_micro": 0.763}, "resumen": sujeto},
                                          "rota": "no es un objeto"})
    d = client.get("/api/gen2/pruebas/ALR-13").json()
    # Cada cifra lleva al lado el nombre que muestra la consola (sin vocabulario, el del programa).
    assert d["lecturas"] == [{"nombre": "combinada_sujeto", "resumen": [{**sujeto[0], "nombre_consola": "F1"}]}]
    # Sin variantes, la lista viene vacía (y no falta la clave).
    _prueba(repo, "ALR-01")
    _resultado(repo, "ALR-01")
    assert client.get("/api/gen2/pruebas/ALR-01").json()["lecturas"] == []


def test_detalle_trae_las_tomas_de_una_prueba_en_vivo(client, repo):
    _prueba(repo, "RT-04", familia="rodaje")
    carpeta = _resultado(repo, "RT-04")
    (carpeta / "evals").mkdir()
    (carpeta / "evals" / "tomas.json").write_text(json.dumps([{
        "escena": "P1", "session_id": "demo_20261107T160250Z_P1", "remera": "blanca lisa", "encuadre": "ok",
        "ids": {"media_run_id": "run_x"}, "marcas": True,
        "por_condicion": {"CR-01": {"esperado": "alerta", "alertas": 1, "ok": True}},
        "como_se_esperaba": True, "alertas_antes_de_la_accion": 0,
        "sujeto": {"como_se_esperaba": True, "sujetos_con_alerta": 1},
        "latencia": {"fps_efectivos": 5.01, "g2a": {"p95": 230.6}},
        "alertas": [{"condicion": "CR-01", "alert_id": "a1", "accion": "sacar_casco",
                     "primera_evidencia_a_confirmacion_ms": 4280.9, "accion_a_confirmacion_ms": 6070.0,
                     "confirmacion_a_broker_ms": 13.5}],
    }, "no es una toma"]))
    d = client.get("/api/gen2/pruebas/RT-04").json()
    assert len(d["tomas"]) == 1
    toma = d["tomas"][0]
    assert toma["escena"] == "P1" and toma["remera"] == "blanca lisa" and toma["como_se_esperaba"] is True
    assert toma["por_condicion"]["CR-01"] == {"esperado": "alerta", "alertas": 1, "ok": True}
    assert toma["sujeto_como_se_esperaba"] is True and toma["fps_efectivos"] == 5.01
    assert toma["alertas"] == [{"condicion": "CR-01", "accion": "sacar_casco",
                                "primera_evidencia_a_confirmacion_ms": 4280.9,
                                "accion_a_confirmacion_ms": 6070.0, "confirmacion_a_broker_ms": 13.5}]
    # Lo que no se muestra no viaja: ids internos, marcas, la latencia entera.
    assert "ids" not in toma and "marcas" not in toma and "latencia" not in toma
    # Una prueba de banco no tiene tomas.
    _prueba(repo, "ALR-01")
    _resultado(repo, "ALR-01")
    assert client.get("/api/gen2/pruebas/ALR-01").json()["tomas"] == []


def test_la_gpu_que_falta_en_una_prueba_sale_de_la_prueba_de_plataforma(client, repo):
    """La foto del entorno solo ve la GPU con una instancia de detección levantada; cuando una
    prueba no la registró, el detalle ofrece la de PLAT-01 y dice de dónde sale."""
    _prueba(repo, "PLAT-01")
    (_resultado(repo, "PLAT-01") / "entorno.json").write_text(json.dumps({"gpu": "RTX 4060 Laptop GPU"}))
    _prueba(repo, "RT-04")
    (_resultado(repo, "RT-04") / "entorno.json").write_text(json.dumps({"host": {"nombre": "x"}, "gpu": None}))
    d = client.get("/api/gen2/pruebas/RT-04").json()
    assert d["entorno"]["gpu"] is None  # el archivo no se toca
    assert d["gpu_de_la_plataforma"] == "RTX 4060 Laptop GPU"
    # La que sí la registró no necesita el respaldo, y sin entorno no se inventa nada.
    assert client.get("/api/gen2/pruebas/PLAT-01").json()["gpu_de_la_plataforma"] is None
    _prueba(repo, "ALR-01")
    _resultado(repo, "ALR-01")
    assert client.get("/api/gen2/pruebas/ALR-01").json()["gpu_de_la_plataforma"] is None


def test_el_modelo_de_la_prueba_es_el_de_sus_corridas_no_el_de_la_foto_del_entorno(client, repo):
    """`entorno.json` se graba antes de activar el modelo de la prueba: en una prueba que cambia de modelo
    trae el de la prueba anterior. El detalle ofrece el que registraron las corridas (`configuracion.json`)
    y, si la prueba no infiere, el que declara su pre-registro."""
    _prueba(repo, "ALR-17", config={"modelo": "grounding-dino/gdino-base-560 (560 px, caja 0,30)"})
    carpeta = _resultado(repo, "ALR-17")
    (carpeta / "entorno.json").write_text(json.dumps({"modelo_cargado": {"model": {"ref": "yoloe/yoloe-26x"}}}))
    (carpeta / "configuracion.json").write_text(
        json.dumps({"modelo_cargado": {"model": {"ref": "grounding-dino/gdino-base-560"}}}))
    d = client.get("/api/gen2/pruebas/ALR-17").json()
    assert d["entorno"]["modelo_cargado"]["model"]["ref"] == "yoloe/yoloe-26x"  # el archivo no se toca
    assert d["modelo_de_la_prueba"] == {"ref": "grounding-dino/gdino-base-560", "origen": "corridas"}
    # Una relectura no carga un modelo: vale lo que declara el pre-registro.
    _prueba(repo, "ALR-02", config={"modelo": "grounding-dino/gdino-tiny-560 (detecciones de ALR-01)"})
    (_resultado(repo, "ALR-02") / "configuracion.json").write_text(json.dumps({"modelo_cargado": None}))
    assert client.get("/api/gen2/pruebas/ALR-02").json()["modelo_de_la_prueba"] == {
        "ref": "grounding-dino/gdino-tiny-560 (detecciones de ALR-01)", "origen": "pre_registro"}
    # Sin corridas con modelo y sin modelo declarado, no se inventa nada.
    _prueba(repo, "GT-01")
    _resultado(repo, "GT-01")
    assert client.get("/api/gen2/pruebas/GT-01").json()["modelo_de_la_prueba"] is None


def test_en_la_campania_real_el_modelo_de_cada_prueba_es_el_de_su_pre_registro():
    """Lo que encontró la revisión del 2026-11-29: en 18 pruebas de la campaña la foto del entorno trae el
    modelo de la prueba anterior. El de las corridas tiene que ser, en todas, el que declara el pre-registro
    (el nombre entero: `gdino-tiny` no es `gdino-tiny-560`)."""
    import re

    g = Gen2(REPO)
    comprobadas = 0
    for fila in g.pruebas():
        modelo = g.prueba(fila["id"])["modelo_de_la_prueba"]
        declarado = (g._catalogo()[fila["id"]].get("config") or {}).get("modelo")
        if not modelo or modelo["origen"] != "corridas" or not isinstance(declarado, str):
            continue
        assert re.match(re.escape(modelo["ref"]) + r"(\s|\(|$)", declarado), (fila["id"], declarado, modelo["ref"])
        comprobadas += 1
    assert comprobadas >= 20


def test_detalle_de_una_prueba_sin_correr_muestra_el_catalogo(client, repo):
    _prueba(repo, "RT-03", familia="vivo")
    d = client.get("/api/gen2/pruebas/RT-03").json()
    assert d["estado"] == "sin_correr"
    assert d["pre_registro"]["origen"] == "catalogo"
    assert "RT-03" in d["pre_registro"]["texto"]
    assert d["resultado"] is None and d["corridas"] is None


def test_detalle_inexistente_o_id_invalido_da_404(client, repo):
    assert client.get("/api/gen2/pruebas/ALR-99").status_code == 404
    assert client.get("/api/gen2/pruebas/..%2F..%2Fetc").status_code == 404
    assert client.get("/api/gen2/pruebas/alr-01").status_code == 404


def test_archivo_sirve_texto_e_imagenes_de_la_carpeta(client, repo):
    _prueba(repo, "ALR-01")
    carpeta = _resultado(repo, "ALR-01")
    (carpeta / "capturas").mkdir()
    (carpeta / "capturas" / "consola.png").write_bytes(b"\x89PNG\r\n\x1a\n")
    r = client.get("/api/gen2/pruebas/ALR-01/archivo", params={"ruta": "capturas/consola.png"})
    assert r.status_code == 200 and r.headers["content-type"] == "image/png"
    r = client.get("/api/gen2/pruebas/ALR-01/archivo", params={"ruta": "resultado.json"})
    assert r.status_code == 200 and r.json()["estado"] == "completo"


def test_archivo_no_sale_de_la_carpeta_de_la_prueba(client, repo):
    _prueba(repo, "ALR-01")
    carpeta = _resultado(repo, "ALR-01")
    (repo / "results" / "gen2" / "secreto.json").write_text("{}")
    (carpeta / "datos.bin").write_bytes(b"\x00")
    for ruta in ("../secreto.json", "../../experiments/evidencia/ALR-01/prueba.yaml",
                 "/etc/passwd", "datos.bin", "no-existe.json", "."):
        assert client.get("/api/gen2/pruebas/ALR-01/archivo", params={"ruta": ruta}).status_code == 404, ruta


def test_las_observaciones_ya_no_se_sirven(client):
    # El plan de la consola de evidencia (§3) saca «Para el tribunal»: la pantalla, su entrada y el
    # endpoint. El archivo de observaciones queda solo en `docs`, como lista de control interna.
    assert client.get("/api/gen2/observaciones").status_code == 404


def test_el_repo_publico_no_trae_las_observaciones():
    assert not (REPO / "results" / "gen2" / "observaciones.yaml").exists()


def test_el_catalogo_del_workspace_se_lee_completo():
    g = Gen2(REPO)
    pruebas = g.pruebas()
    # El catálogo puede crecer: se fija el piso y las pruebas que la consola nombra.
    assert len(pruebas) >= 30
    assert {"ALR-01", "IMG-01", "PER-03", "RT-04", "PLAT-01"} <= {p["id"] for p in pruebas}
    # Toda prueba que no se regenera llega a la consola con su motivo y su cifra vigente. Desde la
    # enmienda del 2026-10-30 (doc 134 §13.10) no queda ninguna en el catálogo real; el caso lo
    # cubre el test con catálogo sintético de arriba.
    for p in (p for p in pruebas if p["registro"] == "no_se_regenera"):
        assert p["no_se_regenera"] and p["gen1"]["cifras"], p["id"]
