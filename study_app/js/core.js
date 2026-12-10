/* core: storage, helpers, math rendering, number parsing, grading */
"use strict";
const App = { views: {} };
const KEY = "emag386.v1";
const Q = window.BANK.questions;
const QBYID = Object.fromEntries(Q.map(q => [q.id, q]));
const GROUPS = {};
Q.forEach(q => (GROUPS[q.group] = GROUPS[q.group] || []).push(q));
const SECT = window.BANK.meta.sections;
const WEIGHT = window.BANK.meta.weight;
const SECTION_IDS = Object.keys(SECT);
const CHAPTER_OF = s => s.split("-")[0];
const CHAPTER_NAME = { "5": "Ch5 Magnetostatics", "6": "Ch6 Time-varying", "1": "Ch1 Waves & phasors", "7": "7-1 Time-harmonic", "2": "Ch2 Transmission lines" };
const CHAPTER_ORDER = ["5", "6", "1", "7", "2"];

/* ---------------- state ---------------- */
function loadState() {
  let s = {};
  try { s = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { s = {}; }
  return Object.assign({ attempts: {}, flags: {}, flash: {}, mocks: [], learn: {}, theme: null }, s);
}
App.state = loadState();
App.save = function () { try { localStorage.setItem(KEY, JSON.stringify(App.state)); } catch (e) { /* storage full or disabled */ } };

App.record = function (qid, correct) {
  const a = App.state.attempts[qid] || { n: 0, c: 0, last: null, lastOk: null };
  a.n += 1; if (correct) a.c += 1; a.last = Date.now(); a.lastOk = !!correct;
  App.state.attempts[qid] = a; App.save();
};

App.sectionStats = function (sec) {
  const qs = Q.filter(q => q.section === sec);
  let n = 0, c = 0, seen = 0, lastOkN = 0;
  qs.forEach(q => { const a = App.state.attempts[q.id]; if (a) { n += a.n; c += a.c; seen += 1; if (a.lastOk) lastOkN += 1; } });
  return { total: qs.length, seen, n, c, acc: n ? c / n : null, recent: seen ? lastOkN / seen : null };
};

/* ---------------- dom helpers ---------------- */
function h(tag, attrs, ...kids) {
  const el = document.createElement(tag);
  if (attrs) for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") el.className = v;
    else if (k === "html") el.innerHTML = v;
    else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
    else if (v !== null && v !== undefined && v !== false) el.setAttribute(k, v === true ? "" : v);
  }
  for (const k of kids.flat()) if (k !== null && k !== undefined && k !== false) el.append(k.nodeType ? k : document.createTextNode(String(k)));
  return el;
}
function esc(s) { return String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])); }
function toast(msg) { const t = h("div", { class: "toast" }, msg); document.body.append(t); setTimeout(() => t.remove(), 1800); }
function shuffle(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function pick(a) { return a[Math.floor(Math.random() * a.length)]; }

/* ---------------- math rendering ---------------- */
App.renderMath = function (el) {
  if (!window.renderMathInElement) return;
  renderMathInElement(el, {
    delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }],
    throwOnError: false, strict: "ignore", trust: false,
  });
};
/* text that may contain $..$ math -> element */
function mathSpan(text, tag) { const el = h(tag || "span", { html: esc(text) }); App.renderMath(el); return el; }

/* ---------------- number parsing ---------------- */
/* accepts 1.66, -3e-4, 2.5×10^-3, 2.5*10^(-3), 1/3, pi/4, sqrt(2), 3e8/(2*pi), 45° */
App.parseNumber = function (str) {
  if (str === null || str === undefined) return NaN;
  let s = String(str).trim().toLowerCase();
  if (!s) return NaN;
  s = s.replace(/[°º]/g, "").replace(/−/g, "-").replace(/×|·/g, "*").replace(/,/g, "").replace(/\s+/g, "");
  s = s.replace(/π/g, "pi").replace(/√/g, "sqrt");
  let i = 0;
  const peek = () => s[i];
  function num() {
    const m = /^(\d+\.?\d*|\.\d+)(e[+-]?\d+)?/.exec(s.slice(i));
    if (!m) throw 0; i += m[0].length; return parseFloat(m[0]);
  }
  function atom() {
    if (peek() === "(") { i++; const v = expr(); if (peek() !== ")") throw 0; i++; return v; }
    if (s.startsWith("pi", i)) { i += 2; return Math.PI; }
    for (const f of ["sqrt", "sin", "cos", "tan", "ln", "log", "exp"]) {
      if (s.startsWith(f + "(", i)) {
        i += f.length; const v = atom();
        return { sqrt: Math.sqrt, sin: Math.sin, cos: Math.cos, tan: Math.tan, ln: Math.log, log: Math.log10, exp: Math.exp }[f](v);
      }
    }
    return num();
  }
  function power() { let b = atom(); if (peek() === "^") { i++; const e = unary(); b = Math.pow(b, e); } return b; }
  function unary() { if (peek() === "-") { i++; return -unary(); } if (peek() === "+") { i++; return unary(); } return power(); }
  function term() { let v = unary(); while (peek() === "*" || peek() === "/") { const op = s[i++]; const r = unary(); v = op === "*" ? v * r : v / r; } return v; }
  function expr() { let v = term(); while (peek() === "+" || peek() === "-") { const op = s[i++]; const r = term(); v = op === "+" ? v + r : v - r; } return v; }
  try { const v = expr(); if (i !== s.length) return NaN; return v; } catch (e) { return NaN; }
};

/* ---------------- grading ---------------- */
App.TOL = 0.02; // ±2 % relative
App.gradePart = function (part, input) {
  const x = App.parseNumber(input);
  if (!isFinite(x)) return { ok: false, parsed: false };
  const a = part.answer;
  if (part.unit === "°") {
    const d = Math.abs(((x - a) % 360 + 540) % 360 - 180);
    return { ok: d <= Math.max(part.abstol || 0, 1.0) || d <= App.TOL * Math.abs(a), parsed: true, x };
  }
  const tol = Math.max(App.TOL * Math.abs(a), part.abstol || 0, 1e-300);
  return { ok: Math.abs(x - a) <= tol, parsed: true, x };
};

/* number formatting for answers */
function fmtNum(x, sig) {
  sig = sig || 4;
  if (x === 0) return "0";
  const ax = Math.abs(x);
  if (ax >= 1e-3 && ax < 1e5) return String(parseFloat(x.toPrecision(sig)));
  const e = Math.floor(Math.log10(ax)); const m = x / Math.pow(10, e);
  return parseFloat(m.toPrecision(sig)) + "×10^" + e;
}
function fmtTex(x, sig) {
  const s = fmtNum(x, sig);
  return s.includes("×10^") ? s.replace(/×10\^(-?\d+)/, "\\times10^{$1}") : s;
}

/* choose questions */
App.isMC = q => q.type === "mc" || q.type === "error" || q.type === "setup";
App.siblings = q => (GROUPS[q.group] || [q]).filter(x => x.id !== q.id);

/* weak-spot ranking: weight x (1 - accuracy), unseen sections count as 50 % */
App.weakSections = function () {
  return SECTION_IDS.map(s => {
    const st = App.sectionStats(s);
    const acc = st.acc === null ? 0.5 : st.acc;
    const cover = st.seen / st.total;
    return { s, score: (WEIGHT[s] || 1) * ((1 - acc) + 0.3 * (1 - cover)), acc, st };
  }).sort((a, b) => b.score - a.score);
};
