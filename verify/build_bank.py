"""Build + validate the question bank, the mock finals, and the app data file.
Run: python verify/build_bank.py
Outputs:
  question_bank.json            (whole bank + mocks + random-mock blueprint)
  study_app/data/bank.js        (same data as window.BANK, loadable from file://)
  03_mock_finals.md / 04_mock_solutions.md
"""
import collections
import json
import math
import os
import sys

import bank_ch2  # noqa: F401
import bank_ch5  # noqa: F401
import bank_ch6_1_7  # noqa: F401
from bank_lib import QUESTIONS, SECTION_TITLES, g, latex_lint, wrap_bare_tex, bare_tex_left

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BYID = {q["id"]: q for q in QUESTIONS}
BYGROUP = collections.defaultdict(list)
for q in QUESTIONS:
    BYGROUP[q["group"]].append(q)

# Weight of each section in the predicted final (01_exam_analysis.md, points out of ~100)
WEIGHT = {"5-1": 10, "5-2": 7, "5-3": 5, "5-4": 4, "5-5": 2, "5-7": 3, "5-8": 2,
          "6-1": 3, "6-2": 4, "6-3": 2, "6-6": 1,
          "1-4": 3, "1-5": 1, "1-6": 6, "7-1": 4,
          "2-1": 2, "2-2": 3, "2-3": 2, "2-4": 3, "2-6": 12, "2-7": 8, "2-8": 4, "2-9": 3, "2-10": 9}

# ------------------------------------------------------------------ validation
errors = []
cnt = collections.Counter(q["section"] for q in QUESTIONS)
exam = collections.Counter(q["section"] for q in QUESTIONS if q["difficulty"] == "exam")
for s in SECTION_TITLES:
    if cnt[s] < 20:
        errors.append(f"{s}: only {cnt[s]} questions")
    if exam[s] < 5:
        errors.append(f"{s}: only {exam[s]} exam-level")
for s in ("2-6", "2-7", "2-10", "5-1", "5-2"):
    if cnt[s] < 22:
        errors.append(f"{s} is heavily weighted but has only {cnt[s]}")
ids = [q["id"] for q in QUESTIONS]
if len(ids) != len(set(ids)):
    errors.append("duplicate ids")
for q in QUESTIONS:
    if q["type"] in ("mc", "error", "setup"):
        if len(set(q["choices"])) != len(q["choices"]):
            errors.append(f"{q['id']}: duplicate choices")
    else:
        for p in q["parts"]:
            if not math.isfinite(p["answer"]):
                errors.append(f"{q['id']}: non-finite answer")
    for h in q["hints"]:
        if not h.strip():
            errors.append(f"{q['id']}: empty hint")
BADCH = set(chr(c) for c in (7, 8, 9, 11, 12, 13))  # control chars = a LaTeX backslash eaten by Python
for q in QUESTIONS:
    for fld in [q["prompt"], q["solution"]] + q["hints"] + q.get("choices", []) + q.get("why", []):
        if BADCH & set(fld):
            errors.append(f"{q['id']}: control character (escaped LaTeX?) in: {fld[:60]!r}")
        if '\\"' in fld:
            errors.append(f"{q['id']}: stray backslash-quote")
print('wrapped bare TeX numbers in', wrap_bare_tex(), 'fields')


def permute_mc():
    """Authored MC mostly list the right answer first. Permute every question's choices (and their 'why')
    with a fixed seed per id, so printed mocks and exam-mode cards don't give the answer away.
    Questions whose source or text cites a slide letter ('answer C', '(B)') keep their original order."""
    import random, re, zlib
    n = 0
    for q in QUESTIONS:
        if "choices" not in q:
            continue
        if re.search(r"answer [A-D]\b|\([A-D]\)", " ".join([q["source"], q["prompt"], q["solution"]] + q["hints"])):
            continue
        rng = random.Random(zlib.crc32(q["id"].encode()))
        idx = list(range(len(q["choices"])))
        rng.shuffle(idx)
        right_text = q["choices"][q["answer"]]
        q["choices"] = [q["choices"][i] for i in idx]
        q["why"] = [q["why"][i] for i in idx]
        q["answer"] = idx.index(q["answer"])
        assert q["choices"][q["answer"]] == right_text
        n += 1
    return n


print('permuted MC choices in', permute_mc(), 'questions; answer positions:',
      dict(sorted(collections.Counter(q["answer"] for q in QUESTIONS if "choices" in q).items())))
for qid, ctx in bare_tex_left():
    errors.append(f'{qid}: bare LaTeX outside $..$: {ctx!r}')
lint = latex_lint()
errors += [f"latex {b}" for b in lint]
types = collections.Counter(q["type"] for q in QUESTIONS)
need_types = {"mc", "numeric", "multi", "error", "setup"}
if not need_types <= set(types):
    errors.append(f"missing types {need_types - set(types)}")
if errors:
    print("VALIDATION FAILED:\n  " + "\n  ".join(errors))
    sys.exit(1)


# ------------------------------------------------------------------ mocks
def find(section, substr):
    hits = [q for q in QUESTIONS if q["section"] == section and substr in q["prompt"] + q["archetype"]]
    assert len(hits) >= 1, (section, substr)
    return hits[0]["id"]


def var(group, i):
    return BYGROUP[group][i]["id"]


def slot(label, points, qid, note=""):
    return dict(label=label, points=points, qid=qid, note=note)


MOCKS = [
    dict(name="Mock Final A", minutes=110, slots=[
        slot("Q1", 6, find("5-1", "PLANE makes 30")), slot("Q2", 6, find("5-5", "Transformer cores use SOFT")),
        slot("Q3", 6, find("6-2", "LARGEST")), slot("Q4", 6, find("2-10", "moved λ/8")), slot("Q5", 6, find("7-1", "Faraday's law reads")),
        slot("Q6a", 5, var("1-4-parse", 2)), slot("Q6b", 5, var("1-6-phasor", 3)),
        slot("Q7", 10, var("6-2-wire", 3)),
        slot("Q8a", 15, var("5-2-loopwire", 1)), slot("Q8b", 5, var("5-7-sol", 2)),
        slot("Q9a", 10, var("2-6-A", 3)), slot("Q9b", 10, var("2-7-chain", 3)), slot("Q9c", 10, var("2-10-rot", 3)),
        slot("Q10 (bonus)", 12, var("2-9-pow", 2))]),
    dict(name="Mock Final B", minutes=110, slots=[
        slot("Q1", 6, find("5-3", "surface current")), slot("Q2", 6, find("5-4", "NOT a valid vector potential")),
        slot("Q3", 6, find("6-6", "both B changes")), slot("Q4", 6, find("2-9", "pure capacitor")), slot("Q5", 6, find("7-1", "complex permittivity of a conducting")),
        slot("Q6a", 5, var("1-6-gam", 2)), slot("Q6b", 5, var("1-6-rl", 2)),
        slot("Q7", 10, var("6-3-src", 2)),
        slot("Q8a", 15, var("5-2-loopforce", 2)), slot("Q8b", 5, var("5-8-coax", 2)),
        slot("Q9a", 10, var("2-3-gamma", 3)), slot("Q9b", 10, var("2-6-B", 2)), slot("Q9c", 10, var("2-8-stub", 2)),
        slot("Q10 (bonus)", 12, var("2-10-res", 2))]),
    dict(name="Mock Final C", minutes=110, slots=[
        slot("Q1", 6, find("5-2", "subtending angle")), slot("Q2", 6, find("5-7", "ln(a/b)")),
        slot("Q3", 6, find("6-1", "at $t=0$ the induced")), slot("Q4", 6, find("2-6", "Current maxima")), slot("Q5", 6, find("7-1", "has phasor")),
        slot("Q6a", 5, var("1-4-loss", 0)), slot("Q6b", 5, var("1-6-mul", 2)),
        slot("Q7", 10, var("6-6-bar", 2)),
        slot("Q8a", 15, var("5-3-coax", 3)), slot("Q8b", 5, var("5-8-int", 1)),
        slot("Q9a", 10, var("2-4-coaxdesign", 1)), slot("Q9b", 10, var("2-7-eq", 2)), slot("Q9c", 10, var("2-8-meas", 1)),
        slot("Q10 (bonus)", 12, var("2-10-casc", 1))]),
]

# blueprint for randomly generated mocks in the app: each slot draws from a pool
MCT = ("mc", "error", "setup")


def mcpool(*secs):
    return [q["id"] for q in QUESTIONS if q["section"] in secs and q["type"] in MCT and q["difficulty"] in ("intermediate", "exam")]


def grp(*groups):
    return [BYGROUP[x][i]["id"] for x in groups for i in range(len(BYGROUP[x]))]


BLUEPRINT = dict(minutes=110, slots=[
    dict(label="Q1", points=6, pool=mcpool("5-1", "5-2", "5-3")),
    dict(label="Q2", points=6, pool=mcpool("5-4", "5-5", "5-7", "5-8")),
    dict(label="Q3", points=6, pool=mcpool("6-1", "6-2", "6-3", "6-6")),
    dict(label="Q4", points=6, pool=mcpool("2-1", "2-6", "2-7", "2-8", "2-9", "2-10")),
    dict(label="Q5", points=6, pool=mcpool("7-1", "1-5", "2-2", "2-3", "2-4")),
    dict(label="Q6a", points=5, pool=grp("1-4-parse", "1-4-loss", "1-4-er", "1-4-eval")),
    dict(label="Q6b", points=5, pool=grp("1-6-phasor", "1-6-rl", "1-6-mul", "1-6-gam")),
    dict(label="Q7", points=10, pool=grp("6-1-ex61", "6-2-wire", "6-2-spatial", "6-3-src", "6-6-bar", "6-6-rails")),
    dict(label="Q8a", points=15, pool=grp("5-2-square", "5-2-loopwire", "5-2-loopforce", "5-3-coax", "5-3-nonuni", "5-1-spring", "5-1-tvec")),
    dict(label="Q8b", points=5, pool=grp("5-7-sol", "5-7-coax", "5-7-two", "5-7-mutual", "5-8-coax", "5-8-int", "5-8-sol")),
    dict(label="Q9a", points=10, pool=grp("2-6-A", "2-6-elem", "2-6-B", "2-3-gamma", "2-4-ex27", "2-4-coaxdesign")),
    dict(label="Q9b", points=10, pool=grp("2-7-chain", "2-7-zin", "2-7-eq", "2-9-chain")),
    dict(label="Q9c", points=10, pool=grp("2-10-rot", "2-10-res", "2-10-rev", "2-8-stub", "2-8-meas")),
    dict(label="Q10 (bonus)", points=12, pool=grp("2-9-pow", "2-9-need", "2-10-casc", "2-7-par", "2-8-qwz")),
])


def topic_points(m):
    tp = collections.Counter()
    for s in m["slots"]:
        tp[BYID[s["qid"]]["chapter"] if BYID[s["qid"]]["section"] != "7-1" else "7"] += s["points"]
    return tp


for m in MOCKS:
    m["total"] = sum(s["points"] for s in m["slots"])
    m["by_chapter"] = dict(topic_points(m))

# ------------------------------------------------------------------ write data
meta = dict(course="EENG 386 Electromagnetic Fields and Waves (Fall 2026)", exam="Final, Sat 2026-12-12",
            sections=SECTION_TITLES, weight=WEIGHT, count=len(QUESTIONS),
            note="Every numeric answer is computed in verify/bank_*.py; cross-checked by verify/bank_crosscheck.py.")
data = dict(meta=meta, questions=QUESTIONS, mocks=MOCKS, blueprint=BLUEPRINT)
with open(os.path.join(ROOT, "question_bank.json"), "w", encoding="utf8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
os.makedirs(os.path.join(ROOT, "study_app", "data"), exist_ok=True)
with open(os.path.join(ROOT, "study_app", "data", "bank.js"), "w", encoding="utf8") as f:
    f.write("// generated by verify/build_bank.py — do not edit\nwindow.BANK = ")
    json.dump(data, f, ensure_ascii=False)
    f.write(";\n")


# ------------------------------------------------------------------ mock markdown
def fmt_ans(p):
    u = p["unit"]
    v = g(p["answer"], 4) if p["unit"] != "°" else f"{p['answer']:.1f}"
    return f"${v}$ {u}".strip()


def q_md(q, label, pts, with_answer=False):
    out = [f"### {label} ({pts} pts) — {q['section']} {SECTION_TITLES[q['section']]}", "", q["prompt"], ""]
    if "choices" in q:
        for i, c in enumerate(q["choices"]):
            out.append(f"- **({'ABCD'[i]})** {c}")
        out.append("")
        if with_answer:
            out += [f"**Answer: ({'ABCD'[q['answer']]})**", ""]
            for i, w in enumerate(q["why"]):
                out.append(f"- ({'ABCD'[i]}) {w}")
            out.append("")
    else:
        if with_answer:
            out.append("**Answers:** " + "; ".join(f"{p['label']} = {fmt_ans(p)}" for p in q["parts"]))
            out.append("")
        else:
            out.append("Find: " + ", ".join(f"{p['label']}" + (f" ({p['unit']})" if p["unit"] else "") for p in q["parts"]))
            out += ["", "**Procedure:**", "", "&nbsp;", "", "&nbsp;", ""]
    if with_answer:
        out += [f"**Solution.** {q['solution']}", "", f"*Source/model: {q['source']} · id `{q['id']}`*", ""]
    return out


def mock_md(with_answer):
    title = "Mock Final Solutions" if with_answer else "Mock Finals"
    L = [f"# {title}", "",
         "Format copied from the midterm (`Midterm_solution.pdf`): Q1–Q5 multiple choice at 6 pts each; free response Q6 (5+5), Q7 (10), Q8 (15+5), Q9 (10+10+10), with a \"Procedure\" box for each free-response part. "
         "Because the professor said more than 100% of the points will be available (capped at 100%), each mock adds a 12-pt bonus Q10, so the total is 112.", "",
         "Topic weights follow `01_exam_analysis.md` (Ch2 ≈ 44, Ch5 ≈ 32, Ch6 ≈ 10, Ch1 ≈ 10, 7-1 ≈ 4). Use the provided equation sheet only. "
         "Every answer was computed in Python (`verify/bank_*.py`) and cross-checked (`verify/bank_crosscheck.py`).", ""]
    if not with_answer:
        L += ["Suggested timing: 110 minutes. Answer MC in about 2 minutes each and save at least 60 minutes for Q8–Q9.", ""]
    for m in MOCKS:
        L += ["\\newpage" if False else "", f"## {m['name']} — {m['total']} pts", ""]
        bc = m["by_chapter"]
        L += ["Points by chapter: " + ", ".join(f"Ch{k}: {v}" for k, v in sorted(bc.items())), ""]
        for s in m["slots"]:
            L += q_md(BYID[s["qid"]], s["label"], s["points"], with_answer)
        if with_answer:
            L += ["**Per-topic self-scoring:** add up your points by chapter, using the line above, and compare with the weights. Any chapter below 60% goes to the top of tomorrow's plan in `08_study_plan.md`.", ""]
    return "\n".join(L)


with open(os.path.join(ROOT, "03_mock_finals.md"), "w", encoding="utf8") as f:
    f.write(mock_md(False))
with open(os.path.join(ROOT, "04_mock_solutions.md"), "w", encoding="utf8") as f:
    f.write(mock_md(True))

# ------------------------------------------------------------------ report
print(f"{len(QUESTIONS)} questions, {len(BYGROUP)} groups; types {dict(types)}")
print("difficulty", dict(collections.Counter(q['difficulty'] for q in QUESTIONS)))
for s in SECTION_TITLES:
    print(f"  {s:5s} {cnt[s]:3d} questions, {exam[s]:2d} exam-level  {SECTION_TITLES[s]}")
for m in MOCKS:
    print(m["name"], m["total"], m["by_chapter"])
print("blueprint pool sizes", [len(s["pool"]) for s in BLUEPRINT["slots"]])
print("OK")
