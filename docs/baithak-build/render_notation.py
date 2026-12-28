#!/usr/bin/env python3
"""Render a swar-notation markdown file to HTML -- faithfully.

The md is the source of truth. Every physical line inside the md's ``` block is
rendered as one line in the HTML with its text kept EXACTLY (every swar, beat
marker, comma, chikari digit, lyric and the column alignment / indentation).
The renderer only wraps spans around parts of a line for colour and styling; it
never drops, reorders or rewrites characters.  verify_notation_html.py proves it.

Line types (inside the ``` block):
  * blank line or a line containing [SPACE]  -> vertical gap
  * line starting at column 0 (no time)      -> section heading
  * anything else                            -> notation line
      "    0:33   (1)sa ri ..."  time line
      "           (1)pa 1 2 ..." continuation line (no time)
Analysis comments (⚠ ... / (?) ...) are md-only and are cut from the html
(none exist in the code blocks today).

Usage (CLI):  render_notation.py <notation.md> <out.html>
              -> standalone, self-contained HTML page (the downloadable file)
As a module:  parse(md_text) / fragment(doc) / legend_html(doc) / howto_html() / standalone(doc)
              (used by the sitarsiva.in baithak page builder)
"""
import html as H
import re
import sys
import unicodedata
from pathlib import Path

PREFIX_COLS = 11            # "    0:33   " -- width of the indent+time column in the md
COMMENT = re.compile(r"\s*(?:⚠|\(\?\)).*$")
TIME_LINE = re.compile(r"^(\s+)(\d{1,2}:\d{2})(\s+)(.*)$")
RUN = re.compile(r"\s+|\(\d+\)|[^\s(]+|\(")
SWAR = r"(?:sa|ri|ga|ma|pa|dha|ni)'?"
SWAR_RUN = re.compile(rf"^{SWAR}(?:[-,.]+{SWAR})*[,.]?$")
CHIKARI = re.compile(r"^[1-9][,.]?$")
HOLD = re.compile(r"^_[,.]?$")


def nfc(s: str) -> str:
    # NFC composes d+dot-below -> ḍ and m+dot-below -> ṃ ; p+dot-below has no
    # precomposed form and correctly stays "p" + U+0323 (NOT ṗ, which is dot ABOVE)
    return unicodedata.normalize("NFC", s)


def plain(s: str) -> str:
    """letters without dot-below marks, only for classifying tokens"""
    return "".join(c for c in unicodedata.normalize("NFD", s) if c != "\u0323")


# ---------------------------------------------------------------- parsing ----
def parse(md_text: str) -> dict:
    text = nfc(md_text).replace("\r\n", "\n")
    lines = text.split("\n")
    title = lines[0].lstrip("#").strip()
    head = text.split("```", 1)[0]
    m = re.search(r"```\n(.*?)\n```", text, re.S)
    if not m:
        raise SystemExit("no ``` notation block found")
    code = m.group(1).split("\n")

    legend = []                                   # (label, text) from the md header
    for raw in head.split("\n")[1:]:
        s = raw.strip()
        if not s:
            continue
        lm = re.match(r"^\*\*(.+?):?\*\*:?\s*(.*)$", s)
        if lm:
            label, body = lm.group(1).rstrip(":"), lm.group(2).strip()
            if label.startswith("Marks"):         # explains ⚠/(?) -> md-only
                continue
            body = re.sub(r"\s*·?\s*(?:⚠|\(\?\)).*$", "", body).rstrip(" ·")
            legend.append((label, body))
        else:                                     # plain line, e.g. "150 beats per minute"
            legend.append(("", s))

    items, stripped = [], 0                       # ("gap",) ("h", text) ("l", line)
    for raw in code:
        line = raw.rstrip()
        cm = COMMENT.search(line)
        if cm:
            stripped += 1
            line = line[:cm.start()].rstrip()
        if not line.strip() or "[SPACE]" in line:
            items.append(("gap",))
        elif not line[0].isspace() and not TIME_LINE.match(line):
            items.append(("h", line))
        else:
            items.append(("l", line))
    return {"title": title, "legend": legend, "items": items, "comments_cut": stripped}


# --------------------------------------------------------------- rendering ---
def classify(run: str) -> str:
    p = plain(run)
    if CHIKARI.match(p):
        return "ck"
    if HOLD.match(p):
        return "hd"
    if SWAR_RUN.match(p):
        return ""
    return "ly"


def content_html(s: str) -> str:
    out = []
    for m in RUN.finditer(s):
        tok = m.group(0)
        e = H.escape(tok, quote=False)
        if tok.isspace() or tok == "(":
            out.append(e)
        elif re.fullmatch(r"\(\d+\)", tok):
            out.append(f'<span class="bt">{e}</span>')
        else:
            cls = classify(tok) or "s"            # s = swar run
            out.append(f'<span class="{cls}">{e}</span>')
    assert "".join(H.unescape(re.sub(r"<[^>]+>", "", x)) for x in out) == s
    return "".join(out)


def line_html(line: str) -> str:
    tm = TIME_LINE.match(line)
    if tm:
        lead, time, sp, rest = tm.groups()
        pre = (f'<span class="in">{lead}</span><span class="t">{time}</span>'
               f'<span class="in">{sp}</span>')
        extra = ""
    else:
        n = len(line) - len(line.lstrip())
        lead, rest = line[:n], line[n:]
        pre = f'<span class="in">{lead[:PREFIX_COLS]}</span>'
        extra = lead[PREFIX_COLS:]
    xi = f'<span class="xi">{extra}</span>' if extra else ""
    lyric = classify(rest.split()[0]) == "ly" if rest.split() else False
    cls = "l sah" if lyric else "l"
    return (f'<div class="{cls}"><span class="p">{pre}</span>'
            f'<span class="c">{xi}{content_html(rest)}</span></div>')


def fragment(doc: dict) -> str:
    """notation lines only (no wrapper) -- shared by standalone + baithak page"""
    out = []
    for it in doc["items"]:
        if it[0] == "gap":
            out.append('<div class="g"></div>')
        elif it[0] == "h":
            out.append(f'<div class="h">{H.escape(it[1], quote=False)}</div>')
        else:
            out.append(line_html(it[1]))
    return "\n".join(out)


BOLD = re.compile(r"\*\*(.+?)\*\*")


def legend_html(doc: dict) -> str:
    """the md header lines (Facts ...); **x** in the md -> <strong>x</strong>"""
    rows = []
    for label, body in doc["legend"]:
        lab = f"<b>{H.escape(label)}:</b> " if label else ""
        txt = BOLD.sub(r"<strong>\1</strong>", H.escape(body, quote=False))
        rows.append(f"<p>{lab}{txt}</p>")
    return "\n".join(rows)


# How to read the notation -- the same for every piece, so it is NOT in the md
# headers; shown once on the baithak page and at the top of every download.
HOWTO = [
    '<strong>Sa = C#</strong> for every piece',
    '<span class="sw">(n)</span> before a swar &mdash; that swar lands on beat <i>n</i> of the taal (beat 1 = sam)',
    '<span class="sw">sa\'</span> = taar (high) &middot; <span class="sw">\u1e0dha p\u0323a \u1e43a</span> (dot under) = mandra (low) &middot; no mark = madhya '
    '(octaves are not marked yet in Shakti Sahita Ganapatim and Shiv Kailash)',
    '<span class="sw">n\u0332i\u0332</span> (underlined) = komal',
    '<span class="sw">_</span> = note held one beat &middot; <span class="sw">,</span> = finger movement changes',
    '<span class="sw">ri-ri</span> = two fast notes &middot; <span class="sw">/</span> = new group',
    '<span class="sw ck">1 2 3 4 5</span> (gold digits) = chikari strokes',
    '<span class="sw ly">Italic text</span> = sahitya (the sung words)',
    '<span class="sw">m:ss</span> (left column) = time in the recording where the line begins',
]


def howto_html() -> str:
    return "<ul>\n" + "\n".join(f"<li>{x}</li>" for x in HOWTO) + "\n</ul>"


NOTATION_CSS = """
.nt{font-family:Menlo,"SF Mono",Consolas,"DejaVu Sans Mono","Roboto Mono",monospace;font-size:13.5px;line-height:1.6;color:#2a1a14}
.nt .h{font-family:Georgia,"Times New Roman",serif;font-weight:700;font-size:1.08em;color:#6B0F1A;
  margin:14px 0 4px;padding:2px 10px;border-left:3px solid #C9A84C;background:linear-gradient(90deg,rgba(201,168,76,.22),rgba(201,168,76,0))}
.nt > .h:first-child{margin-top:0}
.nt .g{height:.55em}
.nt .l{display:flex;align-items:baseline}
.nt .p{flex:0 0 auto;white-space:pre}
.nt .c{flex:1 1 0;min-width:0;white-space:pre-wrap}
.nt .c span{white-space:pre}          /* wrap only at spaces, never inside ma-ma / ri',dha */
.nt .t{color:#9a7b1f;font-weight:700}
.nt .bt{color:#9a7b1f;font-weight:700}
.nt .ck{color:#b38f2c}
.nt .hd{color:#a89677}
.nt .ly{font-family:Georgia,"Times New Roman",serif;font-style:italic;color:#8B1A2B}
@media (max-width:700px){
 /* phones: narrower time column (leading md spaces hidden, text unchanged) and a
    compressed staircase indent; long lines wrap inside the swar column */
 .nt{font-size:12px}
 .nt .p{flex:0 0 5.5ch}
 .nt .p .in{display:none}
 .nt .xi{font-size:.4em}
}
"""

PAGE_CSS = """
*{box-sizing:border-box}
body{margin:0;background:#FFFDF7;color:#2C2C2C;font:15px/1.6 Georgia,"Times New Roman",serif;-webkit-text-size-adjust:100%}
.wrap{max-width:1000px;margin:0 auto;padding:22px 18px 40px}
h1{font-size:1.35rem;line-height:1.3;color:#6B0F1A;margin:0 0 10px;padding-bottom:8px;border-bottom:2px solid #C9A84C}
.leg{background:#FDF6E3;border-left:4px solid #C9A84C;border-radius:0 8px 8px 0;padding:10px 14px;margin:0 0 16px;font-size:.9rem}
.leg p{margin:2px 0} .leg b,.leg strong{color:#6B0F1A}
.how{border:1px dashed rgba(201,168,76,.7);border-radius:8px;padding:8px 14px;margin:0 0 12px;font-size:.78rem;color:#6B5B4F}
.how h2{font-size:.85rem;color:#6B0F1A;margin:0 0 4px}
.how ul{margin:0;padding:0 0 0 16px;columns:2 300px;column-gap:24px} .how li{margin:1px 0;break-inside:avoid}
.how .sw{font-family:Menlo,"SF Mono",Consolas,monospace;font-weight:700;color:#2a1a14} .how .ck{color:#b38f2c}
.how .ly{font-family:Georgia,serif;font-style:italic;font-weight:400;color:#8B1A2B}
.box{background:#fff;border:1px solid rgba(201,168,76,.45);border-radius:10px;padding:14px 16px;overflow-x:auto}
.ft{margin-top:14px;font-size:.8rem;color:#6B5B4F;text-align:center}
@media (max-width:700px){.wrap{padding:14px 10px 30px}.box{padding:10px 8px}}
@media (prefers-color-scheme:dark){
 body{background:#17100d;color:#e8dccb} h1{color:#e8c46a}
 .leg{background:#241a14;color:#e8dccb} .leg b,.leg strong{color:#e8c46a}
 .how{color:#cbbfae} .how h2{color:#e8c46a} .how .sw{color:#efe3d0} .how .ck{color:#c9a84c} .how .ly{color:#f2a3a3}
 .box{background:#1d1511;border-color:#5a4520}
 .nt{color:#efe3d0} .nt .h{color:#f0c96b;background:linear-gradient(90deg,rgba(201,168,76,.18),rgba(201,168,76,0))}
 .nt .t,.nt .bt{color:#d9b24f} .nt .ck{color:#c9a84c} .nt .hd{color:#8f8064} .nt .ly{color:#f2a3a3}
}
@media print{
 @page{size:A4 portrait;margin:10mm}
 body{background:#fff;font-size:11px} .wrap{max-width:none;padding:0}
 .box{border:none;padding:0;overflow:visible} .nt{font-size:10px;line-height:1.4}
 .nt .h,.nt .l{break-inside:avoid} .nt .h{break-after:avoid}
}
"""


def standalone(doc: dict) -> str:
    t = H.escape(doc["title"])
    return ("<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            "<meta name=\"robots\" content=\"noindex, nofollow\">"
            f"<title>{t}</title><style>{PAGE_CSS}{NOTATION_CSS}</style></head>\n<body><div class=\"wrap\">"
            f"<h1>{t}</h1>\n<div class=\"how\"><h2>How to read the notation</h2>\n{howto_html()}\n</div>\n"
            f"<div class=\"leg\">\n{legend_html(doc)}\n</div>\n"
            f"<div class=\"box\"><div class=\"nt\">\n{fragment(doc)}\n</div></div>\n"
            "<p class=\"ft\">SRK Academy of Music</p></div></body></html>\n")


def main(md_path, html_path):
    doc = parse(Path(md_path).read_text(encoding="utf-8"))
    Path(html_path).write_text(standalone(doc), encoding="utf-8")
    n = sum(1 for i in doc["items"] if i[0] == "l")
    print(f"wrote {html_path}  ({n} notation lines, {doc['comments_cut']} analysis comments cut)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
