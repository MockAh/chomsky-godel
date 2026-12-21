"""Vista previa: levanta el sitio con los cambios actuales y saca capturas (P-43).

    sitio/.venv/bin/python sitio/vista.py cpu mapa [--en] [--texto "ALU"] [--completa]

Sirve donde no se puede abrir localhost (Claude Code en la nube, desde el teléfono): Claude corre
esto y enseña las imágenes. Usa el museo con una clave de un solo uso, así que no hace falta cuenta.
No publica nada y todo ocurre en esta máquina. Las capturas quedan en build/vista/ (fuera de git).
"""
from __future__ import annotations

import argparse
import os
import secrets
import socket
import sys
import tempfile
import threading
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

import uvicorn  # noqa: E402
from playwright.sync_api import Error as ErrorNavegador, sync_playwright  # noqa: E402

from armar_contenido import RAIZ, ErrorArmado, armar  # noqa: E402
from servidor import seguridad  # noqa: E402
from servidor.almacen import AlmacenMemoria  # noqa: E402
from servidor.app import crear_app  # noqa: E402

PANTALLAS = {
    "telefono": {"viewport": {"width": 390, "height": 844}, "device_scale_factor": 2,
                 "is_mobile": True, "has_touch": True},
    "escritorio": {"viewport": {"width": 1280, "height": 800}},
}
MAX_TRAMOS = 12


def capturar(pagina, base: str, tema: str, pestana: str, texto: str | None, completa: bool,
             salida: Path, nombre: str) -> list[Path]:
    hechas = []

    def foto(sufijo: str = "") -> None:
        ruta = salida / f"{nombre}{sufijo}.png"
        pagina.screenshot(path=ruta)
        hechas.append(ruta)

    if not (texto or completa):  # la página del sitio, con su barra y la pestaña abierta
        pagina.goto(f"{base}/t/{tema}#{pestana}", wait_until="networkidle")
        pagina.wait_for_timeout(1200)
        foto()
        return hechas
    # solo la lección, para recorrerla
    r = pagina.goto(f"{base}/contenido/{tema}/{pestana}", wait_until="networkidle")
    if not r.ok:
        raise SystemExit(f"La lección respondió {r.status}.")
    pagina.wait_for_timeout(800)
    if texto:
        lugar = pagina.get_by_text(texto).filter(visible=True).first
        if lugar.count() == 0:
            raise SystemExit(f"No se ve el texto «{texto}» en {tema}/{pestana}.")
        lugar.evaluate("e => e.scrollIntoView({block: 'center'})")
        pagina.wait_for_timeout(500)
        foto("-texto")
        return hechas
    alto = pagina.viewport_size["height"]
    total = pagina.evaluate("document.documentElement.scrollHeight")
    tramos = -(-total // alto)
    for i in range(min(tramos, MAX_TRAMOS)):
        pagina.evaluate("y => window.scrollTo(0, y)", i * alto)
        pagina.wait_for_timeout(250)
        foto(f"-{i + 1:02d}")
    if tramos > MAX_TRAMOS:
        print(f"Aviso: la lección mide {tramos} pantallas; solo se capturaron {MAX_TRAMOS}. "
              "Usa --texto para ir a una parte.")
    return hechas


def main() -> int:
    ap = argparse.ArgumentParser(description="Capturas del sitio con los cambios actuales.")
    ap.add_argument("tema")
    ap.add_argument("pestana")
    ap.add_argument("--en", action="store_true", help="versión en inglés")
    ap.add_argument("--pantalla", choices=[*PANTALLAS, "ambas"], default="ambas")
    ap.add_argument("--texto", help="va a la parte de la lección donde aparece este texto")
    ap.add_argument("--completa", action="store_true", help="recorre la lección, pantalla por pantalla")
    ap.add_argument("--salida", type=Path, default=RAIZ / "build" / "vista")
    a = ap.parse_args()

    with tempfile.TemporaryDirectory() as tmp:
        contenido = Path(tmp) / "contenido"
        try:
            m = armar(RAIZ, contenido, permitir_sucio=True)
        except ErrorArmado as e:
            print(f"No se pudo armar el contenido: {e}", file=sys.stderr)
            return 1
        validas = [(t["id"], p["id"]) for t in m["temas"] for p in t["pestanas"]]
        if (a.tema, a.pestana) not in validas:
            print("No existe esa pestaña. Hay: " + ", ".join(f"{t} {p}" for t, p in validas),
                  file=sys.stderr)
            return 1

        clave = secrets.token_urlsafe(24)
        app = crear_app(AlmacenMemoria(), contenido, huella_museo=seguridad.huella(clave))
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        servidor = uvicorn.Server(uvicorn.Config(app, log_level="warning", access_log=False))
        hilo = threading.Thread(target=servidor.run, kwargs={"sockets": [s]}, daemon=True)
        hilo.start()
        limite = time.time() + 15
        while not servidor.started:
            if time.time() > limite or not hilo.is_alive():
                print("El servidor no arrancó.", file=sys.stderr)
                return 1
            time.sleep(0.05)

        base = f"http://localhost:{s.getsockname()[1]}/m/{clave}" + ("/en" if a.en else "")
        a.salida.mkdir(parents=True, exist_ok=True)
        pantallas = PANTALLAS if a.pantalla == "ambas" else [a.pantalla]
        try:
            with sync_playwright() as pw:
                # En la nube ya hay un Chrome (CHROME_PATH); en el escritorio, el de Playwright.
                nav = pw.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
                for pantalla in pantallas:
                    pagina = nav.new_context(**PANTALLAS[pantalla]).new_page()
                    pagina.on("pageerror", lambda e: print(f"Error de JavaScript: {e}"))
                    nombre = f"{a.tema}-{a.pestana}{'-en' if a.en else ''}-{pantalla}"
                    for ruta in capturar(pagina, base, a.tema, a.pestana, a.texto, a.completa,
                                         a.salida, nombre):
                        print(ruta)
                nav.close()
        except ErrorNavegador as e:
            print(f"Falló el navegador: {e}\nSi falta el navegador: define CHROME_PATH o corre "
                  "«sitio/.venv/bin/python -m playwright install chromium».", file=sys.stderr)
            return 1
        finally:
            servidor.should_exit = True
            hilo.join(5)
    return 0


if __name__ == "__main__":
    sys.exit(main())
