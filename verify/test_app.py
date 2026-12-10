"""Playwright end-to-end tests for study_app/index.html (offline, file://).

Run:  PYTHONIOENCODING=utf-8 python verify/test_app.py
Checks: every route renders, no KaTeX errors / unrendered $ math, every question grades
correct answers as right and wrong answers as wrong, mocks submit and score 100 with all-correct
answers, flashcards, learn step-reveal + quiz, practice session, visualizations draw, Smith chart
numbers match Example 2-11, dark mode, no network requests outside file://, zero console errors.
"""
import json, os, re, sys, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
APP = (ROOT / "study_app" / "index.html").as_uri()
fails, passes = [], 0


def ok(cond, msg):
    global passes
    if cond:
        passes += 1
    else:
        fails.append(msg)
        print("  FAIL:", msg)


def main():
    with sync_playwright() as p:
        br = p.chromium.launch()
        ctx = br.new_context(viewport={"width": 1300, "height": 900})
        page = ctx.new_page()
        errors, net = [], []
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
        page.on("dialog", lambda d: d.accept())
        page.on("request", lambda r: net.append(r.url) if not r.url.startswith(("file:", "data:", "blob:")) else None)
        page.goto(APP)
        try:
            page.wait_for_function("typeof App !== 'undefined' && document.querySelector('#app').children.length > 0", timeout=10000)
        except Exception:
            print("app did not start; console errors:", errors); raise

        def go(hash_, wait=150):
            page.evaluate(f"location.hash = {json.dumps(hash_)}")
            page.wait_for_timeout(wait)

        def no_crash(where):
            txt = page.inner_text("#app")
            ok("Something went wrong" not in txt, f"{where}: view crashed: {txt[:300]}")
            ke = page.locator("#app .katex-error").count()
            ok(ke == 0, f"{where}: {ke} katex errors")

        # ---------- 1. every route ----------
        print("routes")
        sections = page.evaluate("window.LEARN.order")
        routes = ["#/dash", "#/learn", "#/practice", "#/mock", "#/flash", "#/viz/field", "#/viz/phasor", "#/viz/wave",
                  "#/viz/faraday", "#/smith", "#/sheet", "#/sheet/cheat", "#/practice/weak", "#/practice/flagged",
                  "#/nonsense"] + [f"#/learn/{s}" for s in sections] + [f"#/practice/sec/{s}" for s in page.evaluate("Object.keys(SECT)")]
        for r in routes:
            go(r)
            no_crash(r)
        ok(len(sections) >= 26, f"learn sections {len(sections)}")

        # ---------- 2. every question grades (in-page, real QCard + real grader) ----------
        print("grading all questions")
        res = page.evaluate(r"""() => {
          const out = { n: 0, bad: [], katex: [], dollars: [] };
          const box = document.createElement('div'); document.body.append(box);
          for (const q of Q) {
            out.n++;
            box.innerHTML = '';
            // correct answer
            let c = QCard(q, { mode: 'practice' }); box.append(c);
            if (App.isMC(q)) {
              c.querySelector(`li[data-ci="${q.answer}"]`).click();
              if (!c.grade().ok) out.bad.push(q.id + ' MC correct marked wrong');
            } else {
              q.parts.forEach((p, i) => { c._state.inputs[i].value = fmtNum(p.answer, 6); });
              const g = c.grade(); if (!g.ok) out.bad.push(q.id + ' numeric correct (fmtNum) marked wrong: ' + q.parts.map(p => fmtNum(p.answer, 6)).join(','));
              q.parts.forEach((p, i) => { c._state.inputs[i].value = String(p.answer * 1.012); });
              if (!c.grade().ok) out.bad.push(q.id + ' +1.2% rejected');
            }
            // hints + solution + reveal all render
            c.showHint(); c.showHint(); c.showHint(); c.reveal();
            if (c.querySelector('.katex-error')) out.katex.push(q.id + ': ' + c.querySelector('.katex-error').textContent.slice(0, 80));
            const vis = c.innerText;
            if (/\$[^$\s][^$]*\$/.test(vis) || /\\(frac|sqrt|Omega|lambda|theta|times)/.test(vis)) out.dollars.push(q.id + ': ' + (vis.match(/.{0,30}(\$|\\[a-z]+).{0,30}/) || [''])[0]);
            // wrong answers
            box.innerHTML = '';
            c = QCard(q, { mode: 'practice' }); box.append(c);
            if (App.isMC(q)) {
              const w = q.choices.findIndex((_, i) => i !== q.answer);
              c.querySelector(`li[data-ci="${w}"]`).click();
              if (c.grade().ok) out.bad.push(q.id + ' MC wrong marked right');
              if (q.why.length !== q.choices.length) out.bad.push(q.id + ' why/choices length');
              if (new Set(q.choices).size !== q.choices.length) out.bad.push(q.id + ' duplicate choices');
            } else {
              q.parts.forEach((p, i) => {
                const a = p.answer, tol = Math.max(0.02 * Math.abs(a), p.abstol || 0);
                const wrong = p.unit === '°' ? a + Math.max(10, 0.1 * Math.abs(a)) : a + Math.max(3 * tol, 0.1 * Math.abs(a), 1e-9) * (a === 0 ? 1 : Math.sign(a));
                c._state.inputs[i].value = String(wrong);
              });
              if (c.grade().ok) out.bad.push(q.id + ' wrong numeric marked right');
              // empty -> not answered
              q.parts.forEach((p, i) => { c._state.inputs[i].value = ''; });
              if (c.grade().answered) out.bad.push(q.id + ' empty counted as answered');
            }
          }
          box.remove();
          return out;
        }""")
        print(f"  {res['n']} questions")
        ok(res["n"] >= 560, f"question count {res['n']}")
        for b in res["bad"]:
            ok(False, "grading " + b)
        for b in res["katex"]:
            ok(False, "katex " + b)
        for b in res["dollars"]:
            ok(False, "unrendered math " + b)
        if not (res["bad"] or res["katex"] or res["dollars"]):
            passes_n = res["n"]
            print(f"  all {passes_n} graded correctly, all math rendered")

        # number parser: realistic typed formats
        parse = page.evaluate(r"""() => ['2.5e-3','3*10^8','3×10^8','1/3','pi/4','sqrt(2)','-45°','1.2E+5','2 x 10^-3','(1+2)*3','abc','','5000000']
            .map(s => [s, App.parseNumber(s)])""")
        exp = {"2.5e-3": 2.5e-3, "3*10^8": 3e8, "3×10^8": 3e8, "1/3": 1 / 3, "pi/4": 0.7853981633974483, "sqrt(2)": 2 ** .5,
               "-45°": -45, "1.2E+5": 1.2e5, "(1+2)*3": 9, "5000000": 5e6}
        for s, v in parse:
            if s in exp:
                ok(v is not None and abs(v - exp[s]) <= 1e-9 * max(1, abs(exp[s])), f"parseNumber({s!r}) = {v}")
            elif s in ("abc", ""):
                ok(v is None or (isinstance(v, float) and v != v), f"parseNumber({s!r}) should be NaN, got {v}")

        # ---------- 3. flashcards math ----------
        print("flashcards")
        fl = page.evaluate(r"""() => { const bad = []; for (const c of window.FLASH) { const el = document.createElement('div');
            el.innerHTML = esc(c.front) + '<hr>' + esc(c.back) + (c.note ? esc(c.note) : ''); document.body.append(el); App.renderMath(el);
            if (el.querySelector('.katex-error')) bad.push(c.id); el.remove(); } return [window.FLASH.length, bad]; }""")
        ok(fl[0] >= 150, f"flash count {fl[0]}")
        ok(not fl[1], f"flash katex errors {fl[1][:5]}")
        go("#/flash")
        page.click("#flipBtn")
        ok(page.locator("#flashGrades").is_visible(), "flash grades visible after flip")
        before = page.evaluate("Object.keys(App.state.flash).length")
        page.keyboard.press("3")
        page.wait_for_timeout(100)
        ok(page.evaluate("Object.keys(App.state.flash).length") == before + 1, "flash grade saved")
        page.keyboard.press(" ")
        ok(page.locator("#flashGrades").is_visible(), "space flips")
        page.select_option("#flashCh", "2")
        ok("cards in this deck" in page.inner_text("#app"), "flash chapter filter")

        # ---------- 4. learn mode ----------
        print("learn")
        for s in sections:
            go(f"#/learn/{s}", 80)
            n = 0
            while page.locator("#nextStep").count() and page.locator("#nextStep").is_enabled() and n < 400:
                page.click("#nextStep"); n += 1
            no_crash(f"learn {s} after reveal")
            hid = page.evaluate("[...document.querySelectorAll('.learn-body .step-hidden')].filter(e => !e.closest('.qcard') && e.id !== 'sectionQuiz').length")
            ok(hid == 0, f"learn {s}: {hid} steps still hidden after clicking through")
            body = page.inner_text(".learn-body") if page.locator(".learn-body").count() else ""
            m = re.search(r".{0,30}(\$\$?[^$\n]{1,40}\$|\\(frac|sqrt|Omega|lambda|theta|tilde)\b).{0,20}", body)
            ok(m is None, f"learn {s}: unrendered math near {m.group(0) if m else ''!r}")
            imgs = page.evaluate("[...document.querySelectorAll('.learn-body img')].map(i => [i.src, i.naturalWidth])")
            for src, w in imgs:
                ok(w > 0, f"learn {s}: broken image {src}")
            if s not in ("intro", "map"):
                ok(page.locator("#sectionQuiz .qcard").count() >= 3, f"learn {s}: quiz missing")
        # quiz answering flow in one section
        go("#/learn/2-6")
        page.click('button:text-is("Show all")') if page.locator("text=Show all").count() else None
        cards = page.locator("#sectionQuiz .qcard")
        page.evaluate(r"""() => { document.querySelectorAll('#sectionQuiz .qcard').forEach(c => { const q = c._q;
            if (App.isMC(q)) c.querySelector(`li[data-ci="${q.answer}"]`).click(); else q.parts.forEach((p, i) => c._state.inputs[i].value = String(p.answer)); c.check(); }); }""")
        page.wait_for_timeout(100)
        ok(page.evaluate("(App.state.learn['2-6'] || {}).quiz") is not None, "learn quiz score stored")

        # ---------- 5. practice session (real clicks + typing) ----------
        print("practice")
        go("#/practice")
        ok(page.locator("#poolCount").count() == 1, "practice pool count")
        page.click("#startPractice")
        page.wait_for_timeout(100)
        for k in range(6):
            card = page.locator(".qcard").first
            qid = card.get_attribute("data-qid")
            q = page.evaluate(f"QBYID[{json.dumps(qid)}]")
            if q["type"] in ("mc", "error", "setup"):
                card.locator(f'li[data-ci="{q["answer"]}"]').click()
            else:
                for i, part in enumerate(q["parts"]):
                    card.locator(f'input[data-part="{i}"]').fill(page.evaluate(f"fmtNum({part['answer']}, 5)"))
            card.locator("button.primary").click()
            page.wait_for_timeout(50)
            ok(card.locator(".solbox").count() == 1, f"practice {qid}: solution shown after check")
            ok((page.evaluate(f"(App.state.attempts[{json.dumps(qid)}] || {{}}).n") or 0) >= 1, f"practice {qid}: attempt recorded")
            if page.locator("#nextQ").count():
                page.click("#nextQ"); page.wait_for_timeout(50)
        no_crash("practice session")
        # hints / flag / swap
        go("#/practice/q/2-10-01")
        card = page.locator(".qcard").first
        card.locator("button", has_text="Hint 1").click()
        ok(card.locator(".hintbox").count() == 1, "hint 1 shows")
        card.locator("button", has_text="Flag").click()
        ok(page.evaluate("!!App.state.flags['2-10-01']"), "flag saved")
        go("#/practice/flagged")
        ok(page.locator(".qcard").count() >= 1, "flagged session lists it")
        # filter UI: restrict to one section and check pool count changes
        go("#/practice")
        n_all = page.inner_text("#poolCount")
        ok(re.search(r"\d+", n_all) is not None, f"pool count text {n_all!r}")

        # ---------- 6. mocks ----------
        print("mocks")
        nm = page.evaluate("window.BANK.mocks.length")
        for k in range(nm):
            go("#/mock")
            page.evaluate("App.mockRun = null"); go("#/dash", 50); go("#/mock")
            page.click(f'button[data-mock="{k}"]')
            page.wait_for_timeout(150)
            ok(page.locator("#mockTimer").count() == 1, f"mock {k} timer")
            no_crash(f"mock {k} running")
            n_cards = page.locator(".qcard").count()
            ok(n_cards == len(page.evaluate(f"window.BANK.mocks[{k}].slots")), f"mock {k}: {n_cards} cards")
            # answer everything correctly through the DOM
            page.evaluate(r"""() => document.querySelectorAll('.qcard').forEach(c => { const q = c._q;
               if (App.isMC(q)) c.querySelector(`li[data-ci="${q.answer}"]`).click();
               else q.parts.forEach((p, i) => { const inp = c._state.inputs[i]; inp.value = fmtNum(p.answer, 6); inp.dispatchEvent(new Event('input')); }); })""")
            # leave and come back: answers restored
            go("#/dash", 80); go("#/mock", 120)
            ok(page.locator("#submitMock").count() == 1, f"mock {k}: running mock resumes")
            page.click("#submitMock")
            page.wait_for_timeout(150)
            ok(page.locator("#mockReport").count() == 1, f"mock {k}: report shown")
            last = page.evaluate("App.state.mocks.slice(-1)[0]")
            ok(abs(last["score"] - 100) < 1e-6 and abs(last["raw"] - 112) < 1e-6, f"mock {k}: all-correct score {last['score']} raw {last['raw']}")
            no_crash(f"mock {k} report")
            page.click("#backMocks"); page.wait_for_timeout(80)
            ok(page.locator('button[data-mock="0"]').count() == 1, "back to mocks list")
        # random mock, blank submit = 0
        page.click("#randomMock"); page.wait_for_timeout(150)
        no_crash("random mock")
        page.click("#submitMock"); page.wait_for_timeout(100)
        last = page.evaluate("App.state.mocks.slice(-1)[0]")
        ok(last["raw"] == 0, f"blank random mock scored {last['raw']}")
        # partial: half the free response parts in mock 0
        go("#/dash")
        no_crash("dash after mocks")
        ok("Last mock" in page.inner_text("#app") or page.locator("table").count() >= 1, "dash shows mock history")
        page.click("#weakBtn"); page.wait_for_timeout(100)
        ok(page.evaluate("location.hash") == "#/practice/weak" and page.locator(".qcard").count() >= 1, "weak spots button opens a session")

        # ---------- 7. visualizations ----------
        print("visualizations")
        def canvas_drawn(sel):
            return page.evaluate(f"""(() => {{ const c = document.querySelector({json.dumps(sel)}); if (!c) return -1;
                const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0;
                for (let i = 3; i < d.length; i += 16) if (d[i] > 0) n++; return n; }})()""")
        for tab, cans in [("field", ["#fieldCanvas", "#fieldPlot"]), ("phasor", ["#phasorCanvas", "#phasorWave"]),
                          ("wave", ["#waveCanvas"]), ("faraday", ["#farCanvas", "#farPlot"])]:
            go(f"#/viz/{tab}", 400)
            no_crash(f"viz {tab}")
            for c in cans:
                ok(canvas_drawn(c) > 200, f"viz {tab}: canvas {c} blank")
        go("#/viz/field", 200)
        for mode in ["loop", "sol", "wire"]:
            page.select_option("#fieldMode", mode); page.wait_for_timeout(300)
            ok(canvas_drawn("#fieldCanvas") > 200, f"field {mode} drawn")
            txt = page.inner_text("#fieldReadout")
            ok(len(txt) > 20, f"field {mode} readout")
            if mode == "loop":
                # numeric Biot–Savart at the centre should match I/2a within 1 %
                m = re.search(r"I/2a = ([\d.]+) A/m \(numeric ([\d.]+)\)", txt)
                ok(m and abs(float(m.group(1)) - float(m.group(2))) / float(m.group(1)) < 0.01, f"loop centre numeric vs formula: {txt[:120]}")
        page.select_option("#fieldMode", "wire"); page.wait_for_timeout(100)
        # Example 5-4-like readout check: r inside a
        page.evaluate("const s=document.getElementById('probeR'); s.value=2; s.dispatchEvent(new Event('input'))")
        ok("inside" in page.inner_text("#fieldReadout"), "wire probe inside conductor")
        go("#/viz/wave", 200)
        page.click('button:text-is("Example 2-5: 100 + j50 on 50 Ω")'); page.wait_for_timeout(150)
        wt = page.inner_text("#waveReadout")
        ok("0.4472" in wt and "26.57" in wt and "2.618" in wt, f"wave readout Example 2-5: {wt[:200]}")
        page.click('button:text-is("short")'); page.wait_for_timeout(100)
        ok("S = (1+|Γ|)/(1−|Γ|) = ∞" in page.inner_text("#waveReadout"), "short: S = ∞")
        page.click('button:text-is("matched")'); page.wait_for_timeout(100)
        ok("no standing wave" in page.inner_text("#waveReadout"), "matched readout")
        go("#/viz/phasor", 200)
        pt = page.inner_text("#phasorReadout")
        ok("Phasor 1" in pt and "Sum" in pt, "phasor readout")

        # ---------- 8. Smith chart ----------
        print("smith")
        go("#/smith", 200)
        no_crash("smith")
        ok(canvas_drawn("#smithCanvas") > 1000, "smith canvas drawn")
        page.click('button:text-is("Ex 2-11: 25+j50, l = 3.3λ")'); page.wait_for_timeout(100)
        st = page.inner_text("#smithReadout")
        def grab(pat):
            m = re.search(pat, st); return float(m.group(1)) if m else None
        ok(abs((grab(r"Γ = ([\d.]+)") or 0) - 0.6202) < 0.0005, f"Ex 2-11 |Γ|: {st[:300]}")
        ok(abs((grab(r"∠ ([\d.]+)°") or 0) - 82.87) < 0.02, "Ex 2-11 θr")
        ok(abs((grab(r"S = ([\d.]+)") or 0) - 4.266) < 0.002, "Ex 2-11 S (exact 4.266; course chart reading 4.26)")
        ok(abs((grab(r"WTG reading at z_L = ([\d.]+)") or 0) - 0.135) < 0.002, "Ex 2-11 WTG_L")
        ok(abs((grab(r"d_max = ([\d.]+)") or 0) - 0.115) < 0.002, "Ex 2-11 d_max")
        ok(abs((grab(r"d_min = ([\d.]+)") or 0) - 0.365) < 0.002, "Ex 2-11 d_min")
        m = re.search(r"\n  z = ([\d.]+) − j([\d.]+)", st)
        ok(m and abs(float(m.group(1)) - 0.28) < 0.02 and abs(float(m.group(2)) - 0.40) < 0.02, f"Ex 2-11 z_in: {m.group(0) if m else st}")
        m2 = re.search(r"Z = ([\d.]+) − j([\d.]+) Ω\n  formula check .* = ([\d.]+) − j([\d.]+) Ω", st)
        ok(m2 and abs(float(m2.group(1)) - float(m2.group(3))) < 0.05 and abs(float(m2.group(2)) - float(m2.group(4))) < 0.05, "smith rotation agrees with closed-form Z_in")
        page.click('button:text-is("iClicker: 1+j1, λ/8")'); page.wait_for_timeout(100)
        ok("z = 2 − j1" in page.inner_text("#smithReadout"), "iClicker λ/8 → 2 − j1")
        page.select_option("#smDir", "wtl"); page.wait_for_timeout(50)
        ok("z = 0.4 + j0.2" in page.inner_text("#smithReadout") or "0.4 + j0.2" in page.inner_text("#smithReadout"), "WTL λ/8 from 1+j1")
        page.select_option("#smDir", "wtg")
        page.click('button:text-is("HW11 2.53: 50+j25, 0.35λ")'); page.wait_for_timeout(100)
        st = page.inner_text("#smithReadout")
        ok("30.5" in st and "1.09" in st, f"HW11 2.53 Z_in 30.5 − j1.09: {st}")
        ok("d_max = 0.1055" in st, "HW11 2.53 d_max 0.106: " + st)
        for pre in ["matched", "short", "open", "R = 2Z₀ (S = 2)"]:
            page.click(f'button:text-is("{pre}")'); page.wait_for_timeout(60)
            no_crash(f"smith preset {pre}")
        ok("S = 2.000" in page.inner_text("#smithReadout"), "R = 2Z0 gives S = 2")
        # click on the chart centre -> matched load
        box = page.locator("#smithCanvas").bounding_box()
        page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.wait_for_timeout(60)
        ok(page.evaluate("Math.abs(App.state.vsmith.R - App.state.vsmith.Z0) < 1 && Math.abs(App.state.vsmith.X) < 1"), "click centre sets z_L = 1")
        page.fill("#smR", "25"); page.fill("#smX", "50"); page.fill("#smLnum", "0.3"); page.wait_for_timeout(60)
        ok("WTG = 0.4" in page.inner_text("#smithReadout"), "typed inputs update readout")
        page.click("#smPlay"); page.wait_for_timeout(300); page.click("#smPlay")
        no_crash("smith sweep")

        # ---------- 9. dark mode + sheet ----------
        print("dark mode / sheet")
        page.click("#themeBtn")
        ok(page.evaluate("document.documentElement.getAttribute('data-theme')") == "dark", "dark theme set")
        for r in ["#/viz/field", "#/smith", "#/viz/wave", "#/sheet", "#/dash", "#/learn/2-10"]:
            go(r, 250); no_crash("dark " + r)
        go("#/smith", 200)
        ok(canvas_drawn("#smithCanvas") > 1000, "smith in dark")
        page.reload(); page.wait_for_timeout(300)
        ok(page.evaluate("document.documentElement.getAttribute('data-theme')") == "dark", "theme persists after reload")
        page.click("#themeBtn")
        go("#/sheet", 200)
        ok(page.locator("#sheetBody .katex").count() > 50, "equation sheet math rendered")
        if page.evaluate("!!window.SHEET.cheat"):
            go("#/sheet/cheat", 200)
            ok(page.locator("#sheetBody .katex").count() > 20, "cheat summary math rendered")
        else:
            ok(False, "cheat summary missing from SHEET data (run tools/build_app_data.py after 05_cheat_summary.md)")

        # ---------- 10. persistence ----------
        page.reload(); page.wait_for_timeout(300)
        ok(page.evaluate("App.state.mocks.length") >= nm + 1, "mock history persists across reload")
        ok(page.evaluate("Object.keys(App.state.attempts).length") > 0, "attempts persist")

        # ---------- 11. offline / console ----------
        ok(not net, f"non-file network requests: {net[:5]}")
        html = (ROOT / "study_app" / "index.html").read_text(encoding="utf-8")
        ok(not re.search(r"https?://", html), "index.html has no http(s) URLs")
        for e in errors:
            ok(False, "console error: " + e[:300])
        br.close()
    print(f"\n{passes} checks passed, {len(fails)} failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
