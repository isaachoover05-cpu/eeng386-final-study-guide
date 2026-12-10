# Mock Finals

Format copied from the midterm (`Midterm_solution.pdf`): Q1–Q5 multiple choice at 6 pts each; free response Q6 (5+5), Q7 (10), Q8 (15+5), Q9 (10+10+10), with a "Procedure" box for each free-response part. Because the professor said more than 100% of the points will be available (capped at 100%), each mock adds a 12-pt bonus Q10, so the total is 112.

Topic weights follow `01_exam_analysis.md` (Ch2 ≈ 44, Ch5 ≈ 32, Ch6 ≈ 10, Ch1 ≈ 10, 7-1 ≈ 4). Use the provided equation sheet only. Every answer was computed in Python (`verify/bank_*.py`) and cross-checked (`verify/bank_crosscheck.py`).

Suggested timing: 110 minutes. Answer MC in about 2 minutes each and save at least 60 minutes for Q8–Q9.


## Mock Final A — 112 pts

Points by chapter: Ch1: 10, Ch2: 48, Ch5: 32, Ch6: 16, Ch7: 6

### Q1 (6 pts) — 5-1 Magnetic forces & torques

FIND THE ERROR. A student computes the torque on a 20-turn, 0.2 m × 0.4 m loop with I = 0.5 A in $B=2.4$ T, where the loop PLANE makes 30° with B: “$|T|=NIAB\sin 30^\circ=0.96$ N·m.” What went wrong?

- **(A)** Should use tan 30°, giving 0.55 N·m
- **(B)** Nothing — 0.96 N·m is correct
- **(C)** N should not multiply the torque
- **(D)** θ must be the angle between $\hat n$ and B, which is 60°, so $|T|=1.66$ N·m

### Q2 (6 pts) — 5-5 Magnetic materials

Transformer cores use SOFT ferromagnetic material because:

- **(A)** they have large remanence
- **(B)** they are diamagnetic
- **(C)** they have μr ≈ 1
- **(D)** the narrow hysteresis loop means low energy loss per cycle

### Q3 (6 pts) — 6-2 Stationary loop, time-varying B

$B(t)=B_0\sin\omega t$ threads a fixed loop. The magnitude of the induced emf is LARGEST when:

- **(A)** B crosses zero
- **(B)** B is at its positive peak
- **(C)** B is at its negative peak
- **(D)** the emf is constant in time

### Q4 (6 pts) — 2-10 Smith chart

$z_L=1+j1$ is moved λ/8 toward the generator. $z_{in}$ is:

- **(A)** $2-j1$
- **(B)** $0.4+j0.2$
- **(C)** $0.5-j0.5$
- **(D)** $1-j1$

### Q5 (6 pts) — 7-1 Time-harmonic fields

In phasor form, Faraday's law reads:

- **(A)** $\nabla\cdot\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$
- **(B)** $\nabla\times\tilde{\mathbf E}=j\omega\mu\tilde{\mathbf H}$
- **(C)** $\nabla\times\tilde{\mathbf H}=-j\omega\mu\tilde{\mathbf E}$
- **(D)** $\nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$

### Q6a (5 pts) — 1-4 Traveling waves

$y(x,t)=3.00\cos(6.00\times10^{9}t-30.0x-\pi/4)$ (x in m, t in s). Find f, λ, and the phase velocity $u_p$ (positive for +x travel, negative for −x).

Find: f (Hz), λ (m), u_p (m/s)

**Procedure:**

&nbsp;

&nbsp;

### Q6b (5 pts) — 1-6 Complex numbers & phasors

Find the phasor (cosine reference) of $5\cos(\omega t+20^\circ)+5\sin(\omega t+20^\circ)$: magnitude and angle in degrees.

Find: |V|, angle (°)

**Procedure:**

&nbsp;

&nbsp;

### Q7 (10 pts) — 6-2 Stationary loop, time-varying B

A long straight wire carries $I(t)=20.0\cos(2\pi\cdot1000\,t)$ A. A coplanar rectangular loop has its sides parallel to the wire at distances $0.100$ m and $0.300$ m, and its other side length is $b=0.200$ m. The loop has internal resistance $2.00$ Ω and an external resistor $8.00$ Ω. Find $\Phi/I$, the amplitude of $V_{emf}$, and the amplitude of the induced current.

Find: Φ/I (Wb/A), |V| (V), |I_ind| (A)

**Procedure:**

&nbsp;

&nbsp;

### Q8a (15 pts) — 5-2 Biot–Savart law

A circular loop of radius $0.0500$ m in the x–y plane (centered at the origin) carries $I_1=4.00$ A CLOCKWISE viewed from +z. An infinite wire parallel to z passes through $(0,0.200)$ and carries $I_2=10.0$ A in $+\hat z$. Find $\mathbf H$ at $P=(0,0,0.0500)$.

Find: H_x (A/m), H_z (A/m)

**Procedure:**

&nbsp;

&nbsp;

### Q8b (5 pts) — 5-7 Inductance

A solenoid has $N=200$ turns, length $0.100$ m, radius $0.00500$ m, core $\mu_r=400$. Find L.

Find: L (H)

**Procedure:**

&nbsp;

&nbsp;

### Q9a (10 pts) — 2-6 Γ, standing waves, S

A lossless $Z_0=100$ Ω line is terminated in $Z_L=25.0+j50.0$ Ω. Find |Γ|, θ_r (degrees, −180° to 180°), S, and the first $d_{\max}/\lambda$ and $d_{\min}/\lambda$ from the load.

Find: |Γ|, θ_r (°), S, d_max/λ, d_min/λ

**Procedure:**

&nbsp;

&nbsp;

### Q9b (10 pts) — 2-7 Input impedance

$v_g(t)=12.0\sin(\omega t-45^\circ)$ V with $Z_g=50.0$ Ω feeds a 0.700λ lossless line ($Z_0=50.0$ Ω) terminated in $Z_L=30.0+j20.0$ Ω. Find $Z_{in}$, $\tilde V_i$ (magnitude, angle) and $V_0^+$ (magnitude, angle), cosine reference.

Find: Re Z_in (Ω), Im Z_in (Ω), |V_i| (V), ∠V_i (°), |V0+| (V), ∠V0+ (°)

**Procedure:**

&nbsp;

&nbsp;

### Q9c (10 pts) — 2-10 Smith chart

Starting from $z_L=0.400+j0.200$, move 0.350λ toward the generator. Find the WTG reading at the load, the WTG reading after the move, and $z_{in}$.

Find: WTG_L (λ), WTG_in (λ), Re z_in, Im z_in

**Procedure:**

&nbsp;

&nbsp;

### Q10 (bonus) (12 pts) — 2-9 Power flow

$|V_0^+|=20.0$ V on a lossless $Z_0=50.0$ Ω line terminated in $Z_L=25.0-j25.0$ Ω. Find $P^i_{av}$, $|P^r_{av}|$ and the power delivered to the load.

Find: P_i (W), P_r (W), P_L (W)

**Procedure:**

&nbsp;

&nbsp;


## Mock Final B — 112 pts

Points by chapter: Ch1: 10, Ch2: 48, Ch5: 32, Ch6: 16, Ch7: 6

### Q1 (6 pts) — 5-3 Ampère / magnetostatic Maxwell

The x–y plane carries surface current $\mathbf J_s=\hat xJ_s$. For $z>0$, $\mathbf H=$

- **(A)** $\hat x\,J_s/2$
- **(B)** $+\hat y\,J_s/2$
- **(C)** $-\hat y\,J_s/2$
- **(D)** $-\hat y\,J_s$

### Q2 (6 pts) — 5-4 Vector magnetic potential

Which of these is NOT a valid vector potential for the uniform field $\mathbf B=\hat zB_0$?

- **(A)** $\frac{B_0}{2}(-y\hat x+x\hat y)$
- **(B)** $-\hat xB_0y$
- **(C)** $\hat xB_0y$
- **(D)** $\hat yB_0x$

### Q3 (6 pts) — 6-6 Moving conductor in time-varying B (+ 6-7 displacement)

When both B changes in time AND the loop moves, the total emf is:

- **(A)** $V^{tr}$ only
- **(B)** $V^{tr}+V^m=-\int_S\partial_t\mathbf B\cdot d\mathbf s+\oint(\mathbf u\times\mathbf B)\cdot d\boldsymbol\ell$
- **(C)** $V^m$ only
- **(D)** $V^{tr}\times V^m$

### Q4 (6 pts) — 2-9 Power flow

A lossless line is terminated in a pure capacitor. The average power delivered to it is:

- **(A)** P^i/2
- **(B)** it depends on the line length
- **(C)** P^i
- **(D)** zero — |Γ| = 1, all incident power reflects

### Q5 (6 pts) — 7-1 Time-harmonic fields

The complex permittivity of a conducting medium is:

- **(A)** $\varepsilon-j\sigma/\omega$
- **(B)** $\varepsilon+j\sigma/\omega$
- **(C)** $\varepsilon-j\omega\sigma$
- **(D)** $\sigma-j\omega\varepsilon$

### Q6a (5 pts) — 1-6 Complex numbers & phasors

Evaluate $\frac{(25.0-j75.0)-50.0}{(25.0-j75.0)+50.0}$ in polar form.

Find: magnitude, angle (°)

**Procedure:**

&nbsp;

&nbsp;

### Q6b (5 pts) — 1-6 Complex numbers & phasors

$v_s(t)=20.0\sin(10000t+45^\circ)$ V drives a series R–L circuit with $R=50.0$ Ω and $L=0.00500$ H. Find the current phasor $\tilde I$ (magnitude, angle in degrees, cosine reference).

Find: |I| (A), ∠I (°)

**Procedure:**

&nbsp;

&nbsp;

### Q7 (10 pts) — 6-3 Ideal transformer

A source $V_g=20.0$ V (rms) with internal resistance $R_g=600$ Ω drives the primary of an ideal transformer with $N_1/N_2=5.00$; the secondary feeds $R_L=10.0$ Ω. Find $I_1$, $V_2$ and the power delivered to $R_L$.

Find: I_1 (A), V_2 (V), P_L (W)

**Procedure:**

&nbsp;

&nbsp;

### Q8a (15 pts) — 5-2 Biot–Savart law

A long wire carries $I_1=50.0$ A. A coplanar rectangular loop with sides $b=1.00$ m (parallel to the wire) and $a=0.300$ m (perpendicular) has its near side $d=0.200$ m from the wire and carries $I_2=2.00$ A, with the near side's current parallel to $I_1$. Find the net force magnitude (N).

Find: F (N)

**Procedure:**

&nbsp;

&nbsp;

### Q8b (5 pts) — 5-8 Magnetic energy

An air coax of length $10.0$ m has $a=0.200$ cm, $b=0.800$ cm and carries dc current $2.00$ A. Find the magnetic energy stored in the insulating region and the inductance.

Find: W_m (J), L (H)

**Procedure:**

&nbsp;

&nbsp;

### Q9a (10 pts) — 2-3 TL equations

A line has R′ = 2.00 Ω/m, L′ = $4.00\times10^{-7}$ H/m, G′ = $1.00\times10^{-5}$ S/m, C′ = $4.00\times10^{-11}$ F/m at f = $1.00\times10^{7}$ Hz. Find α, β, and $Z_0$ (real and imaginary parts).

Find: α (Np/m), β (rad/m), Re Z0 (Ω), Im Z0 (Ω)

**Procedure:**

&nbsp;

&nbsp;

### Q9b (10 pts) — 2-6 Γ, standing waves, S

On a $Z_0=75.0$ Ω slotted line, S = 2.27, adjacent voltage minima are 20.0 cm apart, and the first minimum is 16.9 cm from the load. Find $Z_L$.

Find: Re Z_L (Ω), Im Z_L (Ω)

**Procedure:**

&nbsp;

&nbsp;

### Q9c (10 pts) — 2-8 Special lossless lines

Find the SHORTEST open-circuited $Z_0=75.0$ Ω stub ($u_p=2.00\times10^{8}$ m/s) whose input impedance is $j(-100)$ Ω at $5.00\times10^{8}$ Hz. Give l/λ, l, and the equivalent element.

Find: l/λ, l (m), C_eq (F)

**Procedure:**

&nbsp;

&nbsp;

### Q10 (bonus) (12 pts) — 2-10 Smith chart

$Z_L=20.0-j40.0$ Ω on a 50.0 Ω line. Find the shortest line length (in λ) for which $Z_{in}$ is purely resistive, and that resistance; then the next such length and its resistance.

Find: l1/λ, R1 (Ω), l2/λ, R2 (Ω)

**Procedure:**

&nbsp;

&nbsp;


## Mock Final C — 112 pts

Points by chapter: Ch1: 10, Ch2: 48, Ch5: 32, Ch6: 16, Ch7: 6

### Q1 (6 pts) — 5-2 Biot–Savart law

A circular arc of radius $a$ subtending angle α carries current I. The field magnitude at the arc's center is:

- **(A)** $\frac{I}{2a}$
- **(B)** $\frac{I}{4\pi a}$
- **(C)** $\frac{I\alpha}{4\pi a}$
- **(D)** $\frac{I\alpha}{2\pi a}$

### Q2 (6 pts) — 5-7 Inductance

FIND THE ERROR: “Coax L′ = (μ/2π) ln(a/b)” for a < b. Problem:

- **(A)** ln(a/b) < 0 — should be ln(b/a)
- **(B)** missing a factor of 2
- **(C)** nothing
- **(D)** should be μ/π

### Q3 (6 pts) — 6-1 Faraday's law

In Example 6-1 ($\Phi\propto\sin\omega t$, $d\mathbf s=\hat z$), at $t=0$ the induced current flows (viewed from +z):

- **(A)** zero, because Φ = 0 at t = 0
- **(B)** clockwise
- **(C)** it alternates within the instant
- **(D)** counter-clockwise

### Q4 (6 pts) — 2-6 Γ, standing waves, S

Current maxima on a mismatched line occur:

- **(A)** at the voltage minima
- **(B)** at the voltage maxima
- **(C)** only at the load
- **(D)** nowhere — |I| is constant

### Q5 (6 pts) — 7-1 Time-harmonic fields

$\mathbf E=\hat y\,5\cos(\omega t-\beta z+30^\circ)$ has phasor:

- **(A)** $\hat y\,5e^{j30^\circ}e^{j\beta z}$
- **(B)** $\hat y\,5e^{-j30^\circ}e^{-j\beta z}$
- **(C)** $\hat y\,5e^{j30^\circ}e^{-j\beta z}$
- **(D)** $\hat y\,5e^{j30^\circ}\cos\beta z$

### Q6a (5 pts) — 1-4 Traveling waves

$y=10.0e^{-0.200x}\cos(\omega t-\beta x)$ (x in m). Find the amplitude at $x=2.00$ m and the distance at which the amplitude falls to 10.0% of its value at x = 0.

Find: amp, x (m)

**Procedure:**

&nbsp;

&nbsp;

### Q6b (5 pts) — 1-6 Complex numbers & phasors

$z_1=-2.00+j1.00$, $z_2=1.00-j3.00$. Find $z_1z_2$ and $z_1/z_2$ in polar form.

Find: |z1z2|, ∠z1z2 (°), |z1/z2|, ∠z1/z2 (°)

**Procedure:**

&nbsp;

&nbsp;

### Q7 (10 pts) — 6-6 Moving conductor in time-varying B (+ 6-7 displacement)

A conducting bar slides on two parallel rails $l=1.00$ m apart in the x–y plane; its position is $x(t)=0.500+1.00t$ m (the circuit is closed at x = 0). $\mathbf B=\hat z\,0.500\cos(10.0t)$ T. With $d\mathbf s=\hat z$, find $V^{tr}$, $V^m$ and the total $V_{emf}=-d\Phi/dt$ at $t=0.100$ s.

Find: V^tr (V), V^m (V), V_emf (V)

**Procedure:**

&nbsp;

&nbsp;

### Q8a (15 pts) — 5-3 Ampère / magnetostatic Maxwell

A coax has inner conductor radius $a=1.00$ mm, outer conductor from $b=3.00$ mm to $c=4.00$ mm. It carries $I=20.0$ A out on the inner conductor and back on the outer, both uniformly distributed. Find $H_\phi$ at $r=2.00$ mm.

Find: H_φ (A/m)

**Procedure:**

&nbsp;

&nbsp;

### Q8b (5 pts) — 5-8 Magnetic energy

A long solid non-magnetic wire carries $50.0$ A uniformly over its cross-section. Find the magnetic energy stored INSIDE a $2.00$ m length of the wire, and the corresponding internal inductance.

Find: W_m (J), L_int (H)

**Procedure:**

&nbsp;

&nbsp;

### Q9a (10 pts) — 2-4 Wave propagation on a TL

Design an air-or-dielectric coax: $Z_0=75.0$ Ω, $\varepsilon_r=2.10$, inner radius $a=0.500$ mm. Find b and $u_p$.

Find: b (m), u_p (m/s)

**Procedure:**

&nbsp;

&nbsp;

### Q9b (10 pts) — 2-7 Input impedance

A 0.600 m lossless line ($Z_0=50.0$ Ω, $\varepsilon_r=4.00$) at $2.00\times10^{8}$ Hz is terminated in $Z_L=100+j50.0$ Ω. Find the series equivalent circuit of the input: R and the element value.

Find: R (Ω), L (H)

**Procedure:**

&nbsp;

&nbsp;

### Q9c (10 pts) — 2-8 Special lossless lines

A 1.00 m lossless line gives $Z^{sc}_{in}=j(86.6)$ Ω and $Z^{oc}_{in}=j(-28.9)$ Ω. Its length is between 2.00λ and 2.25λ. Find $Z_0$ and β.

Find: Z0 (Ω), β (rad/m)

**Procedure:**

&nbsp;

&nbsp;

### Q10 (bonus) (12 pts) — 2-10 Smith chart

$Z_L=100$ Ω terminates a 0.100λ, 50.0 Ω line, which is connected to a 0.200λ, 75.0 Ω line. Find the impedance at the junction and at the input.

Find: Re Z_B (Ω), Im Z_B (Ω), Re Z_in (Ω), Im Z_in (Ω)

**Procedure:**

&nbsp;

&nbsp;
