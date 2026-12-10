# Questions for you: ambiguities, contradictions and gaps in the course files

Each item below says what I found, where I found it, and the default I used so the build could keep going.

## Missing inputs

1. **No "exam preparation summary" file.** None of the 63 files is one. You told me to proceed without it.
   - **Default:** weight topics by HW counts and lecture time. See `01_exam_analysis.md`.
   - *If the professor posts one, send it and I'll re-weight the plan and the mocks.*
2. **The "for practice" sets list only textbook problem numbers**, and the textbook isn't in the folder:
   - HW6p: 5.11, 5.20, 5.24
   - HW8p: 6.3a, 6.5, 1.6, 1.26
   - HW9p: 2.2, 2.6, 2.7, 2.8
   - HW10p: 2.19, 2.21, 2.23, 2.26, 2.27, 2.32
   - HW11p: 2.47, 2.50, 2.55, 2.62

   **Default:** I wrote original problems on the topics next to each listed number, labeled "modeled on Ulaby X.XX topic". No book text is quoted.
   - *If you have the book, work the listed numbers too. They are the professor's explicit picks.*
3. **HW10 and HW11 have no solution files.** I solved all 13 problems independently and cross-checked each one two ways. See `verify/hw10_hw11.py`: 57 checks, 0 failures.
   - *Compare against the posted solutions if they appear. Most likely to differ:*
     - 2.35: the 1.2 m line is 2.4λ, so Z_in = 52.4 + j20.8 Ω, which is an R–L series circuit with R = 52.4 Ω and L = 8.26 nH
     - 2.50: the ordering of the two lines in the figure

## Section-numbering ambiguities

4. **6-6 vs. 6-7.**
   - The scope lists 6-6.
   - The handwritten notes are titled "6-1 6-2 6-3 6-7", and their last part covers displacement current (6-7).
   - The equation sheet has both motional emf and J_d = ∂D/∂t.

   **Default:** the guide teaches 6-6 as "moving conductor in a time-varying field: V_emf = V_emf^tr + V_emf^m", with a one-line note borrowing motional emf from 6-4. It also has a short **6-7 displacement-current bonus box**.
   - *Which one does the professor mean by "6-6"?*
5. **Phasors are textbook 1-7, which is not in the listed scope (1-4, 1-5, 1-6).** But:
   - HW8 1.27 and 1.28 are phasor problems.
   - The equation sheet has the phasor table.
   - Lecture 1105 has a slide headed "1-7.2 Traveling Waves in the Phasor Domain".
   - 7-1 and all of Ch2 depend on phasors.

   **Default:** phasors are taught fully, under "1-6+ (phasors)".
6. **Section titles 1-4 to 1-6, 2-1 to 2-4 and 2-6 to 2-8** are never printed as headings in the files. The labels in `00_inventory.md` are inferred from lecture order and marked **unconfirmed**.

## Possible errors in the course materials (verified in Python)

7. **The 10/27 iClicker answer key looks wrong.** `verify/course_answers.py` checks this. The question gives B = C(2xy x̂ − y² ŷ) and A = Cxy² ẑ, and the slide's answer is **A**.
   - Option A adds C′(z² x̂ − ŷ − y² ẑ), whose curl is (−2C′y, 2C′z, 0) ≠ 0. So A changes B and is **not** a valid vector potential.
   - Option B adds C′(x² x̂ + y² ŷ), whose curl is 0. So **B is valid**.
   - The 10/22 version of the same question added C′(x x̂ − ŷ − z ẑ), which *is* curl-free. The 10/27 slide probably mistyped that term.
   - *The guide teaches the rule: you may add any curl-free vector (∇f) to A. It lists B as correct for the 10/27 wording. Ask the professor if this comes up.*
8. **Example 2-1 ("air line", β = 20 rad/m at 700 MHz).** A true air line would have β = ω/c = 14.66 rad/m. The given numbers imply ε_r,eff ≈ 1.86.
   - The answer, L′ = 0.227 μH/m and C′ = 90.9 pF/m, follows correctly from the stated β and Z₀.
   - **Default:** quoted as given, with a note.
9. **Two-wire inductance: HW7 5.37 vs. Table 2-1.**
   - The HW solution gives L′ = (μ/π) ln((d−a)/a), the exact flux between the wire surfaces.
   - Table 2-1 on the sheet gives the two-wire L′ = (μ/π) ln[(D/d) + √((D/d)² − 1)], where **D is the centre spacing and d is the wire DIAMETER** (the HW calls the spacing d and uses the radius a, so the sheet's D/d is the HW's d/2a). Watch the letter clash.
   - The two agree when d ≫ a.
   - **Default:** use Table 2-1 when a problem says "use Table 2-1". Otherwise use the HW derivation. Both are in the guide.
10. **Handwritten-note typos (Ch5 notes):**
    - "H = μB" in Example 5-10 should be H = B/μ.
    - "Mutual conductance" should be "mutual inductance".

    The guide uses the corrected forms.
11. **Exercise 6-2 (handwritten notes).** The values of B₀, N and R can't be read with confidence. The notes reach I = 1.33 sin 10³t mA.
    - **Default:** not used as a worked example. Example 6-1 is used instead, and it verifies: |V_emf| = 188.5 V, I = 0.19 A.

## Exam-format unknowns

12. **How partial credit works.** The midterm files show no graded work. The guide assumes the "Procedure:" boxes are graded for setup.
13. **The size of the >100 % bonus.** The mocks total about 110–115 points with a cap of 100, to match "more than 100 %".
14. **Exam length.** ✅ **Resolved (Dec 6):** you confirmed **110 minutes**. The mocks, the app timer and the study plan all use 110 minutes.
