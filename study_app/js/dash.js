/* Dashboard: progress overview + "study my weak spots" */
"use strict";
App.views.dash = function (root) {
  const S = App.state;
  const attempted = Object.keys(S.attempts).length;
  const totalTries = Object.values(S.attempts).reduce((a, b) => a + b.n, 0);
  const totalRight = Object.values(S.attempts).reduce((a, b) => a + b.c, 0);
  let wsum = 0, wacc = 0;
  SECTION_IDS.forEach(s => { const st = App.sectionStats(s); const w = WEIGHT[s] || 1; wsum += w; wacc += w * (st.acc === null ? 0 : st.acc) * Math.min(1, st.seen / 5); });
  const readiness = Math.round(100 * wacc / wsum);
  const due = window.FlashApp ? FlashApp.dueCount() : 0;
  const lastMock = S.mocks.length ? S.mocks[S.mocks.length - 1] : null;

  root.append(h("h1", null, "Dashboard"));
  root.append(h("div", { class: "panel" },
    h("div", { class: "kpis" },
      h("div", { class: "kpi" }, h("b", { id: "kpi-ready" }, readiness + "%"), "weighted readiness", h("div", { class: "muted small" }, "accuracy × exam weight, discounted until you have tried 5 questions in a section")),
      h("div", { class: "kpi" }, h("b", null, attempted + " / " + Q.length), "questions tried"),
      h("div", { class: "kpi" }, h("b", null, totalTries ? Math.round(100 * totalRight / totalTries) + "%" : "–"), "overall accuracy"),
      h("div", { class: "kpi" }, h("b", null, String(due)), "flashcards due"),
      h("div", { class: "kpi" }, h("b", null, lastMock ? Math.round(Math.min(100, lastMock.score)) + "%" : "–"), lastMock ? "last mock (" + lastMock.name + ")" : "no mock yet")),
    h("div", { class: "qactions" },
      h("button", { class: "btn primary", id: "weakBtn", onclick: () => { location.hash = "#/practice/weak"; } }, "▶ Study my weak spots"),
      h("a", { class: "btn", href: "#/mock" }, "Take a timed mock"),
      h("a", { class: "btn", href: "#/flash" }, "Review flashcards"),
      h("a", { class: "btn", href: "#/practice/flagged" }, "Flagged (" + Object.keys(S.flags).length + ")"))));

  const weak = App.weakSections().slice(0, 5);
  root.append(h("div", { class: "panel" }, h("h2", null, "Weakest sections, weighted by exam points"),
    h("ol", null, ...weak.map(w => h("li", null, h("a", { href: "#/learn/" + w.s }, w.s + " " + SECT[w.s]), " — ",
      w.st.n ? `${Math.round(100 * w.acc)}% over ${w.st.n} tries` : "not started", h("span", { class: "muted small" }, `  (exam weight ≈ ${WEIGHT[w.s]} pts)`))))));

  const bars = h("div", { class: "bars" });
  CHAPTER_ORDER.forEach(ch => {
    bars.append(h("h3", null, CHAPTER_NAME[ch]));
    SECTION_IDS.filter(s => CHAPTER_OF(s) === ch).forEach(s => {
      const st = App.sectionStats(s);
      const pct = st.acc === null ? 0 : Math.round(100 * st.acc);
      const color = st.acc === null ? "var(--line)" : pct >= 80 ? "var(--good)" : pct >= 60 ? "var(--warn)" : "var(--bad)";
      bars.append(h("div", { class: "bar", "data-sec": s },
        h("a", { href: "#/practice/sec/" + s, title: SECT[s] }, s + " " + SECT[s].slice(0, 18)),
        h("div", { class: "track", title: `${st.seen}/${st.total} seen` }, h("i", { style: `width:${st.acc === null ? 0 : Math.max(4, pct)}%;background:${color}` })),
        h("span", { class: "small muted" }, st.acc === null ? `0/${st.total}` : `${pct}% · ${st.seen}/${st.total}`)));
    });
  });
  root.append(h("div", { class: "panel" }, h("h2", null, "Progress by section"), bars));

  if (S.mocks.length) {
    root.append(h("div", { class: "panel" }, h("h2", null, "Mock exam history"),
      h("table", null, h("tr", null, h("th", null, "Date"), h("th", null, "Mock"), h("th", null, "Score"), h("th", null, "Ch5"), h("th", null, "Ch6"), h("th", null, "Ch1"), h("th", null, "7-1"), h("th", null, "Ch2")),
        ...S.mocks.slice(-10).reverse().map(m => h("tr", null, h("td", null, new Date(m.date).toLocaleString()), h("td", null, m.name), h("td", null, `${m.score.toFixed(1)} / ${m.total}`),
          ...["5", "6", "1", "7", "2"].map(c => h("td", null, m.byCh && m.byCh[c] ? `${m.byCh[c][0].toFixed(0)}/${m.byCh[c][1]}` : "–")))))));
  }
  root.append(h("div", { class: "panel small muted" }, "Progress is saved in this browser's localStorage. ",
    h("button", { class: "btn small", onclick: () => { if (confirm("Erase all saved progress (attempts, flags, flashcards, mocks)?")) { const t = App.state.theme; localStorage.removeItem(KEY); App.state = loadState(); App.state.theme = t; App.save(); App.route(); } } }, "Reset progress")));
};
