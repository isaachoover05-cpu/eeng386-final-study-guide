"""Re-derive every course-provided answer the study guide cites (HW6-HW9 solutions,
lecture Examples/Exercises, iClickers). Any disagreement is printed as BAD and listed
in questions_for_me.md.

Run:  python verify/course_answers.py
"""
import cmath
import math

import sympy as sp

from emlib import (C0, EPS0, MU0, chk, dmax_dmin, gamma_load, summary, swr,
                   z_from_gamma, zin, V0plus, polar)

# ------------------------------------------------------------------ Ch5
print("--- HW6 5.3 (springs) ---")
k = 0.020 * 9.8 / (2 * 0.002)
Fm = 2 * k * 0.005
B = Fm / ((12 / 4) * 0.10)
chk("5.3 k", k, 49.0); chk("5.3 B", B, 1.63)

print("--- HW6 5.4 (hinged loop) ---")
m = 20 * 0.5 * (0.2 * 0.4)
n = sp.Matrix([-math.cos(math.radians(30)), math.sin(math.radians(30)), 0])
T = (m * n).cross(sp.Matrix([0, 2.4, 0]))
chk("5.4 Tz", float(T[2]), -1.66)

print("--- HW6 5.6 ---")
T = sp.Matrix([6, 0, 0]).cross(sp.Matrix([0.02, 0.04, 0]))
chk("5.6 Tz", float(T[2]), 0.24)

print("--- HW6 5.15 ---")
Hx = 20 / (2 * math.pi * 0.10)
Hz = 10 * 0.03**2 / (2 * (0.03**2 + 0.04**2) ** 1.5)
chk("5.15 Hx", Hx, 31.83); chk("5.15 Hz", Hz, 36.0); chk("5.15 |H|", math.hypot(Hx, Hz), 48.1)

print("--- HW6 5.16 ---")
F = 2e-7 * 20 * 30 * 0.5 * (1 / 0.1 - 1 / 0.3)
chk("5.16 F", F, 4e-4)

print("--- HW6 5.22 / HW7 5.28 (symbolic Ampere) ---")
r, rp, J0, a = sp.symbols("r rp J0 a", positive=True)
Ienc = sp.integrate(J0 / rp * 2 * sp.pi * rp, (rp, 0, r))
chk("5.22 H inside = J0", float((Ienc / (2 * sp.pi * r)).subs({J0: 1, r: 0.3})), 1.0)
x, y, z, mu0s = sp.symbols("x y z mu0")


def curl(F):
    Fx, Fy, Fz = F
    return sp.Matrix([sp.diff(Fz, y) - sp.diff(Fy, z),
                      sp.diff(Fx, z) - sp.diff(Fz, x),
                      sp.diff(Fy, x) - sp.diff(Fx, y)])


A528 = [0, 0, -mu0s * J0 / 4 * (x**2 + y**2)]
B528 = curl(A528)
print("  5.28 B =", list(B528))
lap = sum(sp.diff(A528[2], v, 2) for v in (x, y, z))
chk("5.28 Laplacian Az = -mu0 J0", float(lap.subs({mu0s: 1, J0: 1})), -1.0)

print("--- HW7 5.27 ---")
A527 = [5 * sp.cos(sp.pi * y), 0, 2 + sp.sin(sp.pi * x)]
B527 = curl(A527)
print("  5.27 B =", list(B527))
flux = sp.integrate(sp.integrate(B527[2], (x, -0.125, 0.125)), (y, -0.125, 0.125))
chk("5.27 flux=0 (abs)", abs(float(flux)) + 1, 1.0)

print("--- iClickers on vector-potential gauge ---")
Cs, Cp = sp.symbols("C Cp")
Bgiven = sp.Matrix([2 * Cs * x * y, -Cs * y**2, 0])
base = [0, 0, Cs * x * y**2]
print("  curl(base) == B ?", sp.simplify(curl(base) - Bgiven) == sp.zeros(3, 1))
opts_1027 = {
    "A": [Cp * z**2, -Cp, -Cp * y**2],
    "B": [Cp * x**2, Cp * y**2, 0],
    "C": [0, 0, Cs * x**3 / 3],
    "D": [0, 0, -Cs * x**3 / 3],
}
for k_, add in opts_1027.items():
    c = sp.simplify(curl(add))
    print(f"  10/27 option {k_}: curl(added term) = {list(c)} -> {'VALID' if c == sp.zeros(3, 1) else 'not valid'}")
opts_1022 = {"A": [Cp * x, -Cp, -Cp * z], "B": [Cp * x**2, Cp * y**2, 0]}
for k_, add in opts_1022.items():
    c = sp.simplify(curl(add))
    print(f"  10/22 option {k_}: curl(added term) = {list(c)} -> {'VALID' if c == sp.zeros(3, 1) else 'not valid'}")

print("--- HW7 5.37 symbolic flux ---")
d_, a_, I_, mu_, l_, xx = sp.symbols("d a I mu l xx", positive=True)
Phi = sp.integrate(mu_ * I_ / (2 * sp.pi * xx) + mu_ * I_ / (2 * sp.pi * (d_ - xx)), (xx, a_, d_ - a_))
Lp = sp.simplify(Phi / I_)
print("  L' =", Lp)
chk("5.37 numeric d=1cm a=1mm", float(Lp.subs({mu_: 4e-7 * sp.pi, d_: 0.01, a_: 0.001})),
    4e-7 * math.log(9))

print("--- HW7 5.39 ---")
Wm_coef = MU0 * 3 / (4 * math.pi) * math.log(2)
chk("5.39 Wm/I^2", Wm_coef, 2.08e-7)
chk("5.39 L", MU0 * 3 / (2 * math.pi) * math.log(2), 4.16e-7)

print("--- Lecture Exercises 5-5, 5-7, 5-8, 5-11 ---")
chk("Ex5-5 I = T/(N A B)", 4e-2 / (100 * 0.25 * 0.2), 8e-3)
chk("Ex5-7a a = I/(2H)", 4 / (2 * 20), 0.10)
chk("Ex5-7b a = NI/(2H)", 10 * 4 / (2 * 20), 1.0)
side = 0.4; rr = side / 2
Hseg = 5 * side / (2 * math.pi * rr * math.sqrt(4 * rr**2 + side**2))
chk("Ex5-8 |H| center square", 4 * Hseg, 11.25)
chk("Ex5-11 I = 2 pi a B/mu0", 2 * math.pi * 0.05e-3 * 0.12 / MU0, 30.0)

# ------------------------------------------------------------------ Ch6
print("--- Example 6-1 ---")
N, a6, B0, w = 10, 0.1, 0.2, 1e3
chk("Ex6-1 Vemf amplitude", N * 3 * math.pi * a6**2 * B0 * w, 188.5)
chk("Ex6-1 I amplitude (R=1k)", N * 3 * math.pi * a6**2 * B0 * w / 1e3, 0.1885)

print("--- HW8 6.6 ---")
coef = MU0 * 0.1 / (2 * math.pi) * math.log(3)
chk("6.6 flux coef", coef, 2.197e-8)
chk("6.6 Vemf amp", coef * 5 * 2 * math.pi * 1e4, 6.90e-3)
chk("6.6 I amp", coef * 5 * 2 * math.pi * 1e4 / 5, 1.38e-3)

# ------------------------------------------------------------------ Ch1
print("--- HW8 1.4 ---")
chk("1.4 f", 4 * math.pi / (2 * math.pi), 2.0); chk("1.4 lam", 2 * math.pi / (10 * math.pi), 0.2)
chk("1.4 up", (4 * math.pi) / (10 * math.pi), 0.4)

print("--- HW8 1.17 ---")
z1, z2 = 3 - 2j, -4 + 3j
for lbl, val, (mag, ang) in [("z1", z1, (3.61, -33.69)), ("z2", z2, (5, 143.13)),
                             ("z1z2", z1 * z2, (18.03, 109.44)), ("z1/z2", z1 / z2, (0.72, -176.82)),
                             ("z1^3", z1**3, (46.87, -101.07))]:
    m_, a_d = polar(val)
    chk(f"1.17 |{lbl}|", m_, mag); chk(f"1.17 ang {lbl}", a_d, ang)

print("--- HW8 1.27 / 1.28 (phasor <-> time) ---")
tt = [0.0, 0.3, 1.1, 2.0]
def tcheck(label, f_time, phasor, w=1.0):
    ok = all(abs(f_time(t) - (phasor * cmath.exp(1j * w * t)).real) < 1e-3 for t in tt)
    chk(label, 1.0 if ok else 0.0, 1.0)
tcheck("1.27a", lambda t: 5 * math.cos(t - 2 * math.pi / 3), -5 * cmath.exp(1j * math.pi / 3))
tcheck("1.27b", lambda t: 6 * math.cos(t + math.pi / 4), 1j * 6 * cmath.exp(-1j * math.pi / 4))
tcheck("1.27c", lambda t: 10 * math.cos(t + math.radians(53.13010235)), 6 + 8j)
tcheck("1.27d", lambda t: math.hypot(3, 2) * math.cos(t + math.radians(146.3099)), -3 + 2j)
tcheck("1.27e", lambda t: math.cos(t + math.pi / 2), 1j)
tcheck("1.27f", lambda t: 2 * math.cos(t + math.pi / 6), 2 * cmath.exp(1j * math.pi / 6))
tcheck("1.28b", lambda t: 12 * math.sin(t + math.pi / 4), 12 * cmath.exp(-1j * math.pi / 4))
tcheck("1.28d", lambda t: -2 * math.cos(t + 3 * math.pi / 4), 2 * cmath.exp(-1j * math.pi / 4))
tcheck("1.28e", lambda t: 4 * math.sin(t + math.pi / 3) + 3 * math.cos(t - math.pi / 6),
       7 * cmath.exp(-1j * math.pi / 6))
tcheck("iClicker V=j5", lambda t: 5 * math.cos(t + math.pi / 2), 5j)

print("--- Example 1-4 (RL circuit) ---")
Vs = cmath.rect(15, math.radians(-120)); Zl = 1j * 4e4 * 0.1e-3
I1 = Vs / (3 + Zl); VL = Zl * I1
m_, a_d = polar(I1); chk("Ex1-4 |I|", m_, 3.0); chk("Ex1-4 ang I", a_d, -173.1)
m_, a_d = polar(VL); chk("Ex1-4 |VL|", m_, 12.0); chk("Ex1-4 ang VL", a_d, -83.1)

# ------------------------------------------------------------------ Ch2
print("--- HW9 2.4 / 2.5 ---")
Rs = math.sqrt(math.pi * 1e9 * MU0 / 5.8e7)
chk("2.4 Rs", Rs, 8.25e-3); chk("2.4 R'", 2 * Rs / 0.012, 1.38)
chk("2.4 L'", MU0 * 0.0015 / 0.012, 157e-9); chk("2.4 C'", 2.6 * EPS0 * 0.012 / 0.0015, 184e-12)
w = 2 * math.pi * 1e9
g = cmath.sqrt((1 + 1j * w * 167e-9) * (1j * w * 172e-12))
Z0 = cmath.sqrt((1 + 1j * w * 167e-9) / (1j * w * 172e-12))
chk("2.5 alpha", g.real, 0.016, 0.03); chk("2.5 beta", g.imag, 33.67)
chk("2.5 up", w / g.imag, 1.87e8); chk("2.5 Z0", Z0.real, 31.2)

print("--- Example 2-1, Exercise 2-4, 2-6, 2-7 ---")
w = 2 * math.pi * 700e6
chk("Ex2-1 L'", 20 * 50 / w, 0.227e-6); chk("Ex2-1 C'", 20 / (w * 50), 90.9e-12)
print(f"  NOTE: a true air line would have beta = w/c = {w / C0:.2f} rad/m, not 20 (see questions_for_me.md)")
w = 2 * math.pi * 5e3
Zs, Ys = 0.404e-3 + 1j * w * 2e-6, 1j * w * 5.56e-12
g = cmath.sqrt(Zs * Ys); Z0 = cmath.sqrt(Zs / Ys)
chk("Ex2-4 alpha", g.real, 3.37e-7); chk("Ex2-4 beta", g.imag, 1.05e-4)
chk("Ex2-4 up", w / g.imag, 3.0e8); chk("Ex2-4 Z0 re", Z0.real, 600)
chk("Ex2-4 Z0 im", Z0.imag, -1.9, 0.05)
chk("Ex2-6 eps_r", (C0 / (0.207 * 1e9)) ** 2, 2.1)
up = C0 / 2; Lp_ = 1 / (up**2 * 10e-12)
chk("Ex2-7 up", up, 1.5e8); chk("Ex2-7 L'", Lp_, 4.45e-6); chk("Ex2-7 Z0", math.sqrt(Lp_ / 10e-12), 667.1)

print("--- Example 2-3, Exercises 2-8, 2-9, 2-10 ---")
ZL = 50 - 1j / (2 * math.pi * 100e6 * 10e-12)
G = gamma_load(ZL, 100)
m_, a_d = polar(G)
print(f"  Ex2-3 ZL = {ZL:.2f}, Gamma = {m_:.3f} /_ {a_d:.1f}")
chk("Ex2-3 |G|", m_, 0.76); chk("Ex2-3 ang", a_d, -60.7)
m_, a_d = polar(gamma_load(30 - 200j, 50)); chk("Ex2-8 |G|", m_, 0.93); chk("Ex2-8 ang", a_d, -27.5)
m_, a_d = polar(gamma_load(-30j, 150)); chk("Ex2-9 |G|", m_, 1.0); chk("Ex2-9 ang", a_d, -157.4)
zz = z_from_gamma(0.6 - 0.3j); chk("Ex2-10 re", zz.real, 2.2); chk("Ex2-10 im", zz.imag, -2.4, 0.03)

print("--- (1+j)/(3+j) iClicker, Examples 2-5, 2-6, Exercises 2-12, 2-13 ---")
m_, a_d = polar((1 + 1j) / (3 + 1j)); chk("iClicker mag", m_, 0.447); chk("iClicker ang", a_d, 26.6)
G = gamma_load(100 + 50j, 50); chk("Ex2-5 |G|", abs(G), 0.45, 0.01); chk("Ex2-5 S", swr(G), 2.6, 0.02)
lam = 0.6; th = 2 * (2 * math.pi / lam) * 0.12 - math.pi
ZL = 50 * z_from_gamma(cmath.rect(0.5, th))
chk("Ex2-6 ZL re", ZL.real, 85); chk("Ex2-6 ZL im", ZL.imag, -67)
dmx, dmn = dmax_dmin(cmath.rect(0.5, math.radians(-60)), 0.24)
chk("Ex2-12 dmax", dmx, 0.10); chk("Ex2-12 dmin", dmn, 0.04)
G = gamma_load(280 + 182j, 140); dmx, dmn = dmax_dmin(G, 0.72)
chk("Ex2-13 |G|", abs(G), 0.5); chk("Ex2-13 ang", math.degrees(cmath.phase(G)), 29.0, 0.03)
chk("Ex2-13 S", swr(G), 3.0); chk("Ex2-13 dmax", dmx, 0.029, 0.03); chk("Ex2-13 dmin", dmn, 0.209)

print("--- Example 2-7 ---")
f = 1.05e9; lam = 0.7 * C0 / f; bl = 2 * math.pi / lam * 0.67
G = gamma_load(100 + 50j, 50); Zi = zin(100 + 50j, 50, bl)
V0 = V0plus(cmath.rect(10, math.radians(-60)), 10, Zi, G, bl)
chk("Ex2-7 lam", lam, 0.2); chk("Ex2-7 Zin re", Zi.real, 21.9); chk("Ex2-7 Zin im", Zi.imag, 17.4)
m_, a_d = polar(V0); chk("Ex2-7 |V0+|", m_, 10.2); chk("Ex2-7 ang V0+", a_d, 159.0, 0.01)
chk("Ex2-7 |V0-|", abs(G) * m_, 4.55, 0.02); chk("Ex2-7 |I0+|", m_ / 50, 0.20, 0.03)

print("--- Example 2-9, 2-10 ---")
chk("Ex2-9 Z0", abs(cmath.sqrt(40.42j * -121.24j)), 70.0)
bl = 6 * math.pi + math.atan(math.sqrt(40.42 / 121.24)); chk("Ex2-9 beta", bl / 0.57, 34.0)
chk("Ex2-10 Z02", math.sqrt(50 * 100), 70.7)

print("--- Smith-chart iClickers, Examples 2-11, 2-12 ---")
zin_ = zin(1 + 1j, 1.0, 2 * math.pi / 8); chk("iClicker l/8 re", zin_.real, 2.0); chk("iClicker l/8 im", zin_.imag, -1.0)
chk("iClicker theta_r", math.degrees(cmath.phase(gamma_load(1 + 1j, 1))), 63.4)
G = gamma_load(0.5 + 1j, 1.0); dmx, dmn = dmax_dmin(G)
chk("Ex2-11 |G|", abs(G), 0.62); chk("Ex2-11 th", math.degrees(cmath.phase(G)), 83.0)
chk("Ex2-11 S", swr(G), 4.26); chk("Ex2-11 dmax", dmx, 0.115); chk("Ex2-11 dmin", dmn, 0.365)
zi = zin(0.5 + 1j, 1.0, 2 * math.pi * 3.3)
chk("Ex2-11 zin re", zi.real, 0.28, 0.03); chk("Ex2-11 zin im", zi.imag, -0.40, 0.03)
yi = 1 / zi; chk("Ex2-11 yin re", yi.real, 1.15, 0.03); chk("Ex2-11 yin im", yi.imag, 1.7, 0.03)
ZL = 50 * z_from_gamma(cmath.rect(0.5, 4 * math.pi * 0.125 - math.pi))
chk("Ex2-12 ZL re", ZL.real, 30); chk("Ex2-12 ZL im", ZL.imag, -40)

raise SystemExit(summary())
