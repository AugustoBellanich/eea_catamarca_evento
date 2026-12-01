"""Ilustraciones de cabecera de cada ficha (img/estaciones/<id>.svg), todas con el mismo estilo: paisaje del valle a la
tarde (cielo cálido, sol, cerros del Ambato, suelo) y, adelante, lo que representa a la estación, en planos de color.

Uso: python herramientas/ilustraciones.py   (actualiza también "foto" en datos/estaciones.json)
Dibujos propios y genéricos; no usan fotos, marcas ni personajes.
"""
import json, math, os, random

RAIZ = os.path.join(os.path.dirname(__file__), "..")
W, H, SUELO = 1200, 520, 392

# Paleta común
TIERRA, TIERRA2, TIERRA3 = "#e4d2ad", "#d2bb8f", "#b89a6a"
HOJA1, HOJA2, HOJA3, HOJA4 = "#3f6b34", "#5a8a3f", "#7fae58", "#a9c97f"
TRONCO, TRONCO2 = "#6b4a30", "#8a6442"
SOMBRA = "rgba(60,45,25,.18)"
TINTA = "#3a2e22"


def base(contenido, sol=(1000, 132)):
    sx, sy = sol
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">
<defs>
  <linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9dcc0"/><stop offset=".55" stop-color="#f6eedc"/><stop offset="1" stop-color="#fbf5e8"/></linearGradient>
  <radialGradient id="sol" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3cf"/><stop offset=".45" stop-color="#f7d68d"/><stop offset="1" stop-color="#f7d68d" stop-opacity="0"/></radialGradient>
  <linearGradient id="suelo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{TIERRA}"/><stop offset="1" stop-color="{TIERRA2}"/></linearGradient>
  <filter id="grano" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7" result="r"/>
    <feColorMatrix in="r" values="0 0 0 0 .35  0 0 0 0 .27  0 0 0 0 .18  0 0 0 .09 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
  <filter id="suave"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#cielo)"/>
<circle cx="{sx}" cy="{sy}" r="150" fill="url(#sol)"/>
<circle cx="{sx}" cy="{sy}" r="46" fill="#fbe2a4"/>
<path d="M0 300 C120 240 210 262 300 232 C390 202 470 250 560 226 C650 202 760 168 860 210 C950 246 1060 196 1200 230 V{SUELO} H0Z" fill="#cdc6ad"/>
<path d="M0 332 C140 300 260 318 380 296 C520 270 640 312 780 292 C900 276 1040 300 1200 286 V{SUELO} H0Z" fill="#b8bf98"/>
<path d="M0 {SUELO - 8} C300 {SUELO - 22} 800 {SUELO - 2} 1200 {SUELO - 16} V{H} H0Z" fill="url(#suelo)"/>
{contenido}
<rect width="{W}" height="{H}" fill="#000" filter="url(#grano)"/>
</svg>"""


def sombra(x, y, rx, ry=None):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry or rx * .16}" fill="{SOMBRA}"/>'


def copa(x, y, r, colores=(HOJA1, HOJA2, HOJA3), semilla=1, n=9, achata=1.0):
    rnd = random.Random(semilla)
    out = []
    for i, c in enumerate([colores[0]] * n + [colores[1]] * n + [colores[2]] * (n // 2)):
        a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0, r * .62) * (1 - i / (3 * n)) ** .3
        rr = r * rnd.uniform(.32, .5) * (1 if c == colores[0] else .85 if c == colores[1] else .6)
        cx = x + math.cos(a) * d - (0 if c == colores[0] else r * .08); cy = y + math.sin(a) * d * achata - (0 if c == colores[0] else r * .1)
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{c}"/>')
    return "".join(out)


def arbol(x, suelo, alto, r, colores=(HOJA1, HOJA2, HOJA3), semilla=1, achata=1.0, tronco=TRONCO):
    t = f'<path d="M{x - r * .08} {suelo} C{x - r * .06} {suelo - alto * .5} {x - r * .12} {suelo - alto * .8} {x - r * .02} {suelo - alto} L{x + r * .06} {suelo - alto} C{x + r * .08} {suelo - alto * .7} {x + r * .1} {suelo - alto * .4} {x + r * .1} {suelo} Z" fill="{tronco}"/>'
    return sombra(x + r * .3, suelo + 4, r * 1.05) + t + copa(x, suelo - alto - r * .35, r, colores, semilla, achata=achata)


def hoja(x, y, largo, ancho, ang, c1, c2=None):
    c2 = c2 or c1
    return (f'<g transform="translate({x} {y}) rotate({ang})"><path d="M0 0 C{largo * .3} {-ancho} {largo * .75} {-ancho} {largo} 0 C{largo * .75} {ancho} {largo * .3} {ancho} 0 0Z" fill="{c1}"/>'
            f'<path d="M0 0 C{largo * .3} {-ancho} {largo * .75} {-ancho} {largo} 0Z" fill="{c2}"/><path d="M0 0 L{largo * .95} 0" stroke="rgba(255,255,255,.35)" stroke-width="1.2"/></g>')


def surcos(y0, n, color=TIERRA3, alfa=.35):
    out = []
    for i in range(n):
        y = y0 + i * (H - y0) / n + i * i * 1.2
        out.append(f'<path d="M0 {y:.0f} C400 {y - 6:.0f} 800 {y + 6:.0f} 1200 {y - 2:.0f}" stroke="{color}" stroke-width="{2 + i * .8:.1f}" fill="none" opacity="{alfa}"/>')
    return "".join(out)


def hilera_arboles(y, n, x0, x1, r, alto, colores, semilla, achata=1.0):
    return "".join(arbol(x0 + (x1 - x0) * i / max(1, n - 1), y, alto, r, colores, semilla + i, achata) for i in range(n))


# ---------------------------------------------------------------------- estaciones
def e1():  # Laboratorio de aceites y planta piloto: olivar, rama con aceitunas, botella y probeta
    plata = ("#55653a", "#7b8a55", "#a7b285")
    fondo = hilera_arboles(SUELO - 2, 6, 40, 520, 36, 22, plata, 3, .8)
    rama = '<path d="M520 120 C600 170 690 220 760 300 C800 345 840 372 880 386" stroke="#6b5a3c" stroke-width="7" fill="none" stroke-linecap="round"/>'
    hojas = "".join(hoja(520 + t * 360, 120 + t * 260 + (t * t * 20), 92, 13, a, "#6f7d4a", "#a9b48a")
                    for t, a in [(.05, -10), (.12, 40), (.22, -25), (.3, 55), (.4, -5), (.48, 70), (.58, 10), (.66, 80), (.76, 30)])
    olivas = "".join(f'<ellipse cx="{x}" cy="{y}" rx="15" ry="20" fill="{c}" transform="rotate({r} {x} {y})"/><ellipse cx="{x - 5}" cy="{y - 7}" rx="4" ry="6" fill="#fff" opacity=".35" transform="rotate({r} {x} {y})"/>'
                     for x, y, c, r in [(618, 214, "#2f2a3a", -20), (648, 236, "#4b3a52", 10), (690, 268, "#6a7d2e", -15), (722, 300, "#3b2f45", 15), (604, 246, "#7d8f3a", 0)])
    botella = f'''{sombra(985, 400, 70)}
      <path d="M958 150 h50 v40 c0 18 40 30 40 76 v120 c0 10 -8 16 -18 16 h-94 c-10 0 -18 -6 -18 -16 v-120 c0 -46 40 -58 40 -76z" fill="#e9eedc" opacity=".55"/>
      <path d="M926 262 h118 v124 c0 10 -8 16 -18 16 h-82 c-10 0 -18 -6 -18 -16z" fill="#c9a227"/>
      <path d="M926 262 h118 v26 h-118z" fill="#ddb93b"/>
      <rect x="944" y="300" width="82" height="58" rx="6" fill="#fbf7ea"/><path d="M958 322 h54 M958 336 h40" stroke="#6f7d4a" stroke-width="4"/>
      <rect x="952" y="126" width="62" height="28" rx="5" fill="#2f5a2a"/>
      <path d="M912 196 c-6 70 -4 140 4 196" stroke="#fff" stroke-width="7" opacity=".45" fill="none" stroke-linecap="round"/>'''
    probeta = f'''{sombra(1105, 400, 30)}<path d="M1088 230 h34 v150 a17 17 0 0 1 -34 0z" fill="#e8eef0" opacity=".85"/>
      <path d="M1088 300 h34 v80 a17 17 0 0 1 -34 0z" fill="#e3c04b"/><path d="M1082 230 h46" stroke="#9aa4a6" stroke-width="5" stroke-linecap="round"/>
      <path d="M1096 250 v120" stroke="#fff" stroke-width="4" opacity=".6"/>'''
    gota = '<path d="M860 420 c-14 22 -22 34 -22 46 a22 22 0 0 0 44 0 c0 -12 -8 -24 -22 -46z" fill="#d8b22f"/><circle cx="853" cy="466" r="5" fill="#fff" opacity=".5"/>'
    return base(fondo + rama + hojas + olivas + botella + probeta + gota)


def e2():  # Protección vegetal: hoja con insecto, lupa y trampa de monitoreo en un monte frutal
    fondo = hilera_arboles(SUELO - 2, 7, 20, 640, 34, 26, (HOJA1, HOJA2, HOJA3), 11)
    trampa = f'''{sombra(260, 470, 40)}<path d="M258 470 v-170" stroke="{TRONCO}" stroke-width="8"/>
      <rect x="208" y="250" width="100" height="72" rx="4" fill="#f2d43a"/><rect x="208" y="250" width="100" height="72" rx="4" fill="none" stroke="#c7a91f" stroke-width="3"/>
      {''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{TINTA}"/>' for x, y in [(226, 270), (250, 296), (284, 268), (296, 306), (236, 308), (270, 282)])}'''
    hojagr = '''<g transform="translate(560 300) rotate(-18)">
      <path d="M0 0 C60 -150 300 -180 420 -60 C340 40 140 90 0 0Z" fill="#5a8a3f"/><path d="M0 0 C60 -150 300 -180 420 -60 C300 -60 140 -40 0 0Z" fill="#7fae58"/>
      <path d="M0 0 C140 -40 300 -60 420 -60" stroke="#3f6b34" stroke-width="5" fill="none"/>
      <path d="M110 -30 l40 -60 M200 -46 l50 -62 M290 -55 l40 -50 M150 -22 l40 40 M240 -40 l46 42" stroke="#3f6b34" stroke-width="3" fill="none"/></g>'''
    insecto = '''<g transform="translate(760 210) rotate(10)"><ellipse cx="0" cy="0" rx="34" ry="28" fill="#d23b2a"/><path d="M0 -28 v56" stroke="#3a2e22" stroke-width="3"/>
      <circle cx="-12" cy="-8" r="6" fill="#3a2e22"/><circle cx="14" cy="6" r="6" fill="#3a2e22"/><circle cx="-10" cy="14" r="5" fill="#3a2e22"/><circle cx="12" cy="-14" r="5" fill="#3a2e22"/>
      <path d="M-32 -6 a32 26 0 0 1 64 0" fill="none"/><ellipse cx="-40" cy="0" rx="12" ry="14" fill="#3a2e22"/>
      <path d="M-20 24 l-12 18 M0 28 l0 20 M20 24 l12 18 M-20 -24 l-12 -18 M20 -24 l12 -18" stroke="#3a2e22" stroke-width="3"/></g>'''
    lupa = '''<g><circle cx="905" cy="215" r="98" fill="#dfeef1" opacity=".55"/><circle cx="905" cy="215" r="98" fill="none" stroke="#3a3f44" stroke-width="16"/>
      <circle cx="905" cy="215" r="98" fill="none" stroke="#7b848b" stroke-width="5"/>
      <path d="M975 288 l92 98" stroke="#2c3135" stroke-width="30" stroke-linecap="round"/><path d="M975 288 l92 98" stroke="#5b4636" stroke-width="20" stroke-linecap="round"/>
      <g transform="translate(905 215) scale(1.7)"><ellipse cx="0" cy="0" rx="22" ry="17" fill="#8fae3e"/><path d="M-22 0 h44" stroke="#5f7a24" stroke-width="2"/>
        <circle cx="-26" cy="-2" r="7" fill="#5f7a24"/><path d="M-30 -8 l-10 -14 M-26 -9 l-4 -16 M-12 14 l-6 12 M4 16 l2 12 M16 12 l8 10" stroke="#5f7a24" stroke-width="2"/></g>
      <path d="M840 160 a90 90 0 0 1 60 -34" stroke="#fff" stroke-width="8" opacity=".6" fill="none" stroke-linecap="round"/></g>'''
    return base(fondo + trampa + hojagr + insecto + lupa)


def e3():  # Laboratorio de suelos: perfil de suelo con horizontes y raíces, tubos con extractos
    x0, x1, y0 = 330, 760, 210
    horiz = [(y0 + 34, 70, "#4a3524"), (y0 + 104, 80, "#7a5634"), (y0 + 184, 70, "#a98455"), (y0 + 254, 80, "#cdb48a")]
    bloque = f'<path d="M{x0} {y0} h{x1 - x0} l40 -26 h-{x1 - x0} z" fill="#6f9a4a"/><path d="M{x1} {y0} l40 -26 v{H - y0 + 26} l-40 0z" fill="#5e4430"/>'
    capas = "".join(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" fill="{c}"/>' for y, h, c in horiz)
    pasto = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="34" fill="#5a8a3f"/>' + "".join(
        f'<path d="M{x} {y0 + 4} l-6 -22 M{x} {y0 + 4} l6 -26 M{x} {y0 + 4} l14 -18" stroke="#3f6b34" stroke-width="4" stroke-linecap="round"/>' for x in range(x0 + 18, x1, 34))
    rnd = random.Random(4)
    raices = "".join(f'<path d="M{x} {y0 + 34} C{x + rnd.uniform(-30, 30)} {y0 + 90} {x + rnd.uniform(-40, 40)} {y0 + 150} {x + rnd.uniform(-30, 30)} {y0 + rnd.uniform(170, 260)}" stroke="#e8d7b6" stroke-width="{rnd.uniform(2, 4):.1f}" fill="none" opacity=".75"/>' for x in range(x0 + 40, x1, 55))
    piedras = "".join(f'<ellipse cx="{rnd.uniform(x0 + 20, x1 - 20):.0f}" cy="{rnd.uniform(y0 + 270, H - 20):.0f}" rx="{rnd.uniform(8, 18):.0f}" ry="{rnd.uniform(6, 11):.0f}" fill="#e9dcc2"/>' for _ in range(16))
    puntos = "".join(f'<circle cx="{rnd.uniform(x0 + 6, x1 - 6):.0f}" cy="{rnd.uniform(y0 + 110, y0 + 250):.0f}" r="{rnd.uniform(1.5, 3):.1f}" fill="#3d2a1b" opacity=".45"/>' for _ in range(60))
    regla = f'<rect x="{x0 - 46}" y="{y0}" width="22" height="{H - y0}" fill="#f4efe2"/>' + "".join(
        f'<path d="M{x0 - 46} {y} h{12 if i % 2 else 22}" stroke="{TINTA}" stroke-width="2"/>' for i, y in enumerate(range(y0 + 20, H, 26)))
    tubos = sombra(985, 470, 110) + f'<rect x="870" y="380" width="230" height="22" rx="4" fill="#8a6442"/><rect x="870" y="440" width="230" height="22" rx="4" fill="#8a6442"/>' + "".join(
        f'<rect x="{x}" y="270" width="34" height="190" rx="17" fill="#eef3f3" opacity=".9"/><rect x="{x}" y="{270 + 190 - hh}" width="34" height="{hh}" rx="17" fill="{c}"/><path d="M{x + 9} 286 v150" stroke="#fff" stroke-width="4" opacity=".7"/>'
        for x, hh, c in [(888, 110, "#7a5634"), (934, 140, "#a98455"), (980, 96, "#c9a46a"), (1026, 128, "#5a3e28")]) + '<rect x="870" y="380" width="230" height="16" fill="#a37b52"/>'
    return base(bloque + capas + pasto + raices + piedras + puntos + regla + tubos, sol=(1060, 110))


def e4():  # Nogal y pecán: nogal de copa ancha, pecanes altos, nueces y pecanas adelante
    fondo = "".join(arbol(60 + i * 110, SUELO - 4, 70, 34, ("#3a5f32", "#4f7d3c", "#6f9a4a"), 40 + i, 1.5) for i in range(5))
    nogal = arbol(780, 420, 120, 150, ("#3f6b34", "#5a8a3f", "#7fae58"), 5, .8)
    pecan = arbol(1060, 412, 140, 80, ("#36603a", "#4e7d44", "#6f9a58"), 9, 1.4)
    nueces = ""
    for x, y in [(240, 452), (300, 470), (360, 446)]:
        nueces += f'<ellipse cx="{x}" cy="{y}" rx="34" ry="28" fill="#c9a26b"/><path d="M{x} {y - 28} C{x - 8} {y - 8} {x + 8} {y + 8} {x} {y + 28}" stroke="#8a6442" stroke-width="3" fill="none"/>' \
                  f'<path d="M{x - 22} {y - 10} q8 8 0 18 M{x + 20} {y - 12} q-8 10 0 20" stroke="#a57f4c" stroke-width="2" fill="none"/>'
    cascara = '<path d="M150 440 c-30 -40 10 -70 40 -60 c-6 20 -4 50 -40 60z" fill="#5a8a3f"/><path d="M152 444 c40 -10 60 20 36 48 c-12 -18 -30 -28 -36 -48z" fill="#4a7a34"/>'
    pecanas = "".join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="26" fill="#7a4a2a" transform="rotate({r} {x} {y})"/><path d="M{x} {y - 22} v44" stroke="#3a2e22" stroke-width="2" opacity=".5" transform="rotate({r} {x} {y})"/>'
                      for x, y, r in [(470, 462, 70), (510, 478, 100), (452, 490, 80)])
    return base(fondo + nogal + pecan + sombra(320, 480, 150) + cascara + nueces + pecanas)


def e5():  # Aromáticas y cultivos industriales: romero, umbelas de comino y anís, ajos y girasol perenne
    silphium = ""
    for i, x in enumerate(range(40, 1200, 78)):
        h = 120 + (i % 3) * 18
        silphium += f'<path d="M{x} {SUELO} v-{h}" stroke="#5a7a3a" stroke-width="4"/>' + hoja(x, SUELO - h * .5, 40, 10, -150, "#5a8a3f") + hoja(x, SUELO - h * .6, 40, 10, -30, "#5a8a3f") + \
            "".join(f'<ellipse cx="{x}" cy="{SUELO - h}" rx="7" ry="18" fill="#f0c02a" transform="rotate({a} {x} {SUELO - h})"/>' for a in range(0, 360, 40)) + f'<circle cx="{x}" cy="{SUELO - h}" r="8" fill="#a9772b"/>'
    romero = ""
    for cx in (200, 430):
        romero += sombra(cx, 470, 120)
        rnd = random.Random(cx)
        for _ in range(34):
            a = rnd.uniform(-1.2, 1.2); L = rnd.uniform(70, 150)
            x2, y2 = cx + math.sin(a) * L * 1.1, 470 - math.cos(a) * L
            romero += f'<path d="M{cx} 470 Q{(cx + x2) / 2 + rnd.uniform(-10, 10):.0f} {(470 + y2) / 2:.0f} {x2:.0f} {y2:.0f}" stroke="#4f6e52" stroke-width="3" fill="none"/>'
            for t in (.4, .6, .8, .95):
                px, py = cx + (x2 - cx) * t, 470 + (y2 - 470) * t
                romero += f'<path d="M{px:.0f} {py:.0f} l{rnd.choice([-1, 1]) * 9} -6" stroke="#6f8f6a" stroke-width="4" stroke-linecap="round"/>'
            romero += f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="5" fill="#8f86c9"/>'
    umbelas = ""
    for x in (640, 720, 800):
        umbelas += f'<path d="M{x} 480 C{x - 6} 400 {x + 8} 330 {x} 250" stroke="#7aa05a" stroke-width="4" fill="none"/>'
        for a in range(-60, 61, 20):
            ex, ey = x + math.sin(math.radians(a)) * 60, 250 - math.cos(math.radians(a)) * 46
            umbelas += f'<path d="M{x} 250 L{ex:.0f} {ey:.0f}" stroke="#7aa05a" stroke-width="2.5"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="9" fill="#fbf7ee"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="3" fill="#e9d99a"/>'
    ajos = sombra(1000, 488, 130) + "".join(
        f'<path d="M{x} {y} c-36 0 -54 -30 -40 -58 c10 -20 30 -30 40 -54 c10 24 30 34 40 54 c14 28 -4 58 -40 58z" fill="#f4eee3"/><path d="M{x} {y} c-12 -20 -12 -60 0 -112 M{x - 20} {y - 6} c-10 -20 -6 -40 10 -70 M{x + 20} {y - 6} c10 -20 6 -40 -10 -70" stroke="#d9cdb8" stroke-width="3" fill="none"/>'
        f'<path d="M{x} {y - 112} v-70" stroke="#7aa05a" stroke-width="6"/>' for x, y in [(940, 486), (1030, 492), (1100, 476)])
    return base(silphium + romero + umbelas + ajos)


def e6():  # Producción animal: corral, cabra, oveja y gallinas
    corral = f'<g>{"".join(f"<rect x=\"{x}\" y=\"250\" width=\"16\" height=\"170\" rx=\"3\" fill=\"#8a6442\"/>" for x in range(40, 1200, 150))}' \
             f'<rect x="20" y="280" width="1180" height="16" fill="#a37b52"/><rect x="20" y="340" width="1180" height="16" fill="#a37b52"/></g>'
    cabra = f'''{sombra(450, 470, 140)}<g>
      <path d="M330 300 C340 260 420 250 520 262 C560 268 580 290 578 330 L572 360 C560 390 500 392 450 388 C400 386 350 380 336 352 Z" fill="#7a5a44"/>
      <rect x="350" y="370" width="16" height="96" rx="6" fill="#5e4430"/><rect x="390" y="374" width="16" height="92" rx="6" fill="#6b4e38"/>
      <rect x="520" y="370" width="16" height="96" rx="6" fill="#5e4430"/><rect x="552" y="366" width="16" height="98" rx="6" fill="#6b4e38"/>
      <path d="M560 290 C580 250 600 220 620 214 C650 206 676 222 672 250 C668 276 640 292 610 300 Z" fill="#7a5a44"/>
      <path d="M626 212 C622 180 600 160 580 158 M640 214 C646 178 630 150 610 140" stroke="#4a3626" stroke-width="7" fill="none" stroke-linecap="round"/>
      <path d="M616 236 c-16 -8 -30 -6 -40 4 c12 10 28 10 40 -4z" fill="#5e4430"/><circle cx="646" cy="238" r="5" fill="{TINTA}"/>
      <path d="M660 272 c4 18 0 34 -10 44 c-6 -14 -4 -30 10 -44z" fill="#e8e0d2"/>
      <path d="M332 306 c-20 -6 -30 6 -36 20" stroke="#7a5a44" stroke-width="10" fill="none" stroke-linecap="round"/></g>'''
    oveja = f'''{sombra(820, 478, 130)}<g>
      <rect x="740" y="390" width="16" height="84" rx="6" fill="#3a2e22"/><rect x="770" y="394" width="16" height="80" rx="6" fill="#3a2e22"/>
      <rect x="868" y="390" width="16" height="84" rx="6" fill="#3a2e22"/><rect x="894" y="386" width="16" height="86" rx="6" fill="#3a2e22"/>
      {"".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f4efe4"/>' for x, y, r in [(760, 340, 46), (810, 318, 52), (866, 330, 50), (900, 360, 40), (820, 372, 50), (750, 376, 34)])}
      {"".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e2d9c8"/>' for x, y, r in [(790, 390, 26), (860, 392, 24), (830, 350, 18)])}
      <path d="M690 316 c-10 -30 10 -56 40 -54 c26 2 40 26 36 52 c-4 28 -26 46 -48 42 c-16 -4 -24 -20 -28 -40z" fill="#3a2e22"/>
      <ellipse cx="702" cy="290" rx="22" ry="9" fill="#3a2e22" transform="rotate(-25 702 290)"/><circle cx="726" cy="300" r="4" fill="#fff"/></g>'''
    gallinas = ""
    for x, y, s in [(1000, 470, 1), (1110, 488, .85), (180, 480, .9)]:
        gallinas += f'''<g transform="translate({x} {y}) scale({s})">{sombra(0, 0, 50)}<path d="M-46 -40 C-50 -90 0 -110 30 -86 C50 -70 52 -40 34 -20 C10 0 -36 0 -46 -40Z" fill="#2c2a2e"/>
          <path d="M-40 -60 C-70 -90 -76 -54 -56 -36 Z" fill="#1f1d22"/><path d="M-34 -50 C-10 -40 10 -44 26 -60" stroke="#55505a" stroke-width="4" fill="none"/>
          <circle cx="30" cy="-96" r="20" fill="#2c2a2e"/><path d="M22 -116 c6 -12 18 -12 20 0 c6 -8 14 -2 10 8 z" fill="#d23b2a"/><path d="M48 -98 l16 4 l-16 6z" fill="#e3a72f"/>
          <path d="M42 -84 c4 10 0 18 -6 20 c-4 -6 -2 -14 6 -20z" fill="#d23b2a"/><circle cx="36" cy="-100" r="3" fill="#f3e4b0"/>
          <path d="M-6 -6 v20 M14 -6 v20" stroke="#e3a72f" stroke-width="4"/></g>'''
    return base(corral + cabra + oveja + gallinas)


def e7():  # Vid: espaldera con racimos de uva criolla
    postes = "".join(f'<rect x="{x}" y="200" width="14" height="{SUELO - 200 + 10}" fill="#8a6442"/>' for x in (60, 440, 820, 1180))
    alambres = "".join(f'<path d="M60 {y} C400 {y + 10} 800 {y - 6} 1190 {y + 4}" stroke="#7d7768" stroke-width="2" fill="none"/>' for y in (230, 290))
    rnd = random.Random(7)
    follaje = ""
    for x in range(40, 1200, 26):
        y = 230 + rnd.uniform(-30, 70)
        follaje += parra(x, y, rnd.uniform(22, 32), rnd.choice(["#4f7d3c", "#5a8a3f", "#6f9a4a", "#7fae58"]), rnd.uniform(0, 60))
    racimos = ""
    for x, y, c in [(250, 300, "#5b2c5f"), (560, 310, "#6b3570"), (900, 296, "#4e2453"), (420, 330, "#8a9a3a")]:
        racimos += racimo(x, y, c)
    grande = racimo(760, 230, "#4e2453", 1.9) + parra(700, 210, 70, "#5a8a3f", -20) + parra(830, 200, 60, "#7fae58", 30)
    tronco = '<path d="M500 470 C490 420 520 380 505 300 M505 300 C560 280 620 270 700 268 M505 300 C450 282 380 276 300 274" stroke="#6b4a30" stroke-width="16" fill="none" stroke-linecap="round"/>'
    return base(surcos(SUELO + 10, 6) + postes + alambres + tronco + follaje + racimos + grande)


def parra(x, y, r, c, ang):  # hoja de vid de cinco lóbulos
    pts = []
    for i in range(10):
        a = math.radians(ang - 90 + i * 36); rr = r if i % 2 == 0 else r * .74
        pts.append(f"{x + math.cos(a) * rr:.1f},{y + math.sin(a) * rr:.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{c}" stroke="{c}" stroke-width="{r * .35:.1f}" stroke-linejoin="round"/>'


def racimo(x, y, c, s=1.0):
    out = f'<path d="M{x} {y - 30 * s} v{24 * s}" stroke="#6b4a30" stroke-width="{4 * s}"/>'
    filas = [5, 5, 4, 4, 3, 2, 1]
    for f, n in enumerate(filas):
        for k in range(n):
            cx = x + (k - (n - 1) / 2) * 15 * s; cy = y + f * 13 * s
            out += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{8.5 * s:.1f}" fill="{c}"/><circle cx="{cx - 2.5 * s:.1f}" cy="{cy - 3 * s:.1f}" r="{2.4 * s:.1f}" fill="#fff" opacity=".35"/>'
    return out


def e8():  # Almendros, riego y sensores: hilera de almendros, surco con agua y sensor de humedad de suelo
    almendros = "".join(arbol(x, SUELO + 4, 64, 58, ("#4f7d3c", "#6f9a4a", "#9ac06e"), 20 + i, .85) for i, x in enumerate(range(80, 760, 150)))
    frutos = "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="10" fill="#b5c97a" transform="rotate(30 {x} {y})"/>' for x, y in [(96, 290), (240, 300), (390, 286), (530, 296), (680, 290), (130, 320), (560, 322)])
    agua = '<path d="M0 440 C300 420 700 446 1200 424 L1200 452 C700 474 300 448 0 470 Z" fill="#7fb9d6"/><path d="M60 452 c60 -8 120 -8 180 0 M420 450 c60 -8 120 -8 180 0 M820 444 c60 -8 120 -8 180 0" stroke="#e6f4fa" stroke-width="4" fill="none" stroke-linecap="round"/>'
    poste = '<rect x="960" y="190" width="14" height="250" fill="#9aa4a6"/>'
    panel = '<path d="M900 170 l120 -30 l10 44 l-120 30z" fill="#2b4a7a"/><path d="M922 165 l10 44 M948 158 l10 44 M974 152 l10 44 M1000 146 l10 44 M905 192 l120 -30" stroke="#5f86bd" stroke-width="2"/>'
    caja = '<rect x="930" y="240" width="76" height="92" rx="10" fill="#f4f3ee"/><rect x="930" y="240" width="76" height="92" rx="10" fill="none" stroke="#c9c6bb" stroke-width="3"/><circle cx="968" cy="270" r="9" fill="#c62828"/><path d="M948 300 h40 M948 312 h30" stroke="#b9b5aa" stroke-width="4"/>'
    antena = '<path d="M1000 240 v-70" stroke="#3a3f44" stroke-width="5"/><path d="M1018 190 a30 30 0 0 1 0 -36 M1032 200 a50 50 0 0 1 0 -56 M1046 210 a70 70 0 0 1 0 -76" stroke="#008bd2" stroke-width="4" fill="none" stroke-linecap="round"/>'
    cables = '<path d="M950 332 C940 380 920 410 918 470 M968 332 C968 400 966 440 966 500 M986 332 C1000 380 1014 420 1016 520" stroke="#3a3f44" stroke-width="3" fill="none"/>'
    corte = f'<rect x="870" y="440" width="200" height="80" fill="#a98455"/><rect x="870" y="440" width="200" height="80" fill="none" stroke="{TINTA}" stroke-width="2" stroke-dasharray="8 6"/>' + \
            "".join(f'<rect x="{x - 6}" y="{y - 12}" width="12" height="24" rx="3" fill="#f4f3ee"/>' for x, y in [(918, 470), (966, 492), (1016, 512)]) + \
            "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7fb9d6" opacity=".55"/>' for x, y, r in [(900, 470, 10), (940, 500, 12), (990, 480, 9), (1040, 500, 11)])
    return base(almendros + frutos + agua + sombra(968, 446, 60) + poste + panel + caja + antena + cables + corte)


def e9():  # Centro Regional: edificio institucional con galería, bandera y red de vinculación
    red = ""
    nodos = [(140, 140), (290, 92), (430, 150), (780, 96), (920, 160), (1060, 110), (600, 70)]
    for i, (x, y) in enumerate(nodos):
        for x2, y2 in nodos[i + 1:i + 3]:
            red += f'<path d="M{x} {y} L{x2} {y2}" stroke="#008bd2" stroke-width="2" opacity=".35" stroke-dasharray="6 6"/>'
    red += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff"/><circle cx="{x}" cy="{y}" r="5" fill="#008bd2"/>' for x, y in nodos)
    edificio = f'''{sombra(600, 420, 380, 26)}
      <rect x="260" y="230" width="680" height="180" fill="#f3ead8"/><rect x="240" y="214" width="720" height="22" fill="#c8664a"/>
      <path d="M230 214 L600 150 L970 214Z" fill="#b5553c"/>
      {"".join(f'<path d="M{x} 410 v-110 a36 36 0 0 1 72 0 v110z" fill="#e2d4b8"/><path d="M{x + 6} 410 v-108 a30 30 0 0 1 60 0 v108z" fill="#8a6f52" opacity=".55"/>' for x in range(290, 900, 100))}
      <rect x="250" y="404" width="700" height="14" fill="#d9c9a8"/>'''
    bandera = '<rect x="1040" y="150" width="8" height="270" fill="#8c9599"/><rect x="1048" y="160" width="120" height="78" fill="#74acdf"/><rect x="1048" y="186" width="120" height="26" fill="#fff"/><circle cx="1108" cy="199" r="9" fill="#f6b40e"/>'
    personas = ""
    for x, c in [(150, "#2f5a7a"), (190, "#c8664a"), (980, "#5a8a3f")]:
        personas += f'{sombra(x, 470, 26)}<circle cx="{x}" cy="380" r="16" fill="#e3b58c"/><path d="M{x - 22} 470 v-50 a22 22 0 0 1 44 0 v50z" fill="{c}"/>'
    return base(red + edificio + bandera + personas, sol=(150, 100))


def e10():  # Algodón: hileras de plantas con cápsulas abiertas y una rama grande adelante
    rnd = random.Random(10)
    hileras = ""
    for f, y in enumerate((SUELO + 6, SUELO + 40, SUELO + 86)):
        s = .5 + f * .28
        for x in range(-20 + f * 20, 1240, int(70 * s)):
            hileras += f'<path d="M{x} {y} v-{50 * s:.0f}" stroke="#5a7a3a" stroke-width="{3 * s:.1f}"/>' + \
                       "".join(hoja(x, y - 30 * s, 26 * s, 8 * s, a, "#4f7d3c", "#6f9a4a") for a in (-150, -30)) + \
                       "".join(f'<circle cx="{x + dx * s:.0f}" cy="{y - (50 + dy) * s:.0f}" r="{9 * s:.1f}" fill="#fbf8f0"/>' for dx, dy in [(0, 0), (-14, -10), (12, -14)] if rnd.random() > .2)
    rama = '<path d="M760 520 C780 440 820 380 900 330 M840 390 C800 350 760 330 700 320 M880 350 C900 290 940 260 990 250" stroke="#6b4a30" stroke-width="9" fill="none" stroke-linecap="round"/>'
    capsulas = ""
    for x, y, s in [(900, 300, 1.3), (690, 300, 1.0), (1000, 230, 1.1)]:
        capsulas += f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M0 30 l{dx} {dy} l12 -12z" fill="#7a5634"/>' for dx, dy in [(-34, -6), (34, -6), (-10, 26), (14, 26)]) + \
            "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fdfbf5"/>' for cx, cy, r in [(-24, -6, 26), (24, -8, 26), (0, -30, 26), (0, 10, 24)]) + \
            "".join(f'<path d="M{cx - 10} {cy} q10 -8 20 0" stroke="#e8e2d4" stroke-width="2" fill="none"/>' for cx, cy, r in [(-24, -6, 26), (24, -8, 26), (0, -30, 26)]) + '</g>'
    return base(hileras + rama + capsulas)


def e11():  # Apicultura: algarrobo en flor, colmenas, abejas y frasco de miel
    algarrobo = sombra(250, SUELO + 8, 170) + f'<path d="M230 {SUELO + 6} C220 330 240 290 210 240 M222 300 C180 270 140 260 110 240 M226 280 C280 250 320 236 360 230" stroke="{TRONCO}" stroke-width="18" fill="none" stroke-linecap="round"/>' + \
        copa(240, 190, 170, ("#556b2f", "#6b8a3a", "#8fae58"), 3, achata=.55)
    rnd = random.Random(11)
    algarrobo += "".join(f'<path d="M{x:.0f} {y:.0f} q4 14 0 26" stroke="#e8c84a" stroke-width="6" stroke-linecap="round" fill="none"/>' for x, y in [(rnd.uniform(90, 400), rnd.uniform(140, 250)) for _ in range(26)])
    colmenas = ""
    for x, c in [(520, "#f3ead0"), (680, "#e9c46a"), (840, "#f3ead0")]:
        colmenas += f'''{sombra(x + 60, 460, 90)}<rect x="{x + 10}" y="420" width="12" height="40" fill="#6b4a30"/><rect x="{x + 98}" y="420" width="12" height="40" fill="#6b4a30"/>
          <rect x="{x}" y="300" width="120" height="122" fill="{c}"/><path d="M{x} 340 h120 M{x} 380 h120" stroke="#c9b48a" stroke-width="4"/>
          <rect x="{x - 8}" y="286" width="136" height="18" fill="#b5553c"/><rect x="{x + 40}" y="410" width="40" height="8" rx="3" fill="{TINTA}"/>'''
    abejas = ""
    for x, y in [(470, 200), (610, 170), (760, 230), (900, 180), (1000, 250), (560, 260)]:
        abejas += f'''<g transform="translate({x} {y})"><ellipse cx="-4" cy="-10" rx="9" ry="6" fill="#fff" opacity=".85"/><ellipse cx="6" cy="-11" rx="9" ry="6" fill="#fff" opacity=".85"/>
          <ellipse cx="0" cy="0" rx="14" ry="9" fill="#f0b429"/><path d="M-4 -8 v16 M4 -8 v16" stroke="{TINTA}" stroke-width="3"/><circle cx="14" cy="-1" r="5" fill="{TINTA}"/></g>'''
    vuelo = '<path d="M470 200 C520 150 560 210 610 170 C680 120 720 260 760 230 C820 190 860 140 900 180" stroke="#8a6442" stroke-width="2.5" stroke-dasharray="3 9" fill="none" stroke-linecap="round"/>'
    frasco = f'''{sombra(1080, 476, 60)}<path d="M1032 360 h96 v100 c0 12 -10 20 -22 20 h-52 c-12 0 -22 -8 -22 -20z" fill="#d99a1e"/>
      <path d="M1032 360 h96 v24 h-96z" fill="#e8b13a"/><rect x="1026" y="338" width="108" height="26" rx="5" fill="#f3ead0"/>
      <rect x="1048" y="400" width="64" height="44" rx="5" fill="#fbf5e6"/><path d="M1062 416 h36 M1062 428 h24" stroke="#b5553c" stroke-width="4"/>
      <path d="M1042 380 v80" stroke="#fff" stroke-width="5" opacity=".4"/>'''
    return base(algarrobo + colmenas + vuelo + abejas + frasco, sol=(1060, 110))


def e12():  # Pósters: pared de muestra con pósters, focos y una persona mirando
    pared = f'<rect x="120" y="70" width="960" height="{SUELO - 60}" fill="#efe6d3"/><rect x="120" y="70" width="960" height="12" fill="#3a3f44"/>'
    posters = ""
    for i, x in enumerate((190, 470, 750)):
        posters += f'''<path d="M{x + 110} 82 l-50 90 h100z" fill="#fff6d8" opacity=".45"/><rect x="{x + 96}" y="78" width="28" height="14" rx="3" fill="#2c3135"/>
          <rect x="{x}" y="120" width="220" height="250" fill="#fff"/><rect x="{x}" y="120" width="220" height="250" fill="none" stroke="#2c3135" stroke-width="6"/>
          <rect x="{x + 18}" y="138" width="184" height="30" fill="{['#2f6f9f', '#5a8a3f', '#b5553c'][i]}"/>
          <rect x="{x + 18}" y="182" width="86" height="70" fill="{['#cfe2ef', '#dbe8c8', '#f1d6c8'][i]}"/>
          {"".join(f'<rect x="{x + 116}" y="{y}" width="{86 - (y % 3) * 10}" height="6" fill="#c7c2b6"/>' for y in range(184, 252, 14))}
          <path d="M{x + 24} 330 l30 -40 l30 20 l40 -50 l40 30" stroke="{['#2f6f9f', '#5a8a3f', '#b5553c'][i]}" stroke-width="5" fill="none"/>
          {"".join(f'<rect x="{x + 18}" y="{y}" width="184" height="6" fill="#dcd7cb"/>' for y in (270, 284))}'''
    persona = f'{sombra(640, 486, 50)}<circle cx="640" cy="372" r="24" fill="#5b4636"/><path d="M606 488 v-70 a34 34 0 0 1 68 0 v70z" fill="#2f5a7a"/>'
    return base(pared + posters + persona, sol=(1150, 60))


def sum_():  # SUM: charla con pantalla de datos, atril y público
    sala = f'<rect x="0" y="40" width="{W}" height="{SUELO}" fill="#efe6d3"/><rect x="0" y="40" width="{W}" height="14" fill="#c8664a"/>'
    pantalla = '''<rect x="330" y="80" width="540" height="270" rx="6" fill="#fff"/><rect x="330" y="80" width="540" height="270" rx="6" fill="none" stroke="#3a3f44" stroke-width="8"/>
      <rect x="360" y="104" width="220" height="16" rx="4" fill="#008bd2"/>''' + \
        "".join(f'<rect x="{380 + i * 64}" y="{320 - h}" width="40" height="{h}" fill="{c}"/>' for i, (h, c) in enumerate([(70, "#a9c97f"), (120, "#7fae58"), (96, "#5a8a3f"), (160, "#3f6b34")])) + \
        '<path d="M650 300 C700 260 740 280 780 220 C800 190 830 180 850 160" stroke="#e30613" stroke-width="5" fill="none"/><path d="M370 320 h480" stroke="#3a3f44" stroke-width="3"/>'
    atril = f'{sombra(980, 452, 60)}<path d="M950 330 h70 l-10 120 h-50z" fill="#8a6442"/><rect x="940" y="318" width="90" height="18" fill="#6b4a30"/><circle cx="985" cy="268" r="22" fill="#e3b58c"/><path d="M960 330 v-24 a25 25 0 0 1 50 0 v24" fill="#2f5a7a"/>'
    publico = ""
    for fila, (y, s) in enumerate([(430, .9), (480, 1.05)]):
        for i, x in enumerate(range(80 + fila * 50, 1200, 130)):
            c = ["#2f5a7a", "#b5553c", "#5a8a3f", "#7a5a44", "#3a3f44"][(i + fila) % 5]
            publico += f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-40" r="20" fill="#5b4636"/><path d="M-30 30 v-34 a30 30 0 0 1 60 0 v34z" fill="{c}"/></g>'
    return base(sala + pantalla + atril + publico, sol=(-200, -200))


ESCENAS = {"e1": e1, "e2": e2, "e3": e3, "e4": e4, "e5": e5, "e6": e6, "e7": e7, "e8": e8, "e9": e9,
           "e10": e10, "e11": e11, "e12": e12, "sum": sum_}


def main():
    ruta = os.path.join(RAIZ, "datos", "estaciones.json")
    d = json.load(open(ruta, encoding="utf-8"))
    os.makedirs(os.path.join(RAIZ, "img", "estaciones"), exist_ok=True)
    for e in d["estaciones"]:
        f = ESCENAS.get(e["id"])
        if not f: continue
        rel = f"img/estaciones/{e['id']}.svg"
        open(os.path.join(RAIZ, rel), "w", encoding="utf-8").write(f())
        e["foto"] = rel; e["foto_pie"] = None
        print(rel)
    json.dump(d, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
