"""Páginas, contenido, encabezados y manifiesto (spec 05 §1). Anotaciones: F3."""
import json

from conftest import entrar, nuevo_cliente
from servidor.app import CSP_CONTENIDO, CSP_SITIO, ENCABEZADOS, crear_app


def test_tema_o_pestana_inexistentes(cliente):
    entrar(cliente)
    assert cliente.get("/t/nada").status_code == 404
    assert cliente.get("/t/logica").status_code == 200
    assert cliente.get("/contenido/logica/nada").status_code == 404
    assert cliente.get("/contenido/nada/practica").status_code == 404
    assert cliente.get("/contenido/..%2Fsecreto/practica").status_code == 404


def test_csp_del_contenido_y_del_sitio(cliente):
    entrar(cliente)
    r = cliente.get("/contenido/logica/practica")
    assert r.status_code == 200 and "logica-practica" in r.text
    assert r.headers["content-security-policy"] == CSP_CONTENIDO
    for ruta in ("/login", "/", "/api/sesion", "/estaticos/favicon.svg", "/salud", "/t/nada"):
        r = cliente.get(ruta)
        assert r.headers["content-security-policy"] == CSP_SITIO, ruta
        for k, v in ENCABEZADOS.items():
            assert r.headers[k] == v, (ruta, k)


def test_sesion_devuelve_temas_en_orden_y_sin_rutas(cliente):
    entrar(cliente)
    temas = cliente.get("/api/sesion").json()["temas"]
    assert [t["id"] for t in temas] == ["logica", "alu", "fase-1"]
    assert [t["grupo"] for t in temas] == ["", "", "claude"]
    assert temas[1]["secciones"] == [{"id": "general", "nombre": "General", "en": {"nombre": "General"}}]
    assert "archivo" not in str(temas)
    assert temas[0]["pestanas"][1]["aviso"] == "En revisión"


def test_sin_documentacion_automatica(cliente):
    for ruta in ("/docs", "/redoc", "/openapi.json"):
        assert cliente.get(ruta).status_code == 404


def test_salud(cliente):
    assert cliente.get("/salud").status_code == 204


def test_paginas_solo_cargan_recursos_propios(cliente):
    """La CSP del sitio no permite scripts ni estilos en línea ni de otros dominios."""
    import re
    from servidor.app import DIR_WEB
    for pagina in DIR_WEB.glob("*.html"):
        html = pagina.read_text("utf-8")
        assert not re.search(r"<script(?![^>]*\bsrc=)[^>]*>", html), pagina.name
        assert "<style" not in html and " style=" not in html, pagina.name
        for url in re.findall(r'(?:src|href)="([^"]+)"', html):
            assert url.startswith("/"), (pagina.name, url)
            if url.startswith("/estaticos/"):
                assert cliente.get(url).status_code == 200, url


def test_contenido_puede_cargar_three_del_propio_sitio(cliente):
    """P-7: solo scripts del propio sitio, nunca de un CDN."""
    directivas = dict(d.strip().split(" ", 1) for d in CSP_CONTENIDO.split(";"))
    assert directivas["script-src"].split() == ["'self'", "'unsafe-inline'"]
    assert "http" not in directivas["script-src"]
    base = "/estaticos/vendor/three-0.160.0/"
    for archivo in ("three.module.min.js", "addons/controls/OrbitControls.js",
                    "addons/renderers/CSS2DRenderer.js", "addons/environments/RoomEnvironment.js"):
        r = cliente.get(base + archivo)
        assert r.status_code == 200, archivo
        assert "javascript" in r.headers["content-type"], archivo


# ---------- inglés con sesión (P-36) ----------

def test_ingles_con_sesion_pide_login(cliente):
    for ruta in ("/en", "/en/t/logica", "/en/esfera"):
        r = cliente.get(ruta)
        assert r.status_code == 302 and r.headers["location"] == "/en/login", ruta
    assert cliente.get("/en/contenido/logica/practica").status_code == 401
    assert cliente.get("/en/login").status_code == 200
    assert cliente.get("/en/activar").status_code == 200


def test_ingles_con_sesion_sirve_paginas_y_contenido(almacen, contenido, reloj):
    m = json.loads((contenido / "manifiesto.json").read_text("utf-8"))
    m["temas"][0]["pestanas"][0]["en"] = {"etiqueta": "Practice", "aviso": "", "sha256": "e1"}
    (contenido / "manifiesto.json").write_text(json.dumps(m), "utf-8")
    (contenido / "logica-practica.en.html").write_text("<p>practice</p>", "utf-8")
    c = nuevo_cliente(crear_app(almacen, contenido, reloj=reloj))
    entrar(c)
    assert c.get("/en/login").headers["location"] == "/en"
    assert c.get("/login").headers["location"] == "/"
    assert c.get("/en").status_code == 200 and c.get("/en/t/logica").status_code == 200
    assert c.get("/esfera").status_code == 200 and c.get("/en/esfera").status_code == 200  # P-40
    assert c.get("/en/t/nada").status_code == 404
    r = c.get("/en/contenido/logica/practica")
    assert r.text == "<p>practice</p>" and r.headers["content-security-policy"] == CSP_CONTENIDO
    assert c.get("/contenido/logica/practica").text == (contenido / "logica-practica.html").read_text("utf-8")


def test_una_nota_vale_en_los_dos_idiomas(cliente):
    """La API es una sola: la nota no depende del idioma en que se lee la lección (P-36)."""
    entrar(cliente)
    assert cliente.put("/api/anotaciones/logica/practica/s1", json={"texto": "hola"}).status_code == 200
    cliente.get("/en/contenido/logica/practica")
    assert [n["texto"] for n in cliente.get("/api/anotaciones/logica").json()["mias"]] == ["hola"]


def test_three_se_guarda_y_se_comprime(cliente):
    """Las lecciones 3D no deben volver a bajar Three.js cada vez."""
    ruta = "/estaticos/vendor/three-0.160.0/three.module.min.js"
    r = cliente.get(ruta, headers={"Accept-Encoding": "gzip"})
    assert r.status_code == 200 and r.headers["content-encoding"] == "gzip"
    assert r.headers["cache-control"] == "public, max-age=31536000, immutable"
    assert r.headers["content-security-policy"] == CSP_SITIO
    assert r.num_bytes_downloaded < 250_000 and len(r.content) > 600_000
    assert cliente.get("/estaticos/vendor/no-existe.js").headers["cache-control"] == "no-store"
    r = cliente.get("/estaticos/comun.js", headers={"Accept-Encoding": "gzip"})
    assert r.headers["cache-control"] == "no-store" and "content-encoding" not in r.headers


def test_esfera_con_sesion(cliente):
    """/esfera muestra la esfera de la entrada sin cerrar la sesión; sin sesión manda al login (P-40)."""
    r = cliente.get("/esfera")
    assert r.status_code == 302 and r.headers["location"] == "/login"
    entrar(cliente)
    r = cliente.get("/esfera")
    assert r.status_code == 200 and "escena" in r.text
    assert cliente.get("/api/sesion").status_code == 200  # la sesión sigue abierta
