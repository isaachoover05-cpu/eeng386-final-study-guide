# 05 — Cheat summary (read the night before and the morning of)

This summarizes `02_study_guide.md`. Everything here comes from your course files: `Final_equation_sheet.pdf`, lectures 1013–1124, HW6–HW11, the midterm and the textbook examples. Items marked **[S]** are on the equation sheet. Items marked **[M]** are not, so memorize them. Point weights come from `01_exam_analysis.md`.

**Exam plan (110 min, more than 100 pts available, capped at 100):**
- Do the MC first, about 6 min for 30 pts.
- Then do Ch2, about 44 pts. This is where the points are.
- Then Ch5, about 32 pts.
- Then the Ch6, Ch1 and 7-1 shorts (about 24 pts together).
- You can skip 10–15 pts and still score 100.
- Always write the equation, then the substitution with units, then the number. Procedure earns credit.

---

## Ch5 Magnetostatics (≈ 32 pts)

**5-1 Force and torque**
- **Force on a current, [S]:** $\mathbf F=I\oint d\mathbf l\times\mathbf B$.
  - A closed loop in uniform B feels **zero net force**.
  - A curved wire feels the same force as the straight chord between its ends. Midterm iClicker: the semicircle.
- **Torque, [S]:** $\mathbf m=\hat n NIA$ and $\mathbf T=\mathbf m\times\mathbf B$, so $|T|=NIAB\sin\theta$.
  - θ is measured between **n̂ and B**, not between B and the loop plane. This is the classic error.
  - n̂ comes from the right-hand rule on I. The loop turns so that m lines up with B.
- **Charge in a field, [S]:** $\mathbf F=q\mathbf u\times\mathbf B$. It does no work.

**5-2 Biot–Savart.** $d\mathbf H=\frac{I}{4\pi}\frac{d\mathbf l\times\hat R}{R^2}$ **[S]**.
- Finite segment **[M]**: $H=\frac{I}{4\pi r}(\cos\theta_1-\cos\theta_2)$.
- Semi-infinite wire with the point at the end-normal: $\frac{I}{4\pi r}$.
- Arc of angle α at the centre: $\frac{I\alpha}{4\pi a}$. A full loop gives $I/2a$.
- Collinear segments give zero.
- Ring axis **[S]**: $\mathbf H=\hat z\frac{Ia^2}{2(a^2+z^2)^{3/2}}$.
- Parallel wires **[M]**: $F'=\frac{\mu_0I_1I_2}{2\pi d}$. Same direction attracts.
- **Method:** add the pieces as **vectors**. Get each piece's direction with the right-hand rule first.

**5-3 Ampère.** $\oint\mathbf H\cdot d\mathbf l=I_{enc}$ **[S]**.
- Wire of radius a:
  - inside, $H=\frac{Ir}{2\pi a^2}$
  - outside, $H=\frac{I}{2\pi r}$ **[M]**
- Non-uniform J(r): $I_{enc}=\int_0^r J\,2\pi r'\,dr'$. Integrate; don't multiply by the area.
- Coax: H = 0 outside.
- Toroid **[M]**: $NI/2\pi r$.
- Ideal solenoid: $B=\mu nI$.
- $\nabla\cdot\mathbf B=0$: there are no magnetic monopoles.

**5-4 Vector potential.**
- $\mathbf B=\nabla\times\mathbf A$ and $\Phi=\oint\mathbf A\cdot d\mathbf l=\int\mathbf B\cdot d\mathbf s$ **[S]**.
- Adding $\nabla f$ to A changes nothing (gauge). This was an iClicker.

**5-5 Materials (MC) [M].**
- $\mathbf B=\mu_0(\mathbf H+\mathbf M)$, $\mathbf M=\chi_m\mathbf H$, $\mu_r=1+\chi_m$.
- Diamagnetic: χ < 0 and tiny. Examples: Cu, Ag, Au, Bi, Pb.
- Paramagnetic: χ > 0 and tiny. Examples: Al, Pt, W, Mg.
- Ferromagnetic: Fe, Ni, Co, with hysteresis.
  - Hard (wide loop) suits permanent magnets.
  - Soft (narrow loop) suits transformer cores.

**5-7 and 5-8 Inductance and energy.**
- $L=\frac{N\Phi}{I}=\frac{2W_m}{I^2}$.
- $w_m=\frac12\mu H^2$ **[S]**.
- Solenoid: $\mu N^2S/l$.
- Coax: $L'=\frac{\mu}{2\pi}\ln\frac ba$. This is the same as Table 2-1 on the sheet.
- Mutual: $L_{12}=N_2\Phi_{12}/I_1$.
- Energy recipe: Ampère gives H(r), then $W_m=\int\frac12\mu H^2\,2\pi r\,l\,dr$, then $L=2W_m/I^2$ (HW7 5.39).

## Ch6 Time-varying (≈ 10 pts)

- **Faraday [S]:** $V_{emf}=-N\frac{d\Phi}{dt}$, which is $V^{tr}+V^{m}$.
  - Transformer part: $-N\int\frac{\partial\mathbf B}{\partial t}\cdot d\mathbf s$.
  - Motional part: $\oint(\mathbf u\times\mathbf B)\cdot d\mathbf l$.
- **Lenz:** the induced current makes its own B **opposing the change** in flux. Choose d**s** with the right-hand rule on the reference current direction.
- **Example 6-1:** $\mathbf B=B_0(2\hat y+3\hat z)\sin\omega t$.
  - Only $\hat z$ links a loop in the x–y plane, giving $V=-N\,3\pi a^2B_0\omega\cos\omega t=-188.5\cos10^3t$ V.
  - The current is clockwise at t = 0.
- **iClicker:** |emf| is largest where **B crosses zero**, where the slope is steepest, not where B peaks.
- **Ideal transformer [M]:** $V_1/V_2=N_1/N_2$, $I_1/I_2=N_2/N_1$, $R_{in}=(N_1/N_2)^2R_L$.
- **Sliding bar:** |V| = uBl. The + end lies along u × B.
- **Displacement current (6-7 box in the guide, in case "6-6" means it):** $\mathbf J_d=\partial\mathbf D/\partial t$.

## Ch1 Waves and phasors (≈ 10 pts), 7-1 (≈ 4 pts)

- **Reading $y=A\cos(\omega t-\beta x+\phi_0)$:**
  - Opposite signs on ωt and βx mean +x travel.
  - $u_p=\omega/\beta=f\lambda$, and $\beta=2\pi/\lambda$.
  - A loss factor $e^{-\alpha x}$ multiplies the wave. **[M]**
- **Complex numbers:**
  - $\theta=\tan^{-1}(y/x)$, plus **180° when x < 0**.
  - Add in rectangular form; multiply and divide in polar form.
  - $\sqrt z$ halves the angle.
- **Phasors use the COSINE reference.** $\sin(\omega t+\phi)=\cos(\omega t+\phi-90°)$.
  - Under phasors $d/dt\to j\omega$, and $\int dt\to 1/j\omega$.
  - $\tilde V=j5$ becomes $5\cos(\omega t+90°)=-5\sin\omega t$.
- **Spectrum order [M]:** radio < microwave < IR < visible (400–700 nm) < UV < X-ray < γ.
- **7-1:** $\nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$ and $\nabla\times\tilde{\mathbf H}=\tilde{\mathbf J}+j\omega\varepsilon\tilde{\mathbf E}$.
  - $\varepsilon_c=\varepsilon-j\sigma/\omega$.
  - A good conductor has $\sigma/\omega\varepsilon\gg1$; a low-loss dielectric has $\ll1$.

## Ch2 Transmission lines (≈ 44 pts)

**2-1 to 2-4**
- Use TL theory when $l/\lambda>0.01$ **[M]**.
- **[S]**: $\gamma=\sqrt{(R'+j\omega L')(G'+j\omega C')}=\alpha+j\beta$ and $Z_0=\frac{R'+j\omega L'}{\gamma}$.
- **Lossless line:** $\beta=\omega\sqrt{L'C'}$, $u_p=c/\sqrt{\varepsilon_r}$, $Z_0=\sqrt{L'/C'}$.
- Coax **[M]**: $Z_0=\frac{60}{\sqrt{\varepsilon_r}}\ln\frac ba$.
- **Table 2-1 [S]:** two-wire **d = diameter**, D = spacing. μ, ε and σ are the **insulator's** values.

**2-6 Reflection and standing waves (≈ 12 pts)**
- $\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}$ and $S=\frac{1+|\Gamma|}{1-|\Gamma|}$ **[S]**.
- $d_{max}=\frac{\theta_r\lambda}{4\pi}+\frac{n\lambda}{2}$, taking $\theta_r$ in [0, 2π).
- $d_{min}=d_{max}\pm\lambda/4$.
- Current maxima sit at the voltage minima.
- **Slotted line (reverse) [M]:**
  - $|\Gamma|=\frac{S-1}{S+1}$
  - $\theta_r=\frac{4\pi d_{min}}{\lambda}-\pi$
  - $Z_L=Z_0\frac{1+\Gamma}{1-\Gamma}$
  - Adjacent minima are λ/2 apart.
- **Special loads:**
  - matched: Γ = 0
  - short: Γ = −1
  - open: Γ = +1
  - purely reactive: |Γ| = 1 and S = ∞

**2-7 and 2-8 Input impedance (≈ 12 pts)**
- **[S]:** $Z_{in}=Z_0\frac{Z_L+jZ_0\tan\beta l}{Z_0+jZ_L\tan\beta l}$.
- Reduce $l/\lambda$ mod 0.5 first.
- **[M]** special lines:
  - short: $jZ_0\tan\beta l$
  - open: $-jZ_0\cot\beta l$
  - λ/2: $Z_L$
  - λ/4: $Z_0^2/Z_L$
  - $Z_0=\sqrt{Z_{sc}Z_{oc}}$
- **λ/4 matching:** $Z_{02}=\sqrt{Z_0R_L}$. It works for a **real** load only.
- **Full chain [S]:**
  1. Find $Z_{in}$.
  2. $\tilde V_i=\tilde V_gZ_{in}/(Z_g+Z_{in})$.
  3. $V_0^+=\tilde V_i/(e^{j\beta l}+\Gamma e^{-j\beta l})$.
  4. $v(d,t)=\mathrm{Re}\{\tilde V(d)e^{j\omega t}\}$.

**2-9 Power**
- $P_{av}=\frac{|V_0^+|^2}{2Z_0}(1-|\Gamma|^2)$ **[S]**.
- $|\Gamma|^2$ is the reflected fraction.
- For a lossless line, the power into the line is the power to the load: $\frac12\mathrm{Re}\{\tilde V_i\tilde I_i^*\}$.

**2-10 Smith chart (≈ 9 pts)**
1. Normalize: $z=Z/Z_0$.
2. Draw the SWR circle about the centre.
   - Its radius is |Γ|.
   - S is the r value at $P_{max}$, on the right real axis.
3. Moving toward the generator is **clockwise**. One full lap is **λ/2**.
4. The WTG reading at a point is $(180°-\theta)/720°$, mod 0.5.
5. Distances from the load:
   - $d_{max}=0.25-\text{WTG}_L$ (mod 0.5)
   - $d_{min}=0.5-\text{WTG}_L$ (mod 0.5)
6. $y=1/z$ is the point diametrically opposite (a λ/4 rotation).
7. **iClicker:** $z_L=1+j1$ moved λ/8 toward the generator gives **2 − j1**.
   - Moving the other way gives 0.4 + j0.2.
   - Moving λ/4 gives y = 0.5 − j0.5.

---

## The ten traps that cost the most points
1. **Torque:** using the angle to the loop plane instead of the angle between n̂ and B.
2. **Biot–Savart:** adding magnitudes of pieces that point in different directions.
3. **Ampère with J(r):** using $J\cdot\pi r^2$ instead of integrating.
4. **Lenz:** wrong sign. Fix the reference direction first, then $V=-d\Phi/dt$.
5. **Sine phasors:** converting with sine instead of the cosine reference. Subtract 90° first.
6. **Quadrant:** $\tan^{-1}$ on a negative real part. Add 180°.
7. **Voltage divider:** using $Z_L$ instead of $Z_{in}$.
8. **$d_{max}$:** using a negative $\theta_r$. Add 360° first.
9. **Smith chart:** rotating counter-clockwise when moving toward the generator.
10. **Two-wire table:** treating d as a radius. It is the diameter on the sheet.
