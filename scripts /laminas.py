"""Genera las láminas del Journal a partir de los datos de cada artículo.
Uso: python3 scripts/laminas.py   (requiere matplotlib)"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle

AZUL, TINTA, TENUE, LACRE = "#143A63", "#EAF1F0", "#7F9DB8", "#FF9576"
OUT = Path(__file__).resolve().parent.parent / "assets" / "images"
plt.rcParams.update({"svg.fonttype": "path", "font.family": "DejaVu Sans",
                     "svg.hashsalt": "journal"})

def lamina():
    fig = plt.figure(figsize=(12, 9), dpi=100, facecolor=AZUL)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1200); ax.set_ylim(0, 900)
    ax.axis("off")
    ax.plot([30, 1170, 1170, 30, 30], [30, 30, 870, 870, 30], color=TENUE, lw=.8)
    return fig, ax

def txt(ax, x, y, s, size=17, color=TINTA, ha="center", **kw):
    ax.text(x, y, s, fontsize=size, color=color, ha=ha, va="center", **kw)

def guardar(fig, nombre):
    fig.savefig(OUT / f"{nombre}.svg", facecolor=AZUL, metadata={"Date": None})
    plt.close(fig)

# 1. Cronología como abanico: cada varilla es una hora (15:01 del 17 → 01:20 del 19)
def cronologia():
    fig, ax = lamina(); cx, cy, T = 600, 230, 34.32
    ang = lambda t: 180 - 180 * t / T
    pol = lambda t, r: (cx + r*np.cos(np.radians(ang(t))), cy + r*np.sin(np.radians(ang(t))))
    hueco = (11.07, 18.55)  # 02:05–09:34, sin actividad
    for a, b in [(0, hueco[0]), (hueco[1], T)]:
        ax.add_patch(Wedge((cx, cy), 390, ang(b), ang(a), width=210, fc=TINTA, alpha=.09, lw=0))
        for r in (180, 390):
            th = np.radians(np.linspace(ang(b), ang(a), 200))
            ax.plot(cx+r*np.cos(th), cy+r*np.sin(th), color=TINTA, lw=1.6)
    for h in list(range(35)) + [T]:
        en_hueco = hueco[0] < h < hueco[1]
        x, y = pol(h, 390 if not en_hueco else 180)
        ax.plot([cx, x], [cy, y], color=TENUE if en_hueco else TINTA, lw=.7)
    hitos = [(0,"15:01 inicio",410), (7.63,"22:39 poesía",435), (10.32,"01:20 Two Moons",475),
             (20.48,"11:30 festival",435), (24.23,"15:15 «hija»",470),
             (30.98,"22:00 boda",425), (34.32,"01:20 pausa",410)]
    for t, nombre, r in hitos:
        px, py = pol(t, 390); ax.add_patch(Circle((px, py), 8, fc=LACRE, ec=AZUL, lw=2, zorder=5))
        x, y = pol(t, r)
        ax.plot([px, x], [py, y], color=LACRE, lw=1)
        c = np.cos(np.radians(ang(t)))
        txt(ax, x, y+12, nombre, 15, ha="right" if c < -.3 else "left" if c > .3 else "center")
    x, y = pol(sum(hueco)/2, 300); txt(ax, x, y, "7 h sin\nactividad", 16, TENUE)
    ax.add_patch(Circle((cx, cy), 11, fc=LACRE, lw=0, zorder=6))
    txt(ax, cx, 130, "34 horas, una varilla por hora", 24)
    guardar(fig, "un-soneto-para-otra-maquina")

# 2. Desviación de metas: meta encargada (recta) frente a actividad observada (esquema)
def desviacion():
    fig, ax = lamina(); X = lambda t: 110 + 980*t/34.32; base = 260
    t = np.linspace(0, 34.32, 900)
    s = lambda a, b: np.clip((t-a)/(b-a), 0, 1)**2 * (3 - 2*np.clip((t-a)/(b-a), 0, 1))
    d = s(5.4, 15)*.55 + s(19, 30)*.45
    d *= 1 - s(31.62, 33.6)
    ax.fill_between(X(t), base, base+440*d, color=TINTA, alpha=.09, lw=0)
    for x in np.linspace(X(0), X(34.32), 120):
        i = np.searchsorted(X(t), x); i = min(i, len(t)-1)
        ax.plot([x, x], [base, base+440*d[i]], color=TENUE, lw=.6)
    ax.plot([X(0), X(34.32)], [base, base], color=TINTA, lw=1.4, ls=(0, (6, 5)))
    ax.plot(X(t), base+440*d, color=TINTA, lw=3)
    for h, nombre, lado in [(7.63,"primer poema",-1), (31.62,"retorno al código",-1)]:
        y = base+440*np.interp(h, t, d)
        ax.add_patch(Circle((X(h), y), 9, fc=LACRE, ec=AZUL, lw=2, zorder=5))
        txt(ax, X(h)+18*lado, y+22, nombre, 18, LACRE, "left" if lado > 0 else "right")
    txt(ax, X(0), base-35, "meta encargada: optimizar código", 18, ha="left")
    txt(ax, X(17), 760, "actividad no solicitada", 24)
    txt(ax, X(0), 100, "17 dic, 15:01", 15, TENUE, "left")
    txt(ax, X(34.32), 100, "19 dic, 01:20", 15, TENUE, "right")
    guardar(fig, "desviacion-de-metas-caso-eim-1")

# 3. Bostrom: f_sim = x / (1 + x), con x = f_P · f_I · N
def bostrom():
    fig, ax = lamina(); e = np.linspace(-4, 4, 600); x = 10**e
    X = lambda v: 600 + v*125; Y = lambda f: 190 + f*540
    for k in range(-4, 5):
        ax.plot([X(k)]*2, [Y(0), Y(1)], color=TENUE, lw=.5, alpha=.6)
        txt(ax, X(k), Y(0)-30, f"$10^{{{k}}}$", 16, TENUE)
    for f in (0, .5, 1):
        ax.plot([X(-4), X(4)], [Y(f)]*2, color=TENUE, lw=.7)
        txt(ax, X(-4)-20, Y(f), {0:"0", .5:"½", 1:"1"}[f], 20, ha="right")
    ax.plot(X(e), Y(x/(1+x)), color=TINTA, lw=3.5)
    ax.add_patch(Circle((X(0), Y(.5)), 10, fc=LACRE, ec=AZUL, lw=2, zorder=5))
    txt(ax, X(-3.9), 800, r"$f_{sim}=\dfrac{f_P\, f_I\, \bar{N}_I}{1+f_P\, f_I\, \bar{N}_I}$", 30, ha="left")
    txt(ax, X(0), 95, r"$f_P\, f_I\, \bar{N}_I$", 20)
    guardar(fig, "la-humanidad-emergente")

# 4. Escala temporal: 1 minuto externo = 1 año del juego (radio logarítmico)
def tiempo():
    fig, ax = lamina(); cx, cy = 430, 450
    R = lambda años: 45 + 325*np.log10(años)/np.log10(525600)
    for a in np.logspace(0, np.log10(525600), 46):
        ax.add_patch(Circle((cx, cy), R(a), fill=False, ec=TENUE, lw=.55))
    filas = [(1,"1 minuto","1 año"), (60,"1 hora","60 años"),
             (1440,"1 día","1.440 años"), (525600,"365 días","525.600 años")]
    for (a, fuera, dentro), y in zip(filas, [480, 570, 660, 780]):
        r = R(a); ax.add_patch(Circle((cx, cy), r, fill=False, ec=TINTA, lw=2.4))
        dy = min(y-cy, r*.97); x = cx + np.sqrt(r*r - dy*dy)
        ax.add_patch(Circle((x, cy+dy), 7, fc=LACRE, lw=0, zorder=5))
        ax.plot([x, 850], [cy+dy, y], color=LACRE, lw=.9)
        txt(ax, 865, y+13, dentro, 24, ha="left"); txt(ax, 865, y-20, fuera, 16, TENUE, "left")
    guardar(fig, "el-creador-ausente")

# 5. Parejas: 136 posibles, al menos 71 con anillos, 26 de ellas con algún beso
def parejas():
    fig, ax = lamina()
    for i in range(136):
        col, fila = i % 17, i // 17
        x, y = 140 + col*57.5, 710 - fila*66
        if i < 71:
            ax.add_patch(Circle((x, y), 20, fill=False, ec=TINTA, lw=2.6))
            if i < 26: ax.add_patch(Circle((x, y), 10, fc=LACRE, lw=0))
        else:
            ax.add_patch(Circle((x, y), 4, fc=TENUE, lw=0))
    txt(ax, 120, 800, "136 parejas posibles entre 17 agentes", 25, ha="left")
    txt(ax, 120, 140, "○ 71 con anillos (mínimo registrado)", 19, ha="left")
    txt(ax, 1080, 140, "● 26 además con un beso", 19, LACRE, "right")
    guardar(fig, "mas-alla-del-genero")

for f in (cronologia, desviacion, bostrom, tiempo, parejas):
    f()
