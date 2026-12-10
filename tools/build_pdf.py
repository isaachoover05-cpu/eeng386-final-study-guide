"""Build EENG386_Final_Study_Pack.pdf: all study documents in exam-prep order, KaTeX math (local),
figures, a table of contents with real page numbers, and page numbers in the footer.

Two passes: (1) print with placeholder TOC numbers and invisible per-heading markers, find each marker's
page with PyMuPDF; (2) print again with the real numbers. The TOC has a fixed length, so pages don't shift.
"""
import html, pathlib, re, sys, tempfile
import fitz  # PyMuPDF
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mdmath import md_to_html

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "EENG386_Final_Study_Pack.pdf"
KATEX = (ROOT / "study_app" / "vendor" / "katex").as_uri()
DOCS = [("01_exam_analysis.md", "Exam analysis"), ("02_study_guide.md", "Study guide"), ("05_cheat_summary.md", "Cheat summary"),
        ("06_equation_sheet_annotated.md", "Annotated equation sheet"), ("03_mock_finals.md", "Mock finals"),
        ("04_mock_solutions.md", "Mock solutions"), ("07_coverage_checklist.md", "Coverage checklist"), ("08_study_plan.md", "Study plan")]

CSS = """
@page { size: Letter; margin: 16mm 15mm 18mm 15mm; }
body { font-family: "Segoe UI", system-ui, sans-serif; font-size: 10.2pt; line-height: 1.38; color: #111; }
h1 { font-size: 19pt; border-bottom: 2px solid #2f6db5; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 14pt; color: #1d4f8f; margin-top: 18px; break-after: avoid; }
h3 { font-size: 11.5pt; margin-top: 12px; break-after: avoid; }
section.doc { break-before: page; }
table { border-collapse: collapse; margin: 6px 0; font-size: 9pt; width: 100%; }
th, td { border: 1px solid #bbb; padding: 3px 5px; vertical-align: top; }
th { background: #eef2f8; }
tr { break-inside: avoid; }
img { max-width: 78%; display: block; margin: 8px auto; break-inside: avoid; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #f2f2f2; padding: 0 2px; }
pre { background: #f6f6f6; padding: 6px; font-size: 8.5pt; white-space: pre-wrap; }
.dmath { margin: 4px 0; overflow-x: hidden; }
.katex { font-size: 1.05em; }
.katex-display { margin: 4px 0; }
li { margin: 1px 0; }
.mk { font-size: 1px; color: #fff; line-height: 0; }
.cover { text-align: center; padding-top: 140px; }
.cover h1 { border: none; font-size: 28pt; }
.toc { break-before: page; }
.toc h1 { font-size: 18pt; }
.toc .row { display: flex; font-size: 10pt; margin: 1px 0; }
.toc .row.l1 { font-weight: 700; margin-top: 7px; font-size: 11pt; }
.toc .row.l2 { padding-left: 18px; }
.toc .row .t { flex: 0 1 auto; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.toc .row .dots { flex: 1; border-bottom: 1px dotted #888; margin: 0 4px 4px; }
.toc .row .p { flex: 0 0 auto; width: 28px; text-align: right; }
"""


def build_html(pages):
    toc, body = [], []
    n = 0
    for k, (fn, title) in enumerate(DOCS):
        md = (ROOT / fn).read_text(encoding="utf-8")
        h = md_to_html(md)
        h = re.sub(r'src="figures/', f'src="{(ROOT / "figures").as_uri()}/', h)
        mid = f"QQM{n:03d}QQ"; n += 1
        toc.append(("l1", f"{k + 1}. {title}", mid))
        # markers on level-2 headings of every doc (they are the sections)

        def h2(m):
            nonlocal n
            text = re.sub(r"<[^>]+>", "", m.group(1))
            mk = f"QQM{n:03d}QQ"; n += 1
            toc.append(("l2", html.unescape(text), mk))
            return f'<h2><span class="mk">{mk}</span>{m.group(1)}</h2>'
        if fn in ("02_study_guide.md", "03_mock_finals.md", "04_mock_solutions.md", "06_equation_sheet_annotated.md"):
            h = re.sub(r"<h2>(.*?)</h2>", h2, h)
        body.append(f'<section class="doc"><span class="mk">{mid}</span>{h}</section>')
    rows = []
    for lvl, t, mk in toc:
        p = pages.get(mk, "000")
        rows.append(f'<div class="row {lvl}"><span class="t">{html.escape(t)}</span><span class="dots"></span><span class="p">{p}</span></div>')
    cover = ('<div class="cover"><h1>EENG 386 Final: Study Pack</h1><p style="font-size:14pt">Electromagnetic Fields and Waves (Prof. Hung-Yu Yang), Fall 2026</p>'
             '<p style="font-size:13pt">Final exam: Saturday, December 12, 2026</p>'
             '<p style="margin-top:40px">Scope: 5-1 to 5-5, 5-7, 5-8 · 6-1, 6-2, 6-3, 6-6 · 1-4, 1-5, 1-6 · 7-1 · 2-1 to 2-4, 2-6 to 2-10</p>'
             '<p style="color:#555;margin-top:60px">Built only from your course files. Every number was verified in Python (<code>verify/</code>).<br>'
             'The interactive version is <code>study_app/index.html</code>. Open questions are in <code>questions_for_me.md</code>.</p></div>')
    doc = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>EENG 386 Final Study Pack</title>'
           f'<link rel="stylesheet" href="{KATEX}/katex.min.css"><style>{CSS}</style>'
           f'<script src="{KATEX}/katex.min.js"></script><script src="{KATEX}/contrib/auto-render.min.js"></script></head><body>'
           f'{cover}<div class="toc"><h1>Contents</h1>{"".join(rows)}</div>{"".join(body)}</body></html>')
    return doc, [mk for _, _, mk in toc]


def render(page, doc_html, path):
    tmp = pathlib.Path(tempfile.gettempdir()) / "eeng386_print.html"
    tmp.write_text(doc_html, encoding="utf-8")
    page.goto(tmp.as_uri())
    page.evaluate("""() => renderMathInElement(document.body, {delimiters: [{left: '$$', right: '$$', display: true}, {left: '$', right: '$', display: false}], throwOnError: false})""")
    page.wait_for_function("document.fonts.status === 'loaded'")
    page.wait_for_timeout(300)
    errs = page.evaluate("[...document.querySelectorAll('.katex-error')].map(e => e.textContent.slice(0, 80))")
    broken = page.evaluate("[...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)")
    leftover = page.evaluate(r"""(() => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); const bad = []; let n;
        while ((n = w.nextNode())) { if (n.parentElement.closest('.katex, code, pre')) continue; const t = n.textContent;
          if (/\$[^$]+\$/.test(t) || /\\(frac|sqrt|times|Omega|lambda|theta|mu|varepsilon)\b/.test(t)) bad.push(t.trim().slice(0, 90)); } return bad; })()""")
    page.pdf(path=str(path), format="Letter", print_background=True, display_header_footer=True,
             header_template="<span></span>",
             footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#666;">EENG 386 Final Study Pack · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>',
             margin={"top": "16mm", "bottom": "18mm", "left": "15mm", "right": "15mm"})
    return errs, broken, leftover


def main():
    with sync_playwright() as p:
        br = p.chromium.launch()
        page = br.new_page()
        doc1, markers = build_html({})
        e, b, l = render(page, doc1, OUT)
        pdf = fitz.open(str(OUT))
        pages = {}
        for i, pg in enumerate(pdf):
            txt = pg.get_text()
            for mk in re.findall(r"QQM\d{3}QQ", txt):
                pages.setdefault(mk, str(i + 1))
        n1 = pdf.page_count
        pdf.close()
        missing = [m for m in markers if m not in pages]
        doc2, _ = build_html(pages)
        e, b, l = render(page, doc2, OUT)
        br.close()
    pdf = fitz.open(str(OUT))
    n2 = pdf.page_count
    # confirm pass-2 markers landed on the same pages as their TOC numbers
    moved = 0
    for i, pg in enumerate(pdf):
        for mk in re.findall(r"QQM\d{3}QQ", pg.get_text()):
            if pages.get(mk) != str(i + 1):
                moved += 1
    pdf.close()
    print(f"pages: pass1 {n1}, pass2 {n2}; TOC entries {len(markers)}, missing markers {len(missing)}, moved {moved}")
    print(f"katex errors: {len(e)} {e[:5]}")
    print(f"broken images: {len(b)} {b[:3]}")
    print(f"unrendered TeX text nodes: {len(l)}")
    for x in l[:15]:
        print("   ", x)
    print("wrote", OUT)
    return 1 if (e or b or missing or moved) else 0


if __name__ == "__main__":
    sys.exit(main())
