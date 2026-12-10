# 02 — EENG 386 Final Study Guide (course order)

**How to use this guide**
- Sections run in the order they were taught: Ch5 → Ch6 → Ch1 → 7-1 → Ch2.
- Every equation carries one of two tags:
  - **[ON SHEET]**: it is printed on `Final_equation_sheet.pdf`. You only need to *recognize and use* it.
  - **[MEMORIZE]**: it is *not* on the sheet, so you must carry it in your head. Each chapter ends with a "Memorize list".
- Sources are cited as `file › page/slide`. "Lec 1119 s22" means `Lectures/20261119.pptx`, slide 22. "HW8 sol p4" means `Homework/Homework8_solution.pdf`, page 4.
- Every number in a worked example was re-computed in Python. The scripts:
  - `verify/course_answers.py`: course-provided answers
  - `verify/hw10_hw11.py`: HW10/11, which had no posted solutions
  - `verify/guide_examples.py`: original examples, tagged G1…G15

**The professor's conventions (used throughout, and they matter for signs)**

| Item | Convention in this course | Source |
|---|---|---|
| Phasor reference | **cosine**: $v(t)=\mathrm{Re}\{\tilde V e^{j\omega t}\}$. Convert sin with $\sin x=\cos(x-90^\circ)$. | Lec 1105, Ex 2-7 (Lec 1119 s23) |
| TL coordinate | Load at $z=0$, generator at $z=-l$. Uses $d=-z$, the **distance from the load toward the generator**. Input is at $d=l$. | Lec 1117 s15, `Chapter 2-1 - 2-7 overview.pdf` |
| Γ | Always defined **at the load**: $\Gamma=\lvert\Gamma\rvert e^{j\theta_r}$, with $\Gamma_d=\Gamma e^{-j2\beta d}$ | Lec 1117 s15, Lec 1124 s20 |
| Normalized | $z=Z/Z_0$, $y=Y/Y_0=1/z$ | Lec 1124 s25 |
| Smith-chart direction | Toward generator (WTG) = **clockwise**. Toward load (WTL) = counter-clockwise. One full lap = $\lambda/2$. | Lec 1124 s20–21 |
| Magnetic field | Sheet uses both **B** (T) and **H** (A/m), with $\mathbf B=\mu\mathbf H$. Many results are given as H. | sheet |
| Unit-vector notation | Cylindrical $(\hat r,\hat\phi,\hat z)$. Ulaby uses $r$, not $\rho$, for the cylindrical radius. | HW6/7 sols |


---

# Chapter 5: Magnetostatics (about 32 % of the predicted final)

**Big picture.** Static charges make **E** (Ch3–4). **Steady currents** make **B**.

Ch5 answers three questions:
1. What force or torque does a B field exert on moving charge and current? (5-1)
2. What B does a current make? (5-2 Biot–Savart; 5-3 Ampère, the shortcut when there is symmetry)
3. What are the consequences? The potential A (5-4), materials (5-5), and the stored energy and inductance (5-7, 5-8).

*Not on the final:* **5-6 boundary conditions.** Nothing listed depends on it, except that "μ changes across materials" is mentioned in 5-5.

---

## 5-1 Magnetic Forces and Torques

### Core concepts and intuition
- **Magnetic force only pushes sideways.** For a charge, $\mathbf F_m=q\mathbf u\times\mathbf B$ is always ⟂ to its velocity. So **B does no work** and can't change a particle's speed, only its direction.
- **Lorentz force:** $\mathbf F=q(\mathbf E+\mathbf u\times\mathbf B)$.
- **Current in a wire is moving charge.** $q\mathbf u\to I\,d\boldsymbol\ell$, so the force on a wire is $\mathbf F=I\oint d\boldsymbol\ell\times\mathbf B$.
  - In a **uniform B**, the force on any **closed loop is zero**, because $\oint d\boldsymbol\ell=0$.
  - The force on an open segment depends **only on the straight chord from start to end**, not on its shape. That's why the semicircle iClicker has the same answer as a straight wire (Lec 1015 iClicker, answer B; Example 5-1).
- **Torque.** Opposite sides of a loop feel opposite forces at a lever arm, which makes a torque.
  - The compact form is $\mathbf T=\mathbf m\times\mathbf B$, with the **magnetic moment** $\mathbf m=\hat n NIA$.
  - $\hat n$ comes from the **right-hand rule**: curl your fingers along I and your thumb points along $\hat n$.
  - Torque is maximum when $\mathbf m\perp\mathbf B$ and zero when $\mathbf m\parallel\mathbf B$. The loop rotates so that **m aligns with B**.

### Key equations
| Equation | Variables / units | Assumptions | Tag |
|---|---|---|---|
| $\mathbf F=q(\mathbf E+\mathbf u\times\mathbf B)$ | F [N], q [C], u [m/s], B [T] | point charge | [ON SHEET] |
| $\mathbf F_m=I\oint_C d\boldsymbol\ell\times\mathbf B$ (closed) and $\mathbf F_m=I\,\boldsymbol\ell\times\mathbf B$ (straight segment, uniform B) | I [A], ℓ [m] | uniform B for the segment form | [ON SHEET] |
| $\mathbf T=\mathbf m\times\mathbf B$, $\mathbf m=\hat n NIA$ | T [N·m], m [A·m²], A [m²] | uniform B, planar loop | [ON SHEET] |
| $\lvert\mathbf T\rvert=NIAB\sin\theta$, where θ is the angle between $\hat n$ and **B** | | | [MEMORIZE] (follows from the cross product) |
| $\mathbf F_{\text{net}}=0$ for a closed loop in uniform B | | | [MEMORIZE] |

**Short derivation (handwritten `Chapter 5-1.pdf` p2–3).** Take a rectangular loop with sides a and b in uniform B, with the pivot along the middle.
- Arms 1 and 3 (length b) feel forces of magnitude IbB in opposite directions.
- Each force acts at a lever arm $(a/2)\sin\theta$.
- So $T=2\cdot IbB\cdot (a/2)\sin\theta=I(ab)B\sin\theta=mB\sin\theta$, which is $|\mathbf m\times\mathbf B|$ (Lec 1020 s1 figure).

### Recipe: force or torque on a loop
1. **Force on a segment:** write $d\boldsymbol\ell$ in the direction of I and do the cross product with B. Shortcut for uniform B: use the start-to-end chord vector.
2. **Torque:**
   - (a) Compute A and N.
   - (b) Find $\hat n$ with the right-hand rule. **Draw the top view** for hinged loops (HW6 5.4).
   - (c) $\mathbf m=NIA\hat n$, then $\mathbf T=\mathbf m\times\mathbf B$ component by component.
   - (d) Sense of rotation: point your right thumb along T. Your fingers show the rotation, e.g. "$-\hat z$ means clockwise viewed from above".

### Worked examples
**Example 5-1a: magnetic levitation with springs** (HW6 5.3, `HW6 sol p1`)
- **Given:** wire mass 20 g on two springs, which stretch 0.2 cm with no field. Turning on B stretches them 0.5 cm more. The source is 12 V with R = 4 Ω, and the wire length is 10 cm.
- **Spring constant:** $mg=2kd_1$, so $k=\dfrac{(0.02)(9.8)}{2(0.002)}=49$ N/m.
- **Magnetic force:** $F_m=2kd_2=2(49)(0.005)=0.49$ N.
- **Current:** $I=12/4=3$ A.
- **Field:** $F_m=IlB$, so $B=\dfrac{0.49}{(3)(0.1)}=\mathbf{1.63\ T}$.
- *Why:* the extra stretch is caused purely by the magnetic force, so the spring constant converts it to newtons.

**Example 5-1b: hinged loop torque** (HW6 5.4, `HW6 sol p2–3`)
- **Given:** N = 20, I = 0.5 A, a 0.2 × 0.4 m loop hinged on the z-axis, plane of the loop at 30° from the y-axis, and $\mathbf B=\hat y2.4$ T.
- **Moment magnitude:** $A=0.08$ m², so $m=20(0.5)(0.08)=0.8$ A·m².
- **Direction:** from the top view, the current goes up the hinge (out of the page) and down the far side. The right-hand rule gives $\hat n=-\hat x\cos30^\circ+\hat y\sin30^\circ$.
- **Torque:** $\mathbf T=0.8\hat n\times2.4\hat y=-\hat z(1.92)(0.866)=\mathbf{-\hat z\,1.66\ N\cdot m}$.
- The rotation is **clockwise viewed from above**. Check with the magnitude: $mB\sin60^\circ=1.66$ ✓.

**Example 5-1c: coil in an oblique field** (HW6 5.6, `HW6 sol p4`)
- **Given:** N = 20, I = 10 A, l = 30 cm, w = 10 cm, coil in the y–z plane, $\mathbf B=2\times10^{-2}(\hat x+2\hat y)$ T.
- **Moment:** $\mathbf m=\hat x\,20(10)(0.03)=\hat x6$ A·m².
- **Torque:** $\mathbf T=\hat x6\times 0.02(\hat x+2\hat y)=\hat z\,\mathbf{0.24\ N\cdot m}$.
- **Only the $\hat y$ part of B (⟂ to m) contributes.**

**Example 5-1d: torque to current** (Exercise 5-5, Lec 1020 s2)
- **Given:** N = 100, a 0.5 m square, B = 0.2 T, $T_{\max}=4\times10^{-2}$ N·m.
- **Solve:** $T_{\max}=NIAB$, so $I=\dfrac{0.04}{100(0.25)(0.2)}=\mathbf{8\ mA}$.

**Example G12** (original, verified)
- **Given:** N = 50, I = 2 A, a 0.1 × 0.2 m loop, B = 0.5 T, with 30° between $\hat n$ and B.
- **Moment:** $m=50(2)(0.02)=2$ A·m².
- **Torque:** $T=mB\sin30^\circ=$ **0.5 N·m**.

### Common traps
- Using the **wrong normal** (±n̂) flips the torque sign. Always do the right-hand rule from the actual current direction.
- θ in $\sin\theta$ is between **n̂ and B**, *not* between the loop plane and B.
- Forgetting N (the number of turns) in m.
- Claiming a net force on a closed loop in a **uniform** field. It is zero. A **non-uniform** field (e.g. near a wire, HW6 5.16) does give a net force.

### Connections
- m reappears as the source of magnetization in materials (5-5).
- The parallel-wire force (5-2) is this section's force law applied to the B made by another wire.

---

## 5-2 The Biot–Savart Law

### Core concepts and intuition
- Each current element $I\,d\boldsymbol\ell$ contributes $d\mathbf H$, with three properties:
  - **direction** $d\boldsymbol\ell\times\hat{\mathbf R}$ (the right-hand rule around the wire)
  - **inverse-square** fall-off
  - zero contribution along the wire's own line, because $d\boldsymbol\ell\parallel\hat{\mathbf R}$
- Total field = the vector sum (integral) of all the pieces. **Superposition** is the whole game.
- **Magnetic dipole.** Far away, a small loop looks like a magnetic dipole, with the same pattern as an electric dipole (Lec 1020 s3).

![wire](figures/fig_wire.png)

### Key equations
| Equation | Notes | Tag |
|---|---|---|
| $d\mathbf H=\dfrac{I}{4\pi}\dfrac{d\boldsymbol\ell\times\hat{\mathbf R}}{R^2}$, i.e. $\mathbf H=\dfrac{I}{4\pi}\int\dfrac{d\boldsymbol\ell\times\hat{\mathbf R}}{R^2}$ | R points **from the source to the field point** | [ON SHEET] |
| Infinite wire: $\mathbf B=\hat\phi\dfrac{\mu_0 I}{2\pi r}$ | | [ON SHEET] |
| Loop on its axis: $\mathbf H=\hat z\dfrac{Ia^2}{2(a^2+z^2)^{3/2}}$; at the centre $H=I/2a$ | | [ON SHEET] |
| **Finite segment** (Example 5-2): $\mathbf H=\hat\phi\dfrac{I}{4\pi r}(\cos\theta_1-\cos\theta_2)$; for a centred segment of length l: $\mathbf H=\hat\phi\dfrac{Il}{2\pi r\sqrt{4r^2+l^2}}$ | θ₁, θ₂ measured from the **+I direction** to the lines joining the segment's ends to P | **[MEMORIZE]** |
| **Semi-infinite wire**, point beside its end (Exercise 5-6): $\mathbf H=\hat\phi\dfrac{I}{4\pi r}$ | half of the infinite-wire value | **[MEMORIZE]** |
| Force between parallel wires: $F'=\dfrac{\mu_0I_1I_2}{2\pi d}$ N/m; **same direction → attract**, opposite → repel | Lec 1022 s1 | **[MEMORIZE]** |
| Centre of an N-turn circular loop: $H=NI/2a$ | | [MEMORIZE] (from the loop formula at z = 0) |

**Derivation sketch of the finite wire** (Example 5-2, Lec 1020 s2; `Chapter 5-2 - 5-3.pdf` p1).
- $d\boldsymbol\ell\times\hat R=\hat\phi\sin\theta\,dz$ and $R=r/\sin\theta$.
- From $z=-r\cot\theta$ you get $dz=r\csc^2\theta\,d\theta$.
- So $H=\frac{I}{4\pi r}\int_{\theta_1}^{\theta_2}\sin\theta\,d\theta=\frac{I}{4\pi r}(\cos\theta_1-\cos\theta_2)$.
- Infinite wire: θ₁ = 0 and θ₂ = π give $I/2\pi r$ ✓.

### Recipe: superposition of pieces
1. Break the shape into straight segments, arcs, full loops and infinite or semi-infinite wires.
2. For each piece, use the formula above and get **direction from the right-hand rule** (thumb along I, fingers curl). Put ⊙ or ⊗ at P.
3. Add components with signs. For an arc of angle α at its centre: $H=\dfrac{I\alpha}{4\pi a}$ (the fraction α/2π of the loop-centre value I/2a).

### Worked examples
**Example 5-2a: loop plus infinite wire** (HW6 5.15, `HW6 sol p5`)
- **Given:** a loop with a = 3 cm and I₁ = 10 A flowing **clockwise** viewed from +z, so its field points $-\hat z$. P is on the axis at h = 4 cm. An infinite wire ∥ z at $y_0=10$ cm carries I₂ = 20 A along +z.
- **Loop:** $H_z=-\dfrac{(10)(0.03)^2}{2(0.0025)^{3/2}}=-36.0$ A/m.
- **Wire:** distance 0.10 m, and $\hat z\times(-\hat y)=\hat x$, so $H_x=\dfrac{20}{2\pi(0.1)}=31.83$ A/m.
- **Total:** $\mathbf H=\hat x31.83-\hat z36.0$ A/m, with $|\mathbf H|=\mathbf{48.1\ A/m}$.

**Example 5-2b: square loop centre** (Exercise 5-8, Lec 1020 s4)
- **Given:** side 40 cm, 5 A clockwise from above.
- **One side:** with r = 0.2 and l = 0.4, $H_1=\dfrac{5(0.4)}{2\pi(0.2)\sqrt{0.16+0.16}}=2.81$ A/m.
- **Four sides:** $\mathbf H=\mathbf{-\hat z\,11.25\ A/m}$. Clockwise current gives $-\hat z$.

**Example 5-2c: radius from the centre field** (Exercise 5-7, Lec 1020 s4)
- **Given:** I = 4 A, H at the centre = 20 A/m.
- **One turn:** $a=I/2H=$ **10 cm**.
- **10 turns:** $a=NI/2H=$ **1 m**.

**Example 5-2d: force on a loop near a wire** (HW6 5.16, `HW6 sol p6`)
- **Given:** I₁ = 20 A in the wire, I₂ = 30 A in the loop, loop side ∥ wire b = 0.5 m, near side at d = 0.1 m, far side at 0.3 m.
- **Horizontal sides cancel.** The near side is parallel to I₁, so it attracts. The far side is antiparallel, so it repels.
- **Net force:** $F=\dfrac{\mu_0I_1I_2b}{2\pi}\left(\dfrac1d-\dfrac1{d+a}\right)=(6\times10^{-5})(6.667)=\mathbf{4\times10^{-4}\ N}$, toward the wire.

### Common traps
- Using cos θ with θ measured from the **wrong end**. θ is measured from the direction of I.
- Forgetting that a field point **on the line** of a straight segment gets **zero** from that segment.
- Mixing H and B: $B=\mu_0H$ in air.
- Loop direction: **counter-clockwise viewed from +z gives +ẑ** at the centre.

### Connections
- Biot–Savart always works; **Ampère (5-3)** is faster when there is symmetry.
- The loop result feeds the solenoid (5-7) and the dipole idea (5-5).
- The parallel-wire force is 5-1 + 5-2 combined.

---

## 5-3 Maxwell's Magnetostatic Equations (Gauss for magnetism, Ampère)

### Core concepts
- **$\nabla\cdot\mathbf B=0$.** There are no magnetic monopoles. Field lines always close, and the flux out of any closed surface is 0 (Lec 1022 s2 bar-magnet figure).
- **Ampère's law:** $\oint_C\mathbf H\cdot d\boldsymbol\ell=I_{\text{enc}}$. If symmetry makes H constant and tangent along a contour, $H\cdot(\text{length})=I_{\text{enc}}$.
- The **symmetries that work**:
  - infinite wire or cylinder (circles)
  - coax (circles)
  - toroid (circles inside the core)
  - infinite current sheet (rectangle)
  - long solenoid (rectangle)

### Key equations
| Equation | Tag |
|---|---|
| $\nabla\cdot\mathbf B=0$; $\nabla\times\mathbf H=\mathbf J$; $\oint\mathbf H\cdot d\boldsymbol\ell=I$ | [ON SHEET] |
| Solid wire (radius a, uniform J): $H=\dfrac{rI}{2\pi a^2}$ for r < a, and $\dfrac{I}{2\pi r}$ for r > a (Example 5-4) | **[MEMORIZE]** (or re-derive in 30 s) |
| Coax: $H=0$ outside, because the net enclosed current is 0 (Exercise 5-10) | [MEMORIZE] |
| Toroid: $\mathbf H=\hat\phi\dfrac{NI}{2\pi r}$ inside the core, **0** for r < a and r > b. The sign follows the winding; in the Lec 1022 figure it is $-\hat\phi$. | **[MEMORIZE]** |
| Infinite sheet $\mathbf J_s=\hat xJ_s$ in the x–y plane: $\mathbf H=\mp\hat y\,J_s/2$ for z ≷ 0, i.e. $\mathbf H=\tfrac12\mathbf J_s\times\hat n$ | **[MEMORIZE]** |
| Long solenoid: $B=\mu nI$ inside, $n=N/l$ | [ON SHEET] |

![Ampere](figures/fig_ampere.png)

### Recipe: Ampère's law
1. Look at the symmetry and **guess the direction** of H ($\hat\phi$ for line currents, parallel to the sheet for sheets).
2. Pick a contour where H is constant and tangent.
3. Compute $I_{\text{enc}}=\int\mathbf J\cdot d\mathbf s$. **Watch for non-uniform J:** $ds=2\pi r'dr'$.
4. Solve for H in **each region**: inside, between, outside.

### Worked examples
**Example 5-3a: non-uniform J** (HW6 5.22, `HW6 sol p7`)
- **Given:** $\mathbf J=\hat zJ_0/r$ in a wire of radius a.
- **Inside:** $I_{\text{enc}}=\int_0^r\frac{J_0}{r'}2\pi r'dr'=2\pi J_0r$, so $H_\phi\,2\pi r=2\pi J_0r$ and $\mathbf H=\hat\phi J_0$ (constant).
- **Outside:** $\mathbf H=\hat\phi J_0a/r$.
- *Why:* the 1/r in J cancels the r in the area element.

**Example 5-3b: uniform J, two ways** (HW7 5.28, `HW7 sol p3–4`)
- **Given:** $\mathbf J=\hat zJ_0$.
- **Ampère:** $H_\phi2\pi r=J_0\pi r^2$, so $\mathbf H=\hat\phi J_0r/2$.
- This matches B = ∇×A from part (b) (see 5-4).

**Example 5-3c: superconducting wire** (Exercise 5-11, Lec 1022 s3, iClicker answer B)
- **Given:** diameter 0.1 mm, B at the surface must stay ≤ 0.12 T.
- **Solve:** $B=\mu_0I/2\pi a$, so $I=\dfrac{2\pi(0.05\times10^{-3})(0.12)}{4\pi\times10^{-7}}=\mathbf{30\ A}$.

**Example 5-3d: coax outside** (Exercise 5-10)
- An Ampère loop outside encloses $+I-I=0$, so **H = 0**. This is why coax doesn't radiate or couple at low frequency.

### Common traps
- Using the **total** current when the loop is inside the conductor. Use $I_{\text{enc}}$.
- Toroid: H is **not** zero inside the core and **is** zero in the hole and outside.
- Current sheet: the magnitude **J_s/2** is the same on both sides, with **opposite directions**.

### Connections
- Ampère in differential form ($\nabla\times\mathbf H=\mathbf J$) becomes ∇²A = −μJ in 5-4.
- Ch6 adds $\partial\mathbf D/\partial t$ to it.
- The coax H field gives the coax L′ (5-7) and $W_m$ (5-8).

---

## 5-4 Vector Magnetic Potential

### Core concepts
- Since $\nabla\cdot\mathbf B=0$, B can always be written as the curl of something: $\mathbf B=\nabla\times\mathbf A$. A is the **vector potential** (Wb/m).
- **A is not unique.** Adding any curl-free field (any $\nabla f$) leaves B unchanged. The course picks the **Coulomb gauge** $\nabla\cdot\mathbf A=0$.
- Then Ampère becomes the **vector Poisson equation** $\nabla^2\mathbf A=-\mu\mathbf J$, which is the magnetic twin of $\nabla^2V=-\rho/\varepsilon$.
- **Flux two ways:** $\Phi=\int_S\mathbf B\cdot d\mathbf s=\oint_C\mathbf A\cdot d\boldsymbol\ell$ (Stokes).

### Key equations
| Equation | Tag |
|---|---|
| $\mathbf B=\nabla\times\mathbf A$, $\nabla^2\mathbf A=-\mu\mathbf J$ | [ON SHEET] |
| $\Phi=\oint_C\mathbf A\cdot d\boldsymbol\ell$ | **[MEMORIZE]** (Stokes + the line above) |
| Gauge rule: $\mathbf A'=\mathbf A+\mathbf G$ is valid **iff** $\nabla\times\mathbf G=0$ | **[MEMORIZE]** |
| Curl in Cartesian: $\nabla\times\mathbf A=\hat x(\partial_yA_z-\partial_zA_y)+\hat y(\partial_zA_x-\partial_xA_z)+\hat z(\partial_xA_y-\partial_yA_x)$ | [MEMORIZE]; the Ch3 vector sheet may not be provided |

### Recipe
1. Write the components of A and do the curl **one component at a time** (HW7 5.27 layout).
2. For flux, either integrate $B_n$ over the surface or do $\oint\mathbf A\cdot d\boldsymbol\ell$ around the edge **counter-clockwise** for a $+\hat z$ normal.
3. For gauge questions, compute the **curl of the added term** only.

### Worked examples
**Example 5-4a** (HW7 5.27, `HW7 sol p1–2`)
- **Given:** $\mathbf A=\hat x5\cos\pi y+\hat z(2+\sin\pi x)$.
- **Curl:** $\mathbf B=-\hat y\pi\cos\pi x+\hat z5\pi\sin\pi y$ T.
- **Flux through the 0.25 m square centred at the origin:** $\int B_z$ involves $\int_{-0.125}^{0.125}\sin\pi y\,dy=0$, because the integrand is odd. So **Φ = 0**.
- **Line integral check:** only the x-directed edges contribute, $1.25\cos\frac{\pi}{8}-1.25\cos\frac{\pi}{8}=0$ ✓.

**Example 5-4b** (HW7 5.28)
- **Given:** $\mathbf A=-\hat z\frac{\mu_0J_0}{4}(x^2+y^2)$.
- **Poisson check:** $\nabla^2A_z=-\frac{\mu_0J_0}{4}(2+2)=-\mu_0J_0$ ✓, so A is consistent with $\mathbf J=\hat zJ_0$.
- **Curl:** $\mathbf B=\frac{\mu_0J_0}{2}(-\hat xy+\hat yx)=\frac{\mu_0J_0}{2}r\hat\phi$, so $\mathbf H=\hat\phi J_0r/2$. This matches Ampère.

**Example 5-4c: gauge iClicker** (Lec 1027 s1 / Lec 1022)
- **Given:** $\mathbf B=C(2xy\hat x-y^2\hat y)$ with $\mathbf A=Cxy^2\hat z$.
- **Option A:** adds $C'(z^2\hat x-\hat y-y^2\hat z)$, whose curl is $(-2C'y,\,2C'z,\,0)\ne0$. **Not valid.**
- **Option B:** adds $C'(x^2\hat x+y^2\hat y)$, whose curl is $0$. **Valid.**
- **Options C and D:** add $\pm\frac{C}{3}x^3\hat z$, whose curl is $\mp Cx^2\hat y\neq0$. Not valid.
- ⚠ The 10/27 slide's key says **A**. That disagrees with this computation; see `questions_for_me.md` #7. The 10/22 version, $C'(x\hat x-\hat y-z\hat z)$, *is* curl-free.

### Common traps
- Curl sign errors in the $\hat y$ component. It is $\partial_zA_x-\partial_xA_z$; the order is easy to flip.
- Claiming the flux is non-zero for an odd integrand over a symmetric region.

### Connections
- A gives flux, and flux gives inductance (5-7) and Faraday's law (Ch6).
- The phasor form of A appears again in antennas (beyond this course).

---

## 5-5 Magnetic Properties of Materials

### Core concepts (conceptual; MC material)
- **Atoms are tiny current loops.** Orbital and spin electron moments (Lec 1027 s2).
- **Magnetization M** = net dipole moment per volume:
  - $\mathbf B=\mu_0(\mathbf H+\mathbf M)$
  - $\mathbf M=\chi_m\mathbf H$
  - so $\mathbf B=\mu_0(1+\chi_m)\mathbf H=\mu\mathbf H$
  - $\mu_r=1+\chi_m$

| | Diamagnetic | Paramagnetic | Ferromagnetic |
|---|---|---|---|
| Permanent dipole moment | No | Yes, but weak | Yes, and strong |
| Mechanism | electron **orbital** moment | electron **spin** moment | magnetized **domains** |
| Induced field vs. external | **Opposite** | **Same** | **Hysteresis** |
| Examples | Bi, Cu, diamond, Au, Pb, Hg, Ag, Si | Al, Ca, Cr, Mg, Nb, Pt, W | Fe, Ni, Co |
| $\chi_m$ | ≈ −10⁻⁵ | ≈ +10⁻⁵ | $\lvert\chi_m\rvert\gg1$, hysteretic |
| $\mu_r$ | ≈ 1 | ≈ 1 | ≫ 1 |

(Source: Lec 1027 s3, Ulaby Table 5-2.)

- **Hysteresis** (Lec 1029 s1): B depends on the history of H.
  - **Saturation:** all domains are aligned.
  - **Remanence $B_r$:** B left over at H = 0. This is how permanent magnets work.
  - **Coercive field $H_c$:** the H needed to bring B back to 0.
  - **Hard** material: wide loop (permanent magnets).
  - **Soft** material: narrow loop (transformer cores, because it loses little energy per cycle; the energy lost per cycle is proportional to the loop area).

### Key equations
$\mathbf B=\mu\mathbf H$ (sheet). Everything else in this section is **[MEMORIZE]**: $\mu_r=1+\chi_m$, $\mathbf M=\chi_m\mathbf H$, and the table above.

### Worked examples (conceptual)
1. **Copper vs. aluminium.** Cu is diamagnetic (χ < 0), so it is very weakly repelled. Al is paramagnetic (χ > 0), so it is weakly attracted. Both have μ_r ≈ 1, so treat them as μ₀ in calculations.
2. **Why a soft-iron transformer core?** Small hysteresis area means little energy lost per cycle, and μ_r ≫ 1 makes a large flux for a small current.
3. **Remanent B but zero H.** At A2 on the loop (Lec 1029 s1), H = 0 but B = B_r ≠ 0. That's a permanent magnet.

### Traps
- "Diamagnetic means not magnetic." Wrong: the induced field *opposes* the applied field.
- Paramagnetic and diamagnetic materials still have μ_r ≈ 1 to 5 decimal places.

---

## 5-7 Inductance

### Core concepts
- **Flux linkage** $\Lambda=N\Phi$ (Wb·turns).
- **Self-inductance** $L=\Lambda/I$ (H). It is purely **geometry** times μ; the current cancels out.
- **Mutual inductance** $L_{12}=\Lambda_{12}/I_1$: flux from loop 1 linking loop 2.

**Two routes to L:**
1. **Flux route.** Assume I, find B (Ampère or Biot–Savart), integrate the flux over the right surface, multiply by N, divide by I.
2. **Energy route (5-8).** $L=2W_m/I^2$.

### Key equations
| Equation | Tag |
|---|---|
| $L=\Lambda/I=N\Phi/I$ | [ON SHEET] |
| Solenoid: $B\approx\mu nI$; **$L=\mu N^2S/l$** (S = cross-section, l = length) | B [ON SHEET], **L [MEMORIZE]** |
| Finite solenoid on axis: $\mathbf B=\hat z\frac{\mu nI}{2}(\sin\theta_2-\sin\theta_1)$ | (Lec 1029 s2) reference only |
| Coax: $L'=\dfrac{\mu}{2\pi}\ln\dfrac ba$ H/m (Example 5-8) | in Table 2-1 [ON SHEET] |
| Two-wire (HW7 5.37): $L'=\dfrac{\mu}{\pi}\ln\dfrac{d-a}{a}\approx\dfrac{\mu}{\pi}\ln\dfrac da$ | Table 2-1 has the exact $\cosh^{-1}$ form [ON SHEET] |
| Mutual: $L_{12}=\dfrac{N_2}{I_1}\int_{S_2}\mathbf B_1\cdot d\mathbf s$ | [MEMORIZE] |

**Derivation: coax** (Example 5-8, `Chapter 5-4 5-5 5-7 5-8.pdf`)
- Between the conductors $B=\mu I/2\pi r$.
- The flux through a rectangle of length l between a and b is $\Phi=\int_a^b\frac{\mu I}{2\pi r}l\,dr=\frac{\mu Il}{2\pi}\ln\frac ba$.
- So $L'=\Phi/(Il)=\frac{\mu}{2\pi}\ln(b/a)$.

### Recipe: inductance by flux
1. Assume I.
2. Find B in the region the flux passes through.
3. Choose the surface S that the flux links (between the conductors).
4. $\Phi=\int B\,ds$, then $L=N\Phi/I$. Per unit length: divide by l at the end.

### Worked examples
**Example 5-7a: two-wire line** (HW7 5.37, `HW7 sol p5–6`)
- **Field between the wires:** $B(x)=\dfrac{\mu I}{2\pi x}+\dfrac{\mu I}{2\pi(d-x)}$. The two fields **add** between antiparallel currents.
- **Flux:** integrate from a to d − a over length l. Each term gives $\ln\frac{d-a}{a}$.
- **Result:** $L'=\dfrac{\mu}{\pi}\ln\dfrac{d-a}{a}$.

**Example G1: solenoid** (original, verified)
- **Given:** N = 500, l = 20 cm, radius 1 cm, air core.
- **Solve:** $L=\dfrac{(4\pi\times10^{-7})(500)^2\pi(0.01)^2}{0.2}=\mathbf{0.494\ mH}$.

**Example 5-7b: coax per unit length** (Example 5-8 / HW7 5.39 data)
- **Given:** a = 5 cm, b = 10 cm, air.
- **Per metre:** $L'=2\times10^{-7}\ln2=0.139\ \mu$H/m.
- **For 3 m:** L = **0.416 μH**.

### Traps
- Using the total wire radius instead of the region where the flux actually is.
- Forgetting $N^2$ for a solenoid: one N comes from B, and one N from the linkage.
- In a two-wire line the fields add between the wires. They don't cancel.

---

## 5-8 Magnetic Energy

### Core concepts
- Energy is stored in the field, with density $w_m=\tfrac12\mu H^2=\tfrac12\mathbf B\cdot\mathbf H$ (J/m³).
- The total, $W_m=\int_V w_m\,dV=\tfrac12LI^2$, gives a second way to find L.

### Key equations
| Equation | Tag |
|---|---|
| $w_m=\tfrac12\mu H^2$ | [ON SHEET] |
| $W_m=\tfrac12LI^2$, $L=2W_m/I^2$ | **[MEMORIZE]** |
| Cylindrical volume element: $dV=r\,dr\,d\phi\,dz$; for a shell of length l: $2\pi rl\,dr$ | **[MEMORIZE]** |

### Recipe
1. Get H(r) from Ampère.
2. Integrate $\frac12\mu H^2$ over the volume where H ≠ 0.
3. Set $W_m=\frac12LI^2$ if L is asked for.

### Worked examples
**Example 5-8a: coax energy** (HW7 5.39, `HW7 sol p7`)
- **Given:** 3 m long, a = 5 cm, b = 10 cm, air. $H=I/2\pi r$ between the conductors.
- **Energy:** $W_m=\frac{\mu_0}{2}\int_a^b\frac{I^2}{4\pi^2r^2}2\pi rl\,dr=\frac{\mu_0I^2l}{4\pi}\ln\frac ba=\mathbf{2.08\times10^{-7}I^2}$ J.
- **Inductance:** $L=2W_m/I^2=$ **4.16 × 10⁻⁷ H** ✓ (matches 5-7b).

**Example G2: solenoid energy two ways** (original, verified)
- **Given:** the G1 solenoid at I = 2 A.
- **From L:** $W_m=\frac12LI^2=9.87\times10^{-4}$ J.
- **From the field:** $B=\mu_0nI=6.28$ mT, $w_m=B^2/2\mu_0=15.7$ J/m³, volume $Sl=6.28\times10^{-5}$ m³, so $W_m=$ **9.87 × 10⁻⁴ J** ✓.

**Example 5-8b** (handwritten Example 5-10, `Chapter 5-4 5-5 5-7 5-8.pdf`)
- Same coax geometry, done by the energy method in the notes. They write "H = μB", which should read **H = B/μ** (flagged).
- This is the energy-method cross-check of the coax L′.

### Traps
- Using $\frac12\mu H^2$ with B in place of H. If you have B, use $B^2/2\mu$.
- Integrating over the conductors. For ideal thin conductors the field energy is in the dielectric only (HW7 5.39 asks for "insulating medium").

### Chapter 5 Memorize list (not on the sheet)
1. $\lvert T\rvert=NIAB\sin\theta$, with θ between n̂ and B. The net force on a closed loop in uniform B is 0.
2. Finite wire: $H=\frac{I}{4\pi r}(\cos\theta_1-\cos\theta_2)$; centred segment: $\frac{Il}{2\pi r\sqrt{4r^2+l^2}}$; semi-infinite: $I/4\pi r$; arc: $I\alpha/4\pi a$; N-turn loop centre: $NI/2a$.
3. Parallel wires: $F'=\mu_0I_1I_2/2\pi d$. Same direction attracts.
4. Ampère results: solid wire inside $rI/2\pi a^2$; coax outside 0; toroid $NI/2\pi r$; sheet $J_s/2$.
5. $\Phi=\oint\mathbf A\cdot d\boldsymbol\ell$; gauge: you can add only curl-free terms; the curl formula.
6. Materials table; $\mu_r=1+\chi_m$.
7. $L_{sol}=\mu N^2S/l$; two-wire $L'=(\mu/\pi)\ln((d-a)/a)$; mutual $L_{12}$.
8. $W_m=\frac12LI^2$; $dV=2\pi rl\,dr$.

---

# Chapter 6: Maxwell's equations for time-varying fields (about 10 %)

**Big picture.** When fields change in time, two of the static equations pick up a new term (`Chapter 6-1 6-2 6-3 6-7.pdf` p1):
- $\nabla\times\mathbf E=0$ becomes $\nabla\times\mathbf E=-\partial\mathbf B/\partial t$. This is Faraday: a changing B makes a circulating E.
- $\nabla\times\mathbf H=\mathbf J$ becomes $\nabla\times\mathbf H=\mathbf J+\partial\mathbf D/\partial t$. This is displacement current.

*Not on the final:* **6-4** (moving conductor in a static field) and **6-5** (the generator). One idea from 6-4 is needed for 6-6: the motional emf $\oint(\mathbf u\times\mathbf B)\cdot d\boldsymbol\ell$, which is on the sheet.

## 6-1 Faraday's Law

### Core concepts and intuition
- **A changing magnetic flux through a loop induces an emf around it:** $V_{\text{emf}}=-N\,d\Phi/dt$.
- **Sign (Lenz's law):** the induced current flows in the direction whose own field **opposes the change in flux**, not the flux itself. The notes underline "opposes the *change*".
- The emf has two possible causes:
  - **B changing with the loop fixed:** transformer emf $V^{tr}$ (6-2)
  - **the loop moving through B:** motional emf $V^m$ (6-4/6-6)
  - In general, $V_{\text{emf}}=V^{tr}+V^m$.
- **Polarity convention** (notes p1): $d\mathbf s$ is tied to the loop's circulation by the right-hand rule. The + terminal is where positive circulation exits.

### Key equations
| Equation | Tag |
|---|---|
| $\nabla\times\mathbf E=-\partial\mathbf B/\partial t$; $V_{\text{emf}}=\oint\mathbf E\cdot d\boldsymbol\ell=-N\frac{d\Phi}{dt}=-N\frac{d}{dt}\int_S\mathbf B\cdot d\mathbf s$ | [ON SHEET] |
| Lenz: the induced I opposes $d\Phi/dt$ | **[MEMORIZE]** (rule, not formula) |
| Induced current $I=V_{\text{emf}}/R_{\text{total}}$, where $R_{\text{total}}$ includes the loop's internal R | [MEMORIZE] |

## 6-2 Stationary Loop in a Time-Varying Magnetic Field (transformer emf)

### Key equation
$V^{tr}_{\text{emf}}=-N\int_S\frac{\partial\mathbf B}{\partial t}\cdot d\mathbf s$ **[ON SHEET]**. Only B depends on t; S is fixed.

### Recipe
1. Choose $d\mathbf s$ (normally $+\hat z$ for a loop in the x–y plane). Only the component of B along $d\mathbf s$ matters.
2. $\Phi(t)=\int\mathbf B\cdot d\mathbf s$. Do the spatial integral first if B varies over the loop, as in HW8 6.6.
3. $V=-N\,d\Phi/dt$, then $I=V/R$.
4. **Direction:** if Φ is increasing along $+\hat z$, the induced current circulates so that its own B points $-\hat z$. That is **clockwise viewed from +z**, i.e. $-\hat\phi$.

### Worked examples
**Example 6-1** (Lec 1103 s2; notes p1)
- **Given:** N = 10 turns, a = 10 cm, loop in the x–y plane, $\mathbf B=B_0(\hat y2+\hat z3)\sin\omega t$, B₀ = 0.2 T, ω = 10³ rad/s, R = 1 kΩ.
- **(a) Flux:** only $B_z$ passes through the loop, so $\Phi=3B_0\pi a^2\sin\omega t$.
- **(b) emf:** $V^{tr}=-N\cdot3\pi a^2B_0\omega\cos\omega t=-(10)(3\pi)(0.01)(0.2)(10^3)\cos10^3t=\mathbf{-188.5\cos10^3t\ V}$.
- **(c) Polarity:** at t = 0, $d\Phi/dt>0$, so the current opposes it and **flows clockwise**. $V^{tr}(0)=-188.5$ V.
- **(d) Current:** $I=V/R$, magnitude **0.19 A**, i.e. 0.19 cos 10³t A as written in the notes.

**Example 6-2a: wire next to a loop** (HW8 6.6, `HW8 sol p3`)
- **Given:** a long wire with $I(t)=5\cos(2\pi\times10^4t)$ A. A coplanar square loop spans y = 5 to 15 cm, height b = 10 cm. Internal R = 1 Ω, external R = 4 Ω.
- **Flux:** $\Phi=\int_{0.05}^{0.15}\frac{\mu_0I}{2\pi y}b\,dy=\frac{\mu_0b}{2\pi}\ln3\cdot I(t)=2.197\times10^{-8}I(t)$ Wb.
- **emf:** $V=-d\Phi/dt=$ **6.90 sin(2π×10⁴t) mV**.
- **Current:** $I_{\text{ind}}=6.90/5=$ **1.38 sin(2π×10⁴t) mA**. It is clockwise in the figure when the sine is positive.

**Example 6-2b: Lenz direction vs. time** (HW8 6.2, `HW8 sol p1–2`)
- **Given:** $\mathbf B=\hat zB_0\sin\omega t$ through a loop in the x–y plane.
- **Rate of change:** $d\Phi/dt\propto\cos\omega t$.
- **Results:**
  - t = 0: increasing, so I flows along $-\hat\phi$.
  - ωt = π/4: still increasing, so $-\hat\phi$.
  - ωt = π/2: dΦ/dt = 0, so **I = 0**.

**Example 6-2c: iClicker on where the emf is largest** (Lec 1103 s3, answer **C = R**)
- The emf is ∝ |dB/dt|, which is largest where B **crosses zero** (point R), *not* where B peaks (P).

![faraday](figures/fig_faraday.png)

### Traps
- Taking the emf to be largest when B is largest. Wrong: it is largest when B changes fastest.
- Including B components that lie **in** the loop's plane. They contribute no flux ($\hat y2$ in Example 6-1).
- Forgetting N, or forgetting the internal resistance in $R_{\text{total}}$.

## 6-3 The Ideal Transformer

### Core concepts
- Two coils share a core with μ → ∞, so all the flux links both coils.
- The **same Φ** links both, so $V_1=-N_1d\Phi/dt$ and $V_2=-N_2d\Phi/dt$.
- **No losses**, so $P_1=P_2$.

### Key equations (all **[MEMORIZE]**, none on the sheet)
$$\frac{V_1}{V_2}=\frac{N_1}{N_2},\qquad \frac{I_1}{I_2}=\frac{N_2}{N_1},\qquad R_{\text{in}}=\frac{V_1}{I_1}=\left(\frac{N_1}{N_2}\right)^2R_L$$

### Worked examples
**Example G3** (original, verified)
- **Given:** $N_1/N_2=10$, $V_1=120$ V, $R_L=8$ Ω.
- **Secondary:** $V_2=12$ V and $I_2=1.5$ A.
- **Primary:** $I_1=0.15$ A, and $R_{in}=100\cdot8=$ **800 Ω**.
- **Power check:** 120·0.15 = 12·1.5 = 18 W ✓.

**Example 6-3a: matching with a transformer**
- **Problem:** make an 8 Ω speaker look like 800 Ω.
- **Solve:** $N_1/N_2=\sqrt{800/8}=10$.

**Example 6-3b: conceptual**
- A *step-up* transformer raises V and lowers I by the same ratio. A dc voltage gives **no** output, because there is no dΦ/dt.

## 6-6 Moving Conductor in a Time-Varying Field (unconfirmed title, see Q4)

### Core concept
- The total emf when **both** B(t) changes **and** the loop moves is the sum of the two pieces:

$$V_{\text{emf}}=V^{tr}+V^m=-\int_S\frac{\partial\mathbf B}{\partial t}\cdot d\mathbf s+\oint_C(\mathbf u\times\mathbf B)\cdot d\boldsymbol\ell\quad\text{[ON SHEET: both pieces]}$$

- Equivalently $V=-d\Phi/dt$ with the **total** derivative, where both B and the area change.
- **Motional emf** (borrowed from 6-4): a rod of length l moving at velocity u ⟂ B has $|V^m|=uBl$.

### Worked examples
**Example G4** (original, verified)
- **Given:** a rod of length 0.5 m moves at 4 m/s ⟂ to a uniform B = 0.3 T.
- **Solve:** $|V^m|=uBl=$ **0.6 V**.
- **Polarity:** $\mathbf u\times\mathbf B$ points toward the + end.

**Example 6-6a** (setup only)
- **Given:** a sliding bar on rails (width l, position x(t)) in $\mathbf B=\hat zB_0\cos\omega t$.
- **Setup:** $\Phi=B_0\cos\omega t\cdot l\,x(t)$, so
  $$V=-\frac{d\Phi}{dt}=\underbrace{B_0\omega\sin\omega t\,l\,x}_{\text{transformer}}\;\underbrace{-B_0\cos\omega t\,l\,\dot x}_{\text{motional}}.$$
- Both pieces appear automatically.

**Example 6-6b** (conceptual)
- **Given:** a loop moving through a **uniform, static** B with fixed orientation.
- **Result:** Φ doesn't change, so V = 0. The motional emfs on opposite sides cancel.

## 6-7 bonus: displacement current (it was in the lecture notes; included in case "6-6" means this)
- $\mathbf J_d=\partial\mathbf D/\partial t$ **[ON SHEET]**.
- In a capacitor gap no charge flows, but $I_d=\int\mathbf J_d\cdot d\mathbf s=C\,dV/dt$ equals the conduction current in the wire. This keeps Ampère consistent.
- **Example:** for $V=V_0\cos\omega t$ across a capacitor, $I_d=-CV_0\omega\sin\omega t$, the same as the wire current $I_c=C\,dV/dt$.

### Chapter 6 Memorize list
- Lenz's rule (it opposes the **change**).
- $I=V_{emf}/R_{total}$; the emf is largest at the B zero-crossings.
- Ideal-transformer ratios and $R_{in}=(N_1/N_2)^2R_L$.
- Motional $\lvert V\rvert=uBl$.
- $I_d=C\,dV/dt$.

---

# Chapter 1: Waves, spectrum, complex numbers, phasors (about 10 %)

## 1-4 Traveling Waves (unconfirmed title)

### Core concepts and intuition
- A **traveling wave** is a shape that moves without changing form: $y(x,t)=A\cos(\omega t-\beta x+\phi_0)$.
- Track a crest, where the phase is constant: $\omega t-\beta x=$ const, so $x=(\omega/\beta)t+$ const. The crest moves in **+x** at $u_p=\omega/\beta$.
- **Direction rule:**
  - **Opposite** signs on the t and x terms → **+x** travel.
  - **Same** signs → **−x** travel.
- In a lossy medium the amplitude decays: $y=Ae^{-\alpha x}\cos(\omega t-\beta x+\phi_0)$, with α in Np/m.

![travel](figures/fig_travel.png)

### Key equations
| Equation | Tag |
|---|---|
| $y=A e^{-\alpha x}\cos(\omega t-\beta x+\phi_0)$ | [ON SHEET] |
| $u_p=f\lambda=\omega/\beta$, $\omega=2\pi f$, $\beta=2\pi/\lambda$, $T=1/f$ | [ON SHEET] |
| Direction rule | **[MEMORIZE]** |
| In a medium: $u_p=c/\sqrt{\varepsilon_r}$ (for μ_r = 1) | [MEMORIZE] (the TL form is on the sheet) |

### Recipe
1. Rewrite into the form $\cos(\omega t\mp\beta x+\phi_0)$. If you are given sin, use $\sin x=\cos(x-\pi/2)$.
2. Read off A, ω and β.
3. f = ω/2π, λ = 2π/β, $u_p=\omega/\beta$. The direction comes from the sign rule.
4. Reference phase φ₀ = the constant in the argument, **with the same function (sin or cos) as given**.

### Worked examples
**Example 1-4a** (HW8 1.4, `HW8 sol p4`)
- **Given:** $y=2\sin(4\pi t+10\pi x)$ cm.
- **Direction:** the signs are the same, so it travels **−x**.
- **Parameters:** φ₀ = 0, f = 2 Hz, λ = 20 cm, $u_p=$ **0.4 m/s** in the −x direction.

**Example G14** (original, verified)
- **Given:** $v=3\cos(2\pi\times10^9t-30z+\pi/4)$.
- **Speed and wavelength:** $u_p=2\pi\times10^9/30=2.09\times10^8$ m/s and λ = 20.9 cm, travelling **+z**.
- **Medium:** if μ_r = 1, $\varepsilon_r=(c/u_p)^2=$ **2.05**.

**Example 1-4b: iClicker** (Lec 1117 s1)
- **Question:** for $v=A e^{-Bz}\cos(Ct-Dz+E)$, what is $u_p$?
- **Answer:** $u_p=C/D$ (**option A**). The amplitude factors A and $e^{-Bz}$ don't affect the phase speed.

### Traps
- Reading λ from the coefficient of x without dividing 2π by it.
- Calling a wave **+x** when the signs are the same.
- Units: β in rad/m, so λ comes out in m.

## 1-5 The Electromagnetic Spectrum (unconfirmed title)

### Core concepts (MC material)
- All EM waves travel at c = 3 × 10⁸ m/s in vacuum, with $\lambda f=c$.
- **Order by increasing frequency:** radio → microwave → infrared → visible (≈ 400–700 nm) → ultraviolet → X-ray → gamma (Lec 1105).
- **Ionizing:** UV and above. **Non-ionizing:** radio through visible.

### Worked examples
- **G7a:** Wi-Fi at 2.4 GHz has λ = c/f = **12.5 cm**, which is microwave.
- **G7b:** green light at 500 nm has f = c/λ = **600 THz**.
- **1-5c:** a 60 Hz power line has λ = 5000 km, so the line is "electrically short". This connects to the 2-1 rule of l/λ.

## 1-6 Review of Complex Numbers (unconfirmed title)

### Core concepts
- $z=x+jy=|z|e^{j\theta}$, with $|z|=\sqrt{x^2+y^2}$.
- **θ needs the quadrant check:**
  - $\tan^{-1}(y/x)$ is right only for x > 0.
  - For x < 0, **add 180°**.
- **Multiply and divide in polar form** (multiply magnitudes, add angles). **Add and subtract in rectangular form.**
- $z^*=x-jy$ and $|z|=\sqrt{zz^*}$.
- Useful identities: $j=e^{j\pi/2}$, $-1=e^{j\pi}$, $1/j=-j$.

| Equation | Tag |
|---|---|
| Euler $e^{j\theta}=\cos\theta+j\sin\theta$; polar ↔ rect conversions | [ON SHEET] |
| Quadrant correction | **[MEMORIZE]** |

### Worked examples
**Example 1-6a** (HW8 1.17, `HW8 sol p5–6`)
- **Given:** $z_1=3-j2$, $z_2=-4+j3$.
- **Polar forms:** $z_1=3.61\angle-33.69^\circ$ and $z_2=5\angle143.13^\circ$ (second quadrant: 180° − 36.87°).
- **Product:** $z_1z_2=18.03\angle109.44^\circ$. Rectangular check: (3 − j2)(−4 + j3) = −6 + j17 ✓.
- **Ratio:** $z_1/z_2=0.72\angle-176.82^\circ$.
- **Cube:** $z_1^3=46.87\angle-101.07^\circ$.

**Example 1-6b: iClicker** (Lec 1119 s1, answer A)
- **Compute:** $\frac{1+j}{3+j}=\frac{\sqrt2\angle45^\circ}{\sqrt{10}\angle18.43^\circ}=$ **0.447∠26.6°**.
- *This is exactly the Γ of Example 2-5*, so it bridges Ch1 and Ch2.

**Example 1-6c**
- **Given:** $\Gamma=\frac{-45+j40}{105+j40}$.
- **Numerator:** the second quadrant gives 180° − 41.63° = 138.37°.
- **Denominator:** 20.85°.
- **Result:** $\Gamma=$ **0.536∠117.5°** (G15).

## Phasors (textbook 1-7; needed by everything after; see Q5)

### Core concepts
- For sinusoidal steady state, every quantity has the form $A\cos(\omega t+\phi)$. All information is in $(A,\phi)$, so store it as a phasor $\tilde V=Ae^{j\phi}$.
- **Time domain → phasor:** write the signal as a **cosine** first, then read off magnitude and phase.
- **Phasor → time domain:** $v(t)=\mathrm{Re}\{\tilde Ve^{j\omega t}\}$.
- **Calculus becomes algebra:** $d/dt\to j\omega$ and $\int dt\to 1/j\omega$.
- So the impedances are $Z_R=R$, $Z_L=j\omega L$, $Z_C=1/j\omega C$.
- **Spatial phasors** carry $e^{\mp j\beta z}$:
  - $e^{-j\beta z}$ is the **+z** wave
  - $e^{+j\beta z}$ is the **−z** wave

| Equation | Tag |
|---|---|
| Phasor definition and transform table (cos, sin, d/dt, ∫) | [ON SHEET] |
| $Z_L=j\omega L$, $Z_C=1/(j\omega C)=-j/(\omega C)$ | [MEMORIZE] (Ch2 loads use them constantly) |

### Worked examples
**Example P-a** (HW8 1.27, `HW8 sol p7`)
- **(a)** $-5e^{j\pi/3}=5e^{j4\pi/3}$, so $v=5\cos(\omega t-2\pi/3)$.
- **(b)** $j6e^{-j\pi/4}=6e^{j\pi/4}$, so $v=6\cos(\omega t+\pi/4)$.
- **(c)** $6+j8=10\angle53.13^\circ$, so $i=10\cos(\omega t+53.13^\circ)$.

**Example P-b** (HW8 1.28)
- **(b)** $12\sin(\omega t+\pi/4)=12\cos(\omega t-\pi/4)$, so the phasor is $12e^{-j\pi/4}$.
- **(d)** $-2\cos(\omega t+3\pi/4)=2\cos(\omega t-\pi/4)$, so the phasor is $2e^{-j\pi/4}$.
- **(e)** $4\sin(\omega t+\pi/3)+3\cos(\omega t-\pi/6)=4\cos(\omega t-\pi/6)+3\cos(\omega t-\pi/6)$, so the phasor is $7e^{-j\pi/6}$.

**Example P-c: iClicker** (Lec 1105, answer D)
- $\tilde V=j5=5e^{j\pi/2}$, so $v(t)=5\cos(\omega t+\pi/2)=-5\sin\omega t$.

**Example 1-4: RL circuit** (Lec 1105 s25–26)
- **Given:** $v_s=15\sin(4\times10^4t-30^\circ)$ V, R = 3 Ω, L = 0.1 mH.
- **Step 1, cosine reference:** $v_s=15\cos(4\times10^4t-120^\circ)$, so $\tilde V_s=15e^{-j120^\circ}$.
- **Step 2, impedance:** $j\omega L=j4$ Ω.
- **Step 3, current:** $\tilde I=\dfrac{15e^{-j120^\circ}}{3+j4}=\dfrac{15e^{-j120^\circ}}{5e^{j53.1^\circ}}=3e^{-j173.1^\circ}$ A.
- **Step 4, inductor voltage:** $\tilde V_L=j4\cdot3e^{-j173.1^\circ}=12e^{-j83.1^\circ}$.
- **Step 5, back to time:** $v_L(t)=$ **12 cos(4×10⁴t − 83.1°) V**.

### Traps
- Converting sin without the −90°.
- Forgetting the 180° quadrant fix for negative real parts.
- Mixing degrees and radians on the calculator.
- Writing $e^{-j\beta z}$ for a −z wave.

### Chapter 1 Memorize list
- Direction rule; $u_p=c/\sqrt{\varepsilon_r}$.
- Spectrum order; visible ≈ 400–700 nm.
- Quadrant correction; $j=e^{j\pi/2}$, $-1=e^{j\pi}$.
- sin → cos is −90°; $Z_L$, $Z_C$.

---

# 7-1 Time-Harmonic Fields (about 4 %, mostly MC)

Source: Lec 1110 (Ch7 contents slide, then "phasor Maxwell's equations"). There are no HW problems on this section.

### Core concepts
- If every field varies as cos ωt, you can replace each field with its phasor, e.g. $\mathbf E(x,y,z,t)=\mathrm{Re}\{\tilde{\mathbf E}(x,y,z)e^{j\omega t}\}$. Then **∂/∂t → jω** turns Maxwell's equations into equations in space only.
- **Phasor Maxwell's equations:**

$$\nabla\cdot\tilde{\mathbf E}=\tilde\rho_v/\varepsilon,\quad \nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H},\quad\nabla\cdot\tilde{\mathbf H}=0,\quad\nabla\times\tilde{\mathbf H}=\tilde{\mathbf J}+j\omega\varepsilon\tilde{\mathbf E}$$

- **Complex permittivity.** In a conducting medium $\tilde{\mathbf J}=\sigma\tilde{\mathbf E}$, so
  $$\nabla\times\tilde{\mathbf H}=(\sigma+j\omega\varepsilon)\tilde{\mathbf E}=j\omega\varepsilon_c\tilde{\mathbf E},\qquad \varepsilon_c=\varepsilon-j\frac{\sigma}{\omega}=\varepsilon'-j\varepsilon''.$$
- In a source-free region (ρ = 0, J = 0 except σE) the four equations become (7.6a–d): $\nabla\cdot\tilde{\mathbf E}=0$, $\nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$, $\nabla\cdot\tilde{\mathbf H}=0$, $\nabla\times\tilde{\mathbf H}=j\omega\varepsilon_c\tilde{\mathbf E}$.
- The ratio $\varepsilon''/\varepsilon'=\sigma/\omega\varepsilon$ (the **loss tangent**) classifies a medium:
  - ≪ 1: low-loss dielectric
  - ≫ 1: good conductor
- **Free-space intrinsic impedance:** $\eta_0=\sqrt{\mu_0/\varepsilon_0}\approx120\pi\approx377$ Ω.

| Equation | Tag |
|---|---|
| Time-domain Maxwell, $\mathbf J_c=\sigma\mathbf E$, $\mathbf J_d=\partial\mathbf D/\partial t$ | [ON SHEET] |
| Phasor Maxwell (∂/∂t → jω), $\varepsilon_c=\varepsilon-j\sigma/\omega$, $\eta_0\approx377$ Ω | **[MEMORIZE]** |

### Worked examples
**Example 7-1a: H from E** (G5, verified)
- **Given:** $\tilde{\mathbf E}=\hat xE_0e^{-jkz}$ in air.
- **Curl:** $\nabla\times\tilde{\mathbf E}=\hat y\,\partial_z\tilde E_x=-jkE_0e^{-jkz}\hat y$.
- **Solve for H:** $\tilde{\mathbf H}=\frac{\nabla\times\tilde{\mathbf E}}{-j\omega\mu_0}=\hat y\frac{k}{\omega\mu_0}E_0e^{-jkz}=\hat y\frac{E_0}{\eta_0}e^{-jkz}$.
- **Number:** for E₀ = 10 V/m, $|\tilde H|=$ **26.5 mA/m**.

**Example 7-1b: classify the medium** (G6, verified)
- **Given:** seawater, σ = 4 S/m, ε_r = 80.
- **At 1 MHz:** σ/ωε = **899**, a good conductor.
- **At 10 GHz:** **0.090**, a quasi-dielectric.

**Example 7-1c: phasor conversion**
- **Given:** $\mathbf E=\hat y5\cos(\omega t-\beta z+30^\circ)$.
- **Phasor:** $\tilde{\mathbf E}=\hat y5e^{j30^\circ}e^{-j\beta z}$. The $e^{-j\beta z}$ factor carries the propagation; the constant phase stays.

### Traps
- Writing $+j\omega\mu$ in Faraday's equation. The minus sign is kept.
- Forgetting that $\varepsilon_c$ has a **negative** imaginary part.
- Treating $\tilde{\mathbf E}$ as time-dependent. It isn't.

**Connection to Ch2.** The TL equations are the circuit version of these phasor equations: $L'\leftrightarrow\mu$, $C'\leftrightarrow\varepsilon$, $G'\leftrightarrow\sigma$. That's exactly why $L'C'=\mu\varepsilon$ and $G'/C'=\sigma/\varepsilon$ (2-3).

---

# Chapter 2: Transmission Lines (about 44 %, the biggest block)

*Not on the final:* **2-5, the lossless microstrip line.** Nothing listed depends on it; use the Table 2-1 lines instead.

## 2-1 General Considerations (unconfirmed title)

### Core concepts and intuition
- A TL is a two-conductor structure that guides a wave from a generator to a load.
- **When do TL effects matter?** When the line length l is a noticeable fraction of λ:
  - l/λ ≲ 0.01: ignore the line (a plain wire)
  - l/λ ≳ 0.01: the phase changes along the line, so use TL theory
- **iClicker** (Lec 1112 s1, answer C): at **l/λ = 0.5** the phase shift is a full 180°, so the effects are huge.
- **TEM lines:** E and H are both ⟂ to the propagation direction. Examples are coax, two-wire and parallel-plate. Waveguides are **not** TEM (Lec 1110).
- **Dispersion:** if $u_p$ depends on f, a pulse spreads out. A lossless TEM line is non-dispersive.

### Worked examples
1. **Lec 1112 s1:** a 1 m line at f such that λ = 2 m has l/λ = 0.5, so treat it as a TL.
2. A 60 Hz power line 1 km long: λ = 5000 km, so l/λ = 0.0002 and you can ignore the TL effects.
3. A PCB trace 5 cm long at 3 GHz with ε_r = 4: λ = c/(f·2) = 5 cm, so l/λ = 1 and it **must** be treated as a TL.

## 2-2 Lumped-Element Model (unconfirmed title)

![lumped](figures/fig_lumped.png)

- A short section Δz is modelled with four per-unit-length elements:
  - **R′** (Ω/m): conductor loss, both conductors
  - **L′** (H/m): magnetic energy, both conductors
  - **G′** (S/m): dielectric leakage
  - **C′** (F/m): electric energy
- **Table 2-1 [ON SHEET]** gives these for coax, two-wire and parallel-plate. It uses the surface resistance $R_s=\sqrt{\pi f\mu_c/\sigma_c}$ [ON SHEET].
- **TEM relations [ON SHEET]:** $L'C'=\mu\varepsilon$ and $G'/C'=\sigma/\varepsilon$. If you know one of the pair, you get the other.

**Example 2-2a: parallel plate** (HW9 2.4, `HW9 sol p1–2`)
- **Given:** f = 1 GHz, copper strips w = 1.2 cm, polystyrene h = 0.15 cm, ε_r = 2.6.
- **Surface resistance:** $R_s=\sqrt{\pi(10^9)(4\pi\times10^{-7})/5.8\times10^7}=8.25$ mΩ.
- **Line parameters:**
  - $R'=2R_s/w=$ **1.38 Ω/m**
  - $L'=\mu h/w=$ **157 nH/m**
  - $G'=0$
  - $C'=\varepsilon w/h=$ **184 pF/m**

**Example 2-2b: air line** (Example 2-1, Lec 1112 s2)
- **Given:** Z₀ = 50 Ω, β = 20 rad/m at 700 MHz, lossless.
- **Inductance:** $L'=\beta Z_0/\omega=$ **0.227 μH/m**.
- **Capacitance:** $C'=\beta/(\omega Z_0)=$ **90.9 pF/m**.
- ⚠ A real air line would have β = ω/c = 14.66 rad/m (Q8).

**Example 2-2c: coax** (Example 5-8 + Table 2-1)
- **Given:** a = 5 cm, b = 10 cm, air.
- **Inductance:** $L'=\frac{\mu}{2\pi}\ln2=0.139$ μH/m.
- **Capacitance:** $C'=\frac{2\pi\varepsilon}{\ln2}=80.3$ pF/m.
- **Check:** $L'C'=1.11\times10^{-17}=\mu_0\varepsilon_0$ ✓.

## 2-3 Transmission-Line Equations (unconfirmed title)

- KVL and KCL on the Δz section, in the phasor domain, give the **telegrapher's equations**:
$$-\frac{d\tilde V}{dz}=(R'+j\omega L')\tilde I,\qquad -\frac{d\tilde I}{dz}=(G'+j\omega C')\tilde V$$
- Combining them gives the **wave equation** $\frac{d^2\tilde V}{dz^2}-\gamma^2\tilde V=0$.
- **Propagation constant:** $\gamma=\alpha+j\beta=\sqrt{(R'+j\omega L')(G'+j\omega C')}$ [ON SHEET].
- **Solution [ON SHEET]:**
$$\tilde V(z)=V_0^+e^{-\gamma z}+V_0^-e^{\gamma z},\qquad\tilde I(z)=\frac{V_0^+}{Z_0}e^{-\gamma z}-\frac{V_0^-}{Z_0}e^{\gamma z}$$
  with $Z_0=\sqrt{\dfrac{R'+j\omega L'}{G'+j\omega C'}}$.
- **Time domain:**
$$v(z,t)=|V_0^+|e^{-\alpha z}\cos(\omega t-\beta z+\phi^+)+|V_0^-|e^{\alpha z}\cos(\omega t+\beta z+\phi^-)$$
  (Lec 1117 s2).
- **Note the minus sign in $\tilde I$** for the reflected wave. That one sign is why voltage and current standing waves are offset by λ/4.

## 2-4 Wave Propagation on a TL (unconfirmed title)

| Lossless (R′ = G′ = 0) | Tag |
|---|---|
| $\alpha=0$, $\beta=\omega\sqrt{L'C'}=\omega\sqrt{\mu\varepsilon}$ | [ON SHEET] |
| $Z_0=\sqrt{L'/C'}$ (real) | [ON SHEET] |
| $u_p=\omega/\beta=1/\sqrt{\mu\varepsilon}=c/\sqrt{\varepsilon_r}$ | [ON SHEET] |
| $\lambda=u_p/f=\lambda_0/\sqrt{\varepsilon_r}$ | [ON SHEET] |
| Coax $Z_0=\dfrac{60}{\sqrt{\varepsilon_r}}\ln\dfrac ba$ Ω | **[MEMORIZE]** (fastest route; it follows from Table 2-1) |
| Low-loss approximations: $\alpha\approx\dfrac{R'}{2Z_0}+\dfrac{G'Z_0}{2}$ | [MEMORIZE] (useful check, HW9 2.5) |

**Example 2-4a** (HW9 2.5, `HW9 sol p3–4`)
- **Given:** R′ = 1 Ω/m, L′ = 167 nH/m, G′ = 0, C′ = 172 pF/m at 1 GHz.
- **Propagation constant:** $\gamma=\sqrt{(1+j1049.3)(j1.0807)}=0.016+j33.67$.
- **Results:**
  - **α = 0.016 Np/m**, **β = 33.67 rad/m**
  - $u_p=$ **1.87 × 10⁸ m/s**
  - $Z_0\approx$ **31.2 Ω**
- **Low-loss check:** $\alpha\approx R'/2Z_0=0.016$ ✓.

**Example 2-4b** (Exercise 2-4, Lec 1112 s3)
- **Given:** a two-wire air line with R′ = 0.404 mΩ/m, L′ = 2 μH/m, G′ = 0, C′ = 5.56 pF/m at 5 kHz.
- **Results:**
  - α = **3.37 × 10⁻⁷ Np/m**
  - β = **1.05 × 10⁻⁴ rad/m**
  - $u_p$ = **3 × 10⁸ m/s**
  - $Z_0$ = **600 − j1.9 Ω**

**Example 2-4c: coax design** (HW10 2.18, solved in `verify/hw10_hw11.py`)
- **Given:** polyethylene ε_r = 2.25, Z₀ = 50 Ω, a = 1.2 mm.
- **Outer radius:** $b=a\exp\left(\frac{Z_0\sqrt{\varepsilon_r}}{60}\right)=1.2e^{1.25}=$ **4.19 mm**.
- **Phase velocity:** $u_p=c/1.5=$ **2 × 10⁸ m/s**.

**Example 2-4d** (Exercises 2-6 and 2-7, Lec 1117 s13–14)
- **Exercise 2-6:** λ = 20.7 cm at 1 GHz, so $\varepsilon_r=(c/\lambda f)^2=$ **2.1**.
- **Exercise 2-7:** ε_r = 4 and C′ = 10 pF/m.
  - $u_p=$ **1.5 × 10⁸ m/s**
  - $L'=1/(u_p^2C')=$ **4.45 μH/m**
  - $Z_0=\sqrt{L'/C'}=$ **667 Ω**

**iClicker** (Lec 1117 s1): $u_p=C/D$ for $\cos(Ct-Dz+E)$.

### Traps (2-1 to 2-4)
- Using $\sqrt{L'/C'}$ for a **lossy** line. Only do that if R′ ≪ ωL′ and G′ ≪ ωC′.
- Mixing up the Table 2-1 columns. On the equation sheet the two-wire column uses **D = centre-to-centre spacing and d = wire DIAMETER** (so D/d = spacing/(2a)); parallel-plate uses w and h. (HW7 5.37's own derivation uses the radius a instead.)
- Calculator: take the complex square root carefully. Halve the angle and root the magnitude.

---

## 2-6 The Lossless Line: Reflection and Standing Waves (unconfirmed title)

### Core concepts and intuition
- The load forces $\tilde V_L=Z_L\tilde I_L$ at z = 0. Unless $Z_L=Z_0$, part of the incident wave must reflect.
- **Γ** is the ratio of the reflected to the incident voltage *at the load*. **Derivation** (Lec 1117 s15):
  - At the load: $V_0^++V_0^-=\frac{Z_L}{Z_0}(V_0^+-V_0^-)$.
  - So $\Gamma=V_0^-/V_0^+=\dfrac{Z_L-Z_0}{Z_L+Z_0}=\dfrac{z_L-1}{z_L+1}$.
- $|\Gamma|\le1$ for passive loads. Special values:
  - matched: 0
  - short: −1
  - open: +1
  - pure reactance: |Γ| = 1
- **Standing wave.** The incident and reflected waves interfere. With $d=-z$:
$$|\tilde V(d)|=|V_0^+|\left[1+|\Gamma|^2+2|\Gamma|\cos(2\beta d-\theta_r)\right]^{1/2}$$
- So $|V|_{\max}=|V_0^+|(1+|\Gamma|)$ and $|V|_{\min}=|V_0^+|(1-|\Gamma|)$.
- **Standing-wave ratio** $S=\dfrac{1+|\Gamma|}{1-|\Gamma|}$, which runs from 1 to ∞. It is dimensionless and sometimes called VSWR.
- **Spacing:** adjacent maxima (or minima) are **λ/2** apart, and a max and the next min are **λ/4** apart.
- **Current maxima** sit at the voltage minima.

![standing](figures/fig_standing.png)

### Key equations
| Equation | Tag |
|---|---|
| $\Gamma=\dfrac{Z_L-Z_0}{Z_L+Z_0}$, $S=\dfrac{1+\lvert\Gamma\rvert}{1-\lvert\Gamma\rvert}$ | [ON SHEET] |
| $d_{\max}=\dfrac{\theta_r\lambda}{4\pi}+\dfrac{n\lambda}{2}$; $d_{\min}=d_{\max}\pm\lambda/4$ (use + if $d_{\max}<\lambda/4$) | [ON SHEET] |
| $\lvert\tilde V(d)\rvert$ expression above | **[MEMORIZE]** |
| Inverse: $\lvert\Gamma\rvert=\dfrac{S-1}{S+1}$; $z_L=\dfrac{1+\Gamma}{1-\Gamma}$; $\theta_r=\dfrac{4\pi d_{\min}}{\lambda}-\pi$ (first minimum) | **[MEMORIZE]** |
| θ_r must lie in [0, 2π) when using the $d_{\max}$ formula (add 360° if negative) | **[MEMORIZE]** |

### Recipe A: given $Z_L$, find Γ, S, $d_{\max}$, $d_{\min}$
1. Build $Z_L$. With elements: $j\omega L$ or $-j/\omega C$.
2. $\Gamma$ = (numerator)/(denominator). **Convert each to polar** (quadrant check), divide magnitudes, subtract angles.
3. $S$ from |Γ|.
4. θ_r in [0, 2π), then $d_{\max}=\theta_r\lambda/4\pi$, then $d_{\min}$.

### Recipe B: slotted line (given S, $d_{\min}$ and the spacing), find $Z_L$
1. λ = 2 × (spacing between successive minima).
2. $|\Gamma|=(S-1)/(S+1)$.
3. $\theta_r=4\pi d_{\min}/\lambda-\pi$. If you are given $d_{\max}$ instead, use $\theta_r=4\pi d_{\max}/\lambda$.
4. $Z_L=Z_0\dfrac{1+\Gamma}{1-\Gamma}$.

### Worked examples
**Example 2-6a: series RC load** (Example 2-3, Lec 1117 s16)
- **Given:** Z₀ = 100 Ω, a 50 Ω resistor in series with 10 pF, f = 100 MHz.
- **Load:** $Z_L=50-j159.2$ Ω.
- **Reflection coefficient:** $\Gamma=\dfrac{-50-j159.2}{150-j159.2}=$ **0.76∠−60.7°**.

**Example 2-6b** (Example 2-5 and the iClicker, Lec 1119)
- **Given:** Z₀ = 50, $Z_L=100+j50$, so $z_L=2+j1$.
- **Reflection coefficient:** $\Gamma=\frac{1+j1}{3+j1}=$ **0.45∠26.6°**.
- **Standing-wave ratio:** S = **2.6**.

**Example 2-6c: slotted line** (Example 2-6, Lec 1119 s14–15)
- **Given:** S = 3, minima spaced 30 cm, first minimum 12 cm, Z₀ = 50 Ω.
- **Wavelength:** λ = 0.6 m, so β = 10π/3.
- **Magnitude:** |Γ| = 0.5.
- **Phase:** $\theta_r=2\beta d_{\min}-\pi=-36^\circ$.
- **Load:** $Z_L=50\frac{1+0.405-j0.294}{1-0.405+j0.294}=$ **85 − j67 Ω**.

**Example 2-6d** (Exercise 2-12)
- **Given:** Γ = 0.5∠−60°, λ = 24 cm.
- **Phase:** θ_r = 300°.
- **Positions:** $d_{\max}=300^\circ\cdot24/720^\circ=$ **10 cm**, and $d_{\min}=10-6=$ **4 cm**.

**Example 2-6e** (Exercise 2-13)
- **Given:** Z₀ = 140, $Z_L=280+j182$, λ = 72 cm.
- **Results:**
  - Γ = **0.5∠29°**, S = **3**
  - $d_{\max}=$ **2.9 cm + nλ/2**
  - $d_{\min}=$ **20.9 cm + nλ/2**

**Example 2-6f: R–L load** (HW10 2.20, verified)
- **Given:** Z₀ = 300, R = 600 Ω in series with L = 0.02 mH at 5 MHz, air line (λ = 60 m).
- **Load:** $Z_L=600+j628.3$.
- **Reflection:** Γ = **0.634∠29.6°**, S = **4.47**.
- **Positions:** $d_{\max}=29.56/720\times60=$ **2.46 m**. The current maximum is at $d_{\min}=$ **17.46 m**.

**Example 2-6g: slotted line** (HW10 2.22, verified)
- **Given:** minima at 4 and 14 cm, so λ = 20 cm. S = 1.5, so |Γ| = 0.2.
- **Phase:** θ_r = 4π(4)/20 − π = −36°.
- **Load:** $Z_L=$ **67.0 − j16.4 Ω**.

**Example 2-6h: resistive load from S** (HW10 2.24, verified)
- **Given:** S = 3 and a resistive load, so Γ = ±0.5.
- **Loads:** $Z_L=$ **150 Ω** (Γ = +0.5, $Z_L=SZ_0$) or **16.7 Ω** (Γ = −0.5, $Z_L=Z_0/S$).

**Example 2-6i: reactive loads** (Exercises 2-8 and 2-9)
- **Exercise 2-8:** Z₀ = 50, $Z_L=30-j200$, so Γ = **0.93∠−27.5°**.
- **Exercise 2-9:** Z₀ = 150, $Z_L=-j30$, so Γ = **1∠−157.4°**. A pure reactance always gives |Γ| = 1.
- **Exercise 2-10:** Γ = 0.6 − j0.3, so $z_L=$ **2.2 − j2.4**.

### Traps
- Leaving θ_r negative in the $d_{\max}$ formula, which gives a negative distance. Add 360°.
- Using **λ₀ (free space)** instead of the λ *on the line* when ε_r ≠ 1.
- Successive minima are **λ/2** apart, not λ.
- Writing $\Gamma=(Z_0-Z_L)/(Z_0+Z_L)$. That is the current reflection coefficient, which has the opposite sign.

---

## 2-7 Wave Impedance / Input Impedance of the Lossless Line (unconfirmed title)

### Core concepts
- At distance d from the load, the ratio $Z(d)=\tilde V(d)/\tilde I(d)$ is the **wave impedance**.
- At the input (d = l), it is $Z_{\text{in}}$. The whole line plus load can then be replaced by $Z_{in}$, as seen from the generator (Lec 1119 s18–20):
$$Z_{\text{in}}=Z_0\frac{1+\Gamma e^{-j2\beta l}}{1-\Gamma e^{-j2\beta l}}=Z_0\frac{Z_L+jZ_0\tan\beta l}{Z_0+jZ_L\tan\beta l}\quad\text{[ON SHEET]}$$
- **Derivation in four steps** (Lec 1119 s19):
  1. Divide by $V_0^+e^{j\beta l}$.
  2. Substitute Γ.
  3. Expand with Euler.
  4. Divide by cos βl.
- **Generator side** (Lec 1119 s21): voltage division gives
$$\tilde V_i=\frac{\tilde V_gZ_{in}}{Z_g+Z_{in}},$$
  and matching this to $V_0^+(e^{j\beta l}+\Gamma e^{-j\beta l})$ gives
$$V_0^+=\frac{\tilde V_gZ_{in}}{Z_g+Z_{in}}\cdot\frac{1}{e^{j\beta l}+\Gamma e^{-j\beta l}}\quad\text{[ON SHEET]}$$
- **Everything is then known:**
  - $\tilde V(d)=V_0^+(e^{j\beta d}+\Gamma e^{-j\beta d})$
  - $\tilde I(d)=\frac{V_0^+}{Z_0}(e^{j\beta d}-\Gamma e^{-j\beta d})$

### Recipe C: the full chain (the exam's favourite multi-part)
1. Find λ from $u_p$: $\lambda=u_p/f$. Then $\beta l$ (reduce modulo π for tan, or 2π for the exponentials).
2. Γ from $Z_L$.
3. $Z_{in}$, from either form. The Γ form is easier on a calculator.
4. Convert $v_g(t)$ to a **cosine** phasor $\tilde V_g$.
5. $\tilde V_i$, $\tilde I_i=\tilde V_g/(Z_g+Z_{in})$, then $V_0^+$.
6. $v(d,t)=\mathrm{Re}\{\tilde V(d)e^{j\omega t}\}$: an incident term at $+\beta d$ and a reflected term at $-\beta d$, with the extra phase θ_r.

### Worked examples
**Example 2-7a: complete solution** (Example 2-7, Lec 1119 s22–24)
- **Given:** f = 1.05 GHz, $Z_g=10$ Ω, $v_g=10\sin(\omega t+30^\circ)$, $Z_L=100+j50$, Z₀ = 50, l = 67 cm, $u_p=0.7c$.
- **Line:** λ = 0.2 m, so βl = 6.7π, which reduces to **0.7π = 126°**.
- **Load:** Γ = 0.45∠26.6°.
- **Input impedance:** $Z_{in}=$ **21.9 + j17.4 Ω**.
- **Source phasor:** $v_g=10\cos(\omega t-60^\circ)$, so $\tilde V_g=10\angle-60^\circ$.
- **Incident amplitude:** $V_0^+=$ **10.2∠159°** V.
- **Time-domain voltage:** $v(d,t)=10.2\cos(\omega t+\beta d+159^\circ)+4.55\cos(\omega t-\beta d+185.6^\circ)$ V.
- **Time-domain current:** $i(d,t)=0.20\cos(\omega t+\beta d+159^\circ)+0.091\cos(\omega t-\beta d+185.6^\circ)$ A.

**Example 2-7b** (HW10 2.28, verified)
- **Given:** Z₀ = 100, $Z_L=60+j30$, l = 0.35λ.
- **Results:** Γ = **0.307∠132.5°**, S = **1.89**, $Z_{in}=$ **64.8 − j38.3 Ω**.

**Example 2-7c: generator problem** (HW10 2.31, verified)
- **Given:** f = 1 GHz air line, so λ = 30 cm and βl = 2π(5)/30 = **60°**. Also $Z_L=100-j100$, Z₀ = Z_g = 50, and $\tilde V_g=5$ V.
- **Load:** Γ = **0.62∠−29.7°**.
- **Input impedance:** $Z_{in}=$ **12.5 − j12.7 Ω**.
- **Input voltage and current:**
  - $\tilde V_i=\tilde V_gZ_{in}/(Z_g+Z_{in})=$ **1.40∠−33.9° V**
  - $\tilde I_i=\tilde V_g/(Z_g+Z_{in})=$ **78.4∠11.5° mA**
- **Incident amplitude:** $V_0^+=$ 2.5∠−60° V. That is the 5 V/2 that a matched $Z_g$ launches, delayed by βl.

**Example 2-7d: antennas in parallel** (HW10 2.33, verified)
- **Given:** each 75 Ω antenna sits on a 0.2λ, 50 Ω line.
- **One branch:** $Z_{in1}=$ **35.2 − j8.62 Ω**.
- **Parallel combination:** $Z'_L=$ **17.6 − j4.31 Ω**.
- **Through the 0.3λ feed:** $Z_{in}=$ **107.6 − j56.7 Ω**.

**Example 2-7e: equivalent circuit** (HW10 2.35, verified)
- **Given:** ε_r = 2.25 at 400 MHz, so λ = 0.5 m; l = 1.2 m = 2.4λ, which behaves like 0.4λ. $Z_L=75$ Ω, Z₀ = 50.
- **Input impedance:** $Z_{in}=$ **52.4 + j20.8 Ω**.
- **Equivalent circuit:** **R = 52.4 Ω in series with L = 20.8/(2π·4×10⁸) = 8.26 nH**.

### Traps
- Forgetting to reduce βl, or using degrees in tan while the calculator is set to radians.
- Using sin for $v_g$ without converting it to cosine (Example 2-7 needs the −90°).
- Using $Z_L$ instead of $Z_{in}$ in the voltage divider.

---

## 2-8 Special Cases of the Lossless Line (unconfirmed title)

| Case | Result | Tag |
|---|---|---|
| Short ($Z_L=0$) | $Z_{in}^{sc}=jZ_0\tan\beta l$: inductive if tan > 0 ($j\omega L_{eq}$), capacitive if tan < 0 | **[MEMORIZE]** |
| Open ($Z_L=\infty$) | $Z_{in}^{oc}=-jZ_0\cot\beta l$; it is the short-circuit curve shifted by λ/4 | **[MEMORIZE]** |
| Measure Z₀ and β | $Z_0=\sqrt{Z^{sc}Z^{oc}}$, $\tan\beta l=\sqrt{-Z^{sc}/Z^{oc}}$; βl has a 180° ambiguity, so add nπ from known bounds | **[MEMORIZE]** |
| Half-wave ($l=n\lambda/2$) | $Z_{in}=Z_L$; the line "disappears" | **[MEMORIZE]** |
| Quarter-wave ($l=\lambda/4+n\lambda/2$) | $Z_{in}=Z_0^2/Z_L$; matching transformer $Z_{01}=\sqrt{Z_{in}Z_L}$ | **[MEMORIZE]** |
| Matched ($Z_L=Z_0$) | $Z_{in}=Z_0$ for any l; Γ = 0, S = 1 | [MEMORIZE] |

(Source: Lec 1124 s1–9.)

**Example 2-8a: measuring Z₀ and β** (Example 2-9, Lec 1124 s4–5)
- **Given:** a 57 cm line with $Z^{sc}=j40.42$ and $Z^{oc}=-j121.24$, between 3λ and 3.25λ long.
- **Characteristic impedance:** $Z_0=\sqrt{(j40.42)(-j121.24)}=$ **70 Ω**.
- **Phase:** $\tan\beta l=\sqrt{1/3}$, so the base value is βl = π/6. The length bound gives βl = 6π + π/6 = 19.4 rad.
- **Phase constant:** β = 19.4/0.57 = **34 rad/m**.

**Example 2-8b: quarter-wave transformer** (Example 2-10)
- **Given:** a 50 Ω line matched to $Z_L=100$ Ω.
- **Solve:** $Z_{02}=\sqrt{50\cdot100}=$ **70.7 Ω**.

**Example G8: short-circuited stub as an inductor** (original, verified)
- **Given:** a 50 Ω air line at 1 GHz, and we want $Z_{in}=j100$ Ω.
- **Phase:** tan βl = 2, so βl = 63.4° and l = 0.176λ = **5.29 cm**.
- **Equivalent inductance:** $L_{eq}=100/\omega=$ **15.9 nH**.

**Example G10: open stub** (original, verified)
- **Given:** Z₀ = 50, l = 0.1λ, open circuit.
- **Solve:** $Z_{in}=-j50\cot36^\circ=$ **−j68.8 Ω**, which is capacitive.

**Example 2-8c: reactive input** (HW11 2.58, verified)
- **Given:** Z₀ = 100, l = 3λ/8, $Z_{in}=-j2.5$.
- **Phase:** tan βl = −1.
- **Invert the Z_in formula:** $Z_L=Z_0\dfrac{Z_{in}-jZ_0\tan\beta l}{Z_0-jZ_{in}\tan\beta l}=$ **j95.1 Ω**, which is inductive.

### Traps
- The 180° ambiguity in βl from tan (Example 2-9).
- The quarter-wave transformer only matches **real** $Z_L$. Use the transformer's Z₀, not the line's.
- An open line at l < λ/4 looks **capacitive**; a short at l < λ/4 looks **inductive**.

---

## 2-9 Power Flow on a Lossless TL

### Core concepts
- The incident and reflected waves carry power independently (Lec 1124 s10):
$$P_{av}^i=\frac{|V_0^+|^2}{2Z_0},\qquad P_{av}^r=-|\Gamma|^2P_{av}^i,\qquad P_{av}=P^i+P^r=\frac{|V_0^+|^2}{2Z_0}(1-|\Gamma|^2)\ \text{[ON SHEET]}$$
- The fraction **$|\Gamma|^2$ is reflected** and $1-|\Gamma|^2$ is delivered to the load (lossless line).
- Instantaneous power has a **2ω** oscillating part, on top of the average.
- Equivalent: $P_L=\frac{|\tilde V_L|^2}{2}\mathrm{Re}\{1/Z_L^*\}$, i.e. $\frac{|V_L|^2}{2R_L}$ for a resistive load.

**Example G9** (original, verified)
- **Given:** Z₀ = 50, $Z_L=100$, $|V_0^+|=10$ V.
- **Reflection:** Γ = 1/3.
- **Powers:** $P^i=1$ W, $P^r=0.111$ W, so $P_{av}=$ **0.889 W**.
- **Check:** $|V_L|=10(4/3)$, so $|V_L|^2/2R_L=0.889$ W ✓.

**Example 2-9a: matched vs. short**
- Matched: all of $P^i$ is delivered.
- Short or open, or a pure reactance: |Γ| = 1, so **zero average power** is delivered. All of it reflects.

**Example 2-9b** (continuing HW10 2.31)
- **Given:** $V_0^+=2.5$ V and |Γ| = 0.62.
- **Delivered:** $P_{av}=\frac{6.25}{100}(1-0.385)=$ **38.4 mW**.
- **Check:** this equals $\frac12\mathrm{Re}\{\tilde V_i\tilde I_i^*\}$ at the input.

---

## 2-10 The Smith Chart

### Core concepts (Lec 1124 s11–31)
- The chart is the **Γ-plane (unit disk)** with the curves of constant $r_L$ and $x_L$ drawn on it.
- Start from $z_L=\frac{1+\Gamma}{1-\Gamma}$. Separating real and imaginary parts gives two families of circles:

| Family | Centre | Radius | Notes |
|---|---|---|---|
| $r_L$ = const | $\left(\dfrac{r_L}{1+r_L},0\right)$ | $\dfrac1{1+r_L}$ | all tangent at Γ = +1; r = 0 is the rim; r = 1 passes through the centre |
| $x_L$ = const | $\left(1,\dfrac1{x_L}\right)$ | $\dfrac1{\lvert x_L\rvert}$ | upper half: inductive (x > 0); lower half: capacitive; the real axis is x = 0 |

These circle formulas are **[MEMORIZE]**, though really only for MC; the chart itself is provided.

- **Key points on the chart:**
  - **Centre O:** z = 1, matched
  - **Left end:** short, z = 0
  - **Right end:** open
  - **Rim:** pure reactance, |Γ| = 1
- **SWR circle:** every point on a lossless line lies on the circle of radius |Γ| about O. **Moving along the line only rotates the point.**
- **Rotation:** $\Gamma_d=\Gamma e^{-j2\beta d}$, so a move **toward the generator is clockwise** by 2βd. **One lap = λ/2.** Step along the **WTG** scale by d/λ.
- **Reading values:**
  - $P_{\max}$ is where the SWR circle crosses the positive real axis: $|V|_{\max}$, and $S=r$ there.
  - $P_{\min}$ (negative real axis) is $|V|_{\min}$, with $z=1/S$ there.
- **Admittance:** $y=1/z$ is a **180° rotation** (λ/4) on the same circle. Read the same grid as g and b.

### Procedure (Example 2-11 style)
1. Normalize: $z_L=Z_L/Z_0$. Plot it at the intersection of its r circle and x arc.
2. Draw the SWR circle through it.
   - |Γ| = OP/OR.
   - θ_r: extend OP to the angle scale.
   - S = r at $P_{\max}$.
3. Read the WTG position of $z_L$. Add l/λ, going **clockwise**.
4. Draw the radius at the new WTG reading and intersect it with the SWR circle. That gives $z_{in}$. Multiply by Z₀.
5. Distances from the load:
   - $d_{\max}$ = WTG distance from $z_L$ to $P_{\max}$
   - $d_{\min}=d_{\max}\pm0.25\lambda$
6. Admittance: go to the diametrically opposite point.

![smith](figures/fig_smith.png)

### Worked examples
**Example 2-10a** (Example 2-11, Lec 1124 s30)
- **Given:** Z₀ = 50, $Z_L=25+j50$, so $z_L=0.5+j1$. Line length 3.3λ, which reduces to 0.3λ.
- **At the load:** the WTG reading is 0.135λ, θ_r = 83°, |Γ| = 0.62, S = **4.26**.
- **Extrema:** $d_{\max}=0.25-0.135=$ **0.115λ**, and $d_{\min}=$ **0.365λ**.
- **Input:** rotate 0.3λ clockwise to $z_{in}=$ **0.28 − j0.40**, so $Z_{in}=14-j20$ Ω. The admittance is $y_{in}=$ **1.15 + j1.7**.

**Example 2-10b: iClicker** (Lec 1124 s26–27, answer A)
- **Given:** $z_L=1+j1$ (θ_r = 63.4°), moved λ/8 toward the generator.
- **Solve:** that is 90° clockwise, so $z_{in}=$ **2 − j1**.
- **The distractors:** (B) rotated the wrong way; (C) rotated λ/4, which gives y; (D) just conjugated.

**Example 2-10c: chart in reverse** (Example 2-12, Lec 1124 s31)
- **Given:** S = 3, $d_{\min}=5$ cm, minima spacing 20 cm, so λ = 40 cm and $d_{\min}=0.125\lambda$.
- **Solve:** start at $P_{\min}$ and move 0.125λ **toward the load** (counter-clockwise). That gives $z_L=0.6-j0.8$, so $Z_L=$ **30 − j40 Ω**.

**Example 2-10d** (HW11 2.53, verified)
- **Given:** Z₀ = 50, $Z_L=50+j25$.
- **Load:** Γ = **0.243∠76.0°**, S = **1.64**.
- **At 0.35λ:** $Z_{in}=$ **30.5 − j1.09 Ω**, and $Y_{in}=$ **0.0327 + j0.0012 S**.
- **Shortest length for a resistive $Z_{in}$:** **0.106λ**, the first $V_{\max}$, where $Z=SZ_0=82$ Ω.

**Example 2-10e: cascaded lines** (HW11 2.50, verified)
- **First line:** $z_L=1.5-j1$ on the 50 Ω line, 5λ/8 long. That behaves like λ/8, so $Z_B=$ **24 − j18 Ω**.
- **Renormalize** to the 100 Ω line: $z=0.24-j0.18$.
- **Second line:** 3λ/8, giving $Z_{in}=$ **65.8 − j124.7 Ω**.

**Example 2-10f** (HW11 2.61, verified)
- **Given:** maxima at 10 and 24 cm, so λ = 28 cm. S = 1.6, so |Γ| = 0.231.
- **Phase:** θ_r = 4π(10)/28 = 257.1°, i.e. −102.9°.
- **Load:** $Z_L=$ **41.0 − j19.5 Ω**.

**Example 2-10g: reading Γ** (HW11 2.49, verified)
- **Results:**
  - Γ = 0.5 → $z_L=3$
  - 0.5∠60° → 1 + j1.155
  - −1 → 0 (short)
  - 0.3∠−30° → 1.60 − j0.53
  - 0 → 1 (matched)
  - j → j1 (pure inductor)

### Traps
- Rotating **counter-clockwise** toward the generator. It is clockwise; the WTG scale increases clockwise.
- Forgetting to **renormalize** when Z₀ changes (cascades).
- Reading the WTL scale instead of the WTG scale.
- Reading S as |Γ|.
- Using a full lap = λ. It is **λ/2**.

### Connections
- The chart is just recipe A plus $Z_{in}$, done graphically. Always cross-check with the formulas.
- The exam may let you choose; the formulas are more precise.

### Chapter 2 Memorize list
1. $\lvert\Gamma\rvert=(S-1)/(S+1)$; $z_L=(1+\Gamma)/(1-\Gamma)$; $\theta_r=4\pi d_{\min}/\lambda-\pi$; minima λ/2 apart; current maxima are at the voltage minima.
2. $\lvert V(d)\rvert$ standing-wave formula; $V_{\max}=\lvert V_0^+\rvert(1+\lvert\Gamma\rvert)$.
3. $Z^{sc}=jZ_0\tan\beta l$, $Z^{oc}=-jZ_0\cot\beta l$, $Z_0=\sqrt{Z^{sc}Z^{oc}}$; λ/2 repeats; λ/4 inverts, $Z_0=\sqrt{Z_{in}Z_L}$.
4. Coax $Z_0=(60/\sqrt{\varepsilon_r})\ln(b/a)$; low-loss α ≈ R′/2Z₀.
5. Smith: clockwise = WTG, lap = λ/2, S = r at $P_{\max}$, y = 180° away, circle centres and radii.
6. $P^r/P^i=\lvert\Gamma\rvert^2$; a reactive load absorbs zero average power.

---

# How it all connects (one-page map)

- **Moving charge → B (5-2, 5-3) → force/torque on other currents (5-1).**
  - B → flux Φ, which comes either from $\int\mathbf B\cdot d\mathbf s$ or from $\oint\mathbf A\cdot d\boldsymbol\ell$ (5-4).
  - Φ gives inductance L = NΦ/I (5-7), and L gives energy ½LI² (5-8).
  - If Φ changes in time, there is an emf (Faraday, Ch6). That is the transformer (6-3); with motion added, it is 6-6.
- **Sinusoidal steady state:** replace d/dt with jω (phasors, Ch1). Applied to Maxwell, that gives the phasor Maxwell equations (7-1).
- **Circuit version of those equations:** the TL lumped model (2-2) gives the telegrapher's equations (2-3) and γ, Z₀ (2-4). L′C′ = με links back to 7-1, and L′ links back to 5-7 (the coax L′ is the same formula).
- **The load** fixes Γ (2-6), which gives the standing wave, S, and $d_{\max}$/$d_{\min}$.
- **Line length** rotates Γ, giving $Z_{in}$ (2-7), the special lines (2-8), power (2-9), and the graphical version of all of it, the Smith chart (2-10).
