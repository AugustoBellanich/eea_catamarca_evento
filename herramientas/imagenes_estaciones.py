"""Arma la imagen de cabecera de cada ficha (img/estaciones/<id>.jpg) como una lámina: foto real tratada, o, si todavía
no hay foto de la estación, una lámina tipográfica con el nombre científico, curvas de nivel y la ubicación real.

Uso: python herramientas/imagenes_estaciones.py
Fotos de partida en fuentes/fotos/ (hoy, recortes de los pósters de la jornada). Cuando llegue una foto de una estación,
ponerla en fuentes/fotos/ y en LAMINAS (campo "foto"); se vuelve a correr y se actualiza datos/estaciones.json.
"""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from PIL import Image

RAIZ = os.path.join(os.path.dirname(__file__), "..")
W, H, DPI = 1200, 520, 100
ZONAS = {"frutales": "#2e7d32", "laboratorios": "#00838f", "cultivos": "#e65100", "ganaderia": "#6d4c41", "encuentro": "#8e24aa"}

# titulo: nombre científico o del área (va en cursiva si es binomial); dato: línea técnica corta, de la ficha.
# foto: archivo de fuentes/fotos; pie: de dónde sale la foto (se muestra en la ficha).
LAMINAS = {
    "e1": dict(titulo="Olea europaea", dato="Extracción · calidad · degustación", cursiva=True,
               figura="aceite-proceso.jpg", pie="Esquema: póster «Defectos sensoriales en el proceso de extracción del aceite de oliva virgen»"),
    "e2": dict(titulo="Entomología aplicada", dato="Monitoreo y manejo integrado de plagas"),
    "e3": dict(titulo="Análisis de suelos", dato="pH · CE · MO · N · P · K · CIC"),
    "e4": dict(titulo="Juglans regia · Carya illinoinensis", dato="Variedades INTA Catamarca · pecán", cursiva=True),
    "e5": dict(titulo="Silphium · Salvia · Cuminum", dato="Comino · anís · ajo · girasol perenne · romero", cursiva=True),
    "e6": dict(titulo="Ovis aries · Capra hircus", dato="Rumiantes · aves · sanidad animal", cursiva=True,
               foto="rumiantes-ovinos.jpg", foco=(0.55, 0.45), pie="Foto: póster «Pequeños rumiantes», Campo Anexo Santa Cruz"),
    "e7": dict(titulo="Vitis vinifera", dato="Variedades criollas de Tinogasta", cursiva=True),
    "e8": dict(titulo="Prunus dulcis", dato="Riego · humedad de suelo en 3 profundidades", cursiva=True,
               foto="sensor-campo.jpg", foco=(0.45, 0.5), pie="Foto: PROYECTO SENSOR, Laboratorio AGTECH"),
    "e9": dict(titulo="Centro Regional", dato="Catamarca – La Rioja · vinculación"),
    "e10": dict(titulo="Gossypium hirsutum", dato="Ensayo de variedades · bioinsumos", cursiva=True),
    "e11": dict(titulo="Apis mellifera", dato="Monte nativo · algarrobo · mieles", cursiva=True),
    "e12": dict(titulo="Trabajos INTA 2023–2026", dato="Sala de pósters", galeria=True),
    "sum": dict(titulo="Charlas continuas", dato="09:45 a 18:00 · sistemas productivos"),
}


def oscurecer(hexa, f):
    c = matplotlib.colors.to_rgb(hexa)
    return tuple(x * f for x in c)


def dms(v, pos, neg):
    s = pos if v >= 0 else neg
    v = abs(v); g = int(v); m = int((v - g) * 60); seg = (v - g - m / 60) * 3600
    return f"{g}°{m:02d}′{seg:04.1f}″ {s}"


def ubicaciones():
    g = json.load(open(os.path.join(RAIZ, "datos", "estaciones.geojson"), encoding="utf-8"))
    out = {}
    for f in g["features"]:
        p = f["properties"]
        if p.get("tipo") == "estacion" and f["geometry"]["type"] == "Point":
            lon, lat = f["geometry"]["coordinates"]
            out[p["estacion"]] = f"{dms(lat, 'N', 'S')} · {dms(lon, 'E', 'O')}"
    return out


def curvas(ax, semilla, color):
    rng = np.random.default_rng(semilla)
    x, y = np.meshgrid(np.linspace(0, W, 240), np.linspace(0, H, 104))
    z = np.zeros_like(x)
    for _ in range(7):
        cx, cy, s, a = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(120, 380), rng.uniform(-1, 1)
        z += a * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * s * s))
    ax.contour(x, y, z, levels=22, colors=[color], linewidths=0.8, alpha=0.22)


def marco(ax, color="#ffffff"):
    m = 22
    ax.add_patch(Rectangle((m, m), W - 2 * m, H - 2 * m, fill=False, ec=color, lw=0.8, alpha=0.55))
    for x, y, dx, dy in [(m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)]:
        ax.plot([x, x + 26 * dx], [y, y], color=color, lw=2.2); ax.plot([x, x], [y, y + 26 * dy], color=color, lw=2.2)


def textos(ax, e, lam, ubic, sobre_foto):
    num = f"ESTACIÓN {int(e['numero']):02d}" if e.get("numero") else "SUM"
    ax.text(48, H - 52, f"INTA · EEA CATAMARCA   |   {num}", color="white", fontsize=15, family="DejaVu Sans Mono", alpha=0.9, va="center")
    tam = 46 if len(lam["titulo"]) < 26 else 36 if len(lam["titulo"]) < 38 else 30
    ax.text(46, 132, lam["titulo"], color="white", fontsize=tam, family="DejaVu Serif",
            style="italic" if lam.get("cursiva") else "normal", weight="bold" if not lam.get("cursiva") else "normal", va="bottom")
    ax.text(50, 104, lam["dato"], color="white", fontsize=19, family="DejaVu Sans", alpha=0.92, va="center")
    if ubic:
        ax.text(50, 62, ubic, color="white", fontsize=14, family="DejaVu Sans Mono", alpha=0.8, va="center")


def foto_recortada(ruta, foco):
    im = Image.open(ruta).convert("RGB")
    r = W / H; w, h = im.size
    if w / h > r: nw, nh = int(h * r), h
    else: nw, nh = w, int(w / r)
    cx, cy = foco
    x0 = int(min(max(cx * w - nw / 2, 0), w - nw)); y0 = int(min(max(cy * h - nh / 2, 0), h - nh))
    im = im.crop((x0, y0, x0 + nw, y0 + nh)).resize((W, H), Image.LANCZOS)
    a = np.asarray(im).astype(float) / 255
    gris = a.mean(axis=2, keepdims=True)
    a = 0.82 * a + 0.18 * gris                       # algo menos de saturación
    a = np.clip((a - 0.5) * 1.08 + 0.5, 0, 1)        # algo más de contraste
    return a


def lamina(e, lam, ubic, salida, posters):
    color = ZONAS.get(e["zona"], "#008bd2")
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    if lam.get("foto"):
        a = foto_recortada(os.path.join(RAIZ, "fuentes", "fotos", lam["foto"]), lam.get("foco", (0.5, 0.5)))
        ax.imshow(a, extent=(0, W, 0, H), zorder=0)
        # velo del color de la zona y degradé oscuro abajo para leer el texto
        g = np.linspace(1, 0, 256).reshape(-1, 1)
        ax.imshow(np.dstack([np.full((256, 1, 3), oscurecer(color, 0.35)), (0.9 * g ** 1.25 + 0.14)]), extent=(0, W, 0, H), aspect="auto", zorder=1)
        top = np.linspace(0, 1, 256).reshape(-1, 1)
        ax.imshow(np.dstack([np.zeros((256, 1, 3)), 0.45 * top ** 3]), extent=(0, W, 0, H), aspect="auto", zorder=1)
    else:
        g = np.linspace(0, 1, 256).reshape(1, -1)
        c1, c2 = np.array(oscurecer(color, 0.62)), np.array(oscurecer(color, 0.28))
        fondo = (c1[None, None, :] * (1 - g[..., None]) + c2[None, None, :] * g[..., None])
        ax.imshow(fondo, extent=(0, W, 0, H), aspect="auto", zorder=0)
        for x in range(0, W, 40): ax.plot([x, x], [0, H], color="white", lw=0.5, alpha=0.06, zorder=1)
        for y in range(0, H, 40): ax.plot([0, W], [y, y], color="white", lw=0.5, alpha=0.06, zorder=1)
        curvas(ax, sum(map(ord, e["id"])), "white")
        n = e.get("numero")
        ax.text(W - 60, H / 2 + 20, n.zfill(2) if n else "SUM", color="white", fontsize=150, family="DejaVu Serif", weight="bold",
                alpha=0.09, ha="right", va="center")
    if lam.get("figura"):  # esquema real del trabajo, como una figura pegada en la lámina
        im = Image.open(os.path.join(RAIZ, "fuentes", "fotos", lam["figura"])).convert("RGB")
        fw = 470; fh = fw * im.size[1] / im.size[0]; x0, y0 = W - fw - 70, (H - fh) / 2 + 30
        ax.add_patch(FancyBboxPatch((x0 - 12, y0 - 12), fw + 24, fh + 24, boxstyle="round,pad=0,rounding_size=6",
                                    fc="white", ec="none", zorder=3, alpha=0.97))
        ax.imshow(np.asarray(im), extent=(x0, x0 + fw, y0, y0 + fh), zorder=4)
    if lam.get("galeria"):  # pósters reales de la estación, como en la pared de la muestra
        n = len(posters); pw = 150; ph = pw * 1.2; gap = 26; x = (W - (n * pw + (n - 1) * gap)) / 2
        for i, p in enumerate(posters):
            im = Image.open(p).convert("RGB")
            y0 = H - 80 - ph
            ax.add_patch(Rectangle((x + 6, y0 - 8), pw, ph, fc="black", alpha=0.35, zorder=2))
            ax.add_patch(Rectangle((x - 5, y0 - 5), pw + 10, ph + 10, fc="#fdfcf8", ec="#1b1714", lw=2.5, zorder=3))
            ax.imshow(np.asarray(im), extent=(x, x + pw, y0, y0 + ph), zorder=4, aspect="auto")
            x += pw + gap
    marco(ax)
    textos(ax, e, lam, ubic, bool(lam.get("foto")))
    fig.savefig(salida, dpi=DPI, pil_kwargs={"quality": 84, "optimize": True, "progressive": True})
    plt.close(fig)


def main():
    ruta = os.path.join(RAIZ, "datos", "estaciones.json")
    d = json.load(open(ruta, encoding="utf-8"))
    ubic = ubicaciones()
    os.makedirs(os.path.join(RAIZ, "img", "estaciones"), exist_ok=True)
    posters = [os.path.join(RAIZ, "img", "posters", f"{n}-mini.jpg") for n in
               ("aceite-oliva-defectos", "necesidades-hidricas-almendro", "proyecto-sensor", "ovinos-manchego", "sanidad-animal-parasitos")]
    for e in d["estaciones"]:
        lam = LAMINAS.get(e["id"])
        if not lam: continue
        rel = f"img/estaciones/{e['id']}.jpg"
        lamina(e, lam, ubic.get(e["id"]), os.path.join(RAIZ, rel), posters)
        e["foto"] = rel
        e["foto_pie"] = lam.get("pie")
        print(rel)
    json.dump(d, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
