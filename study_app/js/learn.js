/* Learn mode: step-by-step reveal of each section + end-of-section quiz */
"use strict";
App.views.learn = function (root, args) {
  const L = window.LEARN;
  const id = args[0] && L.sections[args[0]] ? args[0] : "intro";
  const sec = L.sections[id];
  const wrap = h("div", { class: "learn-wrap" });
  const nav = h("nav", { class: "sidenav", "aria-label": "Sections" });
  let lastCh = null;
  L.order.forEach(k => {
    const ch = k === "intro" || k === "map" ? "" : CHAPTER_OF(k);
    if (ch && ch !== lastCh) { nav.append(h("div", { class: "grp" }, CHAPTER_NAME[ch] || "")); lastCh = ch; }
    const done = App.state.learn[k] && App.state.learn[k].done;
    nav.append(h("a", { href: "#/learn/" + k, class: k === id ? "active" : "" }, (done ? "✓ " : "") + (k === "intro" ? "Read me first" : k === "map" ? "How it all connects" : k + " " + (SECT[k] || ""))));
  });

  const body = h("div", { class: "panel learn-body" });
  body.append(h("h1", null, sec.title));
  if (SECT[id]) body.append(h("p", { class: "muted small" }, `Predicted exam weight ≈ ${WEIGHT[id]} pts. Reveal one step at a time (→ or Space), and predict the next line before you reveal it.`));
  const content = h("div");
  sec.parts.forEach((p, i) => {
    if (i > 0 || sec.parts.length > 1) content.append(h("h2", null, p.title));
    const d = h("div", { html: p.html });
    content.append(d);
  });
  body.append(content);
  App.renderMath(content);

  // steps = top-level blocks; lists are split into their items
  // a step is a group of elements: headings are glued to the block that follows them
  const steps = [];
  let pending = [];
  content.querySelectorAll(":scope > div > *").forEach(el => {
    if (/^H[1-6]$/.test(el.tagName) || el.tagName === "HR") { pending.push(el); return; }
    if ((el.tagName === "UL" || el.tagName === "OL") && el.children.length > 1) Array.from(el.children).forEach((li, i) => { steps.push(i ? [li] : pending.concat([el, li])); if (!i) pending = []; });
    else { steps.push(pending.concat([el])); pending = []; }
  });
  if (pending.length) steps.push(pending);
  const st = App.state.learn[id] = App.state.learn[id] || { seen: 0, done: false, quiz: null };
  let shown = Math.min(Math.max(st.seen || 1, 1), steps.length);
  const bar = h("i", { style: "width:0%" });
  const counter = h("span", { class: "small muted" });
  const nextBtn = h("button", { class: "btn primary", id: "nextStep" }, "Next step →");
  const allBtn = h("button", { class: "btn" }, "Show all");
  const resetBtn = h("button", { class: "btn ghost small" }, "Restart");
  function update(scroll) {
    steps.forEach((grp, i) => {
      const hide = i >= shown;
      grp.forEach(el => el.classList.toggle("step-hidden", hide));   // a list element sits only in its first item's group
      if (!hide && i === shown - 1 && scroll) { const last = grp[grp.length - 1]; last.classList.add("step-new"); last.scrollIntoView({ block: "nearest", behavior: "smooth" }); }
    });
    // hide headings with nothing visible after them
    bar.style.width = (100 * shown / steps.length) + "%";
    counter.textContent = `${shown} / ${steps.length}`;
    nextBtn.disabled = shown >= steps.length;
    st.seen = Math.max(st.seen || 0, shown);
    if (shown >= steps.length) { st.done = true; quizWrap.classList.remove("step-hidden"); }
    App.save();
  }
  nextBtn.onclick = () => { if (shown < steps.length) { shown++; update(true); } };
  allBtn.onclick = () => { shown = steps.length; update(false); };
  resetBtn.onclick = () => { shown = 1; st.seen = 1; update(false); window.scrollTo(0, 0); };
  const stepbar = h("div", { class: "stepbar" }, resetBtn, h("div", { class: "progress" }, bar), counter, allBtn, nextBtn);

  // quiz
  const quizWrap = h("div", { class: "step-hidden", id: "sectionQuiz" });
  if (SECT[id]) {
    quizWrap.append(h("h2", null, "End-of-section quiz"));
    const pool = Q.filter(q => q.section === id);
    const byGroup = {};
    pool.forEach(q => { (byGroup[q.group] = byGroup[q.group] || []).push(q); });
    const reps = Object.values(byGroup).map(g => pick(g));
    const mcs = shuffle(reps.filter(App.isMC)), nums = shuffle(reps.filter(q => !App.isMC(q)));
    let quiz = mcs.slice(0, 2).concat(nums.slice(0, 3));
    if (!quiz.some(q => q.difficulty === "exam")) { const ex = reps.find(q => q.difficulty === "exam" && !quiz.includes(q)); if (ex) quiz[quiz.length - 1] = ex; }
    quiz = quiz.slice(0, 5);
    let score = 0, answered = 0;
    const summary = h("div", { class: "panel small" }, `Quiz: 0 / ${quiz.length}`);
    quiz.forEach((q, i) => quizWrap.append(QCard(q, {
      mode: "practice", label: `Quiz ${i + 1}`, shuffle: true,
      onResult: ok => { answered++; if (ok) score++; summary.textContent = `Quiz: ${score} / ${quiz.length}` + (answered === quiz.length ? (score >= 4 ? " — solid. Move on." : " — review the steps above, then retry from Practice.") : ""); if (answered === quiz.length) { st.quiz = Math.max(st.quiz || 0, score / quiz.length); App.save(); } },
    })));
    quizWrap.append(summary, h("a", { class: "btn", href: "#/practice/sec/" + id }, "More practice on " + id + " →"));
  } else {
    quizWrap.append(h("p", { class: "muted" }, "No quiz for this page. Pick a section on the left."));
  }
  body.append(quizWrap, stepbar);
  wrap.append(nav, body);
  root.append(wrap);
  update(false);
  App.keyHandler = e => { if (e.target.tagName === "INPUT") return; if (e.key === "ArrowRight" || (e.key === " " && !e.target.closest("li[role=button]"))) { e.preventDefault(); nextBtn.click(); } };
};
