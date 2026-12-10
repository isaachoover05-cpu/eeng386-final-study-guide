"""Shared helpers for verifying every number in the EMag final study guide.

Conventions follow the course (Ulaby 8e, Prof. Yang's slides):
  * load at z = 0, d = -z measured from the load toward the generator
  * Gamma defined at the load; Gamma_d = Gamma * exp(-j 2 beta d)
  * phasors use the cosine reference: v(t) = Re{V e^{j w t}}
"""
import cmath
import math

import numpy as np

EPS0 = 8.854e-12          # F/m  (equation sheet value)
MU0 = 4 * math.pi * 1e-7  # H/m
C0 = 3e8                  # m/s
ETA0 = 120 * math.pi      # ohm (~377)


# ---------- complex helpers ----------
def polar(z):
    """Return (|z|, angle in degrees)."""
    return abs(z), math.degrees(cmath.phase(z))


def from_polar(mag, deg):
    return cmath.rect(mag, math.radians(deg))


def fmt(z, nd=3):
    m, a = polar(z)
    return f"{z.real:.{nd}g}{'+' if z.imag >= 0 else '-'}j{abs(z.imag):.{nd}g}  (= {m:.{nd}g} /_ {a:.2f} deg)"


# ---------- transmission-line helpers ----------
def gamma_load(ZL, Z0):
    return (ZL - Z0) / (ZL + Z0)


def swr(G):
    g = abs(G)
    return math.inf if g >= 1 else (1 + g) / (1 - g)


def zin(ZL, Z0, beta_l):
    """Lossless input impedance; beta_l in radians. Handles ZL = inf (open)."""
    t = math.tan(beta_l)
    if ZL == math.inf:
        return -1j * Z0 / t
    return Z0 * (ZL + 1j * Z0 * t) / (Z0 + 1j * ZL * t)


def dmax_dmin(G, lam=1.0):
    """First voltage max and min distances from the load (same length units as lam)."""
    th = cmath.phase(G)
    if th < 0:
        th += 2 * math.pi
    dmax = th * lam / (4 * math.pi)
    dmin = dmax + lam / 4 if dmax < lam / 4 else dmax - lam / 4
    return dmax, dmin


def z_from_gamma(G):
    return (1 + G) / (1 - G)


def V0plus(Vg, Zg, Zin, Gamma, beta_l):
    """Course final-solution formula for V0+ (on the equation sheet)."""
    Vi = Vg * Zin / (Zg + Zin)
    return Vi / (cmath.exp(1j * beta_l) + Gamma * cmath.exp(-1j * beta_l))


def coax_Z0(a, b, eps_r=1.0, mu_r=1.0):
    return (60 / math.sqrt(eps_r / mu_r)) * math.log(b / a)


def check(label, got, expected, tol=0.02):
    """Relative check (±2 % default, same as the app). Complex values compare magnitude of error."""
    if isinstance(expected, complex) or isinstance(got, complex):
        err = abs(got - expected) / max(abs(expected), 1e-30)
    else:
        err = abs(got - expected) / max(abs(expected), 1e-30)
    ok = err <= tol
    print(f"[{'OK ' if ok else 'BAD'}] {label}: got {got!r}  expected {expected!r}  (rel err {err:.3%})")
    return ok


ALL_OK = []


def chk(label, got, expected, tol=0.02):
    ALL_OK.append(check(label, got, expected, tol))


def summary():
    n = len(ALL_OK)
    bad = n - sum(ALL_OK)
    print(f"\n==== {n} checks, {bad} failures ====")
    return int(bad)


# ---------- independent second methods (used to cross-check the formulas above) ----------
def zin_wave(ZL, Z0, beta_l):
    """Z(d) = V(d)/I(d) built from the standing-wave solution, not the tan formula."""
    G = gamma_load(ZL, Z0)
    return Z0 * (cmath.exp(1j * beta_l) + G * cmath.exp(-1j * beta_l)) / (
        cmath.exp(1j * beta_l) - G * cmath.exp(-1j * beta_l))


def scan_extrema(G, lam=1.0, n=200001):
    """Numerically scan |V(d)| = |e^{j b d} + G e^{-j b d}| over one half wavelength."""
    d = np.linspace(0, lam / 2, n, endpoint=False)
    b = 2 * np.pi / lam
    V = np.abs(np.exp(1j * b * d) + G * np.exp(-1j * b * d))
    return d[np.argmax(V)], d[np.argmin(V)], V.max() / V.min()
