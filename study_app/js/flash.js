/* Spaced-repetition flashcards (SM-2 style scheduling) */
"use strict";
const FlashApp = {
  cards: window.FLASH || [],
  rec(id) { return App.state.flash[id] || { ef: 2.5, ivl: 0, reps: 0, due: 0, lapses: 0 }; },
  dueCount(filter) { const now = Date.now(); return this.cards.filter(c => (!filter || filter(c)) && this.rec(c.id).due <= now).length; },
  /* quality: 0 again, 3 hard, 4 good, 5 easy */
  grade(id, qual) {
    const r = Object.assign({}, this.rec(id));
    const DAY = 864e5;
    if (qual < 3) { r.reps = 0; r.lapses += 1; r.ivl = 0; r.due = Date.now() + 60e3; }   // see again in a minute
    else {
      r.reps += 1;
      // exam is days away: compress intervals (minutes -> hours -> days)
      r.ivl = r.reps === 1 ? (qual === 5 ? 1 : 0.25) : r.reps === 2 ? (qual === 5 ? 3 : 1) : Math.round(r.ivl * r.ef * 10) / 10;
      r.ef = Math.max(1.3, r.ef + (0.1 - (5 - qual) * (0.08 + (5 - qual) * 0.02)));
      r.due = Date.now() + r.ivl * DAY;
    }
    App.state.flash[id] = r; App.save(); return r;
  },
};
window.FlashApp = FlashApp;

App.views.flash = function (root) {
  const F = App.state.fsel = App.state.fsel || { ch: "all" };
  root.append(h("h1", null, "Flashcards"));
  const sel = h("select", { id: "flashCh" }, h("option", { value: "all" }, "All chapters"), ...CHAPTER_ORDER.map(c => h("option", { value: c, selected: F.ch === c }, CHAPTER_NAME[c])));
  const info = h("span", { class: "muted small" });
  const area = h("div");
  root.append(h("div", { class: "panel row", style: "align-items:center" }, sel, info,
    h("span", { class: "muted small", style: "flex:1" }, "Space flips the card. Keys 1–4 grade it: Again, Hard, Good, Easy. Intervals are short (hours to days) because the exam is on Dec 12.")), area);
  const inCh = c => F.ch === "all" || (c.section === "7-1" ? "7" : CHAPTER_OF(c.section)) === F.ch;
  sel.onchange = () => { F.ch = sel.value; App.save(); next(); };
  let cur = null, flipped = false;
  function next() {
    area.innerHTML = ""; flipped = false;
    const now = Date.now();
    const pool = FlashApp.cards.filter(inCh);
    const due = pool.filter(c => FlashApp.rec(c.id).due <= now);
    info.textContent = `${due.length} due · ${pool.length} cards in this deck`;
    if (!due.length) {
      const soon = pool.map(c => FlashApp.rec(c.id).due).sort((a, b) => a - b)[0];
      area.append(h("div", { class: "panel" }, h("h2", null, "All caught up 🎉"), h("p", null, soon ? "Next card is due " + new Date(soon).toLocaleString() + "." : ""),
        h("button", { class: "btn", onclick: () => { pool.forEach(c => { const r = FlashApp.rec(c.id); r.due = 0; App.state.flash[c.id] = r; }); App.save(); next(); } }, "Review this deck again now")));
      cur = null; return;
    }
    // unseen cards are mixed in after the lapsed/due ones
    due.sort((a, b) => FlashApp.rec(a.id).due - FlashApp.rec(b.id).due);
    cur = FlashApp.rec(due[0].id).reps === 0 && FlashApp.rec(due[0].id).lapses === 0 ? pick(due.filter(c => FlashApp.rec(c.id).reps === 0)) || due[0] : due[0];
    const front = h("div", { html: esc(cur.front) });
    const back = h("div", { class: "back step-hidden", html: esc(cur.back) + (cur.note ? "<br><span class='muted small'>" + esc(cur.note) + "</span>" : "") });
    const card = h("div", { class: "panel flashcard", id: "flashCard", onclick: flip }, h("div", { class: "muted small" }, cur.section + " " + (SECT[cur.section] || "")), front, back);
    const btns = h("div", { class: "qactions step-hidden", id: "flashGrades" },
      ...[["Again", 0], ["Hard", 3], ["Good", 4], ["Easy", 5]].map(([t, qv], k) => h("button", { class: "btn" + (qv === 4 ? " primary" : ""), "data-q": qv, onclick: () => { FlashApp.grade(cur.id, qv); next(); } }, `${k + 1} ${t}`)));
    area.append(card, h("div", { class: "qactions" }, h("button", { class: "btn", id: "flipBtn", onclick: flip }, "Flip")), btns);
    App.renderMath(card);
    function flip() { if (flipped) return; flipped = true; back.classList.remove("step-hidden"); btns.classList.remove("step-hidden"); }
  }
  next();
  App.keyHandler = e => {
    if (!cur) return;
    if (e.key === " ") { e.preventDefault(); const b = document.getElementById("flipBtn"); if (b) b.click(); }
    if (flipped && "1234".includes(e.key)) { const b = document.querySelectorAll("#flashGrades button")[+e.key - 1]; if (b) b.click(); }
  };
};
