#!/usr/bin/env python3
"""Verify baithak.html AND the downloadable notation files against the md sources.

Run after build.py:  python3 docs/baithak-build/verify.py
Every notation line on the page and in each download must be character-for-
character identical to its md line (see verify_notation_html.py).
"""
import pathlib, re, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import verify_notation_html as V

SOURCES = ['Shakti-Sahita-Ganapatim-notation.md', 'Durga-ektal-notation.md', 'Durga-teen-taal-notation.md', 'Shiv-Kailash-notation.md']  # page order

page = (ROOT / 'baithak.html').read_text(encoding='utf-8')
blocks = re.findall(r'<div class="nt">\n(.*?)\n\s*</div>\n\s*</div>', page, re.S)
assert len(blocks) == len(SOURCES), f'expected {len(SOURCES)} notation blocks, found {len(blocks)}'

rc = 0
with tempfile.TemporaryDirectory() as td:
    for md, block in zip(SOURCES, blocks):
        frag = pathlib.Path(td) / ('baithak.html#' + md.replace('.md', ''))
        frag.write_text('<div class="nt">\n' + block + '\n', encoding='utf-8')
        download = ROOT / 'assets/baithak/notes' / md.replace('.md', '.html')
        rc |= V.main(str(HERE / 'sources' / md), str(frag), str(download))
        served = download.with_suffix('.txt')
        assert served.read_bytes() == download.read_bytes(), f'{served.name} differs from {download.name}'
        assert f'href="assets/baithak/notes/{served.name}" download="{download.name}"' in page, \
            f'page must download {served.name} as {download.name}'
print('\nBAITHAK: ALL OK' if rc == 0 else '\nBAITHAK: FAILED')
sys.exit(rc)
