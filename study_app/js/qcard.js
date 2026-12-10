/* Question card used by Practice, Learn quizzes and Mock exams. */
"use strict";
const LETTERS = "ABCDEFG";

function diffChip(d) { return h("span", { class: "chip " + d }, d === "exam" ? "exam-level" : d === "harder" ? "harder than exam" : d); }
function typeName(t) { return { mc: "concept MC", error: "find the error", setup: "set-up only", numeric: "quick numeric", multi: "multi-part" }[t] || t; }

/**
 * opts.mode: "practice" (instant check, hints, flag, new numbers) | "exam" (no feedback until graded)
 * opts.onResult(ok, q), opts.onSwap(q2), opts.label, opts.points, opts.shuffle
 */
function QCard(q, opts) {
  opts = opts || {};
  const mode = opts.mode || "practice";
  const card = h("div", { class: "qcard", "data-qid": q.id, "data-type": q.type });
  const st = { sel: null, inputs: [], graded: false, hint: 0 };
  card._state = st; card._q = q;

  const meta = h("div", { class: "qmeta" },
    opts.label ? h("b", null, opts.label + (opts.points ? ` (${opts.points} pts)` : "") + "  ") : null,
    h("span", { class: "chip" }, q.section + " " + SECT[q.section]),
    mode === "practice" ? diffChip(q.difficulty) : null,
    mode === "practice" ? h("span", { class: "chip" }, typeName(q.type)) : null,
    mode === "practice" ? h("span", { class: "chip", title: "source / model" }, q.source) : null);
  card.append(meta, mathSpan(q.prompt, "div"));
  card.lastChild.classList.add("qprompt");

  let order = null, choiceEls = [];
  if (App.isMC(q)) {
    order = q.choices.map((_, i) => i);
    if (opts.shuffle) order = shuffle(order);
    const ul = h("ul", { class: "choices" });
    order.forEach((ci, k) => {
      const li = h("li", { "data-ci": ci, role: "button", tabindex: "0" }, h("span", { class: "lab" }, LETTERS[k] + "."), h("span", null, mathSpan(q.choices[ci]), h("span", { class: "why step-hidden" })));
      li.addEventListener("click", () => { if (st.graded && mode === "practice") return; st.sel = ci; choiceEls.forEach(e => e.classList.toggle("sel", e === li)); if (opts.onChange) opts.onChange(); });
      li.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); li.click(); } });
      choiceEls.push(li); ul.append(li);
    });
    card.append(ul);
  } else {
    const grid = h("div", { class: "parts" });
    q.parts.forEach((p, i) => {
      const inp = h("input", { type: "text", "aria-label": p.label, placeholder: p.unit === "°" ? "degrees" : (p.unit ? "in " + p.unit : "number"), "data-part": i, autocomplete: "off" });
      inp.addEventListener("keydown", e => { if (e.key === "Enter" && mode === "practice") check(); });
      inp.addEventListener("input", () => { if (opts.onChange) opts.onChange(); });
      st.inputs.push(inp);
      const res = h("span", { class: "res" });
      grid.append(h("label", null, mathSpan(p.label.replace(/_([A-Za-z0-9]+)/g, "_$1"), "span"), p.unit ? h("span", { class: "muted small" }, " [" + p.unit + "]") : null),
        h("div", null, inp, " ", res));
    });
    card.append(grid);
    if (mode === "practice") card.append(h("div", { class: "muted small" }, "Type a number, or an expression such as 2.5e-3, 3*10^8, 1/3, pi/4 or sqrt(2). Use SI units. Grading accepts ±2 %, and angles within ±1°."));
  }

  const hintBox = h("div");
  const solBox = h("div");
  card.append(hintBox, solBox);

  function showSolution() {
    solBox.innerHTML = "";
    const sb = h("div", { class: "solbox" }, h("b", null, "Solution. "), mathSpan(q.solution));
    if (!App.isMC(q)) sb.append(h("div", { class: "small" }, "Answers: ", ...q.parts.map((p, i) => mathSpan(`${i ? "; " : ""}${p.label} = $${fmtTex(p.answer)}$ ${p.unit || ""}`))));
    solBox.append(sb);
  }
  function showHint() {
    if (st.hint < q.hints.length) {
      hintBox.append(h("div", { class: "hintbox" }, h("b", null, `Hint ${st.hint + 1}. `), mathSpan(q.hints[st.hint])));
      st.hint += 1;
      if (hintBtn) hintBtn.textContent = st.hint < q.hints.length ? `Hint ${st.hint + 1}` : "Full solution";
    } else { showSolution(); if (hintBtn) hintBtn.disabled = true; }
  }

  /* grade: returns {ok, frac} ; frac = fraction of parts right */
  function grade() {
    if (App.isMC(q)) {
      const ok = st.sel === q.answer;
      return { ok, frac: ok ? 1 : 0, answered: st.sel !== null };
    }
    let right = 0, answered = 0;
    q.parts.forEach((p, i) => { const r = App.gradePart(p, st.inputs[i].value); if (r.ok) right++; if (st.inputs[i].value.trim()) answered++; });
    return { ok: right === q.parts.length, frac: right / q.parts.length, answered: answered > 0 };
  }
  function reveal() {
    st.graded = true;
    if (App.isMC(q)) {
      choiceEls.forEach(li => {
        const ci = +li.dataset.ci;
        li.classList.toggle("right", ci === q.answer);
        li.classList.toggle("wrong", ci === st.sel && ci !== q.answer);
        const w = li.querySelector(".why"); w.classList.remove("step-hidden"); w.innerHTML = ""; w.append(mathSpan(q.why[ci]));
      });
    } else {
      q.parts.forEach((p, i) => {
        const r = App.gradePart(p, st.inputs[i].value);
        const res = st.inputs[i].parentNode.querySelector(".res"); res.innerHTML = "";
        res.append(r.ok ? h("span", { class: "ok" }, "✓ ") : h("span", { class: "no" }, r.parsed ? "✗ " : "✗ (no number) "),
          mathSpan(`correct: $${fmtTex(p.answer)}$ ${p.unit || ""}`));
      });
    }
    showSolution();
  }
  function check() {
    const g = grade();
    if (!g.answered) { toast("Answer first (or use a hint)."); return; }
    reveal();
    App.record(q.id, g.ok);
    if (checkBtn) checkBtn.disabled = true;
    if (opts.onResult) opts.onResult(g.ok, q, g.frac);
  }

  let checkBtn = null, hintBtn = null;
  if (mode === "practice") {
    checkBtn = h("button", { class: "btn primary", onclick: check }, "Check");
    hintBtn = h("button", { class: "btn", onclick: showHint }, "Hint 1");
    const flagBtn = h("button", { class: "btn" + (App.state.flags[q.id] ? " flagged" : ""), title: "Flag for review" }, App.state.flags[q.id] ? "⚑ Flagged" : "⚐ Flag");
    flagBtn.addEventListener("click", () => {
      if (App.state.flags[q.id]) delete App.state.flags[q.id]; else App.state.flags[q.id] = Date.now();
      App.save(); flagBtn.classList.toggle("flagged", !!App.state.flags[q.id]); flagBtn.textContent = App.state.flags[q.id] ? "⚑ Flagged" : "⚐ Flag";
    });
    const acts = h("div", { class: "qactions" }, checkBtn, hintBtn, flagBtn);
    const sib = App.siblings(q);
    if (sib.length && opts.onSwap) acts.append(h("button", { class: "btn", title: "Same problem, different numbers", onclick: () => opts.onSwap(pick(sib)) }, "↻ New numbers"));
    if (opts.extraActions) opts.extraActions.forEach(b => acts.append(b));
    card.append(acts);
  }
  card.grade = grade; card.reveal = reveal; card.check = check; card.showHint = showHint;
  return card;
}
