"""Chapter 6 (6-1, 6-2, 6-3, 6-6 + 6-7 bonus), Chapter 1 (1-4, 1-5, 1-6 incl. phasors) and 7-1.
Every numeric answer is computed here."""
import cmath
import math

from bank_lib import ANG, MC, NUM, T, deg, g, variants

MU0 = 4 * math.pi * 1e-7
EPS0 = 8.854e-12
C0 = 3e8
ETA0 = 120 * math.pi

# =============================================================== 6-1
S = "6-1"


def t61_avg(p, grp):
    N, F1, F2, dt, R = p
    V = -N * (F2 - F1) / dt
    NUM(S, "A9 Faraday basic", "basic", "Ch6 notes p1 / sheet",
        T(r"The flux through each turn of an $N=<<N>>$-turn coil changes uniformly from $<<F1>>$ Wb to $<<F2>>$ Wb in $<<dt>>$ s. The coil's total resistance is $<<R>>$ Ω. Find $V_{emf}$ (with the sign given by $-N\,d\Phi/dt$) and $|I|$.", N=str(N), F1=F1, F2=F2, dt=dt, R=R),
        [("V_emf", V, "V"), ("|I|", abs(V) / R, "A")],
        [r"$V_{emf}=-N\,\Delta\Phi/\Delta t$ for a uniform change.", r"$I=V/R_{total}$."],
        T(r"$V=-(<<N>>)\frac{<<dF>>}{<<dt>>}=<<V>>$ V; $|I|=<<I>>$ A.", N=str(N), dF=F2 - F1, dt=dt, V=V, I=abs(V) / R), group=grp)


variants("6-1-avg", [(50, 0.002, 0.010, 0.1, 10), (200, 0.05, 0.01, 0.5, 4), (10, 0.0, 0.3, 2, 1)], t61_avg)


def t61_tpoly(p, grp):
    N, B0, k, A, t = p  # B = B0 * t^k (T), normal to loop
    V = -N * A * B0 * k * t ** (k - 1)
    NUM(S, "A9 Faraday B(t)", "intermediate", "modeled on Ch6 notes p1",
        T(r"A uniform field $B(t)=<<B0>>\,t^{<<k>>}$ T is normal to a flat $<<N>>$-turn coil of area $<<A>>$ m² (ds along B). Find $V_{emf}$ at $t=<<t>>$ s.", B0=B0, k=str(k), N=str(N), A=A, t=t),
        [("V_emf", V, "V")],
        [r"$\Phi=B(t)A$.", r"$V=-NA\,dB/dt$, and $\frac{d}{dt}t^k=kt^{k-1}$."],
        T(r"$V=-NAB_0kt^{k-1}=<<V>>$ V.", V=V), group=grp)


variants("6-1-tpoly", [(10, 0.5, 2, 0.01, 3), (100, 0.02, 3, 0.05, 2), (1, 2.0, 2, 0.2, 0.5)], t61_tpoly)


def t61_ex61(p, grp):
    N, a, B0, cy, cz, w, R = p
    V = N * cz * B0 * math.pi * a**2 * w
    NUM(S, "A9 Example 6-1", "exam", "Example 6-1 (Lec 1103 s2)",
        T(r"A <<N>>-turn circular loop of radius $<<a>>$ m lies in the x–y plane. $\mathbf B=<<B0>>(<<cy>>\hat y+<<cz>>\hat z)\sin(<<w>>t)$ T and the loop is closed through $R=<<R>>$ Ω. Find the amplitude of $V^{tr}_{emf}$ and of the current.", N=str(N), a=a, B0=B0, cy=cy, cz=cz, w=w, R=R),
        [("|V|", V, "V"), ("|I|", V / R, "A")],
        [r"Only the $\hat z$ component of B threads a loop lying in the x–y plane.", r"$\Phi=c_zB_0\pi a^2\sin\omega t$, so $|V|=Nc_zB_0\pi a^2\omega$."],
        T(r"$|V|=N c_z B_0\pi a^2\omega=(<<N>>)(<<cz>>)(<<B0>>)\pi(<<a>>)^2(<<w>>)=<<V>>$ V; $|I|=<<I>>$ A. The $\hat y$ part contributes nothing.", N=str(N), cz=cz, B0=B0, a=a, w=w, V=V, I=V / R), group=grp)


variants("6-1-ex61", [(10, 0.1, 0.2, 2, 3, 1e3, 1000), (5, 0.05, 0.1, 4, 1, 2e3, 50), (20, 0.2, 0.01, 1, 2, 377, 100), (1, 0.3, 0.5, 3, 4, 100, 10)], t61_ex61)

MC(S, "A10 Lenz", "basic", "Ch6 notes p1",
   "Lenz's law says the induced current flows so that its own magnetic field:",
   ["opposes the CHANGE in flux through the loop", "opposes the flux through the loop", "points along the external B", "is perpendicular to the external B"], 0,
   ["Correct — the notes stress 'opposes the change'.", "If flux is decreasing, the induced field ADDS to it.", "Only when flux is decreasing.", "No such rule."],
   ["Think about a decreasing flux.", "What does the loop 'try' to keep constant?"], "The loop tries to keep its flux constant: the induced field opposes dΦ/dt.")
MC(S, "A10 Lenz", "intermediate", "Ch6 notes p1",
   r"A loop in the x–y plane sits in $\mathbf B=\hat zB_0$ whose magnitude is DECREASING. Viewed from +z, the induced current flows:",
   ["counter-clockwise", "clockwise", "no current", "depends on the loop's resistance"], 0,
   [r"Correct: the +ẑ flux is falling, so the induced field points +ẑ to replace it, which is CCW from above.", "That would oppose an INCREASING flux.", "dΦ/dt ≠ 0.", "R sets the size, not the direction."],
   ["Is the +ẑ flux growing or shrinking?", "The induced B should point +ẑ."], r"Induced B along $+\hat z$ ⇒ CCW from above ($+\hat\phi$).")
MC(S, "Faraday differential", "basic", "sheet", r"The differential form of Faraday's law is:",
   [r"$\nabla\times\mathbf E=-\partial\mathbf B/\partial t$", r"$\nabla\times\mathbf E=\partial\mathbf B/\partial t$", r"$\nabla\cdot\mathbf E=-\partial\mathbf B/\partial t$", r"$\nabla\times\mathbf H=-\partial\mathbf B/\partial t$"], 0,
   ["Correct.", "Missing the minus sign (Lenz).", "Divergence relates to charge.", "That mixes Ampère and Faraday."], ["It's on the sheet.", "The minus sign is Lenz."], r"$\nabla\times\mathbf E=-\partial\mathbf B/\partial t$.")
MC(S, "static B", "basic", "Ch6 notes", "A stationary loop sits in a strong but constant (dc) magnetic field. The induced emf is:",
   ["zero", "proportional to B", "proportional to the loop area", "infinite"], 0,
   ["Correct — no change in flux.", "Only dΦ/dt matters.", "Only dΦ/dt matters.", "No."], ["What is dΦ/dt?", "Faraday needs a change."], "Φ constant ⇒ V = 0.")
MC(S, "emf sources", "intermediate", "Ch6 notes p1", "An emf can be induced in a closed loop by:",
   ["a time-varying B, a moving loop, or both", "a time-varying B only", "a moving loop only", "a large static B only"], 0,
   [r"Correct: $V=V^{tr}+V^{m}$.", "Motion also works.", "Time variation also works.", "Static B and static loop give nothing."], ["Two terms in the total emf.", "Transformer + motional."], r"$V_{emf}=V^{tr}+V^m$.")
MC(S, "A9 units", "basic", "sheet", r"1 V of emf corresponds to a flux changing at:",
   ["1 Wb/s", "1 T/s", "1 Wb·s", "1 A/s"], 0, ["Correct.", "T/s needs an area.", "Wrong units.", "That's an inductor-current rate."],
   ["Units of dΦ/dt.", "Wb = V·s."], "V = Wb/s.")
MC(S, "A10 Lenz polarity", "exam", "Example 6-1(c)",
   r"In Example 6-1 ($\Phi\propto\sin\omega t$, $d\mathbf s=\hat z$), at $t=0$ the induced current flows (viewed from +z):",
   ["clockwise", "counter-clockwise", "zero, because Φ = 0 at t = 0", "it alternates within the instant"], 0,
   [r"Correct: $d\Phi/dt\propto\cos0>0$ (increasing along +ẑ), so the induced field is $-\hat z$ ⇒ clockwise.", "That would add to the increasing flux.", "Φ = 0 but dΦ/dt is at its MAXIMUM.", "No."],
   ["Use dΦ/dt, not Φ.", r"$\frac{d}{dt}\sin\omega t=\omega\cos\omega t$."], r"$V(0)=-188.5$ V: clockwise current (Example 6-1).")
MC(S, "A9 N turns", "intermediate", "sheet", "Doubling the number of turns of a pickup coil (same area, same dB/dt) changes the emf by a factor of:",
   ["2", "4", "1", "1/2"], 0, ["Correct: V ∝ N.", "That's inductance (∝ N²).", "No.", "No."], ["V = −N dΦ/dt.", "Linear in N."], "×2.")
MC(S, "A9 find error", "exam", "Ch6 notes p1", r"FIND THE ERROR. “The loop has R_ext = 4 Ω and internal resistance 1 Ω, emf amplitude 6.9 mV, so I = 6.9/4 = 1.73 mA.”",
   ["The current must use the total resistance: 6.9/5 = 1.38 mA", "The emf should be divided by N", "Current should be 6.9×5", "No error"], 0,
   ["Correct (HW8 6.6).", "No N here.", "Ohm's law.", "Internal R missing."], [r"$I=V/R_{total}$.", "Series resistances add."], r"$I=6.90/(1+4)=1.38$ mA.", qtype="error")
MC(S, "Faraday integral setup", "exam", "sheet", r"SETUP. The emf around a closed contour C bounding S is:",
   [r"$\oint_C\mathbf E\cdot d\boldsymbol\ell=-\frac{d}{dt}\int_S\mathbf B\cdot d\mathbf s$", r"$\oint_C\mathbf B\cdot d\boldsymbol\ell=-\frac{d}{dt}\int_S\mathbf E\cdot d\mathbf s$", r"$\oint_C\mathbf E\cdot d\boldsymbol\ell=\frac{d}{dt}\int_S\mathbf B\cdot d\mathbf s$", r"$\int_S\mathbf E\cdot d\mathbf s=-\frac{d\Phi}{dt}$"], 0,
   ["Correct (integral Faraday; ds tied to C by the right-hand rule).", "E and B swapped.", "Sign.", "E is integrated around C, not over S."], ["Stokes on ∇×E = −∂B/∂t.", "emf = ∮E·dℓ."], r"$V_{emf}=\oint\mathbf E\cdot d\boldsymbol\ell=-d\Phi/dt$.", qtype="setup")

# =============================================================== 6-2
S = "6-2"


def t62_wire(p, grp):
    I0, f, y1, y2, b, Ri, Re = p
    w = 2 * math.pi * f
    k = MU0 * b / (2 * math.pi) * math.log(y2 / y1)
    V = k * I0 * w
    NUM(S, "A9 wire + loop", "exam", "modeled on HW8 6.6 (HW8 sol p3)",
        T(r"A long straight wire carries $I(t)=<<I0>>\cos(2\pi\cdot<<f>>\,t)$ A. A coplanar rectangular loop has its sides parallel to the wire at distances $<<y1>>$ m and $<<y2>>$ m, and its other side length is $b=<<b>>$ m. The loop has internal resistance $<<Ri>>$ Ω and an external resistor $<<Re>>$ Ω. Find $\Phi/I$, the amplitude of $V_{emf}$, and the amplitude of the induced current.",
          I0=I0, f=f, y1=y1, y2=y2, b=b, Ri=Ri, Re=Re),
        [("Φ/I", k, "Wb/A"), ("|V|", V, "V"), ("|I_ind|", V / (Ri + Re), "A")],
        [r"$B=\mu_0I/(2\pi y)$ varies across the loop, so integrate: $\Phi=\int_{y_1}^{y_2}\frac{\mu_0I}{2\pi y}b\,dy$.", r"$\Phi=\frac{\mu_0b}{2\pi}\ln\frac{y_2}{y_1}I(t)$; then $V=-d\Phi/dt$ and $I=V/(R_i+R_e)$."],
        T(r"$\Phi/I=\frac{\mu_0b}{2\pi}\ln\frac{y_2}{y_1}=<<k>>$ Wb/A; $|V|=(\Phi/I)I_0\omega=<<V>>$ V; $|I_{ind}|=<<I>>$ A.", k=k, V=V, I=V / (Ri + Re)), group=grp)


variants("6-2-wire", [(5, 1e4, 0.05, 0.15, 0.10, 1, 4), (10, 60, 0.02, 0.10, 0.5, 0.5, 0), (2, 1e6, 0.01, 0.02, 0.01, 0.1, 50), (20, 1e3, 0.1, 0.3, 0.2, 2, 8)], t62_wire)


def t62_lenz(p, grp):
    wt_lbl, wt = p
    c = math.cos(wt)
    ans = 2 if abs(c) < 1e-9 else (1 if c > 0 else 0)
    MC(S, "A10 Lenz vs time", "intermediate", "HW8 6.2 (HW8 sol p1–2)",
       T(r"$\mathbf B=\hat zB_0\sin\omega t$ threads a circular loop in the x–y plane. At $\omega t=<<w>>$ the induced current is along:", w=wt_lbl),
       [r"$+\hat\phi$ (CCW from above)", r"$-\hat\phi$ (CW from above)", "zero", r"$\hat z$"], ans,
       [("Correct: " if ans == 0 else "") + r"$+\hat\phi$ happens when the +ẑ flux is DEcreasing ($\cos\omega t<0$).",
        ("Correct: " if ans == 1 else "") + r"$-\hat\phi$ happens when the +ẑ flux is INcreasing ($\cos\omega t>0$).",
        ("Correct: " if ans == 2 else "") + r"Zero when $d\Phi/dt\propto\cos\omega t=0$.",
        "Current flows around the loop, not along its axis."],
       [r"$d\Phi/dt\propto\cos\omega t$.", "Increasing +ẑ flux ⇒ induced field −ẑ ⇒ clockwise from above."],
       T(r"$\cos(<<w>>)=<<c>>$ ⇒ <<r>>.", w=wt_lbl, c=0.0 if abs(c) < 1e-9 else c, r=["$+\\hat\\phi$", "$-\\hat\\phi$", "I = 0"][ans]), group=grp)


variants("6-2-lenz", [(r"\pi/4", math.pi / 4), (r"\pi/2", math.pi / 2), (r"3\pi/4", 3 * math.pi / 4), (r"5\pi/4", 5 * math.pi / 4), (r"7\pi/4", 7 * math.pi / 4)], t62_lenz)


def t62_spatial(p, grp):
    N, B0, a, w = p  # B = z B0 x cos(wt) over square 0<x<a, 0<y<a
    V = N * B0 * a**3 / 2 * w
    NUM(S, "A9 nonuniform B", "exam", "modeled on Ulaby 6-2 problems",
        T(r"A square loop ($N=<<N>>$ turns) occupies $0\le x\le<<a>>$, $0\le y\le<<a>>$ m in the x–y plane. $\mathbf B=\hat z\,<<B0>>\,x\cos(<<w>>t)$ T. Find the amplitude of $V_{emf}$.", N=str(N), a=a, B0=B0, w=w),
        [("|V|", V, "V")],
        [r"$\Phi=\int_0^a\int_0^aB_0x\cos\omega t\,dx\,dy$.", r"$=B_0\frac{a^3}{2}\cos\omega t$; differentiate."],
        T(r"$\Phi=\frac{B_0a^3}{2}\cos\omega t$, $|V|=N\frac{B_0a^3}{2}\omega=<<V>>$ V.", V=V), group=grp)


variants("6-2-spatial", [(1, 2.0, 0.1, 1e3), (10, 0.5, 0.2, 377), (50, 0.1, 0.05, 1e4)], t62_spatial)


def t62_tilt(p, grp):
    N, B0, A, th, w = p
    V = N * B0 * A * math.cos(math.radians(th)) * w
    NUM(S, "A9 tilted loop", "intermediate", "Example 6-1 idea",
        T(r"A uniform field of amplitude $<<B0>>$ T varying as $\cos(<<w>>t)$ makes an angle of $<<th>>^\circ$ with the normal of an $N=<<N>>$-turn coil of area $<<A>>$ m². Find the emf amplitude.", B0=B0, w=w, th=str(th), N=str(N), A=A),
        [("|V|", V, "V")],
        [r"Only $B\cos\theta$ (the normal component) gives flux.", r"$|V|=NB_0A\cos\theta\,\omega$."],
        T(r"$|V|=(<<N>>)(<<B0>>)(<<A>>)\cos<<th>>^\circ(<<w>>)=<<V>>$ V.", N=str(N), B0=B0, A=A, th=str(th), w=w, V=V), group=grp)


variants("6-2-tilt", [(10, 0.2, 0.01, 60, 1e3), (100, 0.05, 0.02, 30, 377), (1, 1.0, 0.5, 45, 10)], t62_tilt)

MC(S, "A10 emf largest", "exam", "Lec 1103 s3 iClicker (answer C = R)",
   r"$B(t)=B_0\sin\omega t$ threads a fixed loop. The magnitude of the induced emf is LARGEST when:",
   ["B crosses zero", "B is at its positive peak", "B is at its negative peak", "the emf is constant in time"], 0,
   [r"Correct: $|V|\propto|dB/dt|$, largest at the zero crossings (point R).", "dB/dt = 0 at a peak.", "dB/dt = 0 at a peak.", "It varies as cos ωt."],
   ["emf ∝ dB/dt, not B.", "Where is the slope of sin steepest?"], r"$|V|\propto|\cos\omega t|$, max where $\sin\omega t=0$.")
MC(S, "in-plane B", "intermediate", "Example 6-1", r"For a loop in the x–y plane with $\mathbf B=(\hat x4+\hat z2)\cos\omega t$, the flux is determined by:",
   [r"$B_z$ only", r"$B_x$ only", r"$|\mathbf B|$", r"$B_x+B_z$"], 0,
   [r"Correct: $d\mathbf s=\hat z\,ds$.", "Lies in the plane — no flux.", "Only the normal component.", "No."], ["Dot product with ds.", "ds ∥ ẑ."], r"$\Phi=\int B_z\,ds$.")
MC(S, "A9 setup", "exam", "HW8 6.6", r"SETUP. Flux of a long wire's field through a coplanar rectangle (sides parallel to the wire at y = d and d + w, length b):",
   [r"$\Phi=\int_d^{d+w}\frac{\mu_0I}{2\pi y}\,b\,dy$", r"$\Phi=\frac{\mu_0I}{2\pi d}\,bw$", r"$\Phi=\int_d^{d+w}\frac{\mu_0I}{2\pi y}\,dy$", r"$\Phi=\int_0^{b}\frac{\mu_0I}{2\pi y}\,w\,dy$"], 0,
   ["Correct.", "B is not uniform over the loop.", "Missing the strip length b.", "Wrong variable range."], ["B depends on y.", r"Strip area $b\,dy$."], r"$\Phi=\frac{\mu_0Ib}{2\pi}\ln\frac{d+w}{d}$.", qtype="setup")
MC(S, "transformer emf", "basic", "sheet", r"The transformer emf $V^{tr}$ is computed with:",
   [r"$-N\int_S\frac{\partial\mathbf B}{\partial t}\cdot d\mathbf s$ with S fixed", r"$\oint(\mathbf u\times\mathbf B)\cdot d\boldsymbol\ell$", r"$N\int_S\mathbf B\cdot d\mathbf s$", r"$-\oint\frac{\partial\mathbf E}{\partial t}\cdot d\boldsymbol\ell$"], 0,
   ["Correct.", "That's motional.", "That's linkage, not emf.", "No."], ["Stationary loop.", "Only B varies."], r"$V^{tr}=-N\int\partial_t\mathbf B\cdot d\mathbf s$.")
MC(S, "A9 find error", "exam", "Example 6-1", r"FIND THE ERROR. For Example 6-1 a student writes $\Phi=B_0\sqrt{2^2+3^2}\,\pi a^2\sin\omega t$.",
   ["Only the ẑ component (3B₀) threads the x–y loop", "Should use 2 + 3 = 5", "Should use sin² ωt", "No error"], 0,
   ["Correct.", "Components don't add like that.", "No.", "Overcounts the in-plane part."], ["Which component is normal to the loop?", "Dot product with ẑ."], r"$\Phi=3B_0\pi a^2\sin\omega t$.", qtype="error")
MC(S, "frequency scaling", "intermediate", "sheet", "If the frequency of the field threading a fixed loop doubles (same amplitude), the emf amplitude:",
   ["doubles", "halves", "is unchanged", "quadruples"], 0, ["Correct: V ∝ ω.", "No.", "No.", "No."], ["d/dt brings out ω.", "Linear in ω."], r"$|V|\propto\omega$.")

# =============================================================== 6-3
S = "6-3"


def t63_basic(p, grp):
    n, V1, RL = p
    V2 = V1 / n; I2 = V2 / RL; I1 = I2 / n; Rin = n**2 * RL
    NUM(S, "A11 ideal transformer", "intermediate" if n > 1 else "exam", "G3 / Lec 1103",
        T(r"An ideal transformer has $N_1/N_2=<<n>>$. The primary is driven by $<<V1>>$ V (rms) and the secondary feeds $R_L=<<RL>>$ Ω. Find $V_2$, $I_2$, $I_1$ and $R_{in}$.", n=n, V1=V1, RL=RL),
        [("V_2", V2, "V"), ("I_2", I2, "A"), ("I_1", I1, "A"), ("R_in", Rin, "Ω")],
        [r"$V_1/V_2=N_1/N_2$ and $I_1/I_2=N_2/N_1$.", r"$R_{in}=(N_1/N_2)^2R_L$; check $V_1I_1=V_2I_2$."],
        T(r"$V_2=<<V2>>$ V, $I_2=<<I2>>$ A, $I_1=<<I1>>$ A, $R_{in}=<<R>>$ Ω.", V2=V2, I2=I2, I1=I1, R=Rin), group=grp)


variants("6-3-basic", [(10, 120, 8), (5, 240, 50), (0.25, 10, 100), (20, 2400, 12)], t63_basic)


def t63_match(p, grp):
    Rin, RL = p
    n = math.sqrt(Rin / RL)
    NUM(S, "A11 matching", "intermediate", "Example 6-3a",
        T(r"Choose $N_1/N_2$ so that a $<<RL>>$ Ω load appears as $<<Rin>>$ Ω at the primary.", RL=RL, Rin=Rin),
        [("N_1/N_2", n, "")], [r"$R_{in}=(N_1/N_2)^2R_L$.", "Take the square root."], T(r"$N_1/N_2=\sqrt{<<Rin>>/<<RL>>}=<<n>>$.", Rin=Rin, RL=RL, n=n), group=grp)


variants("6-3-match", [(800, 8), (50, 300), (600, 4)], t63_match)


def t63_rev(p, grp):
    N1, V1, V2, I2 = p
    N2 = N1 * V2 / V1
    I1 = I2 * V2 / V1
    NUM(S, "A11 ratios reversed", "exam", "Lec 1103",
        T(r"An ideal transformer's primary has $N_1=<<N1>>$ turns and $V_1=<<V1>>$ V. The secondary must deliver $V_2=<<V2>>$ V at $I_2=<<I2>>$ A. Find $N_2$ and $I_1$.", N1=str(N1), V1=V1, V2=V2, I2=I2),
        [("N_2", N2, "turns"), ("I_1", I1, "A")],
        [r"$N_2=N_1V_2/V_1$.", r"Power balance: $I_1=V_2I_2/V_1$."], T(r"$N_2=<<N2>>$, $I_1=<<I1>>$ A.", N2=N2, I1=I1), group=grp)


variants("6-3-rev", [(500, 120, 12, 2), (200, 240, 6000, 0.01), (1000, 7200, 240, 50)], t63_rev)


def t63_src(p, grp):
    Vg, Rg, n, RL = p
    Rin = n**2 * RL
    I1 = Vg / (Rg + Rin)
    V1 = I1 * Rin
    V2 = V1 / n
    PL = V2**2 / RL
    NUM(S, "A11 source + transformer", "exam", "modeled on Ulaby 6-3 problems",
        T(r"A source $V_g=<<Vg>>$ V (rms) with internal resistance $R_g=<<Rg>>$ Ω drives the primary of an ideal transformer with $N_1/N_2=<<n>>$; the secondary feeds $R_L=<<RL>>$ Ω. Find $I_1$, $V_2$ and the power delivered to $R_L$.", Vg=Vg, Rg=Rg, n=n, RL=RL),
        [("I_1", I1, "A"), ("V_2", V2, "V"), ("P_L", PL, "W")],
        [r"Reflect the load: $R_{in}=(N_1/N_2)^2R_L$; then $I_1=V_g/(R_g+R_{in})$.", r"$V_1=I_1R_{in}$, $V_2=V_1N_2/N_1$, $P_L=V_2^2/R_L$ (= $I_1^2R_{in}$)."],
        T(r"$R_{in}=<<Rin>>$ Ω, $I_1=<<I1>>$ A, $V_1=<<V1>>$ V, $V_2=<<V2>>$ V, $P_L=<<P>>$ W.", Rin=Rin, I1=I1, V1=V1, V2=V2, P=PL), group=grp)


variants("6-3-src", [(10, 800, 10, 8), (100, 50, 2, 50), (20, 600, 5, 10)], t63_src)

MC(S, "A11 dc", "basic", "Example 6-3b", "A 12 V battery (dc) is connected to the primary of an ideal transformer. The steady-state secondary voltage is:",
   ["0", "12 V × N₂/N₁", "12 V × N₁/N₂", "12 V"], 0, ["Correct: constant current ⇒ constant flux ⇒ no emf.", "Only for ac.", "Inverted and ac-only.", "No."],
   ["Transformers work by Faraday.", "dΦ/dt for dc?"], "dc ⇒ dΦ/dt = 0 ⇒ V₂ = 0.")
MC(S, "A11 step-up", "basic", "Lec 1103", "A step-up transformer (N₂ > N₁) feeding a resistor:",
   ["raises voltage and lowers current by the same ratio", "raises both voltage and current", "raises power", "lowers voltage"], 0,
   ["Correct (power conserved).", "Would create power.", "Ideal ⇒ P₁ = P₂.", "That's step-down."], ["P₁ = P₂.", "V ratio N₂/N₁, I ratio N₁/N₂."], "V×(N₂/N₁), I×(N₁/N₂).")
MC(S, "A11 current ratio error", "exam", "Lec 1103", r"FIND THE ERROR: “$I_1/I_2=N_1/N_2$, so a 10:1 step-down transformer has 10× more primary current.”",
   [r"Wrong: $I_1/I_2=N_2/N_1$, so the primary current is 10× SMALLER", "Correct as stated", r"Wrong: $I_1/I_2=(N_1/N_2)^2$", r"Wrong: $I_1=I_2$"], 0,
   ["Correct — power balance V₁I₁ = V₂I₂.", "Would violate power conservation.", "That's the impedance ratio.", "No."], ["Use V₁I₁ = V₂I₂.", "V ratio is N₁/N₂."], r"$I_1/I_2=N_2/N_1$.", qtype="error")
MC(S, "A11 assumptions", "intermediate", "Lec 1103 / notes", "The 'ideal transformer' model assumes:",
   ["core μ → ∞ (all flux links both coils) and no losses", "an air core", "μ → 0", "the secondary is open-circuited"], 0,
   ["Correct.", "Air core leaks flux.", "No.", "Not required."], ["Same Φ links both windings.", "P₁ = P₂."], "Perfect coupling + lossless.")
MC(S, "A11 impedance", "exam", "Lec 1103", r"With $N_1/N_2=3$ and a load $Z_L=6+j3$ Ω, the impedance seen at the primary is:",
   [r"$54+j27$ Ω", r"$18+j9$ Ω", r"$0.67+j0.33$ Ω", r"$2+j1$ Ω"], 0,
   [r"Correct: $(3)^2Z_L$.", "Used n instead of n².", "Divided by n².", "Divided by n."], [r"$Z_{in}=(N_1/N_2)^2Z_L$.", "Works for complex Z too."], r"$9(6+j3)=54+j27$ Ω.")
MC(S, "A11 power", "intermediate", "G3", "For an ideal transformer V₁ = 120 V, I₁ = 0.15 A. The power delivered to the load is:",
   ["18 W", "1.8 W", "180 W", "depends on N₁/N₂"], 0, ["Correct: P₂ = P₁ = V₁I₁.", "No.", "No.", "Lossless ⇒ same power."], ["Ideal ⇒ lossless.", "P = VI."], "18 W.")
MC(S, "A11 ratio setup", "intermediate", "Lec 1103", r"SETUP. Why is $V_1/V_2=N_1/N_2$ for an ideal transformer?",
   [r"$V_1=-N_1\frac{d\Phi}{dt}$ and $V_2=-N_2\frac{d\Phi}{dt}$ with the SAME Φ", "Both windings carry the same current", "Energy conservation alone", "The windings have equal resistance"], 0,
   ["Correct.", "Currents differ.", "Gives the current ratio, not V.", "Ideal windings have no resistance."], ["Faraday applied to each coil.", "Shared core flux."], "Same dΦ/dt in both coils ⇒ voltage ∝ turns.", qtype="setup")
MC(S, "A11 matching concept", "basic", "Example 6-3a", "To make an 8 Ω speaker look like 800 Ω to an amplifier, N₁/N₂ should be:",
   ["10", "100", "0.1", "√8"], 0, ["Correct: √(800/8).", "That's the impedance ratio.", "Inverted.", "No."], [r"$R_{in}=n^2R_L$.", "Solve for n."], "n = 10.")

# =============================================================== 6-6 (+6-7)
S = "6-6"


def t66_rod(p, grp):
    l, u, B = p
    NUM(S, "A12 motional", "basic", "G4 / Ulaby 6-4 (used by 6-6)",
        T(r"A rod of length $<<l>>$ m moves at $<<u>>$ m/s perpendicular to itself and to a uniform $B=<<B>>$ T. Find the motional emf magnitude.", l=l, u=u, B=B),
        [("|V|", u * B * l, "V")], [r"$V^m=\int(\mathbf u\times\mathbf B)\cdot d\boldsymbol\ell$.", r"All perpendicular ⇒ $|V|=uBl$."],
        T(r"$|V|=uBl=<<V>>$ V.", V=u * B * l), group=grp)


variants("6-6-rod", [(0.5, 4, 0.3), (1.2, 10, 0.05), (0.2, 25, 1.5)], t66_rod)


def t66_bar(p, grp):
    B0, w, l, x0, u, t = p
    x = x0 + u * t
    Vtr = B0 * w * math.sin(w * t) * l * x
    Vm = -B0 * math.cos(w * t) * l * u
    NUM(S, "A12 both emfs", "exam", "Example 6-6a (modeled on Ulaby 6-6)",
        T(r"A conducting bar slides on two parallel rails $l=<<l>>$ m apart in the x–y plane; its position is $x(t)=<<x0>>+<<u>>t$ m (the circuit is closed at x = 0). $\mathbf B=\hat z\,<<B0>>\cos(<<w>>t)$ T. With $d\mathbf s=\hat z$, find $V^{tr}$, $V^m$ and the total $V_{emf}=-d\Phi/dt$ at $t=<<t>>$ s.", l=l, x0=x0, u=u, B0=B0, w=w, t=t),
        [("V^tr", Vtr, "V", 1e-9), ("V^m", Vm, "V", 1e-9), ("V_emf", Vtr + Vm, "V", 1e-9)],
        [r"$\Phi(t)=B_0\cos\omega t\cdot l\,x(t)$.", r"Product rule: $-\frac{d\Phi}{dt}=B_0\omega\sin\omega t\,l\,x-B_0\cos\omega t\,l\,\dot x$. The first piece is transformer, the second motional."],
        T(r"At t: x = <<x>> m. $V^{tr}=B_0\omega\sin\omega t\,lx=<<Vtr>>$ V, $V^m=-B_0\cos\omega t\,lu=<<Vm>>$ V, total $<<V>>$ V.", x=x, Vtr=Vtr, Vm=Vm, V=Vtr + Vm), group=grp)


variants("6-6-bar", [(0.2, 100, 0.5, 0.1, 2, 0.01), (1.0, 50, 0.2, 0.0, 5, 0.02), (0.5, 10, 1.0, 0.5, 1, 0.1), (0.1, 377, 0.3, 0.2, 3, 0.004)], t66_bar)


def t66_rails(p, grp):
    B, l, u, R = p
    V = u * B * l; I = V / R; F = I * l * B
    NUM(S, "A12 rails + R", "exam", "modeled on Ulaby 6-4/6-6 problems",
        T(r"A bar slides at constant $u=<<u>>$ m/s on rails $l=<<l>>$ m apart, closed by a resistor $R=<<R>>$ Ω, in a static uniform $B=<<B>>$ T perpendicular to the rails' plane. Find the emf, the current, and the force needed to keep the bar moving.", u=u, l=l, R=R, B=B),
        [("V", V, "V"), ("I", I, "A"), ("F", F, "N")],
        [r"$V=uBl$, $I=V/R$.", r"Magnetic force on the bar $IlB$ opposes the motion (Lenz); the pull must balance it."],
        T(r"$V=<<V>>$ V, $I=<<I>>$ A, $F=IlB=<<F>>$ N (power $Fu=V^2/R=<<P>>$ W).", V=V, I=I, F=F, P=F * u), group=grp)


variants("6-6-rails", [(0.5, 0.4, 3, 2), (1.2, 0.1, 10, 0.5), (0.2, 1.0, 5, 10)], t66_rails)


def t66_disp(p, grp):
    C, V0, f = p
    Id = C * V0 * 2 * math.pi * f
    NUM(S, "6-7 displacement", "intermediate", "Ch6 notes (6-7 bonus)",
        T(r"A capacitor $C=<<C>>$ F has $V=<<V0>>\cos(2\pi\cdot<<f>>\,t)$ V across it. Find the amplitude of the displacement current in the gap.", C=C, V0=V0, f=f),
        [("|I_d|", Id, "A")], [r"$I_d=\int\partial_t\mathbf D\cdot d\mathbf s=C\,dV/dt$.", r"Amplitude $CV_0\omega$."], T(r"$|I_d|=CV_0\omega=<<I>>$ A (equals the wire current).", I=Id), group=grp)


variants("6-6-disp", [(1e-6, 10, 1e3), (10e-12, 5, 1e9), (47e-9, 100, 60)], t66_disp)

MC(S, "A12 uniform static B", "intermediate", "Example 6-6b",
   "A rigid loop translates (no rotation) through a uniform, static B. The net emf around the loop is:",
   ["zero — the motional emfs on opposite sides cancel", "uBl", "2uBl", "depends on the loop's resistance"], 0,
   ["Correct: Φ is constant.", "Only for one rod.", "They cancel, not add.", "No."], ["Is the flux changing?", "Total-derivative form of Faraday."], "dΦ/dt = 0 ⇒ V = 0.")
MC(S, "A12 total emf", "exam", "sheet / Example 6-6a", "When both B changes in time AND the loop moves, the total emf is:",
   [r"$V^{tr}+V^m=-\int_S\partial_t\mathbf B\cdot d\mathbf s+\oint(\mathbf u\times\mathbf B)\cdot d\boldsymbol\ell$", r"$V^{tr}$ only", r"$V^m$ only", r"$V^{tr}\times V^m$"], 0,
   ["Correct (= −dΦ/dt with the total derivative).", "Misses the motion.", "Misses the time variation.", "No."], ["Two sources of emf.", "Product rule on Φ = B·A(t)."], "Sum of both terms.")
MC(S, "A12 polarity", "intermediate", "G4", r"A rod along $\hat y$ moves with $\mathbf u=\hat xu$ in $\mathbf B=\hat zB$. The end at higher potential is the:",
   ["−y end", "+y end", "neither — no emf", "depends on the rod length"], 0,
   [r"Correct: $\mathbf u\times\mathbf B=uB(\hat x\times\hat z)=-\hat yuB$, pushing positive charge toward −y.", "Sign of x̂ × ẑ.", "u ⟂ B ⇒ emf ≠ 0.", "No."], [r"Force on + charges is $q\mathbf u\times\mathbf B$.", r"$\hat x\times\hat z=-\hat y$."], r"$\mathbf u\times\mathbf B\propto-\hat y$ ⇒ −y end is +.")
MC(S, "A12 parallel motion", "basic", "Ulaby 6-4", r"A rod moves PARALLEL to a uniform B. Its motional emf is:", ["zero", "uBl", "uBl/2", "infinite"], 0,
   [r"Correct: $\mathbf u\times\mathbf B=0$.", "Needs u ⟂ B.", "No.", "No."], ["Cross product of parallel vectors.", "u × B."], "Zero.")
MC(S, "6-7 displacement", "basic", "Ch6 notes (6-7)", r"Displacement current density is defined as:",
   [r"$\mathbf J_d=\partial\mathbf D/\partial t$", r"$\mathbf J_d=\sigma\mathbf E$", r"$\mathbf J_d=\partial\mathbf B/\partial t$", r"$\mathbf J_d=\nabla\times\mathbf H$"], 0,
   ["Correct (sheet).", "That's conduction current.", "No.", "That's total current."], ["Maxwell's added term.", "On the sheet."], r"$\mathbf J_d=\partial\mathbf D/\partial t$.")
MC(S, "6-7 why", "intermediate", "Ch6 notes (6-7)", "Why is displacement current needed in Ampère's law?",
   ["so the same current is found through any surface bounded by a loop, e.g. one passing through a capacitor gap", "to account for magnetic monopoles", "to make ∇·B = 0", "to describe resistors"], 0,
   ["Correct — keeps ∇·J consistent with charge conservation.", "No monopoles.", "Unrelated.", "No."], ["Think about a charging capacitor.", "Surface through the gap."], r"$I_d=C\,dV/dt$ equals the wire current.")
MC(S, "A12 setup", "exam", "Example 6-6a", r"SETUP. Bar on rails, $x(t)$, width l, $\mathbf B=\hat zB_0\cos\omega t$. The flux used in $V=-d\Phi/dt$ is:",
   [r"$\Phi=B_0\cos\omega t\;l\,x(t)$", r"$\Phi=B_0\,l\,x(t)$", r"$\Phi=B_0\cos\omega t\;l$", r"$\Phi=B_0\omega\sin\omega t\;l\,x(t)$"], 0,
   ["Correct — product rule gives both emfs.", "Drops the time variation.", "Drops the area change.", "That's already −dB/dt."], ["Flux = B × area, both vary.", "Area = l x(t)."], r"$\Phi=B_0\cos\omega t\,l\,x(t)$.", qtype="setup")

# =============================================================== 1-4
S = "1-4"


def t14_parse(p, grp):
    A, fn, w, sgn, b, ph = p
    f = w / (2 * math.pi); lam = 2 * math.pi / b; up = w / b * (1 if sgn == "-" else -1)
    NUM(S, "A13 read a wave", "intermediate", "modeled on HW8 1.4",
        T(r"$y(x,t)=<<A>>\<<fn>>(<<w>>t<<s>><<b>>x<<ph>>)$ (x in m, t in s). Find f, λ, and the phase velocity $u_p$ (positive for +x travel, negative for −x).", A=A, fn=fn, w=w, s=sgn, b=b, ph=ph),
        [("f", f, "Hz"), ("λ", lam, "m"), ("u_p", up, "m/s")],
        [r"$f=\omega/2\pi$, $\lambda=2\pi/\beta$, $|u_p|=\omega/\beta$.", "Opposite signs on t and x ⇒ +x; same signs ⇒ −x."],
        T(r"$f=<<f>>$ Hz, $\lambda=<<l>>$ m, $u_p=<<u>>$ m/s (<<d>>).", f=f, l=lam, u=up, d="+x" if sgn == "-" else "−x"), group=grp)


variants("1-4-parse", [(2, "sin", 4 * math.pi, "+", 10 * math.pi, ""), (5, "cos", 2 * math.pi * 1e6, "-", 0.02 * math.pi, r"+\pi/3"),
                       (3, "cos", 6e9, "-", 30, r"-\pi/4"), (10, "sin", 100, "+", 0.5, "")], t14_parse)


def t14_fl(p, grp):
    f, up = p
    NUM(S, "A13 λ and β", "basic", "sheet", T(r"A wave has $f=<<f>>$ Hz and travels at $<<u>>$ m/s. Find λ and β.", f=f, u=up),
        [("λ", up / f, "m"), ("β", 2 * math.pi * f / up, "rad/m")], [r"$\lambda=u_p/f$.", r"$\beta=2\pi/\lambda$."],
        T(r"$\lambda=<<l>>$ m, $\beta=<<b>>$ rad/m.", l=up / f, b=2 * math.pi * f / up), group=grp)


variants("1-4-fl", [(1e9, 3e8), (60, 3e8), (2.4e9, 2e8)], t14_fl)


def t14_loss(p, grp):
    A, al, frac, x1 = p
    xd = -math.log(frac) / al
    NUM(S, "A13 attenuation", "exam", "sheet / Ulaby 1-4",
        T(r"$y=<<A>>e^{-<<al>>x}\cos(\omega t-\beta x)$ (x in m). Find the amplitude at $x=<<x1>>$ m and the distance at which the amplitude falls to <<p>>% of its value at x = 0.", A=A, al=al, x1=x1, p=frac * 100),
        [("amp", A * math.exp(-al * x1), ""), ("x", xd, "m")],
        [r"Amplitude envelope $Ae^{-\alpha x}$.", r"Solve $e^{-\alpha x}=p$ ⇒ $x=-\ln p/\alpha$."],
        T(r"Amplitude $=<<a>>$; $x=-\ln(<<p>>)/<<al>>=<<x>>$ m.", a=A * math.exp(-al * x1), p=frac, al=al, x=xd), group=grp)


variants("1-4-loss", [(10, 0.2, 0.1, 2), (5, 0.05, 0.5, 10), (100, 1.5, 0.01, 1)], t14_loss)


def t14_er(p, grp):
    w, b = p
    up = w / b
    NUM(S, "A13 εr from u_p", "intermediate", "G14",
        T(r"$v=3\cos(<<w>>t-<<b>>z)$ in a non-magnetic medium. Find $u_p$ and $\varepsilon_r$.", w=w, b=b),
        [("u_p", up, "m/s"), ("ε_r", (C0 / up) ** 2, "")], [r"$u_p=\omega/\beta$.", r"$u_p=c/\sqrt{\varepsilon_r}$ ⇒ $\varepsilon_r=(c/u_p)^2$."],
        T(r"$u_p=<<u>>$ m/s, $\varepsilon_r=<<e>>$.", u=up, e=(C0 / up) ** 2), group=grp)


variants("1-4-er", [(2 * math.pi * 1e9, 30), (2 * math.pi * 1e8, 4), (1e10, 100)], t14_er)


def t14_eval(p, grp):
    A, w, b, ph, x, t = p
    y = A * math.cos(w * t - b * x + ph)
    NUM(S, "A13 evaluate", "exam", "sheet",
        T(r"$y(x,t)=<<A>>\cos(<<w>>t-<<b>>x+<<ph>>)$ (angles in rad). Find y at $x=<<x>>$ m, $t=<<t>>$ s.", A=A, w=w, b=b, ph=ph, x=x, t=t),
        [("y", y, "", 1e-3 * A)], ["Plug in; the argument is in RADIANS.", r"Compute $\omega t-\beta x+\phi_0$ first."],
        T(r"Argument $=<<arg>>$ rad, $y=<<y>>$.", arg=w * t - b * x + ph, y=y), group=grp)


variants("1-4-eval", [(5, 100, 2, 0.5, 1, 0.01), (2, 2 * math.pi, math.pi, 0, 0.25, 0.5), (10, 1e3, 5, -1, 0.3, 0.002)], t14_eval)

MC(S, "A13 direction", "basic", "Lec 1105 / HW8 1.4", r"$y=2\sin(4\pi t+10\pi x)$ travels in the:", ["−x direction", "+x direction", "standing (no travel)", "+y direction"], 0,
   ["Correct: same signs ⇒ −x.", "Opposite signs would be +x.", "It is a single traveling term.", "Varies with x."], ["Constant-phase point: 4πt + 10πx = const.", "x must decrease as t grows."], "−x at 0.4 m/s.")
MC(S, "A13 iClicker u_p", "exam", "Lec 1117 s1 iClicker (answer A)", r"For $v=Ae^{-Bz}\cos(Ct-Dz+E)$, the phase velocity is:",
   ["C/D", "D/C", "C/B", "AC/D"], 0, ["Correct: ω/β.", "Inverted.", "B is the attenuation.", "Amplitude doesn't affect speed."], ["Identify ω and β.", "u_p = ω/β."], r"$u_p=C/D$ in the +z direction.")
MC(S, "A13 wavelength trap", "intermediate", "Lec 1105", r"For $\cos(\omega t-25x)$, λ equals:", ["0.251 m", "25 m", "0.04 m", "157 m"], 0,
   ["Correct: 2π/25.", "That's β.", "1/β, missing 2π.", "2π·25."], [r"$\beta=2\pi/\lambda$.", "β = 25 rad/m."], r"$\lambda=2\pi/25=0.251$ m.")
MC(S, "A13 snapshot", "intermediate", "Lec 1105", "Increasing t in cos(ωt − βx) shifts the waveform pattern:",
   ["toward +x", "toward −x", "up", "it doesn't move"], 0, ["Correct.", "That's ωt + βx.", "No.", "It travels."], ["Follow a crest.", "x = (ωt − const)/β."], "+x.")
MC(S, "A13 phase ref", "exam", "HW8 1.4", r"For $y=4\sin(\omega t-\beta x+\pi/6)$, written in the cosine reference, the phase constant is:",
   [r"$-\pi/3$", r"$\pi/6$", r"$2\pi/3$", r"$-\pi/6$"], 0, [r"Correct: $\sin\theta=\cos(\theta-\pi/2)$ ⇒ π/6 − π/2 = −π/3.", "That's the sine reference.", "Added π/2 instead of subtracting.", "No."],
   [r"$\sin\theta=\cos(\theta-\pi/2)$.", "Subtract π/2."], r"$-\pi/3$.")
MC(S, "A13 frequency vs period", "basic", "sheet", "A wave has ω = 2π × 50 rad/s. Its period is:", ["20 ms", "50 s", "0.159 s", "314 ms"], 0,
   ["Correct: T = 1/f = 1/50.", "Inverted.", "1/(2π).", "No."], ["f = ω/2π.", "T = 1/f."], "T = 20 ms.")

# =============================================================== 1-5
S = "1-5"


def t15_lam(p, grp):
    name, f = p
    NUM(S, "A14 spectrum λ", "basic", "Lec 1105 (EM spectrum)", T(r"Find the free-space wavelength of <<n>> at $f=<<f>>$ Hz.", n=name, f=f),
        [("λ", C0 / f, "m")], [r"$\lambda=c/f$.", r"$c=3\times10^8$ m/s."], T(r"$\lambda=<<l>>$ m.", l=C0 / f), group=grp)


variants("1-5-lam", [("a Wi-Fi signal", 2.4e9), ("an FM station", 100e6), ("a 60 Hz power line", 60), ("a 5G mm-wave link", 28e9)], t15_lam)


def t15_f(p, grp):
    name, lam = p
    NUM(S, "A14 spectrum f", "basic", "Lec 1105", T(r"Find the frequency of <<n>> with free-space wavelength <<l>> m.", n=name, l=lam),
        [("f", C0 / lam, "Hz")], [r"$f=c/\lambda$.", "Watch nm → m."], T(r"$f=<<f>>$ Hz.", f=C0 / lam), group=grp)


variants("1-5-f", [("green light", 500e-9), ("an X-ray", 1e-10), ("a thermal IR emission", 10e-6)], t15_f)


def t15_el(p, grp):
    l, f, er = p
    r = l * f * math.sqrt(er) / C0
    NUM(S, "A14 electrical length", "exam", "Lec 1112 s1 iClicker / 2-1 link",
        T(r"A line of length $<<l>>$ m in a medium with $\varepsilon_r=<<er>>$ carries a <<f>> Hz signal. Find $l/\lambda$.", l=l, er=er, f=f),
        [("l/λ", r, "")], [r"$\lambda=c/(f\sqrt{\varepsilon_r})$.", r"If $l/\lambda\gtrsim0.01$ treat it as a transmission line."],
        T(r"$\lambda=<<lam>>$ m, $l/\lambda=<<r>>$.", lam=C0 / (f * math.sqrt(er)), r=r), group=grp)


variants("1-5-el", [(1000, 60, 1), (0.1, 3e9, 4), (0.02, 1e9, 2.25)], t15_el)

bands = ["radio", "microwave", "infrared", "visible", "ultraviolet", "X-ray", "gamma ray"]
for (f, k) in [(1e6, 0), (10e9, 1), (30e12, 2), (5.5e14, 3), (3e15, 4), (3e18, 5)]:
    MC(S, "A14 classify band", "basic", "Lec 1105 (spectrum figure)", T(r"Radiation at $f=<<f>>$ Hz belongs to which band?", f=f),
       bands[min(max(0, k - 1), 3):min(max(0, k - 1), 3) + 4], k - min(max(0, k - 1), 3),
       [("Correct." if (i == k - min(max(0, k - 1), 3)) else "Order: radio < microwave < IR < visible < UV < X-ray < gamma.") for i in range(4)],
       [r"Compute $\lambda=c/f$.", "Visible ≈ 400–700 nm ≈ 430–750 THz."], T(r"$\lambda=<<l>>$ m ⇒ " + bands[k] + ".", l=C0 / f), group="1-5-band")
MC(S, "A14 order", "exam", "Lec 1105", "Which list is in order of INCREASING frequency?",
   ["radio, microwave, infrared, ultraviolet, X-ray", "microwave, radio, visible, X-ray, UV", "X-ray, UV, visible, IR, radio", "radio, infrared, microwave, visible, gamma"], 0,
   ["Correct.", "Radio is below microwave.", "That's decreasing.", "IR and microwave swapped."], ["Longest λ = lowest f.", "Radio first."], "radio < μwave < IR < visible < UV < X < γ.")
MC(S, "A14 ionizing", "exam", "Lec 1105", "Ionizing radiation begins roughly at:", ["ultraviolet", "infrared", "microwave", "visible red"], 0,
   ["Correct — UV and above.", "Too low.", "Too low.", "Too low."], ["Photon energy ∝ f.", "Sunburn."], "UV and above (X, γ).")
MC(S, "A14 visible", "basic", "Lec 1105", "Visible light wavelengths span approximately:", ["400–700 nm", "4–7 μm", "400–700 μm", "4–7 nm"], 0,
   ["Correct.", "Infrared.", "Far IR.", "X-ray/UV range."], ["Violet to red.", "Hundreds of nm."], "≈ 400–700 nm.")
MC(S, "A14 speed", "basic", "Lec 1105", "In vacuum, a 1 kHz radio wave and a gamma ray travel at:", ["the same speed c", "different speeds; gamma faster", "different speeds; radio faster", "speed ∝ wavelength"], 0,
   ["Correct.", "No.", "No.", "No."], ["All EM waves in vacuum.", "c = 3e8."], "Both at c.")

# =============================================================== 1-6 (complex numbers + phasors)
S = "1-6"


def t16_polar(p, grp):
    z = p
    NUM(S, "A15 rect → polar", "intermediate", "modeled on HW8 1.17",
        T(r"Write $z=<<z>>$ in polar form: find $|z|$ and θ (degrees, in (−180°, 180°]).", z=z),
        [("|z|", abs(z), ""), ("θ", deg(z), "°", ANG)],
        [r"$|z|=\sqrt{x^2+y^2}$.", "If x < 0, add 180° to tan⁻¹(y/x) (quadrant check)."],
        T(r"$|z|=<<m>>$, θ = <<t>>°.", m=abs(z), t=f"{deg(z):.2f}"), group=grp)


variants("1-6-polar", [(-4 + 3j), (3 - 2j), (-2 - 5j), (0.5 + 1.2j)], t16_polar)


def t16_mul(p, grp):
    z1, z2 = p
    NUM(S, "A15 product & ratio", "exam", "HW8 1.17 (HW8 sol p5–6)",
        T(r"$z_1=<<a>>$, $z_2=<<b>>$. Find $z_1z_2$ and $z_1/z_2$ in polar form.", a=z1, b=z2),
        [("|z1z2|", abs(z1 * z2), ""), ("∠z1z2", deg(z1 * z2), "°", ANG), ("|z1/z2|", abs(z1 / z2), ""), ("∠z1/z2", deg(z1 / z2), "°", ANG)],
        ["Convert each to polar first (check quadrants).", "Multiply/divide magnitudes; add/subtract angles; then wrap into (−180°, 180°]."],
        T(r"$z_1z_2=<<p>>$, $z_1/z_2=<<q>>$.", p=f"{abs(z1*z2):.3g}" + r"\angle" + f"{deg(z1*z2):.2f}" + r"^\circ", q=f"{abs(z1/z2):.3g}" + r"\angle" + f"{deg(z1/z2):.2f}" + r"^\circ"), group=grp)


variants("1-6-mul", [((3 - 2j), (-4 + 3j)), ((1 + 1j), (3 + 1j)), ((-2 + 1j), (1 - 3j))], t16_mul)


def t16_gam(p, grp):
    ZL, Z0 = p
    G = (ZL - Z0) / (ZL + Z0)
    NUM(S, "A15 Γ-style ratio", "exam", "Lec 1119 s1 iClicker / G15",
        T(r"Evaluate $\frac{(<<ZL>>)-<<Z0>>}{(<<ZL>>)+<<Z0>>}$ in polar form.", ZL=ZL, Z0=Z0),
        [("magnitude", abs(G), ""), ("angle", deg(G), "°", ANG)],
        ["Numerator and denominator separately in polar form.", "Watch the quadrant of the numerator."],
        T(r"$<<n>>/(<<d>>)=<<m>>\angle<<a>>^\circ$.", n=ZL - Z0, d=ZL + Z0, m=abs(G), a=f"{deg(G):.2f}"), group=grp)


variants("1-6-gam", [((30 + 40j), 75), ((100 + 50j), 50), ((25 - 75j), 50)], t16_gam)


def t16_pow(p, grp):
    z, n = p
    w = z**n
    NUM(S, "A15 powers", "intermediate", "HW8 1.17", T(r"Find $z^{<<n>>}$ for $z=<<z>>$ in polar form.", n=str(n), z=z),
        [("|z^n|", abs(w), ""), ("angle", deg(w), "°", ANG)], [r"$z^n=|z|^ne^{jn\theta}$.", "Wrap the angle into (−180°, 180°]."],
        T(r"$z^{<<n>>}=<<m>>\angle<<a>>^\circ$.", n=str(n), m=abs(w), a=f"{deg(w):.2f}"), group=grp)


variants("1-6-pow", [((3 - 2j), 3), ((1 + 2j), 2)], t16_pow)


def t16_phasor(p, grp):
    txt, ph = p
    NUM(S, "A16 time → phasor", "exam", "modeled on HW8 1.28",
        T(r"Find the phasor (cosine reference) of $<<t>>$: magnitude and angle in degrees.", t=txt),
        [("|V|", abs(ph), ""), ("angle", deg(ph), "°", ANG)],
        [r"Use $\sin x=\cos(x-90^\circ)$ and $-\cos x=\cos(x+180^\circ)$.", "Add phasors in rectangular form if there are two terms."],
        T(r"Phasor $=<<m>>\angle<<a>>^\circ$.", m=abs(ph), a=f"{deg(ph):.2f}"), group=grp)


def P(A, d):
    return A * cmath.exp(1j * math.radians(d))


variants("1-6-phasor", [(r"12\sin(\omega t+45^\circ)", P(12, -45)), (r"-2\cos(\omega t+135^\circ)", P(2, -45)),
                        (r"4\sin(\omega t+60^\circ)+3\cos(\omega t-30^\circ)", P(7, -30)),
                        (r"5\cos(\omega t+20^\circ)+5\sin(\omega t+20^\circ)", P(5, 20) + P(5, -70))], t16_phasor)


def t16_rl(p, grp):
    Vm, fn, phi, w, R, L, C = p
    ref = phi - 90 if fn == "sin" else phi
    Vs = P(Vm, ref)
    Z = R + (1j * w * L if L else 0) + (1 / (1j * w * C) if C else 0)
    I = Vs / Z
    elem = (T(r"$L=<<L>>$ H", L=L) if L else T(r"$C=<<C>>$ F", C=C))
    NUM(S, "A16 phasor circuit", "exam", "Example 1-4 (Lec 1105 s25–26)",
        T(r"$v_s(t)=<<Vm>>\<<fn>>(<<w>>t<<phi>>^\circ)$ V drives a series R–<<e>> circuit with $R=<<R>>$ Ω and <<elem>>. Find the current phasor $\tilde I$ (magnitude, angle in degrees, cosine reference).",
          Vm=Vm, fn=fn, w=w, phi=(f"+{phi}" if phi >= 0 else str(phi)), e="L" if L else "C", R=R, elem=elem),
        [("|I|", abs(I), "A"), ("∠I", deg(I), "°", ANG)],
        [r"Cosine reference first: $\sin(x)=\cos(x-90^\circ)$.", r"$Z=R+j\omega L$ or $R+1/(j\omega C)$; $\tilde I=\tilde V_s/Z$."],
        T(r"$\tilde V_s=<<Vm>>\angle<<ref>>^\circ$, $Z=<<Z>>$ Ω, $\tilde I=<<m>>\angle<<a>>^\circ$ A.", Vm=Vm, ref=str(ref), Z=Z, m=abs(I), a=f"{deg(I):.2f}"), group=grp)


variants("1-6-rl", [(15, "sin", -30, 4e4, 3, 1e-4, 0), (10, "cos", 0, 1e3, 100, 0, 10e-6), (20, "sin", 45, 1e4, 50, 5e-3, 0)], t16_rl)

MC(S, "A16 iClicker", "exam", "Lec 1105 iClicker (answer D)", r"The phasor $\tilde V=j5$ corresponds to $v(t)=$",
   [r"$5\cos\omega t$", r"$5\sin\omega t$", r"$j5\cos\omega t$", r"$-5\sin\omega t$"], 3,
   ["Angle 0 — that's 5.", r"That's phasor $-j5$.", "Time functions are real.", r"Correct: $j5=5e^{j90^\circ}$ ⇒ $5\cos(\omega t+90^\circ)=-5\sin\omega t$."],
   [r"$j=e^{j\pi/2}$.", r"$\cos(x+90^\circ)=-\sin x$."], r"$v=\mathrm{Re}\{5e^{j\pi/2}e^{j\omega t}\}=-5\sin\omega t$.")
MC(S, "A15 1/j", "basic", "Lec 1105", r"$1/j$ equals:", [r"$-j$", r"$j$", "−1", "1"], 0,
   [r"Correct: $\frac1j\cdot\frac{j}{j}=\frac{j}{-1}$.", "Sign.", "No.", "No."], [r"Multiply by j/j.", r"$j^2=-1$."], r"$1/j=-j$.")
MC(S, "A15 quadrant", "exam", "HW8 1.17", r"FIND THE ERROR: “$z=-4+j3$, so θ = tan⁻¹(3/−4) = −36.87°.”",
   ["x < 0, so add 180°: θ = 143.13°", "Should be +36.87°", "Should be −143.13°", "No error"], 0,
   ["Correct — second quadrant.", "Still wrong quadrant (first).", "Third quadrant — wrong.", "The calculator's tan⁻¹ only covers −90° to 90°."], ["Plot z.", "Real part negative, imaginary positive."], "143.13°.", qtype="error")
MC(S, "A16 derivative", "basic", "sheet", r"In the phasor domain, $\frac{d}{dt}$ becomes:", [r"multiplication by $j\omega$", r"division by $j\omega$", r"multiplication by ω", r"multiplication by $-j\omega$"], 0,
   ["Correct.", "That's integration.", "Missing j (90° shift).", "Sign."], [r"$\frac{d}{dt}e^{j\omega t}=j\omega e^{j\omega t}$.", "On the sheet."], r"$d/dt\to j\omega$.")
MC(S, "A16 Z_C", "intermediate", "Lec 1105", r"The impedance of a capacitor C at angular frequency ω is:", [r"$-j/(\omega C)$", r"$j\omega C$", r"$j/(\omega C)$", r"$1/(\omega C)$"], 0,
   ["Correct: 1/(jωC).", "That's admittance.", "Sign.", "Missing the phase."], [r"$i=C\,dv/dt$ ⇒ $\tilde I=j\omega C\tilde V$.", "Invert it."], r"$Z_C=1/(j\omega C)=-j/(\omega C)$.")
MC(S, "A16 back to time", "intermediate", "HW8 1.27", r"$\tilde V=-5e^{j60^\circ}$ corresponds to:",
   [r"$5\cos(\omega t-120^\circ)$", r"$-5\cos(\omega t-60^\circ)$", r"$5\cos(\omega t+60^\circ)$", r"$-5\cos(\omega t+120^\circ)$"], 0,
   [r"Correct: $-1=e^{\pm j180^\circ}$ ⇒ $5e^{j240^\circ}=5e^{-j120^\circ}$.", "Angle sign wrong.", "Lost the minus.", "Equals 5cos(ωt − 60°), a different signal."],
   [r"$-1=e^{j180^\circ}$.", "Wrap 240° to −120°."], r"$5\cos(\omega t-120^\circ)$ (HW8 1.27a: $5\cos(\omega t-2\pi/3)$).")
MC(S, "A16 spatial phasor", "exam", "Lec 1105 (1-7.2)", r"The phasor $\tilde V(z)=V_0e^{+j\beta z}$ represents a wave traveling in:",
   ["−z", "+z", "no direction (standing)", "+x"], 0, [r"Correct: $\cos(\omega t+\beta z)$ — same signs.", r"+z is $e^{-j\beta z}$.", "Single exponential is traveling.", "No."],
   [r"Multiply by $e^{j\omega t}$ and take Re.", "Use the direction rule."], r"$v=V_0\cos(\omega t+\beta z)$ ⇒ −z.")
MC(S, "A15 conjugate", "basic", "Lec 1105", r"For $z=3-j4$, $zz^*$ equals:", ["25", "−7", "9 + j16", "5"], 0,
   [r"Correct: $|z|^2$.", r"That's $z^2$'s real part.", "No.", "That's |z|."], [r"$zz^*=|z|^2$.", "3² + 4²."], "25.")

# =============================================================== 7-1
S = "7-1"


def t71_lt(p, grp):
    name, sig, er, f = p
    r = sig / (2 * math.pi * f * er * EPS0)
    NUM(S, "A17 loss tangent", "intermediate", "Lec 1110 / G6",
        T(r"<<n>> has σ = <<s>> S/m and $\varepsilon_r=<<e>>$. Find $\varepsilon''/\varepsilon'=\sigma/\omega\varepsilon$ at <<f>> Hz.", n=name, s=sig, e=er, f=f),
        [("σ/ωε", r, "")], [r"$\varepsilon_c=\varepsilon-j\sigma/\omega$.", r"ratio $=\sigma/(2\pi f\varepsilon_r\varepsilon_0)$; ≫1 good conductor, ≪1 low-loss dielectric."],
        T(r"$\sigma/\omega\varepsilon=<<r>>$ ⇒ <<c>>.", r=r, c="good conductor" if r > 100 else ("low-loss dielectric" if r < 0.01 else "quasi-conductor")), group=grp)


variants("7-1-lt", [("Seawater", 4, 80, 1e6), ("Seawater", 4, 80, 10e9), ("Dry soil", 1e-4, 3, 1e6), ("Copper", 5.8e7, 1, 1e9)], t71_lt)


def t71_H(p, grp):
    E0, er = p
    eta = ETA0 / math.sqrt(er)
    NUM(S, "A17 H from E", "exam", "G5 (Lec 1110 phasor Maxwell)",
        T(r"$\tilde{\mathbf E}=\hat x\,<<E0>>e^{-jkz}$ V/m in a lossless non-magnetic medium with $\varepsilon_r=<<er>>$. Use $\nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$ to find $|\tilde H|$ (A/m) and the intrinsic impedance.", E0=E0, er=er),
        [("|H|", E0 / eta, "A/m"), ("η", eta, "Ω")],
        [r"$\nabla\times\hat xE_x=\hat y\,\partial_zE_x=-jkE_0e^{-jkz}\hat y$.", r"$\tilde H_y=\frac{k}{\omega\mu}E_0e^{-jkz}=E_0/\eta$, $\eta=\eta_0/\sqrt{\varepsilon_r}$ with $\eta_0=120\pi$."],
        T(r"$\eta=<<eta>>$ Ω, $|\tilde H|=<<H>>$ A/m along $+\hat y$.", eta=eta, H=E0 / eta), group=grp)


variants("7-1-H", [(10, 1), (5, 4), (100, 2.25)], t71_H)


def t71_ec(p, grp):
    sig, er, f = p
    epp = sig / (2 * math.pi * f * EPS0)
    NUM(S, "A17 complex permittivity", "exam", "Lec 1110",
        T(r"Write $\varepsilon_c/\varepsilon_0=\varepsilon_r'-j\varepsilon_r''$ for a medium with $\varepsilon_r=<<er>>$, σ = <<s>> S/m at f = <<f>> Hz. Find $\varepsilon_r'$ and $\varepsilon_r''$.", er=er, s=sig, f=f),
        [("ε_r'", er, ""), ("ε_r''", epp, "")], [r"$\varepsilon_c=\varepsilon-j\sigma/\omega$.", r"$\varepsilon_r''=\sigma/(\omega\varepsilon_0)$."],
        T(r"$\varepsilon_r'=<<a>>$, $\varepsilon_r''=<<b>>$.", a=er, b=epp), group=grp)


variants("7-1-ec", [(0.01, 4, 1e8), (4, 80, 1e9), (1e-3, 10, 1e6)], t71_ec)


def t71_fx(p, grp):
    sig, er = p
    f = sig / (2 * math.pi * er * EPS0)
    NUM(S, "A17 transition", "exam", "Lec 1110", T(r"At what frequency does a medium with σ = <<s>> S/m, $\varepsilon_r=<<e>>$ have conduction current equal to displacement current?", s=sig, e=er),
        [("f", f, "Hz")], [r"$|\mathbf J_c|=\sigma E$, $|\mathbf J_d|=\omega\varepsilon E$.", r"Set $\sigma=\omega\varepsilon$."], T(r"$f=\frac{\sigma}{2\pi\varepsilon}=<<f>>$ Hz.", f=f), group=grp)


variants("7-1-fx", [(4, 80), (1e-3, 4), (0.01, 15)], t71_fx)

MC(S, "A17 Faraday phasor", "exam", "Lec 1110", r"In phasor form, Faraday's law reads:",
   [r"$\nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$", r"$\nabla\times\tilde{\mathbf E}=j\omega\mu\tilde{\mathbf H}$", r"$\nabla\times\tilde{\mathbf H}=-j\omega\mu\tilde{\mathbf E}$", r"$\nabla\cdot\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$"], 0,
   [r"Correct: ∂/∂t → jω and B = μH.", "Lost the minus sign.", "E and H swapped.", "Divergence is scalar."], [r"$\nabla\times\mathbf E=-\partial\mathbf B/\partial t$.", r"Replace ∂/∂t with jω."], r"$\nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$.")
MC(S, "A17 εc sign", "intermediate", "Lec 1110", r"The complex permittivity of a conducting medium is:",
   [r"$\varepsilon-j\sigma/\omega$", r"$\varepsilon+j\sigma/\omega$", r"$\varepsilon-j\omega\sigma$", r"$\sigma-j\omega\varepsilon$"], 0,
   ["Correct.", "Sign — the imaginary part is negative.", "Units wrong.", "No."], [r"$\sigma+j\omega\varepsilon=j\omega(\varepsilon-j\sigma/\omega)$.", "Factor out jω."], r"$\varepsilon_c=\varepsilon-j\sigma/\omega$.")
MC(S, "A17 Ampère phasor", "exam", "Lec 1110", r"In a conducting medium, phasor Ampère–Maxwell is:",
   [r"$\nabla\times\tilde{\mathbf H}=j\omega\varepsilon_c\tilde{\mathbf E}$", r"$\nabla\times\tilde{\mathbf H}=j\omega\varepsilon\tilde{\mathbf E}$ (σ ignored)", r"$\nabla\times\tilde{\mathbf H}=-j\omega\varepsilon_c\tilde{\mathbf E}$", r"$\nabla\times\tilde{\mathbf H}=\sigma\tilde{\mathbf E}$ only"], 0,
   [r"Correct: $(\sigma+j\omega\varepsilon)\tilde{\mathbf E}$.", "Drops conduction current.", "Sign.", "Drops displacement current."], [r"$\tilde{\mathbf J}=\sigma\tilde{\mathbf E}$.", "Combine with jωεE."], r"$\nabla\times\tilde{\mathbf H}=(\sigma+j\omega\varepsilon)\tilde{\mathbf E}$.")
MC(S, "A17 η0", "basic", "Lec 1110", r"The intrinsic impedance of free space is approximately:", ["377 Ω", "50 Ω", "120 Ω", "3×10⁸ Ω"], 0,
   [r"Correct: $\sqrt{\mu_0/\varepsilon_0}=120\pi$.", "Typical coax Z₀.", "Missing π.", "That's c."], [r"$\eta_0=\sqrt{\mu_0/\varepsilon_0}$.", "120π."], r"$\eta_0\approx377$ Ω.")
MC(S, "A17 phasor of field", "exam", "Lec 1110", r"$\mathbf E=\hat y\,5\cos(\omega t-\beta z+30^\circ)$ has phasor:",
   [r"$\hat y\,5e^{j30^\circ}e^{-j\beta z}$", r"$\hat y\,5e^{j30^\circ}e^{j\beta z}$", r"$\hat y\,5e^{-j30^\circ}e^{-j\beta z}$", r"$\hat y\,5e^{j30^\circ}\cos\beta z$"], 0,
   ["Correct.", "That's a −z wave.", "Phase sign flipped.", "Phasors use exponentials."], ["Drop $e^{j\\omega t}$; keep the rest of the phase.", r"$-\beta z\to e^{-j\beta z}$."], r"$\tilde{\mathbf E}=\hat y5e^{j30^\circ}e^{-j\beta z}$.")
MC(S, "A17 time dependence", "basic", "Lec 1110", r"A phasor field $\tilde{\mathbf E}(x,y,z)$:",
   ["has no time dependence", "oscillates at ω", "decays in time", "is always real"], 0,
   ["Correct — time lives in $e^{j\\omega t}$.", "Only after multiplying by e^{jωt}.", "No.", "Generally complex."], ["Definition.", r"$\mathbf E=\mathrm{Re}\{\tilde{\mathbf E}e^{j\omega t}\}$."], "Time is factored out.")
MC(S, "A17 classify", "intermediate", "G6", r"A medium with $\sigma/\omega\varepsilon=0.001$ is a:", ["low-loss dielectric", "good conductor", "perfect conductor", "quasi-conductor"], 0,
   ["Correct (≪1).", "Needs ≫1.", "σ → ∞.", "Ratio near 1."], ["Compare to 1.", "Small ⇒ mostly displacement current."], "Low-loss dielectric.")
MC(S, "A17 source-free", "intermediate", "Lec 1110 (7.6)", r"In a source-free, charge-free region, $\nabla\cdot\tilde{\mathbf E}=$", ["0", r"$\rho_v/\varepsilon$ with ρ ≠ 0", r"$-j\omega\mu\tilde H$", "1"], 0,
   ["Correct.", "Source-free means ρ = 0.", "That's a curl equation.", "No."], ["Gauss's law.", "ρ = 0."], "0.")
MC(S, "A17 TL analogy", "harder", "Lec 1110 / 2-3", r"The TL relations $L'C'=\mu\varepsilon$ and $G'/C'=\sigma/\varepsilon$ reflect that:",
   ["the TL equations are the circuit version of the phasor Maxwell equations", "TLs only work in vacuum", "R′ is always zero", "they are coincidences"], 0,
   ["Correct: L′↔μ, C′↔ε, G′↔σ.", "No.", "R′ relates to conductor loss.", "No."], ["Compare the two curl equations to the telegrapher's equations.", "Same structure."], "Circuit ↔ field analogy.")
