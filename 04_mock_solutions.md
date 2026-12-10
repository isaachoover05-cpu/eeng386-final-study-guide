# Mock Final Solutions

Format copied from the midterm (`Midterm_solution.pdf`): Q1–Q5 multiple choice at 6 pts each; free response Q6 (5+5), Q7 (10), Q8 (15+5), Q9 (10+10+10), with a "Procedure" box for each free-response part. Because the professor said more than 100% of the points will be available (capped at 100%), each mock adds a 12-pt bonus Q10, so the total is 112.

Topic weights follow `01_exam_analysis.md` (Ch2 ≈ 44, Ch5 ≈ 32, Ch6 ≈ 10, Ch1 ≈ 10, 7-1 ≈ 4). Use the provided equation sheet only. Every answer was computed in Python (`verify/bank_*.py`) and cross-checked (`verify/bank_crosscheck.py`).


## Mock Final A — 112 pts

Points by chapter: Ch1: 10, Ch2: 48, Ch5: 32, Ch6: 16, Ch7: 6

### Q1 (6 pts) — 5-1 Magnetic forces & torques

FIND THE ERROR. A student computes the torque on a 20-turn, 0.2 m × 0.4 m loop with I = 0.5 A in $B=2.4$ T, where the loop PLANE makes 30° with B: “$|T|=NIAB\sin 30^\circ=0.96$ N·m.” What went wrong?

- **(A)** Should use tan 30°, giving 0.55 N·m
- **(B)** Nothing — 0.96 N·m is correct
- **(C)** N should not multiply the torque
- **(D)** θ must be the angle between $\hat n$ and B, which is 60°, so $|T|=1.66$ N·m

**Answer: (D)**

- (A) No tangent appears: $|\mathbf m\times\mathbf B|=mB\sin\theta$.
- (B) Angle was taken from the plane.
- (C) m = NIA includes N.
- (D) Correct: the normal is ⟂ to the plane, so plane-to-B = 30° means $\hat n$-to-B = 60°; $T=0.8\times2.4\times\sin60^\circ=1.66$.

**Solution.** $|T|=mB\sin\theta_{nB}=(20\cdot0.5\cdot0.08)(2.4)\sin60^\circ=1.66$ N·m.

*Source/model: HW6 5.4 · id `5-1-21`*

### Q2 (6 pts) — 5-5 Magnetic materials

Transformer cores use SOFT ferromagnetic material because:

- **(A)** they have large remanence
- **(B)** they are diamagnetic
- **(C)** they have μr ≈ 1
- **(D)** the narrow hysteresis loop means low energy loss per cycle

**Answer: (D)**

- (A) That's hard material (permanent magnets).
- (B) No.
- (C) Ferromagnets have μr ≫ 1.
- (D) Correct — loss per cycle ∝ loop area.

**Solution.** Soft = narrow loop = low hysteresis loss.

*Source/model: Lec 1029 s1 · id `5-5-15`*

### Q3 (6 pts) — 6-2 Stationary loop, time-varying B

$B(t)=B_0\sin\omega t$ threads a fixed loop. The magnitude of the induced emf is LARGEST when:

- **(A)** B crosses zero
- **(B)** B is at its positive peak
- **(C)** B is at its negative peak
- **(D)** the emf is constant in time

**Answer: (A)**

- (A) Correct: $|V|\propto|dB/dt|$, largest at the zero crossings (point R).
- (B) dB/dt = 0 at a peak.
- (C) dB/dt = 0 at a peak.
- (D) It varies as cos ωt.

**Solution.** $|V|\propto|\cos\omega t|$, max where $\sin\omega t=0$.

*Source/model: Lec 1103 s3 iClicker (answer C = R) · id `6-2-16`*

### Q4 (6 pts) — 2-10 Smith chart

$z_L=1+j1$ is moved λ/8 toward the generator. $z_{in}$ is:

- **(A)** $2-j1$
- **(B)** $0.4+j0.2$
- **(C)** $0.5-j0.5$
- **(D)** $1-j1$

**Answer: (A)**

- (A) Correct: 90° clockwise on the |Γ| = 0.447 circle.
- (B) Rotated 90° counter-clockwise (toward the load).
- (C) That's y_L (λ/4).
- (D) Just the conjugate.

**Solution.** $z_{in}=2-j1$.

*Source/model: Lec 1124 s26–27 iClicker (answer A) · id `2-10-30`*

### Q5 (6 pts) — 7-1 Time-harmonic fields

In phasor form, Faraday's law reads:

- **(A)** $\nabla\cdot\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$
- **(B)** $\nabla\times\tilde{\mathbf E}=j\omega\mu\tilde{\mathbf H}$
- **(C)** $\nabla\times\tilde{\mathbf H}=-j\omega\mu\tilde{\mathbf E}$
- **(D)** $\nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$

**Answer: (D)**

- (A) Divergence is scalar.
- (B) Lost the minus sign.
- (C) E and H swapped.
- (D) Correct: ∂/∂t → jω and B = μH.

**Solution.** $\nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$.

*Source/model: Lec 1110 · id `7-1-14`*

### Q6a (5 pts) — 1-4 Traveling waves

$y(x,t)=3.00\cos(6.00\times10^{9}t-30.0x-\pi/4)$ (x in m, t in s). Find f, λ, and the phase velocity $u_p$ (positive for +x travel, negative for −x).

**Answers:** f = $9.549\times10^{8}$ Hz; λ = $0.2094$ m; u_p = $2.000\times10^{8}$ m/s

**Solution.** $f=9.55\times10^{8}$ Hz, $\lambda=0.209$ m, $u_p=2.00\times10^{8}$ m/s (+x).

*Source/model: modeled on HW8 1.4 · id `1-4-03`*

### Q6b (5 pts) — 1-6 Complex numbers & phasors

Find the phasor (cosine reference) of $5\cos(\omega t+20^\circ)+5\sin(\omega t+20^\circ)$: magnitude and angle in degrees.

**Answers:** |V| = $7.071$; angle = $-25.0$ °

**Solution.** Phasor $=7.07\angle-25.00^\circ$.

*Source/model: modeled on HW8 1.28 · id `1-6-16`*

### Q7 (10 pts) — 6-2 Stationary loop, time-varying B

A long straight wire carries $I(t)=20.0\cos(2\pi\cdot1000\,t)$ A. A coplanar rectangular loop has its sides parallel to the wire at distances $0.100$ m and $0.300$ m, and its other side length is $b=0.200$ m. The loop has internal resistance $2.00$ Ω and an external resistor $8.00$ Ω. Find $\Phi/I$, the amplitude of $V_{emf}$, and the amplitude of the induced current.

**Answers:** Φ/I = $4.394\times10^{-8}$ Wb/A; |V| = $0.005522$ V; |I_ind| = $5.522\times10^{-4}$ A

**Solution.** $\Phi/I=\frac{\mu_0b}{2\pi}\ln\frac{y_2}{y_1}=4.39\times10^{-8}$ Wb/A; $|V|=(\Phi/I)I_0\omega=0.00552$ V; $|I_{ind}|=5.52\times10^{-4}$ A.

*Source/model: modeled on HW8 6.6 (HW8 sol p3) · id `6-2-04`*

### Q8a (15 pts) — 5-2 Biot–Savart law

A circular loop of radius $0.0500$ m in the x–y plane (centered at the origin) carries $I_1=4.00$ A CLOCKWISE viewed from +z. An infinite wire parallel to z passes through $(0,0.200)$ and carries $I_2=10.0$ A in $+\hat z$. Find $\mathbf H$ at $P=(0,0,0.0500)$.

**Answers:** H_x = $7.958$ A/m; H_z = $-14.14$ A/m

**Solution.** $H_x=\frac{10.0}{2\pi(0.200)}=7.96$, $H_z=-\frac{(4.00)(0.0500)^2}{2((0.0500)^2+(0.0500)^2)^{3/2}}=-14.1$ A/m; $|\mathbf H|=16.2$ A/m.

*Source/model: modeled on HW6 5.15 · id `5-2-06`*

### Q8b (5 pts) — 5-7 Inductance

A solenoid has $N=200$ turns, length $0.100$ m, radius $0.00500$ m, core $\mu_r=400$. Find L.

**Answers:** L = $0.01579$ H

**Solution.** $L=\frac{\mu N^2\pi r^2}{l}=0.0158$ H.

*Source/model: Lec 1029 s2 / G1 · id `5-7-03`*

### Q9a (10 pts) — 2-6 Γ, standing waves, S

A lossless $Z_0=100$ Ω line is terminated in $Z_L=25.0+j50.0$ Ω. Find |Γ|, θ_r (degrees, −180° to 180°), S, and the first $d_{\max}/\lambda$ and $d_{\min}/\lambda$ from the load.

**Answers:** |Γ| = $0.6695$; θ_r = $124.5$ °; S = $5.052$; d_max/λ = $0.1729$; d_min/λ = $0.4229$

**Solution.** $\Gamma=\frac{-75.0+j50.0}{125+j50.0}=0.670\angle 124.5^\circ$; S = 5.05; θ_r → 124.5° in [0, 360°): $d_{\max}=0.173\lambda$, $d_{\min}=0.423\lambda$.

*Source/model: Recipe A (Exercise 2-13 / G15) · id `2-6-04`*

### Q9b (10 pts) — 2-7 Input impedance

$v_g(t)=12.0\sin(\omega t-45^\circ)$ V with $Z_g=50.0$ Ω feeds a 0.700λ lossless line ($Z_0=50.0$ Ω) terminated in $Z_L=30.0+j20.0$ Ω. Find $Z_{in}$, $\tilde V_i$ (magnitude, angle) and $V_0^+$ (magnitude, angle), cosine reference.

**Answers:** Re Z_in = $90.71$ Ω; Im Z_in = $-27.60$ Ω; |V_i| = $7.935$ V; ∠V_i = $-140.8$ °; |V0+| = $6.000$ V; ∠V0+ = $-27.0$ °

**Solution.** $\tilde V_g=12.0\angle -135.0^\circ$; Γ = $0.343\angle 121.0^\circ$; $Z_{in}=90.7-j27.6$ Ω; $\tilde V_i=7.93\angle -140.8^\circ$ V; $\tilde I_i=0.0837\angle -123.9^\circ$ A; $V_0^+=6.00\angle -27.0^\circ$ V.

*Source/model: Example 2-7 (Lec 1119 s22–24) / HW10 2.31 · id `2-7-12`*

### Q9c (10 pts) — 2-10 Smith chart

Starting from $z_L=0.400+j0.200$, move 0.350λ toward the generator. Find the WTG reading at the load, the WTG reading after the move, and $z_{in}$.

**Answers:** WTG_L = $0.03690$ λ; WTG_in = $0.3869$ λ; Re z_in = $0.6001$; Im z_in = $-0.6634$

**Solution.** θ_r = 153.4°, WTG = 0.0369λ → 0.387λ; $z_{in}=0.600-j0.663$.

*Source/model: Example 2-11 (Lec 1124 s30) / iClicker s26 · id `2-10-12`*

### Q10 (bonus) (12 pts) — 2-9 Power flow

$|V_0^+|=20.0$ V on a lossless $Z_0=50.0$ Ω line terminated in $Z_L=25.0-j25.0$ Ω. Find $P^i_{av}$, $|P^r_{av}|$ and the power delivered to the load.

**Answers:** P_i = $4.000$ W; P_r = $0.8000$ W; P_L = $3.200$ W

**Solution.** |Γ| = 0.447; $P^i=4.00$ W, $P^r=0.800$ W, $P_L=3.20$ W (check: $\frac12\mathrm{Re}\{V_LI_L^*\}$ gives the same).

*Source/model: Lec 1124 s10 / G9 · id `2-9-03`*

**Per-topic self-scoring:** add up your points by chapter, using the line above, and compare with the weights. Any chapter below 60% goes to the top of tomorrow's plan in `08_study_plan.md`.


## Mock Final B — 112 pts

Points by chapter: Ch1: 10, Ch2: 48, Ch5: 32, Ch6: 16, Ch7: 6

### Q1 (6 pts) — 5-3 Ampère / magnetostatic Maxwell

The x–y plane carries surface current $\mathbf J_s=\hat xJ_s$. For $z>0$, $\mathbf H=$

- **(A)** $\hat x\,J_s/2$
- **(B)** $+\hat y\,J_s/2$
- **(C)** $-\hat y\,J_s/2$
- **(D)** $-\hat y\,J_s$

**Answer: (C)**

- (A) H is ⟂ to J_s.
- (B) Sign: that's z < 0.
- (C) Correct: $\mathbf H=\frac12\mathbf J_s\times\hat n$, $\hat n=\hat z$: $\frac{J_s}{2}\hat x\times\hat z=-\hat y\frac{J_s}{2}$.
- (D) Missing 1/2 — the field splits equally on both sides.

**Solution.** $\mathbf H=\mp\hat y J_s/2$ for $z\gtrless0$ (Example 5-6).

*Source/model: Example 5-6 · id `5-3-16`*

### Q2 (6 pts) — 5-4 Vector magnetic potential

Which of these is NOT a valid vector potential for the uniform field $\mathbf B=\hat zB_0$?

- **(A)** $\frac{B_0}{2}(-y\hat x+x\hat y)$
- **(B)** $-\hat xB_0y$
- **(C)** $\hat xB_0y$
- **(D)** $\hat yB_0x$

**Answer: (C)**

- (A) Valid: $B_z=\frac{B_0}{2}+\frac{B_0}{2}=B_0$.
- (B) Valid: $B_z=-\partial_y(-B_0y)=B_0$.
- (C) Correct choice (it is NOT valid): $B_z=-\partial_y(B_0y)=-B_0$, the wrong sign.
- (D) Valid: $B_z=\partial_x(B_0x)=B_0$.

**Solution.** $\hat xB_0y$ gives $-\hat zB_0$; the other three all give $+\hat zB_0$ (they differ by gradients).

*Source/model: Ulaby 5-4 / Lec 1022 · id `5-4-19`*

### Q3 (6 pts) — 6-6 Moving conductor in time-varying B (+ 6-7 displacement)

When both B changes in time AND the loop moves, the total emf is:

- **(A)** $V^{tr}$ only
- **(B)** $V^{tr}+V^m=-\int_S\partial_t\mathbf B\cdot d\mathbf s+\oint(\mathbf u\times\mathbf B)\cdot d\boldsymbol\ell$
- **(C)** $V^m$ only
- **(D)** $V^{tr}\times V^m$

**Answer: (B)**

- (A) Misses the motion.
- (B) Correct (= −dΦ/dt with the total derivative).
- (C) Misses the time variation.
- (D) No.

**Solution.** Sum of both terms.

*Source/model: sheet / Example 6-6a · id `6-6-15`*

### Q4 (6 pts) — 2-9 Power flow

A lossless line is terminated in a pure capacitor. The average power delivered to it is:

- **(A)** P^i/2
- **(B)** it depends on the line length
- **(C)** P^i
- **(D)** zero — |Γ| = 1, all incident power reflects

**Answer: (D)**

- (A) No.
- (B) Not for a lossless line.
- (C) Only if matched.
- (D) Correct.

**Solution.** 0 W.

*Source/model: Lec 1124 · id `2-9-16`*

### Q5 (6 pts) — 7-1 Time-harmonic fields

The complex permittivity of a conducting medium is:

- **(A)** $\varepsilon-j\sigma/\omega$
- **(B)** $\varepsilon+j\sigma/\omega$
- **(C)** $\varepsilon-j\omega\sigma$
- **(D)** $\sigma-j\omega\varepsilon$

**Answer: (A)**

- (A) Correct.
- (B) Sign — the imaginary part is negative.
- (C) Units wrong.
- (D) No.

**Solution.** $\varepsilon_c=\varepsilon-j\sigma/\omega$.

*Source/model: Lec 1110 · id `7-1-15`*

### Q6a (5 pts) — 1-6 Complex numbers & phasors

Evaluate $\frac{(25.0-j75.0)-50.0}{(25.0-j75.0)+50.0}$ in polar form.

**Answers:** magnitude = $0.7454$; angle = $-63.4$ °

**Solution.** $-25.0-j75.0/(75.0-j75.0)=0.745\angle-63.43^\circ$.

*Source/model: Lec 1119 s1 iClicker / G15 · id `1-6-10`*

### Q6b (5 pts) — 1-6 Complex numbers & phasors

$v_s(t)=20.0\sin(10000t+45^\circ)$ V drives a series R–L circuit with $R=50.0$ Ω and $L=0.00500$ H. Find the current phasor $\tilde I$ (magnitude, angle in degrees, cosine reference).

**Answers:** |I| = $0.2828$ A; ∠I = $-90.0$ °

**Solution.** $\tilde V_s=20.0\angle-45^\circ$, $Z=50.0+j50.0$ Ω, $\tilde I=0.283\angle-90.00^\circ$ A.

*Source/model: Example 1-4 (Lec 1105 s25–26) · id `1-6-19`*

### Q7 (10 pts) — 6-3 Ideal transformer

A source $V_g=20.0$ V (rms) with internal resistance $R_g=600$ Ω drives the primary of an ideal transformer with $N_1/N_2=5.00$; the secondary feeds $R_L=10.0$ Ω. Find $I_1$, $V_2$ and the power delivered to $R_L$.

**Answers:** I_1 = $0.02353$ A; V_2 = $1.176$ V; P_L = $0.1384$ W

**Solution.** $R_{in}=250$ Ω, $I_1=0.0235$ A, $V_1=5.88$ V, $V_2=1.18$ V, $P_L=0.138$ W.

*Source/model: modeled on Ulaby 6-3 problems · id `6-3-13`*

### Q8a (15 pts) — 5-2 Biot–Savart law

A long wire carries $I_1=50.0$ A. A coplanar rectangular loop with sides $b=1.00$ m (parallel to the wire) and $a=0.300$ m (perpendicular) has its near side $d=0.200$ m from the wire and carries $I_2=2.00$ A, with the near side's current parallel to $I_1$. Find the net force magnitude (N).

**Answers:** F = $6.000\times10^{-5}$ N

**Solution.** $F=\frac{\mu_0I_1I_2b}{2\pi}\left(\frac1d-\frac1{d+a}\right)=6.00\times10^{-5}$ N, toward the wire.

*Source/model: modeled on HW6 5.16 · id `5-2-13`*

### Q8b (5 pts) — 5-8 Magnetic energy

An air coax of length $10.0$ m has $a=0.200$ cm, $b=0.800$ cm and carries dc current $2.00$ A. Find the magnetic energy stored in the insulating region and the inductance.

**Answers:** W_m = $5.545\times10^{-6}$ J; L = $2.773\times10^{-6}$ H

**Solution.** $W_m=\frac{\mu_0I^2l}{4\pi}\ln\frac{b}{a}=5.55\times10^{-6}$ J; $L=2.77\times10^{-6}$ H.

*Source/model: HW7 5.39 · id `5-8-03`*

### Q9a (10 pts) — 2-3 TL equations

A line has R′ = 2.00 Ω/m, L′ = $4.00\times10^{-7}$ H/m, G′ = $1.00\times10^{-5}$ S/m, C′ = $4.00\times10^{-11}$ F/m at f = $1.00\times10^{7}$ Hz. Find α, β, and $Z_0$ (real and imaginary parts).

**Answers:** α = $0.01049$ Np/m; β = $0.2515$ rad/m; Re Z0 = $100.1$ Ω; Im Z0 = $-3.777$ Ω

**Solution.** $R'+j\omega L'=2.00+j25.1$, $G'+j\omega C'=1.00\times10^{-5}+j0.00251$; γ = 0.0105+j0.252, $Z_0=100-j3.78$ Ω.

*Source/model: modeled on HW9 2.5 / Exercise 2-4 · id `2-3-04`*

### Q9b (10 pts) — 2-6 Γ, standing waves, S

On a $Z_0=75.0$ Ω slotted line, S = 2.27, adjacent voltage minima are 20.0 cm apart, and the first minimum is 16.9 cm from the load. Find $Z_L$.

**Answers:** Re Z_L = $40.00$ Ω; Im Z_L = $30.00$ Ω

**Solution.** λ = 0.400 m, |Γ| = 0.388, θ_r = 124.8°; $Z_L=40.0+j30.0$ Ω.

*Source/model: Example 2-6 (Lec 1119 s14–15) / HW10 2.22 · id `2-6-13`*

### Q9c (10 pts) — 2-8 Special lossless lines

Find the SHORTEST open-circuited $Z_0=75.0$ Ω stub ($u_p=2.00\times10^{8}$ m/s) whose input impedance is $j(-100)$ Ω at $5.00\times10^{8}$ Hz. Give l/λ, l, and the equivalent element.

**Answers:** l/λ = $0.1024$; l = $0.04097$ m; C_eq = $3.183\times10^{-12}$ F

**Solution.** βl = 36.87° ⇒ l = 0.102λ = 0.0410 m; C_eq = $3.18\times10^{-12}$ F.

*Source/model: G8 / Lec 1124 · id `2-8-09`*

### Q10 (bonus) (12 pts) — 2-10 Smith chart

$Z_L=20.0-j40.0$ Ω on a 50.0 Ω line. Find the shortest line length (in λ) for which $Z_{in}$ is purely resistive, and that resistance; then the next such length and its resistance.

**Answers:** l1/λ = $0.1151$; R1 = $11.72$ Ω; l2/λ = $0.3651$; R2 = $213.3$ Ω

**Solution.** S = 4.27; $d_{\max}=0.365\lambda$ ($Z=SZ_0=213$ Ω), $d_{\min}=0.115\lambda$ ($Z=Z_0/S=11.7$ Ω).

*Source/model: HW11 2.53 · id `2-10-19`*

**Per-topic self-scoring:** add up your points by chapter, using the line above, and compare with the weights. Any chapter below 60% goes to the top of tomorrow's plan in `08_study_plan.md`.


## Mock Final C — 112 pts

Points by chapter: Ch1: 10, Ch2: 48, Ch5: 32, Ch6: 16, Ch7: 6

### Q1 (6 pts) — 5-2 Biot–Savart law

A circular arc of radius $a$ subtending angle α carries current I. The field magnitude at the arc's center is:

- **(A)** $\frac{I}{2a}$
- **(B)** $\frac{I}{4\pi a}$
- **(C)** $\frac{I\alpha}{4\pi a}$
- **(D)** $\frac{I\alpha}{2\pi a}$

**Answer: (C)**

- (A) That is the full loop (α = 2π).
- (B) Missing α.
- (C) Correct: every element is ⟂ to R with R = a: $H=\frac{I}{4\pi a^2}\cdot a\alpha$.
- (D) Off by 2.

**Solution.** $H=\frac{I}{4\pi}\int_0^\alpha\frac{a\,d\phi}{a^2}=\frac{I\alpha}{4\pi a}$; α = 2π gives $I/2a$ ✓.

*Source/model: Ulaby 5-2 / Lec 1020 · id `5-2-20`*

### Q2 (6 pts) — 5-7 Inductance

FIND THE ERROR: “Coax L′ = (μ/2π) ln(a/b)” for a < b. Problem:

- **(A)** ln(a/b) < 0 — should be ln(b/a)
- **(B)** missing a factor of 2
- **(C)** nothing
- **(D)** should be μ/π

**Answer: (A)**

- (A) Correct — inductance must be positive.
- (B) No.
- (C) Gives negative L.
- (D) That's two-wire.

**Solution.** $L'=\frac{\mu}{2\pi}\ln(b/a)$.

*Source/model: Example 5-8 · id `5-7-15`*

### Q3 (6 pts) — 6-1 Faraday's law

In Example 6-1 ($\Phi\propto\sin\omega t$, $d\mathbf s=\hat z$), at $t=0$ the induced current flows (viewed from +z):

- **(A)** zero, because Φ = 0 at t = 0
- **(B)** clockwise
- **(C)** it alternates within the instant
- **(D)** counter-clockwise

**Answer: (B)**

- (A) Φ = 0 but dΦ/dt is at its MAXIMUM.
- (B) Correct: $d\Phi/dt\propto\cos0>0$ (increasing along +ẑ), so the induced field is $-\hat z$ ⇒ clockwise.
- (C) No.
- (D) That would add to the increasing flux.

**Solution.** $V(0)=-188.5$ V: clockwise current (Example 6-1).

*Source/model: Example 6-1(c) · id `6-1-17`*

### Q4 (6 pts) — 2-6 Γ, standing waves, S

Current maxima on a mismatched line occur:

- **(A)** at the voltage minima
- **(B)** at the voltage maxima
- **(C)** only at the load
- **(D)** nowhere — |I| is constant

**Answer: (A)**

- (A) Correct — λ/4 offset (minus sign in Ĩ).
- (B) Opposite.
- (C) No.
- (D) Only when matched.

**Solution.** I_max at V_min (HW10 2.20: I_max at d_min).

*Source/model: Lec 1119 · id `2-6-31`*

### Q5 (6 pts) — 7-1 Time-harmonic fields

$\mathbf E=\hat y\,5\cos(\omega t-\beta z+30^\circ)$ has phasor:

- **(A)** $\hat y\,5e^{j30^\circ}e^{j\beta z}$
- **(B)** $\hat y\,5e^{-j30^\circ}e^{-j\beta z}$
- **(C)** $\hat y\,5e^{j30^\circ}e^{-j\beta z}$
- **(D)** $\hat y\,5e^{j30^\circ}\cos\beta z$

**Answer: (C)**

- (A) That's a −z wave.
- (B) Phase sign flipped.
- (C) Correct.
- (D) Phasors use exponentials.

**Solution.** $\tilde{\mathbf E}=\hat y5e^{j30^\circ}e^{-j\beta z}$.

*Source/model: Lec 1110 · id `7-1-18`*

### Q6a (5 pts) — 1-4 Traveling waves

$y=10.0e^{-0.200x}\cos(\omega t-\beta x)$ (x in m). Find the amplitude at $x=2.00$ m and the distance at which the amplitude falls to 10.0% of its value at x = 0.

**Answers:** amp = $6.703$; x = $11.51$ m

**Solution.** Amplitude $=6.70$; $x=-\ln(0.100)/0.200=11.5$ m.

*Source/model: sheet / Ulaby 1-4 · id `1-4-08`*

### Q6b (5 pts) — 1-6 Complex numbers & phasors

$z_1=-2.00+j1.00$, $z_2=1.00-j3.00$. Find $z_1z_2$ and $z_1/z_2$ in polar form.

**Answers:** |z1z2| = $7.071$; ∠z1z2 = $81.9$ °; |z1/z2| = $0.7071$; ∠z1/z2 = $-135.0$ °

**Solution.** $z_1z_2=7.07\angle81.87^\circ$, $z_1/z_2=0.707\angle-135.00^\circ$.

*Source/model: HW8 1.17 (HW8 sol p5–6) · id `1-6-07`*

### Q7 (10 pts) — 6-6 Moving conductor in time-varying B (+ 6-7 displacement)

A conducting bar slides on two parallel rails $l=1.00$ m apart in the x–y plane; its position is $x(t)=0.500+1.00t$ m (the circuit is closed at x = 0). $\mathbf B=\hat z\,0.500\cos(10.0t)$ T. With $d\mathbf s=\hat z$, find $V^{tr}$, $V^m$ and the total $V_{emf}=-d\Phi/dt$ at $t=0.100$ s.

**Answers:** V^tr = $2.524$ V; V^m = $-0.2702$ V; V_emf = $2.254$ V

**Solution.** At t: x = 0.600 m. $V^{tr}=B_0\omega\sin\omega t\,lx=2.52$ V, $V^m=-B_0\cos\omega t\,lu=-0.270$ V, total $2.25$ V.

*Source/model: Example 6-6a (modeled on Ulaby 6-6) · id `6-6-06`*

### Q8a (15 pts) — 5-3 Ampère / magnetostatic Maxwell

A coax has inner conductor radius $a=1.00$ mm, outer conductor from $b=3.00$ mm to $c=4.00$ mm. It carries $I=20.0$ A out on the inner conductor and back on the outer, both uniformly distributed. Find $H_\phi$ at $r=2.00$ mm.

**Answers:** H_φ = $1592$ A/m

**Solution.** Region — insulator: $I_{enc}=I$. $H_\phi=I_{enc}/(2\pi r)=1592$ A/m.

*Source/model: Exercise 5-10 / Lec 1022 s3 · id `5-3-23`*

### Q8b (5 pts) — 5-8 Magnetic energy

A long solid non-magnetic wire carries $50.0$ A uniformly over its cross-section. Find the magnetic energy stored INSIDE a $2.00$ m length of the wire, and the corresponding internal inductance.

**Answers:** W_m = $1.250\times10^{-4}$ J; L_int = $1.000\times10^{-7}$ H

**Solution.** $W=\int_0^a\frac{\mu_0}{2}\frac{I^2r^2}{4\pi^2a^4}2\pi rl\,dr=\frac{\mu_0I^2l}{16\pi}=1.25\times10^{-4}$ J; $L_{int}=2W/I^2=1.00\times10^{-7}$ H.

*Source/model: modeled on HW7 5.39 method · id `5-8-20`*

### Q9a (10 pts) — 2-4 Wave propagation on a TL

Design an air-or-dielectric coax: $Z_0=75.0$ Ω, $\varepsilon_r=2.10$, inner radius $a=0.500$ mm. Find b and $u_p$.

**Answers:** b = $0.003060$ m; u_p = $2.070\times10^{8}$ m/s

**Solution.** $b=5.00\times10^{-4}\,e^{1.81}=0.00306$ m; $u_p=2.07\times10^{8}$ m/s.

*Source/model: HW10 2.18 · id `2-4-06`*

### Q9b (10 pts) — 2-7 Input impedance

A 0.600 m lossless line ($Z_0=50.0$ Ω, $\varepsilon_r=4.00$) at $2.00\times10^{8}$ Hz is terminated in $Z_L=100+j50.0$ Ω. Find the series equivalent circuit of the input: R and the element value.

**Answers:** R = $19.21$ Ω; L = $2.802\times10^{-9}$ H

**Solution.** λ = 0.750 m, l/λ = 0.800; $Z_{in}=19.2+j3.52$ Ω ⇒ R = 19.2 Ω and series inductor $L=X/\omega$ = $2.80\times10^{-9}$ H.

*Source/model: HW10 2.35 · id `2-7-15`*

### Q9c (10 pts) — 2-8 Special lossless lines

A 1.00 m lossless line gives $Z^{sc}_{in}=j(86.6)$ Ω and $Z^{oc}_{in}=j(-28.9)$ Ω. Its length is between 2.00λ and 2.25λ. Find $Z_0$ and β.

**Answers:** Z0 = $50.00$ Ω; β = $13.61$ rad/m

**Solution.** $Z_0=50.0$ Ω; base βl = 1.05 rad, adding the right multiple of π gives βl = 13.6 rad, β = 13.6 rad/m.

*Source/model: Example 2-9 (Lec 1124 s4–5) · id `2-8-12`*

### Q10 (bonus) (12 pts) — 2-10 Smith chart

$Z_L=100$ Ω terminates a 0.100λ, 50.0 Ω line, which is connected to a 0.200λ, 75.0 Ω line. Find the impedance at the junction and at the input.

**Answers:** Re Z_B = $49.10$ Ω; Im Z_B = $-35.03$ Ω; Re Z_in = $51.42$ Ω; Im Z_in = $37.82$ Ω

**Solution.** $Z_B=49.1-j35.0$ Ω ($z=0.655-j0.467$ on the second line); $Z_{in}=51.4+j37.8$ Ω.

*Source/model: HW11 2.50 · id `2-10-27`*

**Per-topic self-scoring:** add up your points by chapter, using the line above, and compare with the weights. Any chapter below 60% goes to the top of tomorrow's plan in `08_study_plan.md`.
