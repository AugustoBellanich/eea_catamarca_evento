"""QR imprimibles de la jornada: uno general para la entrada y uno por estación (pasaporte de sellos).

Uso (desde la raíz del repo):
    pip install segno playwright && playwright install chromium   # una vez
    python herramientas/qr_imprimibles.py

Genera en imprimir/:
    qr-entrada.html / .pdf     cartel A4 de la entrada (se puede imprimir en A3 ampliando, mantiene la proporción)
    qr-estaciones.html / .pdf  un cartel A4 por estación (13 hojas, incluido el SUM)
    qr/*.svg                   los códigos sueltos, para quien arme otra cartelería

Qué abre cada QR (dirección pública de config.js, "sitioPublico"):
    entrada   → <sitio>?qr=entrada   cuenta la visita como "entrada" en las métricas (metricas.js)
    estación  → <sitio>#e1 … #sum    abre la ficha y sella la estación en el pasaporte (app.js)

Datos: datos/estaciones.json, config.js (zonas, sitioPublico) e iconos.js (se leen con node).
Corrección de errores Q (25 %): aguanta suciedad, reflejos o una esquina dañada al aire libre.
"""
import json
import subprocess
import sys
from html import escape
from pathlib import Path

import segno

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "imprimir"


def leer_js():
    """Lee CONFIG e ICONOS ejecutando los .js con node (son window.*)."""
    js = (
        "global.window={};require('./config.js');require('./iconos.js');"
        "process.stdout.write(JSON.stringify({c:window.CONFIG,i:window.ICONOS}))"
    )
    r = subprocess.run(["node", "-e", js], cwd=RAIZ, capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    return d["c"], d["i"]


def qr_svg(url, nombre):
    q = segno.make(url, error="q", micro=False)
    (SALIDA / "qr").mkdir(parents=True, exist_ok=True)
    q.save(str(SALIDA / "qr" / f"{nombre}.svg"), scale=10, border=4, dark="#000000")
    return q.svg_inline(scale=10, border=4, dark="#000000", omitsize=True)


ESTILO = """
@font-face { font-family: Nunito; font-weight: 400; src: url(../lib/fuentes/nunito-latin-400-normal.woff2); }
@font-face { font-family: Nunito; font-weight: 700; src: url(../lib/fuentes/nunito-latin-700-normal.woff2); }
@font-face { font-family: Nunito; font-weight: 800; src: url(../lib/fuentes/nunito-latin-800-normal.woff2); }
@font-face { font-family: Nunito; font-weight: 900; src: url(../lib/fuentes/nunito-latin-900-normal.woff2); }
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: Nunito, system-ui, sans-serif; color: #3c3c3b; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.hoja { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; break-after: page;
  display: flex; flex-direction: column; align-items: center; }
.hoja:last-child { page-break-after: auto; break-after: auto; }
.qr svg { display: block; width: 100%; height: 100%; }
.pie { position: absolute; left: 0; right: 0; bottom: 0; height: 16mm; display: flex; align-items: center;
  justify-content: space-between; padding: 0 14mm; font-size: 11pt; font-weight: 700; color: #fff; }
.pie b { font-weight: 900; }
.url { font-weight: 900; letter-spacing: .02em; }
"""

ESTILO_ESTACION = """
.cabeza { width: 100%; display: flex; align-items: center; justify-content: space-between; padding: 12mm 14mm 0; }
.cabeza img { height: 17mm; }
.zona { font-size: 12pt; font-weight: 900; text-transform: uppercase; letter-spacing: .08em; color: #fff;
  background: var(--c); border-radius: 99px; padding: 2mm 5mm; }
.titulo { display: flex; align-items: center; gap: 7mm; width: 100%; padding: 9mm 14mm 0; }
.disco { flex: none; width: 36mm; height: 36mm; border-radius: 50%; background: #fff; border: 2.2mm solid var(--c);
  display: flex; align-items: center; justify-content: center; position: relative; }
.disco svg { width: 23mm; height: 23mm; }
.num { position: absolute; right: -3mm; bottom: -2mm; min-width: 13mm; height: 13mm; padding: 0 2.5mm; border-radius: 99px;
  background: var(--c); color: #fff; font-size: 20pt; font-weight: 900; display: flex; align-items: center; justify-content: center;
  border: 1.2mm solid #fff; }
.nombres p { margin: 0; }
.rotulo { font-size: 15pt; font-weight: 800; color: var(--c); text-transform: uppercase; letter-spacing: .06em; }
.nombre { font-size: 30pt; font-weight: 900; line-height: 1.05; color: #3c3c3b; margin-top: 1.5mm !important; }
.marco { margin-top: 9mm; width: 142mm; padding: 5mm; border: 2mm solid var(--c); border-radius: 9mm; background: #fff; }
.qr { width: 128mm; height: 128mm; }
.sellala { margin: 7mm 14mm 0; font-size: 22pt; font-weight: 900; text-align: center; line-height: 1.15; }
.sellala span { color: var(--c); }
.como { margin: 3mm 18mm 0; font-size: 12.5pt; font-weight: 700; text-align: center; color: #5b5b5a; line-height: 1.35; }
.pie { background: var(--c); }
"""

ESTILO_ENTRADA = """
.banda { width: 100%; background: #008bd2; display: flex; flex-direction: column; align-items: center; padding: 11mm 14mm 8mm; color: #fff; }
.banda img { height: 21mm; }
.banda h1 { margin: 5mm 0 0; font-size: 30pt; font-weight: 900; line-height: 1.05; text-align: center; }
.banda p { margin: 2.5mm 0 0; font-size: 15pt; font-weight: 800; opacity: .95; text-align: center; }
.escanea { margin: 7mm 14mm 0; font-size: 24pt; font-weight: 900; text-align: center; line-height: 1.12; color: #3c3c3b; }
.escanea span { color: #008bd2; }
.marco { margin-top: 5mm; padding: 4mm; border: 2.2mm solid #008bd2; border-radius: 9mm; }
.qr { width: 104mm; height: 104mm; }
.usos { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm 8mm; margin: 6mm 16mm 0; width: calc(100% - 32mm); }
.uso { display: flex; align-items: center; gap: 3.5mm; font-size: 12.5pt; font-weight: 700; line-height: 1.2; }
.uso .ic { flex: none; width: 13mm; height: 13mm; border-radius: 50%; background: #e5f3fb; display: flex; align-items: center;
  justify-content: center; font-size: 17pt; }
.uso b { font-weight: 900; display: block; color: #3c3c3b; }
.nota { margin: 5mm 16mm 0; font-size: 11pt; font-weight: 700; text-align: center; color: #5b5b5a; }
.pie { background: #3c3c3b; }
"""


def pagina(titulo, estilo, cuerpo):
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>{escape(titulo)}</title>
<style>{ESTILO}{estilo}</style></head><body>
{cuerpo}
</body></html>
"""


def main():
    C, ICON = leer_js()
    sitio = C.get("sitioPublico")
    if not sitio:
        sys.exit("Falta sitioPublico en config.js")
    sitio = sitio.rstrip("/") + "/"
    dominio = sitio.split("://", 1)[1].rstrip("/")
    estaciones = json.loads((RAIZ / "datos" / "estaciones.json").read_text(encoding="utf-8"))["estaciones"]
    zonas = C["zonas"]
    S = C.get("sorteo") or {}
    total = len(estaciones)
    SALIDA.mkdir(exist_ok=True)

    # ---- Entrada ----
    url_entrada = sitio + "?qr=entrada"
    sorteo = (f"Pasaporte de sellos: completalo y participá del sorteo de {escape(S.get('premio', 'un producto INTA'))}"
              if S.get("activo") else "Pasaporte de sellos de las estaciones")
    usos = [
        ("🗺️", "Mapa de la jornada", f"las {total} estaciones y cómo llegar"),
        ("🕑", "Agenda", "charlas y horarios"),
        ("🎫", "Pasaporte", "sellá cada estación con su QR"),
        ("📸", "Foto 70 años", f"compartila con {escape(C.get('hashtag', ''))}"),
    ]
    entrada = f"""<section class="hoja">
  <div class="banda">
    <img src="../{escape(C['logo'])}" alt="INTA 70 años">
    <h1>¡Bienvenidos a la<br>EEA Catamarca!</h1>
    <p>INTA a Puertas Abiertas · {escape(C.get('fecha', ''))}</p>
  </div>
  <p class="escanea">Escaneá y llevá <span>el mapa de la jornada</span><br>en tu teléfono</p>
  <div class="marco"><div class="qr">{qr_svg(url_entrada, "qr-entrada")}</div></div>
  <div class="usos">{''.join(f'<div class="uso"><span class="ic">{i}</span><span><b>{t}</b>{d}</span></div>' for i, t, d in usos)}</div>
  <p class="nota">Se abre en el navegador: no hay que descargar nada ni registrarse. {sorteo}.</p>
  <div class="pie"><span>Abrí la cámara del teléfono y apuntá al código</span><span class="url">{escape(dominio)}</span></div>
</section>"""
    (SALIDA / "qr-entrada.html").write_text(pagina("QR entrada", ESTILO_ENTRADA, entrada), encoding="utf-8")

    # ---- Estaciones ----
    hojas = []
    for e in estaciones:
        z = zonas.get(e["zona"], {"nombre": "", "color": "#008bd2"})
        es_sum = e["id"] == "sum"
        num = "SUM" if es_sum else e["numero"]
        rotulo = "Charlas continuas" if es_sum else f"Estación {e['numero']}"
        nombre = "SUM · Salón de usos múltiples" if es_sum else e["nombre"]
        hojas.append(f"""<section class="hoja" style="--c:{z['color']}">
  <div class="cabeza"><img src="../{escape(C['logoColor'])}" alt="INTA 70 años"><span class="zona">{escape(z['nombre'])}</span></div>
  <div class="titulo">
    <div class="disco">{ICON.get(e['icono'], '')}<span class="num">{escape(num)}</span></div>
    <div class="nombres"><p class="rotulo">{escape(rotulo)}</p><p class="nombre">{escape(nombre)}</p></div>
  </div>
  <div class="marco"><div class="qr">{qr_svg(sitio + '#' + e['id'], 'qr-' + e['id'])}</div></div>
  <p class="sellala">Sellá esta estación en tu <span>Pasaporte 70 años</span></p>
  <p class="como">Escaneá con la cámara del teléfono o con el botón 📷 del Pasaporte del mapa.
    Completá las {total} y participá del sorteo.</p>
  <div class="pie"><span>INTA a Puertas Abiertas · EEA Catamarca</span><span class="url">{escape(dominio)}</span></div>
</section>""")
    (SALIDA / "qr-estaciones.html").write_text(pagina("QR estaciones", ESTILO_ESTACION, "\n".join(hojas)), encoding="utf-8")

    # ---- PDF ----
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Sin playwright: quedan los .html (imprimir desde el navegador, A4, sin márgenes).")
        return
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pag = nav.new_page()
        for nombre in ("qr-entrada", "qr-estaciones"):
            pag.goto((SALIDA / f"{nombre}.html").as_uri())
            pag.wait_for_load_state("networkidle")
            pag.evaluate("document.fonts.ready")
            pag.pdf(path=str(SALIDA / f"{nombre}.pdf"), format="A4", print_background=True,
                    margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        nav.close()
    print("Listo:", ", ".join(sorted(x.name for x in SALIDA.glob("*.pdf"))))


if __name__ == "__main__":
    main()
