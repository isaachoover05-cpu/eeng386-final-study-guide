"""Tiny DSL for authoring the question bank. Every numeric answer is a Python value computed
in the bank_* modules (never typed by hand), so the bank is verified by construction.

Question JSON schema (consumed by study_app):
  id, group, section, archetype, difficulty, source, type, prompt,
  choices[], answer (index), why[]                          -- for mc / error / setup / concept
  parts[{label, answer, unit, abstol}]                      -- for numeric / multi
  hints[2], solution
difficulty in {basic, intermediate, exam, harder}
"""
import math
import re

QUESTIONS = []
_ids = set()

SECTION_TITLES = {
    "5-1": "Magnetic forces & torques", "5-2": "Biot–Savart law", "5-3": "Ampère / magnetostatic Maxwell",
    "5-4": "Vector magnetic potential", "5-5": "Magnetic materials", "5-7": "Inductance", "5-8": "Magnetic energy",
    "6-1": "Faraday's law", "6-2": "Stationary loop, time-varying B", "6-3": "Ideal transformer",
    "6-6": "Moving conductor in time-varying B (+ 6-7 displacement)",
    "1-4": "Traveling waves", "1-5": "EM spectrum", "1-6": "Complex numbers & phasors",
    "7-1": "Time-harmonic fields",
    "2-1": "TL general considerations", "2-2": "Lumped-element model", "2-3": "TL equations",
    "2-4": "Wave propagation on a TL", "2-6": "Γ, standing waves, S", "2-7": "Input impedance",
    "2-8": "Special lossless lines", "2-9": "Power flow", "2-10": "Smith chart",
}
CHAPTER = {s: s.split("-")[0] for s in SECTION_TITLES}


def T(_tpl, **kw):
    """Template with <<name>> placeholders (avoids brace-escaping LaTeX in f-strings)."""
    for k, v in kw.items():
        _tpl = _tpl.replace(f"<<{k}>>", v if isinstance(v, str) else g(v))
    if "<<" in _tpl:
        raise ValueError("unfilled placeholder in: " + _tpl[:80])
    return _tpl


def g(x, n=3):
    """Format a number to n significant figures as LaTeX-friendly text."""
    if isinstance(x, complex):
        return cx(x, n)
    if x == 0:
        return "0"
    if not math.isfinite(x):
        return r"\infty"
    e = int(math.floor(math.log10(abs(x))))
    if -3 <= e <= 4:
        dec = max(n - 1 - e, 0)
        s = f"{x:.{dec}f}"
        return s
    m = x / 10**e
    return f"{m:.{n-1}f}" + r"\times10^{" + str(e) + "}"


def cx(z, n=3):
    re_, im = z.real, z.imag
    sign = "+" if im >= 0 else "-"
    return f"{g(re_, n)}{sign}j{g(abs(im), n)}"


def pol(z, n=3):
    return g(abs(z), n) + r"\angle " + f"{math.degrees(math.atan2(z.imag, z.real)):.1f}" + r"^\circ"


def _newid(base):
    i = 1
    while f"{base}-{i:02d}" in _ids:
        i += 1
    qid = f"{base}-{i:02d}"
    _ids.add(qid)
    return qid


def _check_common(section, difficulty):
    assert section in SECTION_TITLES, section
    assert difficulty in ("basic", "intermediate", "exam", "harder"), difficulty


def MC(section, archetype, difficulty, source, prompt, choices, answer, why, hints, solution,
       qtype="mc", group=None):
    _check_common(section, difficulty)
    assert len(choices) == len(why) and 0 <= answer < len(choices), prompt[:60]
    assert len(hints) == 2
    qid = _newid(section)
    QUESTIONS.append(dict(id=qid, group=group or qid, section=section, chapter=CHAPTER[section],
                          archetype=archetype, difficulty=difficulty, source=source, type=qtype,
                          prompt=prompt, choices=choices, answer=answer, why=why,
                          hints=hints, solution=solution))
    return qid


def NUM(section, archetype, difficulty, source, prompt, parts, hints, solution, group=None,
        qtype=None):
    """parts: list of (label, value, unit[, abstol])"""
    _check_common(section, difficulty)
    assert len(hints) == 2
    P = []
    for p in parts:
        label, val, unit = p[0], p[1], p[2]
        abstol = p[3] if len(p) > 3 else 0.0
        val = float(val)
        assert math.isfinite(val), (prompt[:60], label)
        P.append(dict(label=label, answer=val, unit=unit, abstol=abstol))
    qid = _newid(section)
    QUESTIONS.append(dict(id=qid, group=group or qid, section=section, chapter=CHAPTER[section],
                          archetype=archetype, difficulty=difficulty, source=source,
                          type=qtype or ("multi" if len(P) > 1 else "numeric"),
                          prompt=prompt, parts=P, hints=hints, solution=solution))
    return qid


def variants(base_group, plist, fn):
    """Call fn(params, group) for each parameter set; all share one group id."""
    for p in plist:
        fn(p, base_group)


def deg(z):
    return math.degrees(math.atan2(z.imag, z.real))


def deg360(z):
    d = deg(z)
    return d + 360 if d < 0 else d


ANG = 1.0  # absolute tolerance for angles in degrees


def latex_lint():
    """Very small sanity check: balanced $ and braces in every string field."""
    bad = []
    for q in QUESTIONS:
        fields = [q["prompt"], q["solution"]] + q["hints"] + q.get("choices", []) + q.get("why", [])
        for f in fields:
            if f.count("$") % 2:
                bad.append((q["id"], "odd $", f[:70]))
            for seg in re.findall(r"\$(.+?)\$", f, flags=re.S):
                if seg.count("{") != seg.count("}"):
                    bad.append((q["id"], "brace", seg[:70]))
    return bad


_MATH_SPLIT = re.compile(r"(\$\$.*?\$\$|\$[^$]*\$)", re.S)
_BARE_NUM = re.compile(r"(?<![\w.])(-?\d+(?:\.\d+)?\\times10\^\{-?\d+\})")
_BARE_CMD = re.compile(r"\\(frac|sqrt|Omega|lambda|theta|times|infty|pi|mu|varepsilon|epsilon|omega|beta|alpha|Gamma|angle|circ|tilde|hat)\b")


_BARE_CX = re.compile(r"(?<![\w.])(-?\d+(?:\.\d+)?(?:\\times10\^\{-?\d+\})?[+-]j\d+(?:\.\d+)?(?:\\times10\^\{-?\d+\})?)")
_BARE_POL = re.compile(r"(?<![\w.])(-?\d+(?:\.\d+)?(?:\\times10\^\{-?\d+\})?\\angle\s*-?\d+(?:\.\d+)?\^\\circ)")


def _wrap_one(f):
    parts = _MATH_SPLIT.split(f)
    for i in range(0, len(parts), 2):
        parts[i] = _BARE_POL.sub(r"$\1$", parts[i])
        parts[i] = _BARE_CX.sub(lambda m: "$" + m.group(1) + "$" if "times" in m.group(1) else m.group(1), parts[i])
    parts = _MATH_SPLIT.split("".join(parts))
    for i in range(0, len(parts), 2):       # even pieces are outside math
        t = _BARE_NUM.sub(r"$\1$", parts[i])
        t = re.sub(r"(?<!\$)\\infty", r"$\\infty$", t)
        parts[i] = t
    return "".join(parts)


def wrap_bare_tex():
    """Numbers formatted by g() as 1.00\\times10^{9} need $...$ when a template put them in plain text."""
    n = 0
    for q in QUESTIONS:
        for key in ("prompt", "solution"):
            new = _wrap_one(q[key]); n += new != q[key]; q[key] = new
        for key in ("hints", "choices", "why"):
            if key in q:
                new = [_wrap_one(x) for x in q[key]]; n += sum(a != b for a, b in zip(new, q[key])); q[key] = new
    return n


def bare_tex_left():
    bad = []
    for q in QUESTIONS:
        for f in [q["prompt"], q["solution"]] + q["hints"] + q.get("choices", []) + q.get("why", []):
            parts = _MATH_SPLIT.split(f)
            for i in range(0, len(parts), 2):
                m = _BARE_CMD.search(parts[i])
                if m:
                    bad.append((q["id"], parts[i][max(0, m.start() - 30): m.end() + 20]))
    return bad
