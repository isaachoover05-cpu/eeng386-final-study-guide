# 00 — Inventory of course materials

Source folder: `C:\Users\Isaac\Desktop\Finals\EMAG` (63 files; `EMAG.zip` has the same contents).
Every file was opened. PDFs with a text layer were read through text extraction. PDFs without one (the handwritten notes) and image-only `.pptx` slides were rendered to PNG and read visually: 199 slide images plus every handwritten page.

**Final scope:**
- Ch5: 5-1, 5-2, 5-3, 5-4, 5-5, 5-7, 5-8
- Ch6: 6-1, 6-2, 6-3, 6-6
- Ch1: 1-4, 1-5, 1-6
- Ch7: 7-1
- Ch2: 2-1, 2-2, 2-3, 2-4, 2-6, 2-7, 2-8, 2-9, 2-10

**Off the final:** Ch3, Ch4, 5-6, 6-4, 6-5, 2-5, and everything else not listed.

## Two files the professor pointed to

| File | Status |
|---|---|
| "Exam preparation summary" | **Not in the folder.** No file with that name or content exists. You said to proceed without it (2026-12-06). |
| "Additional practice problem sets" | **Partly available.** `Homework{6,8,9,10,11}_for_practice` exist, but they only list Ulaby problem numbers, and the textbook is not in the folder. The guide therefore uses problems written for it, each labeled "modeled on Ulaby X.XX topic". |

## Equation sheet

| File | Type | What it is | Sections |
|---|---|---|---|
| `Final_equation_sheet.pdf` | PDF, 1 page, text | The sheet provided at the final. Everything on it is tagged [ON SHEET] in the guide. | 5, 6, 1, 2 + constants |

**What the sheet contains**
- **Ch5:** ∇·B = 0, Ampère's law (differential and integral), Lorentz force, force on a wire (closed loop and segment), T = m×B, m = n̂NIA, Biot–Savart, B of an infinite wire, H on a loop axis, solenoid B ≈ μnI, B = ∇×A, ∇²A = −μJ, L = Λ/I = NΦ/I, w_m = ½μH²
- **Ch6:** Faraday's law, transformer emf, motional emf, J_c = σE, J_d = ∂D/∂t
- **Ch1:** traveling wave; u_p = fλ = ω/β; ω = 2πf; β = 2π/λ; Euler's formula; polar conversions; the phasor definition and the phasor transform table
- **Ch2:** L′C′ = με; G′/C′ = σ/ε; γ; Z₀; the general line solution; lossless β, Z₀, u_p, λ; Γ; S; d_max and d_min; Z_in; the final V₀⁺; P_av; Table 2-1 (coax, two-wire, parallel-plate); R_s
- **Constants:** ε₀, μ₀, c

## Homework (graded problem sets)

| File | Type | What it is | Problems → section |
|---|---|---|---|
| `Homework1–5_typed.pdf` / `_solution.pdf` | PDF, text | Ch3–4 vector calculus and electrostatics | Off-scope (read for format only) |
| `Homework6_typed.pdf` | PDF, 6 pages | HW6 statement | 5.3 (5-1 force), 5.4 (5-1 torque), 5.6 (5-1 torque), 5.15 (5-2 Biot–Savart), 5.16 (5-2 force between wires), 5.22 (5-3 Ampère) |
| `Homework6_typed_corrected.pdf` | PDF, 6 pages | Same as above with formatting fixes only. Text diffed: no change to numbers. | same |
| `Homework6_solution.pdf` | PDF, 7 pages | Full solutions | same |
| `Homework6_for_practice.pdf` | PDF, 1 page | Problem numbers only: 5.11, 5.20, 5.24 | Ch5 (unconfirmed topics) |
| `Homework7_typed.pdf` / `_solution.pdf` | PDF, 4 + 7 pages | HW7 | 5.27 (5-4 B from A, flux), 5.28 (5-4/5-3 H from A), 5.37 (5-7 two-wire L′), 5.39 (5-8 W_m → L, coax) |
| `Homework8_typed.pdf` / `_solution.pdf` | PDF, 6 + 8 pages | HW8 | 6.2 (6-1/6-2 Lenz direction), 6.6 (6-2 transformer emf + current), 1.4 (1-4 traveling wave), 1.17 (1-6 complex numbers), 1.27 & 1.28 (phasors, textbook 1-7, see Q3 in `questions_for_me.md`) |
| `Homework8_for_practice.pdf` | PDF, 1 page | Numbers only: 6.3a, 6.5, 1.6, 1.26 | Ch6/Ch1 |
| `Homework9_typed.pdf` / `_solution.pdf` | PDF, 2 + 4 pages | HW9 | 2.4 (2-2 lumped parameters of a coax), 2.5 (2-3/2-4 γ, α, β, u_p, Z₀) |
| `Homework9_for_practice.pdf` | PDF, 1 page | Numbers only: 2.2, 2.6, 2.7, 2.8 | Ch2 |
| `Homework10_typed.pptx` | PPTX, 8 slides, **no solutions** | HW10 | 2.18 (2-4 lossless coax design), 2.20 (2-6 Γ, S, d_max), 2.22 (2-6 slotted line), 2.24 (2-6 S → Z_L), 2.28 (2-7 Z_in), 2.31 (2-7 generator, V₀⁺, I), 2.33 (2-7 parallel loads), 2.35 (2-7 equivalent circuit). Solved independently in `verify/hw10_hw11.py`. |
| `Homework10_for_practice.pptx` | PPTX, 1 slide | Numbers only: 2.19, 2.21, 2.23, 2.26, 2.27, 2.32 | Ch2 |
| `Homework11_typed.pdf` | PDF, 5 pages, **no solutions** | HW11 (Smith chart) | 2.49, 2.50, 2.53, 2.58, 2.61 (all 2-10). Solved independently in `verify/hw10_hw11.py`. |
| `Homework11_for_practice.pdf` | PDF, 1 page | Numbers only: 2.47, 2.50, 2.55, 2.62 | 2-10 |

## Lecture slides (`.pptx`, mostly image-based; every slide exported and read)

| File | Slides | Content | Sections |
|---|---|---|---|
| `20260825.pptx` | 18 | Syllabus (grading: Exams 40 %, HW 30 %, Project 20 %, Attendance 10 %), course intro | — |
| `20260901` – `20261001.pptx` | 5–9 each | Vector analysis, electrostatics, iClickers | Ch3–4, off-scope |
| `20261015.pptx` | 18 | Magnetic force, Exercises 5-1 to 5-4, iClicker (semicircle force, answer B), Example 5-1, torque | 5-1 |
| `20261020.pptx` | 14 | Torque, Exercise 5-5, Biot–Savart, Examples 5-2 and 5-3, magnetic dipole, Exercises 5-6 to 5-8 | 5-1, 5-2 |
| `20261022.pptx` | 12 | Parallel wires, Example 5-4, Ampère (wire, coax, toroid), Exercises 5-10 and 5-11, Examples 5-5 and 5-6, A gauge iClicker | 5-2, 5-3, 5-4 |
| `20261027.pptx` | 9 | Vector potential iClicker, magnetic materials table, domains, hysteresis | 5-4, 5-5 |
| `20261029.pptx` | 4 | Hysteresis, solenoid inductance, coax (Example 5-8), mutual inductance | 5-5, 5-7, 5-8 |
| `20261103.pptx` | 9 | Maxwell table, Faraday, iClickers (loop emf), Example 6-1, ideal transformer | 6-1, 6-2, 6-3 |
| `20261105.pptx` | 28 | Traveling waves, EM spectrum, complex numbers, phasors, iClicker Ṽ = j5, Example 1-4, Table 1-5, "1-7.2 traveling waves in phasor domain" | 1-4, 1-5, 1-6, (1-7) |
| `20261110.pptx` | 17 | Ch7 contents (7-1 Time-Harmonic Fields), phasor Maxwell, Ch2 intro, TEM, lumped model, Table 2-1, telegrapher's equations | 7-1, 2-1, 2-2, 2-3 |
| `20261112.pptx` | 6 | iClicker (l/λ), Example 2-1, Exercise 2-4 | 2-1 to 2-4 |
| `20261117.pptx` | 19 | u_p iClicker, general v and i, Exercises 2-6 and 2-7, Γ, Example 2-3, Exercises 2-8 to 2-10 | 2-4, 2-6 |
| `20261119.pptx` | 24 | (1+j)/(3+j) iClicker, standing waves, Examples 2-5 and 2-6, Exercises 2-12 and 2-13, Z_in, Example 2-7 | 2-6, 2-7 |
| `20261124.pptx` | 31 | Short and open lines (Example 2-9), λ/2 and λ/4 lines (Example 2-10), power flow, Smith chart steps 1–10, 2 iClickers, Examples 2-11 and 2-12 | 2-8, 2-9, 2-10 |

## Handwritten lecture notes (PDF, image-only, read visually)

| File | Pages | Content | Sections |
|---|---|---|---|
| `Chapter 1-3.pdf` | 4 | Vector algebra | Off-scope |
| `Chapter 2-1 - 2-7 overview.pdf` | 2 | The z/d convention (load at z = 0, d = −z), the general solution, Γ, Z_in roadmap | 2-1 to 2-7 |
| `Chapter 3*.pdf`, `Chapter 4*.pdf` | 4–9 each | Ch3–4 | Off-scope |
| `Chapter 5-1.pdf` | 3 | Lorentz force, force on a wire, torque derivation | 5-1 |
| `Chapter 5-2 - 5-3.pdf` | 6 | Biot–Savart derivations (finite wire, loop), Ampère applications | 5-2, 5-3 |
| `Chapter 5-4 5-5 5-7 5-8.pdf` | 6 | Vector potential, materials, inductance (solenoid, coax), magnetic energy (Example 5-10) | 5-4, 5-5, 5-7, 5-8 |
| `Chapter 6-1 6-2 6-3 6-7.pdf` | 6 | Faraday, stationary loop (Example 6-1, Exercise 6-2), ideal transformer, displacement current | 6-1, 6-2, 6-3, 6-7 (bonus) |

## Past exam

| File | Type | What it is |
|---|---|---|
| `Midterm.pdf` | PDF, 8 pages | 9 questions, 100 points. Q1–Q5 are multiple choice at 6 points each. Q6–Q9 are free response with "Procedure:" boxes. Covers Ch3–4. |
| `Midterm_solution.pdf` | PDF, 7 pages | Solutions. They refer back to the 9/22 and 9/24 iClickers, so iClicker questions feed the exam. |

## Section titles

**Confirmed** from slide or handout headings:
- 5-1 Magnetic Forces and Torques
- 5-2 The Biot–Savart Law
- 5-3 Maxwell's Magnetostatic Equations
- 5-4 Vector Magnetic Potential
- 5-5 Magnetic Properties of Materials
- 5-7 Inductance
- 5-8 Magnetic Energy
- 6-1 Faraday's Law
- 6-2 Stationary Loop in a Time-Varying Magnetic Field
- 6-3 The Ideal Transformer
- 7-1 Time-Harmonic Fields
- 2-9 Power Flow on a Lossless Transmission Line
- 2-10 The Smith Chart

**Unconfirmed.** The files have no explicit heading for these, so the labels below come from what each lecture covers:

| Section | Working label |
|---|---|
| 6-6 | Moving conductor in a time-varying field (transformer + motional emf) |
| 1-4 | Traveling waves |
| 1-5 | The electromagnetic spectrum |
| 1-6 | Review of complex numbers |
| 2-1 | General considerations / TEM |
| 2-2 | Lumped-element model |
| 2-3 | Transmission-line equations |
| 2-4 | Wave propagation on a TL |
| 2-6 | Lossless line: Γ and standing waves |
| 2-7 | Input impedance |
| 2-8 | Special cases: short, open, λ/2, λ/4, matched |
