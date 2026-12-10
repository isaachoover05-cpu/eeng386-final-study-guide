# 01 — Exam analysis and predicted point distribution

The final is on **Saturday, Dec 12, 2026**. The professor said three things about it:
- The format will be similar to the midterm.
- More than 100 % of the points will be available, and your score is capped at 100 %.
- The homework shows how problems will be distributed.

## 1. Midterm format (source: `Past_Exam(s)/Midterm.pdf`, `Midterm_solution.pdf`)

| Q | Type | Points | What was tested (Ch3–4 content, so the format matters, not the topic) |
|---|---|---|---|
| 1 | MC, 4 options | 6 | Field inside a charged shell. Conceptual: Gauss gives 0. |
| 2 | MC | 6 | Numeric: two dielectrics side by side, so the capacitances add in parallel |
| 3 | MC | 6 | Conceptual: field in a cavity inside a conductor is 0 (shielding) |
| 4 | MC | 6 | Conceptual: field direction at a conductor surface is normal |
| 5 | MC | 6 | Calculation: ρ = ε₀∇·E in cylindrical coordinates |
| 6a | Free response | 5 | E = −∇V on an axis |
| 6b | Free response | 5 | Curl of a given vector field |
| 7 | Free response | 10 | Coax: V from the given E, then C′ as an expression **and** a number |
| 8a/8b | Free response | 15 + 5 | Boundary conditions at a dielectric interface, then a follow-up |
| 9a/9b/9c | Free response | 10 + 10 + 10 | Multi-part "chain" problem where each part feeds the next |

**Pattern**
- About 30 % of the points are multiple choice: 5 questions at 6 points, mostly conceptual with one or two short calculations.
- About 70 % is free response with a **"Procedure:" box**, so show your setup.
- Several free-response problems give you an intermediate result (V on the axis, E in the coax) and ask you to take the next step. The solutions refer back to iClicker questions, so **iClicker questions are exam material**.
- Free-response answers want a symbolic expression **and** a number with units.
- The HW3 solution notes that "integral as complex as this one will be provided in exams", so hard integrals are given to you.

**Expected final format:** 5–6 MC questions at about 6 points each, plus 4–5 multi-part free-response problems, adding up to more than 100 points (cap 100).

## 2. Homework counts on final-scope material

These are the graded HW problems only. "For practice" lists are counted separately because their topics can't be confirmed without the textbook.

| Section | Graded HW problems | Count |
|---|---|---|
| 5-1 Forces and torques | HW6 5.3, 5.4, 5.6 | 3 |
| 5-2 Biot–Savart | HW6 5.15, 5.16 | 2 |
| 5-3 Ampère | HW6 5.22 | 1 |
| 5-4 Vector potential | HW7 5.27, 5.28 | 2 |
| 5-5 Materials | — | 0 |
| 5-7 Inductance | HW7 5.37 | 1 |
| 5-8 Magnetic energy | HW7 5.39 | 1 |
| 6-1/6-2 Faraday, stationary loop | HW8 6.2, 6.6 | 2 |
| 6-3 Ideal transformer | — | 0 |
| 6-6 Motional + transformer | — | 0 |
| 1-4 Traveling waves | HW8 1.4 | 1 |
| 1-5 Spectrum | — | 0 |
| 1-6 Complex numbers | HW8 1.17 | 1 |
| Phasors (textbook 1-7; needed by 1-x, 7-1, Ch2) | HW8 1.27, 1.28 | 2 |
| 7-1 Time-harmonic fields | — | 0 |
| 2-1 to 2-3 Lumped model, TL equations | HW9 2.4 | 1 |
| 2-4 Propagation | HW9 2.5, HW10 2.18 | 2 |
| 2-6 Γ and standing waves | HW10 2.20, 2.22, 2.24 | 3 |
| 2-7 Input impedance | HW10 2.28, 2.31, 2.33, 2.35 | 4 |
| 2-8 Special cases | (2.58 uses a purely reactive Z_in) | ~0.5 |
| 2-9 Power | (2.31 asks for currents and voltages that lead to power) | ~0.5 |
| 2-10 Smith chart | HW11 2.49, 2.50, 2.53, 2.58, 2.61 | 5 (counting 2.58 as 0.5 here) |
| **Total** | | **31** |

**By chapter (graded HW):**
- Ch5: 10/31 = **32 %**
- Ch6: 2/31 = **6 %**
- Ch1 + phasors: 4/31 = **13 %**
- Ch2: 15/31 = **48 %**
- 7-1: 0 %

**Lecture time as a cross-check (number of class days):**
- Ch5: 5 days (10/15–10/29)
- Ch6: 1 day (11/03)
- Ch1: 1 day (11/05)
- Ch7/Ch2: 5 days (11/10–11/24)

That works out to about 42 % / 8 % / 8 % / 42 %, which agrees well with the HW split. Ch6 and 7-1 are short and lean conceptual, so they are prime MC material.

## 3. Predicted distribution (nominal 100 points, plus bonus)

This weights the professor's statement ("HW shows distribution") at about 75 % and lecture time at about 25 %. MC are assigned to the short or conceptual topics, which is where the midterm put them.

| Block | Predicted points | % | Likely form |
|---|---|---|---|
| **Ch2 transmission lines** | **44** | **44 %** | |
| — 2-1 to 2-4: lumped parameters, γ, Z₀, u_p, TEM | 10 | 10 % | 1 MC + part of a free-response problem (HW9-style coax R′L′G′C′ → γ, Z₀) |
| — 2-6: Γ, S, d_max/d_min, slotted line | 12 | 12 % | Free response (HW10 2.20/2.22/2.24 style) |
| — 2-7/2-8: Z_in, special lines, λ/4, generator circuit | 12 | 12 % | Free-response chain: Z_in → V₀⁺ → v(t) (HW10 2.31, Example 2-7) |
| — 2-9 power | 3 | 3 % | Last part of a chain, or MC |
| — 2-10 Smith chart | 7–10 | 8 % | Free response with a chart, or iClicker-style MC (read z, rotate λ/8) |
| **Ch5 magnetostatics** | **32** | **32 %** | |
| — 5-1 force/torque | 10 | 10 % | Free response (hinged loop torque, HW6 5.4/5.6) + MC (semicircle force) |
| — 5-2 Biot–Savart | 7 | 7 % | Free response (finite segments, superposition, HW6 5.15) or MC |
| — 5-3 Ampère | 5 | 5 % | Free response (H in a wire, J(r), coax, HW6 5.22) |
| — 5-4 A | 4 | 4 % | MC (gauge iClicker) or short free response (B = ∇×A, flux) |
| — 5-5 materials | 2 | 2 % | MC (dia/para/ferro, hysteresis) |
| — 5-7 / 5-8 L and W_m | 5 | 5 % | Free response (W_m → L for a coax, HW7 5.39) |
| **Ch6 time-varying** | **10** | **10 %** | 1 MC (Lenz/iClicker) + 1 short free response (V_emf, I in loop, HW8 6.6 / Example 6-1); possibly an ideal-transformer MC |
| **Ch1 waves and phasors** | **10** | **10 %** | 1 MC (direction/u_p or phasor iClicker) + short free response (HW8 1.4/1.27 style) |
| **7-1 time-harmonic** | **4** | **4 %** | MC (phasor Maxwell, ε_c) |

**Confidence**
- High for Ch2 ≥ 40 % and Ch5 ≈ 30 %.
- Medium for the split inside Ch2.
- Low for 7-1, which has no HW problem.

## 4. Recurring archetypes, all taken from your materials

| # | Archetype | Where it appears | Section |
|---|---|---|---|
| A1 | Force on a current loop or segment in a uniform B (net force on a closed loop = 0; semicircle force = straight chord force) | Lecture 1015 iClicker, Example 5-1, HW6 5.3 | 5-1 |
| A2 | Torque on a loop: m = n̂NIA, T = m×B, sense of rotation (HW6 5.4 hinged loop, 5.6) | Lecture 1020, Exercise 5-5, HW6 | 5-1 |
| A3 | Biot–Savart superposition of finite segments, arcs and semi-infinite wires (HW6 5.15, Exercises 5-6/5-8) | Lecture 1020 | 5-2 |
| A4 | Force between parallel wires (attract or repel, F′ = μ₀I₁I₂/2πd) | HW6 5.16, Lecture 1022 | 5-2 |
| A5 | Ampère with a non-uniform J(r): inside/outside, coax H = 0 outside | HW6 5.22, HW7 5.28, Exercises 5-10/5-11 | 5-3 |
| A6 | Given A, find B and the flux two ways; gauge freedom | HW7 5.27, iClickers 10/22 and 10/27 | 5-4 |
| A7 | Inductance from flux (L = NΦ/I) or from energy (L = 2W_m/I²): coax, solenoid, two-wire | HW7 5.37/5.39, Example 5-8 | 5-7/5-8 |
| A8 | Faraday: V_emf = −N dΦ/dt, then I = V/R, plus direction by Lenz | HW8 6.2/6.6, Example 6-1, iClickers 11/03 | 6-1/6-2 |
| A9 | Ideal-transformer ratios, R_in = (N₁/N₂)²R_L | Lecture 1103 | 6-3 |
| A10 | Read a traveling wave: direction, f, λ, u_p, φ₀ | HW8 1.4 | 1-4 |
| A11 | Complex arithmetic: polar ↔ rectangular with quadrant correction | HW8 1.17, iClicker (1+j)/(3+j) | 1-6 |
| A12 | Phasor ↔ time domain (cos reference), circuit with phasors | HW8 1.27/1.28, Example 1-4, iClicker Ṽ = j5 | 1-7 / 1-4 |
| A13 | Coax R′L′G′C′ from geometry (Table 2-1) → γ, α, β, Z₀, u_p | HW9 2.4/2.5, Exercise 2-4 | 2-2 to 2-4 |
| A14 | Design a lossless line: Z₀ and ε_r → b/a, u_p, λ | HW10 2.18, Example 2-1, Exercises 2-6/2-7 | 2-4 |
| A15 | Γ from Z_L (including Z_L = R + jωL or a series C) → S, d_max, d_min | HW10 2.20, Example 2-3, Exercises 2-8 to 2-13 | 2-6 |
| A16 | Slotted line: S and d_min → Z_L | HW10 2.22/2.24, Example 2-6, HW11 2.61, Example 2-12 | 2-6/2-10 |
| A17 | Z_in of a line, including parallel loads and cascades | HW10 2.28/2.33, HW11 2.50 | 2-7 |
| A18 | Full generator → line → load chain: Z_in → V₀⁺ → v(z,t), i(z,t), P_av | HW10 2.31, Example 2-7 | 2-7/2-9 |
| A19 | Short/open lines: Z_sc, Z_oc → Z₀, βl; equivalent L or C; λ/4 transformer | Examples 2-9/2-10, HW10 2.35 | 2-8 |
| A20 | Smith chart: plot z_L, read Γ and S, rotate WTG, read z_in and y, d_max/d_min | HW11 all, Example 2-11, iClickers 11/24 | 2-10 |

## 5. Strategy for an exam with more than 100 % available, capped at 100 %

1. **You can skip about 10–15 points.** If the paper totals about 115, losing 15 still scores 100 %. Pick the one problem that scares you most and leave it until last, or drop it.
2. **Do the multiple choice first** (about 6 minutes for 30+ points). Most are iClicker clones: semicircle force, the A gauge, emf largest at the B zero-crossing, Ṽ = j5, l/λ, the λ/8 rotation. Each takes under 90 seconds if you have done the iClicker list in the app.
3. **Free response pays for the procedure.** Write the governing equation (copy it from the sheet), substitute with units, then the symbolic result, then the number. If you get stuck on a number, a correct setup still earns most of the credit.
4. **Chains:** when part (b) needs (a), and (a) fails, give (a) a symbol ("let Z_in = Z") and carry on symbolically. Don't let one part cost you the rest.
5. **Ch2 is the money.** Drill the complex-number Γ/Z_in workflow until it takes under 5 minutes, and keep the Smith chart as a cross-check.
6. **Sign and direction checks earn MC points:**
   - Lenz direction
   - torque sense
   - toward the generator = clockwise
   - +x vs −x travel
   - attractive vs repulsive wires
7. **Calculator:** practice polar ↔ rectangular on your actual calculator. Most Ch2 errors are quadrant and angle-mode errors.
