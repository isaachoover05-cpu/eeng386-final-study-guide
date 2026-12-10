/* Practice mode: filters, one question at a time, hints, flags, new numbers */
"use strict";
App.views.practice = function (root, args) {
  const S = App.state;
  const F = S.pfilter = Object.assign({ secs: SECTION_IDS.slice(), diff: ["basic", "intermediate", "exam", "harder"], types: ["mc", "error", "setup", "numeric", "multi"], only: "all", order: "random", onePerGroup: true }, S.pfilter || {});

  function poolFrom(filter) {
    let pool = Q.filter(q => filter.secs.includes(q.section) && filter.diff.includes(q.difficulty) && filter.types.includes(q.type));
    if (filter.only === "unseen") pool = pool.filter(q => !S.attempts[q.id]);
    if (filter.only === "wrong") pool = pool.filter(q => S.attempts[q.id] && !S.attempts[q.id].lastOk);
    if (filter.only === "flagged") pool = pool.filter(q => S.flags[q.id]);
    if (filter.onePerGroup && filter.only !== "flagged") {
      const seen = {}; pool = shuffle(pool).filter(q => (seen[q.group] ? false : (seen[q.group] = true)));
    }
    if (filter.order === "random") pool = shuffle(pool);
    else pool.sort((a, b) => SECTION_IDS.indexOf(a.section) - SECTION_IDS.indexOf(b.section) || a.id.localeCompare(b.id, undefined, { numeric: true }));
    return pool;
  }

  // ---- entry points
  if (args[0] === "weak") return session(weakQueue(), "Study my weak spots");
  if (args[0] === "flagged") return session(Q.filter(q => S.flags[q.id]), "Flagged questions");
  if (args[0] === "sec" && SECT[args[1]]) return session(poolFrom(Object.assign({}, F, { secs: [args[1]], only: "all", diff: ["basic", "intermediate", "exam", "harder"], types: ["mc", "error", "setup", "numeric", "multi"] })), `Section ${args[1]} ${SECT[args[1]]}`);
  if (args[0] === "q" && QBYID[args[1]]) return session([QBYID[args[1]]], "Question " + args[1]);
  return filters();

  function weakQueue() {
    const ranked = App.weakSections().slice(0, 4).map(w => w.s);
    let out = [];
    ranked.forEach((s, k) => {
      const qs = Q.filter(q => q.section === s && q.difficulty !== "basic");
      const wrong = qs.filter(q => S.attempts[q.id] && !S.attempts[q.id].lastOk);
      const unseen = shuffle(qs.filter(q => !S.attempts[q.id]));
      const seenG = {};
      const pickN = [...shuffle(wrong), ...unseen].filter(q => (seenG[q.group] ? false : (seenG[q.group] = true)));
      out = out.concat(pickN.slice(0, [6, 4, 3, 2][k]));
    });
    return out.length ? out : shuffle(Q).slice(0, 15);
  }

  function filters() {
    root.append(h("h1", null, "Practice"));
    const p = h("div", { class: "panel" });
    const secBox = h("div", { class: "row" });
    CHAPTER_ORDER.forEach(ch => {
      const secs = SECTION_IDS.filter(s => CHAPTER_OF(s) === ch);
      const col = h("div", { class: "col", style: "flex:1 1 180px" });
      const all = h("input", { type: "checkbox", "data-ch": ch });
      all.checked = secs.every(s => F.secs.includes(s));
      all.onchange = () => { secs.forEach(s => { const cb = col.querySelector(`input[data-sec="${s}"]`); cb.checked = all.checked; }); };
      col.append(h("label", { class: "ctl" }, all, " ", h("b", null, CHAPTER_NAME[ch])));
      secs.forEach(s => {
        const cb = h("input", { type: "checkbox", "data-sec": s }); cb.checked = F.secs.includes(s);
        const n = Q.filter(q => q.section === s).length;
        col.append(h("label", { class: "ctl small" }, cb, ` ${s} ${SECT[s]} `, h("span", { class: "muted" }, `(${n})`)));
      });
      secBox.append(col);
    });
    const mkGroup = (name, key, vals, labels) => h("div", { class: "col", style: "flex:1 1 160px" }, h("b", null, name),
      ...vals.map((v, i) => { const cb = h("input", { type: "checkbox", ["data-" + key]: v }); cb.checked = F[key].includes(v); return h("label", { class: "ctl small" }, cb, " " + labels[i]); }));
    const onlySel = h("select", { id: "onlySel" }, ...[["all", "all questions"], ["unseen", "not tried yet"], ["wrong", "wrong last time"], ["flagged", "flagged only"]].map(([v, t]) => h("option", { value: v, selected: F.only === v }, t)));
    const orderSel = h("select", null, ...[["random", "random order"], ["course", "course order"]].map(([v, t]) => h("option", { value: v, selected: F.order === v }, t)));
    const opg = h("input", { type: "checkbox" }); opg.checked = F.onePerGroup;
    const count = h("span", { class: "muted", id: "poolCount" });
    function read() {
      F.secs = [...p.querySelectorAll("input[data-sec]")].filter(x => x.checked).map(x => x.dataset.sec);
      F.diff = [...p.querySelectorAll("input[data-diff]")].filter(x => x.checked).map(x => x.dataset.diff);
      F.types = [...p.querySelectorAll("input[data-types]")].filter(x => x.checked).map(x => x.dataset.types);
      F.only = onlySel.value; F.order = orderSel.value; F.onePerGroup = opg.checked; App.save();
      count.textContent = poolFrom(F).length + " questions match";
    }
    p.append(h("h2", null, "Sections"), secBox,
      h("div", { class: "row" },
        mkGroup("Difficulty", "diff", ["basic", "intermediate", "exam", "harder"], ["basic", "intermediate", "exam-level", "harder than exam"]),
        mkGroup("Type", "types", ["mc", "error", "setup", "numeric", "multi"], ["conceptual MC", "find the error", "set-up only", "quick numeric", "multi-part (exam style)"]),
        h("div", { class: "col", style: "flex:1 1 220px" }, h("b", null, "Show"), h("div", null, onlySel), h("div", { style: "margin-top:6px" }, orderSel),
          h("label", { class: "ctl small" }, opg, " one variant per problem (use ↻ New numbers for the others)"))),
      h("div", { class: "qactions" }, h("button", { class: "btn primary", id: "startPractice", onclick: () => { read(); session(poolFrom(F), "Custom practice"); } }, "Start"), count,
        h("button", { class: "btn", onclick: () => { location.hash = "#/practice/weak"; } }, "Study my weak spots")));
    p.addEventListener("change", read);
    root.append(p);
    read();
  }

  function session(list, title) {
    root.innerHTML = "";
    if (!list.length) { root.append(h("h1", null, title), h("p", null, "No questions match. ", h("a", { href: "#/practice" }, "Change the filters."))); return; }
    let i = 0, right = 0, done = 0;
    const head = h("div", { class: "row", style: "align-items:center" }, h("h1", { style: "flex:1" }, title), h("span", { class: "chip", id: "sessScore" }, ""), h("a", { class: "btn small", href: "#/practice" }, "Filters"));
    const slot = h("div");
    const nav = h("div", { class: "qactions" });
    const prevB = h("button", { class: "btn", onclick: () => { if (i > 0) { i--; show(); } } }, "← Prev");
    const nextB = h("button", { class: "btn primary", id: "nextQ", onclick: () => { if (i < list.length - 1) { i++; show(); } } }, "Next →");
    const pos = h("span", { class: "muted" });
    nav.append(prevB, nextB, pos);
    root.append(head, slot, nav);
    function score() { root.querySelector("#sessScore").textContent = `${right}/${done} right`; }
    function show() {
      slot.innerHTML = "";
      const q = list[i];
      slot.append(QCard(q, {
        mode: "practice", shuffle: true,
        onResult: ok => { done++; if (ok) right++; score(); },
        onSwap: q2 => { list[i] = q2; show(); },
      }));
      pos.textContent = `Question ${i + 1} of ${list.length}`;
      prevB.disabled = i === 0; nextB.disabled = i === list.length - 1;
      window.scrollTo(0, 0);
    }
    score(); show();
    App.keyHandler = e => { if (e.target.tagName === "INPUT") return; if (e.key === "ArrowRight") nextB.click(); if (e.key === "ArrowLeft") prevB.click(); };
  }
};
