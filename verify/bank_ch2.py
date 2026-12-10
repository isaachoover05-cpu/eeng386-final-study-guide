"""Chapter 2 question bank (2-1..2-4, 2-6..2-10). Every number is computed here with emlib."""
import cmath
import math

from bank_lib import ANG, MC, NUM, T, cx, deg, g, variants
from emlib import C0, EPS0, MU0, V0plus, dmax_dmin, gamma_load, swr, z_from_gamma, zin

PI = math.pi


def polstr(z, n=3):
    return g(abs(z), n) + r"\angle " + f"{deg(z):.1f}" + r"^\circ"


def wtg(G):
    """WTG scale reading (in λ) of a point with reflection coefficient G (Smith chart convention)."""
    th = deg(G)
    return ((180 - th) / 720) % 0.5


# =============================================================== 2-1
S = "2-1"


def t21_ratio(p, grp):
    l, f, er = p
    lam = C0 / (f * math.sqrt(er))
    NUM(S, "A18 l/λ", "basic" if er == 1 else "intermediate", "Lec 1112 s1",
        T(r"A <<l>> m line in a medium with $\varepsilon_r=<<er>>$ carries a <<f>> Hz signal. Find λ on the line and $l/\lambda$.", l=l, er=er, f=f),
        [("λ", lam, "m"), ("l/λ", l / lam, "")],
        [r"$\lambda=\frac{c}{f\sqrt{\varepsilon_r}}$.", r"TL effects matter when $l/\lambda\gtrsim0.01$."],
        T(r"$\lambda=<<lam>>$ m, $l/\lambda=<<r>>$ ⇒ <<v>>.", lam=lam, r=l / lam, v="use TL theory" if l / lam >= 0.01 else "a plain wire is fine"), group=grp)


variants("2-1-ratio", [(1000, 60, 1), (0.05, 3e9, 4), (2, 10e6, 2.25), (0.3, 1e9, 1)], t21_ratio)


def t21_phase(p, grp):
    l, f, up = p
    ph = 360 * l * f / up
    NUM(S, "A18 phase delay", "intermediate", "Lec 1110 / 1112",
        T(r"A signal at <<f>> Hz travels <<l>> m down a line with $u_p=<<u>>$ m/s. Through how many degrees does its phase change (do not reduce mod 360°)?", f=f, l=l, u=up),
        [("Δφ", ph, "°")], [r"Phase shift $=\beta l=2\pi l/\lambda$.", r"In degrees: $360^\circ\,l/\lambda$, $\lambda=u_p/f$."],
        T(r"$\lambda=<<lam>>$ m, $\beta l=360^\circ(<<r>>)=<<ph>>^\circ$.", lam=up / f, r=l * f / up, ph=ph), group=grp)


variants("2-1-phase", [(1e9, 0.1, 2e8), (100e6, 3, 3e8), (5e9, 0.02, 1.5e8)], t21_phase)


def t21_fmax(p, grp):
    l, er = p
    f = 0.01 * C0 / (l * math.sqrt(er))
    NUM(S, "A18 lumped limit", "exam", "Lec 1112 (rule l/λ < 0.01)",
        T(r"Using the rule $l/\lambda<0.01$, find the highest frequency at which a <<l>> m connection with $\varepsilon_r=<<er>>$ can be treated as a plain wire.", l=l, er=er),
        [("f_max", f, "Hz")], [r"$l/\lambda=lf\sqrt{\varepsilon_r}/c$.", r"Set it equal to 0.01 and solve for f."],
        T(r"$f_{max}=\frac{0.01c}{l\sqrt{\varepsilon_r}}=<<f>>$ Hz.", f=f), group=grp)


variants("2-1-fmax", [(0.1, 4), (1.5, 1), (0.01, 2.25)], t21_fmax)


def t21_delay(p, grp):
    l, er, f = p
    up = C0 / math.sqrt(er)
    NUM(S, "A18 delay", "exam", "Lec 1110",
        T(r"A <<l>> m cable has $\varepsilon_r=<<er>>$. Find the one-way time delay and the phase shift βl at <<f>> Hz, reduced to [0°, 360°).", l=l, er=er, f=f),
        [("t_d", l / up, "s"), ("βl mod 360", (360 * l * f / up) % 360, "°", ANG)],
        [r"$u_p=c/\sqrt{\varepsilon_r}$, $t_d=l/u_p$.", r"$\beta l=\omega t_d$; reduce modulo 360°."],
        T(r"$u_p=<<u>>$ m/s, $t_d=<<t>>$ s, $\beta l=<<b>>^\circ$ ⇒ <<m>>°.", u=up, t=l / up, b=360 * l * f / up, m=f"{(360*l*f/up)%360:.1f}"), group=grp)


variants("2-1-delay", [(10, 2.25, 10e6), (1, 4, 100e6), (0.5, 2.1, 1.3e9)], t21_delay)

MC(S, "A18 iClicker", "exam", "Lec 1112 s1 iClicker (answer C)", "For which ratio l/λ are transmission-line effects the LARGEST?",
   ["l/λ = 0.001", "l/λ = 0.01", "l/λ = 0.5", "they don't depend on l/λ"], 2,
   ["Electrically tiny: a plain wire.", "Borderline.", "Correct: a 180° phase shift end to end.", "They depend on l/λ."],
   ["Phase shift = 2π l/λ.", "Which gives the biggest phase change?"], "l/λ = 0.5 ⇒ 180° phase difference along the line.")
MC(S, "TEM", "intermediate", "Lec 1110", "Which of these is NOT a TEM transmission line?",
   ["a rectangular waveguide", "a coaxial cable", "a two-wire line", "a parallel-plate line"], 0,
   ["Correct: waveguides are higher-order (non-TEM).", "TEM.", "TEM.", "TEM."], ["TEM needs two conductors.", "A waveguide has one."], "Waveguides are not TEM (Lec 1110).")
MC(S, "TEM def", "basic", "Lec 1110", "In a TEM wave on a transmission line:",
   ["E and H are both perpendicular to the direction of propagation", "E is along the line", "H is along the line", "there is no H"], 0,
   ["Correct.", "Would be TM.", "Would be TE.", "No."], ["Transverse ElectroMagnetic.", "Both fields transverse."], "Both E and H ⟂ propagation.")
MC(S, "dispersion", "intermediate", "Lec 1110", "A transmission line is called dispersive when:",
   ["the phase velocity depends on frequency", "it has R′ > 0", "Z₀ is real", "it is longer than λ"], 0,
   ["Correct — pulses spread.", "Loss ≠ dispersion (a distortionless lossy line exists).", "No.", "No."], ["What makes a pulse spread?", "Different frequencies arrive at different times."], "Dispersion: $u_p=u_p(f)$.")
MC(S, "A18 short line", "basic", "Lec 1112", "A 1 km, 60 Hz power line has l/λ ≈ 0.0002. The best model is:",
   ["an ordinary wire (lumped circuit)", "a transmission line", "a waveguide", "an antenna"], 0,
   ["Correct.", "Unnecessary.", "No.", "No."], ["λ = c/f = 5000 km.", "Compare to 0.01."], "l/λ ≪ 0.01 ⇒ ignore TL effects.")
MC(S, "A18 PCB", "exam", "Lec 1112 worked example 3", "A 5 cm PCB trace (ε_r = 4) carries a 3 GHz clock. You should:",
   ["treat it as a transmission line (l/λ = 1)", "ignore TL effects (l/λ = 0.005)", "treat it as a lumped capacitor only", "ignore it because ε_r > 1"], 0,
   ["Correct: λ = 3e8/(3e9·2) = 5 cm.", "Forgot ε_r and the frequency is high.", "No.", "Higher ε_r makes λ shorter."], [r"$\lambda=c/(f\sqrt{\varepsilon_r})$.", "Compare l to λ."], "l/λ = 1 ⇒ full TL analysis.")
MC(S, "structure", "basic", "Lec 1110", "Which two ends does a transmission line connect?",
   ["a generator (source) and a load", "two loads", "two generators", "a load and ground only"], 0,
   ["Correct.", "No.", "No.", "No."], ["Ch2 intro figure.", "Source → line → load."], "Generator to load.")
MC(S, "A18 dispersionless", "exam", "Lec 1110", r"A lossless TEM line has $u_p=1/\sqrt{\mu\varepsilon}$. Therefore it is:",
   ["non-dispersive", "dispersive", "always matched", "lossy at high f"], 0,
   ["Correct — u_p independent of f.", "No f dependence.", "Matching depends on Z_L.", "Lossless."], ["Does u_p contain ω?", "No."], "Non-dispersive.")

# =============================================================== 2-2
S = "2-2"


def Rs(f, sig=5.8e7, mur=1):
    return math.sqrt(PI * f * mur * MU0 / sig)


def t22_coax(p, grp):
    a, b, er, f, sig_d = p
    Lp = MU0 / (2 * PI) * math.log(b / a); Cp = 2 * PI * er * EPS0 / math.log(b / a)
    Rp = Rs(f) / (2 * PI) * (1 / a + 1 / b); Gp = 2 * PI * sig_d / math.log(b / a)
    NUM(S, "A19 Table 2-1 coax", "exam", "Table 2-1 (Lec 1110) / Example 5-8",
        T(r"A coax with copper conductors (σ_c = 5.8×10⁷ S/m), $a=<<a>>$ mm, $b=<<b>>$ mm, insulator $\varepsilon_r=<<er>>$, σ = <<s>> S/m, at f = <<f>> Hz. Find R′, L′, G′, C′.", a=a * 1e3, b=b * 1e3, er=er, s=sig_d, f=f),
        [("R'", Rp, "Ω/m"), ("L'", Lp, "H/m"), ("G'", Gp, "S/m", 1e-15), ("C'", Cp, "F/m")],
        [r"Table 2-1 coax: $R'=\frac{R_s}{2\pi}(\frac1a+\frac1b)$, $L'=\frac{\mu}{2\pi}\ln\frac ba$, $G'=\frac{2\pi\sigma}{\ln(b/a)}$, $C'=\frac{2\pi\varepsilon}{\ln(b/a)}$.", r"$R_s=\sqrt{\pi f\mu_c/\sigma_c}$."],
        T(r"$R_s=<<Rs>>$ Ω; R′ = <<R>> Ω/m, L′ = <<L>> H/m, G′ = <<G>> S/m, C′ = <<C>> F/m.", Rs=Rs(f), R=Rp, L=Lp, G=Gp, C=Cp), group=grp)


variants("2-2-coax", [(0.5e-3, 1.75e-3, 2.25, 1e9, 1e-6), (1e-3, 4e-3, 2.1, 500e6, 0.0), (5e-2, 10e-2, 1, 100e6, 0.0)], t22_coax)


def t22_pp(p, grp):
    f, w, h, er = p
    rs = Rs(f)
    NUM(S, "A19 parallel plate", "exam", "modeled on HW9 2.4 (HW9 sol p1–2)",
        T(r"A parallel-plate line: copper strips $w=<<w>>$ cm wide, separated by $h=<<h>>$ cm of lossless dielectric with $\varepsilon_r=<<er>>$, at <<f>> Hz. Find $R_s$, R′, L′, C′.", w=w * 100, h=h * 100, er=er, f=f),
        [("R_s", rs, "Ω"), ("R'", 2 * rs / w, "Ω/m"), ("L'", MU0 * h / w, "H/m"), ("C'", er * EPS0 * w / h, "F/m")],
        [r"$R_s=\sqrt{\pi f\mu_c/\sigma_c}$ with σ_c = 5.8×10⁷.", r"Table 2-1: $R'=2R_s/w$, $L'=\mu h/w$, $C'=\varepsilon w/h$, G′ = 0 (lossless)."],
        T(r"$R_s=<<a>>$ Ω, R′ = <<b>> Ω/m, L′ = <<c>> H/m, C′ = <<d>> F/m.", a=rs, b=2 * rs / w, c=MU0 * h / w, d=er * EPS0 * w / h), group=grp)


variants("2-2-pp", [(1e9, 0.012, 0.0015, 2.6), (500e6, 0.02, 0.002, 4), (2e9, 0.005, 0.001, 2.2)], t22_pp)


def t22_two(p, grp):
    D, a, er = p          # D = centre spacing, a = wire radius; the sheet uses d = 2a (DIAMETER)
    dd = 2 * a
    k = math.log(D / dd + math.sqrt((D / dd) ** 2 - 1))
    # independent check against the radius form used in HW7 5.37 derivations: arccosh(D/2a)
    assert abs(k - math.acosh(D / (2 * a))) < 1e-12
    NUM(S, "A19 two-wire", "exam", "Table 2-1 (two-wire) on Final_equation_sheet.pdf",
        T(r"A two-wire line: wire diameter $d=<<d>>$ mm, center-to-center spacing $D=<<D>>$ mm, in a medium with $\varepsilon_r=<<er>>$. Using Table 2-1, find L′ and C′.", d=dd * 1e3, D=D * 1e3, er=er),
        [("L'", MU0 / PI * k, "H/m"), ("C'", PI * er * EPS0 / k, "F/m")],
        [r"Table 2-1 (sheet): $L'=\frac{\mu}{\pi}\ln\left[\frac Dd+\sqrt{(\frac Dd)^2-1}\right]$, $C'=\frac{\pi\varepsilon}{\ln[\cdots]}$, with d the wire DIAMETER.", r"Check: $L'C'=\mu\varepsilon$."],
        T(r"$D/d=<<r>>$, $\ln[\cdot]=<<k>>$; L′ = <<L>> H/m, C′ = <<C>> F/m; L′C′ = <<p>> = με ✓.", r=D / dd, k=k, L=MU0 / PI * k, C=PI * er * EPS0 / k, p=MU0 / PI * k * PI * er * EPS0 / k), group=grp)


variants("2-2-two", [(10e-3, 1e-3, 1), (20e-3, 0.5e-3, 2.25), (6e-3, 1e-3, 1)], t22_two)


def t22_rs(p, grp):
    f, sig = p
    NUM(S, "A19 surface resistance", "basic", "sheet", T(r"Find the surface resistance $R_s$ of a conductor with σ = <<s>> S/m (μ = μ₀) at f = <<f>> Hz.", s=sig, f=f),
        [("R_s", Rs(f, sig), "Ω")], [r"$R_s=\sqrt{\pi f\mu_c/\sigma_c}$.", "Units: Ω (per square)."], T(r"$R_s=<<R>>$ Ω.", R=Rs(f, sig)), group=grp)


variants("2-2-rs", [(1e9, 5.8e7), (100e6, 3.5e7), (10e9, 6.2e7)], t22_rs)


def t22_LC(p, grp):
    Cp, er = p
    Lp = MU0 * er * EPS0 / Cp
    NUM(S, "A19 L′C′ = με", "intermediate", "sheet (TEM relations)",
        T(r"A TEM line has $C'=<<C>>$ F/m and a non-magnetic dielectric with $\varepsilon_r=<<er>>$. Find L′.", C=Cp, er=er),
        [("L'", Lp, "H/m")], [r"For any TEM line $L'C'=\mu\varepsilon$.", r"$L'=\mu_0\varepsilon_r\varepsilon_0/C'$."], T(r"$L'=<<L>>$ H/m.", L=Lp), group=grp)


variants("2-2-LC", [(100e-12, 2.25), (10e-12, 4), (67e-12, 1)], t22_LC)


def t22_G(p, grp):
    Cp, sig, er = p
    Gp = sig * Cp / (er * EPS0)
    NUM(S, "A19 G′/C′ = σ/ε", "exam", "sheet (TEM relations)",
        T(r"A TEM line has $C'=<<C>>$ F/m; its dielectric has $\varepsilon_r=<<er>>$ and σ = <<s>> S/m. Find G′.", C=Cp, er=er, s=sig),
        [("G'", Gp, "S/m")], [r"$G'/C'=\sigma/\varepsilon$.", r"$G'=\sigma C'/(\varepsilon_r\varepsilon_0)$."], T(r"$G'=<<G>>$ S/m.", G=Gp), group=grp)


variants("2-2-G", [(100e-12, 1e-4, 2.25), (50e-12, 2e-3, 4)], t22_G)

MC(S, "A19 meaning R′", "basic", "Lec 1110", "In the lumped-element model, R′ represents:",
   ["ohmic loss in both conductors, per unit length", "dielectric leakage", "stored magnetic energy", "stored electric energy"], 0,
   ["Correct.", "That's G′.", "That's L′.", "That's C′."], ["Series element, conductors.", "Ω/m."], "R′ = conductor loss (both conductors).")
MC(S, "A19 meaning G′", "basic", "Lec 1110", "G′ in the lumped model accounts for:",
   ["leakage current through the insulating material", "conductor resistance", "radiation", "inductance of the wires"], 0,
   ["Correct (shunt).", "R′.", "Not modeled.", "L′."], ["Shunt element.", "Between the conductors."], "G′ = dielectric conductance.")
MC(S, "A19 table columns", "exam", "Table 2-1 on Final_equation_sheet.pdf",
   "FIND THE ERROR: wires of RADIUS 1 mm, 10 mm apart (centre to centre). A student evaluates the sheet's two-wire Table 2-1 entries with D/d = 10/1 = 10.",
   ["On the sheet d is the wire DIAMETER (2 mm), so D/d = 5", "That is correct", "D/d should be 1/10", "D should be the gap between surfaces, 8 mm"], 0,
   ["Correct: D/d = 10/2 = 5, so ln[5 + √24] = 2.29, not ln[10 + √99] = 2.99.", "Radius ≠ diameter.", "Inverted.", "D is centre-to-centre."],
   ["Read the column heading of Table 2-1 on the sheet: D and d.", "d = 2 × radius."], r"$D/d=5$, $L'=\frac{\mu}{\pi}\ln(5+\sqrt{24})=0.917\ \mu$H/m.", qtype="error")
MC(S, "A19 units", "basic", "Table 2-1", "The units of C′ are:", ["F/m", "F", "F·m", "S/m"], 0, ["Correct.", "Per unit length!", "No.", "That's G′."], ["Primed = per length.", "C/length."], "F/m.")
MC(S, "A19 lossless", "intermediate", "Lec 1110", "A lossless line has:", ["R′ = 0 and G′ = 0", "L′ = 0 and C′ = 0", "R′ = 0 only", "G′ = 0 only"], 0,
   ["Correct.", "Then nothing propagates.", "Also need G′ = 0.", "Also need R′ = 0."], ["Two loss elements.", "Series and shunt."], "R′ = G′ = 0.")

# =============================================================== 2-3
S = "2-3"


def gamma_Z0(R, L, G, C, f):
    w = 2 * PI * f
    zs = R + 1j * w * L; ys = G + 1j * w * C
    gm = cmath.sqrt(zs * ys); Z0 = cmath.sqrt(zs / ys)
    return gm, Z0


def t23_gamma(p, grp):
    R, L, G, C, f = p
    gm, Z0 = gamma_Z0(R, L, G, C, f)
    NUM(S, "A19 γ and Z₀ (lossy)", "exam", "modeled on HW9 2.5 / Exercise 2-4",
        T(r"A line has R′ = <<R>> Ω/m, L′ = <<L>> H/m, G′ = <<G>> S/m, C′ = <<C>> F/m at f = <<f>> Hz. Find α, β, and $Z_0$ (real and imaginary parts).", R=R, L=L, G=G, C=C, f=f),
        [("α", gm.real, "Np/m"), ("β", gm.imag, "rad/m"), ("Re Z0", Z0.real, "Ω"), ("Im Z0", Z0.imag, "Ω", 0.05 * abs(Z0))],
        [r"$\gamma=\sqrt{(R'+j\omega L')(G'+j\omega C')}$; $Z_0=\sqrt{\frac{R'+j\omega L'}{G'+j\omega C'}}$.", "Complex square root: root the magnitude, halve the angle."],
        T(r"$R'+j\omega L'=<<zs>>$, $G'+j\omega C'=<<ys>>$; γ = <<g>>, $Z_0=<<Z>>$ Ω.", zs=R + 2j * PI * f * L, ys=G + 2j * PI * f * C, g=gm, Z=Z0), group=grp)


variants("2-3-gamma", [(1, 167e-9, 0, 172e-12, 1e9), (0.404e-3, 2e-6, 0, 5.56e-12, 5e3), (0.5, 250e-9, 1e-4, 100e-12, 100e6), (2, 400e-9, 1e-5, 40e-12, 10e6)], t23_gamma)


def t23_lowloss(p, grp):
    R, G, Z0 = p
    a = R / (2 * Z0) + G * Z0 / 2
    NUM(S, "A19 low-loss α", "intermediate", "HW9 2.5 check",
        T(r"A low-loss line has $Z_0\approx<<Z0>>$ Ω, R′ = <<R>> Ω/m, G′ = <<G>> S/m. Estimate α.", Z0=Z0, R=R, G=G),
        [("α", a, "Np/m")], [r"$\alpha\approx\frac{R'}{2Z_0}+\frac{G'Z_0}{2}$.", "Both terms add."], T(r"$\alpha\approx<<a>>$ Np/m.", a=a), group=grp)


variants("2-3-lowloss", [(1, 0, 31.2), (0.5, 2e-4, 50), (0.1, 1e-5, 75)], t23_lowloss)


def t23_att(p, grp):
    V0, al, z = p
    NUM(S, "A19 attenuation", "intermediate", "Lec 1117 s2",
        T(r"The incident wave $v^+=<<V0>>e^{-<<al>>z}\cos(\omega t-\beta z)$ V. Find its amplitude at z = <<z>> m and the attenuation in dB over that distance.", V0=V0, al=al, z=z),
        [("amp", V0 * math.exp(-al * z), "V"), ("dB", 8.686 * al * z, "dB")],
        [r"Amplitude $V_0e^{-\alpha z}$.", r"dB loss $=20\log_{10}e^{\alpha z}=8.686\,\alpha z$."],
        T(r"Amplitude $=<<a>>$ V; loss $=<<d>>$ dB.", a=V0 * math.exp(-al * z), d=8.686 * al * z), group=grp)


variants("2-3-att", [(10, 0.016, 50), (5, 0.1, 3), (1, 0.002, 1000)], t23_att)

MC(S, "A19 telegrapher", "exam", "Lec 1110", "The phasor telegrapher's equations are:",
   [r"$-\frac{d\tilde V}{dz}=(R'+j\omega L')\tilde I$, $-\frac{d\tilde I}{dz}=(G'+j\omega C')\tilde V$", r"$\frac{d\tilde V}{dz}=(R'+j\omega L')\tilde I$, $\frac{d\tilde I}{dz}=(G'+j\omega C')\tilde V$",
    r"$-\frac{d\tilde V}{dz}=(G'+j\omega C')\tilde I$, $-\frac{d\tilde I}{dz}=(R'+j\omega L')\tilde V$", r"$-\frac{d\tilde V}{dz}=(R'+j\omega C')\tilde I$, $-\frac{d\tilde I}{dz}=(G'+j\omega L')\tilde V$"], 0,
   ["Correct (KVL and KCL on Δz).", "Missing minus signs (voltage DROPS along z).", "Series and shunt swapped.", "L′ and C′ swapped."], ["KVL: series elements R′, L′.", "KCL: shunt elements G′, C′."], "Correct pair from KVL/KCL.")
MC(S, "A19 γ", "basic", "sheet", r"The propagation constant is:", [r"$\gamma=\sqrt{(R'+j\omega L')(G'+j\omega C')}$", r"$\gamma=\sqrt{\frac{R'+j\omega L'}{G'+j\omega C'}}$", r"$\gamma=\omega\sqrt{L'C'}$ always", r"$\gamma=R'/2Z_0$"], 0,
   ["Correct (sheet).", "That's Z₀.", "Only the lossless β.", "Low-loss α only."], ["Product, not ratio.", "On the sheet."], r"$\gamma=\alpha+j\beta=\sqrt{(R'+j\omega L')(G'+j\omega C')}$.")
MC(S, "A19 current sign", "exam", "Lec 1117 s2", r"In $\tilde I(z)=\frac{V_0^+}{Z_0}e^{-\gamma z}-\frac{V_0^-}{Z_0}e^{\gamma z}$, the minus sign on the reflected term is there because:",
   ["the reflected wave travels in −z, so its current flows opposite to its voltage's sense", "Z₀ is negative for reflected waves", "it is a typo", "the load absorbs it"], 0,
   ["Correct — it's why current and voltage standing waves are offset by λ/4.", "Z₀ is the same.", "No.", "No."], ["Derive Ĩ from the telegrapher's equation.", r"$\tilde I=-\frac{1}{R'+j\omega L'}\frac{d\tilde V}{dz}$."], "From differentiating e^{+γz}.")
MC(S, "A19 wave eq", "intermediate", "Lec 1110", r"Combining the telegrapher's equations gives:", [r"$\frac{d^2\tilde V}{dz^2}-\gamma^2\tilde V=0$", r"$\frac{d^2\tilde V}{dz^2}+\gamma^2\tilde V=0$", r"$\frac{d\tilde V}{dz}-\gamma\tilde V=0$", r"$\nabla^2\tilde V=\rho/\varepsilon$"], 0,
   ["Correct.", "Sign (that would be for γ → jβ written as β²).", "First-order only gives one wave.", "Poisson."], ["Differentiate the first, substitute the second.", r"$\gamma^2=(R'+j\omega L')(G'+j\omega C')$."], r"$\tilde V''=\gamma^2\tilde V$.")
MC(S, "A19 general solution", "basic", "sheet", r"The term $V_0^-e^{\gamma z}$ in $\tilde V(z)$ represents:", ["the reflected wave traveling in −z", "the incident wave", "a dc offset", "the generator voltage"], 0,
   ["Correct.", "That's $V_0^+e^{-\\gamma z}$.", "No.", "No."], ["Which way does $e^{+\\gamma z}$ grow?", "Direction rule."], "Wave toward the generator.")
MC(S, "A19 Z0 lossy error", "exam", "Lec 1110 / HW9 2.5", r"FIND THE ERROR: “For R′ = 1 Ω/m, L′ = 167 nH/m, C′ = 172 pF/m at 1 GHz: $Z_0=\sqrt{L'/C'}$ exactly.”",
   ["Only approximate — the exact Z₀ uses (R′+jωL′)/(G′+jωC′); here ωL′ ≫ R′ so it's close (≈31.2 Ω)", "It is exact", "Z₀ = L′/C′", "Z₀ = √(R′/G′)"], 0,
   ["Correct.", "Exact only if R′ = G′ = 0.", "Missing the root.", "Only at dc."], ["Is the line lossless?", "Compare R′ to ωL′."], "Approximation valid when R′ ≪ ωL′.", qtype="error")
MC(S, "A19 time-domain", "intermediate", "Lec 1117 s2", r"The incident voltage $V_0^+e^{-\gamma z}$ with $V_0^+=|V_0^+|e^{j\phi^+}$ in the time domain is:",
   [r"$|V_0^+|e^{-\alpha z}\cos(\omega t-\beta z+\phi^+)$", r"$|V_0^+|e^{\alpha z}\cos(\omega t-\beta z+\phi^+)$", r"$|V_0^+|e^{-\alpha z}\cos(\omega t+\beta z+\phi^+)$", r"$|V_0^+|\cos(\omega t-\gamma z)$"], 0,
   ["Correct.", "Would grow.", "Wrong direction.", "γ is complex."], [r"$\mathrm{Re}\{V_0^+e^{-\alpha z}e^{-j\beta z}e^{j\omega t}\}$.", "Split γ = α + jβ."], "Decaying +z wave.")

def t23_inv(p, grp):
    al, be, Z0, f = p
    gm = al + 1j * be
    w = 2 * PI * f
    zs = gm * Z0; ys = gm / Z0
    g2, Z2 = gamma_Z0(zs.real, zs.imag / w, ys.real, ys.imag / w, f)
    assert abs(g2 - gm) < 1e-9 * abs(gm) and abs(Z2 - Z0) < 1e-9 * abs(Z0)
    NUM(S, "A19 line parameters from γ, Z₀", "exam", "Ulaby 2-3 (inverse of HW9 2.5)",
        T(r"A line at f = <<f>> Hz has γ = <<a>> + j<<b>> m⁻¹ and $Z_0=<<Z>>$ Ω. Find R′, L′, G′, C′.", f=f, a=al, b=be, Z=Z0),
        [("R'", zs.real, "Ω/m"), ("L'", zs.imag / w, "H/m"), ("G'", ys.real, "S/m", 1e-12), ("C'", ys.imag / w, "F/m")],
        [r"$\gamma Z_0=R'+j\omega L'$ and $\gamma/Z_0=G'+j\omega C'$.", "Split each product into real and imaginary parts."],
        T(r"$\gamma Z_0=<<zs>>$ ⇒ R′ = <<R>>, L′ = <<L>>; $\gamma/Z_0=<<ys>>$ ⇒ G′ = <<G>>, C′ = <<C>>.", zs=zs, R=zs.real, L=zs.imag / w, ys=ys, G=ys.real, C=ys.imag / w), group=grp)


variants("2-3-inv", [(0.02, 20, 50, 700e6), (0.01, 33.67, 31.2 - 0.3j, 1e9), (0.005, 2.1, 75, 100e6)], t23_inv)

MC(S, "A19 γZ₀", "exam", "Ulaby 2-3", r"For any line, the product $\gamma Z_0$ equals:", [r"$R'+j\omega L'$", r"$G'+j\omega C'$", r"$\sqrt{L'C'}$", r"$\alpha Z_0$"], 0,
   [r"Correct: $\sqrt{zy}\sqrt{z/y}=z$.", "That's γ/Z₀.", "No.", "No."], [r"Write γ = √(zy), Z₀ = √(z/y).", "Multiply."], r"$\gamma Z_0=R'+j\omega L'$.")


# =============================================================== 2-4
S = "2-4"


def t24_lossless(p, grp):
    L, C, f = p
    b = 2 * PI * f * math.sqrt(L * C)
    NUM(S, "A19 lossless params", "intermediate", "sheet",
        T(r"A lossless line has L′ = <<L>> H/m and C′ = <<C>> F/m. At f = <<f>> Hz find β, $u_p$, $Z_0$ and λ.", L=L, C=C, f=f),
        [("β", b, "rad/m"), ("u_p", 1 / math.sqrt(L * C), "m/s"), ("Z0", math.sqrt(L / C), "Ω"), ("λ", 2 * PI / b, "m")],
        [r"$\beta=\omega\sqrt{L'C'}$, $u_p=1/\sqrt{L'C'}$.", r"$Z_0=\sqrt{L'/C'}$, λ = 2π/β."],
        T(r"β = <<b>> rad/m, $u_p$ = <<u>> m/s, $Z_0$ = <<Z>> Ω, λ = <<l>> m.", b=b, u=1 / math.sqrt(L * C), Z=math.sqrt(L / C), l=2 * PI / b), group=grp)


variants("2-4-lossless", [(250e-9, 100e-12, 100e6), (0.5e-6, 50e-12, 1e9), (400e-9, 64e-12, 10e6), (1.2e-6, 12e-12, 300e6)], t24_lossless)


def t24_coaxdesign(p, grp):
    Z0, er, a = p
    b = a * math.exp(Z0 * math.sqrt(er) / 60)
    NUM(S, "A19 coax design", "exam", "HW10 2.18",
        T(r"Design an air-or-dielectric coax: $Z_0=<<Z0>>$ Ω, $\varepsilon_r=<<er>>$, inner radius $a=<<a>>$ mm. Find b and $u_p$.", Z0=Z0, er=er, a=a * 1e3),
        [("b", b, "m"), ("u_p", C0 / math.sqrt(er), "m/s")],
        [r"$Z_0=\frac{60}{\sqrt{\varepsilon_r}}\ln\frac ba$.", r"$b=a\,e^{Z_0\sqrt{\varepsilon_r}/60}$; $u_p=c/\sqrt{\varepsilon_r}$."],
        T(r"$b=<<a>>\,e^{<<x>>}=<<b>>$ m; $u_p=<<u>>$ m/s.", a=a, x=Z0 * math.sqrt(er) / 60, b=b, u=C0 / math.sqrt(er)), group=grp)


variants("2-4-coaxdesign", [(50, 2.25, 1.2e-3), (75, 2.1, 0.5e-3), (50, 1, 2e-3)], t24_coaxdesign)


def t24_er(p, grp):
    lam, f = p
    NUM(S, "A19 ε_r from λ", "basic", "Exercise 2-6 (Lec 1117 s13)",
        T(r"A lossless line has λ = <<l>> m at f = <<f>> Hz (μ_r = 1). Find $\varepsilon_r$.", l=lam, f=f),
        [("ε_r", (C0 / (lam * f)) ** 2, "")], [r"$\lambda=\frac{c}{f\sqrt{\varepsilon_r}}$.", r"$\varepsilon_r=(c/\lambda f)^2$."], T(r"$\varepsilon_r=<<e>>$.", e=(C0 / (lam * f)) ** 2), group=grp)


variants("2-4-er", [(0.207, 1e9), (1.5, 100e6), (0.05, 3e9)], t24_er)


def t24_ex27(p, grp):
    er, Cp = p
    up = C0 / math.sqrt(er); Lp = 1 / (up**2 * Cp)
    NUM(S, "A19 from ε_r and C′", "exam", "Exercise 2-7 (Lec 1117 s14)",
        T(r"A lossless line has $\varepsilon_r=<<er>>$ and C′ = <<C>> F/m. Find $u_p$, L′ and $Z_0$.", er=er, C=Cp),
        [("u_p", up, "m/s"), ("L'", Lp, "H/m"), ("Z0", math.sqrt(Lp / Cp), "Ω")],
        [r"$u_p=c/\sqrt{\varepsilon_r}=1/\sqrt{L'C'}$.", r"$L'=1/(u_p^2C')$, $Z_0=\sqrt{L'/C'}=1/(u_pC')$."],
        T(r"$u_p=<<u>>$, L′ = <<L>> H/m, $Z_0=<<Z>>$ Ω.", u=up, L=Lp, Z=math.sqrt(Lp / Cp)), group=grp)


variants("2-4-ex27", [(4, 10e-12), (2.25, 100e-12), (1, 66.7e-12)], t24_ex27)


def t24_coaxZ(p, grp):
    a, b, er = p
    NUM(S, "A19 coax Z₀", "intermediate", "Table 2-1 / memorize", T(r"Find $Z_0$ of a coax with a = <<a>> mm, b = <<b>> mm, $\varepsilon_r=<<er>>$.", a=a, b=b, er=er),
        [("Z0", 60 / math.sqrt(er) * math.log(b / a), "Ω")], [r"$Z_0=\frac{60}{\sqrt{\varepsilon_r}}\ln\frac ba$.", "Only the ratio b/a matters."],
        T(r"$Z_0=<<Z>>$ Ω.", Z=60 / math.sqrt(er) * math.log(b / a)), group=grp)


variants("2-4-coaxZ", [(0.5, 1.75, 2.25), (1, 3.5, 1), (0.4, 2.0, 2.1)], t24_coaxZ)


def t24_LCfromZ(p, grp):
    Z0, b, f = p
    w = 2 * PI * f
    NUM(S, "A19 L′, C′ from Z₀ and β", "exam", "Example 2-1 (Lec 1112 s2)",
        T(r"A lossless line has $Z_0=<<Z0>>$ Ω and β = <<b>> rad/m at <<f>> Hz. Find L′ and C′.", Z0=Z0, b=b, f=f),
        [("L'", b * Z0 / w, "H/m"), ("C'", b / (w * Z0), "F/m")],
        [r"$\beta=\omega\sqrt{L'C'}$ and $Z_0=\sqrt{L'/C'}$.", r"Multiply/divide: $L'=\beta Z_0/\omega$, $C'=\beta/(\omega Z_0)$."],
        T(r"L′ = <<L>> H/m, C′ = <<C>> F/m.", L=b * Z0 / w, C=b / (w * Z0)), group=grp)


variants("2-4-LCfromZ", [(50, 20, 700e6), (75, 30, 1e9), (100, 2.1, 50e6)], t24_LCfromZ)

MC(S, "A19 u_p iClicker", "exam", "Lec 1117 s1 iClicker", r"On a TL, $v(z,t)=Ae^{-Bz}\cos(Ct-Dz+E)$. The phase velocity is:", ["C/D", "D/C", "B/D", "C/B"], 0,
   ["Correct: ω/β.", "Inverted.", "No.", "B is α."], ["Identify ω and β.", "u_p = ω/β."], r"$u_p=C/D$.")
MC(S, "A19 εr effect", "intermediate", "sheet", r"Replacing a coax's air dielectric with $\varepsilon_r=4$ (same a, b):",
   ["halves u_p and halves Z₀", "halves u_p and doubles Z₀", "doubles u_p", "leaves Z₀ unchanged"], 0,
   [r"Correct: both ∝ $1/\sqrt{\varepsilon_r}$.", "Z₀ also drops.", "u_p drops.", r"$Z_0\propto1/\sqrt{\varepsilon_r}$."], [r"$u_p=c/\sqrt{\varepsilon_r}$.", r"$Z_0=\frac{60}{\sqrt{\varepsilon_r}}\ln\frac ba$."], "Both halve.")
MC(S, "A19 lossless Z0", "basic", "sheet", "On a lossless line Z₀ is:", ["real", "purely imaginary", "zero", "frequency-dependent"], 0,
   [r"Correct: $\sqrt{L'/C'}$.", "No.", "No.", "No ω in √(L′/C′)."], ["Set R′ = G′ = 0.", "ω cancels."], r"$Z_0=\sqrt{L'/C'}$, real.")
MC(S, "A19 λ on line", "exam", "sheet", "FIND THE ERROR: “At 1 GHz on a polyethylene (ε_r = 2.25) line, λ = c/f = 30 cm.”",
   ["λ on the line is 30/1.5 = 20 cm", "Correct", "λ = 30 × 1.5 = 45 cm", "λ = 30/2.25 = 13.3 cm"], 0,
   [r"Correct: $\lambda=\lambda_0/\sqrt{\varepsilon_r}$.", "That's free space.", "Wrong direction.", "Use the square root."], ["u_p is lower in the dielectric.", r"$\lambda=u_p/f$."], "20 cm.", qtype="error")
MC(S, "A19 Z0 ratio", "basic", "Table 2-1", "Doubling both a and b of a coax:", ["leaves Z₀ unchanged", "doubles Z₀", "halves Z₀", "quadruples Z₀"], 0,
   ["Correct — only ln(b/a).", "No.", "No.", "No."], ["What does Z₀ depend on?", "b/a."], "Unchanged.")

# =============================================================== 2-6
S = "2-6"


def t26_A(p, grp):
    Z0, ZL = p
    G = gamma_load(ZL, Z0); dmx, dmn = dmax_dmin(G)
    NUM(S, "A20 recipe A", "exam", "Recipe A (Exercise 2-13 / G15)",
        T(r"A lossless $Z_0=<<Z0>>$ Ω line is terminated in $Z_L=<<ZL>>$ Ω. Find |Γ|, θ_r (degrees, −180° to 180°), S, and the first $d_{\max}/\lambda$ and $d_{\min}/\lambda$ from the load.", Z0=Z0, ZL=ZL),
        [("|Γ|", abs(G), ""), ("θ_r", deg(G), "°", ANG), ("S", swr(G), ""), ("d_max/λ", dmx, "", 0.002), ("d_min/λ", dmn, "", 0.002)],
        [r"$\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}$ — numerator and denominator in polar form; $S=\frac{1+|\Gamma|}{1-|\Gamma|}$.", r"$d_{\max}=\theta_r\lambda/4\pi$ with θ_r in [0, 2π); $d_{\min}=d_{\max}\pm\lambda/4$."],
        T(r"$\Gamma=\frac{<<n>>}{<<d>>}=<<G>>$; S = <<S>>; θ_r → <<t>>° in [0, 360°): $d_{\max}=<<a>>\lambda$, $d_{\min}=<<b>>\lambda$.", n=ZL - Z0, d=ZL + Z0, G=polstr(G), S=swr(G), t=f"{deg(G)%360:.1f}", a=dmx, b=dmn), group=grp)


variants("2-6-A", [(75, 30 + 40j), (140, 280 + 182j), (50, 30 - 200j), (100, 25 + 50j), (50, 100 - 50j), (300, 600 + 628.3j)], t26_A)


def t26_elem(p, grp):
    Z0, R, kind, val, f = p
    w = 2 * PI * f
    ZL = R + (1j * w * val if kind == "L" else 1 / (1j * w * val))
    G = gamma_load(ZL, Z0)
    NUM(S, "A20 element load", "exam", "Example 2-3 (Lec 1117 s16) / HW10 2.20",
        T(r"A $Z_0=<<Z0>>$ Ω line is terminated by R = <<R>> Ω in series with <<k>> = <<v>> <<u>> at f = <<f>> Hz. Find $Z_L$ (Re, Im), |Γ|, θ_r and S.", Z0=Z0, R=R, k=kind, v=val, u="H" if kind == "L" else "F", f=f),
        [("Re Z_L", ZL.real, "Ω"), ("Im Z_L", ZL.imag, "Ω"), ("|Γ|", abs(G), ""), ("θ_r", deg(G), "°", ANG), ("S", swr(G), "")],
        [r"$Z_L=R+j\omega L$ or $R-j/(\omega C)$.", r"Then Recipe A: $\Gamma=(Z_L-Z_0)/(Z_L+Z_0)$."],
        T(r"$Z_L=<<Z>>$ Ω; Γ = <<G>>; S = <<S>>.", Z=ZL, G=polstr(G), S=swr(G)), group=grp)


variants("2-6-elem", [(100, 50, "C", 10e-12, 100e6), (300, 600, "L", 2e-5, 5e6), (50, 25, "L", 10e-9, 500e6), (75, 100, "C", 5e-12, 300e6)], t26_elem)


def t26_B(p, grp):
    Z0, ZL, lam = p
    G = gamma_load(ZL, Z0); dmx, dmn = dmax_dmin(G, lam)
    Sv = swr(G)
    NUM(S, "A20 recipe B (slotted line)", "exam", "Example 2-6 (Lec 1119 s14–15) / HW10 2.22",
        T(r"On a $Z_0=<<Z0>>$ Ω slotted line, S = <<S>>, adjacent voltage minima are <<sp>> cm apart, and the first minimum is <<dm>> cm from the load. Find $Z_L$.", Z0=Z0, S=Sv, sp=lam / 2 * 100, dm=dmn * 100),
        [("Re Z_L", ZL.real, "Ω"), ("Im Z_L", ZL.imag, "Ω", 0.02 * abs(ZL))],
        [r"λ = 2 × spacing; $|\Gamma|=\frac{S-1}{S+1}$; $\theta_r=\frac{4\pi d_{\min}}{\lambda}-\pi$.", r"$Z_L=Z_0\frac{1+\Gamma}{1-\Gamma}$."],
        T(r"λ = <<lam>> m, |Γ| = <<m>>, θ_r = <<t>>°; $Z_L=<<Z>>$ Ω.", lam=lam, m=abs(G), t=f"{math.degrees(4*PI*dmn/lam - PI):.1f}", Z=ZL), group=grp)


variants("2-6-B", [(50, 85 - 67j, 0.6), (50, 67 - 16.4j, 0.2), (75, 40 + 30j, 0.4), (100, 150 + 80j, 0.8)], t26_B)


def t26_res(p, grp):
    Z0, Sv = p
    NUM(S, "A20 resistive load from S", "intermediate", "HW10 2.24",
        T(r"A resistive load on a $Z_0=<<Z0>>$ Ω line produces S = <<S>>. Find the two possible values of $R_L$ (larger first).", Z0=Z0, S=Sv),
        [("R_L (big)", Sv * Z0, "Ω"), ("R_L (small)", Z0 / Sv, "Ω")],
        [r"Resistive ⇒ Γ is real: $\Gamma=\pm\frac{S-1}{S+1}$.", r"Γ > 0 ⇒ $R_L=SZ_0$; Γ < 0 ⇒ $R_L=Z_0/S$."],
        T(r"$R_L=SZ_0=<<a>>$ Ω or $Z_0/S=<<b>>$ Ω.", a=Sv * Z0, b=Z0 / Sv), group=grp)


variants("2-6-res", [(50, 3), (75, 2.5), (300, 1.5)], t26_res)


def t26_vmax(p, grp):
    V0, Gm = p
    NUM(S, "A20 Vmax/Vmin", "basic", "Lec 1119", T(r"$|V_0^+|=<<V>>$ V and |Γ| = <<G>>. Find $|V|_{\max}$, $|V|_{\min}$ and S.", V=V0, G=Gm),
        [("Vmax", V0 * (1 + Gm), "V"), ("Vmin", V0 * (1 - Gm), "V"), ("S", (1 + Gm) / (1 - Gm), "")],
        [r"$|V|_{\max}=|V_0^+|(1+|\Gamma|)$, $|V|_{\min}=|V_0^+|(1-|\Gamma|)$.", r"S = Vmax/Vmin."],
        T(r"$V_{\max}=<<a>>$ V, $V_{\min}=<<b>>$ V, S = <<s>>.", a=V0 * (1 + Gm), b=V0 * (1 - Gm), s=(1 + Gm) / (1 - Gm)), group=grp)


variants("2-6-vmax", [(10, 0.5), (2.5, 0.62), (100, 0.2)], t26_vmax)


def t26_zl(p, grp):
    G = p
    z = z_from_gamma(G)
    NUM(S, "A20 z_L from Γ", "intermediate", "Exercise 2-10 / HW11 2.49",
        T(r"Γ = <<G>> at the load. Find the normalized load impedance $z_L$.", G=G),
        [("Re z_L", z.real, "", 0.01), ("Im z_L", z.imag, "", 0.01)], [r"$z_L=\frac{1+\Gamma}{1-\Gamma}$.", "Do the complex division carefully."],
        T(r"$z_L=\frac{<<n>>}{<<d>>}=<<z>>$.", n=1 + G, d=1 - G, z=z), group=grp)


variants("2-6-zl", [(0.6 - 0.3j), (0.5 * cmath.exp(1j * PI / 3)), (-0.2 + 0.4j)], t26_zl)


def t26_vd(p, grp):
    V0, Z0, ZL, dl = p
    G = gamma_load(ZL, Z0)
    V = abs(V0) * math.sqrt(1 + abs(G) ** 2 + 2 * abs(G) * math.cos(4 * PI * dl - cmath.phase(G)))
    Vchk = abs(V0 * (cmath.exp(2j * PI * dl) + G * cmath.exp(-2j * PI * dl)))
    assert abs(V - Vchk) < 1e-9
    NUM(S, "A20 |V(d)|", "exam", "Lec 1119 (standing-wave formula)",
        T(r"$|V_0^+|=<<V>>$ V on a $Z_0=<<Z0>>$ Ω line with $Z_L=<<ZL>>$ Ω. Find $|\tilde V(d)|$ at d = <<d>>λ.", V=V0, Z0=Z0, ZL=ZL, d=dl),
        [("|V(d)|", V, "V")],
        [r"$|\tilde V(d)|=|V_0^+|\sqrt{1+|\Gamma|^2+2|\Gamma|\cos(2\beta d-\theta_r)}$.", r"$2\beta d=4\pi d/\lambda$."],
        T(r"Γ = <<G>>; $2\beta d=<<a>>^\circ$; $|V|=<<V>>$ V.", G=polstr(G), a=f"{720*dl:.1f}", V=V), group=grp)


variants("2-6-vd", [(10, 50, 100 + 50j, 0.1), (5, 75, 30 - 40j, 0.3), (2, 50, 20j, 0.2)], t26_vd)

MC(S, "A20 special Γ", "basic", "Lec 1117", "A short-circuited load gives Γ =", ["−1", "+1", "0", "j"], 0,
   ["Correct: (0 − Z₀)/(0 + Z₀).", "That's open.", "That's matched.", "That's a reactance with z = j1."], [r"Set $Z_L=0$.", "Formula."], "Γ = −1.")
MC(S, "A20 special Γ", "basic", "Lec 1117", "An open-circuited load gives:", ["Γ = +1, S = ∞", "Γ = −1, S = ∞", "Γ = 0, S = 1", "Γ = +1, S = 1"], 0,
   ["Correct.", "That's a short.", "That's matched.", "|Γ| = 1 ⇒ S = ∞."], [r"$Z_L\to\infty$.", "S from |Γ|."], "Γ = 1, S = ∞.")
MC(S, "A20 reactive", "exam", "Exercise 2-9", r"A purely reactive load $Z_L=-j30$ on a 150 Ω line has:", ["|Γ| = 1", "|Γ| = 0.2", "|Γ| = 0", "|Γ| > 1"], 0,
   [r"Correct: $|-j30-150|=|-j30+150|$.", "Wrong — a reactance reflects everything.", "Only matched.", "Passive loads have |Γ| ≤ 1."], ["Compare |Z_L − Z₀| and |Z_L + Z₀|.", "They're conjugate-like."], r"$\Gamma=1\angle-157.4^\circ$.")
MC(S, "A20 spacing", "intermediate", "Lec 1119", "Adjacent voltage minima on a line are separated by:", ["λ/2", "λ", "λ/4", "2λ"], 0,
   ["Correct.", "No.", "That's max to min.", "No."], ["|V| depends on cos(2βd − θ).", "Period in d is π/β."], "λ/2.")
MC(S, "A20 current max", "exam", "Lec 1119", "Current maxima on a mismatched line occur:", ["at the voltage minima", "at the voltage maxima", "only at the load", "nowhere — |I| is constant"], 0,
   ["Correct — λ/4 offset (minus sign in Ĩ).", "Opposite.", "No.", "Only when matched."], [r"$\tilde I\propto e^{j\beta d}-\Gamma e^{-j\beta d}$.", "Sign flips the interference."], "I_max at V_min (HW10 2.20: I_max at d_min).")
MC(S, "A20 Γ sign", "exam", "sheet", r"FIND THE ERROR: a student uses $\Gamma=\frac{Z_0-Z_L}{Z_0+Z_L}$.",
   ["That's the negative of Γ (it's the current reflection coefficient) — use (Z_L − Z₀)/(Z_L + Z₀)", "Correct form", "Only wrong for complex loads", "Only the magnitude matters"], 0,
   ["Correct.", "Sign is wrong.", "Always wrong.", "θ_r matters for d_max, d_min."], ["Check a short: Γ should be −1.", "On the sheet."], r"$\Gamma=(Z_L-Z_0)/(Z_L+Z_0)$.", qtype="error")
MC(S, "A20 θ negative", "exam", "Exercise 2-12", r"FIND THE ERROR: Γ = 0.5∠−60°, λ = 24 cm, “$d_{\max}=\theta_r\lambda/4\pi=-4$ cm.”",
   ["Use θ_r = 300°: d_max = 10 cm (and d_min = 4 cm)", "Take |−4| = 4 cm as d_max", "d_max = 24 − 4 = 20 cm", "No error — maxima can be behind the load"], 0,
   ["Correct (Exercise 2-12).", "That's actually d_min, by coincidence of this case.", "Off by λ/2 logic.", "d is measured from the load toward the generator, must be ≥ 0."], ["θ_r must be in [0, 2π) — or, as the sheet writes it, keep θ_r < 0 and use n ≥ 1.", "Add 360° (equivalently add λ/2)."], r"$d_{\max}=300\cdot24/720=10$ cm. Sheet form: $d_{\max}=\theta_r\lambda/4\pi+n\lambda/2$ with n = 1 for θ_r < 0: −4 + 12 = 10 cm.", qtype="error")
MC(S, "A20 S range", "basic", "sheet", "The standing-wave ratio S lies in:", ["[1, ∞)", "[0, 1]", "[−1, 1]", "[0, ∞)"], 0, ["Correct.", "That's |Γ|.", "That's real Γ.", "S ≥ 1."], ["S = Vmax/Vmin.", "Vmax ≥ Vmin."], "1 ≤ S < ∞.")
MC(S, "A20 λ on line", "intermediate", "Lec 1119", r"FIND THE ERROR: on a line with $\varepsilon_r=2.25$, a student computes $d_{\max}$ using $\lambda_0=c/f$.",
   [r"Must use the λ ON the line: $\lambda=\lambda_0/\sqrt{\varepsilon_r}$", "That's correct", r"Should use $\lambda_0\sqrt{\varepsilon_r}$", "λ doesn't matter for d_max"], 0,
   ["Correct.", "No.", "Wrong direction.", "It does."], ["Where is the standing wave?", "On the line."], "λ on the line.", qtype="error")
MC(S, "A20 setup", "exam", "Lec 1117 s15", r"SETUP. At the load (z = 0), which boundary condition defines Γ?",
   [r"$V_0^++V_0^-=\frac{Z_L}{Z_0}(V_0^+-V_0^-)$", r"$V_0^+-V_0^-=\frac{Z_L}{Z_0}(V_0^++V_0^-)$", r"$V_0^+=Z_LI_0^+$", r"$V_0^-=0$"], 0,
   ["Correct: Ṽ(0) = Z_L Ĩ(0).", "Signs swapped.", "Ignores the reflection.", "Only if matched."], [r"$\tilde V(0)=V_0^++V_0^-$, $\tilde I(0)=(V_0^+-V_0^-)/Z_0$.", r"Set $\tilde V(0)=Z_L\tilde I(0)$."], r"Solve: $\Gamma=V_0^-/V_0^+=(Z_L-Z_0)/(Z_L+Z_0)$.", qtype="setup")

# =============================================================== 2-7
S = "2-7"


def t27_zin(p, grp):
    Z0, ZL, ll = p
    Z = zin(ZL, Z0, 2 * PI * ll)
    G = gamma_load(ZL, Z0)
    Zg = Z0 * (1 + G * cmath.exp(-4j * PI * ll)) / (1 - G * cmath.exp(-4j * PI * ll))
    assert abs(Z - Zg) < 1e-6 * max(1, abs(Z))
    NUM(S, "A20 Z_in", "exam" if ll > 0.25 else "intermediate", "HW10 2.28 / Example 2-7",
        T(r"Find $Z_{in}$ of a <<l>>λ section of lossless $Z_0=<<Z0>>$ Ω line terminated in $Z_L=<<ZL>>$ Ω.", l=ll, Z0=Z0, ZL=ZL),
        [("Re Z_in", Z.real, "Ω", 0.5), ("Im Z_in", Z.imag, "Ω", 0.5)],
        [r"$Z_{in}=Z_0\frac{Z_L+jZ_0\tan\beta l}{Z_0+jZ_L\tan\beta l}$, βl = 2π(l/λ).", r"Or the Γ form: $Z_{in}=Z_0\frac{1+\Gamma e^{-j2\beta l}}{1-\Gamma e^{-j2\beta l}}$."],
        T(r"βl = <<b>>°, tan βl = <<t>>; $Z_{in}=<<Z>>$ Ω.", b=f"{360*ll:.1f}", t=math.tan(2 * PI * ll), Z=Z), group=grp)


variants("2-7-zin", [(100, 60 + 30j, 0.35), (50, 100 + 50j, 0.35), (50, 75, 0.4), (75, 30 - 40j, 0.15), (50, 25 + 50j, 0.3), (100, 200, 0.125), (50, 10 - 20j, 0.6), (300, 100 + 100j, 0.42)], t27_zin)


def t27_chain(p, grp):
    Vg, Vph, fn, Zg, Z0, ZL, ll = p
    ref = Vph - 90 if fn == "sin" else Vph
    Vgp = Vg * cmath.exp(1j * math.radians(ref))
    bl = 2 * PI * ll
    Z = zin(ZL, Z0, bl); G = gamma_load(ZL, Z0)
    Vi = Vgp * Z / (Zg + Z); Ii = Vgp / (Zg + Z)
    Vp = V0plus(Vgp, Zg, Z, G, bl)
    # independent check: V(d=l) from V0+ must equal Vi
    assert abs(Vp * (cmath.exp(1j * bl) + G * cmath.exp(-1j * bl)) - Vi) < 1e-9
    NUM(S, "A20 full chain", "exam", "Example 2-7 (Lec 1119 s22–24) / HW10 2.31",
        T(r"$v_g(t)=<<Vg>>\<<fn>>(\omega t<<ph>>^\circ)$ V with $Z_g=<<Zg>>$ Ω feeds a <<l>>λ lossless line ($Z_0=<<Z0>>$ Ω) terminated in $Z_L=<<ZL>>$ Ω. Find $Z_{in}$, $\tilde V_i$ (magnitude, angle) and $V_0^+$ (magnitude, angle), cosine reference.",
          Vg=Vg, fn=fn, ph=(f"+{Vph}" if Vph >= 0 else str(Vph)), Zg=Zg, l=ll, Z0=Z0, ZL=ZL),
        [("Re Z_in", Z.real, "Ω", 0.5), ("Im Z_in", Z.imag, "Ω", 0.5), ("|V_i|", abs(Vi), "V"), ("∠V_i", deg(Vi), "°", ANG), ("|V0+|", abs(Vp), "V"), ("∠V0+", deg(Vp), "°", ANG)],
        [r"Cosine phasor $\tilde V_g$ first; then Γ, $Z_{in}$, and $\tilde V_i=\tilde V_gZ_{in}/(Z_g+Z_{in})$.", r"$V_0^+=\tilde V_i/(e^{j\beta l}+\Gamma e^{-j\beta l})$ (on the sheet)."],
        T(r"$\tilde V_g=<<Vg>>$; Γ = <<G>>; $Z_{in}=<<Z>>$ Ω; $\tilde V_i=<<Vi>>$ V; $\tilde I_i=<<Ii>>$ A; $V_0^+=<<Vp>>$ V.",
          Vg=polstr(Vgp), G=polstr(G), Z=Z, Vi=polstr(Vi), Ii=polstr(Ii), Vp=polstr(Vp)), group=grp)


variants("2-7-chain", [(10, 30, "sin", 10, 50, 100 + 50j, 3.35), (5, 0, "cos", 50, 50, 100 - 100j, 1 / 6), (20, 0, "cos", 25, 75, 150, 0.3), (12, -45, "sin", 50, 50, 30 + 20j, 0.7)], t27_chain)


def t27_eq(p, grp):
    f, er, l, ZL, Z0 = p
    lam = C0 / (f * math.sqrt(er))
    Z = zin(ZL, Z0, 2 * PI * l / lam)
    w = 2 * PI * f
    if Z.imag > 0:
        part = ("L", Z.imag / w, "H"); txt = r"series inductor $L=X/\omega$"
    else:
        part = ("C", -1 / (w * Z.imag), "F"); txt = r"series capacitor $C=-1/(\omega X)$"
    NUM(S, "A20 equivalent circuit", "exam", "HW10 2.35",
        T(r"A <<l>> m lossless line ($Z_0=<<Z0>>$ Ω, $\varepsilon_r=<<er>>$) at <<f>> Hz is terminated in $Z_L=<<ZL>>$ Ω. Find the series equivalent circuit of the input: R and the element value.", l=l, Z0=Z0, er=er, f=f, ZL=ZL),
        [("R", Z.real, "Ω"), (part[0], part[1], part[2])],
        [r"λ = c/(f√ε_r); reduce l/λ modulo 0.5.", "Z_in = R + jX; X > 0 ⇒ inductor, X < 0 ⇒ capacitor."],
        T(r"λ = <<lam>> m, l/λ = <<r>>; $Z_{in}=<<Z>>$ Ω ⇒ R = <<R>> Ω and <<txt>> = <<v>> <<u>>.", lam=lam, r=l / lam, Z=Z, R=Z.real, txt=txt, v=part[1], u=part[2]), group=grp)


variants("2-7-eq", [(400e6, 2.25, 1.2, 75, 50), (1e9, 1, 0.1, 25, 50), (200e6, 4, 0.6, 100 + 50j, 50)], t27_eq)


def t27_par(p, grp):
    ZA, Z0a, la, Z0f, lf = p
    Z1 = zin(ZA, Z0a, 2 * PI * la)
    ZLp = Z1 / 2
    Z = zin(ZLp, Z0f, 2 * PI * lf)
    NUM(S, "A20 parallel branches", "harder", "HW10 2.33",
        T(r"Two identical antennas ($Z_A=<<ZA>>$ Ω) each sit at the end of a <<la>>λ, $<<Z0a>>$ Ω line; the two lines join in parallel and feed a <<lf>>λ, $<<Z0f>>$ Ω line. Find the impedance of one branch, the parallel combination, and the input impedance of the feed line.", ZA=ZA, la=la, Z0a=Z0a, lf=lf, Z0f=Z0f),
        [("Re Z_in1", Z1.real, "Ω", 0.3), ("Im Z_in1", Z1.imag, "Ω", 0.3), ("Re Z_in", Z.real, "Ω", 0.5), ("Im Z_in", Z.imag, "Ω", 0.5)],
        ["Transform each antenna through its branch first.", "Two equal impedances in parallel = half; then transform through the feed line."],
        T(r"$Z_{in1}=<<a>>$, $Z'_L=<<b>>$, $Z_{in}=<<c>>$ Ω.", a=Z1, b=ZLp, c=Z), group=grp)


variants("2-7-par", [(75, 50, 0.2, 50, 0.3), (100, 75, 0.1, 50, 0.25)], t27_par)


def t27_gd(p, grp):
    G, dl = p
    Gd = G * cmath.exp(-4j * PI * dl)
    NUM(S, "A20 Γ(d)", "intermediate", "Lec 1119", T(r"Γ = <<G>> at the load. Find the reflection coefficient $\Gamma(d)$ at d = <<d>>λ toward the generator.", G=polstr(G), d=dl),
        [("|Γ(d)|", abs(Gd), ""), ("∠Γ(d)", deg(Gd), "°", ANG)], [r"$\Gamma(d)=\Gamma e^{-j2\beta d}$.", r"Angle decreases by $720^\circ\,d/\lambda$; wrap to (−180°, 180°]."],
        T(r"$\Gamma(d)=<<G>>$.", G=polstr(Gd)), group=grp)


variants("2-7-gd", [(0.5 * cmath.exp(1j * math.radians(30)), 0.1), (0.62 * cmath.exp(1j * math.radians(83)), 0.3), (0.3 * cmath.exp(-1j * math.radians(45)), 0.2)], t27_gd)

MC(S, "A20 divider", "exam", "Lec 1119 s21", r"FIND THE ERROR: “$\tilde V_i=\tilde V_g\frac{Z_L}{Z_g+Z_L}$.”",
   [r"The generator sees $Z_{in}$, not $Z_L$: $\tilde V_i=\tilde V_g\frac{Z_{in}}{Z_g+Z_{in}}$", "Correct", r"Should be $\tilde V_g\frac{Z_g}{Z_g+Z_L}$", r"Should be $\tilde V_g\frac{Z_0}{Z_g+Z_0}$ always"], 0,
   ["Correct.", "Only if l = nλ/2.", "Wrong arm.", "Only if Z_in = Z₀ (matched)."], ["Replace the line + load by Z_in.", "Voltage divider."], r"$\tilde V_i=\tilde V_gZ_{in}/(Z_g+Z_{in})$.", qtype="error")
MC(S, "A20 periodicity", "intermediate", "Lec 1119", r"$Z_{in}$ of a lossless line repeats when l increases by:", ["λ/2", "λ", "λ/4", "2λ"], 0,
   ["Correct (tan βl period π).", "Also true but not the smallest.", "λ/4 inverts.", "No."], ["Period of tan βl.", "βl → βl + π."], "λ/2.")
MC(S, "A20 sin→cos", "exam", "Example 2-7", r"In Example 2-7, $v_g=10\sin(\omega t+30^\circ)$. The phasor used is:", [r"$10\angle-60^\circ$", r"$10\angle30^\circ$", r"$10\angle120^\circ$", r"$10\angle-30^\circ$"], 0,
   ["Correct: sin(x) = cos(x − 90°).", "Forgot the conversion.", "Added 90°.", "No."], ["Cosine reference.", "Subtract 90°."], r"$\tilde V_g=10e^{-j60^\circ}$.")
MC(S, "A20 βl reduce", "intermediate", "Example 2-7", r"For l = 67 cm and λ = 20 cm, the effective βl to use in $\tan\beta l$ is:", ["0.7π (126°)", "6.7π", "0.35π", "67°"], 0,
   ["Correct: 6.7π − 6π.", "Correct but unreduced (tan is fine, calculator in rad).", "Halved incorrectly.", "No."], ["βl = 2π l/λ = 6.7π.", "tan has period π."], "0.7π.")
MC(S, "A20 derivation", "harder", "Lec 1119 s19", r"SETUP. Starting from $Z(d)=Z_0\frac{e^{j\beta d}+\Gamma e^{-j\beta d}}{e^{j\beta d}-\Gamma e^{-j\beta d}}$, the next step toward the tan form is to:",
   [r"substitute $\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}$, clear fractions, use Euler, then divide by cos βd", r"set d = 0", r"take the magnitude", r"multiply by $e^{j\omega t}$"], 0,
   ["Correct (Lec 1119 s19 steps).", "That only gives Z_L.", "Loses phase.", "Irrelevant."], ["Four steps in the lecture.", "Euler turns exponentials into cos and sin."], "Gives $Z_0\\frac{Z_L+jZ_0\\tan\\beta d}{Z_0+jZ_L\\tan\\beta d}$.", qtype="setup")
MC(S, "A20 matched generator", "exam", "HW10 2.31", r"If $Z_g=Z_0$, the incident amplitude launched is:", [r"$|V_0^+|=|\tilde V_g|/2$ regardless of the load", r"$|V_0^+|=|\tilde V_g|$", r"$|V_0^+|$ depends on $Z_L$", "zero"], 0,
   ["Correct (HW10 2.31: 5 V → 2.5 V).", "Missing the divider.", "Not for a matched source.", "No."], ["Think about a pulse launched before it reaches the load.", "Divider Z₀/(Z₀ + Z₀)."], r"$V_0^+=\frac{\tilde V_g}{2}e^{-j\beta l}$.")
MC(S, "A20 tan degrees", "intermediate", "Recipe C trap", "FIND THE ERROR: with βl = 126°, a student types tan(126) in radian mode.",
   ["Units mismatch — tan(126 rad) ≠ tan(126°)", "Fine", "Should use cot", "Should use 126/2"], 0,
   ["Correct.", "Gives a wrong number.", "No.", "No."], ["Check the calculator mode.", "126° = 2.199 rad."], "tan 126° = −1.376.", qtype="error")
MC(S, "A20 wave impedance", "basic", "Lec 1119 s18", r"The wave impedance $Z(d)$ is defined as:", [r"$\tilde V(d)/\tilde I(d)$", r"$V_0^+/I_0^+$", r"$Z_L$ for all d", r"$\tilde V^+(d)/\tilde I^-(d)$"], 0,
   ["Correct.", "That's Z₀.", "Only at d = 0.", "No."], ["Total V over total I.", "Varies with d."], r"$Z(d)=\tilde V(d)/\tilde I(d)$.")

# =============================================================== 2-8
S = "2-8"


def t28_sc(p, grp):
    Z0, ll = p
    X = Z0 * math.tan(2 * PI * ll)
    NUM(S, "A20 short stub", "intermediate", "Lec 1124 s1–3", T(r"A short-circuited <<l>>λ section of $Z_0=<<Z0>>$ Ω line. Find $X_{in}$ in $Z_{in}=jX_{in}$ (sign matters).", l=ll, Z0=Z0),
        [("X_in", X, "Ω", 0.2)], [r"$Z^{sc}_{in}=jZ_0\tan\beta l$.", "tan > 0 ⇒ inductive."], T(r"$X=<<Z0>>\tan(<<b>>^\circ)=<<X>>$ Ω (<<k>>).", Z0=Z0, b=f"{360*ll:.1f}", X=X, k="inductive" if X > 0 else "capacitive"), group=grp)


variants("2-8-sc", [(50, 0.1), (75, 0.3), (100, 0.2)], t28_sc)


def t28_oc(p, grp):
    Z0, ll = p
    X = -Z0 / math.tan(2 * PI * ll)
    NUM(S, "A20 open stub", "intermediate", "Lec 1124 s1–3 / G10", T(r"An open-circuited <<l>>λ section of $Z_0=<<Z0>>$ Ω line. Find $X_{in}$ (sign matters).", l=ll, Z0=Z0),
        [("X_in", X, "Ω", 0.2)], [r"$Z^{oc}_{in}=-jZ_0\cot\beta l$.", "For l < λ/4: capacitive."], T(r"$X=-<<Z0>>\cot(<<b>>^\circ)=<<X>>$ Ω.", Z0=Z0, b=f"{360*ll:.1f}", X=X), group=grp)


variants("2-8-oc", [(50, 0.1), (75, 0.35), (100, 0.05)], t28_oc)


def t28_stub(p, grp):
    kind, Z0, X, f, up = p
    if kind == "short":
        bl = math.atan(X / Z0) % PI
    else:
        bl = math.atan2(1, -X / Z0)
    ll = bl / (2 * PI)
    lam = up / f
    w = 2 * PI * f
    eq = (X / w, "L_eq", "H") if X > 0 else (-1 / (w * X), "C_eq", "F")
    chk = zin(0 if kind == "short" else math.inf, Z0, bl)
    assert abs(chk.imag - X) < 1e-6 * abs(X)
    NUM(S, "A20 stub design", "exam", "G8 / Lec 1124",
        T(r"Find the SHORTEST <<k>>-circuited $Z_0=<<Z0>>$ Ω stub ($u_p=<<u>>$ m/s) whose input impedance is $j(<<X>>)$ Ω at <<f>> Hz. Give l/λ, l, and the equivalent element.", k=kind, Z0=Z0, u=up, X=X, f=f),
        [("l/λ", ll, "", 0.002), ("l", ll * lam, "m"), (eq[1], eq[0], eq[2])],
        [r"Short: $\tan\beta l=X/Z_0$; open: $\cot\beta l=-X/Z_0$.", "Take the smallest positive βl (add π if needed); X > 0 ⇒ $L=X/\\omega$, X < 0 ⇒ $C=-1/(\\omega X)$."],
        T(r"βl = <<b>>° ⇒ l = <<r>>λ = <<l>> m; <<n>> = <<v>> <<u>>.", b=f"{math.degrees(bl):.2f}", r=ll, l=ll * lam, n=eq[1], v=eq[0], u=eq[2]), group=grp)


variants("2-8-stub", [("short", 50, 100, 1e9, 3e8), ("short", 50, -50, 1e9, 3e8), ("open", 75, -100, 500e6, 2e8), ("open", 100, 60, 2e9, 3e8)], t28_stub)


def t28_meas(p, grp):
    Z0, l, bl = p
    Zsc = 1j * Z0 * math.tan(bl); Zoc = -1j * Z0 / math.tan(bl)
    lo = math.floor(bl / (PI / 2)) * 0.25
    NUM(S, "A20 measure Z₀, β", "exam", "Example 2-9 (Lec 1124 s4–5)",
        T(r"A <<l>> m lossless line gives $Z^{sc}_{in}=j(<<a>>)$ Ω and $Z^{oc}_{in}=j(<<b>>)$ Ω. Its length is between <<lo>>λ and <<hi>>λ. Find $Z_0$ and β.", l=l, a=Zsc.imag, b=Zoc.imag, lo=lo, hi=lo + 0.25),
        [("Z0", Z0, "Ω"), ("β", bl / l, "rad/m")],
        [r"$Z_0=\sqrt{Z^{sc}Z^{oc}}$; $\tan\beta l=\sqrt{-Z^{sc}/Z^{oc}}$ (sign from Z^{sc}).", "tan has a π ambiguity: add nπ so that l/λ falls in the given range."],
        T(r"$Z_0=<<Z>>$ Ω; base βl = <<b0>> rad, adding the right multiple of π gives βl = <<b>> rad, β = <<beta>> rad/m.", Z=Z0, b0=math.atan(Zsc.imag / Z0), b=bl, beta=bl / l), group=grp)


variants("2-8-meas", [(70, 0.57, 6 * PI + PI / 6), (50, 1.0, 4 * PI + PI / 3), (75, 0.3, 2 * PI + 2 * PI / 3)], t28_meas)


def t28_qw(p, grp):
    Z0, RL = p
    NUM(S, "A20 λ/4 transformer", "intermediate", "Example 2-10", T(r"Design a quarter-wave transformer to match $R_L=<<RL>>$ Ω to a <<Z0>> Ω line.", RL=RL, Z0=Z0),
        [("Z02", math.sqrt(Z0 * RL), "Ω")], [r"$Z_{in}=Z_{02}^2/R_L$ must equal Z₀.", r"$Z_{02}=\sqrt{Z_0R_L}$."], T(r"$Z_{02}=\sqrt{<<a>>\cdot<<b>>}=<<Z>>$ Ω.", a=Z0, b=RL, Z=math.sqrt(Z0 * RL)), group=grp)


variants("2-8-qw", [(50, 100), (75, 300), (50, 12.5)], t28_qw)


def t28_qwz(p, grp):
    Z0, ZL = p
    Z = Z0**2 / ZL
    chk = zin(ZL, Z0, PI / 2 - 1e-9)
    assert abs(chk - Z) < 1e-4 * abs(Z)
    NUM(S, "A20 λ/4 inverter", "exam", "Lec 1124 s7", T(r"A λ/4 section of $Z_0=<<Z0>>$ Ω line is terminated in $Z_L=<<ZL>>$ Ω. Find $Z_{in}$.", Z0=Z0, ZL=ZL),
        [("Re Z_in", Z.real, "Ω", 0.2), ("Im Z_in", Z.imag, "Ω", 0.2)], [r"$Z_{in}=Z_0^2/Z_L$ for l = λ/4.", "Complex division: an inductive load looks capacitive."],
        T(r"$Z_{in}=\frac{<<Z0>>^2}{<<ZL>>}=<<Z>>$ Ω.", Z0=Z0, ZL=ZL, Z=Z), group=grp)


variants("2-8-qwz", [(50, 100 + 50j), (75, 30 - 40j)], t28_qwz)


def t28_inv(p, grp):
    Z0, ll, Xin = p
    t = math.tan(2 * PI * ll)
    Zin_ = 1j * Xin
    ZL = Z0 * (Zin_ - 1j * Z0 * t) / (Z0 - 1j * Zin_ * t)
    assert abs(zin(ZL, Z0, 2 * PI * ll) - Zin_) < 1e-6
    NUM(S, "A20 load from Z_in", "exam", "HW11 2.58",
        T(r"A <<l>>λ lossless $Z_0=<<Z0>>$ Ω line has $Z_{in}=j(<<X>>)$ Ω. Find $Z_L$ (it is purely reactive).", l=ll, Z0=Z0, X=Xin),
        [("Im Z_L", ZL.imag, "Ω", 0.3)], [r"Invert: $Z_L=Z_0\frac{Z_{in}-jZ_0\tan\beta l}{Z_0-jZ_{in}\tan\beta l}$.", "Plug in tan βl carefully (sign!)."],
        T(r"tan βl = <<t>>; $Z_L=<<Z>>$ Ω.", t=t, Z=ZL), group=grp)


variants("2-8-inv", [(100, 0.375, -2.5), (50, 0.1, 30)], t28_inv)

MC(S, "A20 half-wave", "basic", "Lec 1124 s6", "A λ/2 lossless line terminated in Z_L has Z_in =", ["Z_L", "Z₀²/Z_L", "Z₀", "0"], 0,
   ["Correct — the line 'disappears'.", "That's λ/4.", "Only if matched.", "No."], ["tan(π) = 0.", "Plug into Z_in."], "Z_in = Z_L.")
MC(S, "A20 λ/4 short", "exam", "Lec 1124", "A λ/4 short-circuited stub looks like (at its design frequency):", ["an open circuit", "a short circuit", "Z₀", "an inductor"], 0,
   ["Correct: Z₀²/0 → ∞.", "That's λ/2.", "No.", "Only for l < λ/4."], [r"$jZ_0\tan(\pi/2)$.", "λ/4 inverts."], "Open.")
MC(S, "A20 open short line", "exam", "Lec 1124 s3", "An open-circuited stub shorter than λ/4 behaves like:", ["a capacitor", "an inductor", "a resistor", "an open circuit"], 0,
   ["Correct: −jZ₀cot βl with cot > 0.", "That's the short stub.", "Lossless ⇒ no R.", "Only at l = 0."], [r"$-jZ_0\cot\beta l$.", "Negative reactance."], "Capacitive.")
MC(S, "A20 λ/4 real only", "exam", "Example 2-10", "FIND THE ERROR: “To match Z_L = 100 + j50 Ω to 50 Ω, insert a λ/4 section of √(50·(100+j50)) Ω.”",
   ["A λ/4 transformer only matches a REAL load; Z₀ of a line must be real", "Correct", "Should use √(50·100)", "Should use λ/2"], 0,
   ["Correct — first move to a point where Z is real (a V_max/V_min).", "Complex Z₀ is not a lossless line.", "Ignores the reactance.", "λ/2 does nothing."], ["Is the result a valid line impedance?", "Lossless Z₀ is real."], "Use the λ/4 transformer at a point where Z(d) is real.", qtype="error")
MC(S, "A20 matched any length", "basic", "Lec 1124", r"If $Z_L=Z_0$, then $Z_{in}$ for any line length is:", [r"$Z_0$", r"$Z_0\tan\beta l$", "0", "∞"], 0,
   ["Correct.", "No.", "No.", "No."], ["Γ = 0.", "No reflection."], r"$Z_{in}=Z_0$.")
MC(S, "A20 ambiguity", "exam", "Example 2-9", r"From $\tan\beta l=\sqrt{1/3}$ you get βl = π/6, but the line is between 3λ and 3.25λ long. So βl =",
   [r"$6\pi+\pi/6$", r"$\pi/6$", r"$3\pi+\pi/6$", r"$6\pi-\pi/6$"], 0,
   ["Correct: 3λ ↔ 6π.", "Ignores the length bound.", "That's 1.58λ.", "Gives tan < 0."], ["βl = 2π l/λ.", "3λ ⇒ 6π."], r"$\beta l=19.4$ rad, β = 34 rad/m.")
MC(S, "A20 measurement setup", "intermediate", "Example 2-9", r"SETUP. Given $Z^{sc}$ and $Z^{oc}$, the characteristic impedance is:", [r"$\sqrt{Z^{sc}Z^{oc}}$", r"$\sqrt{Z^{sc}/Z^{oc}}$", r"$(Z^{sc}+Z^{oc})/2$", r"$Z^{sc}Z^{oc}$"], 0,
   [r"Correct: $(jZ_0\tan)(-jZ_0\cot)=Z_0^2$.", "That's j tan βl.", "No.", "Units Ω²."], ["Multiply the two formulas.", "tan × cot = 1."], r"$Z_0=\sqrt{Z^{sc}Z^{oc}}$.", qtype="setup")

# =============================================================== 2-9
S = "2-9"


def t29_pow(p, grp):
    V0, Z0, ZL = p
    G = gamma_load(ZL, Z0)
    Pi = V0**2 / (2 * Z0); Pr = abs(G) ** 2 * Pi; Pav = Pi - Pr
    VL = V0 * (1 + G); IL = V0 * (1 - G) / Z0
    assert abs(0.5 * (VL * IL.conjugate()).real - Pav) < 1e-9 * max(1, Pav)
    NUM(S, "A20 power", "exam", "Lec 1124 s10 / G9",
        T(r"$|V_0^+|=<<V>>$ V on a lossless $Z_0=<<Z0>>$ Ω line terminated in $Z_L=<<ZL>>$ Ω. Find $P^i_{av}$, $|P^r_{av}|$ and the power delivered to the load.", V=V0, Z0=Z0, ZL=ZL),
        [("P_i", Pi, "W"), ("P_r", Pr, "W"), ("P_L", Pav, "W")],
        [r"$P^i=\frac{|V_0^+|^2}{2Z_0}$, $P^r=|\Gamma|^2P^i$.", r"$P_L=P^i(1-|\Gamma|^2)$."],
        T(r"|Γ| = <<g>>; $P^i=<<a>>$ W, $P^r=<<b>>$ W, $P_L=<<c>>$ W (check: $\frac12\mathrm{Re}\{V_LI_L^*\}$ gives the same).", g=abs(G), a=Pi, b=Pr, c=Pav), group=grp)


variants("2-9-pow", [(10, 50, 100), (5, 75, 30 + 40j), (20, 50, 25 - 25j), (2, 100, 300)], t29_pow)


def t29_frac(p, grp):
    Sv = p
    G = (Sv - 1) / (Sv + 1)
    NUM(S, "A20 fraction reflected", "intermediate", "Lec 1124 s10", T(r"A lossless line has S = <<S>>. What fraction of the incident power is reflected, and what fraction delivered?", S=Sv),
        [("reflected", G**2, ""), ("delivered", 1 - G**2, "")], [r"$|\Gamma|=(S-1)/(S+1)$.", r"Reflected fraction $|\Gamma|^2$."], T(r"|Γ| = <<g>>; reflected <<a>>, delivered <<b>>.", g=G, a=G**2, b=1 - G**2), group=grp)


variants("2-9-frac", [2.0, 3.0, 1.5], t29_frac)


def t29_chain(p, grp):
    Vg, Zg, Z0, ZL, ll = p
    bl = 2 * PI * ll
    Z = zin(ZL, Z0, bl); G = gamma_load(ZL, Z0)
    Vp = V0plus(Vg, Zg, Z, G, bl)
    Pav = abs(Vp) ** 2 / (2 * Z0) * (1 - abs(G) ** 2)
    Vi = Vg * Z / (Zg + Z); Ii = Vg / (Zg + Z)
    assert abs(0.5 * (Vi * Ii.conjugate()).real - Pav) < 1e-9 * max(1, Pav)
    NUM(S, "A20 power from chain", "exam", "HW10 2.31 + 2-9",
        T(r"$\tilde V_g=<<Vg>>$ V (amplitude), $Z_g=<<Zg>>$ Ω, a <<l>>λ lossless $Z_0=<<Z0>>$ Ω line, $Z_L=<<ZL>>$ Ω. Find $|V_0^+|$ and the average power delivered to the load.", Vg=Vg, Zg=Zg, l=ll, Z0=Z0, ZL=ZL),
        [("|V0+|", abs(Vp), "V"), ("P_L", Pav, "W")],
        [r"$V_0^+=\frac{\tilde V_gZ_{in}}{Z_g+Z_{in}}\frac{1}{e^{j\beta l}+\Gamma e^{-j\beta l}}$.", r"$P_L=\frac{|V_0^+|^2}{2Z_0}(1-|\Gamma|^2)$ — or $\frac12\mathrm{Re}\{\tilde V_i\tilde I_i^*\}$ at the input."],
        T(r"$Z_{in}=<<Z>>$ Ω; $|V_0^+|=<<v>>$ V; $P_L=<<P>>$ W.", Z=Z, v=abs(Vp), P=Pav), group=grp)


variants("2-9-chain", [(5, 50, 50, 100 - 100j, 1 / 6), (10, 10, 50, 100 + 50j, 0.35), (20, 75, 75, 150, 0.2)], t29_chain)


def t29_need(p, grp):
    P, Z0, ZL = p
    G = gamma_load(ZL, Z0)
    V = math.sqrt(2 * Z0 * P / (1 - abs(G) ** 2))
    NUM(S, "A20 required V0+", "exam", "2-9 inverse", T(r"What $|V_0^+|$ is needed to deliver <<P>> W to $Z_L=<<ZL>>$ Ω on a lossless <<Z0>> Ω line?", P=P, ZL=ZL, Z0=Z0),
        [("|V0+|", V, "V")], [r"$P_L=\frac{|V_0^+|^2}{2Z_0}(1-|\Gamma|^2)$.", "Solve for |V0+|."], T(r"|Γ| = <<g>>; $|V_0^+|=\sqrt{\frac{2Z_0P}{1-|\Gamma|^2}}=<<V>>$ V.", g=abs(G), V=V), group=grp)


variants("2-9-need", [(1, 50, 100), (10, 75, 25 + 25j), (0.5, 50, 50 - 30j)], t29_need)


def t29_VL(p, grp):
    VL, RL = p
    NUM(S, "A20 P from V_L", "intermediate", "Lec 1124 s10", T(r"The load voltage amplitude across a resistive load $R_L=<<R>>$ Ω is <<V>> V. Find the average power.", R=RL, V=VL),
        [("P_L", VL**2 / (2 * RL), "W")], [r"$P=\frac{|\tilde V_L|^2}{2R_L}$ (peak phasors).", "Factor ½ because phasors are peak values."], T(r"$P=<<P>>$ W.", P=VL**2 / (2 * RL)), group=grp)


variants("2-9-VL", [(13.33, 100), (5, 50)], t29_VL)

MC(S, "A20 reactive load power", "exam", "Lec 1124", "A lossless line is terminated in a pure capacitor. The average power delivered to it is:",
   ["zero — |Γ| = 1, all incident power reflects", "P^i", "P^i/2", "it depends on the line length"], 0,
   ["Correct.", "Only if matched.", "No.", "Not for a lossless line."], ["|Γ| for a reactive load?", r"$1-|\Gamma|^2$."], "0 W.")
MC(S, "A20 matched power", "basic", "Lec 1124", "If the load is matched, the power delivered equals:", [r"$P^i=|V_0^+|^2/2Z_0$", "0", r"$P^i/2$", r"$2P^i$"], 0,
   ["Correct (Γ = 0).", "No.", "No.", "No."], ["Γ = 0.", r"$1-|\Gamma|^2=1$."], r"$P_L=P^i$.")
MC(S, "A20 fraction", "intermediate", "Lec 1124", "With |Γ| = 0.5, the fraction of incident power reflected is:", ["25%", "50%", "75%", "0%"], 0,
   ["Correct: |Γ|².", "That's |Γ|.", "That's delivered.", "No."], [r"$P^r/P^i=|\Gamma|^2$.", "Square it."], "25%.")
MC(S, "A20 instantaneous", "intermediate", "Lec 1124 s10", "The instantaneous power on a TL contains a time-varying part oscillating at:", ["2ω", "ω", "ω/2", "0 (it is constant)"], 0,
   ["Correct: product of two cos ωt terms.", "No.", "No.", "Only the average is constant."], ["cos² identity.", r"$\cos^2x=\frac12(1+\cos2x)$."], "2ω.")
MC(S, "A20 Pr sign", "basic", "Lec 1124 s10", r"In $P^r_{av}=-|\Gamma|^2\frac{|V_0^+|^2}{2Z_0}$, the minus sign means:", ["the reflected power flows toward the generator (−z)", "the power is negative energy", "a typo", "loss in the line"], 0,
   ["Correct.", "No.", "No.", "Lossless line."], ["Direction of the reflected wave.", "Sign convention: +z positive."], "Flows in −z.")
MC(S, "A20 along line", "exam", "Lec 1124", "On a LOSSLESS line, the net average power flowing past any point is:", ["the same everywhere", "largest at the generator", "largest at voltage maxima", "zero at voltage minima"], 0,
   ["Correct — nothing is lost.", "No loss.", "Standing wave doesn't change net power.", "No."], ["Energy conservation.", "R′ = G′ = 0."], "Constant = P_L.")
MC(S, "A20 power error", "exam", "Lec 1124 s10", r"FIND THE ERROR: “$P_L=\frac{|V_0^+|^2}{2Z_0}(1-|\Gamma|)$.”",
   [r"Must be $(1-|\Gamma|^2)$ — power goes as amplitude squared", "Correct", r"Must be $(1+|\Gamma|)$", "Must be (1 − S)"], 0,
   ["Correct.", "No.", "No.", "No."], ["Reflected power ∝ |V0−|².", r"$|V_0^-|=|\Gamma||V_0^+|$."], r"$P_L=P^i(1-|\Gamma|^2)$.", qtype="error")

# =============================================================== 2-10
S = "2-10"


def t210_read(p, grp):
    z = p
    G = (z - 1) / (z + 1)
    NUM(S, "A20 plot z_L", "intermediate", "Lec 1124 s11–20", T(r"Plot $z_L=<<z>>$ on the Smith chart. Read |Γ|, its angle, and S.", z=z),
        [("|Γ|", abs(G), "", 0.01), ("θ_r", deg(G), "°", 2.0), ("S", swr(G), "", 0.05)],
        [r"|Γ| = OP/OR; extend OP to the angle scale.", r"S = the r value where the SWR circle crosses the positive real axis."],
        T(r"Γ = <<G>>, S = <<S>>.", G=polstr(G), S=swr(G)), group=grp)


variants("2-10-read", [(0.5 + 1j), (2 + 1j), (1 - 1j), (0.3 - 0.5j)], t210_read)


def t210_z(p, grp):
    G = p
    z = z_from_gamma(G)
    NUM(S, "A20 Γ → z", "intermediate", "HW11 2.49", T(r"Find $z_L$ for Γ = <<G>> (as you would read it from the chart).", G=polstr(G)),
        [("Re z", z.real, "", 0.02), ("Im z", z.imag, "", 0.02)], [r"$z_L=\frac{1+\Gamma}{1-\Gamma}$.", "On the chart: locate the point at radius |Γ|, angle θ_r."], T(r"$z_L=<<z>>$.", z=z), group=grp)


variants("2-10-z", [(0.5 * cmath.exp(1j * PI / 3)), (0.3 * cmath.exp(-1j * PI / 6)), (0.4 * cmath.exp(1j * PI / 2)), (0.6 * cmath.exp(1j * 5 * PI / 6))], t210_z)


def t210_rot(p, grp):
    z, ll = p
    G = (z - 1) / (z + 1)
    Gi = G * cmath.exp(-4j * PI * ll)
    zi = z_from_gamma(Gi)
    chk = zin(z, 1, 2 * PI * ll)
    assert abs(zi - chk) < 1e-9
    NUM(S, "A20 rotate WTG", "exam", "Example 2-11 (Lec 1124 s30) / iClicker s26",
        T(r"Starting from $z_L=<<z>>$, move <<l>>λ toward the generator. Find the WTG reading at the load, the WTG reading after the move, and $z_{in}$.", z=z, l=ll),
        [("WTG_L", wtg(G), "λ", 0.005), ("WTG_in", (wtg(G) + ll) % 0.5, "λ", 0.005), ("Re z_in", zi.real, "", 0.03), ("Im z_in", zi.imag, "", 0.03)],
        [r"WTG reading = $(180^\circ-\theta_r)/720^\circ$ (mod 0.5). Move CLOCKWISE by l/λ.", "Intersect the new radius with the SWR circle; one full lap = λ/2."],
        T(r"θ_r = <<t>>°, WTG = <<a>>λ → <<b>>λ; $z_{in}=<<z>>$.", t=f"{deg(G):.1f}", a=wtg(G), b=(wtg(G) + ll) % 0.5, z=zi), group=grp)


variants("2-10-rot", [(0.5 + 1j, 0.3), (1 + 1j, 0.125), (2 - 1j, 0.2), (0.4 + 0.2j, 0.35), (3, 0.1)], t210_rot)


def t210_y(p, grp):
    z = p
    y = 1 / z
    NUM(S, "A20 admittance", "basic", "Lec 1124 (y = 180° rotation)", T(r"Find $y_L=1/z_L$ for $z_L=<<z>>$ (on the chart: rotate 180°).", z=z),
        [("g", y.real, "", 0.01), ("b", y.imag, "", 0.01)], [r"$y=1/z$; same circle, opposite side.", r"$\frac{1}{a+jb}=\frac{a-jb}{a^2+b^2}$."], T(r"$y_L=<<y>>$.", y=y), group=grp)


variants("2-10-y", [(0.5 + 1j), (2 - 1j), (0.28 - 0.4j)], t210_y)


def t210_res(p, grp):
    Z0, ZL = p
    G = gamma_load(ZL, Z0); dmx, dmn = dmax_dmin(G)
    Sv = swr(G)
    assert abs(zin(ZL, Z0, 2 * PI * dmx) - Sv * Z0) < 1e-6 * Sv * Z0
    NUM(S, "A20 resistive points", "exam", "HW11 2.53",
        T(r"$Z_L=<<ZL>>$ Ω on a <<Z0>> Ω line. Find the shortest line length (in λ) for which $Z_{in}$ is purely resistive, and that resistance; then the next such length and its resistance.", ZL=ZL, Z0=Z0),
        [("l1/λ", min(dmx, dmn), "", 0.003), ("R1", Sv * Z0 if dmx < dmn else Z0 / Sv, "Ω"), ("l2/λ", max(dmx, dmn), "", 0.003), ("R2", Z0 / Sv if dmx < dmn else Sv * Z0, "Ω")],
        [r"Z(d) is real at the voltage max ($SZ_0$) and min ($Z_0/S$).", r"$d_{\max}=\theta_r\lambda/4\pi$, $d_{\min}=d_{\max}\pm\lambda/4$."],
        T(r"S = <<S>>; $d_{\max}=<<a>>\lambda$ ($Z=SZ_0=<<b>>$ Ω), $d_{\min}=<<c>>\lambda$ ($Z=Z_0/S=<<d>>$ Ω).", S=Sv, a=dmx, b=Sv * Z0, c=dmn, d=Z0 / Sv), group=grp)


variants("2-10-res", [(50, 50 + 25j), (75, 30 + 40j), (50, 20 - 40j)], t210_res)


def t210_circ(p, grp):
    r, x = p
    NUM(S, "A20 chart circles", "intermediate", "Lec 1124 s14–18",
        T(r"On the Γ-plane, give the center $u$-coordinate and radius of the $r=<<r>>$ circle, and the center $v$-coordinate and radius of the $x=<<x>>$ circle.", r=r, x=x),
        [("r center", r / (1 + r), ""), ("r radius", 1 / (1 + r), ""), ("x center v", 1 / x, ""), ("x radius", 1 / abs(x), "")],
        [r"r-circle: center $(\frac{r}{1+r},0)$, radius $\frac1{1+r}$.", r"x-circle: center $(1,\frac1x)$, radius $\frac1{|x|}$."],
        T(r"r-circle: (<<a>>, 0), radius <<b>>; x-circle: (1, <<c>>), radius <<d>>.", a=r / (1 + r), b=1 / (1 + r), c=1 / x, d=1 / abs(x)), group=grp)


variants("2-10-circ", [(1, 1), (0.5, -2), (3, 0.5)], t210_circ)


def t210_rev(p, grp):
    Z0, Sv, dmin_l = p
    Gm = (Sv - 1) / (Sv + 1)
    th = 4 * PI * dmin_l - PI
    G = Gm * cmath.exp(1j * th)
    ZL = Z0 * z_from_gamma(G)
    NUM(S, "A20 chart in reverse", "exam", "Example 2-12 (Lec 1124 s31)",
        T(r"On a <<Z0>> Ω line, S = <<S>> and the first voltage minimum is at <<d>>λ from the load. Using the chart (start at $P_{\min}$ and move toward the LOAD), find $Z_L$.", Z0=Z0, S=Sv, d=dmin_l),
        [("Re Z_L", ZL.real, "Ω", 0.5), ("Im Z_L", ZL.imag, "Ω", 0.5)],
        [r"$P_{\min}$ is at $z=1/S$ on the left real axis (WTG 0).", r"Rotate COUNTER-clockwise (WTL) by $d_{\min}/\lambda$; equivalently $\theta_r=4\pi d_{\min}/\lambda-\pi$."],
        T(r"θ_r = <<t>>°, Γ = <<G>>, $z_L=<<z>>$, $Z_L=<<Z>>$ Ω.", t=f"{math.degrees(th):.1f}", G=polstr(G), z=ZL / Z0, Z=ZL), group=grp)


variants("2-10-rev", [(50, 3, 0.125), (75, 2, 0.2), (100, 4, 0.05)], t210_rev)


def t210_casc(p, grp):
    ZL, Z01, l1, Z02, l2 = p
    ZB = zin(ZL, Z01, 2 * PI * l1)
    Z = zin(ZB, Z02, 2 * PI * l2)
    NUM(S, "A20 cascaded lines", "harder", "HW11 2.50",
        T(r"$Z_L=<<ZL>>$ Ω terminates a <<l1>>λ, <<Z01>> Ω line, which is connected to a <<l2>>λ, <<Z02>> Ω line. Find the impedance at the junction and at the input.", ZL=ZL, l1=l1, Z01=Z01, l2=l2, Z02=Z02),
        [("Re Z_B", ZB.real, "Ω", 0.5), ("Im Z_B", ZB.imag, "Ω", 0.5), ("Re Z_in", Z.real, "Ω", 0.5), ("Im Z_in", Z.imag, "Ω", 0.5)],
        ["Do the first line on its own Z₀, then RE-NORMALIZE to the second line's Z₀.", "Reduce each length modulo λ/2."],
        T(r"$Z_B=<<a>>$ Ω ($z=<<b>>$ on the second line); $Z_{in}=<<c>>$ Ω.", a=ZB, b=ZB / Z02, c=Z), group=grp)


variants("2-10-casc", [(75 - 50j, 50, 0.625, 100, 0.375), (100, 50, 0.1, 75, 0.2)], t210_casc)

MC(S, "A20 WTG", "basic", "Lec 1124", "On the Smith chart, moving toward the GENERATOR corresponds to:", ["clockwise rotation", "counter-clockwise rotation", "moving radially outward", "moving along an r circle"], 0,
   [r"Correct: $\Gamma_d=\Gamma e^{-j2\beta d}$.", "That's toward the load.", "|Γ| is constant on a lossless line.", "No."], [r"$e^{-j2\beta d}$ decreases the angle.", "WTG scale."], "Clockwise.")
MC(S, "A20 lap", "intermediate", "Lec 1124", "One complete revolution around the Smith chart corresponds to a line length of:", ["λ/2", "λ", "λ/4", "2λ"], 0,
   ["Correct: 2βd = 2π ⇒ d = λ/2.", "No.", "Half a lap.", "No."], [r"Angle change $2\beta d$.", "Set equal to 2π."], "λ/2.")
MC(S, "A20 iClicker", "exam", "Lec 1124 s26–27 iClicker (answer A)", r"$z_L=1+j1$ is moved λ/8 toward the generator. $z_{in}$ is:", [r"$2-j1$", r"$0.4+j0.2$", r"$0.5-j0.5$", r"$1-j1$"], 0,
   ["Correct: 90° clockwise on the |Γ| = 0.447 circle.", "Rotated 90° counter-clockwise (toward the load).", "That's y_L (λ/4).", "Just the conjugate."], ["λ/8 = 90° on the chart.", "Clockwise."], r"$z_{in}=2-j1$.")
MC(S, "A20 chart points", "basic", "Lec 1124", "The center of the Smith chart represents:", ["a matched load (z = 1, Γ = 0)", "a short circuit", "an open circuit", "a pure reactance"], 0,
   ["Correct.", "Left end.", "Right end.", "On the rim."], ["Γ = 0 there.", "z = (1+0)/(1−0)."], "Matched.")
MC(S, "A20 rim", "intermediate", "Lec 1124", "Points on the outer rim (|Γ| = 1) are:", ["pure reactances (r = 0)", "pure resistances", "matched", "impossible"], 0,
   ["Correct.", "Those are on the real axis.", "That's the center.", "Shorts, opens and reactive loads lie there."], ["r = 0 circle.", "No resistance ⇒ total reflection."], "Pure reactance.")
MC(S, "A20 S on chart", "exam", "Lec 1124", "Where is S read on the Smith chart?", ["the r value where the SWR circle crosses the positive real axis (P_max)", "the radius |Γ| directly", "the WTG scale", "the x value at the top of the chart"], 0,
   ["Correct.", "That's |Γ|, not S.", "That's position.", "No."], ["At P_max, z is real and equals S.", "z(d_max) = S."], "S = r at P_max.")
MC(S, "A20 admittance", "intermediate", "Lec 1124", "To get $y_L$ from $z_L$ on the Smith chart, you:", ["move to the diametrically opposite point (180°, i.e. λ/4)", "reflect across the real axis", "move λ/2", "move to the center"], 0,
   ["Correct.", "That's the conjugate.", "Full lap returns to z.", "No."], ["λ/4 line inverts impedance.", "λ/4 = 180° on the chart."], "Rotate 180°.")
MC(S, "A20 renormalize", "exam", "HW11 2.50", "FIND THE ERROR: in a two-line cascade (50 Ω then 100 Ω), a student keeps the normalized z from the 50 Ω line when continuing on the 100 Ω line.",
   ["Must un-normalize (×50) then re-normalize (÷100) at the junction", "Correct", "Should multiply by 100", "Should use the average 75 Ω"], 0,
   ["Correct.", "z depends on Z₀.", "Wrong.", "No."], ["Normalization uses the CURRENT line's Z₀.", "Z is continuous at the junction, z is not."], "Renormalize.", qtype="error")
MC(S, "A20 upper half", "basic", "Lec 1124", "The upper half of the Smith chart corresponds to:", ["inductive impedances (x > 0)", "capacitive impedances", "negative resistance", "admittances only"], 0,
   ["Correct.", "Lower half.", "Not on the standard chart.", "No."], ["Sign of Im Γ vs x.", "x-circles centered at (1, 1/x)."], "Inductive.")
MC(S, "A20 r = 1", "intermediate", "Lec 1124", "The r = 1 circle:", ["passes through the chart center", "is the outer rim", "is a single point", "is tangent to the left end"], 0,
   ["Correct: center (0.5, 0), radius 0.5.", "That's r = 0.", "That's r = ∞.", "All r-circles are tangent at the RIGHT end."], [r"Center $\frac{r}{1+r}$, radius $\frac1{1+r}$.", "Set r = 1."], "Passes through O.")
MC(S, "A20 WTL trap", "exam", "Example 2-12", "FIND THE ERROR: to find Z_L from the position of the first V_min, a student rotates CLOCKWISE from P_min by d_min.",
   ["Going from P_min back to the load is toward the LOAD: rotate counter-clockwise", "Correct", "Should rotate by 2d_min", "Should start at P_max"], 0,
   ["Correct.", "Wrong direction.", "The scale already accounts for 2β.", "P_min is correct given d_min."], ["You start at the minimum and walk to the load.", "WTL is counter-clockwise."], "Counter-clockwise (WTL).", qtype="error")
