# Annotated Equation Sheet

This follows `Final_equation_sheet.pdf` line by line, in the sheet's own order. For each entry you get the formula as it appears, **when to use it**, **what each symbol means**, the **trap** to avoid, and the guide section. The last part lists what is **not** on the sheet and has to be memorized.

---

## Chapter 5 Magnetostatics

### Gauss's law for magnetism
$$\nabla\cdot\mathbf B=0\iff\oint_S\mathbf B\cdot d\mathbf s=0$$
- **Use:** MC on "no magnetic monopoles". Any closed surface has zero net flux.
- **Trap:** it does **not** mean B is uniform or curl-free. → 5-3

### Ampère's law
$$\nabla\times\mathbf H=\mathbf J\iff\oint_C\mathbf H\cdot d\boldsymbol\ell=I$$
- **Use:** symmetric current distributions: wires, coax, toroid, sheets (A5).
- **Symbols:** I is the current **enclosed** by C, with its sign set by the right-hand rule.
- **Trap:** for a non-uniform J, integrate $\int J\,2\pi r\,dr$ (HW6 5.22). In a coax, outside both conductors I_enc = 0. → 5-3

### Lorentz force
$$\mathbf F=q(\mathbf E+\mathbf u\times\mathbf B)\ \text{(N)}$$
- **Trap:** the magnetic part does no work, so it changes direction only. Keep the sign of q. → 5-1

### Force on a wire
$$\mathbf F_m=I\oint_C d\boldsymbol\ell\times\mathbf B\ \text{(closed)},\qquad \mathbf F_m=I\int d\boldsymbol\ell\times\mathbf B\ \text{(segment)}$$
- **Use:** in uniform B, a closed loop feels **0** net force. An open path feels $I(\text{chord vector})\times\mathbf B$ (semicircle iClicker).
- **Trap:** the order is $d\boldsymbol\ell\times\mathbf B$. Reversing it flips the sign. → 5-1

### Torque on a loop
$$\mathbf T=\mathbf m\times\mathbf B,\qquad \mathbf m=\hat nNIA$$
- **Use:** $|T|=NIAB\sin\theta$, where θ is the angle between **n̂** and **B**, not between the loop's plane and B (HW6 5.4).
- **Trap:** if the plane is at 30° to B, then θ = 60°. → 5-1

### Biot–Savart
$$\mathbf H=\frac{I}{4\pi}\int_l\frac{d\boldsymbol\ell\times\hat{\mathbf R}}{R^2}\ \text{(A/m)}$$
- **Use:** finite segments and arcs. $\hat{\mathbf R}$ points from the source element to the field point.
- **Not on the sheet but derived from this:**
  - finite wire: $H=\frac{I}{4\pi r}(\cos\theta_1-\cos\theta_2)$
  - semi-infinite wire: $I/4\pi r$
  - arc: $I\alpha/4\pi a$
  - → 5-2

### Infinite wire
$$\mathbf B=\hat\phi\frac{\mu_0I}{2\pi r}$$
- **Direction:** right thumb along I, and the fingers give φ̂. Two parallel wires carrying the same direction of current **attract**. → 5-2

### Circular loop on its axis
$$\mathbf H=\hat z\frac{Ia^2}{2(a^2+z^2)^{3/2}}$$
- **Use:** set z = 0 to get the centre value $I/2a$. For N turns, multiply by N.
- **Trap:** a clockwise current, viewed from +z, gives $-\hat z$. → 5-2

### Solenoid
$$\mathbf B\simeq\hat z\mu nI=\hat z\frac{\mu NI}{l}$$
- **Use:** the field inside a long solenoid. It gives $L=\mu N^2S/l$, which you must **derive or memorize**. → 5-7

### Vector potential
$$\mathbf B=\nabla\times\mathbf A,\qquad\nabla^2\mathbf A=-\mu\mathbf J$$
- **Use:** to get B from A, use the determinant curl. The $\hat y$ component carries the minus sign. Flux is $\oint\mathbf A\cdot d\boldsymbol\ell$.
- **Trap:** a valid gauge change adds a **curl-free** vector, such as ∇f. → 5-4

### Inductance
$$L=\frac{\Lambda}{I}=\frac{N\Phi}{I}=\frac1I\int_S\mathbf B\cdot d\mathbf s\ \text{(H)}$$
- **Recipe:** assume I, find B, find Φ, multiply by N for the linkage, then divide by I.
- **Results to know:**
  - coax: $L'=\frac{\mu}{2\pi}\ln\frac ba$
  - two-wire (HW7 5.37): $L'=\frac{\mu}{\pi}\ln\frac{d-a}{a}$
  - → 5-7

### Energy density
$$w_m=\tfrac12\mu H^2\ \text{(J/m}^3)$$
- **Use:** $W_m=\int w_m\,dV$ with the shell volume $2\pi rl\,dr$, then $L=2W_m/I^2$ (HW7 5.39). → 5-8

---

## Chapter 6 Time-Varying Fields

### Faraday's law
$$V_{emf}=-\frac{d\Phi}{dt}=-\frac{d}{dt}\int_S\mathbf B\cdot d\mathbf s=V^{tr}_{emf}+V^m_{emf}$$
- **Sign:** Lenz's law. The induced current **opposes the change** in flux.
- **Current:** $I=V/R_{total}$, which includes the internal resistance (HW8 6.6). → 6-1

### Transformer emf
$$V^{tr}_{emf}=-N\int_S\frac{\partial\mathbf B}{\partial t}\cdot d\mathbf s$$
- **Use:** a stationary loop. Only the component of B **normal** to the loop counts (Example 6-1: the ŷ part gives no flux).
- **Trap:** the emf is largest where B **crosses zero**, not at B's peak (Lec 1103 iClicker). → 6-2

### Motional emf
$$V^m_{emf}=\oint_C(\mathbf u\times\mathbf B)\cdot d\boldsymbol\ell$$
- **Use:** a rod with u ⟂ B ⟂ the rod gives $|V|=uBl$.
- **Both together:** the total emf is the sum of the two pieces, which is the same as $-d\Phi/dt$ with the total derivative (6-6). → 6-6

### Conduction and displacement current
$$\mathbf J_c=\sigma\mathbf E,\qquad\mathbf J_d=\frac{\partial\mathbf D}{\partial t}$$
- **Use:** a capacitor gap: $I_d=C\,dV/dt$. Their ratio $\sigma/\omega\varepsilon$ classifies a medium (7-1). → 6-7 bonus, 7-1

---

## Chapter 1 Waves and Phasors

### Traveling wave
$$y(x,t)=Ae^{-\alpha x}\cos(\omega t-\beta x+\phi_0),\quad u_p=f\lambda=\frac{\omega}{\beta},\ \omega=2\pi f,\ \beta=\frac{2\pi}{\lambda}$$
- **Direction:** the sign rule is **not on the sheet**:
  - opposite signs on t and x → +x
  - the same sign → −x
- **Trap:** λ = 2π/β. It is not 1/β, and it is not β. → 1-4

### Euler and polar form
$$e^{j\theta}=\cos\theta+j\sin\theta,\quad |z|=\sqrt{x^2+y^2},\quad\theta=\tan^{-1}\frac yx$$
- **Trap:** the sheet's $\tan^{-1}(y/x)$ is only right for x > 0. **Add 180° when x < 0** (HW8 1.17). → 1-6

### Phasor definition and the transform table
$$v(t)=\mathrm{Re}\{\tilde Ve^{j\omega t}\}$$

| Time domain | Phasor | Note |
|---|---|---|
| $A\cos(\omega t+\phi_0)$ | $Ae^{j\phi_0}$ | **cosine reference** |
| $A\sin(\omega t+\phi_0)$ | $Ae^{j(\phi_0-\pi/2)}$ | sin → subtract 90° |
| $d/dt$ | $j\omega$ | so $Z_L=j\omega L$ |
| $\int dt$ | $1/j\omega$ | so $Z_C=1/j\omega C$ |
| $Ae^{-\alpha x}\cos(\omega t+\beta x+\phi_0)$ | $Ae^{-\alpha x}e^{j(\beta x+\phi_0)}$ | spatial phase stays |

- **Trap:** a negative amplitude means adding ±180° (HW8 1.28d). → 1-6

---

## Chapter 2 Transmission Lines

### All TEM lines
$$L'C'=\mu\varepsilon,\qquad\frac{G'}{C'}=\frac{\sigma}{\varepsilon}$$
- **Use:** if you know C′, you get L′ and G′ (Exercise 2-7). → 2-2

### Propagation constant and characteristic impedance
$$\gamma=\alpha+j\beta=\sqrt{(R'+j\omega L')(G'+j\omega C')},\qquad Z_0=\frac{R'+j\omega L'}{\gamma}=\sqrt{\frac{R'+j\omega L'}{G'+j\omega C'}}$$
- **Use:** lossy lines (HW9 2.5, Exercise 2-4). Take the complex square root carefully.
- **Tip:** $Z_0=(R'+j\omega L')/\gamma$ avoids a second square root. → 2-3

### Line solution
$$\tilde V(z)=V_0^+e^{-\gamma z}+V_0^-e^{\gamma z},\qquad\tilde I(z)=I_0^+e^{-\gamma z}+I_0^-e^{\gamma z},\quad I_0^\pm=\pm V_0^\pm/Z_0$$
- **Trap:** the reflected current carries a **minus** sign. → 2-3

### Lossless line
$$\alpha=0,\ \beta=\omega\sqrt{L'C'},\ Z_0=\sqrt{L'/C'},\ u_p=\frac1{\sqrt{\mu\varepsilon}},\ \lambda=\frac{u_p}{f}=\frac{c}{f}\frac1{\sqrt{\varepsilon_r}}=\frac{\lambda_0}{\sqrt{\varepsilon_r}}$$
- **Trap:** use the λ **on the line** in every distance formula. → 2-4

### Reflection coefficient
$$\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}=\frac{z_L-1}{z_L+1}=|\Gamma|e^{j\theta_r},\quad z_L=\frac{Z_L}{Z_0}$$
- **Special values:**
  - short: −1
  - open: +1
  - matched: 0
  - any pure reactance: |Γ| = 1
- **Not on the sheet:** $z_L=(1+\Gamma)/(1-\Gamma)$. → 2-6

### Standing-wave ratio
$$S=\frac{|\tilde V|_{max}}{|\tilde V|_{min}}=\frac{1+|\Gamma|}{1-|\Gamma|},\qquad|\Gamma|=\frac{S-1}{S+1}$$
- **Use:** a slotted line. Minima are **λ/2** apart. → 2-6

### Positions of the extrema
$$d_{max}=\frac{\theta_r\lambda}{4\pi}+\frac{n\lambda}{2}\ \begin{cases}n=0,1,2,\dots&\theta_r\ge0\\ n=1,2,3,\dots&\theta_r<0\end{cases},\qquad d_{min}=d_{max}\pm\frac\lambda4\ (\text{choose }d_{min}>0)$$
- **Sheet's convention:** keep θ_r negative and start at n = 1. That is the same as adding 360° (Exercise 2-12: −4 cm + 12 cm = 10 cm).
- **Inverse, not on the sheet:** $\theta_r=4\pi d_{min}/\lambda-\pi$. → 2-6

### Input impedance
$$Z_{in}(l)=Z_0\left(\frac{Z_L+jZ_0\tan\beta l}{Z_0+jZ_L\tan\beta l}\right)$$
- **Use:** reduce βl modulo π, and set the calculator to the right mode.
- **Special cases, NOT on the sheet:**
  - short: $jZ_0\tan\beta l$
  - open: $-jZ_0\cot\beta l$
  - λ/2: $Z_L$
  - λ/4: $Z_0^2/Z_L$
  - → 2-7, 2-8

### Final solution (generator side)
$$V_0^+=\left(\frac{\tilde V_gZ_{in}}{Z_g+Z_{in}}\right)\left(\frac1{e^{+j\beta l}+\Gamma e^{-j\beta l}}\right),\qquad V_0^-=\Gamma V_0^+$$
- **Use:** the full chain (Example 2-7, HW10 2.31). $\tilde V_g$ must be a **cosine** phasor.
- **Trap:** use $Z_{in}$ in the divider, not $Z_L$. → 2-7

### Average power
$$P_{av}=\frac{|V_0^+|^2}{2Z_0}\left[1-|\Gamma|^2\right]$$
- **Use:** the power delivered, which is the same at every point of a lossless line. $|\Gamma|^2$ is the fraction reflected. → 2-9

### Table 2-1: line parameters

| | Coax | Two-wire | Parallel-plate |
|---|---|---|---|
| R′ | $\frac{R_s}{2\pi}(\frac1a+\frac1b)$ | $\frac{2R_s}{\pi d}$ | $\frac{2R_s}{w}$ |
| L′ | $\frac{\mu}{2\pi}\ln\frac ba$ | $\frac{\mu}{\pi}\ln[\frac Dd+\sqrt{(\frac Dd)^2-1}]$ | $\frac{\mu h}{w}$ |
| G′ | $\frac{2\pi\sigma}{\ln(b/a)}$ | $\frac{\pi\sigma}{\ln[\cdot]}$ | $\frac{\sigma w}{h}$ |
| C′ | $\frac{2\pi\varepsilon}{\ln(b/a)}$ | $\frac{\pi\varepsilon}{\ln[\cdot]}$ | $\frac{\varepsilon w}{h}$ |

- $R_s=\sqrt{\pi f\mu_c/\sigma_c}$.
- **Two-wire symbols:** D is the centre-to-centre spacing and **d is the wire DIAMETER**. HW7 uses the radius a and calls the spacing d, so watch the letter clash.
- **Large-ratio approximation:** if $(D/d)^2\gg1$, then $\ln[\cdot]\approx\ln(2D/d)$.
- **Trap:** μ, ε and σ are the **insulator's** values. μ_c and σ_c belong to the conductors. → 2-2

### Fundamental constants
- $\varepsilon_0=8.854\times10^{-12}\approx\frac{10^{-9}}{36\pi}$ F/m
- $\mu_0=4\pi\times10^{-7}$ H/m
- $c\approx3\times10^8$ m/s

---

## NOT on the sheet: memorize these

| Item | Formula or rule | Section |
|---|---|---|
| Finite wire / semi-infinite / arc | $\frac{I}{4\pi r}(\cos\theta_1-\cos\theta_2)$; $\frac{I}{4\pi r}$; $\frac{I\alpha}{4\pi a}$ | 5-2 |
| Parallel wires | $F'=\mu_0I_1I_2/2\pi d$; same direction attracts | 5-2 |
| Ampère results | solid wire inside $rI/2\pi a^2$; toroid $NI/2\pi r$; sheet $J_s/2$ | 5-3 |
| Materials | dia: Bi, Cu, Au, Ag, Pb (χ < 0); para: Al, Pt, W, Mg; ferro: Fe, Ni, Co; $\mu_r=1+\chi_m$ | 5-5 |
| Inductances | $\mu N^2S/l$; coax $\frac{\mu}{2\pi}\ln\frac ba$; two-wire $\frac{\mu}{\pi}\ln\frac{d-a}{a}$; $W=\frac12LI^2$ | 5-7, 5-8 |
| Ideal transformer | $V_1/V_2=N_1/N_2$; $I_1/I_2=N_2/N_1$; $R_{in}=(N_1/N_2)^2R_L$ | 6-3 |
| Wave direction | opposite signs → +x | 1-4 |
| Spectrum order | radio < μwave < IR < visible (400–700 nm) < UV < X < γ | 1-5 |
| Quadrant fix | add 180° when x < 0 | 1-6 |
| Phasor Maxwell | ∂/∂t → jω; $\nabla\times\tilde{\mathbf E}=-j\omega\mu\tilde{\mathbf H}$; $\varepsilon_c=\varepsilon-j\sigma/\omega$; $\eta_0\approx377$ Ω | 7-1 |
| l/λ rule | l/λ > 0.01 → use TL theory | 2-1 |
| Coax Z₀ | $\frac{60}{\sqrt{\varepsilon_r}}\ln\frac ba$ | 2-4 |
| Standing wave | $\lvert V(d)\rvert=\lvert V_0^+\rvert\sqrt{1+\lvert\Gamma\rvert^2+2\lvert\Gamma\rvert\cos(2\beta d-\theta_r)}$; $V_{max}=\lvert V_0^+\rvert(1+\lvert\Gamma\rvert)$; I_max at V_min | 2-6 |
| Inverse Γ | $z_L=\frac{1+\Gamma}{1-\Gamma}$; $\theta_r=4\pi d_{min}/\lambda-\pi$ | 2-6 |
| Special lines | short $jZ_0\tan\beta l$; open $-jZ_0\cot\beta l$; λ/2 repeats; λ/4 inverts; $Z_0=\sqrt{Z^{sc}Z^{oc}}$ | 2-8 |
| Smith chart | clockwise = WTG; one lap = λ/2; S = r at P_max; y = 180° away | 2-10 |
