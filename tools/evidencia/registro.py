"""La carpeta de resultados de una prueba: `results/gen2/<ID>/` (doc 134 §6).

    prueba.yaml     copia del pre-registro tal como estaba al correr
    resultado.json  métricas finales, resumen para la consola y veredicto contra la gen 1
    corridas.json   cada experimento disparado: ids de los planos, estado, huellas, tiempos
    entorno.json    dónde y con qué corrió (host, versiones, imágenes, commits)
    comandos.txt    lo que se ejecutó, en orden, con su hora
    logs/           evaluaciones y artefactos livianos (nunca detecciones pesadas)

Toda escritura es atómica (archivo temporal + `os.replace`): una corrida de horas que se
corta no deja un JSON a medio escribir, y `corridas.json` permite retomar donde quedó.
"""
from __future__ import annotations

import json
import os
import shutil
from datetime import UTC, datetime
from pathlib import Path

import yaml

from .catalogo import Prueba
from .entorno import Entorno


class PreRegistroCambiado(RuntimeError):
    """El `prueba.yaml` cambió después de que la prueba empezó a correr."""


# Lectura derivada de cada familia: la parte de la receta que se relee sobre lo ya corrido
# (las mismas detecciones, las mismas sesiones) sin repetir la inferencia ni las tomas.
LECTURAS_DERIVADAS = {"clips": "variantes", "rodaje": "sujeto"}


def ahora() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def escribir_atomico(ruta: Path, texto: str) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    tmp = ruta.with_name(f".{ruta.name}.tmp")
    tmp.write_text(texto, encoding="utf-8")
    os.replace(tmp, ruta)


def escribir_json(ruta: Path, datos) -> None:
    escribir_atomico(ruta, json.dumps(datos, indent=2, ensure_ascii=False) + "\n")


class Carpeta:
    def __init__(self, ent: Entorno, prueba: Prueba) -> None:
        self.ent = ent
        self.prueba = prueba
        self.dir = ent.resultados / prueba.id
        self.logs = self.dir / "logs"

    # --- pre-registro -----------------------------------------------------------------

    def preparar(self, *, forzar: bool = False, enmienda: bool = False) -> None:
        """Copia el pre-registro. Si la copia existente difiere, no se sigue, salvo que se pida:

        - `enmienda`: cambió solo una lectura derivada (las variantes de una prueba de clips, la
          relectura por sujeto de una de tomas). Se archiva lo que esa lectura había dado y se
          rehace; lo demás (la inferencia, las sesiones importadas) queda como está.
        - `forzar`: se archiva la carpeta entera y la prueba empieza de cero.
        """
        self.dir.mkdir(parents=True, exist_ok=True)
        copia = self.dir / "prueba.yaml"
        original = self.prueba.ruta.read_text(encoding="utf-8")
        if copia.is_file() and copia.read_text(encoding="utf-8") != original:
            if enmienda:
                self._enmendar(copia)
            elif not forzar:
                raise PreRegistroCambiado(
                    f"{self.prueba.id}: el pre-registro cambió después de empezar a correr "
                    f"({copia} difiere de {self.prueba.ruta}). Una prueba no se re-ajusta: "
                    "volvé el prueba.yaml a como estaba. Si es una enmienda declarada, usá --enmienda "
                    "(rehace solo las lecturas derivadas que cambiaron) o --forzar (archiva la carpeta "
                    "actual y empieza de cero). De las dos queda constancia."
                )
            else:
                archivo = self.dir.with_name(f"{self.prueba.id}.descartada-{ahora().replace(':', '')}")
                os.replace(self.dir, archivo)
                self.dir.mkdir(parents=True)
                self.comando(f"--forzar: la carpeta anterior se archivó en {archivo.name}")
        escribir_atomico(copia, original)

    def _enmendar(self, copia: Path) -> None:
        """Rehace solo la lectura derivada que cambió; lo que había dado queda en `enmiendas/<fecha>/`.

        Exige que el resto de la receta sea idéntico: si cambió algo más (el modelo, los prompts, la
        regla principal, los clips), no es una relectura y hay que empezar de cero con `--forzar`.
        El veredicto confirmado se va con el resultado archivado: lo rehecho se vuelve a firmar.
        """
        clave = LECTURAS_DERIVADAS.get(self.prueba.familia)
        if clave is None:
            raise PreRegistroCambiado(
                f"{self.prueba.id}: la familia {self.prueba.familia!r} no tiene lecturas derivadas. "
                "Para rehacerla entera con el pre-registro nuevo, --forzar."
            )
        vieja = (yaml.safe_load(copia.read_text(encoding="utf-8")) or {}).get("receta") or {}
        nueva = self.prueba.receta
        otras = sorted(k for k in set(vieja) | set(nueva) if k != clave and vieja.get(k) != nueva.get(k))
        if otras:
            raise PreRegistroCambiado(
                f"{self.prueba.id}: --enmienda solo rehace `receta.{clave}`, y el pre-registro cambió "
                f"también {otras}. Para rehacer la prueba entera, --forzar."
            )
        marca = ahora().replace(":", "")
        archivo = self.dir / "enmiendas" / marca
        archivo.mkdir(parents=True)
        shutil.copyfile(copia, archivo / "prueba.yaml")
        for nombre in ("resultado.json", "metrics.json"):
            if (self.dir / nombre).is_file():
                os.replace(self.dir / nombre, archivo / nombre)
        crudo = (json.loads(self._corridas_path.read_text(encoding="utf-8"))
                 if self._corridas_path.is_file() else None)
        registros = (crudo or {}).get("corridas", {})
        retirado: dict = {}
        if clave == "variantes":
            antes = {v["nombre"]: v.get("control") for v in vieja.get("variantes") or []}
            ahora_ = {v["nombre"]: v.get("control") for v in nueva.get("variantes") or []}
            rehechas = sorted(n for n in antes if antes[n] != ahora_.get(n))
            for nombre in rehechas:
                if (self.dir / "variantes" / nombre).is_dir():
                    (archivo / "variantes").mkdir(exist_ok=True)
                    os.replace(self.dir / "variantes" / nombre, archivo / "variantes" / nombre)
                for clave_corrida, reg in registros.items():
                    previo = (reg.get("variantes") or {}).pop(nombre, None)
                    if previo is not None:
                        retirado.setdefault(clave_corrida, {})[nombre] = previo
            detalle = (f"variantes que se rehacen o se retiran: {rehechas or 'ninguna'}; "
                       f"nuevas: {sorted(set(ahora_) - set(antes)) or 'ninguna'}")
        else:
            cambio = vieja.get(clave) != nueva.get(clave)
            if cambio:
                for clave_corrida, reg in registros.items():
                    if reg.get(clave) is not None:
                        retirado[clave_corrida] = reg.pop(clave)
            detalle = f"`{clave}` {'se rehace' if cambio else 'no cambió'} ({len(retirado)} registros retirados)"
        escribir_json(archivo / "corridas_retiradas.json", retirado)
        if crudo is not None:
            escribir_json(self._corridas_path, crudo)
        self.comando(f"--enmienda: {detalle}. Lo anterior quedó en enmiendas/{marca}/")

    # --- corridas ---------------------------------------------------------------------

    @property
    def _corridas_path(self) -> Path:
        return self.dir / "corridas.json"

    def corridas(self) -> dict[str, dict]:
        if not self._corridas_path.is_file():
            return {}
        # Las rutas de un resultado ya limpio (rutas.limpiar) vuelven a apuntar a este workspace.
        return self.ent.expandir(json.loads(self._corridas_path.read_text(encoding="utf-8")).get("corridas", {}))

    def guardar_corrida(self, clave: str, registro: dict) -> None:
        corridas = self.corridas()
        corridas[clave] = registro
        escribir_json(
            self._corridas_path,
            {"schema": "corridas.gen2.v1", "prueba": self.prueba.id, "corridas": corridas},
        )

    def corrida_ok(self, clave: str) -> dict | None:
        registro = self.corridas().get(clave)
        return registro if registro and registro.get("estado") == "ok" else None

    # --- texto y JSON -----------------------------------------------------------------

    def comando(self, texto: str) -> None:
        self.dir.mkdir(parents=True, exist_ok=True)
        with (self.dir / "comandos.txt").open("a", encoding="utf-8") as fh:
            fh.write(f"[{ahora()}] {texto}\n")

    def escribir(self, nombre: str, datos) -> Path:
        ruta = self.dir / nombre
        escribir_json(ruta, datos)
        return ruta

    def leer(self, nombre: str):
        ruta = self.dir / nombre
        return json.loads(ruta.read_text(encoding="utf-8")) if ruta.is_file() else None

    def guardar_ejemplo(self, dir_generado: Path) -> None:
        """Copia, una vez, el manifiesto y las configs expandidos de la primera corrida a
        `logs/ejemplo/`: lo que se envió exactamente, versionado junto al resultado (los
        generados viven en `runs/`, que git ignora)."""
        destino = self.logs / "ejemplo"
        if destino.exists():
            return
        destino.mkdir(parents=True)
        for archivo in sorted(Path(dir_generado).glob("*.yaml")):
            (destino / archivo.name).write_text(archivo.read_text(encoding="utf-8"), encoding="utf-8")
        (destino / "LEEME.txt").write_text(
            f"Configuración expandida de la primera corrida ({Path(dir_generado).name}). "
            "Las demás difieren solo en el clip/estrato y el nombre de la corrida; sus huellas "
            "están en corridas.json.\n",
            encoding="utf-8",
        )

    def resultado(self, datos: dict) -> Path:
        previo = self.leer("resultado.json") or {}
        confirmado = (previo.get("veredicto") or {}).get("confirmado")
        cuerpo = {"schema": "resultado.gen2.v1", "id": self.prueba.id, "titulo": self.prueba.titulo,
                  "informe": self.prueba.datos.get("informe") or [], "generado": ahora(), **datos}
        # Un veredicto confirmado por una persona no lo pisa una re-agregación. Pero la firma se dio sobre el
        # resultado anterior: queda dicho cuál (`resultado_firmado`), y `estado` avisa que hay que volver a
        # firmar. `veredicto` escribe una firma nueva, sin esa marca.
        if confirmado and isinstance(cuerpo.get("veredicto"), dict):
            confirmado = dict(confirmado)
            confirmado.setdefault("resultado_firmado", previo.get("generado"))
            cuerpo["veredicto"]["confirmado"] = confirmado
        return self.escribir("resultado.json", cuerpo)
