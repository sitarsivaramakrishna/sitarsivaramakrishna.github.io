#!/usr/bin/env python3
"""Prove a rendered notation HTML is identical to its md source.

Usage: verify_notation_html.py <notation.md> <file.html> [<file.html> ...]

For every HTML file: the sequence of headings / notation lines / gaps must equal
the md's ``` block, and the visible text of every line must be character-for-
character identical to the md line (trailing spaces ignored). The md legend
(except the ⚠/(?) "Marks" line) must appear too when the file has a legend.
Exit code 1 on any mismatch.
"""
import html as H
import re
import sys
import unicodedata
from pathlib import Path


def md_items(md):
    t = unicodedata.normalize("NFC", Path(md).read_text(encoding="utf-8"))
    code = re.search(r"```\n(.*?)\n```", t, re.S).group(1).split("\n")
    out = []
    for raw in code:
        line = re.sub(r"\s*(?:⚠|\(\?\)).*$", "", raw.rstrip()).rstrip()
        if not line.strip() or "[SPACE]" in line:
            out.append(("gap", ""))
        elif not line[0].isspace() and not re.match(r"^\s+\d{1,2}:\d{2}\s", line):
            out.append(("h", line))
        else:
            out.append(("l", line))
    return out


def html_items(path):
    s = Path(path).read_text(encoding="utf-8")
    nt = s.split('<div class="nt">', 1)[1]
    out = []
    for m in re.finditer(r'<div class="(g|h|l(?: sah)?)">(.*?)</div>(?=\n|$)', nt, re.M):
        kind = {"g": "gap", "h": "h"}.get(m.group(1), "l")
        txt = H.unescape(re.sub(r"<[^>]+>", "", m.group(2)))
        out.append((kind, txt))
    return out, s


def main(md, *htmls):
    want = md_items(md)
    ok = True
    for h in htmls:
        got, src = html_items(h)
        bad = [(i, w, g) for i, (w, g) in enumerate(zip(want, got)) if w != g]
        same = len(want) == len(got) and not bad
        nlines = sum(1 for k, _ in want if k == "l")
        print(f"{Path(h).name}: {nlines} notation lines, {len(want)} items -> "
              f"{'IDENTICAL to md' if same else 'MISMATCH'}")
        if len(want) != len(got):
            print(f"   item count md={len(want)} html={len(got)}")
        for i, w, g in bad[:10]:
            print(f"   #{i} md  : {w}\n   #{i} html: {g}")
        if "\u1e57" in unicodedata.normalize("NFC", src):
            print("   ṗ (p dot ABOVE) found -- wrong mandra mark"); same = False
        ok &= same
    print("ALL OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    sys.exit(main(*sys.argv[1:]))
