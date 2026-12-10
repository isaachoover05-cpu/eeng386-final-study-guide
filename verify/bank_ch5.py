"""Chapter 5 questions (5-1 .. 5-5, 5-7, 5-8). All numbers computed here."""
import math

import numpy as np

from bank_lib import MC, NUM, T, g, variants

MU0 = 4 * math.pi * 1e-7
UV = {"x": np.array([1, 0, 0]), "y": np.array([0, 1, 0]), "z": np.array([0, 0, 1])}


def vec(v):
    parts = []
    for comp, name in zip(v, "xyz"):
        if abs(comp) > 1e-12:
            parts.append(("+" if comp > 0 and parts else ("-" if comp < 0 else "")) + g(abs(comp)) + r"\,\hat " + name)
    return " ".join(parts) if parts else "0"


# =============================================================== 5-1
S = "5-1"


def t51_force(p, grp):
    I, l, B = p
    F = I * np.cross(l, B)
    NUM(S, "A1 force on segment", "intermediate", "modeled on Lec 1015 Exercises 5-1..5-4",
        T(r"A straight wire segment $\boldsymbol\ell = <<l>>$ m carries $I=<<I>>$ A in a uniform field $\mathbf B=<<B>>$ T. Find the components of $\mathbf F$ (N).",
          l=vec(l), I=I, B=vec(B)),
        [("F_x", F[0], "N", 1e-6), ("F_y", F[1], "N", 1e-6), ("F_z", F[2], "N", 1e-6)],
        [r"Uniform B and a straight segment: $\mathbf F = I\,\boldsymbol\ell\times\mathbf B$ (on the sheet).",
         r"Expand the cross product with the determinant: $\hat x(\ell_yB_z-\ell_zB_y)-\hat y(\ell_xB_z-\ell_zB_x)+\hat z(\ell_xB_y-\ell_yB_x)$."],
        T(r"$\mathbf F=I\,\boldsymbol\ell\times\mathbf B=<<I>>\,(<<l>>)\times(<<B>>)=<<F>>$ N.", I=I, l=vec(l), B=vec(B), F=vec(F)),
        group=grp)


variants("5-1-force", [
    (2.0, np.array([0.5, 0, 0]), np.array([0, 0, 0.4])),
    (5.0, np.array([0, 0.3, 0]), np.array([0.2, 0, 0.1])),
    (3.0, np.array([0.2, 0.2, 0]), np.array([0, 0, 1.5])),
    (10.0, np.array([0, 0, 1.0]), np.array([0.05, 0.02, 0])),
], t51_force)


def t51_torque(p, grp):
    N, I, a, b, B, th = p
    m = N * I * a * b
    Tq = m * B * math.sin(math.radians(th))
    NUM(S, "A2 torque magnitude", "basic" if N == 1 else "intermediate", "modeled on HW6 5.4/5.6",
        T(r"A rectangular coil with $N=<<N>>$ turns, sides $<<a>>$ m $\times$ $<<b>>$ m, carries $I=<<I>>$ A in a uniform $B=<<B>>$ T. The angle between the coil's normal $\hat n$ and $\mathbf B$ is $<<th>>^\circ$. Find $|\mathbf m|$ and $|\mathbf T|$.",
          N=str(N), a=a, b=b, I=I, B=B, th=str(th)),
        [("|m|", m, "A·m²"), ("|T|", Tq, "N·m")],
        [r"$\mathbf m=\hat n NIA$ and $\mathbf T=\mathbf m\times\mathbf B$.",
         r"$|\mathbf T|=mB\sin\theta$ with θ measured between $\hat n$ and $\mathbf B$ (not the plane of the loop)."],
        T(r"$m=NIA=(<<N>>)(<<I>>)(<<A>>)=<<m>>$ A·m²; $|T|=mB\sin\theta=(<<m>>)(<<B>>)\sin<<th>>^\circ=<<T>>$ N·m.",
          N=str(N), I=I, A=a * b, m=m, B=B, th=str(th), T=Tq), group=grp)


variants("5-1-torque", [(1, 2, 0.1, 0.2, 0.5, 90), (20, 0.5, 0.2, 0.4, 2.4, 60), (50, 2, 0.1, 0.2, 0.5, 30), (100, 0.01, 0.3, 0.3, 0.8, 45)], t51_torque)


def t51_spring(p, grp):
    mass, d1, d2, V, R, l = p
    k = mass * 9.8 / (2 * d1)
    Fm = 2 * k * d2
    B = Fm / ((V / R) * l)
    NUM(S, "A1 force balance", "exam", "modeled on HW6 5.3",
        T(r"A horizontal wire of length $<<l>>$ m and mass $<<mg>>$ g hangs from two identical springs, each stretching $<<d1>>$ cm under the wire's weight. A source $V=<<V>>$ V with series $R=<<R>>$ Ω drives current through the wire, and a uniform horizontal $\mathbf B$ ⟂ the wire is switched on; each spring stretches a further $<<d2>>$ cm (force downward). Find the spring constant $k$, the magnetic force, and $B$. ($g=9.8$ m/s²)",
          l=l, mg=mass * 1000, d1=d1 * 100, V=V, R=R, d2=d2 * 100),
        [("k", k, "N/m"), ("F_m", Fm, "N"), ("B", B, "T")],
        ["Without B, weight is shared by two springs: $mg=2kd_1$.",
         "The extra stretch is caused only by $F_m=2kd_2$, and $F_m=IlB$ with $I=V/R$."],
        T(r"$k=\frac{mg}{2d_1}=<<k>>$ N/m; $F_m=2kd_2=<<F>>$ N; $I=V/R=<<I>>$ A; $B=\frac{F_m}{Il}=<<B>>$ T.",
          k=k, F=Fm, I=V / R, B=B), group=grp)


variants("5-1-spring", [(0.020, 0.002, 0.005, 12, 4, 0.10), (0.050, 0.004, 0.003, 9, 3, 0.20), (0.010, 0.001, 0.002, 6, 2, 0.05)], t51_spring)


def t51_tvec(p, grp):
    N, I, A, n, B = p
    m = N * I * A * UV[n]
    Tv = np.cross(m, B)
    NUM(S, "A2 torque vector", "exam", "modeled on HW6 5.6",
        T(r"A flat coil ($N=<<N>>$, $I=<<I>>$ A, area $<<A>>$ m²) has magnetic moment along $+\hat <<n>>$. It sits in $\mathbf B=<<B>>$ T. Find the components of $\mathbf T$.",
          N=str(N), I=I, A=A, n=n, B=vec(B)),
        [("T_x", Tv[0], "N·m", 1e-6), ("T_y", Tv[1], "N·m", 1e-6), ("T_z", Tv[2], "N·m", 1e-6)],
        [r"$\mathbf m=NIA\,\hat n$.", r"$\mathbf T=\mathbf m\times\mathbf B$; the component of B parallel to m contributes nothing."],
        T(r"$\mathbf m=<<m>>$ A·m², $\mathbf T=\mathbf m\times\mathbf B=<<T>>$ N·m.", m=vec(m), T=vec(Tv)), group=grp)


variants("5-1-tvec", [(20, 10, 0.03, "x", np.array([0.02, 0.04, 0])), (10, 2, 0.05, "z", np.array([0.3, 0, 0.5])),
                      (5, 4, 0.1, "y", np.array([0.1, 0.2, -0.2]))], t51_tvec)


def t51_lorentz(p, grp):
    q, u, E, B = p
    F = q * (E + np.cross(u, B))
    NUM(S, "Lorentz force", "basic", "Ch5-1 notes p1 / sheet",
        T(r"A charge $q=<<q>>$ C moves with $\mathbf u=<<u>>$ m/s through $\mathbf E=<<E>>$ V/m and $\mathbf B=<<B>>$ T. Find $\mathbf F$.",
          q=q, u=vec(u), E=vec(E), B=vec(B)),
        [("F_x", F[0], "N", 1e-12), ("F_y", F[1], "N", 1e-12), ("F_z", F[2], "N", 1e-12)],
        [r"$\mathbf F=q(\mathbf E+\mathbf u\times\mathbf B)$.", "Compute $\\mathbf u\\times\\mathbf B$ first, add $\\mathbf E$, multiply by q (sign!)."],
        T(r"$\mathbf u\times\mathbf B=<<uxB>>$; $\mathbf F=q(\mathbf E+\mathbf u\times\mathbf B)=<<F>>$ N.", uxB=vec(np.cross(u, B)), F=vec(F)), group=grp)


variants("5-1-lorentz", [(2e-6, np.array([1000, 0, 0]), np.array([0, 50, 0]), np.array([0, 0, 0.1])),
                         (-1e-6, np.array([0, 2000, 0]), np.array([10, 0, 0]), np.array([0.05, 0, 0]))], t51_lorentz)

MC(S, "A1 closed-loop force", "exam", "Lec 1015 iClicker / Example 5-1",
   r"A semicircular wire of radius $a$ in the x–y plane runs from $(-a,0)$ to $(a,0)$ through $(0,a)$ and carries current $I$ in that sense. A uniform $\mathbf B=\hat zB_0$ is present. The total force on the semicircle is:",
   [r"$\hat y\,2IaB_0$", r"$-\hat y\,2IaB_0$", r"$-\hat y\,\pi IaB_0$", "0"], 1,
   [r"Sign error: $\hat x\times\hat z=-\hat y$.",
    r"Correct: in uniform B the force on any path equals that on the straight chord $\boldsymbol\ell=2a\hat x$: $\mathbf F=I(2a\hat x)\times\hat zB_0=-\hat y\,2IaB_0$.",
    r"Uses the arc length $\pi a$ instead of the chord — shape doesn't matter, only endpoints.",
    "Zero only for a CLOSED loop in uniform B; this path is open."],
   [r"In a uniform field, $\int d\boldsymbol\ell$ along any path = the start-to-end vector.", r"$\hat x\times\hat z=-\hat y$."],
   r"$\mathbf F=I\left(\int d\boldsymbol\ell\right)\times\mathbf B=I(2a\hat x)\times B_0\hat z=-\hat y\,2IaB_0$.")

MC(S, "A1 closed-loop force", "basic", "Lec 1015 / Ulaby 5-1",
   r"A closed rectangular current loop sits in a UNIFORM magnetic field. The net magnetic force on it is:",
   ["Zero, always", "Maximum when the loop's normal is parallel to B", "Maximum when the normal is perpendicular to B", "Proportional to the loop area"], 0,
   [r"Correct: $\oint d\boldsymbol\ell=0$ so $\mathbf F=I(\oint d\boldsymbol\ell)\times\mathbf B=0$ (there can still be a torque).",
    "That describes torque being zero, not force.", "That is when TORQUE is maximum; force is still zero.", "Torque ∝ area; force does not."],
   ["Write the force on a loop as an integral.", r"What is $\oint d\boldsymbol\ell$ around a closed path?"],
   r"$\mathbf F=I\oint d\boldsymbol\ell\times\mathbf B=I\left(\oint d\boldsymbol\ell\right)\times\mathbf B=0$ for uniform B. A non-uniform B (e.g. next to a wire, HW6 5.16) can give a net force.")

MC(S, "A2 torque orientation", "basic", "Lec 1020 s1",
   r"A current loop is free to rotate in uniform $\mathbf B$. In equilibrium (zero torque, stable) the magnetic moment $\mathbf m$ is:",
   [r"parallel to $\mathbf B$", r"antiparallel to $\mathbf B$", r"perpendicular to $\mathbf B$", r"at 45° to $\mathbf B$"], 0,
   ["Correct: $\\mathbf m\\times\\mathbf B=0$ and small rotations produce a restoring torque — the loop turns so m aligns with B.",
    "Also zero torque, but unstable — any nudge rotates it away.", "This is where torque is MAXIMUM.", "Torque is mB sin45° ≠ 0."],
   [r"$|\mathbf T|=mB\sin\theta$.", "Stable means a small displacement creates a torque back toward the position."],
   r"$T=mB\sin\theta=0$ at θ = 0 or 180°; θ = 0 (m ∥ B) is stable.")

MC(S, "A2 torque sense", "exam", "HW6 5.4",
   r"A torque $\mathbf T=-\hat z\,1.66$ N·m acts on a loop hinged along the z-axis. Viewed from above (looking down the −z direction), the loop rotates:",
   ["clockwise", "counter-clockwise", "it does not rotate", "about the x-axis"], 0,
   [r"Correct: point the right thumb along $-\hat z$ (down, away from a viewer above); the fingers curl clockwise as seen from above.",
    r"That would be $+\hat z$ torque.", "Nonzero torque rotates a free loop.", r"Torque is along z, so rotation is about z."],
   ["Use the right-hand rule: thumb along T, fingers show rotation.", r"Looking down from +z, a $+\hat z$ torque is counter-clockwise."],
   r"A $+\hat z$ torque is CCW viewed from above, so $-\hat z$ is clockwise (HW6 5.4 sol p3).")

MC(S, "A2 torque setup", "exam", "HW6 5.4",
   r"FIND THE ERROR. A student computes the torque on a 20-turn, 0.2 m × 0.4 m loop with I = 0.5 A in $B=2.4$ T, where the loop PLANE makes 30° with B: “$|T|=NIAB\sin 30^\circ=0.96$ N·m.” What went wrong?",
   [r"θ must be the angle between $\hat n$ and B, which is 60°, so $|T|=1.66$ N·m",
    "N should not multiply the torque", "Should use tan 30°, giving 0.55 N·m", "Nothing — 0.96 N·m is correct"], 0,
   [r"Correct: the normal is ⟂ to the plane, so plane-to-B = 30° means $\hat n$-to-B = 60°; $T=0.8\times2.4\times\sin60^\circ=1.66$.",
    "m = NIA includes N.", r"No tangent appears: $|\mathbf m\times\mathbf B|=mB\sin\theta$.", "Angle was taken from the plane."],
   ["Which angle appears in $|\\mathbf m\\times\\mathbf B|$?", "The normal is perpendicular to the plane."],
   r"$|T|=mB\sin\theta_{nB}=(20\cdot0.5\cdot0.08)(2.4)\sin60^\circ=1.66$ N·m.", qtype="error")

MC(S, "Lorentz force", "basic", "Ch5-1 notes",
   "A static magnetic field acting on a moving charge can change the charge's:",
   ["direction of motion only", "speed only", "speed and direction", "kinetic energy"], 0,
   [r"Correct: $\mathbf F\perp\mathbf u$, so no work is done — only direction changes.", "F ⟂ u does no work.", "Speed is constant.", "KE constant since no work."],
   [r"Compute the power $\mathbf F\cdot\mathbf u$.", r"$(\mathbf u\times\mathbf B)\cdot\mathbf u=0$."],
   r"$P=\mathbf F\cdot\mathbf u=q(\mathbf u\times\mathbf B)\cdot\mathbf u=0$.")

NUM(S, "A2 torque → current", "intermediate", "Exercise 5-5 (Lec 1020 s2)",
    r"A square coil of 100 turns with 0.5 m sides is in a uniform $B=0.2$ T. The maximum torque on it is $4\times10^{-2}$ N·m. Find the current.",
    [("I", 4e-2 / (100 * 0.25 * 0.2), "A")],
    [r"Maximum torque: θ = 90°, $T_{max}=NIAB$.", r"$A=0.25$ m²."],
    r"$I=T_{max}/(NAB)=0.04/(100\cdot0.25\cdot0.2)=8$ mA.")

MC(S, "A1 setup", "intermediate", "Example 5-1 style",
   r"SETUP. A quarter-circle wire of radius a (center at origin) runs from $(a,0,0)$ to $(0,a,0)$ with current I, in $\mathbf B=\hat zB_0$. Which integral gives the force?",
   [r"$\mathbf F=I\int_0^{\pi/2}(\hat\phi\,a\,d\phi)\times\hat zB_0$",
    r"$\mathbf F=I\int_0^{\pi/2}(\hat r\,a\,d\phi)\times\hat zB_0$",
    r"$\mathbf F=I\int_0^{a}(\hat\phi\,dr)\times\hat zB_0$",
    r"$\mathbf F=I\int_0^{\pi/2}\hat zB_0\times(\hat\phi\,a\,d\phi)$"], 0,
   [r"Correct: along a circle of radius a, $d\boldsymbol\ell=\hat\phi\,a\,d\phi$ (CCW from +x to +y). Result: $I aB_0\int\hat r\,d\phi$ = $IaB_0(\hat x+\hat y)$.",
    r"$d\boldsymbol\ell$ is tangential ($\hat\phi$), not radial.", "r is constant (= a) on the arc.", "Order reversed — gives the negative."],
   [r"On a circle, $d\boldsymbol\ell=\hat\phi\,a\,d\phi$.", r"Force is $I\,d\boldsymbol\ell\times\mathbf B$ (current element first)."],
   r"$\mathbf F=I\int_0^{\pi/2}a\,d\phi\,(\hat\phi\times\hat z)B_0=IaB_0\int_0^{\pi/2}\hat r\,d\phi=IaB_0(\hat x+\hat y)$ — same as the chord vector $a(-\hat x+\hat y)\times\hat zB_0$.",
   qtype="setup")

# =============================================================== 5-2
S = "5-2"


def h_seg(I, l, r):
    return I * l / (2 * math.pi * r * math.sqrt(4 * r**2 + l**2))


def t52_square(p, grp):
    side, I, cw = p
    H = 4 * h_seg(I, side, side / 2)
    NUM(S, "A3 superposition of segments", "exam", "modeled on Exercise 5-8",
        T(r"A square loop of side $<<s>>$ m lies in the x–y plane centered at the origin and carries $I=<<I>>$ A <<dir>> when viewed from above. Find $H_z$ at the center (sign matters).",
          s=side, I=I, dir="clockwise" if cw else "counter-clockwise"),
        [("H_z", -H if cw else H, "A/m")],
        [r"Each side is a centered finite segment: $H=\frac{Il}{2\pi r\sqrt{4r^2+l^2}}$ with $r=$ side/2.",
         "All four sides add in the same direction; clockwise from above gives −ẑ."],
        T(r"One side: $H_1=\frac{(<<I>>)(<<s>>)}{2\pi(<<r>>)\sqrt{4(<<r>>)^2+(<<s>>)^2}}=<<H1>>$ A/m; total $4H_1=<<H>>$ A/m, direction <<d>>.",
          I=I, s=side, r=side / 2, H1=H / 4, H=H, d=r"$-\hat z$" if cw else r"$+\hat z$"), group=grp)


variants("5-2-square", [(0.4, 5, True), (0.2, 3, False), (1.0, 10, True), (0.1, 2, False)], t52_square)


def t52_loopwire(p, grp):
    a, h, I1, y0, I2 = p
    Hx = I2 / (2 * math.pi * y0)
    Hz = -I1 * a**2 / (2 * (a**2 + h**2) ** 1.5)
    NUM(S, "A3 loop + wire", "exam", "modeled on HW6 5.15",
        T(r"A circular loop of radius $<<a>>$ m in the x–y plane (centered at the origin) carries $I_1=<<I1>>$ A CLOCKWISE viewed from +z. An infinite wire parallel to z passes through $(0,<<y0>>)$ and carries $I_2=<<I2>>$ A in $+\hat z$. Find $\mathbf H$ at $P=(0,0,<<h>>)$.",
          a=a, I1=I1, y0=y0, I2=I2, h=h),
        [("H_x", Hx, "A/m"), ("H_z", Hz, "A/m")],
        [r"Loop on axis: $H=\frac{Ia^2}{2(a^2+z^2)^{3/2}}$; clockwise ⇒ $-\hat z$.", r"Wire: $H=I/(2\pi d)$; direction $\hat z\times(-\hat y)=\hat x$ (unit vector from wire to P is $-\hat y$)."],
        T(r"$H_x=\frac{<<I2>>}{2\pi(<<y0>>)}=<<Hx>>$, $H_z=-\frac{(<<I1>>)(<<a>>)^2}{2((<<a>>)^2+(<<h>>)^2)^{3/2}}=<<Hz>>$ A/m; $|\mathbf H|=<<M>>$ A/m.",
          I2=I2, y0=y0, Hx=Hx, I1=I1, a=a, h=h, Hz=Hz, M=math.hypot(Hx, Hz)), group=grp)


variants("5-2-loopwire", [(0.03, 0.04, 10, 0.10, 20), (0.05, 0.05, 4, 0.2, 10), (0.1, 0.0, 2, 0.5, 6)], t52_loopwire)


def t52_parallel(p, grp):
    I1, I2, d, same = p
    F = MU0 * I1 * I2 / (2 * math.pi * d)
    NUM(S, "A4 parallel wires", "intermediate", "Lec 1022 s1 / HW6 5.16",
        T(r"Two long parallel wires $<<d>>$ m apart carry $<<I1>>$ A and $<<I2>>$ A in <<dir>> directions. Find the force per unit length magnitude (N/m). (Enter positive.)",
          d=d, I1=I1, I2=I2, dir="the same" if same else "opposite"),
        [("F'", F, "N/m")],
        [r"$B_1=\mu_0I_1/(2\pi d)$ at wire 2; $F'=I_2B_1$.", "Same direction attracts, opposite repels."],
        T(r"$F'=\frac{\mu_0I_1I_2}{2\pi d}=\frac{(4\pi\times10^{-7})(<<I1>>)(<<I2>>)}{2\pi(<<d>>)}=<<F>>$ N/m, <<att>>.",
          I1=I1, I2=I2, d=d, F=F, att="attractive" if same else "repulsive"), group=grp)


variants("5-2-parallel", [(10, 10, 0.01, True), (20, 30, 0.1, False), (100, 50, 0.5, True)], t52_parallel)


def t52_loopforce(p, grp):
    I1, I2, b, d, a = p
    F = MU0 * I1 * I2 * b / (2 * math.pi) * (1 / d - 1 / (d + a))
    NUM(S, "A4 loop near wire", "exam", "modeled on HW6 5.16",
        T(r"A long wire carries $I_1=<<I1>>$ A. A coplanar rectangular loop with sides $b=<<b>>$ m (parallel to the wire) and $a=<<a>>$ m (perpendicular) has its near side $d=<<d>>$ m from the wire and carries $I_2=<<I2>>$ A, with the near side's current parallel to $I_1$. Find the net force magnitude (N).",
          I1=I1, b=b, a=a, d=d, I2=I2),
        [("F", F, "N")],
        ["The two perpendicular sides' forces cancel.", r"Near side attracted: $\mu_0I_1I_2b/2\pi d$; far side repelled: $\mu_0I_1I_2b/2\pi(d+a)$."],
        T(r"$F=\frac{\mu_0I_1I_2b}{2\pi}\left(\frac1d-\frac1{d+a}\right)=<<F>>$ N, toward the wire.", F=F), group=grp)


variants("5-2-loopforce", [(20, 30, 0.5, 0.1, 0.2), (10, 5, 0.2, 0.05, 0.05), (50, 2, 1.0, 0.2, 0.3)], t52_loopforce)


def t52_loopr(p, grp):
    I, H, N = p
    a = N * I / (2 * H)
    NUM(S, "loop center", "basic", "Exercise 5-7 (Lec 1020 s4)",
        T(r"A wire carrying $<<I>>$ A is wound into a circular loop of $N=<<N>>$ turn(s). The field at the center is $<<H>>$ A/m. Find the radius.", I=I, N=str(N), H=H),
        [("a", a, "m")],
        [r"Center of loop: $H=NI/(2a)$ (set z = 0 in the on-axis formula).", "Solve for a."],
        T(r"$a=\frac{NI}{2H}=\frac{(<<N>>)(<<I>>)}{2(<<H>>)}=<<a>>$ m.", N=str(N), I=I, H=H, a=a), group=grp)


variants("5-2-loopr", [(4, 20, 1), (4, 20, 10), (2, 50, 5)], t52_loopr)

MC(S, "semi-infinite wire", "exam", "Exercise 5-6 iClicker (Lec 1020 s3)",
   r"A semi-infinite wire lies on the z-axis from $z=0$ to $\infty$ carrying $I$ in $+\hat z$. $\mathbf H$ at a point in the x–y plane a distance $r$ from the wire is:",
   [r"$\hat r\,I/2\pi r$", r"$\hat\phi\,I/4\pi r$", r"$-\hat z\,I/4\pi r$", r"$\hat r\,I/4\pi r$"], 1,
   ["Wrong direction (B circles the wire) and wrong magnitude.", r"Correct: one end is level with P (θ = 90°) and the other is at infinity (θ = 180°), so $\cos90^\circ-\cos180^\circ=1$ and $H=I/4\pi r$, half the infinite-wire field.",
    "H from a z-directed current has no z component.", "Direction must be φ̂."],
   ["Direction: $d\\boldsymbol\\ell\\times\\hat R$ for a z-directed current is always φ̂.", "By symmetry it is half of the infinite wire's field."],
   r"Half of an infinite wire: $\mathbf H=\hat\phi\,I/(4\pi r)$ (answer B).")

MC(S, "direction", "basic", "Lec 1020",
   r"A circular loop in the x–y plane carries current counter-clockwise when viewed from $+z$. At its center, $\mathbf H$ points:",
   [r"$+\hat z$", r"$-\hat z$", r"$+\hat\phi$", "zero"], 0,
   ["Correct: curl right-hand fingers CCW, thumb up.", "That is for clockwise current.", "H at the center is axial.", "All elements add."],
   ["Right-hand rule for loops.", "Fingers along current, thumb gives H inside the loop."],
   r"$\mathbf H=\hat z\,I/2a$ for CCW (viewed from +z).")

MC(S, "Biot–Savart geometry", "intermediate", "Example 5-2",
   r"For a point P lying ON the extension of a straight current-carrying segment (collinear with it), the segment's contribution to $\mathbf H$ at P is:",
   ["zero", r"$I/(4\pi r)$", r"$I/(2\pi r)$", "infinite"], 0,
   [r"Correct: $d\boldsymbol\ell\parallel\hat R$ so $d\boldsymbol\ell\times\hat R=0$.", "Formula needs r ⟂ distance, which is 0 here.", "Infinite-wire formula doesn't apply.", "No singularity: cross product vanishes."],
   ["Look at $d\\boldsymbol\\ell\\times\\hat R$.", "What is the angle between dℓ and R?"],
   r"Collinear ⇒ $\sin\theta=0$ ⇒ $d\mathbf H=0$. Useful for loops built of straight pieces (e.g. a field point on one side's line).")

MC(S, "arc", "exam", "Ulaby 5-2 / Lec 1020",
   r"A circular arc of radius $a$ subtending angle α carries current I. The field magnitude at the arc's center is:",
   [r"$\frac{I\alpha}{4\pi a}$", r"$\frac{I}{2a}$", r"$\frac{I\alpha}{2\pi a}$", r"$\frac{I}{4\pi a}$"], 0,
   [r"Correct: every element is ⟂ to R with R = a: $H=\frac{I}{4\pi a^2}\cdot a\alpha$.", "That is the full loop (α = 2π).", "Off by 2.", "Missing α."],
   [r"On an arc, $|d\boldsymbol\ell\times\hat R|=a\,d\phi$ and $R=a$.", r"Integrate $\frac{I}{4\pi}\frac{a\,d\phi}{a^2}$ over α."],
   r"$H=\frac{I}{4\pi}\int_0^\alpha\frac{a\,d\phi}{a^2}=\frac{I\alpha}{4\pi a}$; α = 2π gives $I/2a$ ✓.")

MC(S, "finite wire", "intermediate", "Example 5-2",
   r"FIND THE ERROR. For a finite wire, a student writes $H=\frac{I}{4\pi r}(\cos\theta_1-\cos\theta_2)$ and, for the infinite wire, sets $\theta_1=0$, $\theta_2=\pi/2$, getting $I/4\pi r$. The error is:",
   [r"An infinite wire needs θ₁ = 0, θ₂ = π, giving $I/2\pi r$", "The formula should use sines", "There is no error", r"θ₁ = π/2, θ₂ = π is correct"], 0,
   ["Correct: θ runs from 0 (far end at −∞) to π (far end at +∞).", "Ulaby's form uses cosines of angles from the wire axis.", "θ₂ = π/2 describes a semi-infinite wire ending opposite P.", "Same semi-infinite issue."],
   ["Where do the endpoints of an infinite wire appear from P?", "θ is measured from the +I direction."],
   r"$\frac{I}{4\pi r}(\cos0-\cos\pi)=\frac{I}{2\pi r}$.", qtype="error")

MC(S, "dipole", "basic", "Lec 1020 s3",
   "Far from a small current loop, the magnetic field pattern looks like:",
   ["an electric dipole's field", "a point charge's field", "a uniform field", "an infinite wire's field"], 0,
   ["Correct: the loop is a magnetic dipole; far-field lines match the electric dipole's (Lec 1020 s3).", "No magnetic monopoles.", "Field decays with distance.", "Lines close around the loop axis, not a line."],
   ["Lec 1020 'Electric and magnetic dipoles'.", "∇·B = 0 rules out monopoles."], "Magnetic dipole ↔ electric dipole far-field patterns are identical in shape.")

# =============================================================== 5-3
S = "5-3"


def t53_wire(p, grp):
    I, a, r = p
    H = r * I / (2 * math.pi * a**2) if r < a else I / (2 * math.pi * r)
    NUM(S, "A5 Ampère solid wire", "intermediate", "Example 5-4 (Lec 1022 s2)",
        T(r"A long wire of radius $a=<<a>>$ m carries $<<I>>$ A uniformly over its cross-section. Find $H_\phi$ at $r=<<r>>$ m.", a=a, I=I, r=r),
        [("H_φ", H, "A/m")],
        [r"Ampère: $H_\phi 2\pi r=I_{enc}$.", r"Inside: $I_{enc}=I r^2/a^2$; outside: $I_{enc}=I$."],
        T(r"<<case>>: $H_\phi=<<H>>$ A/m.", case=(r"Inside, $H=\frac{rI}{2\pi a^2}$" if r < a else r"Outside, $H=\frac{I}{2\pi r}$"), H=H), group=grp)


variants("5-3-wire", [(10, 0.01, 0.005), (10, 0.01, 0.05), (50, 0.002, 0.001), (5, 0.004, 0.004)], t53_wire)


def t53_nonuni(p, grp):
    J0, a, r, k = p  # J = J0 (r/a)^k
    # I_enc(r) = 2π J0 r^(k+2) / ((k+2) a^k)
    rr = min(r, a)
    Ienc = 2 * math.pi * J0 * rr ** (k + 2) / ((k + 2) * a**k)
    H = Ienc / (2 * math.pi * r)
    NUM(S, "A5 non-uniform J", "exam", "modeled on HW6 5.22",
        T(r"A long conductor of radius $a=<<a>>$ m carries $\mathbf J=\hat z\,<<J0>>\,(r/a)^{<<k>>}$ A/m². Find $I_{enc}$ and $H_\phi$ at $r=<<r>>$ m.", a=a, J0=J0, k=str(k), r=r),
        [("I_enc", Ienc, "A"), ("H_φ", H, "A/m")],
        [r"$I_{enc}=\int_0^{\min(r,a)}J(r')\,2\pi r'\,dr'$.", r"Then $H_\phi=I_{enc}/(2\pi r)$."],
        T(r"$I_{enc}=\frac{2\pi J_0\,r_e^{k+2}}{(k+2)a^k}$ with $r_e=\min(r,a)$: $<<I>>$ A; $H_\phi=<<H>>$ A/m.", I=Ienc, H=H), group=grp)


variants("5-3-nonuni", [(1e6, 0.002, 0.001, 1), (2e5, 0.01, 0.02, 2), (5e5, 0.005, 0.0025, 1)], t53_nonuni)


def t53_toroid(p, grp):
    N, I, r = p
    H = N * I / (2 * math.pi * r)
    NUM(S, "Ampère toroid", "intermediate", "Example 5-5",
        T(r"A toroid has $N=<<N>>$ turns carrying $<<I>>$ A. Find $|H|$ inside the core at $r=<<r>>$ m.", N=str(N), I=I, r=r),
        [("|H|", H, "A/m")],
        ["Circular Ampèrian contour inside the core encloses NI.", "Outside the core (hole or exterior) H = 0."],
        T(r"$H=\frac{NI}{2\pi r}=<<H>>$ A/m.", H=H), group=grp)


variants("5-3-toroid", [(500, 0.2, 0.05), (1000, 1, 0.1), (200, 3, 0.08)], t53_toroid)


def t53_sc(p, grp):
    dia, Bmax = p
    I = 2 * math.pi * (dia / 2) * Bmax / MU0
    NUM(S, "A5 surface field", "exam", "Exercise 5-11 (Lec 1022 s3)",
        T(r"A superconducting wire of diameter $<<d>>$ mm stops superconducting when $B$ at its surface exceeds $<<B>>$ T. Find the maximum current.", d=dia * 1e3, B=Bmax),
        [("I_max", I, "A")],
        [r"At the surface $B=\mu_0I/(2\pi a)$.", "a is the radius = diameter/2."],
        T(r"$I=\frac{2\pi aB}{\mu_0}=<<I>>$ A.", I=I), group=grp)


variants("5-3-sc", [(0.1e-3, 0.12), (0.5e-3, 0.2), (1e-3, 0.05)], t53_sc)

MC(S, "coax outside", "basic", "Exercise 5-10",
   "Current I flows in the inner conductor of a long coax and returns on the outer conductor. H outside the coax is:",
   ["zero", r"$I/2\pi r$", r"$2I/2\pi r$", r"$I/4\pi r$"], 0,
   ["Correct: net enclosed current is I − I = 0.", "That ignores the return current.", "Currents subtract, not add.", "No physical basis."],
   ["Draw an Ampèrian circle outside both conductors.", "What is the net current through it?"], r"$\oint\mathbf H\cdot d\boldsymbol\ell=I-I=0\Rightarrow H=0$.")

MC(S, "Gauss magnetism", "basic", "sheet / Lec 1022 s2",
   r"$\nabla\cdot\mathbf B=0$ means:",
   ["magnetic field lines always close on themselves (no monopoles)", "B is uniform", "B is zero inside conductors", "B has no curl"], 0,
   ["Correct — net flux out of any closed surface is zero.", "Divergence-free doesn't mean uniform.", "Not implied.", "Curl is given by Ampère (J)."],
   ["Apply the divergence theorem.", "What does zero net outward flux mean physically?"], r"$\oint\mathbf B\cdot d\mathbf s=0$: every line entering a closed surface leaves it.")

MC(S, "sheet", "exam", "Example 5-6",
   r"The x–y plane carries surface current $\mathbf J_s=\hat xJ_s$. For $z>0$, $\mathbf H=$",
   [r"$-\hat y\,J_s/2$", r"$+\hat y\,J_s/2$", r"$-\hat y\,J_s$", r"$\hat x\,J_s/2$"], 0,
   [r"Correct: $\mathbf H=\frac12\mathbf J_s\times\hat n$, $\hat n=\hat z$: $\frac{J_s}{2}\hat x\times\hat z=-\hat y\frac{J_s}{2}$.", "Sign: that's z < 0.", "Missing 1/2 — the field splits equally on both sides.", "H is ⟂ to J_s."],
   ["Rectangular Ampèrian loop straddling the sheet: $2Hl=J_sl$.", "Direction by right-hand rule around the current."],
   r"$\mathbf H=\mp\hat y J_s/2$ for $z\gtrless0$ (Example 5-6).")

MC(S, "toroid regions", "intermediate", "Example 5-5",
   "For an ideal toroid, H is non-zero:",
   ["only inside the core (a < r < b)", "only in the central hole (r < a)", "everywhere", "only outside (r > b)"], 0,
   ["Correct: contours in the hole enclose no current; outside, they enclose +NI and −NI.", "Encloses zero current.", "Zero in hole and outside.", "Net enclosed = 0."],
   ["Count the enclosed current for each region.", "Outside, each turn pierces the contour twice in opposite directions."], r"$H=NI/2\pi r$ for $a<r<b$, else 0.")

MC(S, "Ampère setup", "exam", "HW6 5.22",
   r"SETUP. For $\mathbf J=\hat zJ_0e^{-r}$ in a wire of radius a, the enclosed current inside ($r<a$) is:",
   [r"$I_{enc}=\int_0^r J_0e^{-r'}\,2\pi r'\,dr'$", r"$I_{enc}=J_0e^{-r}\pi r^2$", r"$I_{enc}=\int_0^r J_0e^{-r'}\,dr'$", r"$I_{enc}=\int_0^a J_0e^{-r'}\,2\pi r'\,dr'$"], 0,
   [r"Correct: non-uniform J ⇒ integrate with the ring area $2\pi r'dr'$.", "Only valid for uniform J.", "Missing the area element.", "Upper limit should be r (inside)."],
   ["J depends on r — you can't multiply by area.", r"Area of a thin ring is $2\pi r'dr'$."], r"$I_{enc}=2\pi J_0\int_0^r r'e^{-r'}dr'$.", qtype="setup")

MC(S, "Ampère differential", "basic", "sheet",
   r"Inside a region with no current ($\mathbf J=0$), static fields satisfy:",
   [r"$\nabla\times\mathbf H=0$", r"$\nabla\cdot\mathbf H\neq0$", r"$\mathbf H=0$", r"$\nabla\times\mathbf H=\mathbf B$"], 0,
   ["Correct (Ampère, differential form with J = 0).", "∇·B = 0 and B = μH ⇒ ∇·H = 0 in uniform media.", "H can be non-zero (fields from distant currents).", "Not an equation."],
   [r"$\nabla\times\mathbf H=\mathbf J$.", "Set J = 0."], r"$\nabla\times\mathbf H=\mathbf J=0$.")

# =============================================================== 5-4
S = "5-4"
MC(S, "A6 gauge", "exam", "Lec 1027 iClicker (key disputed — see questions_for_me #7)",
   r"For $\mathbf B=C(2xy\,\hat x-y^2\,\hat y)$, $\mathbf A=Cxy^2\hat z$ is a valid vector potential. Which is ALSO valid?",
   [r"$Cxy^2\hat z+C'(z^2\hat x-\hat y-y^2\hat z)$", r"$Cxy^2\hat z+C'(x^2\hat x+y^2\hat y)$", r"$Cxy^2\hat z+\frac C3x^3\hat z$", r"$Cxy^2\hat z-\frac C3x^3\hat z$"], 1,
   [r"curl of the added term $=(-2C'y,\,2C'z,\,0)\neq0$ — changes B. (The slide key says A; Python check disagrees.)",
    r"Correct: $\nabla\times(x^2\hat x+y^2\hat y)=\hat z(\partial_xy^2-\partial_yx^2)=0$.",
    r"curl $=-\hat y\,Cx^2\neq0$.", r"curl $=+\hat y\,Cx^2\neq0$."],
   ["You may add any vector whose curl is zero.", "Compute only the curl of the added term."],
   r"Only B adds a curl-free term. Note: the 10/22 version added $C'(x\hat x-\hat y-z\hat z)$, which IS curl-free.")


def t54_curl(p, grp):
    name, A, B = p
    MC(S, "A6 B from A", "intermediate", "modeled on HW7 5.27",
       T(r"Given $\mathbf A=<<A>>$, find $\mathbf B=\nabla\times\mathbf A$.", A=A),
       B[0], B[1], B[2], ["Use the determinant form of the curl.", r"$B_y=\partial_zA_x-\partial_xA_z$ — watch this sign."], B[3], group=grp)


t54_curl(("a", r"\hat x\,5\cos\pi y+\hat z(2+\sin\pi x)", ([r"$-\hat y\,\pi\cos\pi x+\hat z\,5\pi\sin\pi y$", r"$\hat y\,\pi\cos\pi x-\hat z\,5\pi\sin\pi y$", r"$\hat x\,5\pi\sin\pi y+\hat z\,\pi\cos\pi x$", r"$-\hat y\,\pi\cos\pi x-\hat z\,5\pi\sin\pi y$"], 0,
     ["Correct (HW7 5.27).", "Both signs flipped.", "Components misplaced.", r"$B_z=\partial_xA_y-\partial_yA_x=+5\pi\sin\pi y$."],
     r"$B_x=0$, $B_y=-\partial_xA_z=-\pi\cos\pi x$, $B_z=-\partial_yA_x=5\pi\sin\pi y$.")), "5-4-curl-a")
t54_curl(("b", r"-\hat z\frac{\mu_0J_0}{4}(x^2+y^2)", ([r"$\frac{\mu_0J_0}{2}(-y\hat x+x\hat y)$", r"$\frac{\mu_0J_0}{2}(y\hat x-x\hat y)$", r"$-\hat z\frac{\mu_0J_0}{2}(x+y)$", "0"], 0,
     ["Correct (HW7 5.28); equals $\\frac{\\mu_0J_0r}{2}\\hat\\phi$.", "Sign flipped.", "Curl of a z-vector has no z component here.", "Non-zero."],
     r"$B_x=\partial_yA_z=-\frac{\mu_0J_0y}{2}$, $B_y=-\partial_xA_z=\frac{\mu_0J_0x}{2}$.")), "5-4-curl-b")
t54_curl(("c", r"\hat z\,3x^2y", ([r"$\hat x\,3x^2-\hat y\,6xy$", r"$-\hat x\,3x^2+\hat y\,6xy$", r"$\hat x\,6xy-\hat y\,3x^2$", r"$\hat z\,6xy$"], 0,
     ["Correct: $B_x=\\partial_yA_z=3x^2$, $B_y=-\\partial_xA_z=-6xy$.", "Signs flipped.", "Partials swapped.", "Curl of ẑ-field is transverse."],
     r"$B_x=3x^2$, $B_y=-6xy$, $B_z=0$.")), "5-4-curl-c")
t54_curl(("d", r"\hat x\,y^2+\hat y\,x^2", ([r"$\hat z(2x-2y)$", r"$\hat z(2y-2x)$", r"$\hat x\,2y+\hat y\,2x$", "0"], 0,
     [r"Correct: $B_z=\partial_xA_y-\partial_yA_x=2x-2y$.", "Order reversed.", "That's a gradient-like guess.", "Non-zero."],
     r"$B_z=2x-2y$.")), "5-4-curl-d")


def t54_flux(p, grp):
    B0, a, b = p  # A = x̂ B0 y  -> B = -ẑ B0 ; flux through rectangle 0<x<a,0<y<b with ẑ normal
    flux = -B0 * a * b
    NUM(S, "A6 flux two ways", "exam", "modeled on HW7 5.27(b)(c)",
        T(r"$\mathbf A=\hat x\,<<B0>>\,y$ Wb/m. Find the flux through the rectangle $0\le x\le<<a>>$, $0\le y\le<<b>>$ m in the x–y plane with normal $+\hat z$ (compute B first, then check with $\oint\mathbf A\cdot d\boldsymbol\ell$).", B0=B0, a=a, b=b),
        [("Φ", flux, "Wb")],
        [r"$\mathbf B=\nabla\times\mathbf A$: $B_z=\partial_xA_y-\partial_yA_x=-<<B0>>$.".replace("<<B0>>", g(B0)), r"Line integral CCW: only the top edge (y = b, going −x) contributes: $-B_0ba$."],
        T(r"$B_z=-<<B0>>$ T, $\Phi=B_z\cdot ab=<<F>>$ Wb. Line integral: bottom edge y = 0 gives 0; top edge gives $\int_a^0 B_0b\,dx=-B_0ab$ ✓.", B0=B0, F=flux), group=grp)


variants("5-4-flux", [(2.0, 0.1, 0.2), (0.5, 0.3, 0.3), (4.0, 0.05, 0.1)], t54_flux)

MC(S, "Poisson", "basic", "sheet / HW7 5.28",
   r"In the Coulomb gauge, the vector potential satisfies:",
   [r"$\nabla^2\mathbf A=-\mu\mathbf J$", r"$\nabla^2\mathbf A=-\rho/\varepsilon$", r"$\nabla\times\mathbf A=\mu\mathbf J$", r"$\nabla\cdot\mathbf A=\mu\mathbf J$"], 0,
   ["Correct (vector Poisson).", "That's the scalar V equation.", "∇×A = B.", "Coulomb gauge sets ∇·A = 0."],
   ["Start from ∇×B = μJ with B = ∇×A.", "Use the identity ∇×∇×A = ∇(∇·A) − ∇²A."], r"$\nabla^2\mathbf A=-\mu\mathbf J$ when $\nabla\cdot\mathbf A=0$.")

MC(S, "flux via A", "intermediate", "Ulaby 5-4",
   r"The magnetic flux through a surface S bounded by contour C equals:",
   [r"$\oint_C\mathbf A\cdot d\boldsymbol\ell$", r"$\int_S\mathbf A\cdot d\mathbf s$", r"$\oint_C\mathbf B\cdot d\boldsymbol\ell$", r"$\int_S\nabla\cdot\mathbf A\,ds$"], 0,
   ["Correct (Stokes).", "Dimensionally wrong.", "That's Ampère (∝ current).", "Gauge quantity, zero in Coulomb gauge."],
   [r"$\Phi=\int_S(\nabla\times\mathbf A)\cdot d\mathbf s$.", "Apply Stokes' theorem."], r"$\Phi=\int_S\nabla\times\mathbf A\cdot d\mathbf s=\oint_C\mathbf A\cdot d\boldsymbol\ell$.")

MC(S, "odd integrand", "intermediate", "HW7 5.27",
   r"With $B_z=5\pi\sin\pi y$, the flux through a square centered at the origin is zero because:",
   ["the integrand is odd in y over a symmetric interval", "B_z is zero everywhere", "∇·B = 0", "the square is too small"], 0,
   ["Correct.", "B_z ≠ 0 except on y = 0.", "∇·B = 0 concerns closed surfaces.", "Size doesn't matter."],
   ["Look at the y-integral limits.", "sin is odd."], r"$\int_{-c}^{c}\sin\pi y\,dy=0$.")

MC(S, "units", "basic", "Ulaby 5-4", "The SI unit of the magnetic vector potential A is:",
   ["Wb/m", "Wb", "T", "A/m"], 0,
   ["Correct: B = ∇×A, so A = T·m = Wb/m.", "That's flux.", "That's B.", "That's H."], ["B (T) = A (?) / m.", "T = Wb/m²."], "Wb/m.")

MC(S, "find error curl", "exam", "HW7 5.27",
   r"FIND THE ERROR. For $\mathbf A=\hat z\,\sin\pi x$ a student writes $B_y=\partial_xA_z=\pi\cos\pi x$. The correct $B_y$ is:",
   [r"$-\pi\cos\pi x$ (since $B_y=\partial_zA_x-\partial_xA_z$)", r"$\pi\cos\pi x$ — no error", "0", r"$\pi\sin\pi x$"], 0,
   ["Correct — the ŷ component carries the minus sign.", "Sign error.", "A_z depends on x, so B_y ≠ 0.", "Derivative of sin is cos."],
   ["Write the curl determinant.", "Middle component has a minus sign."], r"$B_y=\partial_zA_x-\partial_xA_z=-\pi\cos\pi x$.", qtype="error")

MC(S, "A from B consistency", "harder", "HW7 5.28",
   r"$\mathbf A=-\hat z\frac{\mu_0J_0}{4}(x^2+y^2)$ corresponds, via $\nabla^2\mathbf A=-\mu_0\mathbf J$, to:",
   [r"$\mathbf J=\hat zJ_0$", r"$\mathbf J=\hat zJ_0/2$", r"$\mathbf J=\hat zJ_0r$", r"$\mathbf J=-\hat zJ_0$"], 0,
   [r"Correct: $\nabla^2A_z=-\frac{\mu_0J_0}{4}(2+2)=-\mu_0J_0$.", "Laplacian adds both x and y second derivatives.", "No r dependence.", "Sign: −μ₀J matches."],
   ["Compute ∂²/∂x² + ∂²/∂y² of A_z.", "Compare with −μ₀J_z."], r"$\nabla^2A_z=-\mu_0J_0\Rightarrow J=\hat zJ_0$.")

MC(S, "gauge concept", "intermediate", "Lec 1022",
   r"Adding $\nabla f$ (any scalar f) to $\mathbf A$:",
   ["leaves B unchanged", "doubles B", "changes B by ∇f", "is not allowed"], 0,
   [r"Correct: $\nabla\times\nabla f=0$.", "No.", "Curl of a gradient is zero.", "It's exactly the gauge freedom."], ["Curl of a gradient?", "Identity ∇×∇f = 0."], r"$\nabla\times(\mathbf A+\nabla f)=\mathbf B$.")

# =============================================================== 5-5
S = "5-5"
mats = [("copper", 0), ("silver", 0), ("bismuth", 0), ("gold", 0), ("aluminum", 1), ("platinum", 1), ("tungsten", 1), ("magnesium", 1), ("iron", 2), ("nickel", 2), ("cobalt", 2)]
kinds = ["diamagnetic", "paramagnetic", "ferromagnetic"]
for i, (m, k) in enumerate(mats):
    MC(S, "classify material", "basic", "Lec 1027 s3 (Table 5-2)",
       f"{m.capitalize()} is:", [kinds[0], kinds[1], kinds[2], "non-magnetic (χm exactly 0)"], k,
       [("Correct. " if k == 0 else "") + "Diamagnetic: Bi, Cu, diamond, Au, Pb, Hg, Ag, Si (χm ≈ −10⁻⁵).",
        ("Correct. " if k == 1 else "") + "Paramagnetic: Al, Ca, Cr, Mg, Nb, Pt, W (χm ≈ +10⁻⁵).",
        ("Correct. " if k == 2 else "") + "Ferromagnetic: Fe, Ni, Co.",
        "Every material has some χm ≠ 0."],
       ["Lec 1027 'Magnetic Materials' table.", "Only Fe, Ni, Co are ferromagnetic."], f"{m.capitalize()}: {kinds[k]}.", group="5-5-classify")

MC(S, "mechanism", "intermediate", "Lec 1027 s3", "The primary magnetization mechanism in diamagnetic materials is:",
   ["electron orbital magnetic moment", "electron spin moment", "magnetized domains", "nuclear spin"], 0,
   ["Correct.", "Paramagnetism.", "Ferromagnetism.", "Negligible."], ["See the table row 'Primary magnetization mechanism'.", "Dia → orbital."], "Orbital moment, induced field opposes the applied field.")
MC(S, "direction induced", "basic", "Lec 1027 s3", "In a paramagnetic material the induced magnetic field relative to the external field is:",
   ["in the same direction", "opposite", "perpendicular", "hysteretic"], 0,
   ["Correct (χm > 0).", "That's diamagnetism.", "No.", "That's ferromagnetism."], ["Sign of χm.", "χm ≈ +10⁻⁵."], "Same direction, weak.")
MC(S, "hysteresis", "intermediate", "Lec 1029 s1", "On a hysteresis loop, the remanent flux density B_r is the value of B when:",
   ["H = 0 after saturation", "B = 0", "H = H_c", "the material is demagnetized"], 0,
   ["Correct — basis of permanent magnets.", "That's where H = −H_c.", "At coercive field, B = 0.", "Demagnetized: B = H = 0."],
   ["Remanence = what remains.", "Follow the loop from saturation back to H = 0."], "B_r: B at H = 0 on the descending branch.")
MC(S, "hard vs soft", "intermediate", "Lec 1029 s1", "Transformer cores use SOFT ferromagnetic material because:",
   ["the narrow hysteresis loop means low energy loss per cycle", "they have μr ≈ 1", "they are diamagnetic", "they have large remanence"], 0,
   ["Correct — loss per cycle ∝ loop area.", "Ferromagnets have μr ≫ 1.", "No.", "That's hard material (permanent magnets)."],
   ["Energy lost per cycle relates to the loop area.", "Hard = wide loop."], "Soft = narrow loop = low hysteresis loss.")
MC(S, "mu_r", "basic", "Ulaby 5-5", r"If $\chi_m=-2\times10^{-5}$, then $\mu_r$ is:",
   ["0.99998", "1.00002", "−2×10⁻⁵", "0"], 0, [r"Correct: $\mu_r=1+\chi_m$.", "Sign error.", "That's χm.", "No."],
   [r"$\mu_r=1+\chi_m$.", "χm < 0 ⇒ μr slightly < 1."], r"$\mu_r=1-2\times10^{-5}=0.99998$.")
MC(S, "B-H relation", "basic", "Ulaby 5-5", r"Magnetization M relates to B and H by:",
   [r"$\mathbf B=\mu_0(\mathbf H+\mathbf M)$", r"$\mathbf B=\mu_0\mathbf H+\mathbf M$", r"$\mathbf H=\mu_0(\mathbf B+\mathbf M)$", r"$\mathbf M=\mu_0\mathbf H$"], 0,
   ["Correct.", "Units: M is A/m, needs μ₀.", "Swapped.", "M = χm H."], ["M has units of A/m.", "μ₀ multiplies both."], r"$\mathbf B=\mu_0(\mathbf H+\mathbf M)=\mu_0(1+\chi_m)\mathbf H$.")
MC(S, "domains", "basic", "Lec 1027 s4", "An unmagnetized ferromagnet has zero net magnetization because:",
   ["its domains point in random directions", "it has no magnetic dipoles", "it is diamagnetic below saturation", "μr = 1"], 0,
   ["Correct (Lec 1027 domains figure).", "Each domain is strongly magnetized.", "No.", "μr ≫ 1."], ["Domains figure.", "Applying H aligns them."], "Random domain orientations cancel; an applied H grows/aligns them.")
MC(S, "coercive", "intermediate", "Lec 1029 s1", "The coercive field H_c is:",
   ["the reverse H needed to bring B to zero", "the H at saturation", "B at H = 0", "the slope of the B–H curve"], 0,
   ["Correct.", "No.", "That's B_r.", "That's μ."], ["Look at where the loop crosses the H axis.", "'Coerce' the magnetization back to zero."], "H_c: B = 0 on the loop.")
MC(S, "sat", "basic", "Lec 1029 s1", "At saturation in a ferromagnet:",
   ["essentially all domains are aligned with H", "B returns to zero", "χm becomes negative", "the material becomes paramagnetic"], 0,
   ["Correct (A1 on the slide).", "No.", "No.", "Only above the Curie temperature (not covered)."], ["Point A1 on Lec 1029 slide.", "Strong H."], "All domains aligned; B grows only like μ₀H beyond this.")

# =============================================================== 5-7
S = "5-7"


def t57_sol(p, grp):
    N, l, r, mur = p
    L = mur * MU0 * N**2 * math.pi * r**2 / l
    NUM(S, "A7 solenoid L", "intermediate", "Lec 1029 s2 / G1",
        T(r"A solenoid has $N=<<N>>$ turns, length $<<l>>$ m, radius $<<r>>$ m, core $\mu_r=<<mur>>$. Find L.", N=str(N), l=l, r=r, mur=str(mur)),
        [("L", L, "H")],
        [r"$B=\mu nI$ inside, flux per turn $BS$, linkage $N\Phi$.", r"$L=\mu N^2S/l$ (memorize)."],
        T(r"$L=\frac{\mu N^2\pi r^2}{l}=<<L>>$ H.", L=L), group=grp)


variants("5-7-sol", [(500, 0.2, 0.01, 1), (1000, 0.5, 0.02, 1), (200, 0.1, 0.005, 400), (2000, 0.3, 0.015, 1)], t57_sol)


def t57_coax(p, grp):
    a, b, l, mur = p
    Lp = mur * MU0 / (2 * math.pi) * math.log(b / a)
    NUM(S, "A7 coax L'", "intermediate", "Example 5-8",
        T(r"A coax has $a=<<a>>$ mm, $b=<<b>>$ mm, filled with $\mu_r=<<mur>>$. Find $L'$ and the inductance of $<<l>>$ m.", a=a * 1e3, b=b * 1e3, mur=str(mur), l=l),
        [("L'", Lp, "H/m"), ("L", Lp * l, "H")],
        [r"Flux between conductors per length: $\int_a^b\frac{\mu I}{2\pi r}dr$.", r"$L'=\frac{\mu}{2\pi}\ln\frac ba$."],
        T(r"$L'=\frac{\mu}{2\pi}\ln\frac{b}{a}=<<Lp>>$ H/m; $L=<<L>>$ H.", Lp=Lp, L=Lp * l), group=grp)


variants("5-7-coax", [(0.05, 0.1, 3, 1), (1e-3, 3.5e-3, 10, 1), (0.6e-3, 2.4e-3, 2, 1)], t57_coax)


def t57_two(p, grp):
    d, a = p
    Lp = MU0 / math.pi * math.log((d - a) / a)
    NUM(S, "A7 two-wire L'", "exam", "HW7 5.37",
        T(r"Two parallel wires of radius $a=<<a>>$ mm, axis separation $d=<<d>>$ mm, carry equal and opposite currents (air). Using the flux between the wire surfaces, find $L'$.", a=a * 1e3, d=d * 1e3),
        [("L'", Lp, "H/m")],
        [r"Between the wires the two fields ADD: $B=\frac{\mu I}{2\pi x}+\frac{\mu I}{2\pi(d-x)}$.", r"Integrate x from a to d − a; each term gives $\ln\frac{d-a}{a}$."],
        T(r"$L'=\frac{\mu}{\pi}\ln\frac{d-a}{a}=<<Lp>>$ H/m.", Lp=Lp), group=grp)


variants("5-7-two", [(10e-3, 1e-3), (20e-3, 0.5e-3), (5e-3, 1e-3)], t57_two)

MC(S, "definition", "basic", "sheet", "Inductance depends on:",
   ["geometry and μ only", "the current", "the voltage", "the stored energy only"], 0,
   ["Correct — I cancels in NΦ/I.", "Φ ∝ I, so L is independent of I (linear media).", "No.", "W_m ∝ I², L is fixed."], ["Φ ∝ I.", "L = NΦ/I."], "Geometry and permeability.")
MC(S, "N squared", "intermediate", "G1", "Doubling the number of turns of a solenoid (same length and radius) multiplies L by:",
   ["4", "2", "1/2", "√2"], 0, ["Correct: L ∝ N².", "Forgot one factor of N.", "No.", "No."], ["B ∝ N.", "Linkage multiplies by N again."], r"$L=\mu N^2S/l$.")
MC(S, "mutual setup", "exam", "Lec 1029 s4", "SETUP. Mutual inductance L₁₂ between loop 1 (current I₁) and coil 2 (N₂ turns, area S₂) is:",
   [r"$L_{12}=\frac{N_2}{I_1}\int_{S_2}\mathbf B_1\cdot d\mathbf s$", r"$L_{12}=\frac{N_1}{I_1}\int_{S_1}\mathbf B_1\cdot d\mathbf s$", r"$L_{12}=\frac{1}{I_1}\int_{S_2}\mathbf B_2\cdot d\mathbf s$", r"$L_{12}=\frac{N_2}{I_2}\int_{S_1}\mathbf B_1\cdot d\mathbf s$"], 0,
   ["Correct: flux of B₁ linking coil 2, per unit I₁.", "That's self-inductance of loop 1.", "Wrong field.", "Wrong current/surface."],
   ["Mutual = linkage in 2 due to current in 1.", "Use B₁ over S₂."], r"$L_{12}=\Lambda_{12}/I_1$.", qtype="setup")
MC(S, "two-wire fields", "intermediate", "HW7 5.37", "Between two parallel wires carrying OPPOSITE currents, their magnetic fields:",
   ["add", "cancel", "are perpendicular", "are zero"], 0, ["Correct.", "Only outside, partially.", "Both are along the same line between wires.", "No."],
   ["Right-hand rule for each wire at a point between them.", "Antiparallel currents."], "They add (HW7 5.37 sol p5).")
MC(S, "coax L error", "exam", "Example 5-8", r"FIND THE ERROR: “Coax L′ = (μ/2π) ln(a/b)” for a < b. Problem:",
   ["ln(a/b) < 0 — should be ln(b/a)", "should be μ/π", "missing a factor of 2", "nothing"], 0,
   ["Correct — inductance must be positive.", "That's two-wire.", "No.", "Gives negative L."], ["Is ln(a/b) positive?", "Integrate dr/r from a to b."], r"$L'=\frac{\mu}{2\pi}\ln(b/a)$.", qtype="error")

# =============================================================== 5-8
S = "5-8"


def t58_coax(p, grp):
    a, b, l, I = p
    W = MU0 * I**2 * l / (4 * math.pi) * math.log(b / a)
    NUM(S, "A7 energy coax", "exam", "HW7 5.39",
        T(r"An air coax of length $<<l>>$ m has $a=<<a>>$ cm, $b=<<b>>$ cm and carries dc current $<<I>>$ A. Find the magnetic energy stored in the insulating region and the inductance.", l=l, a=a * 100, b=b * 100, I=I),
        [("W_m", W, "J"), ("L", 2 * W / I**2, "H")],
        [r"$H=I/2\pi r$, $w_m=\frac12\mu_0H^2$, $dV=2\pi rl\,dr$.", r"$W_m=\frac{\mu_0I^2l}{4\pi}\ln\frac ba$; $L=2W_m/I^2$."],
        T(r"$W_m=\frac{\mu_0I^2l}{4\pi}\ln\frac{b}{a}=<<W>>$ J; $L=<<L>>$ H.", W=W, L=2 * W / I**2), group=grp)


variants("5-8-coax", [(0.05, 0.10, 3, 1), (0.01, 0.03, 2, 5), (0.002, 0.008, 10, 2)], t58_coax)


def t58_sol(p, grp):
    N, l, r, I = p
    S_ = math.pi * r**2
    B = MU0 * N / l * I
    W = B**2 / (2 * MU0) * S_ * l
    NUM(S, "energy density", "intermediate", "G2",
        T(r"A long air-core solenoid ($N=<<N>>$, length $<<l>>$ m, radius $<<r>>$ m) carries $<<I>>$ A. Find B inside, the energy density, and the total energy.", N=str(N), l=l, r=r, I=I),
        [("B", B, "T"), ("w_m", B**2 / (2 * MU0), "J/m³"), ("W_m", W, "J")],
        [r"$B=\mu_0nI$, $w_m=B^2/2\mu_0$.", r"Multiply by the volume $\pi r^2l$ (check: $\frac12LI^2$)."],
        T(r"$B=<<B>>$ T, $w_m=<<w>>$ J/m³, $W_m=<<W>>$ J.", B=B, w=B**2 / (2 * MU0), W=W), group=grp)


variants("5-8-sol", [(500, 0.2, 0.01, 2), (1000, 0.5, 0.02, 1), (300, 0.15, 0.01, 5)], t58_sol)


def t58_LI(p, grp):
    L, I = p
    NUM(S, "W = LI²/2", "basic", "sheet+memorize", T(r"An inductor $L=<<L>>$ H carries $<<I>>$ A. Stored energy?", L=L, I=I),
        [("W_m", 0.5 * L * I**2, "J")], [r"$W_m=\frac12LI^2$.", "Square the current."], T(r"$W=\frac12(<<L>>)(<<I>>)^2=<<W>>$ J.", L=L, I=I, W=0.5 * L * I**2), group=grp)


variants("5-8-LI", [(2e-3, 3), (0.5, 0.2), (10e-6, 50)], t58_LI)

MC(S, "energy density form", "basic", "sheet", "Magnetic energy density in a linear medium is:",
   [r"$\frac12\mu H^2$", r"$\frac12\mu B^2$", r"$\mu H^2$", r"$\frac12 H^2/\mu$"], 0,
   ["Correct (sheet).", "Should be B²/2μ.", "Missing ½.", "Wrong."], ["Analog of ½εE².", "B = μH."], r"$w_m=\frac12\mu H^2=\frac{B^2}{2\mu}$.")
MC(S, "energy → L", "intermediate", "HW7 5.39", "If the field energy of a structure carrying I is W_m, its inductance is:",
   [r"$2W_m/I^2$", r"$W_m/I^2$", r"$W_m/2I^2$", r"$2W_m/I$"], 0, ["Correct.", "Missing 2.", "No.", "Units wrong."], [r"$W=\frac12LI^2$.", "Solve for L."], r"$L=2W_m/I^2$.")
MC(S, "volume element", "intermediate", "HW7 5.39", "SETUP. Energy in a coax insulator of length l:",
   [r"$\int_a^b\frac{\mu}{2}\left(\frac{I}{2\pi r}\right)^2 2\pi rl\,dr$", r"$\int_a^b\frac{\mu}{2}\left(\frac{I}{2\pi r}\right)^2 dr$", r"$\int_0^b\frac{\mu}{2}\left(\frac{I}{2\pi r}\right)^2 2\pi rl\,dr$", r"$\frac{\mu}{2}\left(\frac{I}{2\pi a}\right)^2\pi b^2l$"], 0,
   ["Correct.", "Missing the shell volume.", "Field only between a and b in insulator.", "Field isn't uniform."], ["Shell volume = 2πrl dr.", "Limits a to b."], r"$W_m=\frac{\mu I^2l}{4\pi}\ln\frac ba$.", qtype="setup")
MC(S, "H vs B typo", "exam", "Ch5 notes Example 5-10 (typo flagged)", r"FIND THE ERROR: the notes write “H = μB”. Correct relation:",
   [r"$\mathbf H=\mathbf B/\mu$", r"$\mathbf H=\mu\mathbf B$ is right", r"$\mathbf H=\mu_0\mathbf B$", r"$\mathbf H=\mathbf B$"], 0,
   ["Correct (B = μH).", "Units: μB has units T·H/m, not A/m.", "No.", "Only if μ = 1 in some unit system."], ["Units of H are A/m.", "B = μH."], r"$\mathbf H=\mathbf B/\mu$.", qtype="error")
MC(S, "double current", "basic", "Ulaby 5-8", "Doubling the current in an inductor multiplies the stored energy by:",
   ["4", "2", "1", "√2"], 0, ["Correct (∝ I²).", "No.", "No.", "No."], [r"$W=\frac12LI^2$.", "L fixed."], "×4.")
MC(S, "where stored", "intermediate", "Ulaby 5-8", "In an inductor, the magnetic energy is stored:",
   ["in the magnetic field throughout space where H ≠ 0", "in the wire's resistance", "on the conductor surfaces as charge", "only at the terminals"], 0,
   ["Correct.", "Resistance dissipates.", "That's electric energy.", "No."], [r"$W=\int w_m\,dV$.", "Where is H nonzero?"], "In the field.")


# =============================================================== extras to reach the per-section minimums
S = "5-3"


def t53_coax(p, grp):
    I, a, b, c, r = p
    if r < a:
        H = r * I / (2 * math.pi * a**2); case = r"inner conductor: $I_{enc}=Ir^2/a^2$"
    elif r < b:
        H = I / (2 * math.pi * r); case = r"insulator: $I_{enc}=I$"
    elif r < c:
        H = I / (2 * math.pi * r) * (c**2 - r**2) / (c**2 - b**2); case = r"outer conductor: $I_{enc}=I\frac{c^2-r^2}{c^2-b^2}$"
    else:
        H = 0.0; case = r"outside: $I_{enc}=0$"
    NUM(S, "A5 Ampère coax", "exam", "Exercise 5-10 / Lec 1022 s3",
        T(r"A coax has inner conductor radius $a=<<a>>$ mm, outer conductor from $b=<<b>>$ mm to $c=<<c>>$ mm. It carries $I=<<I>>$ A out on the inner conductor and back on the outer, both uniformly distributed. Find $H_\phi$ at $r=<<r>>$ mm.",
          a=a * 1e3, b=b * 1e3, c=c * 1e3, I=I, r=r * 1e3),
        [("H_φ", H, "A/m", 1e-9)],
        ["Pick the region first; then find the current enclosed by a circle of radius r.",
         r"In the outer conductor the return current enclosed is $-I\frac{r^2-b^2}{c^2-b^2}$."],
        T(r"Region — <<case>>. $H_\phi=I_{enc}/(2\pi r)=<<H>>$ A/m.", case=case, H=H), group=grp)


variants("5-3-coax", [(10, 1e-3, 4e-3, 5e-3, 4.5e-3), (10, 1e-3, 4e-3, 5e-3, 0.5e-3), (5, 2e-3, 6e-3, 8e-3, 7e-3), (20, 1e-3, 3e-3, 4e-3, 2e-3)], t53_coax)

S = "5-4"


def t54_bz(p, grp):
    c1, c2, x, y = p
    Bz = 2 * c2 * x - 2 * c1 * y
    NUM(S, "A6 B from A", "intermediate", "modeled on HW7 5.27",
        T(r"$\mathbf A=\hat x\,<<c1>>\,y^2+\hat y\,<<c2>>\,x^2$ Wb/m. Find $B_z$ at $(x,y)=(<<x>>,<<y>>)$ m.", c1=c1, c2=c2, x=x, y=y),
        [("B_z", Bz, "T", 1e-9)],
        [r"$B_z=\partial_xA_y-\partial_yA_x$.", r"$\partial_x(c_2x^2)=2c_2x$, $\partial_y(c_1y^2)=2c_1y$."],
        T(r"$B_z=2(<<c2>>)(<<x>>)-2(<<c1>>)(<<y>>)=<<B>>$ T.", c2=c2, x=x, c1=c1, y=y, B=Bz), group=grp)


variants("5-4-bz", [(3, 2, 1, 0.5), (1, 4, 0.2, 0.3), (5, 5, 2, 1)], t54_bz)

MC(S, "A6 uniform B potential", "exam", "Ulaby 5-4 / Lec 1022",
   r"Which of these is NOT a valid vector potential for the uniform field $\mathbf B=\hat zB_0$?",
   [r"$\hat xB_0y$", r"$\hat yB_0x$", r"$\frac{B_0}{2}(-y\hat x+x\hat y)$", r"$-\hat xB_0y$"], 0,
   [r"Correct choice (it is NOT valid): $B_z=-\partial_y(B_0y)=-B_0$, the wrong sign.",
    r"Valid: $B_z=\partial_x(B_0x)=B_0$.", r"Valid: $B_z=\frac{B_0}{2}+\frac{B_0}{2}=B_0$.", r"Valid: $B_z=-\partial_y(-B_0y)=B_0$."],
   [r"Only $B_z=\partial_xA_y-\partial_yA_x$ matters here.", "Check each sign carefully."],
   r"$\hat xB_0y$ gives $-\hat zB_0$; the other three all give $+\hat zB_0$ (they differ by gradients).")

MC(S, "A6 gauge", "exam", "Lec 1022 iClicker (10/22 version)",
   r"$\mathbf A_1=Cxy^2\hat z$. Is $\mathbf A_2=\mathbf A_1+C'(x\hat x-\hat y-z\hat z)$ also valid for the same B?",
   ["Yes — the added vector is a gradient, so its curl is zero", "No — it changes B_z", "No — it changes B_x", "Only if C′ = 0"], 0,
   [r"Correct: $x\hat x-\hat y-z\hat z=\nabla(\frac{x^2}{2}-y-\frac{z^2}{2})$, curl-free.", "Its curl has no z component.", "Its curl has no x component.", "Any C′ works."],
   ["Compute the curl of the added term only.", "Each component depends only on its own coordinate."],
   r"$\nabla\times(x\hat x-\hat y-z\hat z)=0$ ⇒ valid.")

S = "5-5"


def t55_BM(p, grp):
    mat, chi, H = p
    B = MU0 * (1 + chi) * H
    M = chi * H
    NUM(S, "B, H, M", "exam", "Ulaby 5-5 / Lec 1027",
        T(r"A <<mat>> sample with $\chi_m=<<chi>>$ is placed in $H=<<H>>$ A/m. Find $M$ and $B$.", mat=mat, chi=chi, H=H),
        [("M", M, "A/m", 1e-12), ("B", B, "T")],
        [r"$\mathbf M=\chi_m\mathbf H$.", r"$\mathbf B=\mu_0(\mathbf H+\mathbf M)=\mu_0(1+\chi_m)\mathbf H$."],
        T(r"$M=<<M>>$ A/m; $B=\mu_0(1+\chi_m)H=<<B>>$ T.", M=M, B=B), group=grp)


variants("5-5-BM", [("bismuth (diamagnetic)", -1.66e-4, 1e5), ("aluminum (paramagnetic)", 2.1e-5, 5e4), ("iron-alloy (ferromagnetic)", 999.0, 200.0)], t55_BM)


def t55_mur(p, grp):
    B, H = p
    mur = B / (MU0 * H)
    NUM(S, "μr from B–H", "exam", "Lec 1029 s1",
        T(r"At an operating point a ferromagnetic core has $B=<<B>>$ T at $H=<<H>>$ A/m. Find $\mu_r$ and $\chi_m$ (at that point).", B=B, H=H),
        [("μ_r", mur, ""), ("χ_m", mur - 1, "")],
        [r"$\mu=B/H$, $\mu_r=\mu/\mu_0$.", r"$\chi_m=\mu_r-1$."],
        T(r"$\mu_r=\frac{B}{\mu_0H}=<<m>>$, $\chi_m=<<c>>$.", m=mur, c=mur - 1), group=grp)


variants("5-5-mur", [(1.2, 1000), (0.8, 250)], t55_mur)

S = "5-7"


def t57_mutual(p, grp):
    N1, l, N2, r2 = p
    M = MU0 * N1 * N2 * math.pi * r2**2 / l
    NUM(S, "A7 mutual inductance", "exam", "Lec 1029 s4 (Ulaby 5-7.3)",
        T(r"A long air solenoid ($N_1=<<N1>>$ turns, length $<<l>>$ m) contains a small coaxial coil of $N_2=<<N2>>$ turns and radius $<<r2>>$ m, well inside the solenoid. Find the mutual inductance $L_{12}$.", N1=str(N1), l=l, N2=str(N2), r2=r2),
        [("L_12", M, "H")],
        [r"Field of the solenoid: $B_1=\mu_0N_1I_1/l$ (uniform inside).", r"$L_{12}=N_2B_1S_2/I_1$, with $S_2$ the SMALL coil's area."],
        T(r"$L_{12}=\frac{\mu_0N_1N_2\pi r_2^2}{l}=<<M>>$ H.", M=M), group=grp)


variants("5-7-mutual", [(1000, 0.5, 50, 0.01), (500, 0.2, 20, 0.005), (2000, 1.0, 100, 0.02)], t57_mutual)


def t57_N(p, grp):
    Lt, l, r = p
    N = math.sqrt(Lt * l / (MU0 * math.pi * r**2))
    NUM(S, "A7 design N", "intermediate", "G1 inverse",
        T(r"How many turns are needed for an air solenoid of length $<<l>>$ m and radius $<<r>>$ m to have $L=<<L>>$ H? (Give the unrounded value.)", l=l, r=r, L=Lt),
        [("N", N, "turns")],
        [r"$L=\mu_0N^2S/l$.", r"$N=\sqrt{Ll/(\mu_0S)}$."],
        T(r"$N=\sqrt{\frac{(<<L>>)(<<l>>)}{\mu_0\pi(<<r>>)^2}}=<<N>>$ turns.", L=Lt, l=l, r=r, N=N), group=grp)


variants("5-7-N", [(1e-3, 0.2, 0.01), (5e-4, 0.1, 0.02)], t57_N)

S = "5-8"


def t58_wd(p, grp):
    I, r = p
    w = MU0 * I**2 / (8 * math.pi**2 * r**2)
    NUM(S, "energy density", "intermediate", "sheet",
        T(r"Find the magnetic energy density at distance $<<r>>$ m from a long straight wire carrying $<<I>>$ A in air.", r=r, I=I),
        [("w_m", w, "J/m³")],
        [r"$H=I/2\pi r$.", r"$w_m=\frac12\mu_0H^2$."],
        T(r"$H=<<H>>$ A/m; $w_m=\frac12\mu_0H^2=<<w>>$ J/m³.", H=I / (2 * math.pi * r), w=w), group=grp)


variants("5-8-wd", [(10, 0.01), (100, 0.05), (2, 0.002)], t58_wd)


def t58_int(p, grp):
    I, l = p
    W = MU0 * I**2 * l / (16 * math.pi)
    NUM(S, "A7 internal energy", "exam", "modeled on HW7 5.39 method",
        T(r"A long solid non-magnetic wire carries $<<I>>$ A uniformly over its cross-section. Find the magnetic energy stored INSIDE a $<<l>>$ m length of the wire, and the corresponding internal inductance.", I=I, l=l),
        [("W_m", W, "J"), ("L_int", 2 * W / I**2, "H")],
        [r"Inside: $H=\frac{Ir}{2\pi a^2}$; integrate $\frac12\mu_0H^2\,2\pi rl\,dr$ from 0 to a.", r"The a dependence cancels: $W=\frac{\mu_0I^2l}{16\pi}$, $L_{int}=\frac{\mu_0l}{8\pi}$."],
        T(r"$W=\int_0^a\frac{\mu_0}{2}\frac{I^2r^2}{4\pi^2a^4}2\pi rl\,dr=\frac{\mu_0I^2l}{16\pi}=<<W>>$ J; $L_{int}=2W/I^2=<<L>>$ H.", W=W, L=2 * W / I**2), group=grp)


variants("5-8-int", [(10, 1), (50, 2), (5, 10)], t58_int)
