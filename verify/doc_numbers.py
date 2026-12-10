"""Checks every number quoted in 05_cheat_summary.md, 08_study_plan.md and the app's visualization readouts."""
import cmath, math
from emlib import chk, summary

d = math.degrees
# calculator check (08 plan, Sun + Sat)
z = (1 + 1j) / (3 + 1j)
chk("(1+j)/(3+j) real", z.real, 0.4); chk("(1+j)/(3+j) imag", z.imag, 0.2)
chk("(1+j)/(3+j) |.|", abs(z), 0.447, 0.002); chk("(1+j)/(3+j) angle", d(cmath.phase(z)), 26.6, 0.002)

# Example 6-1 (05 cheat summary, Faraday viz readout)
N, a, B0, w = 10, 0.10, 0.2, 1e3
chk("Ex 6-1 |V|", N * 3 * math.pi * a**2 * B0 * w, 188.5, 0.001)


def rot(zl, l):            # move l (in λ) toward the generator on a normalized line
    t = math.tan(2 * math.pi * l)
    return (zl + 1j * t) / (1 + 1j * zl * t)


# Smith iClicker (05, 2-10 item 7): 1+j1, λ/8 WTG → 2 − j1 ; WTL → 0.4 + j0.2 ; λ/4 → y = 0.5 − j0.5
zin = rot(1 + 1j, 0.125); chk("λ/8 WTG re", zin.real, 2.0); chk("λ/8 WTG im", zin.imag, -1.0)
zwl = rot(1 + 1j, -0.125); chk("λ/8 WTL re", zwl.real, 0.4); chk("λ/8 WTL im", zwl.imag, 0.2)
y = rot(1 + 1j, 0.25); chk("λ/4 → y re", y.real, 0.5); chk("λ/4 → y im", y.imag, -0.5)

# Smith presets used in the app tests: Example 2-11 and HW11 2.53
G = (0.5 + 1j - 1) / (0.5 + 1j + 1)
chk("Ex 2-11 |Γ|", abs(G), 0.620, 0.002); chk("Ex 2-11 θr", d(cmath.phase(G)), 82.9, 0.002)
chk("Ex 2-11 S (course chart reading 4.26)", (1 + abs(G)) / (1 - abs(G)), 4.27, 0.003)
wtg = ((180 - d(cmath.phase(G))) / 720) % 0.5
chk("Ex 2-11 WTG", wtg, 0.135, 0.01); chk("Ex 2-11 dmax", (0.25 - wtg) % 0.5, 0.115, 0.01); chk("Ex 2-11 dmin", (0.5 - wtg) % 0.5, 0.365, 0.01)
zi = rot(0.5 + 1j, 3.3); chk("Ex 2-11 z_in re", zi.real, 0.28, 0.03); chk("Ex 2-11 z_in im", zi.imag, -0.40, 0.03)
Zi = 50 * rot((50 + 25j) / 50, 0.35); chk("HW11 2.53 Zin re", Zi.real, 30.5, 0.01); chk("HW11 2.53 Zin im", Zi.imag, -1.09, 0.02)
G2 = 25j / (100 + 25j); chk("HW11 2.53 dmax", (d(cmath.phase(G2)) % 360) / 720, 0.1055, 0.002)

# standing-wave viz preset "Example 2-5": 100 + j50 on 50
G3 = (50 + 50j) / (150 + 50j)
chk("Ex 2-5 |Γ|", abs(G3), 0.4472, 0.0005); chk("Ex 2-5 θr", d(cmath.phase(G3)), 26.57, 0.0005)
chk("Ex 2-5 S", (1 + abs(G3)) / (1 - abs(G3)), 2.618, 0.0005)

# wire viz defaults (I = 10 A, a = 5 mm, r = 10 mm)
chk("wire H(r=10mm)", 10 / (2 * math.pi * 0.01), 159.2, 0.001); chk("wire H(a)", 10 / (2 * math.pi * 0.005), 318.3, 0.001)
chk("wire B(r=10mm)", 4e-7 * math.pi * 10 / (2 * math.pi * 0.01), 2e-4)

# loop-centre numeric Biot–Savart vs I/2a (viz uses 48 straight segments per loop)
I, a = 10, 0.05
M = 48
Hn = 0
for k in range(M):
    t1, t2 = 2 * math.pi * k / M, 2 * math.pi * (k + 1) / M
    p1, p2 = (a * math.cos(t1), a * math.sin(t1)), (a * math.cos(t2), a * math.sin(t2))
    dl = (p2[0] - p1[0], p2[1] - p1[1]); R = (-(p1[0] + p2[0]) / 2, -(p1[1] + p2[1]) / 2)
    Hn += I * (dl[0] * R[1] - dl[1] * R[0]) / (4 * math.pi * math.hypot(*R) ** 3)
chk("loop centre 48-seg vs I/2a", Hn, I / (2 * a), 0.01)

raise SystemExit(summary())
