/* Visualizations: B-field (wire / loop / solenoid), rotating phasor, traveling vs standing wave, Faraday/Lenz */
"use strict";
const MU0 = 4 * Math.PI * 1e-7;

function cssv(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }
function makeCanvas(w, hgt, id) {
  const c = h("canvas", { class: "viz", width: w, height: hgt, id });
  const dpr = window.devicePixelRatio || 1;
  c.width = w * dpr; c.height = hgt * dpr; c.style.aspectRatio = `${w} / ${hgt}`;
  const ctx = c.getContext("2d"); ctx.scale(dpr, dpr); ctx.W = w; ctx.H = hgt;
  return [c, ctx];
}
function slider(label, min, max, step, val, fmt, oninput, id) {
  const v = h("span", { class: "v" });
  const inp = h("input", { type: "range", min, max, step, value: val, id });
  const upd = () => { v.textContent = fmt(+inp.value); oninput(+inp.value); };
  inp.addEventListener("input", upd);
  const el = h("label", { class: "ctl" }, label, v, inp);
  el.init = () => { v.textContent = fmt(+inp.value); };
  el.input = inp;
  return el;
}
function arrowHead(ctx, x, y, ang, size) {
  ctx.beginPath(); ctx.moveTo(x, y);
  ctx.lineTo(x - size * Math.cos(ang - 0.4), y - size * Math.sin(ang - 0.4));
  ctx.lineTo(x - size * Math.cos(ang + 0.4), y - size * Math.sin(ang + 0.4)); ctx.closePath(); ctx.fill();
}
/* simple plot frame: returns mapping fns */
function plotFrame(ctx, box, xr, yr, xl, yl) {
  const [x0, y0, w, hh] = box;
  const X = x => x0 + (x - xr[0]) / (xr[1] - xr[0]) * w;
  const Y = y => y0 + hh - (y - yr[0]) / (yr[1] - yr[0]) * hh;
  ctx.strokeStyle = cssv("--line"); ctx.lineWidth = 1; ctx.strokeRect(x0, y0, w, hh);
  ctx.fillStyle = cssv("--muted"); ctx.font = "11px system-ui";
  if (yr[0] < 0 && yr[1] > 0) { ctx.beginPath(); ctx.moveTo(x0, Y(0)); ctx.lineTo(x0 + w, Y(0)); ctx.stroke(); }
  ctx.fillText(xl || "", x0 + w - ctx.measureText(xl || "").width, y0 + hh + 13);
  ctx.save(); ctx.translate(x0 - 6, y0 + 4); ctx.fillText(yl || "", 0, -2); ctx.restore();
  return { X, Y };
}
function curve(ctx, f, xr, map, color, width, dash) {
  ctx.strokeStyle = color; ctx.lineWidth = width || 2; ctx.setLineDash(dash || []);
  ctx.beginPath();
  const N = 400;
  for (let i = 0; i <= N; i++) { const x = xr[0] + (xr[1] - xr[0]) * i / N; const y = f(x); const px = map.X(x), py = map.Y(y); i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
  ctx.stroke(); ctx.setLineDash([]);
}

App.views.viz = function (root, args) {
  const tab = ["field", "phasor", "wave", "faraday"].includes(args[0]) ? args[0] : "field";
  root.append(h("h1", null, "Visualize"));
  root.append(h("div", { class: "tabs" },
    h("a", { href: "#/viz/field", class: tab === "field" ? "active" : "" }, "B-field: wire / loop / solenoid"),
    h("a", { href: "#/viz/phasor", class: tab === "phasor" ? "active" : "" }, "Rotating phasor"),
    h("a", { href: "#/viz/wave", class: tab === "wave" ? "active" : "" }, "Traveling vs standing wave"),
    h("a", { href: "#/viz/faraday", class: tab === "faraday" ? "active" : "" }, "Faraday / Lenz"),
    h("a", { href: "#/smith" }, "Smith chart →")));
  ({ field: vizField, phasor: vizPhasor, wave: vizWave, faraday: vizFaraday })[tab](root);
};

/* ======================= 1. B-field ======================= */
function loopSegs(a, z0, M, I) {
  const segs = [];
  for (let k = 0; k < M; k++) {
    const t1 = 2 * Math.PI * k / M, t2 = 2 * Math.PI * (k + 1) / M;
    segs.push([a * Math.cos(t1), a * Math.sin(t1), z0, a * Math.cos(t2), a * Math.sin(t2), z0, I]);
  }
  return segs;
}
/* H at (x,0,z) from straight segments (exact finite-segment formula per segment) */
function Hsegs(segs, x, y, z) {
  let Hx = 0, Hy = 0, Hz = 0;
  for (const s of segs) {
    const [ax, ay, az, bx, by, bz, I] = s;
    const mx = (ax + bx) / 2 - x, my = (ay + by) / 2 - y, mz = (az + bz) / 2 - z;
    const dlx = bx - ax, dly = by - ay, dlz = bz - az;
    // dl x R, R from source to field point = -m
    const Rx = -mx, Ry = -my, Rz = -mz;
    const R2 = Rx * Rx + Ry * Ry + Rz * Rz; const R3 = R2 * Math.sqrt(R2) + 1e-30;
    Hx += I * (dly * Rz - dlz * Ry) / (4 * Math.PI * R3);
    Hy += I * (dlz * Rx - dlx * Rz) / (4 * Math.PI * R3);
    Hz += I * (dlx * Ry - dly * Rx) / (4 * Math.PI * R3);
  }
  return [Hx, Hy, Hz];
}
function vizField(root) {
  const S = App.state.vfield = App.state.vfield || { mode: "wire", I: 10, a: 5, r: 10, la: 0.05, N: 10, len: 0.2 };
  const modeSel = h("select", { id: "fieldMode" }, ...[["wire", "Infinite straight wire (Ampère)"], ["loop", "Circular loop (Biot–Savart)"], ["sol", "Finite solenoid"]].map(([v, t]) => h("option", { value: v, selected: S.mode === v }, t)));
  const [c1, x1] = makeCanvas(460, 420, "fieldCanvas");
  const [c2, x2] = makeCanvas(460, 260, "fieldPlot");
  const read = h("div", { class: "readout", id: "fieldReadout" });
  const ctl = h("div");
  root.append(h("div", { class: "row" }, h("div", { class: "col" }, c1), h("div", { class: "col" }, h("div", { class: "panel" }, modeSel, ctl), c2, read)));
  modeSel.onchange = () => { S.mode = modeSel.value; App.save(); build(); };
  function build() {
    ctl.innerHTML = "";
    const sl = [slider("Current I (A)", 0.5, 50, 0.5, S.I, v => v + " A", v => { S.I = v; draw(); })];
    if (S.mode === "wire") {
      sl.push(slider("Wire radius a (mm)", 1, 20, 1, S.a, v => v + " mm", v => { S.a = v; draw(); }));
      sl.push(slider("Probe distance r (mm)", 0.5, 60, 0.5, S.r, v => v + " mm", v => { S.r = v; draw(); }, "probeR"));
    } else {
      sl.push(slider("Loop radius a (cm)", 1, 10, 0.5, S.la * 100, v => v + " cm", v => { S.la = v / 100; draw(); }));
      if (S.mode === "sol") {
        sl.push(slider("Turns N", 2, 30, 1, S.N, v => String(v), v => { S.N = v; draw(); }));
        sl.push(slider("Length l (cm)", 5, 40, 1, S.len * 100, v => v + " cm", v => { S.len = v / 100; draw(); }));
      }
    }
    sl.forEach(s => { ctl.append(s); s.init(); });
    draw();
  }
  function draw() {
    App.save();
    const ink = cssv("--ink"), acc = cssv("--accent"), mut = cssv("--muted"), good = cssv("--good"), bad = cssv("--bad");
    [x1, x2].forEach(c => { c.clearRect(0, 0, c.W, c.H); });
    if (S.mode === "wire") return drawWire(ink, acc, mut, bad);
    const a = S.la, I = S.I;
    const N = S.mode === "sol" ? S.N : 1, L = S.mode === "sol" ? S.len : 0;
    let segs = [];
    for (let k = 0; k < N; k++) segs = segs.concat(loopSegs(a, N === 1 ? 0 : -L / 2 + L * k / (N - 1), 48, I));
    const span = Math.max(3 * a, L * 0.9 + 1.5 * a);
    const sc = (x1.W / 2 - 20) / span, cx = x1.W / 2, cy = x1.H / 2;
    const P = (x, z) => [cx + x * sc, cy - z * sc];
    // field lines in the x-z plane (traced with RK2 along the unit field direction)
    x1.strokeStyle = acc; x1.lineWidth = 1.2;
    const seeds = [];
    const ns = 9;
    for (let k = 1; k <= ns; k++) seeds.push((-1 + 2 * k / (ns + 1)) * a * 0.95);
    const dirAt = (x, z) => { const Hh = Hsegs(segs, x, 0, z); const m = Math.hypot(Hh[0], Hh[2]) + 1e-30; return [Hh[0] / m, Hh[2] / m]; };
    const step = span / 120;
    seeds.forEach(sx => {
      for (const sgn of [1, -1]) {
        let x = sx, z = 0; x1.beginPath(); x1.moveTo(...P(x, z));
        for (let i = 0; i < 700; i++) {
          const d1 = dirAt(x, z); const xm = x + sgn * d1[0] * step / 2, zm = z + sgn * d1[1] * step / 2;
          const d2 = dirAt(xm, zm); x += sgn * d2[0] * step; z += sgn * d2[1] * step;
          x1.lineTo(...P(x, z));
          if (Math.abs(x) > span * 1.05 || Math.abs(z) > span * 1.05) break;
          if (i > 20 && Math.hypot(x - sx, z) < step * 0.8) break;
        }
        x1.stroke();
      }
    });
    // arrows along the axis direction
    const Hc = Hsegs(segs, 0, 0, 0);
    x1.fillStyle = acc; arrowHead(x1, cx, cy - (Hc[2] > 0 ? 18 : -18), Hc[2] > 0 ? -Math.PI / 2 : Math.PI / 2, 9);
    // conductors: ⊙ at x = +a (current out of page, CCW from +z), ⊗ at x = -a
    for (let k = 0; k < N; k++) {
      const z0 = N === 1 ? 0 : -L / 2 + L * k / (N - 1);
      [[a, "⊙"], [-a, "⊗"]].forEach(([xx, sym]) => { const [px, py] = P(xx, z0); x1.fillStyle = cssv("--chart-bg"); x1.beginPath(); x1.arc(px, py, 6, 0, 7); x1.fill(); x1.fillStyle = bad; x1.font = "13px system-ui"; x1.fillText(sym, px - 6, py + 5); });
    }
    x1.fillStyle = mut; x1.font = "12px system-ui";
    x1.fillText("x–z cross-section; current is counter-clockwise viewed from +z", 8, 16);
    x1.fillText("z ↑ (axis)", cx + 4, 14);
    // on-axis plot: numeric vs formula
    const zr = [-span, span];
    const Hax = z => Hsegs(segs, 0, 0, z)[2];
    const Hform = S.mode === "loop" ? (z => I * a * a / (2 * Math.pow(a * a + z * z, 1.5)))
      : (z => { const n = N / L; const z1 = z + L / 2, z2 = z - L / 2; return n * I / 2 * (z1 / Math.hypot(z1, a) - z2 / Math.hypot(z2, a)); });
    let ymax = 0; for (let i = 0; i <= 200; i++) ymax = Math.max(ymax, Hax(zr[0] + (zr[1] - zr[0]) * i / 200));
    const map = plotFrame(x2, [40, 14, x2.W - 52, x2.H - 40], zr, [0, ymax * 1.15], "z (m)", "H_z on axis (A/m)");
    curve(x2, Hform, zr, map, good, 3);
    curve(x2, Hax, zr, map, acc, 1.5, [5, 4]);
    if (S.mode === "sol") { const ideal = N / L * I; x2.strokeStyle = bad; x2.setLineDash([2, 3]); x2.beginPath(); x2.moveTo(map.X(-L / 2), map.Y(ideal)); x2.lineTo(map.X(L / 2), map.Y(ideal)); x2.stroke(); x2.setLineDash([]); }
    x2.fillStyle = good; x2.fillText("— formula", 50, 28); x2.fillStyle = acc; x2.fillText("- - numeric Biot–Savart", 50, 42);
    if (S.mode === "sol") { x2.fillStyle = bad; x2.fillText("··· ideal μ₀nI/μ₀ = nI", 50, 56); }
    const H0 = Hax(0);
    read.textContent = S.mode === "loop"
      ? `Centre: H = I/2a = ${fmtNum(I / (2 * a))} A/m (numeric ${fmtNum(H0)})\nB = μ0 H = ${fmtNum(MU0 * I / (2 * a))} T\nOn axis: H(z) = I a² / 2(a²+z²)^{3/2}  [sheet]\nFar away the lines look like a dipole (Lec 1020).`
      : `Centre (numeric): H = ${fmtNum(H0)} A/m, B = ${fmtNum(MU0 * H0)} T\nIdeal long solenoid: H = nI = ${fmtNum(N / L * I)} A/m  (n = N/l = ${fmtNum(N / L)} /m)\nRatio numeric/ideal = ${(H0 / (N / L * I)).toFixed(3)}. It approaches 1 when l ≫ a.\nL ≈ μ0 N² πa²/l = ${fmtNum(MU0 * N * N * Math.PI * a * a / L)} H`;
  }
  function drawWire(ink, acc, mut, bad) {
    const I = S.I, a = S.a / 1000, r = S.r / 1000;
    const sc = (x1.W / 2 - 20) / 0.06, cx = x1.W / 2, cy = x1.H / 2;
    x1.fillStyle = cssv("--warn"); x1.globalAlpha = 0.35; x1.beginPath(); x1.arc(cx, cy, a * sc, 0, 7); x1.fill(); x1.globalAlpha = 1;
    x1.fillStyle = bad; x1.font = "16px system-ui"; x1.fillText("⊙ I", cx - 10, cy + 6);
    x1.strokeStyle = acc; x1.fillStyle = acc; x1.lineWidth = 1.3;
    // lines spaced so that density ~ |H|: outside radii grow geometrically
    const radii = [];
    for (let k = 1; k <= 3; k++) radii.push(a * Math.sqrt(k / 4));
    let rr = a; for (let k = 0; k < 9; k++) { rr *= 1.35; radii.push(rr); }
    radii.forEach(R => { if (R * sc > x1.W / 2) return; x1.beginPath(); x1.arc(cx, cy, R * sc, 0, 7); x1.stroke(); arrowHead(x1, cx - R * sc, cy, Math.PI / 2, 7); });
    x1.strokeStyle = cssv("--good"); x1.setLineDash([4, 3]); x1.beginPath(); x1.arc(cx, cy, r * sc, 0, 7); x1.stroke(); x1.setLineDash([]);
    x1.fillStyle = mut; x1.font = "12px system-ui";
    x1.fillText("Cross-section, I out of the page: H circles counter-clockwise (right-hand rule)", 8, 16);
    x1.fillText("dashed = Ampèrian contour at the probe radius", 8, x1.H - 8);
    const Hf = x => x < a ? I * x / (2 * Math.PI * a * a) : I / (2 * Math.PI * x);
    const map = plotFrame(x2, [44, 14, x2.W - 56, x2.H - 40], [0, 0.06], [0, Hf(a) * 1.2], "r (m)", "H_φ (A/m)");
    curve(x2, Hf, [0.0001, 0.06], map, acc, 2.5);
    x2.strokeStyle = cssv("--line"); x2.beginPath(); x2.moveTo(map.X(a), map.Y(0)); x2.lineTo(map.X(a), 14); x2.stroke();
    x2.fillStyle = cssv("--good"); x2.beginPath(); x2.arc(map.X(r), map.Y(Hf(r)), 5, 0, 7); x2.fill();
    const Ienc = r < a ? I * r * r / (a * a) : I;
    read.textContent = `I_enc = ${fmtNum(Ienc)} A ${r < a ? "(= I r²/a², inside)" : "(all of I, outside)"}\nH_φ = I_enc / 2πr = ${fmtNum(Hf(r))} A/m\nB_φ = μ0 H = ${fmtNum(MU0 * Hf(r))} T\nPeak at r = a: H = I/2πa = ${fmtNum(Hf(a))} A/m (Example 5-4)`;
  }
  build();
  App.onTheme = draw;
}

/* ======================= 2. rotating phasor ======================= */
function vizPhasor(root) {
  const S = App.state.vphasor = App.state.vphasor || { A: 4, ph: 60, fn: "sin", two: true, B: 3, ph2: 45 };
  const [c1, x1] = makeCanvas(380, 380, "phasorCanvas");
  const [c2, x2] = makeCanvas(520, 380, "phasorWave");
  const read = h("div", { class: "readout", id: "phasorReadout" });
  const fnSel = h("select", null, h("option", { value: "sin", selected: S.fn === "sin" }, "A sin(ωt + φ)"), h("option", { value: "cos", selected: S.fn === "cos" }, "A cos(ωt + φ)"));
  const two = h("input", { type: "checkbox" }); two.checked = S.two;
  let playing = true, t = 0;
  const playB = h("button", { class: "btn", onclick: () => { playing = !playing; playB.textContent = playing ? "Pause" : "Play"; } }, "Pause");
  const ctl = h("div", { class: "panel" }, h("label", { class: "ctl" }, "Signal 1: ", fnSel));
  const sls = [slider("A", 0.5, 6, 0.5, S.A, v => String(v), v => { S.A = v; }), slider("φ (deg)", -180, 180, 5, S.ph, v => v + "°", v => { S.ph = v; }),
    slider("B (2nd signal, cosine)", 0, 6, 0.5, S.B, v => String(v), v => { S.B = v; }), slider("φ₂ (deg)", -180, 180, 5, S.ph2, v => v + "°", v => { S.ph2 = v; })];
  ctl.append(sls[0], sls[1], h("label", { class: "ctl" }, two, " add a second signal B cos(ωt + φ₂) and show the sum (HW8 1.28e)"), sls[2], sls[3], playB);
  sls.forEach(s => s.init());
  fnSel.onchange = () => { S.fn = fnSel.value; }; two.onchange = () => { S.two = two.checked; };
  root.append(h("div", { class: "row" }, h("div", { class: "col", style: "flex:0 1 380px" }, c1), h("div", { class: "col" }, c2)), h("div", { class: "row" }, h("div", { class: "col" }, ctl), h("div", { class: "col" }, read)));
  function frame() {
    if (playing) t += 0.02;
    const w = 1;
    const ref1 = (S.fn === "sin" ? S.ph - 90 : S.ph) * Math.PI / 180;
    const P1 = [S.A * Math.cos(ref1), S.A * Math.sin(ref1)];
    const P2 = [S.B * Math.cos(S.ph2 * Math.PI / 180), S.B * Math.sin(S.ph2 * Math.PI / 180)];
    const Ps = [P1[0] + (S.two ? P2[0] : 0), P1[1] + (S.two ? P2[1] : 0)];
    const rot = ([x, y]) => [x * Math.cos(w * t) - y * Math.sin(w * t), x * Math.sin(w * t) + y * Math.cos(w * t)];
    x1.clearRect(0, 0, x1.W, x1.H);
    const Rmax = Math.max(S.A + (S.two ? S.B : 0), 2) * 1.08; const cx = x1.W / 2, cy = x1.H / 2, sc = (x1.W / 2 - 16) / Rmax;
    x1.strokeStyle = cssv("--line"); x1.beginPath(); x1.moveTo(0, cy); x1.lineTo(x1.W, cy); x1.moveTo(cx, 0); x1.lineTo(cx, x1.H); x1.stroke();
    x1.fillStyle = cssv("--muted"); x1.font = "12px system-ui"; x1.fillText("Re", x1.W - 22, cy - 4); x1.fillText("Im", cx + 4, 12);
    const drawVec = (P, color, from) => {
      const [x, y] = rot(P); const f = from ? rot(from) : [0, 0];
      const X0 = cx + f[0] * sc, Y0 = cy - f[1] * sc, X1 = cx + (f[0] + x) * sc, Y1 = cy - (f[1] + y) * sc;
      x1.strokeStyle = color; x1.fillStyle = color; x1.lineWidth = 2.5; x1.beginPath(); x1.moveTo(X0, Y0); x1.lineTo(X1, Y1); x1.stroke();
      arrowHead(x1, X1, Y1, Math.atan2(Y1 - Y0, X1 - X0), 10);
      return [X1, Y1];
    };
    const e1 = drawVec(P1, cssv("--accent"));
    if (S.two) { drawVec(P2, cssv("--good"), P1); const es = drawVec(Ps, cssv("--bad")); x1.setLineDash([3, 3]); x1.strokeStyle = cssv("--bad"); x1.beginPath(); x1.moveTo(es[0], es[1]); x1.lineTo(es[0], cy); x1.stroke(); x1.setLineDash([]); }
    else { x1.setLineDash([3, 3]); x1.strokeStyle = cssv("--accent"); x1.beginPath(); x1.moveTo(e1[0], e1[1]); x1.lineTo(e1[0], cy); x1.stroke(); x1.setLineDash([]); }
    // waveform
    x2.clearRect(0, 0, x2.W, x2.H);
    const map = plotFrame(x2, [36, 14, x2.W - 46, x2.H - 40], [0, 4 * Math.PI], [-Rmax, Rmax], "ωt (rad)", "v(t)");
    const v1 = th => S.A * Math.cos(th + ref1), v2 = th => S.B * Math.cos(th + S.ph2 * Math.PI / 180);
    curve(x2, v1, [0, 4 * Math.PI], map, cssv("--accent"), 2);
    if (S.two) { curve(x2, v2, [0, 4 * Math.PI], map, cssv("--good"), 1.5); curve(x2, th => v1(th) + v2(th), [0, 4 * Math.PI], map, cssv("--bad"), 2.5); }
    const tm = t % (4 * Math.PI);
    x2.strokeStyle = cssv("--muted"); x2.beginPath(); x2.moveTo(map.X(tm), 14); x2.lineTo(map.X(tm), x2.H - 26); x2.stroke();
    const pol = P => `${Math.hypot(...P).toFixed(3)}∠${(Math.atan2(P[1], P[0]) * 180 / Math.PI).toFixed(1)}°`;
    read.textContent =
      `Signal 1: ${S.A} ${S.fn}(ωt ${S.ph >= 0 ? "+" : "−"} ${Math.abs(S.ph)}°)` + (S.fn === "sin" ? `  = ${S.A} cos(ωt ${S.ph - 90 >= 0 ? "+" : "−"} ${Math.abs(S.ph - 90)}°)   (sin → cos: subtract 90°)` : "") +
      `\nPhasor 1 = ${pol(P1)} = ${P1[0].toFixed(3)} ${P1[1] >= 0 ? "+" : "−"} j${Math.abs(P1[1]).toFixed(3)}` +
      (S.two ? `\nPhasor 2 = ${pol(P2)}\nSum (add in RECTANGULAR form) = ${Ps[0].toFixed(3)} ${Ps[1] >= 0 ? "+" : "−"} j${Math.abs(Ps[1]).toFixed(3)} = ${pol(Ps)}\n→ v(t) = ${Math.hypot(...Ps).toFixed(3)} cos(ωt ${Math.atan2(Ps[1], Ps[0]) >= 0 ? "+" : "−"} ${Math.abs(Math.atan2(Ps[1], Ps[0]) * 180 / Math.PI).toFixed(1)}°)` : "") +
      `\nThe time signal is the projection of the rotating phasor onto the real axis: v(t) = Re{Ṽ e^{jωt}}.`;
    App.raf = requestAnimationFrame(frame);
  }
  frame();
  App.cleanup = () => cancelAnimationFrame(App.raf);
}

/* ======================= 3. traveling vs standing wave ======================= */
function vizWave(root) {
  const S = App.state.vwave = App.state.vwave || { Z0: 50, R: 100, X: 50, show: { inc: true, ref: true, tot: true, env: true, cur: false } };
  const [c1, x1] = makeCanvas(900, 360, "waveCanvas");
  const read = h("div", { class: "readout", id: "waveReadout" });
  const presets = [["matched", S => { S.R = S.Z0; S.X = 0; }], ["short", S => { S.R = 0; S.X = 0; }], ["open", S => { S.R = 1e6; S.X = 0; }],
    ["R = 2Z₀", S => { S.R = 2 * S.Z0; S.X = 0; }], ["jZ₀ (reactive)", S => { S.R = 0; S.X = S.Z0; }], ["Example 2-5: 100 + j50 on 50 Ω", S => { S.Z0 = 50; S.R = 100; S.X = 50; }]];
  let t = 0, playing = true;
  const playB = h("button", { class: "btn", onclick: () => { playing = !playing; playB.textContent = playing ? "Pause" : "Play"; } }, "Pause");
  const sZ0 = slider("Z₀ (Ω)", 25, 150, 5, S.Z0, v => v + " Ω", v => { S.Z0 = v; });
  const sR = slider("R_L (Ω)", 0, 400, 1, Math.min(S.R, 400), v => v + " Ω", v => { S.R = v; }, "waveR");
  const sX = slider("X_L (Ω)", -300, 300, 1, S.X, v => v + " Ω", v => { S.X = v; }, "waveX");
  const checks = h("div", null, ...[["inc", "incident"], ["ref", "reflected"], ["tot", "total v(d,t)"], ["env", "|V(d)| envelope"], ["cur", "|I(d)|·Z₀"]].map(([k, l]) => {
    const cb = h("input", { type: "checkbox" }); cb.checked = S.show[k]; cb.onchange = () => { S.show[k] = cb.checked; App.save(); };
    return h("label", { class: "ctl small", style: "display:inline-block;margin-right:12px" }, cb, " " + l);
  }));
  const pre = h("div", { class: "qactions" }, ...presets.map(([n, f]) => h("button", { class: "btn small", onclick: () => { f(S); sZ0.input.value = S.Z0; sR.input.value = Math.min(S.R, 400); sX.input.value = S.X; [sZ0, sR, sX].forEach(s => s.init()); App.save(); } }, n)));
  root.append(c1, h("div", { class: "row" }, h("div", { class: "col panel" }, sZ0, sR, sX, checks, pre, playB), h("div", { class: "col" }, read)));
  [sZ0, sR, sX].forEach(s => s.init());
  function frame() {
    if (playing) t += 0.05;
    const ZL = [S.R, S.X], Z0 = S.Z0;
    const num = [ZL[0] - Z0, ZL[1]], den = [ZL[0] + Z0, ZL[1]];
    const dd = den[0] * den[0] + den[1] * den[1];
    const G = [(num[0] * den[0] + num[1] * den[1]) / dd, (num[1] * den[0] - num[0] * den[1]) / dd];
    const gm = Math.hypot(...G), th = Math.atan2(G[1], G[0]);
    const Sw = gm < 0.9999 ? (1 + gm) / (1 - gm) : Infinity;
    const thp = th < 0 ? th + 2 * Math.PI : th;
    const dmax = thp / (4 * Math.PI), dmin = dmax < 0.25 ? dmax + 0.25 : dmax - 0.25;
    x1.clearRect(0, 0, x1.W, x1.H);
    const dr = [1.25, 0]; // plot d from 1.25λ (left) to 0 (load, right)
    const map = plotFrame(x1, [40, 16, x1.W - 180, x1.H - 44], dr, [-2.3, 2.3], "d/λ  (load at right →)", "v / |V₀⁺|");
    const b = 2 * Math.PI;
    const inc = d => Math.cos(t + b * d), ref = d => gm * Math.cos(t - b * d + th);
    const env = d => Math.sqrt(1 + gm * gm + 2 * gm * Math.cos(2 * b * d - th));
    const ienv = d => Math.sqrt(Math.max(0, 1 + gm * gm - 2 * gm * Math.cos(2 * b * d - th)));
    if (S.show.env) { curve(x1, env, dr, map, cssv("--muted"), 1.5, [5, 4]); curve(x1, d => -env(d), dr, map, cssv("--muted"), 1.5, [5, 4]); }
    if (S.show.cur) curve(x1, ienv, dr, map, cssv("--warn"), 1.5, [2, 3]);
    if (S.show.inc) curve(x1, inc, dr, map, cssv("--accent"), 1.4);
    if (S.show.ref) curve(x1, ref, dr, map, cssv("--good"), 1.4);
    if (S.show.tot) curve(x1, d => inc(d) + ref(d), dr, map, cssv("--bad"), 2.6);
    // load
    x1.fillStyle = cssv("--ink"); x1.fillRect(map.X(0) + 2, 30, 10, x1.H - 90); x1.font = "12px system-ui"; x1.fillText("Z_L", map.X(0) + 16, 40);
    // markers
    x1.font = "11px system-ui";
    for (let n = 0; n < 3; n++) {
      [[dmax + n / 2, "Vmax", cssv("--bad")], [dmin + n / 2, "Vmin", cssv("--accent")]].forEach(([d, l, col]) => {
        if (d > 1.25 || gm < 1e-3) return;
        x1.strokeStyle = col; x1.setLineDash([2, 4]); x1.beginPath(); x1.moveTo(map.X(d), 16); x1.lineTo(map.X(d), x1.H - 28); x1.stroke(); x1.setLineDash([]);
        x1.fillStyle = col; x1.fillText(l, map.X(d) - 12, 28 + (l === "Vmin" ? 12 : 0));
      });
    }
    x1.fillStyle = cssv("--accent"); x1.fillText("incident (→ load)", x1.W - 108, 60);
    x1.fillStyle = cssv("--good"); x1.fillText("reflected (← gen.)", x1.W - 108, 76);
    x1.fillStyle = cssv("--bad"); x1.fillText("total", x1.W - 108, 92);
    x1.fillStyle = cssv("--muted"); x1.fillText("±|V(d)|", x1.W - 108, 108);
    read.textContent =
      `Z_L = ${S.R >= 1e5 ? "∞ (open)" : S.R + (S.X >= 0 ? " + j" : " − j") + Math.abs(S.X)} Ω,  Z₀ = ${Z0} Ω\n` +
      `Γ = (Z_L − Z₀)/(Z_L + Z₀) = ${gm.toFixed(4)} ∠ ${(th * 180 / Math.PI).toFixed(2)}°\n` +
      `S = (1+|Γ|)/(1−|Γ|) = ${isFinite(Sw) ? Sw.toFixed(3) : "∞"}\n` +
      (gm > 1e-3 ? `θr in [0,360°) = ${(thp * 180 / Math.PI).toFixed(2)}°  →  d_max = θrλ/4π = ${dmax.toFixed(4)}λ,  d_min = ${dmin.toFixed(4)}λ\n` : "matched: no standing wave, |V| is flat\n") +
      `|V|max = ${(1 + gm).toFixed(3)}|V₀⁺|,  |V|min = ${(1 - gm).toFixed(3)}|V₀⁺|   (maxima λ/2 apart; max→min λ/4)\n` +
      `Current maxima sit at the voltage minima (yellow dotted curve).`;
    App.raf = requestAnimationFrame(frame);
  }
  frame();
  App.cleanup = () => cancelAnimationFrame(App.raf);
}

/* ======================= 4. Faraday / Lenz ======================= */
function vizFaraday(root) {
  const S = App.state.vfar = App.state.vfar || { mode: "tr", B0: 0.2, N: 10, a: 0.1, w: 1, u: 2, Bs: 0.5 };
  const modeSel = h("select", { id: "farMode" }, h("option", { value: "tr", selected: S.mode === "tr" }, "Stationary loop, B(t) = B₀ sin ωt (transformer emf)"), h("option", { value: "mo", selected: S.mode === "mo" }, "Sliding bar on rails, static B (motional emf)"));
  const [c1, x1] = makeCanvas(420, 380, "farCanvas");
  const [c2, x2] = makeCanvas(520, 380, "farPlot");
  const read = h("div", { class: "readout", id: "farReadout" });
  let t = 0, playing = true;
  const playB = h("button", { class: "btn", onclick: () => { playing = !playing; playB.textContent = playing ? "Pause" : "Play"; } }, "Pause");
  const ctl = h("div", { class: "panel" }, modeSel, playB);
  root.append(h("div", { class: "row" }, h("div", { class: "col", style: "flex:0 1 420px" }, c1), h("div", { class: "col" }, c2)), h("div", { class: "row" }, h("div", { class: "col" }, ctl), h("div", { class: "col" }, read)));
  modeSel.onchange = () => { S.mode = modeSel.value; App.save(); t = 0; };
  function frame() {
    if (playing) t += 0.015;
    x1.clearRect(0, 0, x1.W, x1.H); x2.clearRect(0, 0, x2.W, x2.H);
    const T = 2 * Math.PI;
    const ph = t % (2 * T);
    if (S.mode === "tr") {
      const B = Math.sin(ph), dB = Math.cos(ph);       // normalized
      const emf = -dB;                                  // V = -dΦ/dt (ds = +z)
      const cx = x1.W / 2, cy = x1.H / 2, R = 120;
      // field symbols
      for (let i = -4; i <= 4; i++) for (let j = -4; j <= 4; j++) {
        const px = cx + i * 40, py = cy + j * 40; const s = 3 + 7 * Math.abs(B);
        x1.strokeStyle = cssv("--muted"); x1.fillStyle = cssv("--muted"); x1.globalAlpha = 0.25 + 0.75 * Math.abs(B);
        x1.beginPath(); x1.arc(px, py, s, 0, 7); x1.stroke();
        if (B >= 0) { x1.beginPath(); x1.arc(px, py, 2, 0, 7); x1.fill(); } else { x1.beginPath(); x1.moveTo(px - s * .7, py - s * .7); x1.lineTo(px + s * .7, py + s * .7); x1.moveTo(px + s * .7, py - s * .7); x1.lineTo(px - s * .7, py + s * .7); x1.stroke(); }
      }
      x1.globalAlpha = 1;
      x1.strokeStyle = cssv("--warn"); x1.lineWidth = 5; x1.beginPath(); x1.arc(cx, cy, R, 0, 7); x1.stroke(); x1.lineWidth = 1;
      // induced current arrows: emf > 0 -> +phi (CCW on screen, viewed from +z)
      if (Math.abs(emf) > 0.05) {
        x1.fillStyle = cssv("--bad");
        for (let k = 0; k < 4; k++) { const a0 = k * Math.PI / 2 + 0.3; const px = cx + R * Math.cos(a0), py = cy - R * Math.sin(a0); const ang = emf > 0 ? -a0 - Math.PI / 2 : -a0 + Math.PI / 2; arrowHead(x1, px, py, ang, 10 + 8 * Math.abs(emf)); }
      }
      x1.fillStyle = cssv("--ink"); x1.font = "12px system-ui";
      x1.fillText("viewed from +z  (⊙ = B out of page, ⊗ = into page)", 8, 16);
      x1.fillText(Math.abs(emf) < 0.05 ? "I ≈ 0 (dΦ/dt ≈ 0, B at its peak)" : (emf > 0 ? "induced I: counter-clockwise (+φ̂)" : "induced I: clockwise (−φ̂)"), 8, x1.H - 10);
      const map = plotFrame(x2, [36, 14, x2.W - 46, x2.H - 40], [0, 2 * T], [-1.3, 1.3], "ωt", "normalized");
      curve(x2, x => Math.sin(x), [0, 2 * T], map, cssv("--accent"), 2);
      curve(x2, x => -Math.cos(x), [0, 2 * T], map, cssv("--bad"), 2, [6, 4]);
      x2.strokeStyle = cssv("--muted"); x2.beginPath(); x2.moveTo(map.X(ph), 14); x2.lineTo(map.X(ph), x2.H - 26); x2.stroke();
      x2.fillStyle = cssv("--accent"); x2.fillText("Φ ∝ B(t) = sin ωt", 46, 30); x2.fillStyle = cssv("--bad"); x2.fillText("V_emf ∝ −dΦ/dt = −cos ωt", 46, 46);
      const amp = S.N * S.B0 * Math.PI * S.a * S.a * 1000;
      read.textContent = `B(t) = ${B.toFixed(2)}·B₀  dB/dt ∝ ${dB.toFixed(2)}\n` +
        (dB > 0.05 ? "+z flux INCREASING → induced B points −z → current clockwise (from above)\n" : dB < -0.05 ? "+z flux DECREASING → induced B points +z → current counter-clockwise\n" : "flux momentarily constant → no emf\n") +
        `Largest |emf| where B crosses zero (Lec 1103 iClicker, point R).\n` +
        `Example 6-1: B = B₀(2ŷ + 3ẑ) sin ωt, B₀ = 0.2 T, N = 10, a = 10 cm, ω = 10³ rad/s → only the ẑ part links the loop:
  |V| = N·3πa²B₀ω = ${(10 * 3 * Math.PI * 0.01 * 0.2 * 1000).toFixed(1)} V`;
      void amp;
    } else {
      // bar moves back and forth: x(t) = x0 + A sin(t)
      const l = 0.5, B = S.Bs, A = 0.25, x0 = 0.4;
      const x = x0 + A * Math.sin(ph), u = A * Math.cos(ph);
      const emf = -B * l * u;   // ds = +z (B out of page), Φ = B l x
      const sc = 380, ox = 30, oy = 70;
      x1.fillStyle = cssv("--muted"); x1.globalAlpha = 0.5;
      for (let i = 0; i < 10; i++) for (let j = 0; j < 6; j++) { x1.beginPath(); x1.arc(ox + 15 + i * 38, oy + 20 + j * 38, 2, 0, 7); x1.fill(); }
      x1.globalAlpha = 1;
      x1.strokeStyle = cssv("--ink"); x1.lineWidth = 3; x1.beginPath(); x1.moveTo(ox + sc, oy); x1.lineTo(ox, oy); x1.lineTo(ox, oy + l * sc * 0.5); x1.lineTo(ox + sc, oy + l * sc * 0.5); x1.stroke();
      x1.fillStyle = cssv("--warn"); x1.globalAlpha = 0.25; x1.fillRect(ox, oy, x * sc * 0.8, l * sc * 0.5); x1.globalAlpha = 1;
      x1.strokeStyle = cssv("--bad"); x1.lineWidth = 6; x1.beginPath(); x1.moveTo(ox + x * sc * 0.8, oy - 8); x1.lineTo(ox + x * sc * 0.8, oy + l * sc * 0.5 + 8); x1.stroke(); x1.lineWidth = 1;
      x1.fillStyle = cssv("--accent"); arrowHead(x1, ox + x * sc * 0.8 + (u > 0 ? 30 : -30), oy + l * sc * 0.25, u > 0 ? 0 : Math.PI, 12);
      x1.fillStyle = cssv("--ink"); x1.font = "12px system-ui";
      x1.fillText("B out of page (⊙); shaded area = flux", 8, 16);
      x1.fillText(Math.abs(emf) < 0.02 ? "bar momentarily at rest: no emf" : u > 0 ? "area growing → induced I clockwise (opposes +z flux)" : "area shrinking → induced I counter-clockwise", 8, 34);
      const map = plotFrame(x2, [36, 14, x2.W - 46, x2.H - 40], [0, 2 * T], [-1.3, 1.3], "t", "normalized");
      curve(x2, s => (x0 + A * Math.sin(s)) / (x0 + A), [0, 2 * T], map, cssv("--accent"), 2);
      curve(x2, s => -Math.cos(s), [0, 2 * T], map, cssv("--bad"), 2, [6, 4]);
      x2.strokeStyle = cssv("--muted"); x2.beginPath(); x2.moveTo(map.X(ph), 14); x2.lineTo(map.X(ph), x2.H - 26); x2.stroke();
      x2.fillStyle = cssv("--accent"); x2.fillText("Φ ∝ x(t)", 46, 30); x2.fillStyle = cssv("--bad"); x2.fillText("V_emf = −B l u(t)", 46, 46);
      read.textContent = `x = ${x.toFixed(3)} m, u = ${u.toFixed(3)} m/s, B = ${B} T, l = ${l} m\nV_emf = −dΦ/dt = −B l u = ${emf.toFixed(3)} V   (motional: |V| = uBl)\n` +
        `Direction from u × B: the + end of the bar is along u × B.\nLenz: the current makes a force I l × B that opposes the motion.`;
    }
    App.raf = requestAnimationFrame(frame);
  }
  const railSl = slider("B (rail mode, T)", 0.1, 1, 0.1, S.Bs, v => v + " T", v => { S.Bs = v; App.save(); });
  ctl.append(railSl); railSl.init();
  const showRail = () => { railSl.style.display = S.mode === "mo" ? "" : "none"; };
  modeSel.addEventListener("change", showRail); showRail();
  frame();
  App.cleanup = () => cancelAnimationFrame(App.raf);
}
