#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Genera la web de la guía a partir de contenido/ y datos/. Uso: python3 construir.py (necesita pandoc)."""
import hashlib, html, json, re, subprocess
from pathlib import Path

RAIZ = Path(__file__).parent
TITULO, LEMA = "Inteligencia artificial en educación", "Guía práctica para el profesorado"
ORIGINAL = "https://descargas.intef.es/cedec/proyectoedia/guias/contenidos/inteligencia_artificial/"
# Resultado de la evaluación VCER: solo se cambia, con su texto en el pie, al repetir la evaluación
VCER = "https://vibe-coding-educativo.github.io/vibe-responsable/vcer/?r=recomendable&p=100&f=2026-12&v=1.0&t=Inteligencia%20artificial%20en%20educaci%C3%B3n&u=https%3A%2F%2Fiaeducacion.github.io%2F"
INDICE = json.loads((RAIZ / "datos/indice.json").read_text(encoding="utf-8"))
FUENTES = json.loads((RAIZ / "datos/fuentes.json").read_text(encoding="utf-8"))
BUSQUEDA = json.loads((RAIZ / "datos/busqueda.json").read_text(encoding="utf-8"))
ICONOS = json.loads((RAIZ / "datos/iconos.json").read_text(encoding="utf-8"))
NOVEDADES = json.loads((RAIZ / "datos/novedades.json").read_text(encoding="utf-8"))["novedades"]
WEB = "https://iaeducacion.github.io/"
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
e = html.escape


def leer(r): return (RAIZ / r).read_text(encoding="utf-8")
def fecha(f): return f"{int(f[8:])} de {MESES[int(f[5:7]) - 1]} de {f[:4]}"
def huella(r): return hashlib.sha256((RAIZ / r).read_bytes()).hexdigest()[:8]
def hecha(p): return p == "novedades" or (RAIZ / f"contenido/{p}.md").exists()
def dibujo(n): return leer(f"recursos/dibujos/{n}.svg").strip().replace("<svg ", '<svg class="dibujo" aria-hidden="true" ', 1)


def icono(n):
    s = re.sub(r"<!--.*?-->", "", leer(f"recursos/iconos/{n}.svg"), flags=re.S)
    return ('<svg class="icono" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            + re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1).strip() + "</svg>")


def marca(tipo):
    """El icono de una parte de la guía, siempre el mismo para la misma clase de contenido (ADR 5)."""
    n, texto = ICONOS["tipos"][tipo]
    return f'<i class="marca" title="{e(texto)}" aria-hidden="true">{icono(n)}</i>'


def tipo_de(clave, ide, titulo, dentro):
    """Qué es un apartado: lo dice una excepción, la conversación que contiene o su título."""
    if x := ICONOS["excepciones"].get(f"{clave}#{ide}"): USADAS.add(f"{clave}#{ide}"); return x
    if ide != "referencias" and '<div class="charla' in dentro: return "conversacion"
    return next((t for r, t in ICONOS["reglas"] if re.search(r, titulo, re.I)), "explicacion")


USADAS = set()


def recuadros(h):
    """Un texto recuadrado dice qué es: un mensaje para la IA o, dentro de «::: ejemplo», un texto de ejemplo."""
    rotulo = lambda n, t: f'<p class="rotulo">{icono(n)}{t}</p>'
    h = re.sub(r'<div class="ejemplo">\s*<blockquote>(.*?)</blockquote>\s*</div>', lambda m: f'<blockquote class="ejemplo">{rotulo("file-text", "Texto de ejemplo")}{m.group(1)}</blockquote>', h, flags=re.S)
    return h.replace("<blockquote>", f'<blockquote>{rotulo("message-square-text", "Mensaje para la IA")}')


def tabla(m):
    """Con textos largos, en el móvil cada fila pasa a ser una ficha con el título de su columna; si no, se desplaza."""
    h = re.sub(r"<colgroup>.*?</colgroup>", "", m.group(0), flags=re.S)
    cab = [re.sub("<[^>]+>", "", c).strip() for c in re.findall(r"<th[^>]*>(.*?)</th>", h, re.S)]
    celdas = re.findall(r"<td[^>]*>(.*?)</td>", h, re.S)
    largas = sum(len(re.sub("<[^>]+>", "", c)) for c in celdas) / max(1, len(celdas)) > 14
    filas = [re.sub(r"<td[^>]*>", lambda _, n=iter(cab): f'<td data-t="{next(n, "")}">', f) for f in re.split(r"(?=<tr[^>]*>)", h)]
    h = re.sub(r"<table[^>]*>", "<table>", "".join(filas))
    h = re.sub(r"<th[^>]*>\s*</th>", "<td></td>", h)  # una cabecera vacía confunde al lector de pantalla
    return f'<div class="tabla {"fichas" if largas else "corrida"}" tabindex="0">{h}</div>' if not largas else f'<div class="tabla fichas">{h}</div>'


def pandoc(md, chat=False):
    formato = "markdown"
    if chat:  # en los mensajes, los títulos van en negrita y los huecos para escribir se dibujan como una raya
        formato += "+hard_line_breaks+lists_without_preceding_blankline"
        md = re.sub(r"^#+ (.+)$", lambda m: "**" + m.group(1).replace("**", "") + "**", md, flags=re.M)
        md = re.sub(r"(?<=\S) {2,}(?=\S)", "\u2003", md)
        md = re.sub(r"_{4,}", lambda m: "\\_" * min(len(m.group(0)), 14), md)
    h = subprocess.run(["pandoc", "-f", formato, "-t", "html5", "--wrap=none"], input=md, capture_output=True, text=True, check=True).stdout.strip()
    h = re.sub(r"<table[^>]*>.*?</table>", tabla, h, flags=re.S)
    return re.sub(r'<a href="(https?://[^"]+)"', r'<a target="_blank" rel="noopener" href="\1"', h)


def comprobar_literal(clave, corta, entera):
    """Cada fragmento entre dos «[…]» tiene que estar tal cual en la conversación completa."""
    llano = lambda t: re.sub(r"\s+", " ", t).strip()
    for m, n in zip(corta, entera, strict=True):
        for trozo in m["texto"].split("[…]"):
            trozo = llano(trozo).rstrip(".") if m["de"] == "ia" else llano(trozo)
            if trozo and trozo not in llano(n["texto"]):
                raise SystemExit(f"{clave}: este fragmento no es literal:\n{trozo[:300]}")


def conversacion(clave, pasos=False):
    """La conversación abreviada, con el comentario de cada mensaje; debajo, plegada, la completa sin retocar.
    En una página larga (ADR 4) va por pasos: cada uno, un mensaje y su respuesta."""
    c, entera = json.loads(leer(f"contenido/{clave}.comentada.json")), json.loads(leer(f"contenido/{clave}.conversacion.json"))
    comprobar_literal(clave, c["mensajes"], entera["mensajes"])
    voz = lambda m: c.get("voz", "Docente") if m["de"] == "docente" else "Claude"
    s = []
    for m in c["mensajes"]:
        nota = f'<aside class="nota"><b>{e(m["nota"][0])}</b> {e(m["nota"][1])}</aside>' if "nota" in m else ""
        s.append(f'<div class="turno {m["de"]}"><div class="mensaje"><span class="voz">{icono("user-round" if m["de"] == "docente" else "message-square-more")}{voz(m)}</span>{pandoc(m["texto"], True)}</div>{nota}</div>')
        if "figura" in m:
            s.append(f'<figure>{dibujo(m["figura"][0])}<figcaption>{e(m["figura"][1])}</figcaption></figure>')
    if pasos:
        juntos = []
        for x in s:
            if x.startswith('<div class="turno docente"') or not juntos: juntos.append("")
            juntos[-1] += x
        s = [f'<div class="paso">{x}</div>' for x in juntos]
    if pasos and not any("[…]" in m["texto"] for m in c["mensajes"]):
        return f'<div class="charla" data-pasos>{"".join(s)}</div><p class="origen">{e(c["origen"])}</p>'
    if not any("[…]" in m["texto"] for m in c["mensajes"]):  # ya se ve entera
        return f'<div class="charla">{"".join(s)}</div><p class="origen">{e(c["origen"])}</p>'
    toda = "".join(f'<div class="turno {m["de"]}"><div class="mensaje"><span class="voz">{icono("user-round" if m["de"] == "docente" else "message-square-more")}{voz(m)}</span>{pandoc(m["texto"], True)}</div></div>' for m in entera["mensajes"])
    return (f'<div class="charla">{"".join(s)}</div><p class="origen">{e(c["origen"])}</p>'
            f'<details class="entera"><summary>Conversación completa</summary><div class="charla sola">{toda}</div></details>')


def enlace(p, nombre, raiz, actual=None):
    if p == actual: return f'<a href="{p}.html" aria-current="page">{e(nombre)}</a>'
    return f'<a href="{raiz}{p}.html">{e(nombre)}</a>' if hecha(p) else f'<span class="pendiente">{e(nombre)}</span>'


def lenguetas(raiz, actual):
    """El índice lateral: cada apartado con el dibujo que lo identifica en la portada; el abierto, en su color."""
    s = ""
    for a in INDICE:
        aqui = any(p == actual for p, _ in a["paginas"])
        s += (f'<details class="s-{a["id"]}" name="indice"{" open" if aqui else ""}><summary>{dibujo(a["id"])}<span>{e(a["nombre"])}</span></summary><ul>'
              + "".join(f"<li>{enlace(p, n, raiz, actual)}</li>" for p, n in a["paginas"]) + "</ul></details>")
    return s


def pagina(archivo, titulo, descripcion, cuerpo, clase=""):
    r = ""; muestra = archivo[:-5] if (RAIZ / f"recursos/compartir/{archivo[:-5]}.png").exists() else ""       # herramientas/compartir.py
    muestra = f"recursos/compartir/{muestra}.png" if muestra else "recursos/compartir.png"
    t = TITULO if titulo is None else f"{titulo} | {TITULO}"
    (RAIZ / archivo).write_text(f'''<!DOCTYPE html>
<html lang="es" class="{clase}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(descripcion)}">
<link rel="canonical" href="{WEB}{"" if archivo == "index.html" else archivo}">
<meta property="og:title" content="{e(titulo or TITULO)}"><meta property="og:description" content="{e(descripcion)}"><meta property="og:type" content="website"><meta property="og:url" content="{WEB}{"" if archivo == "index.html" else archivo}"><meta property="og:image" content="{WEB}{muestra}?v={huella(muestra)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta property="og:locale" content="es_ES">
<link rel="icon" href="{r}recursos/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}recursos/estilos.css?v={huella("recursos/estilos.css")}">
<script src="{r}recursos/guia.js?v={huella("recursos/guia.js")}"></script>
</head>
<body>
<a class="saltar" href="#contenido">Ir al contenido</a>
<header><div class="ancho"><a class="sitio" href="{r}index.html"><img src="{r}recursos/logo.svg" alt="" width="34" height="34"><span>{TITULO}</span></a>
<div class="utiles"><button type="button" class="abre-compartir" title="Compartir esta página" aria-label="Compartir esta página" aria-expanded="false">{icono("share-2")}</button><button type="button" class="abre-buscar" title="Buscar en la guía" aria-keyshortcuts="Control+K /">{icono("search")}<span>Buscar</span></button>
<button type="button" class="tema" title="Cambiar entre tema claro y oscuro" aria-label="Cambiar entre tema claro y oscuro">{icono("moon")}{icono("sun")}</button></div></div></header>
{cuerpo}
<footer><div class="ancho">
<p>Adaptación actualizada de <a target="_blank" rel="noopener" href="{ORIGINAL}">«Inteligencia artificial en educación»</a>, de Juan José de Haro, publicada por el Cedec (INTEF) en el Proyecto EDIA con licencia CC BY-SA 4.0. Se han modificado la estructura y los contenidos. El Cedec no ha revisado esta versión ni responde de ella.</p>
<p>© 2026 <a target="_blank" rel="noopener" href="https://jjdeharo.github.io/">Juan José de Haro</a>. Contenidos con licencia <a target="_blank" rel="noopener" href="https://creativecommons.org/licenses/by-sa/4.0/deed.es">CC BY-SA 4.0</a>. Uso de IA: <a target="_blank" rel="noopener" href="https://jjdeharo.github.io/miae/?nivel=4">nivel 4 del MIAE</a>. <a target="_blank" rel="noopener" href="{e(VCER)}">Evaluación VCER de la versión 1.0: Recomendable (100 %), diciembre de 2026</a>. <a href="novedades.html">Versión {NOVEDADES[0]["version"]}, {fecha(NOVEDADES[0]["fecha"])}</a>.</p>
</div></footer>
<dialog id="buscar" aria-label="Buscar en la guía" data-indice="recursos/indice.js?v=" data-motor="recursos/buscador.js?v={huella("recursos/buscador.js")}"><form role="search">{icono("search")}<input type="search" autocomplete="off" spellcheck="false" enterkeyhint="search" aria-label="Buscar en la guía" placeholder="¿Qué se busca?"><button type="button" class="cerrar" aria-label="Cerrar el buscador">{icono("x")}</button></form>
<div class="hallazgos"><div class="sugerencias"><p>Por ejemplo:</p>{"".join(f'<button type="button">{e(x)}</button>' for x in BUSQUEDA["ejemplos"])}</div><p class="parecido" hidden>No hay nada exacto. Lo más parecido:</p><p class="nada" hidden>No se ha encontrado nada. Se puede probar con otras palabras.</p><p class="fallo" hidden>El buscador no se ha podido cargar. Se puede volver a intentar.</p><ol></ol></div><p class="oculto cuantos" role="status"></p></dialog>
</body></html>
''', encoding="utf-8")


def portada():
    intro = leer("contenido/portada.md").strip()
    filas = "".join(f'<section class="lamina s-{a["id"]}">{dibujo(a["id"])}<div><h2>{e(a["nombre"])}</h2><ul>'
                    + "".join(f"<li>{enlace(p, n, '')}</li>" for p, n in a["paginas"]) + "</ul></div></section>" for a in INDICE)
    pagina("index.html", None, intro, f'''<main id="contenido" class="ancho portada">
<div class="presenta"><h1>{TITULO}</h1><p class="lema">{LEMA}</p>{pandoc(intro)}
<p><a class="boton" href="que-es-la-ia.html">Empezar la guía</a></p></div>
<nav class="laminas" aria-label="Índice de la guía">{filas}</nav></main>''', "es-portada")


def figura(nombre, pie):
    alta = float(re.search(r'viewBox="0 0 ([\d.]+)', leer(f"recursos/dibujos/{nombre}.svg")).group(1)) <= 440      # una infografía con letras
    return f'<figure class="suelta{" alta" if alta else ""}" data-dibujo="{nombre}">{dibujo(nombre)}<figcaption>{e(pie)}</figcaption></figure>'


def interactivo(nombre, pie):
    """Un ejemplo que funciona, tal como lo devolvió la IA (ADR 3). Va en un recuadro aislado: no puede leer ni cambiar la página.
    Cada alto es el medido para un tramo de anchos: hasta 350 píxeles, hasta 420, hasta 600 y más."""
    f = f"recursos/interactivos/{nombre}.html"; x = json.loads(leer(f"recursos/interactivos/{nombre}.json")); n = len(x["prompts"]); v = f"{f}?v={huella(f)}"
    hecho = f'Lo ha hecho {e(x["modelo"])} el {fecha(x["fecha"])}' + (" con el prompt que se muestra debajo." if n == 1 else f", en {n} mensajes que se muestran debajo.")
    pide = "".join(f'<blockquote>{pandoc(p, True)}</blockquote>' for p in x["prompts"])
    return (f'<figure class="interactivo" data-interactivo="{nombre}"><iframe src="{v}" title="{e(pie)}" sandbox="allow-scripts" loading="lazy" style="{";".join(f"--h{i}:{h}px" for i, h in enumerate(x["altos"]))}"></iframe>'
            f'<figcaption>{e(pie)} {hecho}</figcaption><p class="hacer"><a href="{f}" target="_blank" rel="noopener">Abrir en grande</a><a href="{f}" download="{nombre}.html">Descargar</a></p>'
            f'<details class="entera"><summary>{"Prompt completo" if n == 1 else "Todos los mensajes"}</summary>{pide}</details>'
            f'<details class="entera"><summary>Código completo</summary><button type="button" class="copiar">Copiar el código</button><pre tabindex="0"><code>{e(leer(f))}</code></pre></details></figure>')


def siguiente(clave):
    hechas = [(p, n) for a in INDICE for p, n in a["paginas"] if hecha(p)]
    k = [p for p, _ in hechas].index(clave) + 1
    return f'<p class="siguiente">Página siguiente: <a href="{hechas[k][0]}.html">{e(hechas[k][1])}</a></p>' if k < len(hechas) else ""


def novedades():
    """La página de cambios sale de datos/novedades.json."""
    s = "Cambios publicados en la guía, con el más reciente al principio. Cada versión indica las páginas que se han modificado.\n"
    for v in NOVEDADES:
        s += f"\n## Versión {v['version']}, {fecha(v['fecha'])}\n\n"
        s += "".join("- " + (f"[{NOMBRES[c['pagina']]}]({c['pagina']}.html): " if c.get("pagina") else "") + c["texto"] + "\n" for c in v["cambios"])
    return s


NOMBRES = {p: n for a in INDICE for p, n in a["paginas"]}


def limpio(h):
    h = re.sub(r'<figure class="interactivo".*?<figcaption>(.*?)</figcaption>.*?</figure>', r" \1 ", h, flags=re.S)
    h = re.sub(r'<p class="rotulo">.*?</p>', "", h)
    h = re.sub(r"<svg.*?</svg>|<details class=\"entera\">.*</details>|<span class=\"voz\">.*?</span>", " ", h, flags=re.S)
    h = re.sub(r"</t[dh]>(?=\s*<t[dh])", " · ", h); h = re.sub(r"(?<![.:;!?])</(tr|li)>", ". ", h)
    return re.sub(r"\s+([.,;:)])", r"\1", re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"</?(a|em|strong|code|b)\b[^>]*>", "", h))))).strip()


def indexar(ap, clave, nombre, entrada, cuerpo):
    """Lo que encuentra el buscador: un elemento por página y otro por apartado, con su color, su título y su texto."""
    pon = lambda a, n, t: SITIOS.append({"p": f"{clave}.html", "a": a, "n": n, "t": t, "g": nombre, "c": ap["id"], **({"b": b} if (b := BUSQUEDA["preguntas"].get(f"{clave}#{a}")) else {})})
    pon("", nombre, limpio(entrada))
    if clave == "novedades": return      # repite las palabras de todas las demás
    for a, n, t in re.findall(r'<h[23] id="([^"]+)">(.*?)</h[23]>(.*?)(?=<h[23] id=|\Z)', cuerpo, re.S):
        if a != "referencias" and limpio(t): pon(a, limpio(n), limpio(t))


SITIOS = []
LEYENDA = '<details class="leyenda s-guia"><summary>Qué indica cada icono</summary><ul>' + "".join(f"<li>{icono(n)}{e(t)}</li>" for n, t in ICONOS["tipos"].values()) + "</ul></details>"


def pestanas(m):
    """Ejemplos equivalentes, uno por ###. Sin JavaScript se ven seguidos."""
    return '<div class="pestanas">' + "".join(f"<section>{x}</section>" for x in re.split(r"(?=<h3 id=)", m.group(1).strip()) if x.strip()) + "</div>"


def citar(cuerpo):
    """Cada cita de la que hay referencia la enseña en una ventana al pulsarla, sin bajar al final (recursos/guia.js)."""
    antes, marca, refs = cuerpo.partition('<div class="referencias">'); donde = {}
    def numera(m):
        u = re.search(r'href="([^"#]+)', m.group(1)); n = len(donde)
        if not u: return m.group(0)
        donde[u.group(1)] = f"ref-{n + 1}"; return f'<p id="ref-{n + 1}">{m.group(1)}</p>'
    refs = re.sub(r"<p>(.*?)</p>", numera, refs, flags=re.S)
    return re.sub(r'<a (target="_blank" rel="noopener" href="([^"#]+)[^"]*")', lambda m: f'<a class="cita" data-ref="{donde[m.group(2)]}" {m.group(1)}' if m.group(2) in donde else m.group(0), antes) + marca + refs


def plegar(cuerpo):
    """Una página larga (ADR 4): cada apartado, plegado, con una frase que dice qué hay dentro. El primero queda abierto."""
    s = ""
    for i, x in enumerate(re.split(r"(?=<h2 id=)", cuerpo)):
        m = re.match(r'(<h2 id="([^"]+)">.*?</h2>)\s*(<p class="dentro">.*?</p>)?(.*)', x, re.S)
        if not m: s += x; continue
        frase = re.sub("</?p[^>]*>", "", m.group(3) or ("Las fuentes citadas en la página." if m.group(2) == "referencias" else ""))
        s += f'<details class="pliego"{"" if "<details" in s else " open"}><summary>{m.group(1)}<span>{frase}</span></summary><div class="dentro">{m.group(4)}</div></details>'
    return s


def articulo(ap, clave, nombre):
    md = novedades() if clave == "novedades" else leer(f"contenido/{clave}.md")
    md = md.replace("{{comprobado}}", fecha(FUENTES["comprobado"])).replace("{{web}}", WEB)
    entrada, _, resto = md.partition("\n## "); larga = "{{dentro|" in resto
    entrada, _, resumen = entrada.partition("\n::: resumen\n"); resumen = pandoc(resumen.strip().removesuffix(":::")) if resumen else ""
    partes = recuadros(pandoc("## " + resto)).split("<p>{{conversacion}}</p>")
    cuerpo = conversacion(clave, larga).join(partes) if len(partes) > 1 else partes[0]
    cuerpo = re.sub(r"<p>\{\{figura:([a-z]+)\|(.*?)\}\}</p>", lambda m: figura(m.group(1), html.unescape(m.group(2))), cuerpo)
    cuerpo = re.sub(r"<p>\{\{interactivo:([a-z]+)\|(.*?)\}\}</p>", lambda m: interactivo(m.group(1), html.unescape(m.group(2))), cuerpo)
    cuerpo = re.sub(r"<p>\{\{dentro\|(.*?)\}\}</p>", r'<p class="dentro">\1</p>', cuerpo)
    cuerpo = re.sub(r'<div class="pestanas">(.*?)</div>', pestanas, cuerpo, flags=re.S)
    indexar(ap, clave, nombre, pandoc(entrada) + resumen, cuerpo)
    titulos = [] if clave == "novedades" else [(i, t, tipo_de(clave, i, limpio(t), x)) for i, t, x in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>(.*?)(?=<h2 id=|\Z)', cuerpo, re.S)]
    for i, t, x in titulos: cuerpo = cuerpo.replace(f'<h2 id="{i}">', f'<h2 id="{i}">{marca(x)}', 1)
    apartados = f'''<nav class="aqui" aria-label="Apartados de esta página"><ul>{"".join(f'<li><a href="#{i}">{icono(ICONOS["tipos"][x][0])}{t}</a></li>' for i, t, x in titulos if i != "referencias")}</ul></nav>'''
    pagina(f"{clave}.html", nombre, re.sub(r"\s+", " ", entrada).strip(), f'''<div class="ancho libro s-{ap["id"]}">
<nav class="indice" aria-label="Índice de la guía"><details class="plegable" open><summary>Índice de la guía</summary><div>{lenguetas("", clave)}{LEYENDA}</div></details></nav>
<main id="contenido"><div class="cabeza">{dibujo(ap["id"])}<div><h1>{e(nombre)}</h1><div class="entrada">{pandoc(entrada)}</div></div></div>
{f'<section class="resumen" aria-labelledby="en-pocas-palabras"><h2 id="en-pocas-palabras">{marca("resumen")}En pocas palabras</h2>{resumen}</section>' if resumen else ""}{"" if larga else apartados}
<article>{plegar(citar(cuerpo)) if larga else cuerpo}</article>{siguiente(clave)}</main></div>''')


portada()
for a in INDICE:
    for p, n in a["paginas"]:
        if hecha(p): articulo(a, p, n)
# El índice del buscador lleva su huella en la dirección, para que el navegador no guarde uno viejo
texto = "window.INDICE=" + json.dumps(SITIOS, ensure_ascii=False, separators=(",", ":")) + ";\nwindow.IGUALES=" + json.dumps(BUSQUEDA["iguales"], ensure_ascii=False) + ";\n"
(RAIZ / "recursos/indice.js").write_text(texto, encoding="utf-8")
for f in [RAIZ / "index.html", *(RAIZ / x["p"] for x in SITIOS if not x["a"])]:
    f.write_text(re.sub(r"(?<=\d) %", "\u00a0%", f.read_text(encoding="utf-8")).replace('"recursos/indice.js?v="', f'"recursos/indice.js?v={huella("recursos/indice.js")}"'), encoding="utf-8")
if perdidas := set(BUSQUEDA["preguntas"]) - {f'{x["p"][:-5]}#{x["a"]}' for x in SITIOS}: print("datos/busqueda.json habla de apartados que ya no existen:", ", ".join(sorted(perdidas)))
if sobran := set(ICONOS["excepciones"]) - USADAS: print("datos/iconos.json habla de apartados que ya no existen:", ", ".join(sorted(sobran)))
# Una página retirada sigue llevando a la que la sustituye, para que no se rompan los enlaces de otras webs
RETIRADAS = json.loads(leer("datos/retiradas.json")) if (RAIZ / "datos/retiradas.json").exists() else {}
for vieja, nueva in RETIRADAS.items():
    (RAIZ / f"{vieja}.html").write_text(f'<!DOCTYPE html>\n<html lang="es"><head><meta charset="utf-8"><title>{e(TITULO)}</title><meta http-equiv="refresh" content="0; url={nueva}.html"><link rel="canonical" href="{WEB}{nueva}.html"></head><body><p>Esta página se ha unido a <a href="{nueva}.html">{e(NOMBRES[nueva])}</a>.</p></body></html>\n', encoding="utf-8")
(RAIZ / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{WEB}{x}</loc></url>\n" for x in ["", *(f"{p}.html" for p in NOMBRES)]) + "</urlset>\n", encoding="utf-8")
(RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {WEB}sitemap.xml\n", encoding="utf-8")
