#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""La imagen que se ve al compartir cada página: su título, con el dibujo y el color de su apartado. Hace solo las que faltan o han
cambiado de título. Uso: python3 herramientas/compartir.py, antes de construir.py (necesita Playwright)."""
import hashlib, html, json
from pathlib import Path
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).parent.parent; SALIDA = RAIZ / "recursos/compartir"; SALIDA.mkdir(exist_ok=True)
HECHAS = SALIDA / "hechas.json"; hechas = json.loads(HECHAS.read_text(encoding="utf-8")) if HECHAS.exists() else {}
paginas = {p: (a, n) for a in json.loads((RAIZ / "datos/indice.json").read_text(encoding="utf-8")) for p, n in a["paginas"]}
for f in SALIDA.glob("*.png"):
    if f.stem not in paginas: f.unlink(); hechas.pop(f.stem, None)
marca = lambda a, n: hashlib.sha256(f"{a['id']}|{n}|1".encode()).hexdigest()[:8]
faltan = [(p, a, n) for p, (a, n) in paginas.items() if hechas.get(p) != marca(a, n) or not (SALIDA / f"{p}.png").exists()]
if faltan:
    estilos = (RAIZ / "recursos/estilos.css").as_uri()
    with sync_playwright() as pw:
        nav = pw.chromium.launch(); pag = nav.new_page(viewport={"width": 1200, "height": 630}, color_scheme="light"); molde = RAIZ / ".compartir.html"
        try:
            for p, a, n in faltan:
                dibujo = (RAIZ / f"recursos/dibujos/{a['id']}.svg").read_text(encoding="utf-8")
                molde.write_text(f'''<!DOCTYPE html><html lang="es" data-theme="light"><meta charset="utf-8"><link rel="stylesheet" href="{estilos}"><style>
body {{ width: 1200px; height: 630px; min-height: 0; background: var(--p); border-left: 36px solid var(--c); padding: 64px 70px 54px 60px; justify-content: space-between; }}
main {{ display: grid; grid-template-columns: 1fr 270px; gap: 50px; align-items: center; flex: 1; }} h1 {{ margin: 0; color: var(--c); font-size: {92 if len(n) < 32 else 78}px; letter-spacing: -.03em; }} svg {{ width: 270px; height: auto; display: block; }}
p {{ margin: 0; font-size: 36px; }}</style><body class="s-{a["id"]}"><main><h1>{html.escape(n)}</h1>{dibujo}</main><p>Inteligencia artificial en educación. Guía práctica</p></body></html>''', encoding="utf-8")
                pag.goto(molde.as_uri()); pag.evaluate("document.fonts.ready"); pag.wait_for_timeout(80); pag.screenshot(path=str(SALIDA / f"{p}.png")); hechas[p] = marca(a, n)
        finally: molde.unlink(missing_ok=True); nav.close()
HECHAS.write_text(json.dumps(dict(sorted(hechas.items())), indent=1) + "\n", encoding="utf-8")
print("imágenes para compartir:", len(faltan), "nuevas")
