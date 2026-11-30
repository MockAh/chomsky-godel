"""Arma la carpeta de contenido a partir de sitio/temas.json (spec 03 §4).

    python sitio/armar_contenido.py [--salida DIR] [--permitir-sucio]

Copia cada archivo declarado como {tema}-{pestana}.html y su versión en inglés como
{tema}-{pestana}.en.html, calcula su sha256 y escribe manifiesto.json (sin las rutas
internas `archivo`). Solo lee las fuentes.
El contenido es bilingüe por regla (P-36): se niega si un tema, pestaña o sección no
tiene su bloque «en», o si una lección y su .en.html anuncian elementos distintos.
Sin --permitir-sucio se niega si algún archivo tiene cambios sin commit.
Siempre se niega si algún HTML no cumple temas/instrucciones-html.md (revisar_html).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from revisar_html import revisar

RAIZ = Path(__file__).resolve().parent.parent
ID_VALIDO = re.compile(r"^[a-z0-9-]+$")
# Clave estable de un elemento anotable (P-24, P-36): igual en el .html y en el .en.html.
DATA_TITULO = re.compile(r'data-titulo="([^"]*)"')


class ErrorArmado(Exception):
    pass


def _git(raiz: Path, *args: str) -> str:
    r = subprocess.run(["git", *args], cwd=raiz, capture_output=True, text=True)
    if r.returncode != 0:
        raise ErrorArmado(f"git {' '.join(args)} falló: {r.stderr.strip()}")
    return r.stdout


def leer_temas(raiz: Path) -> list[dict]:
    datos = json.loads((raiz / "sitio" / "temas.json").read_text("utf-8"))
    temas = datos["temas"]
    vistos = set()
    for t in temas:
        if not ID_VALIDO.match(t["id"]) or t["id"] in vistos:
            raise ErrorArmado(f"id de tema inválido o repetido: {t['id']!r}")
        vistos.add(t["id"])
        if "grupo" in t and not ID_VALIDO.match(t["grupo"]):
            raise ErrorArmado(f"grupo inválido en {t['id']!r}: {t['grupo']!r}")
        if not t["pestanas"]:
            raise ErrorArmado(f"el tema {t['id']!r} no tiene pestañas")
        ids_p = [p["id"] for p in t["pestanas"]]
        if len(set(ids_p)) != len(ids_p) or not all(ID_VALIDO.match(i) for i in ids_p):
            raise ErrorArmado(f"ids de pestaña inválidos en {t['id']!r}: {ids_p}")
        for s in t.get("secciones", []):
            if not ID_VALIDO.match(s["id"]):
                raise ErrorArmado(f"id de sección inválido en {t['id']!r}: {s['id']!r}")
            if not _texto((s.get("en") or {}).get("nombre")):
                raise ErrorArmado(f"falta «en.nombre» en la sección {t['id']}/{s['id']} (P-36)")
        en = t.get("en")
        if not (isinstance(en, dict) and _texto(en.get("corto")) and _texto(en.get("nombre"))):
            raise ErrorArmado(f"el tema {t['id']!r} necesita «en» con corto y nombre (P-36)")
        for p in t["pestanas"]:
            pen = p.get("en")
            if not (isinstance(pen, dict) and _texto(pen.get("etiqueta")) and _texto(pen.get("archivo"))):
                raise ErrorArmado(f"la pestaña {t['id']}/{p['id']} necesita «en» con etiqueta y "
                                  "archivo (su .en.html; P-36)")
            for archivo in (p["archivo"], pen["archivo"]):
                ruta = (raiz / archivo).resolve()
                if not ruta.is_relative_to(raiz) or not ruta.is_file():
                    raise ErrorArmado(f"no existe el archivo {archivo!r}")
            es_ = DATA_TITULO.findall((raiz / p["archivo"]).read_text("utf-8"))
            en_ = DATA_TITULO.findall((raiz / pen["archivo"]).read_text("utf-8"))
            if es_ != en_:
                raise ErrorArmado(f"{t['id']}/{p['id']}: los data-titulo del .html y del .en.html "
                                  "no coinciden; son la clave de las anotaciones y deben ser iguales (P-36)")
    return temas


def _texto(v) -> bool:
    return isinstance(v, str) and bool(v.strip())


def archivos_de(temas: list[dict]) -> list[str]:
    """Todos los HTML declarados: el de cada pestaña y su versión en inglés."""
    return [a for t in temas for p in t["pestanas"] for a in (p["archivo"], p["en"]["archivo"])]


def armar(raiz: Path, salida: Path, permitir_sucio: bool = False) -> dict:
    raiz = raiz.resolve()
    temas = leer_temas(raiz)
    archivos = ["sitio/temas.json"] + archivos_de(temas)
    problemas = [f"{a}: {x}" for a in archivos[1:]
                 for x in revisar((raiz / a).read_text("utf-8"), raiz)]
    if problemas:
        raise ErrorArmado("hay HTML que no cumplen temas/instrucciones-html.md:\n  - "
                          + "\n  - ".join(problemas))
    sucio = bool(_git(raiz, "status", "--porcelain", "--", *archivos).strip())
    if sucio and not permitir_sucio:
        raise ErrorArmado("hay cambios sin commit en el contenido; haz commit o usa --permitir-sucio")
    commit = _git(raiz, "rev-parse", "--short", "HEAD").strip() + ("-sucio" if sucio else "")

    if salida.exists():
        shutil.rmtree(salida)
    salida.mkdir(parents=True)
    manifiesto = {"commit": commit, "temas": []}
    for t in temas:
        pestanas = []
        for p in t["pestanas"]:
            datos = (raiz / p["archivo"]).read_bytes()
            (salida / f"{t['id']}-{p['id']}.html").write_bytes(datos)
            pestana = {
                "id": p["id"], "etiqueta": p["etiqueta"], "anotable": bool(p.get("anotable")),
                "version": p["version"], "sha256": hashlib.sha256(datos).hexdigest(),
                "aviso": p.get("aviso", ""),
            }
            pen = p["en"]
            datos_en = (raiz / pen["archivo"]).read_bytes()
            (salida / f"{t['id']}-{p['id']}.en.html").write_bytes(datos_en)
            pestana["en"] = {"etiqueta": pen["etiqueta"], "aviso": pen.get("aviso", ""),
                             "sha256": hashlib.sha256(datos_en).hexdigest()}
            pestanas.append(pestana)
        tema = {"id": t["id"], "corto": t["corto"], "nombre": t["nombre"],
                "grupo": t.get("grupo", ""),
                "secciones": [{"id": x["id"], "nombre": x["nombre"], "en": {"nombre": x["en"]["nombre"]}}
                              for x in t.get("secciones", [])],
                "pestanas": pestanas, "en": {"corto": t["en"]["corto"], "nombre": t["en"]["nombre"]}}
        manifiesto["temas"].append(tema)
    (salida / "manifiesto.json").write_text(json.dumps(manifiesto, ensure_ascii=False, indent=1), "utf-8")
    return manifiesto


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--salida", type=Path, default=RAIZ / "sitio" / "contenido")
    ap.add_argument("--permitir-sucio", action="store_true")
    args = ap.parse_args()
    try:
        m = armar(RAIZ, args.salida, args.permitir_sucio)
    except ErrorArmado as e:
        print(f"armar_contenido: {e}", file=sys.stderr)
        return 1
    n = sum(2 for t in m["temas"] for p in t["pestanas"])
    print(f"Contenido armado en {args.salida}: {len(m['temas'])} temas, {n} archivos, commit {m['commit']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
