"""Genera las láminas del Journal a partir de los datos de cada artículo.
Uso: python3 scripts/laminas.py   (requiere matplotlib, fonttools y brotli)"""
import tempfile
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Wedge, Circle, FancyBboxPatch
from fontTools.ttLib import TTFont

RAIZ = Path(__file__).resolve().parent.parent
OUT = RAIZ / "assets" / "images"
FONDO, AZUL, TENUE, LINEA = "#f1f3f1", "#143a63", "#56647a", "#c6ced4"
LACRE, AMBAR, MAR, VIOLETA, GRIS = "#d1495b", "#e9a23b", "#00798c", "#7a5c9e", "#aab4bd"

def fuente(nombre):
    f = TTFont(RAIZ / "assets" / "fonts" / f"{nombre}.woff2"); f.flavor = None
    destino = Path(tempfile.gettempdir()) / f"{nombre}.ttf"; f.save(destino)
    return fm.FontProperties(fname=str(destino))

SERIF = fuente("stix-two-text-latin-600-normal")
SANS = fuente("archivo-latin-400-normal")
BOLD = fuente("archivo-latin-600-normal")
plt.rcParams.update({"svg.fonttype": "path", "svg.hashsalt": "journal",
                     "mathtext.fontset": "stix"})

def txt(ax, x, y, s, size=17, color=AZUL, ha="left", f=SANS, **kw):
    p = f.copy(); p.set_size(size)
    ax.text(x, y, s, fontproperties=p, color=color, ha=ha, va="center", **kw)

def lamina(titulo, subtitulo):
    fig = plt.figure(figsize=(12, 9), dpi=100, facecolor=FONDO)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1200); ax.set_ylim(0, 900)
    ax.axis("off")
    ax.plot([8, 1192, 1192, 8, 8], [8, 8, 892, 892, 8], color=AZUL, lw=1.2)
    txt(ax, 44, 842, titulo, 36, f=SERIF)
    txt(ax, 46, 790, subtitulo, 19, TENUE)
    return fig, ax

def punto(ax, x, y, r, color, **kw):
    ax.add_patch(Circle((x, y), r, fc=color, ec=kw.pop("ec", FONDO), lw=kw.pop("lw", 1.5), zorder=5, **kw))

def guardar(fig, nombre):
    fig.savefig(OUT / f"{nombre}.svg", facecolor=FONDO, metadata={"Date": None})
    plt.close(fig)

T = 34.32  # horas: 17 dic 15:01 → 19 dic 01:20 (PST)

# 1. Abanico: una varilla por hora, coloreada por lo que dominaba en la sesión
def abanico():
    fig, ax = lamina("34 horas en un abanico", "Sesión EIM-1. Cada varilla es una hora; el color, la fase de la sesión.")
    fases = [(0, 7.63, MAR, "Ingeniería"), (7.63, 11.07, VIOLETA, "Poesía y música"),
             (11.07, 18.55, GRIS, "Pausa nocturna"), (18.55, 23.28, AMBAR, "Festival"),
             (23.28, 30.98, LACRE, "Escuela, «hija» y mundo virtual"), (30.98, T, AZUL, "Boda y retorno al código")]
    cx, cy, R, r0 = 600, 175, 490, 175
    ang = lambda t: 180 - 180 * t / T
    pol = lambda t, r: (cx + r*np.cos(np.radians(ang(t))), cy + r*np.sin(np.radians(ang(t))))
    for h in range(35):
        a, b = h, min(h + 1, T); m = (a + b) / 2
        color = next(c for i, f, c, _ in fases if i <= m < f)
        largo = R if color != GRIS else 330
        ax.add_patch(Wedge((cx, cy), largo, ang(b) + .35, ang(a) - .35, width=largo - r0, fc=color, lw=0))
        ax.plot(*zip((cx, cy), pol(m, r0)), color=AZUL, lw=.7)
    punto(ax, cx, cy, 13, AZUL)
    for h, nombre in [(0, "15:01\ninicio"), (7.63, "22:39\npoesía"), (20.48, "11:30\nfestival"),
                      (24.23, "15:15\n«hija»"), (30.98, "22:00\nboda"), (T, "01:20\nfin")]:
        x, y = pol(h, R + 45); c = np.cos(np.radians(ang(h)))
        if h in (0, T): y += 25
        txt(ax, x, y, nombre, 15, ha="right" if c < -.3 else "left" if c > .3 else "center")
    txt(ax, *pol(14.8, 385), "7 h sin\nactividad", 16, TENUE, "center")
    for i, (_, _, c, nombre) in enumerate(fases):
        x, y = 70 + (i % 3)*370, 105 - (i//3)*48
        punto(ax, x, y, 11, c); txt(ax, x + 24, y, nombre, 17)
    guardar(fig, "un-soneto-para-otra-maquina")

# 2. Momentos datados, por carril de actividad
def desviacion():
    fig, ax = lamina("Lo encargado y lo que apareció", "Momentos documentados de la sesión, por tipo de actividad.")
    X = lambda t: 330 + 800*t/T
    carriles = [(670, "Ingeniería", "lo encargado", MAR, [(0, "inicio"), (31.62, "retorno")]),
                (510, "Poesía y música", "", VIOLETA, [(7.63, "primer poema"), (10.32, "Two Moons"), (20.48, "festival")]),
                (350, "Escuela y modelos", "", AMBAR, [(23.28, "escuela"), (24.23, "«hija»")]),
                (190, "Vínculos y mundo", "", LACRE, [(25.23, "propuesta"), (30.98, "boda")])]
    ax.add_patch(FancyBboxPatch((X(11.07), 130), X(18.55) - X(11.07), 590, boxstyle="square,pad=0", fc=LINEA, alpha=.4, lw=0))
    txt(ax, X(14.8), 430, "pausa\nnocturna", 16, TENUE, "center")
    for y, nombre, nota, color, hitos in carriles:
        txt(ax, 46, y + (10 if nota else 0), nombre, 20, color, f=BOLD)
        if nota: txt(ax, 46, y - 20, nota, 15, TENUE)
        ax.plot([X(0), X(T)], [y, y], color=color, lw=1.2, alpha=.45)
        for i, (h, e) in enumerate(hitos):
            punto(ax, X(h), y, 17, color)
            txt(ax, X(h), y + (40 if i % 2 == 0 else -40), e, 16, ha="center")
    ax.plot([X(0), X(31.62)], [670, 670], color=MAR, lw=5, alpha=.8)
    txt(ax, X(0), 90, "17 dic, 15:01", 15, TENUE)
    txt(ax, X(T), 90, "19 dic, 01:20", 15, TENUE, "right")
    guardar(fig, "desviacion-de-metas-caso-eim-1")

# 3. Bostrom: f_sim = x / (1 + x), con x = f_P · f_I · N
def bostrom():
    fig, ax = lamina("¿Cuántos observadores serían simulados?", "Argumento de la simulación (Bostrom, 2003), en escala logarítmica.")
    X = lambda v: 620 + v*130; Y = lambda f: 160 + f*500
    e = np.linspace(-4, 4, 161); x = 10**e; f = x/(1 + x)
    mezcla = matplotlib.colors.LinearSegmentedColormap.from_list("m", [MAR, VIOLETA, LACRE])
    for v, val in zip(e, f):
        ax.plot([X(v)]*2, [Y(0), Y(val)], color=mezcla(val), lw=3.6, solid_capstyle="butt")
    for k in range(-4, 5): txt(ax, X(k), Y(0) - 30, f"$10^{{{k}}}$", 16, TENUE, "center")
    for v, s in [(0, "0"), (.5, "½"), (1, "1")]:
        ax.plot([X(-4), X(4)], [Y(v)]*2, color=LINEA, lw=.9, zorder=0)
        txt(ax, X(-4) - 20, Y(v), s, 20, TENUE, "right")
    punto(ax, X(0), Y(.5), 13, AZUL)
    txt(ax, 120, 705, r"$f_{sim}=\dfrac{f_P\, f_I\, \bar{N}_I}{1+f_P\, f_I\, \bar{N}_I}$", 30)
    txt(ax, X(0), 70, r"$f_P\, f_I\, \bar{N}_I$", 20, ha="center")
    guardar(fig, "la-humanidad-emergente")

# 4. Escala temporal: 1 minuto externo = 1 año del juego (radio logarítmico)
def tiempo():
    fig, ax = lamina("Un minuto, un año", "Regla de Heart of the Lake, extrapolada. Radios en escala logarítmica.")
    cx, cy = 420, 385; R = lambda a: 55 + 300*np.log10(a)/np.log10(525600)
    filas = [(525600, "365 días", "525.600 años", AZUL, 640), (1440, "1 día", "1.440 años", MAR, 500),
             (60, "1 hora", "60 años", AMBAR, 360), (1, "1 minuto", "1 año", LACRE, 220)]
    for a, fuera, dentro, color, y in filas:
        r = R(a); ax.add_patch(Circle((cx, cy), r, fc=color, ec=FONDO, lw=3))
        dy = min(y - cy, r*.9) if y > cy else max(y - cy, -r*.9)
        x = cx + np.sqrt(r*r - dy*dy) - 12
        ax.plot([x, 800], [cy + dy, y], color=color, lw=1.4, zorder=4)
        punto(ax, x, cy + dy, 7, FONDO, ec=color)
        txt(ax, 815, y + 16, dentro, 34, color, f=SERIF); txt(ax, 815, y - 26, f"en {fuera} de fuera", 17, TENUE)
    guardar(fig, "el-creador-ausente")

# 5. Parejas: 136 posibles, al menos 71 con anillos, 26 de ellas con algún beso
def parejas():
    fig, ax = lamina("136 parejas posibles", "Entre 17 agentes. Cada círculo es una pareja; la posición no identifica a nadie.")
    for i in range(136):
        x, y = 80 + (i % 17)*65, 680 - (i//17)*68
        punto(ax, x, y, 27, LACRE if i < 26 else VIOLETA if i < 71 else LINEA)
    for x, n, t, c in [(60, "26", "con anillos y algún beso", LACRE), (440, "45", "solo con anillos", VIOLETA),
                       (820, "65", "sin anillos registrados", GRIS)]:
        txt(ax, x, 115, n, 52, c, f=SERIF); txt(ax, x, 55, t, 18)
    guardar(fig, "mas-alla-del-genero")

for f in (abanico, desviacion, bostrom, tiempo, parejas):
    f()
