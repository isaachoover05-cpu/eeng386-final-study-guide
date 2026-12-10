"""Numbers for the ORIGINAL worked examples in 02_study_guide.md (ones not taken from course files).
Run: python verify/guide_examples.py
"""
import cmath
import math

from emlib import C0, EPS0, ETA0, MU0, chk, gamma_load, summary, swr, zin, dmax_dmin

print("G1 solenoid inductance")
N, l, a = 500, 0.20, 0.01
S = math.pi * a**2
L = MU0 * N**2 * S / l
chk("G1 L (H)", L, 4.935e-4)

print("G2 solenoid energy two ways")
I = 2.0
W1 = 0.5 * L * I**2
B = MU0 * (N / l) * I
W2 = B**2 / (2 * MU0) * S * l
chk("G2 Wm=LI^2/2", W1, 9.87e-4)
chk("G2 Wm=volume integral", W2, W1)
chk("G2 B", B, 6.283e-3)

print("G3 ideal transformer")
n = 10; V1 = 120; RL = 8
V2 = V1 / n; I2 = V2 / RL; I1 = I2 / n; Rin = n**2 * RL
chk("G3 V2", V2, 12); chk("G3 I2", I2, 1.5); chk("G3 I1", I1, 0.15); chk("G3 Rin", Rin, 800)
chk("G3 power balance", V1 * I1, V2 * I2)

print("G4 motional emf")
chk("G4 |Vemf|", 4 * 0.3 * 0.5, 0.6)

print("G5 7-1 phasor fields: H from E in air")
E0 = 10.0
chk("G5 |H| = E0/eta0 (mA/m)", E0 / ETA0 * 1e3, 26.5)
chk("G5 eta0 = sqrt(mu0/eps0)", math.sqrt(MU0 / EPS0), 376.7, 0.005)

print("G6 complex permittivity loss tangent")
w = 2 * math.pi * 1e6
chk("G6 sigma/(w eps) seawater 1MHz", 4 / (w * 80 * EPS0), 898.8)
w = 2 * math.pi * 10e9
chk("G6 sigma/(w eps) seawater 10GHz", 4 / (w * 80 * EPS0), 0.0899)

print("G7 spectrum")
chk("G7 lambda 2.4 GHz (cm)", C0 / 2.4e9 * 100, 12.5)
chk("G7 f for 500 nm (THz)", C0 / 500e-9 / 1e12, 600)

print("G8 short-circuited stub as inductor")
lam = C0 / 1e9
bl = math.atan(100 / 50)
chk("G8 l/lam", bl / (2 * math.pi), 0.1762)
chk("G8 l (cm)", bl / (2 * math.pi) * lam * 100, 5.29)
chk("G8 Leq (nH)", 100 / (2 * math.pi * 1e9) * 1e9, 15.92)
chk("G8 check Zin", zin(0.0, 50, bl).imag, 100)

print("G9 power")
G = gamma_load(100, 50)
Pinc = 10**2 / (2 * 50)
Pav = (1 - abs(G)**2) * Pinc
chk("G9 Pinc", Pinc, 1.0); chk("G9 Pav", Pav, 0.8889); chk("G9 Pref", abs(G)**2 * Pinc, 0.1111)
chk("G9 Pav = |VL|^2/(2RL)", abs(10 * (1 + G))**2 / (2 * 100), Pav)

print("G10 open-circuit stub as capacitor (Zin = -j25 at 0.1 lam?)")
z = zin(math.inf, 50, 2 * math.pi * 0.1)
chk("G10 Zin oc 0.1lam", z.imag, -68.82)

print("G11 lambda/4 transformer two-stage")
chk("G11 Z0 match 50->200", math.sqrt(50 * 200), 100)
chk("G11 zin at lam/4 check", zin(200, 100, math.pi / 2 - 1e-9).real, 50, 0.001)

print("G12 torque on rectangular loop")
# N=50, I=2 A, 0.1 m x 0.2 m loop, B=0.5 T at 30 deg between n and B
m = 50 * 2 * 0.02
chk("G12 m", m, 2.0); chk("G12 |T| = mB sin30", m * 0.5 * 0.5, 0.5)

print("G13 Biot-Savart: square loop centre generalized (side 0.2 m, 3 A)")
side, I = 0.2, 3.0; r = side / 2
H1 = I * side / (2 * math.pi * r * math.sqrt(4 * r**2 + side**2))
chk("G13 |H| center", 4 * H1, 13.50)

print("G14 traveling wave: v = 3cos(2pi 1e9 t - 30 z + pi/4)")
chk("G14 up", 2 * math.pi * 1e9 / 30, 2.094e8); chk("G14 lambda", 2 * math.pi / 30, 0.2094)
chk("G14 eps_r if mu_r=1", (C0 / (2 * math.pi * 1e9 / 30))**2, 2.052)

print("G15 Ch2 quick chain (study guide recipe example)")
Z0, ZL = 75, 30 + 40j
G = gamma_load(ZL, Z0)
chk("G15 |G| (hand 60.21/112.36)", abs(G), 0.5358); chk("G15 ang (hand 138.37-20.85)", math.degrees(cmath.phase(G)), 117.52, 0.01)
chk("G15 S", swr(G), 3.309)
dmx, dmn = dmax_dmin(G)
chk("G15 dmax/lam", dmx, 0.1632); chk("G15 dmin/lam", dmn, 0.4132)


print("G16 Ch2 guide extras")
chk("coax C' a=5 b=10 air (pF/m)", 2 * math.pi * EPS0 / math.log(2) * 1e12, 80.3)
chk("coax L'C' = mu0 eps0", (MU0 / (2 * math.pi) * math.log(2)) * (2 * math.pi * EPS0 / math.log(2)), MU0 * EPS0)
chk("PCB lambda (cm)", C0 / (3e9 * 2) * 100, 5.0)
# HW10 2.31 power
Zi = zin(100 - 100j, 50, math.pi / 3); G = gamma_load(100 - 100j, 50)
Vi = 5 * Zi / (50 + Zi); Ii = 5 / (50 + Zi)
Pin = 0.5 * (Vi * Ii.conjugate()).real
chk("2.31 Pav formula (mW)", (2.5**2 / 100) * (1 - abs(G)**2) * 1e3, 38.4)
chk("2.31 Pav = 1/2 Re{Vi Ii*}", Pin * 1e3, 38.4)
chk("2.53 Z at Vmax = S Z0", swr(gamma_load(50 + 25j, 50)) * 50, 82.0)
chk("Ex2-11 WTG start 0.135 = 0.25 - dmax", 0.25 - dmax_dmin(gamma_load(0.5 + 1j, 1))[0], 0.135)

raise SystemExit(summary())
