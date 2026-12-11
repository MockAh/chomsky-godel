"""El Mapa del programa (P-42) se genera de estudio/conceptos.md y debe estar al día y en dos idiomas."""
import subprocess
import sys
from pathlib import Path

import armar_mapa_programa as amp

SITIO = Path(__file__).resolve().parent.parent


def test_el_mapa_esta_al_dia_con_conceptos():
    r = subprocess.run([sys.executable, str(SITIO / "armar_mapa_programa.py"), "--revisar"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def test_lee_fases_y_estados():
    texto = """## Estados
| Concepto | Estado |
|---|---|
| no cuenta | ○ |

## Fase 9 · Prueba (en curso)

### Tema 1

| Concepto | Taller | Estado | Evidencia |
|---|---|---|---|
| `a` | la mesa | ✔ | 2026-01-01 |
| b | | ◐ | |
"""
    fases = amp.leer_conceptos(texto)
    assert [f["titulo"] for f in fases] == ["Fase 9 · Prueba (en curso)"]
    filas = fases[0]["bloques"][0]["filas"]
    assert [(r["concepto"], r["estado"]) for r in filas] == [("`a`", "comprendido"), ("b", "mencionado")]
    assert filas[0]["taller"] == "la mesa" and filas[0]["evidencia"] == "2026-01-01"


def test_escapa_html_y_convierte_codigo():
    assert amp.en_linea("`<x>` y **<b>**") == "<code>&lt;x&gt;</code> y <strong>&lt;b&gt;</strong>"


def test_cursivas_fuera_del_codigo():
    assert amp.en_linea("*Layout* y `*p`") == "<em>Layout</em> y <code>*p</code>"
