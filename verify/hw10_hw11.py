"""Independent solutions to HW10 and HW11 (no official solutions in the course folder).

Run:  python verify/hw10_hw11.py
Each problem prints its answers; internal consistency checks use chk().
"""
import cmath
import math

from emlib import (zin_wave, scan_extrema, C0, chk, dmax_dmin, fmt, gamma_load, summary, swr,
                   z_from_gamma, zin, coax_Z0, V0plus)

print("=== HW10 2.18 ===")
eps_r, Z0, a = 2.25, 50.0, 1.2e-3
b = a * math.exp(Z0 * math.sqrt(eps_r) / 60)
up = C0 / math.sqrt(eps_r)
print(f"b = {b*1e3:.3f} mm, up = {up:.3e} m/s")
chk("2.18 round trip Z0", coax_Z0(a, b, eps_r), 50.0)
chk("2.18 b", b * 1e3, 4.19)
chk("2.18 up", up, 2.0e8)

print("\n=== HW10 2.20 ===")
Z0, R, L, f = 300.0, 600.0, 0.02e-3, 5e6
ZL = R + 1j * 2 * math.pi * f * L
G = gamma_load(ZL, Z0)
S = swr(G)
lam = C0 / f  # air line, 60 m
dmax, dmin = dmax_dmin(G, lam)
print(f"ZL = {fmt(ZL)}; Gamma = {fmt(G)}; S = {S:.3f}; lam = {lam} m")
print(f"dmax = {dmax:.3f} m, current max = voltage min = {dmin:.3f} m")
chk("2.20 |Gamma| (hand calc 696.3/1097.6)", abs(G), 0.6343)
chk("2.20 theta_r", math.degrees(cmath.phase(G)), 29.56)
_mx, _mn, _S = scan_extrema(G, lam)
chk("2.20 S vs |V| scan", S, _S)
chk("2.20 dmax vs scan", dmax, _mx)
chk("2.20 Imax (=Vmin) vs scan", dmin, _mn)

print("\n=== HW10 2.22 ===")
Z0, S, dmin1, dmin2 = 50.0, 1.5, 0.04, 0.14
lam = 2 * (dmin2 - dmin1)  # 0.20 m
th = 4 * math.pi * dmin1 / lam - math.pi
g = (S - 1) / (S + 1)
G = cmath.rect(g, th)
ZL = Z0 * z_from_gamma(G)
print(f"lam = {lam} m, theta_r = {math.degrees(th):.1f} deg, |G| = {g}, ZL = {fmt(ZL)}")
_mx, _mn, _S = scan_extrema(G, lam)
chk("2.22 first min reproduces 4 cm", _mn, 0.04)
chk("2.22 S reproduces 1.5", _S, 1.5)
chk("2.22 ZL real (hand)", ZL.real, 67.0)
chk("2.22 ZL imag (hand)", ZL.imag, -16.41)

print("\n=== HW10 2.24 ===")
g = (3 - 1) / (3 + 1)
ZLa, ZLb = 50 * z_from_gamma(g), 50 * z_from_gamma(-g)
print(f"ZL = {ZLa.real:.2f} ohm or {ZLb.real:.2f} ohm")
chk("2.24 ZL high", ZLa.real, 150.0)
chk("2.24 ZL low", ZLb.real, 16.67)

print("\n=== HW10 2.28 ===")
Z0, ZL, bl = 100.0, 60 + 30j, 2 * math.pi * 0.35
G = gamma_load(ZL, Z0)
Zi = zin(ZL, Z0, bl)
print(f"Gamma = {fmt(G)}; S = {swr(G):.3f}; Zin = {fmt(Zi)}")
chk("2.28 |G|", abs(G), 0.307)
chk("2.28 angle", math.degrees(cmath.phase(G)), 132.5)
chk("2.28 S", swr(G), 1.89)
chk("2.28 Zin re vs wave method", Zi.real, zin_wave(ZL, Z0, bl).real)
chk("2.28 Zin im vs wave method", Zi.imag, zin_wave(ZL, Z0, bl).imag)

print("\n=== HW10 2.31 ===")
f, Vg, Zg, Z0, l, ZL = 1e9, 5.0, 50.0, 50.0, 0.05, 100 - 100j
lam = C0 / f
bl = 2 * math.pi * l / lam  # = pi/3
G = gamma_load(ZL, Z0)
Zi = zin(ZL, Z0, bl)
Vi = Vg * Zi / (Zg + Zi)
Ii = Vg / (Zg + Zi)
print(f"beta*l = {math.degrees(bl):.1f} deg; Gamma = {fmt(G)}; Zin = {fmt(Zi)}")
print(f"Vi = {fmt(Vi)} V ; Ii = {fmt(Ii)} A")
print(f"V0+ = {fmt(V0plus(Vg, Zg, Zi, G, bl))} V")
chk("2.31 |G|", abs(G), 0.62)
chk("2.31 ang G", math.degrees(cmath.phase(G)), -29.7)
chk("2.31 Zin re (hand 12.53)", Zi.real, 12.53)
chk("2.31 Zin vs wave", Zi.imag, zin_wave(ZL, Z0, bl).imag)
chk("2.31 Zin im (hand -12.72)", Zi.imag, -12.72)
chk("2.31 |Vi|", abs(Vi), 1.399)
chk("2.31 V0+ = Vi/(e^{jbl}+G e^{-jbl}) reproduces Vi", abs(V0plus(Vg, Zg, Zi, G, bl) * (cmath.exp(1j*bl) + G*cmath.exp(-1j*bl))), abs(Vi))
chk("2.31 Ii = Vi/Zin", abs(Ii), abs(Vi / Zi))

print("\n=== HW10 2.33 ===")
Z0 = 50.0
Zin1 = zin(75.0, Z0, 2 * math.pi * 0.2)
ZLp = Zin1 / 2
Zfeed = zin(ZLp, Z0, 2 * math.pi * 0.3)
print(f"Zin1 = {fmt(Zin1)} ; Z'L = {fmt(ZLp)} ; Zin = {fmt(Zfeed)}")
chk("2.33 Zin1 re", Zin1.real, 35.20)
chk("2.33 Zin1 im", Zin1.imag, -8.621)
chk("2.33 Zin vs wave", Zfeed.imag, zin_wave(ZLp, Z0, 2 * math.pi * 0.3).imag)
chk("2.33 Z'L re", ZLp.real, 17.60)
chk("2.33 Zin re", Zfeed.real, 107.57)
chk("2.33 Zin im", Zfeed.imag, -56.7)

print("\n=== HW10 2.35 ===")
f, eps_r, l, Z0, ZL = 400e6, 2.25, 1.2, 50.0, 75.0
lam = C0 / math.sqrt(eps_r) / f  # 0.5 m
bl = 2 * math.pi * l / lam
Zi = zin(ZL, Z0, bl)
print(f"lam = {lam} m, l/lam = {l/lam}, Zin = {fmt(Zi)}")
X = Zi.imag
if X < 0:
    C = -1 / (2 * math.pi * f * X)
    print(f"series R = {Zi.real:.2f} ohm, C = {C*1e12:.2f} pF")
    chk("2.35 C pF", C * 1e12, 21.4, 0.03)
else:
    Leq = X / (2 * math.pi * f)
    print(f"series R = {Zi.real:.2f} ohm, L = {Leq*1e9:.2f} nH")
chk("2.35 R (hand 52.38)", Zi.real, 52.38)
chk("2.35 X vs wave", Zi.imag, zin_wave(ZL, Z0, bl).imag)

print("\n=== HW11 2.49 ===")
for lab, G in [("a", 0.5), ("b", cmath.rect(0.5, math.radians(60))), ("c", -1),
               ("d", cmath.rect(0.3, math.radians(-30))), ("e", 0), ("f", 1j)]:
    z = z_from_gamma(G)
    print(f"  {lab}: Gamma = {fmt(complex(G))} -> zL = {fmt(z)}")
chk("2.49a", z_from_gamma(0.5).real, 3.0)
zb = z_from_gamma(cmath.rect(0.5, math.radians(60)))
chk("2.49b re", zb.real, 1.0); chk("2.49b im", zb.imag, 1.155)
zd = z_from_gamma(cmath.rect(0.3, math.radians(-30)))
chk("2.49d re (hand)", zd.real, 1.595); chk("2.49d im (hand)", zd.imag, -0.526)
chk("2.49f im", z_from_gamma(1j).imag, 1.0)

print("\n=== HW11 2.50 ===")
ZB = zin(75 - 50j, 50.0, 2 * math.pi * 5 / 8)   # line 2, 50 ohm, 5 lam/8 from load A to B
ZC = zin(ZB, 100.0, 2 * math.pi * 3 / 8)        # line 1, 100 ohm, 3 lam/8 from B to C
print(f"Z at B = {fmt(ZB)} ; Zin at C = {fmt(ZC)}")
chk("2.50 ZB re (hand 24)", ZB.real, 24.0)
chk("2.50 ZB im (hand -18)", ZB.imag, -18.0)
chk("2.50 Zin re (hand 65.75)", ZC.real, 65.75)
chk("2.50 Zin im (hand -124.66)", ZC.imag, -124.66)

print("\n=== HW11 2.53 ===")
Z0, ZL = 50.0, 50 + 25j
G = gamma_load(ZL, Z0)
S = swr(G)
Zi = zin(ZL, Z0, 2 * math.pi * 0.35)
dmax, dmin = dmax_dmin(G, 1.0)
print(f"Gamma = {fmt(G)}; S = {S:.3f}; Zin(0.35lam) = {fmt(Zi)}; Yin = {fmt(1/Zi)} S")
print(f"dmax = {dmax:.4f} lam, dmin = {dmin:.4f} lam -> shortest resistive length = {min(dmax, dmin):.4f} lam")
chk("2.53 |G|", abs(G), 0.243)
chk("2.53 ang", math.degrees(cmath.phase(G)), 76.0)
chk("2.53 S", S, 1.64)
chk("2.53 Zin re (hand 30.5)", Zi.real, 30.5)
chk("2.53 Zin im (hand -1.09)", Zi.imag, -1.09)
_mx, _mn, _S = scan_extrema(G)
chk("2.53 dmax vs scan", dmax, _mx)
chk("2.53 dmax", dmax, 0.106, 0.03)

print("\n=== HW11 2.58 ===")
Z0, Zi, bl = 100.0, -2.5j, 2 * math.pi * 3 / 8
t = math.tan(bl)
ZL = Z0 * (Zi - 1j * Z0 * t) / (Z0 - 1j * Zi * t)
print(f"tan(beta l) = {t:.3f}; ZL = {fmt(ZL)}")
chk("2.58 ZL im", ZL.imag, 95.1)
chk("2.58 round trip Zin(ZL) = -j2.5 (imag)", zin(ZL, Z0, bl).imag, -2.5)

print("\n=== HW11 2.61 ===")
Z0, S = 50.0, 1.6
lam = 2 * (0.24 - 0.10)  # 0.28 m
th = 4 * math.pi * 0.10 / lam
th = (th + math.pi) % (2 * math.pi) - math.pi
g = (S - 1) / (S + 1)
ZL = Z0 * z_from_gamma(cmath.rect(g, th))
print(f"lam = {lam} m; theta_r = {math.degrees(th):.2f} deg; |G| = {g:.4f}; ZL = {fmt(ZL)}")
_mx, _mn, _S = scan_extrema(cmath.rect(g, th), lam)
chk("2.61 first max reproduces 10 cm", _mx, 0.10)
chk("2.61 ZL re (hand 40.95)", ZL.real, 40.95)
chk("2.61 ZL im (hand -19.46)", ZL.imag, -19.46)

raise SystemExit(summary())
