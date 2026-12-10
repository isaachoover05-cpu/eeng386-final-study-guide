/* Timed mock exam in the midterm format, scored per topic */
"use strict";
App.views.mock = function (root) {
  const B = window.BANK;
  if (App.mockRun && !App.mockRun.finished) return run(App.mockRun);
  root.append(h("h1", null, "Mock exam"));
  root.append(h("div", { class: "panel" },
    h("p", null, "This copies the midterm's layout: Q1–Q5 multiple choice at 6 pts each, then free response Q6 (5+5), Q7 (10), Q8 (15+5), Q9 (10+10+10), plus a 12-pt bonus Q10. The total is 112, scored out of 100 and capped, just as the professor said. You get no feedback until you submit. Have the equation sheet handy."),
    h("p", { class: "muted small" }, "Free response is graded by the final numbers only (±2 %), with points split evenly across a question's parts. The real exam also gives credit for the Procedure, so write your steps on paper as you go.")));
  const list = h("div", { class: "row" });
  B.mocks.forEach((m, k) => list.append(h("div", { class: "panel col" }, h("h2", null, m.name), h("p", { class: "small muted" }, "Points by chapter: " + Object.entries(m.by_chapter).map(([c, v]) => `${c === "7" ? "7-1" : "Ch" + c} ${v}`).join(", ")),
    h("button", { class: "btn primary", "data-mock": k, onclick: () => start(m.name, m.slots.map(s => ({ label: s.label, points: s.points, qid: s.qid })), m.minutes) }, "Start (110 min)"),
    h("a", { class: "btn ghost small", href: "#/mock", onclick: e => { e.preventDefault(); start(m.name + " (untimed)", m.slots.map(s => ({ label: s.label, points: s.points, qid: s.qid })), 0); } }, "untimed"))));
  list.append(h("div", { class: "panel col" }, h("h2", null, "Random mock"), h("p", { class: "small muted" }, "Draws each slot at random from a pool with the same topic and archetype, so every attempt is new."),
    h("button", { class: "btn primary", id: "randomMock", onclick: () => start("Random mock", B.blueprint.slots.map(s => ({ label: s.label, points: s.points, qid: pick(s.pool) })), B.blueprint.minutes) }, "Start (110 min)")));
  root.append(list);
  if (App.state.mocks.length) root.append(h("p", null, h("a", { href: "#/dash" }, "See your mock history on the dashboard →")));

  function start(name, slots, minutes) {
    App.mockRun = { name, slots, minutes, t0: Date.now(), finished: false, answers: {} };
    root.innerHTML = ""; run(App.mockRun);
  }

  function run(R) {
    root.innerHTML = "";
    const timer = h("span", { class: "timer", id: "mockTimer" }, "");
    const nav = h("div", { class: "mocknav" });
    const submitB = h("button", { class: "btn primary", id: "submitMock" }, "Submit exam");
    root.append(h("div", { class: "panel row", style: "align-items:center;position:sticky;top:52px;z-index:5" }, h("b", { style: "flex:1" }, R.name), nav, R.minutes ? timer : h("span", { class: "muted small" }, "untimed"), submitB));
    const cards = R.slots.map(s => {
      const q = QBYID[s.qid];
      const c = QCard(q, { mode: "exam", label: s.label, points: s.points, onChange: () => markDone() });
      c.id = "slot-" + s.label.replace(/\W/g, "");
      root.append(c);
      nav.append(h("a", { href: "#/mock", onclick: e => { e.preventDefault(); c.scrollIntoView({ behavior: "smooth" }); } }, s.label.replace(" (bonus)", "★")));
      return c;
    });
    let restoring = false;
    function markDone() {
      if (restoring) return;
      cards.forEach((c, k) => {
        nav.children[k].classList.toggle("done", c.grade().answered);
        R.answers[k] = { sel: c._state.sel, vals: c._state.inputs.map(x => x.value) };
      });
    }
    // restore answers when coming back to a running mock (markDone is muted so it can't overwrite them)
    restoring = true;
    cards.forEach((c, k) => {
      const a = R.answers[k]; if (!a) return;
      if (a.sel !== null && a.sel !== undefined) { const li = c.querySelector(`li[data-ci="${a.sel}"]`); if (li) li.click(); }
      (a.vals || []).forEach((v, i) => { if (c._state.inputs[i]) c._state.inputs[i].value = v; });
    });
    restoring = false;
    markDone();
    let iv = null;
    if (R.minutes) {
      const tick = () => {
        const left = R.minutes * 60 - (Date.now() - R.t0) / 1000;
        if (left <= 0) { timer.textContent = "0:00"; clearInterval(iv); finish(true); return; }
        const m = Math.floor(left / 60), s = Math.floor(left % 60);
        timer.textContent = `${m}:${String(s).padStart(2, "0")}`; timer.classList.toggle("low", left < 600);
      };
      tick(); iv = setInterval(tick, 1000); App.cleanup = () => clearInterval(iv);
    }
    submitB.onclick = () => { if (confirm("Submit and grade the exam?")) finish(false); };

    function finish(timeUp) {
      if (iv) clearInterval(iv);
      R.finished = true;
      let score = 0, total = 0, base = 0;
      const byCh = {}, bySec = {};
      cards.forEach((c, k) => {
        const s = R.slots[k], q = c._q, g = c.grade();
        const pts = s.points * g.frac;
        score += pts; total += s.points; if (!/bonus/.test(s.label)) base += s.points;
        const ch = q.section === "7-1" ? "7" : CHAPTER_OF(q.section);
        byCh[ch] = byCh[ch] || [0, 0]; byCh[ch][0] += pts; byCh[ch][1] += s.points;
        bySec[q.section] = bySec[q.section] || [0, 0]; bySec[q.section][0] += pts; bySec[q.section][1] += s.points;
        App.record(q.id, g.ok);
        c.reveal();
        c.querySelector(".qmeta").append(h("span", { class: g.ok ? "chip ok" : "chip no" }, `${pts.toFixed(1)} / ${s.points}`));
      });
      const capped = Math.min(score, 100);
      App.state.mocks.push({ date: Date.now(), name: R.name, score: capped, raw: score, total: 100, byCh, bySec });
      App.save();
      const rep = h("div", { class: "panel", id: "mockReport" },
        h("h2", null, (timeUp ? "Time's up. " : "") + `Score: ${score.toFixed(1)} / ${base} (${capped.toFixed(1)}% after the 100 % cap)`),
        h("table", null, h("tr", null, h("th", null, "Topic"), h("th", null, "Points"), h("th", null, "%")),
          ...["5", "6", "1", "7", "2"].filter(c => byCh[c]).map(c => h("tr", null, h("td", null, CHAPTER_NAME[c]), h("td", null, `${byCh[c][0].toFixed(1)} / ${byCh[c][1]}`), h("td", null, Math.round(100 * byCh[c][0] / byCh[c][1]) + "%")))),
        h("p", { class: "small" }, "By section: ", ...Object.entries(bySec).map(([s, v]) => h("span", { class: "chip" }, `${s}: ${v[0].toFixed(1)}/${v[1]}`))),
        h("p", { class: "small muted" }, "Every answer is revealed below with its solution. Topics under 60 % should get the most time in tomorrow's plan (08_study_plan.md)."),
        h("div", { class: "qactions" }, h("a", { class: "btn primary", href: "#/practice/weak" }, "Study my weak spots"), h("a", { class: "btn", href: "#/mock", id: "backMocks", onclick: e => { e.preventDefault(); App.mockRun = null; App.route(); } }, "Back to mocks")));
      root.insertBefore(rep, root.children[1]);
      submitB.disabled = true; timer.textContent = "done";
      window.scrollTo(0, 0);
    }
  }
};
