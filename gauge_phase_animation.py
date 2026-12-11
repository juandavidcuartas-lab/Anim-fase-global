import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter
from matplotlib.patches import Circle, FancyArrowPatch

BG = "#d9d3b8"; INK = "#3a2a1a"; GOLD = "#a87a12"; RED = "#a8321f"; GREEN = "#3f6b3a"
plt.rcParams["font.family"] = "DejaVu Serif"
plt.rcParams["mathtext.fontset"] = "dejavuserif"

FPS = 24
N = 9
x = np.arange(N) * 1.35
theta0 = 0.35 * np.arange(N)            # campo inicial, suave
d0 = np.diff(theta0)                    # diferencia original entre vecinos

def ease(u):
    u = np.clip(u, 0, 1)
    return u * u * (3 - 2 * u)

T_A, T_B, T_C, T_END = 6.0, 6.0, 6.5, 1.5
T_INTRO = 1.0
TOTAL = T_INTRO + T_A + T_B + T_C + T_END

fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor=BG)
ax = fig.add_axes([0.03, 0.34, 0.94, 0.46], facecolor=BG)   # flechas
axb = fig.add_axes([0.10, 0.07, 0.84, 0.20], facecolor=BG)  # barras
ax.set_xlim(-0.9, x[-1] + 0.9); ax.set_ylim(-1.45, 0.95); ax.axis("off"); ax.set_aspect("equal")

title = fig.text(0.5, 0.94, "", ha="center", va="center", fontsize=25, color=INK, weight="bold")
sub = fig.text(0.5, 0.875, "", ha="center", va="center", fontsize=17, color=INK)

circles = [Circle((xi, 0), 0.5, fill=False, ec=INK, lw=1.6, alpha=0.55) for xi in x]
for c in circles: ax.add_patch(c)
arrows = []
for xi in x:
    a = FancyArrowPatch((xi, 0), (xi + 0.45, 0), arrowstyle="-|>", mutation_scale=22, color=INK, lw=3)
    ax.add_patch(a); arrows.append(a)
links = [ax.plot([], [], color=GOLD, lw=7, solid_capstyle="round")[0] for _ in range(N - 1)]
link_lbl = ax.text(x[-1] / 2, -1.28, "", ha="center", va="center", fontsize=16, color=GOLD)

bars = axb.bar(np.arange(N - 1), d0, color=GREEN, width=0.55)
axb.axhline(0, color=INK, lw=0.8)
for sp in ("top", "right"): axb.spines[sp].set_visible(False)
for sp in ("left", "bottom"): axb.spines[sp].set_color(INK)
axb.set_ylim(-1.9, 2.6); axb.set_xlim(-0.6, N - 1 - 0.4)
axb.set_xticks([]); axb.set_yticks([])
axb.set_ylabel("diferencia\nentre vecinos", color=INK, fontsize=13)
ref = axb.plot(np.arange(N - 1), d0, "o", color=INK, ms=4, alpha=0.5)[0]
status = axb.text(N - 1 - 0.55, 2.2, "", ha="right", va="center", fontsize=17, weight="bold")

def state(t):
    """devuelve (theta, A, modo, texto_titulo, texto_sub, estatus, color_estatus)"""
    t -= T_INTRO
    if t < 0:
        return theta0, np.zeros(N - 1), "intro", r"La fase del campo en cada punto", "cada flecha es la fase de $\\psi$ en ese lugar", "", GREEN
    if t < T_A:
        alpha = 2 * np.pi * ease(t / T_A)
        th = theta0 + alpha
        return th, np.zeros(N - 1), "A", r"Simetría global: $\psi \to e^{i\alpha}\psi$", "el mismo $\\alpha$ en todos los puntos", "se conserva", GREEN
    t -= T_A
    s_lo = 1.7 * np.sin(0.85 * np.arange(N) + 0.4)
    if t < T_B:
        s = ease(t / (T_B * 0.7))
        th = theta0 + s * s_lo
        return th, np.zeros(N - 1), "B", r"Simetría local: $\psi \to e^{i\alpha(x)}\psi$", "$\\alpha$ distinto en cada punto", "¡cambia! (aparece $\\partial_\\mu\\alpha$)", RED
    t -= T_B
    if t < T_C:
        s = ease(t / (T_C * 0.55))
        th = theta0 + s * s_lo
        A = -(np.diff(s * s_lo))
        return th, A, "C", r"Se introduce $A_\mu$:  $D_\mu=\partial_\mu+iqA_\mu$", "el campo compensa la diferencia entre vecinos", "se conserva de nuevo", GREEN
    th = theta0 + s_lo
    return th, -(np.diff(s_lo)), "end", r"La simetría local exige un campo: el fotón", "", "se conserva de nuevo", GREEN

def draw(frame):
    t = frame / FPS
    th, A, mode, ttl, sb, st, stc = state(t)
    title.set_text(ttl); sub.set_text(sb)
    for a, xi, ang in zip(arrows, x, th):
        a.set_positions((xi, 0), (xi + 0.45 * np.cos(ang), 0.45 * np.sin(ang)))
        a.set_color(INK)
    d = np.diff(th)
    cov = d + A                      # D = d + A
    for b, h in zip(bars, cov):
        b.set_height(h)
        b.set_color(stc if mode in ("A", "B", "C", "end") else GREEN)
    status.set_text(st); status.set_color(stc)
    for k, ln in enumerate(links):
        if mode in ("C", "end") and abs(A[k]) > 1e-3:
            xm = (x[k] + x[k + 1]) / 2
            ln.set_data([xm - 0.55 * A[k] / 1.6, xm + 0.55 * A[k] / 1.6], [-0.85, -0.85])
        else:
            ln.set_data([], [])
    link_lbl.set_text(r"$A_\mu$ (dorado): lo que hace falta sumar para comparar bien" if mode in ("C", "end") else "")
    return []

n_frames = int(TOTAL * FPS)
anim = FuncAnimation(fig, draw, frames=n_frames, blit=False)
anim.save("fase_global_vs_local.mp4", writer=FFMpegWriter(fps=FPS, bitrate=4000, extra_args=["-pix_fmt", "yuv420p"]))
for name, tt in (("f_A", 4.0), ("f_B", 10.5), ("f_C", 17.0)):
    draw(int(tt * FPS)); fig.savefig(f"{name}.png", facecolor=BG)
print("ok", TOTAL)
