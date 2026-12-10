"""Markdown -> HTML that leaves $...$ / $$...$$ LaTeX untouched (for KaTeX auto-render)."""
import html
import re

import markdown

_MATH = re.compile(r"(\$\$.+?\$\$|\$[^$\n]+?\$)", re.S)
_PH = "KQXMATH{}ZQK"


def _double_indent(text):
    """The guides indent nested lists by 2 spaces; Python-Markdown needs 4."""
    out = []
    for ln in text.split("\n"):
        m = re.match(r"^( +)(\S.*)$", ln)
        out.append(" " * (2 * len(m.group(1))) + m.group(2) if m else ln)
    return "\n".join(out)


def md_to_html(text):
    store = []

    def keep(m):
        store.append(m.group(0))
        return _PH.format(len(store) - 1)

    protected = _MATH.sub(keep, _double_indent(text))
    out = markdown.markdown(protected, extensions=["tables", "fenced_code", "sane_lists"])

    def restore(m):
        s = store[int(m.group(1))]
        if s.startswith("$$"):
            return '<div class="dmath">' + html.escape(s, quote=False) + "</div>"
        return html.escape(s, quote=False)

    out = re.sub(_PH.format(r"(\d+)"), restore, out)
    # a display-math div must not sit inside <p>
    out = re.sub(r"<p>\s*(<div class=\"dmath\">.*?</div>)\s*</p>", r"\1", out, flags=re.S)
    assert "KQXMATH" not in out
    return out
