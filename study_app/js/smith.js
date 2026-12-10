/* Interactive Smith chart (Sec. 2-10). Course convention: WTG = clockwise, one lap = λ/2,
   WTG reading of a point at angle θ (deg) = ((180 − θ)/720) mod 0.5  → short = 0, open = 0.25 */
"use strict";
const Cx = {
  add: (a, b) => [a[0] + b[0], a[1] + b[1]], sub: (a, b) => [a[0] - b[0], a[1] - b[1]],
  mul: (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]],
  div: (a, b) => { const d = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; },
  abs: a => Math.hypot(a[0], a[1]), arg: a => Math.atan2(a[1], a[0]),
  polar: (m, t) => [m * Math.cos(t), m * Math.sin(t)],
};
const mod = (x, m) => ((x % m) + m) % m;
const wtgOf = G => mod((180 - Cx.arg(G) * 180 / Math.PI) / 720, 0.5);
const zOfG = G => Cx.div(Cx.add([1, 0], G), Cx.sub([1, 0], G));
const GOfz = z => Cx.div(Cx.sub(z, [1, 0]), Cx.add(z, [1, 0]));
function cstr(z, d) {
  d = d === undefined ? 3 : d;
  if (!isFinite(z[0]) || !isFinite(z[1]) || Math.abs(z[0]) > 1e6 || Math.abs(z[1]) > 1e6) return "∞ (open circuit)";
  const re = +z[0].toFixed(d), im = +z[1].toFixed(d);
  return `${re} ${im < 0 ? "−" : "+"} j${Math.abs(im)}`;
}

App.views.smith = function (root) {
  const S = App.state.vsmith = App.state.vsmith || { Z0: 50, R: 100, X: 50, l: 0.1, dir: "wtg", showY: true };
  root.append(h("h1", null, "Smith chart"));
  root.append(h("p", { class: "muted small" }, "Type Z₀ and Z_L, or click or drag on the chart to place z_L. The slider moves along the line: clockwise is toward the generator (WTG), and one full lap is λ/2. The step list on the right follows the Example 2-11 procedure."));
  const [cv, ctx] = makeCanvas(560, 560, "smithCanvas");
  const num = (id, val, step) => h("input", { type: "number", id, value: val, step: step || "any", style: "width:90px" });
  const iZ0 = num("smZ0", S.Z0), iR = num("smR", S.R), iX = num("smX", S.X);
  const iL = h("input", { type: "number", id: "smLnum", value: S.l, step: 0.001, min: 0, max: 0.5, style: "width:80px" });
  const sl = h("input", { type: "range", id: "smL", min: 0, max: 0.5, step: 0.001, value: S.l, style: "width:100%" });
  const dirSel = h("select", { id: "smDir" }, h("option", { value: "wtg", selected: S.dir === "wtg" }, "toward generator (WTG, clockwise)"), h("option", { value: "wtl", selected: S.dir === "wtl" }, "toward load (WTL, counter-clockwise)"));
  const yChk = h("input", { type: "checkbox", id: "smY" }); yChk.checked = S.showY;
  let anim = null;
  const playB = h("button", { class: "btn small", id: "smPlay" }, "▶ Sweep l");
  const presets = [["Ex 2-11: 25+j50, l = 3.3λ", [50, 25, 50, 3.3]], ["iClicker: 1+j1, λ/8", [50, 50, 50, 0.125]], ["HW11 2.53: 50+j25, 0.35λ", [50, 50, 25, 0.35]], ["matched", [50, 50, 0, 0.1]], ["short", [50, 0, 0, 0.125]], ["open", [50, 1e9, 0, 0.125]], ["R = 2Z₀ (S = 2)", [50, 100, 0, 0.25]]];
  const presetRow = h("div", { class: "qactions" }, ...presets.map(([n, v]) => h("button", { class: "btn small", onclick: () => { [S.Z0, S.R, S.X, S.l] = v; S.dir = "wtg"; sync(); draw(); } }, n)));
  const read = h("div", { class: "readout", id: "smithReadout" });
  const steps = h("ol", { id: "smithSteps", class: "small" });
  root.append(h("div", { class: "row" },
    h("div", { class: "col", style: "flex:1 1 520px;max-width:620px" }, cv),
    h("div", { class: "col" },
      h("div", { class: "panel" },
        h("div", { class: "row", style: "gap:10px" },
          h("label", { class: "ctl" }, "Z₀ (Ω) ", iZ0), h("label", { class: "ctl" }, "R_L (Ω) ", iR), h("label", { class: "ctl" }, "X_L (Ω) ", iX)),
        h("label", { class: "ctl" }, "Move l = ", iL, " λ  ", dirSel), sl,
        h("label", { class: "ctl small" }, yChk, " show y_L (point opposite z_L: rotate by λ/4)"),
        presetRow, playB),
      read, h("div", { class: "panel" }, h("h3", null, "Steps"), steps))));

  function sync() {
    iZ0.value = S.Z0; iR.value = S.R >= 1e8 ? 1e9 : +(+S.R).toFixed(3); iX.value = +(+S.X).toFixed(3); iL.value = S.l; sl.value = mod(S.l, 0.5); dirSel.value = S.dir; App.save();
  }
  const onNum = () => {
    const z0 = parseFloat(iZ0.value), r = parseFloat(iR.value), x = parseFloat(iX.value);
    if (isFinite(z0) && z0 > 0) S.Z0 = z0;
    if (isFinite(r) && r >= 0) S.R = r;
    if (isFinite(x)) S.X = x;
    App.save(); draw();
  };
  [iZ0, iR, iX].forEach(e => e.addEventListener("input", onNum));
  sl.addEventListener("input", () => { S.l = +sl.value; iL.value = S.l; App.save(); draw(); });
  iL.addEventListener("input", () => { const v = parseFloat(iL.value); if (isFinite(v) && v >= 0) { S.l = Math.min(v, 5); sl.value = mod(S.l, 0.5); App.save(); draw(); } });
  dirSel.onchange = () => { S.dir = dirSel.value; App.save(); draw(); };
  yChk.onchange = () => { S.showY = yChk.checked; App.save(); draw(); };
  playB.onclick = () => {
    if (anim) { cancelAnimationFrame(anim); anim = null; playB.textContent = "▶ Sweep l"; return; }
    playB.textContent = "■ Stop";
    const tick = () => { S.l = +mod(S.l + 0.002, 0.5).toFixed(3); sl.value = S.l; iL.value = S.l; draw(); anim = requestAnimationFrame(tick); };
    tick();
  };

  /* geometry */
  const W = ctx.W, cx = W / 2, cy = W / 2, Rp = W / 2 - 44;
  const P = G => [cx + G[0] * Rp, cy - G[1] * Rp];
  const toG = (px, py) => [(px - cx) / Rp, (cy - py) / Rp];

  // click / drag to set z_L
  let dragging = false;
  const setFromEvent = e => {
    const r = cv.getBoundingClientRect();
    const G = toG((e.clientX - r.left) * W / r.width, (e.clientY - r.top) * W / r.height);
    const m = Cx.abs(G);
    if (m > 1.0) return false;
    const Gc = m > 0.995 ? Cx.polar(0.995, Cx.arg(G)) : G;
    const z = zOfG(Gc);
    S.R = +(Math.max(0, z[0]) * S.Z0).toFixed(2); S.X = +(z[1] * S.Z0).toFixed(2);
    sync(); draw(); return true;
  };
  cv.addEventListener("pointerdown", e => { if (setFromEvent(e)) { dragging = true; cv.setPointerCapture(e.pointerId); } });
  cv.addEventListener("pointermove", e => { if (dragging) setFromEvent(e); });
  cv.addEventListener("pointerup", () => { dragging = false; });

  function grid() {
    const gr = cssv("--grid-r"), gx = cssv("--grid-x"), mut = cssv("--muted"), ink = cssv("--ink");
    ctx.clearRect(0, 0, W, W);
    ctx.save();
    ctx.beginPath(); ctx.arc(cx, cy, Rp, 0, 2 * Math.PI); ctx.clip();
    ctx.lineWidth = 0.8;
    // r circles: centre (r/(1+r), 0), radius 1/(1+r)
    const rs = [0.2, 0.5, 1, 2, 5];
    ctx.strokeStyle = gr;
    rs.forEach(r => { ctx.globalAlpha = r === 1 ? 0.9 : 0.5; ctx.beginPath(); ctx.arc(cx + r / (1 + r) * Rp, cy, Rp / (1 + r), 0, 2 * Math.PI); ctx.stroke(); });
    // x arcs: centre (1, 1/x), radius 1/|x|
    ctx.strokeStyle = gx;
    [0.2, 0.5, 1, 2, 5].forEach(x => [x, -x].forEach(xx => { ctx.globalAlpha = Math.abs(xx) === 1 ? 0.9 : 0.5; ctx.beginPath(); ctx.arc(cx + Rp, cy - Rp / xx, Rp / Math.abs(xx), 0, 2 * Math.PI); ctx.stroke(); }));
    ctx.globalAlpha = 1;
    ctx.strokeStyle = mut; ctx.beginPath(); ctx.moveTo(cx - Rp, cy); ctx.lineTo(cx + Rp, cy); ctx.stroke();
    ctx.restore();
    ctx.strokeStyle = ink; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(cx, cy, Rp, 0, 2 * Math.PI); ctx.stroke(); ctx.lineWidth = 1;
    // labels
    ctx.font = "10px system-ui"; ctx.fillStyle = gr;
    [0, 0.2, 0.5, 1, 2, 5].forEach(r => { const px = cx + (r - 1) / (r + 1) * Rp; ctx.fillText(String(r), px + 2, cy - 3); });
    ctx.fillStyle = gx;
    [0.2, 0.5, 1, 2, 5].forEach(x => [x, -x].forEach(xx => {
      const G = GOfz([0, xx]); const [px, py] = P(Cx.polar(1.035, Cx.arg(G)));
      const t = (xx > 0 ? "+j" : "−j") + Math.abs(xx); ctx.fillText(t, px - ctx.measureText(t).width / 2, py + 4);
    }));
    // WTG scale on the outer ring
    ctx.fillStyle = mut; ctx.strokeStyle = mut;
    for (let k = 0; k < 50; k++) {
      const w = k / 100; const th = (180 - 720 * w) * Math.PI / 180;
      const a = P(Cx.polar(1.0, th)), b = P(Cx.polar(k % 5 === 0 ? 1.06 : 1.03, th));
      ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke();
      if (k % 5 === 0) { const [px, py] = P(Cx.polar(1.12, th)); const t = w.toFixed(2); ctx.fillText(t, px - ctx.measureText(t).width / 2, py + 4); }
    }
    ctx.font = "11px system-ui"; ctx.fillStyle = mut;
    ctx.fillText("WTG → (clockwise)", 8, 14); ctx.fillText("short (z=0)", cx - Rp - 4, cy + 16); ctx.fillText("open (z=∞)", cx + Rp - 52, cy + 16);
  }
  function dot(G, color, label, r, dx, dy) {
    const [px, py] = P(G);
    ctx.fillStyle = color; ctx.beginPath(); ctx.arc(px, py, r || 5, 0, 2 * Math.PI); ctx.fill();
    if (label) { ctx.font = "bold 12px system-ui"; ctx.fillText(label, px + (dx === undefined ? 7 : dx), py + (dy === undefined ? -7 : dy)); }
  }

  function draw() {
    grid();
    const Z0 = S.Z0;
    const open = S.R >= 1e8;
    const z = open ? [1e12, 0] : [S.R / Z0, S.X / Z0];
    const G = open ? [1, 0] : GOfz(z);
    const gm = Cx.abs(G), th = Cx.arg(G), thd = th * 180 / Math.PI;
    const Sw = gm < 0.99999 ? (1 + gm) / (1 - gm) : Infinity;
    const wL = wtgOf(G);
    const sgn = S.dir === "wtg" ? 1 : -1;
    const Gd = Cx.polar(gm, th - sgn * 4 * Math.PI * S.l);
    const zin = gm >= 0.99999 && Cx.abs(Cx.sub(Gd, [1, 0])) < 1e-9 ? [Infinity, 0] : zOfG(Gd);
    const wD = mod(wL + sgn * S.l, 0.5);
    const yL = zOfG([-G[0], -G[1]]);
    const dmax = mod(0.25 - wL, 0.5), dmin = mod(0.5 - wL, 0.5);
    const ac = cssv("--accent"), bad = cssv("--bad"), good = cssv("--good"), warn = cssv("--warn"), ink = cssv("--ink"), mut = cssv("--muted");

    // SWR circle
    if (gm > 1e-4) { ctx.strokeStyle = warn; ctx.lineWidth = 2; ctx.setLineDash([6, 4]); ctx.beginPath(); ctx.arc(cx, cy, gm * Rp, 0, 2 * Math.PI); ctx.stroke(); ctx.setLineDash([]); ctx.lineWidth = 1; }
    // rotation arc from zL to zin
    if (gm > 1e-4 && S.l > 0) {
      ctx.strokeStyle = ac; ctx.lineWidth = 3; ctx.beginPath();
      const span = 4 * Math.PI * (mod(S.l, 0.5) || 0.5);
      // canvas angles are measured clockwise; Γ-plane angle th maps to canvas angle −th
      if (sgn > 0) ctx.arc(cx, cy, gm * Rp + 10, -th, -th + span, false);
      else ctx.arc(cx, cy, gm * Rp + 10, -th, -th - span, true);
      ctx.stroke(); ctx.lineWidth = 1;
      const end = P(Cx.polar(gm + 10 / Rp, Cx.arg(Gd)));
      ctx.fillStyle = ac; arrowHead(ctx, end[0], end[1], -Cx.arg(Gd) + (sgn > 0 ? Math.PI / 2 : -Math.PI / 2), 10);
    }
    // radial lines + Γ vector
    ctx.strokeStyle = bad; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(...P(G)); ctx.stroke(); ctx.lineWidth = 1;
    ctx.strokeStyle = mut; ctx.setLineDash([3, 3]);
    [G, Gd].forEach(g => { if (gm < 1e-4) return; const [px, py] = P(Cx.polar(1.0, Cx.arg(g))); ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(px, py); ctx.stroke(); });
    ctx.setLineDash([]);
    // P_max / P_min
    if (gm > 1e-4) { dot([gm, 0], warn, "Pmax (S)", 4, 4, 16); dot([-gm, 0], warn, "Pmin", 4, -30, 16); }
    if (S.showY && gm > 1e-4 && !open) { ctx.strokeStyle = good; ctx.setLineDash([2, 3]); ctx.beginPath(); ctx.moveTo(...P(G)); ctx.lineTo(...P([-G[0], -G[1]])); ctx.stroke(); ctx.setLineDash([]); dot([-G[0], -G[1]], good, "y_L"); }
    if (S.showY && open) dot([-1, 0], good, "y_L");
    if (S.l > 0) dot(Gd, ac, S.dir === "wtg" ? "z_in" : "z(d)");
    dot(G, bad, "z_L");
    dot([0, 0], ink, "", 2.5);

    // readout
    const ZinV = [zin[0] * Z0, zin[1] * Z0];
    // closed-form check of the rotation
    const t = Math.tan(2 * Math.PI * S.l * sgn);
    const Zf = open ? (Math.abs(t) < 1e-12 ? [Infinity, 0] : [0, -Z0 / t])
      : Cx.mul([Z0, 0], Cx.div(Cx.add([S.R, S.X], [0, Z0 * t]), Cx.add([Z0, 0], Cx.mul([0, t], [S.R, S.X]))));
    read.textContent =
      `z_L = Z_L/Z₀ = ${open ? "∞" : cstr(z)}\n` +
      `Γ = ${gm.toFixed(4)} ∠ ${thd.toFixed(2)}°   (= (z_L − 1)/(z_L + 1))\n` +
      `S = ${isFinite(Sw) ? Sw.toFixed(3) : "∞"}   (r where the SWR circle crosses the right real axis)\n` +
      `WTG reading at z_L = ${wL.toFixed(4)}λ\n` +
      (gm > 1e-4 ? `d_max = ${dmax.toFixed(4)}λ   d_min = ${dmin.toFixed(4)}λ   (first Vmax / Vmin from the load)\n` : "matched: |Γ| = 0, no standing wave\n") +
      `y_L = 1/z_L = ${open ? "0" : cstr(yL)}   → Y_L = y_L/Z₀ = ${open ? "0" : cstr([yL[0] / Z0, yL[1] / Z0], 5)} S\n` +
      `After moving ${S.l}λ ${S.dir === "wtg" ? "toward the generator" : "toward the load"}: WTG = ${wD.toFixed(4)}λ\n` +
      `  Γ(d) = ${gm.toFixed(4)} ∠ ${(mod(Cx.arg(Gd) * 180 / Math.PI + 180, 360) - 180).toFixed(2)}°\n` +
      `  z = ${cstr(zin)}  →  Z = ${isFinite(zin[0]) ? cstr(ZinV, 2) : "∞"} Ω\n` +
      `  formula check Z₀(Z_L + jZ₀ tan βl)/(Z₀ + jZ_L tan βl) = ${isFinite(Zf[0]) && isFinite(Zf[1]) ? cstr(Zf, 2) : "∞"} Ω`;

    // steps
    steps.innerHTML = "";
    const li = (s) => steps.append(h("li", null, s));
    li(`Normalize: z_L = Z_L/Z₀ = ${open ? "∞" : `(${cstr([S.R, S.X], 2)})/${Z0} = ${cstr(z)}`}. Plot it where the r = ${open ? "∞" : z[0].toFixed(2)} circle meets the x = ${open ? "0" : z[1].toFixed(2)} arc (red dot).`);
    li(`Draw the SWR circle through z_L, centred on the chart centre. Its radius as a fraction of the outer radius is |Γ| = ${gm.toFixed(3)}.`);
    li(`Where the circle crosses the right real axis gives r = S = ${isFinite(Sw) ? Sw.toFixed(3) : "∞"}. The left crossing gives 1/S${isFinite(Sw) ? " = " + (1 / Sw).toFixed(3) : ""}.`);
    li(`Extend a line from the centre through z_L to the outer scale: WTG = ${wL.toFixed(4)}λ, and the angle of Γ is ${thd.toFixed(1)}°.`);
    if (gm > 1e-4) {
      li(`Vmax is at the right real axis (WTG = 0.25λ): d_max = 0.25 − ${wL.toFixed(4)} ${wL > 0.25 ? "+ 0.5" : ""} = ${dmax.toFixed(4)}λ.`);
      li(`Vmin is at the left real axis (WTG = 0.5λ ≡ 0): d_min = ${dmin.toFixed(4)}λ, which is λ/4 away from d_max.`);
    }
    if (S.l > 0) li(`Rotate ${S.dir === "wtg" ? "clockwise (WTG)" : "counter-clockwise (WTL)"} by ${S.l}λ on the SWR circle: ${wL.toFixed(4)} ${S.dir === "wtg" ? "+" : "−"} ${S.l} → WTG ${wD.toFixed(4)}λ. Read z = ${cstr(zin)} and multiply by Z₀: Z = ${isFinite(zin[0]) ? cstr(ZinV, 2) : "∞"} Ω.`);
    li(`Admittance: go to the diametrically opposite point (a λ/4 rotation): y_L = ${open ? "0" : cstr(yL)}. Then Y_L = y_L/Z₀.`);
    App.renderMath(steps);
  }
  sync(); draw();
  App.onTheme = draw;
  App.cleanup = () => { if (anim) cancelAnimationFrame(anim); };
};
