"""Arma la pestaña «Mapa del programa» a partir de estudio/conceptos.md (P-42).

    sitio/.venv/bin/python sitio/armar_mapa_programa.py           # escribe los dos HTML
    sitio/.venv/bin/python sitio/armar_mapa_programa.py --revisar # solo dice si están al día

Lee las tablas de conceptos de cada fase (las que tienen columnas «Concepto» y «Estado») y escribe
temas/programa/mapa.html y mapa.en.html. El inglés sale de temas/programa/traducciones.en.json
(texto en español → texto en inglés). Si falta una traducción, no escribe nada: lista las que faltan
y sale con error (P-36: nada sin inglés).
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONCEPTOS = RAIZ / "estudio" / "conceptos.md"
CARPETA = RAIZ / "temas" / "programa"
TRADUCCIONES = CARPETA / "traducciones.en.json"
PLANTILLA = CARPETA / "plantilla.html"
SALIDAS = {"es": CARPETA / "mapa.html", "en": CARPETA / "mapa.en.html"}

ESTADOS = {"○": "por-ver", "◐": "mencionado", "●": "presentado", "✔": "comprendido"}

UI = {
    "es": {
        "titulo_doc": "Mapa del programa — chomsky-godel",
        "eyebrow": "Lecciones de Claude · Programa",
        "titulo": "Mapa del <em>programa</em>",
        "subtitulo": "Todo lo que hay que ver, en orden, y en qué estado está cada concepto",
        "colofon": "Guillermo · Temario aprobado el 2026-12-10",
        "estados": {
            "comprendido": ["Comprendido", "Hay evidencia: lo usó bien solo o lo explicó con sus palabras."],
            "presentado": ["Presentado", "Se definió y explicó en una cápsula; ya se puede preguntar por él."],
            "mencionado": ["Mencionado", "Apareció sin definirse: es una deuda que se salda antes de usarlo."],
            "por-ver": ["Por ver", "Está en el mapa y aún no se presenta."],
        },
        "todos": "Todos",
        "filtro": "Mostrar",
        "conceptos": "conceptos",
        "regla_t": "La regla",
        "regla": "Ninguna pregunta, ejercicio o reto usa un concepto que no esté presentado, y ningún concepto nuevo se apoya en otro que no esté comprendido.",
        "fuente": "Fuente: estudio/conceptos.md, que actualiza el Escriba al cierre de cada sesión.",
        "vacio": "Nada en este estado.",
    },
    "en": {
        "titulo_doc": "Program map — chomsky-godel",
        "eyebrow": "Lessons by Claude · Program",
        "titulo": "Program <em>map</em>",
        "subtitulo": "Everything to be covered, in order, and the state of each concept",
        "colofon": "Guillermo · Syllabus approved on 2026-12-10",
        "estados": {
            "comprendido": ["Understood", "There is evidence: it was used correctly unaided, or explained correctly in the student's own words."],
            "presentado": ["Introduced", "It was defined and explained in a capsule; it can now be asked about."],
            "mencionado": ["Mentioned", "It came up without a definition: a debt to settle before using it."],
            "por-ver": ["Not yet", "It is on the map and has not been introduced yet."],
        },
        "todos": "All",
        "filtro": "Show",
        "conceptos": "concepts",
        "regla_t": "The rule",
        "regla": "No question, exercise or challenge uses a concept that hasn't been introduced, and no new concept rests on one that isn't understood.",
        "fuente": "Source: estudio/conceptos.md, updated by the Scribe at the end of every session.",
        "vacio": "Nothing in this state.",
    },
}


def celdas(linea: str) -> list[str]:
    return [c.strip() for c in linea.strip().strip("|").split("|")]


def leer_conceptos(texto: str) -> list[dict]:
    """Fases (## Fase… / ## Puente…) → bloques (### …) → filas con concepto, taller, estado, evidencia."""
    fases: list[dict] = []
    fase = bloque = None
    lineas = texto.splitlines()
    i = 0
    while i < len(lineas):
        l = lineas[i]
        if l.startswith("## "):
            titulo = l[3:].strip()
            if titulo.startswith(("Fase", "Puente")):
                fase = {"titulo": titulo, "nota": "", "bloques": []}
                fases.append(fase)
            else:
                fase = None
            bloque = None
        elif fase is not None and l.startswith("### "):
            bloque = {"titulo": l[4:].strip(), "filas": []}
            fase["bloques"].append(bloque)
        elif fase is not None and l.startswith("|") and i + 1 < len(lineas) and set(lineas[i + 1].replace("|", "").strip()) <= set("-: "):
            cab = [c.lower() for c in celdas(l)]
            if "concepto" in cab and "estado" in cab:
                if bloque is None:
                    bloque = {"titulo": "", "filas": []}
                    fase["bloques"].append(bloque)
                ic, ie = cab.index("concepto"), cab.index("estado")
                it = cab.index("taller") if "taller" in cab else None
                iv = next((k for k, c in enumerate(cab) if c.startswith("evidencia")), None)
                i += 2
                while i < len(lineas) and lineas[i].startswith("|"):
                    c = celdas(lineas[i])
                    marca = c[ie][:1]
                    if marca not in ESTADOS:
                        raise SystemExit(f"Estado desconocido en conceptos.md: {lineas[i]!r}")
                    bloque["filas"].append({
                        "concepto": c[ic],
                        "taller": c[it] if it is not None else "",
                        "estado": ESTADOS[marca],
                        "evidencia": c[iv] if iv is not None else "",
                    })
                    i += 1
                continue
        elif fase is not None and l.startswith(">") and not fase["bloques"]:
            fase["nota"] = (fase["nota"] + " " + l.lstrip("> ").strip()).strip()
        elif fase is not None and l.strip() and not l.startswith(("|", "#", ">")) and not fase["bloques"]:
            fase["nota"] = (fase["nota"] + " " + l.strip()).strip()
        i += 1
    return [f for f in fases if f["bloques"] or f["nota"]]


def textos(fases: list[dict]) -> list[str]:
    vistos: dict[str, None] = {}
    for f in fases:
        for t in (f["titulo"], f["nota"]):
            if t:
                vistos[t] = None
        for b in f["bloques"]:
            if b["titulo"]:
                vistos[b["titulo"]] = None
            for r in b["filas"]:
                for k in ("concepto", "taller", "evidencia"):
                    if r[k]:
                        vistos[r[k]] = None
    return list(vistos)


def en_linea(md: str) -> str:
    """Markdown en línea mínimo (`código`, **negritas**, *cursivas*) a HTML, escapando todo lo demás."""
    partes = re.split(r"(`[^`]*`)", md)
    salida = []
    for p in partes:
        if p.startswith("`") and p.endswith("`") and len(p) >= 2:
            salida.append(f"<code>{html.escape(p[1:-1])}</code>")
        else:
            e = html.escape(p)
            e = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e)
            salida.append(re.sub(r"\*([^*\s][^*]*?)\*", r"<em>\1</em>", e))
    return "".join(salida)


def armar(idioma: str, fases: list[dict], tr: dict[str, str]) -> str:
    def t(s: str) -> str:
        return en_linea(s if idioma == "es" or not s else tr[s])

    datos = []
    for n, f in enumerate(fases):
        datos.append({
            "id": f"f{n}",
            "titulo": t(f["titulo"]),
            "abierta": "en curso" in f["titulo"],
            "nota": t(f["nota"]),
            "bloques": [{"titulo": t(b["titulo"]),
                         "filas": [{"concepto": t(r["concepto"]), "taller": t(r["taller"]),
                                    "estado": r["estado"], "evidencia": t(r["evidencia"])} for r in b["filas"]]}
                        for b in f["bloques"]],
        })
    ui = UI[idioma]
    plantilla = PLANTILLA.read_text(encoding="utf-8")
    # El JSON va dentro de <script type="application/json">: «</» no puede aparecer tal cual.
    carga = json.dumps({"ui": ui, "fases": datos}, ensure_ascii=False).replace("</", "<\\/")
    return (plantilla.replace("__LANG__", idioma)
            .replace("__TITULO_DOC__", html.escape(ui["titulo_doc"]))
            .replace("__EYEBROW__", ui["eyebrow"]).replace("__TITULO__", ui["titulo"])
            .replace("__SUBTITULO__", ui["subtitulo"]).replace("__COLOFON__", ui["colofon"])
            .replace("__DATOS__", carga))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--revisar", action="store_true", help="no escribe; falla si los HTML no están al día")
    ap.add_argument("--faltan", action="store_true", help="imprime en JSON los textos sin traducción")
    args = ap.parse_args()

    fases = leer_conceptos(CONCEPTOS.read_text(encoding="utf-8"))
    tr = json.loads(TRADUCCIONES.read_text(encoding="utf-8")) if TRADUCCIONES.exists() else {}
    faltan = [s for s in textos(fases) if s not in tr]
    if args.faltan:
        print(json.dumps(faltan, ensure_ascii=False, indent=1))
        return 0
    if faltan:
        print(f"Faltan {len(faltan)} traducciones en {TRADUCCIONES.relative_to(RAIZ)}:", file=sys.stderr)
        for s in faltan:
            print(f"  {s}", file=sys.stderr)
        return 1
    salidas = {idioma: armar(idioma, fases, tr) for idioma in SALIDAS}
    if args.revisar:
        viejos = [str(p.relative_to(RAIZ)) for idioma, p in SALIDAS.items()
                  if not p.exists() or p.read_text(encoding="utf-8") != salidas[idioma]]
        if viejos:
            print("Desactualizados (corre sitio/armar_mapa_programa.py): " + ", ".join(viejos), file=sys.stderr)
            return 1
        print("Mapa del programa: al día")
        return 0
    for idioma, p in SALIDAS.items():
        p.write_text(salidas[idioma], encoding="utf-8")
        print(f"escrito {p.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
