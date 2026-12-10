# EENG 386 Final: study pack (exam Sat Dec 12, 2026)

## Open the app
Double-click **`study_app/index.html`**. It runs in any browser with no internet; KaTeX is bundled in `study_app/vendor/katex`. Your progress is saved in that browser's localStorage. Use the same browser all week.

**What's in it**
- **Dashboard:** readiness, weakest sections, mock history, and a "Study my weak spots" button.
- **Learn:** step-by-step reveal of each guide section, with an end-of-section quiz.
- **Practice:** 567 questions.
  - Filters for section, difficulty, type, unseen/wrong/flagged.
  - Grading accepts ±2 % (angles ±1°).
  - Hints, then the full solution.
  - Flag a question, or ask for new numbers.
- **Mock exam:** Mocks A, B and C or a random draw.
  - 110 min timed or untimed, scored per topic.
  - Mocks A/B/C match the printed `03_mock_finals.md`.
- **Flashcards:** 196 cards with spaced repetition.
- **Visualize:**
  - B-field of a wire, loop or solenoid
  - rotating phasor
  - traveling vs standing wave
  - Faraday/Lenz
- **Smith chart:** interactive, with the steps written out.
- **Equation sheet:** the annotated sheet and the cheat summary.

## Read and print
`EENG386_Final_Study_Pack.pdf` (75 pages, with a table of contents and page numbers) contains, in order:

| Order | Document | File |
|---|---|---|
| 1 | Exam analysis | `01_exam_analysis.md` |
| 2 | Study guide | `02_study_guide.md` |
| 3 | Cheat summary | `05_cheat_summary.md` |
| 4 | Annotated equation sheet | `06_equation_sheet_annotated.md` |
| 5 | Mock finals | `03_mock_finals.md` |
| 6 | Mock solutions | `04_mock_solutions.md` |
| 7 | Coverage checklist | `07_coverage_checklist.md` |
| 8 | Study plan | `08_study_plan.md` |

Also see:
- `00_inventory.md`: what's in your course folder
- `questions_for_me.md`: open questions and ambiguities

## Rebuild or re-verify (Python 3.13)
Run each command from this folder, in order. Set `PYTHONIOENCODING=utf-8` first.

**1. Verify the numbers.** All five scripts should end with "0 failures".
```
python verify/hw10_hw11.py
python verify/course_answers.py
python verify/guide_examples.py
python verify/bank_crosscheck.py
python verify/doc_numbers.py
```

**2. Regenerate the outputs.**
```
python verify/build_bank.py        # question_bank.json, study_app/data/bank.js, 03/04 mocks
python tools/build_flash.py        # flashcards
python tools/build_app_data.py     # Learn pages + sheet/cheat for the app
python tools/build_checklist.py    # 07_coverage_checklist.md
python tools/build_pdf.py          # EENG386_Final_Study_Pack.pdf
```

**3. Test the app end to end** (needs `python -m playwright install chromium`).
```
python verify/test_app.py
```
