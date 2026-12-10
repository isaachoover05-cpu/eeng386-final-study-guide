"""Independent cross-checks of the question bank.
1) Variants that reproduce course problems must give the course's published answers.
2) Closed-form templates are re-checked with a DIFFERENT method (numeric integration,
   numeric Biot-Savart, finite differences, sympy curls, recomputation from the ROUNDED
   numbers shown to the student).
Run: python verify/bank_crosscheck.py
"""
import cmath
import math
import re

import numpy as np
import sympy as sp
from scipy import integrate

import bank_ch2  # noqa: F401  (registers questions)
import bank_ch5  # noqa: F401
import bank_ch6_1_7  # noqa: F401
from bank_lib import QUESTIONS
from emlib import MU0, chk, gamma_load, summary, z_from_gamma, zin

BYGROUP = {}
for q in QUESTIONS:
    BYGROUP.setdefault(q["group"], []).append(q)


def P(group, i):
    q = BYGROUP[group][i]
    return {p["label"]: p["answer"] for p in q["parts"]}


def C(group, i, label, expected, tol=0.01):
    chk(f"{group}[{i}] {label}", P(group, i)[label], expected, tol)


print("== 1. course answers reproduced by bank variants ==")
C("5-1-torque", 1, "|T|", 1.66)                       # HW6 5.4
C("5-2-loopr", 0, "a", 0.10); C("5-2-loopr", 1, "a", 1.0)  # Exercise 5-7
C("5-3-sc", 0, "I_max", 30.0)                          # Exercise 5-11
C("6-1-ex61", 0, "|V|", 188.5); C("6-1-ex61", 0, "|I|", 0.1885)  # Example 6-1
C("6-2-wire", 0, "Φ/I", 2.197e-8); C("6-2-wire", 0, "|V|", 6.90e-3); C("6-2-wire", 0, "|I_ind|", 1.38e-3)  # HW8 6.6
C("6-3-basic", 0, "V_2", 12); C("6-3-basic", 0, "I_1", 0.15); C("6-3-basic", 0, "R_in", 800)  # G3
C("1-4-parse", 0, "f", 2); C("1-4-parse", 0, "λ", 0.2); C("1-4-parse", 0, "u_p", -0.4)  # HW8 1.4
C("1-6-mul", 0, "|z1z2|", 18.03); C("1-6-mul", 0, "∠z1z2", 109.44, 0.002); C("1-6-mul", 0, "|z1/z2|", 0.72)  # HW8 1.17
C("1-6-mul", 0, "∠z1/z2", -176.82, 0.002)
C("1-6-pow", 0, "|z^n|", 46.87); C("1-6-pow", 0, "angle", -101.07, 0.002)
C("1-6-phasor", 0, "|V|", 12); C("1-6-phasor", 0, "angle", -45, 0.001)  # HW8 1.28b
C("1-6-phasor", 1, "|V|", 2); C("1-6-phasor", 1, "angle", -45, 0.001)   # 1.28d
C("1-6-phasor", 2, "|V|", 7); C("1-6-phasor", 2, "angle", -30, 0.001)   # 1.28e
C("1-6-rl", 0, "|I|", 3.0); C("1-6-rl", 0, "∠I", -173.13, 0.002)       # Example 1-4
C("1-6-gam", 0, "magnitude", 0.5358); C("1-6-gam", 0, "angle", 117.52, 0.002)  # G15
C("7-1-lt", 0, "σ/ωε", 898.8); C("7-1-lt", 1, "σ/ωε", 0.0899)          # G6
C("7-1-H", 0, "|H|", 26.5e-3)                                           # G5
C("2-2-pp", 0, "R_s", 8.25e-3); C("2-2-pp", 0, "R'", 1.38); C("2-2-pp", 0, "L'", 157e-9); C("2-2-pp", 0, "C'", 184e-12)  # HW9 2.4
C("2-3-gamma", 0, "α", 0.016, 0.03); C("2-3-gamma", 0, "β", 33.67); C("2-3-gamma", 0, "Re Z0", 31.2)  # HW9 2.5
C("2-3-gamma", 1, "α", 3.37e-7); C("2-3-gamma", 1, "β", 1.05e-4); C("2-3-gamma", 1, "Re Z0", 600)   # Exercise 2-4
chk("2-3-gamma[1] Im Z0 (Ex 2-4: -1.9)", P("2-3-gamma", 1)["Im Z0"], -1.9, 0.05)
C("2-4-coaxdesign", 0, "b", 4.19e-3); C("2-4-coaxdesign", 0, "u_p", 2e8)  # HW10 2.18
C("2-4-er", 0, "ε_r", 2.1)                                               # Exercise 2-6
C("2-4-ex27", 0, "u_p", 1.5e8); C("2-4-ex27", 0, "L'", 4.45e-6); C("2-4-ex27", 0, "Z0", 667)  # Exercise 2-7
C("2-4-LCfromZ", 0, "L'", 0.227e-6); C("2-4-LCfromZ", 0, "C'", 90.9e-12)  # Example 2-1
C("2-6-A", 0, "|Γ|", 0.5358); C("2-6-A", 0, "S", 3.309); C("2-6-A", 0, "d_max/λ", 0.1632); C("2-6-A", 0, "d_min/λ", 0.4132)  # G15
C("2-6-A", 1, "|Γ|", 0.5); C("2-6-A", 1, "S", 3.0); C("2-6-A", 1, "d_max/λ", 2.9 / 72, 0.02); C("2-6-A", 1, "d_min/λ", 20.9 / 72, 0.02)  # Ex 2-13
C("2-6-A", 2, "|Γ|", 0.93); C("2-6-A", 2, "θ_r", -27.5, 0.01)          # Exercise 2-8
C("2-6-A", 5, "|Γ|", 0.634); C("2-6-A", 5, "S", 4.47)                   # HW10 2.20
C("2-6-elem", 0, "|Γ|", 0.76); C("2-6-elem", 0, "θ_r", -60.7, 0.01)     # Example 2-3
C("2-6-elem", 1, "Im Z_L", 628.3)                                        # HW10 2.20
C("2-6-B", 0, "Re Z_L", 85); C("2-6-B", 0, "Im Z_L", -67)               # Example 2-6
C("2-6-res", 0, "R_L (big)", 150); C("2-6-res", 0, "R_L (small)", 16.67)  # HW10 2.24
C("2-6-zl", 0, "Re z_L", 2.2); C("2-6-zl", 0, "Im z_L", -2.4)           # Exercise 2-10
C("2-7-zin", 0, "Re Z_in", 64.8); C("2-7-zin", 0, "Im Z_in", -38.3)     # HW10 2.28
C("2-7-zin", 1, "Re Z_in", 21.9); C("2-7-zin", 1, "Im Z_in", 17.4)      # Example 2-7
C("2-7-zin", 2, "Re Z_in", 52.4); C("2-7-zin", 2, "Im Z_in", 20.8)      # HW10 2.35
C("2-7-chain", 0, "Re Z_in", 21.9); C("2-7-chain", 0, "|V0+|", 10.2); C("2-7-chain", 0, "∠V0+", 159, 0.01)  # Example 2-7
C("2-7-chain", 1, "Re Z_in", 12.53); C("2-7-chain", 1, "Im Z_in", -12.72); C("2-7-chain", 1, "|V_i|", 1.399)
C("2-7-chain", 1, "∠V_i", -33.94, 0.005); C("2-7-chain", 1, "|V0+|", 2.5); C("2-7-chain", 1, "∠V0+", -60, 0.005)  # HW10 2.31
C("2-7-eq", 0, "R", 52.38); C("2-7-eq", 0, "L", 8.26e-9)               # HW10 2.35
C("2-7-par", 0, "Re Z_in1", 35.2); C("2-7-par", 0, "Im Z_in1", -8.62); C("2-7-par", 0, "Re Z_in", 107.57); C("2-7-par", 0, "Im Z_in", -56.70)  # HW10 2.33
C("2-8-meas", 0, "Z0", 70); C("2-8-meas", 0, "β", 34.0)                # Example 2-9
C("2-8-qw", 0, "Z02", 70.7)                                             # Example 2-10
C("2-8-inv", 0, "Im Z_L", 95.1)                                         # HW11 2.58
C("2-8-stub", 0, "l/λ", 0.1762); C("2-8-stub", 0, "l", 0.0529); C("2-8-stub", 0, "L_eq", 15.92e-9)  # G8
C("2-8-oc", 0, "X_in", -68.82)                                           # G10
C("2-9-pow", 0, "P_i", 1.0); C("2-9-pow", 0, "P_r", 0.1111); C("2-9-pow", 0, "P_L", 0.8889)  # G9
C("2-9-chain", 0, "|V0+|", 2.5); C("2-9-chain", 0, "P_L", 38.4e-3)       # HW10 2.31 power
C("2-10-read", 0, "|Γ|", 0.62); C("2-10-read", 0, "θ_r", 83, 0.01); C("2-10-read", 0, "S", 4.26)  # Example 2-11
C("2-10-rot", 0, "WTG_L", 0.135, 0.01); C("2-10-rot", 0, "Re z_in", 0.28, 0.03); C("2-10-rot", 0, "Im z_in", -0.40, 0.03)  # Example 2-11
C("2-10-rot", 1, "Re z_in", 2.0); C("2-10-rot", 1, "Im z_in", -1.0)     # iClicker
C("2-10-res", 0, "l1/λ", 0.1055); C("2-10-res", 0, "R1", 82.0); C("2-10-res", 0, "l2/λ", 0.3555)  # HW11 2.53
C("2-10-rev", 0, "Re Z_L", 30); C("2-10-rev", 0, "Im Z_L", -40)        # Example 2-12
C("2-10-casc", 0, "Re Z_B", 24); C("2-10-casc", 0, "Im Z_B", -18); C("2-10-casc", 0, "Re Z_in", 65.75); C("2-10-casc", 0, "Im Z_in", -124.66)  # HW11 2.50
C("2-10-z", 0, "Re z", 1.0); C("2-10-z", 0, "Im z", 1.155); C("2-10-z", 1, "Re z", 1.595); C("2-10-z", 1, "Im z", -0.526)  # HW11 2.49

chk("2-2 two-wire error MC: L' = (mu/pi) ln(5+sqrt24) (uH/m)", MU0 / math.pi * math.log(5 + math.sqrt(24)) * 1e6, 0.917)
print("== 2. independent numerical methods ==")


def bs_numeric(path_pts, I, P_):
    """Biot-Savart by brute-force summation over a polyline (segments small)."""
    H = np.zeros(3)
    for a, b in zip(path_pts[:-1], path_pts[1:]):
        dl = b - a; mid = (a + b) / 2; R = P_ - mid
        H += I * np.cross(dl, R) / (4 * math.pi * np.linalg.norm(R) ** 3)
    return H


def square(side, n=4000, cw=False):
    s = side / 2
    corners = [(-s, -s), (s, -s), (s, s), (-s, s), (-s, -s)]
    if cw:
        corners = corners[::-1]
    pts = []
    for (x0, y0), (x1, y1) in zip(corners[:-1], corners[1:]):
        t = np.linspace(0, 1, n, endpoint=False)
        pts += [np.array([x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, 0]) for u in t]
    pts.append(np.array([*corners[-1], 0.0]))
    return np.array(pts)


for i, (side, I, cw) in enumerate([(0.4, 5, True), (0.2, 3, False), (1.0, 10, True), (0.1, 2, False)]):
    Hz = bs_numeric(square(side, cw=cw), I, np.array([0, 0, 0.0]))[2]
    chk(f"5-2-square[{i}] numeric BS", P("5-2-square", i)["H_z"], Hz, 0.002)

for i, (a, h, I1, y0, I2) in enumerate([(0.03, 0.04, 10, 0.10, 20), (0.05, 0.05, 4, 0.2, 10), (0.1, 0.0, 2, 0.5, 6)]):
    t = np.linspace(0, -2 * math.pi, 20001)  # clockwise from +z
    loop = np.stack([a * np.cos(t), a * np.sin(t), 0 * t], 1)
    Hl = bs_numeric(loop, I1, np.array([0, 0, h]))
    wire = np.stack([0 * np.linspace(-200, 200, 400001), y0 + 0 * np.linspace(-200, 200, 400001), np.linspace(-200, 200, 400001)], 1)
    Hw = bs_numeric(wire, I2, np.array([0, 0, h]))
    chk(f"5-2-loopwire[{i}] H_x numeric", P("5-2-loopwire", i)["H_x"], (Hl + Hw)[0], 0.003)
    chk(f"5-2-loopwire[{i}] H_z numeric", P("5-2-loopwire", i)["H_z"], (Hl + Hw)[2], 0.003)

for i, (I1, I2, b, d, a) in enumerate([(20, 30, 0.5, 0.1, 0.2), (10, 5, 0.2, 0.05, 0.05), (50, 2, 1.0, 0.2, 0.3)]):
    # wire along z at x=0; loop in x-z plane: near side x=d (current +z), far side x=d+a (current -z)
    B = lambda x: MU0 * I1 / (2 * math.pi * x)
    Fx = integrate.quad(lambda z: I2 * (-1) * B(d), 0, b)[0] + integrate.quad(lambda z: I2 * (1) * B(d + a), 0, b)[0]
    # dl=+z dz, B=+y? use magnitudes with right-hand rule: z x y = -x (attraction) on near side
    chk(f"5-2-loopforce[{i}] quad", P("5-2-loopforce", i)["F"], abs(Fx), 1e-6)

for i, (J0, a, r, k) in enumerate([(1e6, 0.002, 0.001, 1), (2e5, 0.01, 0.02, 2), (5e5, 0.005, 0.0025, 1)]):
    Ie = integrate.quad(lambda rr: J0 * (rr / a) ** k * 2 * math.pi * rr, 0, min(r, a))[0]
    chk(f"5-3-nonuni[{i}] quad I_enc", P("5-3-nonuni", i)["I_enc"], Ie, 1e-6)

for i, (I, a, b, c, r) in enumerate([(10, 1e-3, 4e-3, 5e-3, 4.5e-3), (10, 1e-3, 4e-3, 5e-3, 0.5e-3), (5, 2e-3, 6e-3, 8e-3, 7e-3), (20, 1e-3, 3e-3, 4e-3, 2e-3)]):
    Jin = I / (math.pi * a**2); Jout = -I / (math.pi * (c**2 - b**2))
    Ie = integrate.quad(lambda rr: Jin * 2 * math.pi * rr, 0, min(r, a))[0]
    if r > b:
        Ie += integrate.quad(lambda rr: Jout * 2 * math.pi * rr, b, min(r, c))[0]
    chk(f"5-3-coax[{i}] quad", P("5-3-coax", i)["H_φ"], Ie / (2 * math.pi * r), 1e-6)

x, y, z = sp.symbols("x y z")


def curl(A):
    return sp.Matrix([sp.diff(A[2], y) - sp.diff(A[1], z), sp.diff(A[0], z) - sp.diff(A[2], x), sp.diff(A[1], x) - sp.diff(A[0], y)])


for (A, Bexp, name) in [([5 * sp.cos(sp.pi * y), 0, 2 + sp.sin(sp.pi * x)], [0, -sp.pi * sp.cos(sp.pi * x), 5 * sp.pi * sp.sin(sp.pi * y)], "a"),
                        ([0, 0, 3 * x**2 * y], [3 * x**2, -6 * x * y, 0], "c"), ([y**2, x**2, 0], [0, 0, 2 * x - 2 * y], "d")]:
    ok = sp.simplify(curl(A) - sp.Matrix(Bexp)) == sp.zeros(3, 1)
    chk(f"5-4-curl-{name} sympy (1 = ok)", 1.0 if ok else 0.0, 1.0)
for i, (c1, c2, xx, yy) in enumerate([(3, 2, 1, 0.5), (1, 4, 0.2, 0.3), (5, 5, 2, 1)]):
    Bz = curl([c1 * y**2, c2 * x**2, 0])[2].subs({x: xx, y: yy})
    chk(f"5-4-bz[{i}] sympy", P("5-4-bz", i)["B_z"], float(Bz), 1e-9) if float(Bz) != 0 else None
for i, (B0, a, b) in enumerate([(2.0, 0.1, 0.2), (0.5, 0.3, 0.3), (4.0, 0.05, 0.1)]):
    # line integral of A = x B0 y CCW around rectangle
    line = integrate.quad(lambda t: B0 * 0, 0, a)[0] + 0 + integrate.quad(lambda t: -B0 * b, 0, a)[0] + 0
    chk(f"5-4-flux[{i}] ∮A·dl", P("5-4-flux", i)["Φ"], line, 1e-9)

for i, (a, b, l, I) in enumerate([(0.05, 0.10, 3, 1), (0.01, 0.03, 2, 5), (0.002, 0.008, 10, 2)]):
    W = integrate.quad(lambda r: 0.5 * MU0 * (I / (2 * math.pi * r)) ** 2 * 2 * math.pi * r * l, a, b)[0]
    chk(f"5-8-coax[{i}] quad", P("5-8-coax", i)["W_m"], W, 1e-6)
for i, (I, l) in enumerate([(10, 1), (50, 2), (5, 10)]):
    a = 1e-3
    W = integrate.quad(lambda r: 0.5 * MU0 * (I * r / (2 * math.pi * a**2)) ** 2 * 2 * math.pi * r * l, 0, a)[0]
    chk(f"5-8-int[{i}] quad", P("5-8-int", i)["W_m"], W, 1e-6)

for i, (I0, f, y1, y2, b, Ri, Re) in enumerate([(5, 1e4, 0.05, 0.15, 0.10, 1, 4), (10, 60, 0.02, 0.10, 0.5, 0.5, 0), (2, 1e6, 0.01, 0.02, 0.01, 0.1, 50), (20, 1e3, 0.1, 0.3, 0.2, 2, 8)]):
    w = 2 * math.pi * f
    Phi = lambda t: integrate.quad(lambda yy: MU0 * I0 * math.cos(w * t) / (2 * math.pi * yy) * b, y1, y2)[0]
    T4 = 1 / (4 * f); h = 1e-6 * T4
    V = -(Phi(T4 + h) - Phi(T4 - h)) / (2 * h)  # at wt = pi/2 the emf is at its peak
    chk(f"6-2-wire[{i}] finite-diff peak", P("6-2-wire", i)["|V|"], abs(V), 1e-4)

for i, (N, B0, a, w) in enumerate([(1, 2.0, 0.1, 1e3), (10, 0.5, 0.2, 377), (50, 0.1, 0.05, 1e4)]):
    flux = integrate.dblquad(lambda yy, xx: B0 * xx, 0, a, 0, a)[0]
    chk(f"6-2-spatial[{i}] dblquad", P("6-2-spatial", i)["|V|"], N * flux * w, 1e-6)

for i, (B0, w, l, x0, u, t) in enumerate([(0.2, 100, 0.5, 0.1, 2, 0.01), (1.0, 50, 0.2, 0.0, 5, 0.02), (0.5, 10, 1.0, 0.5, 1, 0.1), (0.1, 377, 0.3, 0.2, 3, 0.004)]):
    Phi = lambda tt: B0 * math.cos(w * tt) * l * (x0 + u * tt)
    h = 1e-7
    chk(f"6-6-bar[{i}] finite-diff", P("6-6-bar", i)["V_emf"], -(Phi(t + h) - Phi(t - h)) / (2 * h), 1e-5)


def phasor_from_samples(fn):
    w = 1.0; t = np.linspace(0, 2 * math.pi, 4096, endpoint=False)
    v = fn(w * t)
    return 2 * np.mean(v * np.exp(-1j * w * t))


for i, fn in enumerate([lambda wt: 12 * np.sin(wt + math.pi / 4), lambda wt: -2 * np.cos(wt + 3 * math.pi / 4),
                        lambda wt: 4 * np.sin(wt + math.pi / 3) + 3 * np.cos(wt - math.pi / 6), lambda wt: 5 * np.cos(wt + math.radians(20)) + 5 * np.sin(wt + math.radians(20))]):
    ph = phasor_from_samples(fn)
    chk(f"1-6-phasor[{i}] |.| by sampling", P("1-6-phasor", i)["|V|"], abs(ph), 1e-6)
    chk(f"1-6-phasor[{i}] angle by sampling", P("1-6-phasor", i)["angle"], math.degrees(cmath.phase(ph)), 1e-6)

print("== 3. answers recomputed from the ROUNDED numbers shown to the student ==")
num = re.compile(r"-?\d+(?:\.\d+)?(?:\\times10\^\{-?\d+\})?")


def nums(s):
    out = []
    s = re.sub(r"_\{[^}]*\}|_\w", "", s)  # drop subscripts such as Z_0, Z_{in}
    for m in num.findall(s):
        if "times" in m:
            b, e = m.split(r"\times10^{")
            out.append(float(b) * 10 ** int(e.rstrip("}")))
        else:
            out.append(float(m))
    return out


for i, q in enumerate(BYGROUP["2-6-B"]):
    Z0, Sv, sp_cm, dm_cm = nums(q["prompt"])[:4]
    lam = 2 * sp_cm / 100
    G = (Sv - 1) / (Sv + 1) * cmath.exp(1j * (4 * math.pi * dm_cm / 100 / lam - math.pi))
    ZL = Z0 * z_from_gamma(G)
    ans = P("2-6-B", i)
    chk(f"2-6-B[{i}] Re from shown values", ans["Re Z_L"], ZL.real, 0.02)
    ok = abs(ans["Im Z_L"] - ZL.imag) <= q["parts"][1]["abstol"] + 0.02 * abs(ans["Im Z_L"])
    chk(f"2-6-B[{i}] Im from shown values within grader tolerance (1=ok)", 1.0 if ok else 0.0, 1.0)

for i, q in enumerate(BYGROUP["2-8-meas"]):
    l, xs, xo, lo, hi = nums(q["prompt"])[:5]
    Z0 = math.sqrt(-xs * xo)  # (jXs)(jXo) = -Xs Xo
    base = math.atan(math.sqrt(-xs / xo)) * (1 if xs > 0 else -1)
    n = 0
    while not (lo * 2 * math.pi <= base + n * math.pi <= hi * 2 * math.pi):
        n += 1
    chk(f"2-8-meas[{i}] Z0 from shown", P("2-8-meas", i)["Z0"], Z0, 0.02)
    chk(f"2-8-meas[{i}] β from shown", P("2-8-meas", i)["β"], (base + n * math.pi) / l, 0.02)

print("== 4. Smith-chart circle formulas: points on the circle really have that r / x ==")
for (r, xv) in [(1, 1), (0.5, -2), (3, 0.5)]:
    for th in (0.3, 1.7, 2.9):
        Gp = complex(r / (1 + r) + math.cos(th) / (1 + r), math.sin(th) / (1 + r))
        chk(f"r-circle r={r} θ={th}", z_from_gamma(Gp).real, r, 1e-9)
        Gx = complex(1 + math.cos(th) / abs(xv), 1 / xv + math.sin(th) / abs(xv))
        if abs(Gx) < 1:
            chk(f"x-circle x={xv} θ={th}", z_from_gamma(Gx).imag, xv, 1e-9)

raise SystemExit(summary())
