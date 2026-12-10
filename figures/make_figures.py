"""Generate the static figures used in 02_study_guide.md (and the PDF).
Run: python figures/make_figures.py   (writes PNGs next to this file)
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 10, "figure.dpi": 130})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, name), bbox_inches="tight")
    plt.close(fig)


# 1. Field lines around a wire + finite-segment angle geometry
fig, ax = plt.subplots(1, 2, figsize=(8, 3.6))
for rr in (0.5, 1.0, 1.5):
    t = np.linspace(0, 2 * np.pi, 200)
    ax[0].plot(rr * np.cos(t), rr * np.sin(t), "g")
    ax[0].annotate("", xy=(0, rr), xytext=(0.05, rr), arrowprops=dict(arrowstyle="->", color="g"))
ax[0].plot(0, 0, "o", ms=12, mfc="w", mec="k"); ax[0].plot(0, 0, "k.", ms=5)
ax[0].set_title("I out of page (⊙): B circles CCW\nright thumb along I, fingers give φ̂")
ax[0].set_aspect("equal"); ax[0].axis("off")
ax[1].plot([0, 0], [-1.2, 1.5], "orange", lw=6)
ax[1].annotate("I", xy=(0, 1.3), xytext=(-0.25, 1.0), arrowprops=dict(arrowstyle="->"))
P = (1.0, 0.0)
ax[1].plot(*P, "ko"); ax[1].text(1.05, 0.05, "P")
ax[1].plot([0, P[0]], [-1.2, 0], "b"); ax[1].plot([0, P[0]], [1.5, 0], "b")
ax[1].plot([0, P[0]], [0, 0], "k--"); ax[1].text(0.45, 0.05, "r")
ax[1].text(0.05, -0.95, "θ₁"); ax[1].text(0.05, 1.15, "θ₂")
ax[1].set_title("Finite wire: H = φ̂ I(cosθ₁ − cosθ₂)/(4πr)\nθ measured from +I direction")
ax[1].set_xlim(-0.6, 1.5); ax[1].set_aspect("equal"); ax[1].axis("off")
save(fig, "fig_wire.png")

# 2. Ampere: H(r) for solid wire and coax
r = np.linspace(0.001, 4, 400)
a, b, c = 1.0, 2.5, 3.0
Hw = np.where(r < a, r / (2 * np.pi * a**2), 1 / (2 * np.pi * r))
Hc = np.where(r < a, r / (2 * np.pi * a**2),
              np.where(r < b, 1 / (2 * np.pi * r),
                       np.where(r < c, (1 / (2 * np.pi * r)) * (c**2 - r**2) / (c**2 - b**2), 0)))
fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(r, Hw, label="solid wire, radius a (Example 5-4)")
ax.plot(r, Hc, "--", label="coax a<b<c (Exercise 5-10: H = 0 outside)")
for v, l in ((a, "a"), (b, "b"), (c, "c")):
    ax.axvline(v, color="gray", lw=0.5); ax.text(v, -0.02, l, ha="center", va="top")
ax.set_xlabel("r"); ax.set_ylabel("H_φ (I = 1)"); ax.legend(fontsize=8)
save(fig, "fig_ampere.png")

# 3. Traveling wave snapshots
x = np.linspace(0, 2, 400)
fig, ax = plt.subplots(figsize=(6, 2.8))
for t, ls in ((0, "-"), (0.1, "--")):
    ax.plot(x, np.cos(2 * np.pi * 1 * t - 2 * np.pi * x), ls, label=f"t = {t} s")
ax.annotate("", xy=(0.35, 1.1), xytext=(0.0, 1.1), arrowprops=dict(arrowstyle="->"))
ax.text(0.05, 1.18, "cos(ωt − βx) → moves +x")
ax.set_xlabel("x (λ = 1)"); ax.set_ylim(-1.3, 1.45); ax.legend(fontsize=8, loc="lower right")
save(fig, "fig_travel.png")

# 4. Standing wave |V(d)|
d = np.linspace(0, 1, 500)
fig, ax = plt.subplots(figsize=(6.5, 3))
for g, th in ((0.0, 0), (0.5, np.deg2rad(60)), (1.0, np.pi)):
    V = np.sqrt(1 + g**2 + 2 * g * np.cos(4 * np.pi * d - th))
    ax.plot(d, V, label=f"|Γ|={g}, θr={np.rad2deg(th):.0f}°")
ax.invert_xaxis()
ax.set_xlabel("d/λ  (load at right, d = 0; generator to the left)")
ax.set_ylabel("|V(d)| / |V0+|"); ax.legend(fontsize=8)
save(fig, "fig_standing.png")

# 5. Smith chart with Example 2-11 overlay
fig, ax = plt.subplots(figsize=(5.2, 5.2))
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), "k")
for rv in (0, 0.2, 0.5, 1, 2, 5):
    cx, rad = rv / (1 + rv), 1 / (1 + rv)
    ax.plot(cx + rad * np.cos(t), rad * np.sin(t), color="#3b6fb6", lw=0.7)
for xv in (0.2, 0.5, 1, 2, 5):
    for s in (1, -1):
        cy, rad = s / xv, 1 / xv
        px, py = 1 + rad * np.cos(t), cy + rad * np.sin(t)
        m = px**2 + py**2 <= 1.0001
        ax.plot(np.where(m, px, np.nan), np.where(m, py, np.nan), color="#2e8b57", lw=0.7)
ax.axhline(0, color="k", lw=0.6)
zL = 0.5 + 1j; G = (zL - 1) / (zL + 1)
ax.plot(abs(G) * np.cos(t), abs(G) * np.sin(t), "r--", lw=1)
ax.plot(G.real, G.imag, "ro"); ax.text(G.real + 0.04, G.imag + 0.04, "A: zL=0.5+j1")
th = np.angle(G) - 4 * np.pi * 0.3
Gi = abs(G) * np.exp(1j * th)
arc = np.angle(G) - np.linspace(0, 4 * np.pi * 0.3, 100)
ax.plot(0.75 * abs(G) * np.cos(arc), 0.75 * abs(G) * np.sin(arc), "b", lw=1)
ax.plot(Gi.real, Gi.imag, "bo"); ax.text(Gi.real - 0.05, Gi.imag - 0.12, "D: zin=0.28−j0.40")
ax.plot(abs(G), 0, "ko"); ax.text(abs(G), 0.05, "Pmax: S=4.26")
ax.plot(-abs(G), 0, "ks"); ax.text(-abs(G) - 0.25, 0.05, "Pmin")
ax.text(-0.95, 0.95, "WTG = clockwise\n(toward generator)", fontsize=8)
ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Smith chart, Example 2-11 (0.3λ toward generator)")
save(fig, "fig_smith.png")

# 6. Faraday / Lenz
fig, ax = plt.subplots(figsize=(6, 2.8))
tt = np.linspace(0, 2, 400)
ax.plot(tt, np.sin(2 * np.pi * tt), label="B(t) ∝ sin ωt")
ax.plot(tt, -np.cos(2 * np.pi * tt), "--", label="V_emf ∝ −dB/dt = −cos ωt")
for tp, lab in ((0.25, "P (peak B → emf 0)"), (0.5, "R (B = 0 → |emf| max)")):
    ax.axvline(tp, color="gray", lw=0.6); ax.text(tp + 0.01, 1.05, lab, fontsize=7)
ax.set_xlabel("t / T"); ax.legend(fontsize=8, loc="lower left"); ax.set_ylim(-1.3, 1.3)
save(fig, "fig_faraday.png")

# 7. Lumped-element model
fig, ax = plt.subplots(figsize=(6.5, 1.8))
ax.plot([0, 6], [1, 1], "k"); ax.plot([0, 6], [0, 0], "k")
ax.add_patch(plt.Rectangle((0.6, 0.85), 0.8, 0.3, fill=False)); ax.text(0.8, 1.25, "R′Δz")
ax.add_patch(plt.Rectangle((1.8, 0.85), 0.8, 0.3, fill=False, hatch="///")); ax.text(1.9, 1.25, "L′Δz")
ax.plot([3.3, 3.3], [0, 1], "k"); ax.add_patch(plt.Rectangle((3.15, 0.35), 0.3, 0.3, fill=False)); ax.text(3.5, 0.45, "G′Δz")
ax.plot([4.6, 4.6], [0, 0.42], "k"); ax.plot([4.6, 4.6], [0.58, 1], "k")
ax.plot([4.4, 4.8], [0.42, 0.42], "k"); ax.plot([4.4, 4.8], [0.58, 0.58], "k"); ax.text(4.9, 0.45, "C′Δz")
ax.text(-0.1, 0.4, "v(z,t)"); ax.text(5.6, 0.4, "v(z+Δz)")
ax.set_xlim(-0.4, 6.3); ax.set_ylim(-0.2, 1.5); ax.axis("off")
ax.set_title("Lumped-element model of a Δz section (2-2)")
save(fig, "fig_lumped.png")

print("figures written to", HERE)
