#!/usr/bin/env python3
"""Assemble baithak.html from the md notation sources (source of truth).

sources/*.md  --render_notation.py-->  assets/baithak/notes/*.html  (downloads)
                                   -->  notation blocks inside baithak.html
Every md line is rendered with its text unchanged; verify.py proves it."""
import hashlib, html, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import render_notation as RN

def ver(rel):  # cache-buster: changes whenever the file's content changes
    return hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]

PIECES = {  # key -> md source in sources/
    'ganapatim': 'Shakti-Sahita-Ganapatim-notation.md',
    'shiv': 'Shiv-Kailash-notation.md',
    'ektal': 'Durga-ektal-notation.md',
    'teen': 'Durga-teen-taal-notation.md',
}
DOCS = {k: RN.parse((HERE / 'sources' / f).read_text(encoding='utf-8')) for k, f in PIECES.items()}
for k, f in PIECES.items():   # regenerate the downloadable standalone notation files
    rendered = RN.standalone(DOCS[k])
    (ROOT / 'assets/baithak/notes' / f.replace('.md', '.html')).write_text(rendered, encoding='utf-8')
    # Same bytes as text/plain: Netskope RBI replaces direct .html downloads with
    # its own blank isolation shell. The button downloads this .txt as .html.
    (ROOT / 'assets/baithak/notes' / f.replace('.md', '.txt')).write_text(rendered, encoding='utf-8')
EKTAL = RN.fragment(DOCS['ektal'])
TEEN = RN.fragment(DOCS['teen'])
GANAPATIM = RN.fragment(DOCS['ganapatim'])
SHIV = RN.fragment(DOCS['shiv'])

ICON_DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 11l5 5 5-5"/><path d="M5 21h14"/></svg>'
ICON_PLAY = '<svg class="i-play" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.54.84l10-6.5a1 1 0 0 0 0-1.68l-10-6.5A1 1 0 0 0 8 5.5z"/></svg>'
ICON_LOOP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 2l4 4-4 4"/><path d="M3 11V10a4 4 0 0 1 4-4h14"/><path d="M7 22l-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/></svg>'
ICON_PAUSE = '<svg class="i-pause" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4.2" height="14" rx="1.2"/><rect x="13.8" y="5" width="4.2" height="14" rx="1.2"/></svg>'

def player(src, title, dur):
    return f'''<div class="player">
          <audio controls preload="none" src="{src}" aria-label="{title}">Your browser does not support audio playback.</audio>
          <div class="p-ui" hidden>
            <div class="p-row">
              <button type="button" class="p-play" aria-label="Play">{ICON_PLAY}{ICON_PAUSE}</button>
              <button type="button" class="p-loop" aria-pressed="false" aria-label="Loop (repeat continuously)" title="Loop: repeat continuously">{ICON_LOOP}</button>
              <div class="p-main">
                <input type="range" class="p-seek" min="0" max="1000" step="1" value="0" aria-label="Seek &ndash; {title}">
                <div class="p-time"><span class="p-cur">0:00</span><span class="p-rounds" aria-live="polite" hidden></span><span class="p-dur">{dur}</span></div>
              </div>
            </div>
            <div class="p-extras">
              <span class="p-skip" role="group" aria-label="Skip"><button type="button" data-skip="-10">&minus;10s</button><button type="button" data-skip="10">+10s</button></span>
              <span class="p-speed" role="group" aria-label="Playback speed">Speed
                <button type="button" data-rate="0.75" aria-pressed="false">0.75&times;</button>
                <button type="button" data-rate="0.8" aria-pressed="false">0.8&times;</button>
                <button type="button" data-rate="0.85" aria-pressed="false">0.85&times;</button>
                <button type="button" data-rate="0.9" aria-pressed="false">0.9&times;</button>
                <button type="button" data-rate="0.95" aria-pressed="false">0.95&times;</button>
                <button type="button" data-rate="1" aria-pressed="true">1&times;</button>
              </span>
            </div>
          </div>
        </div>'''

def dl_audio(src, fname, size, label='Download audio'):
    return f'<a class="btn" href="{src}" download="{fname}">{ICON_DL}{label} <span style="opacity:.75;font-weight:400">(MP3 &middot; {size})</span></a>'

def dl_notes(src, fname):
    # Serve text/plain to avoid Netskope's blank RBI shell; save with an .html name.
    served = src.removesuffix('.html') + '.txt'
    return f'<a class="btn ghost" href="{served}" download="{fname}">{ICON_DL}Download swar notes <span style="opacity:.75;font-weight:400">(HTML)</span></a>'

def soon_audio():
    return '<div class="soon"><strong>Audio coming soon</strong><span>The recording for this composition will be added here.</span></div>'

def soon_notes():
    return '<div class="soon"><strong>Swar notes coming soon</strong><span>The notation for this composition will be added here.</span></div>'

def disabled_btns(kind):
    if kind == 'audio':
        return f'<div class="btn-row"><span class="btn" aria-disabled="true">{ICON_DL}Download audio</span></div>'
    return f'<div class="btn-row"><span class="btn ghost" aria-disabled="true">{ICON_DL}Download swar notes</span></div>'

def key(doc):
    """the piece's own Facts line from its md header"""
    return f'''<div class="key">
          <div class="md-legend">
{RN.legend_html(doc)}
          </div>
        </div>'''

KEY_EKTAL = key(DOCS['ektal'])
KEY_TEEN = key(DOCS['teen'])
KEY_SHIV = key(DOCS['shiv'])
KEY_GANAPATIM = key(DOCS['ganapatim'])

def tab_btn(n, pid, label, selected=False):
    return f'<button type="button" role="tab" class="bk-tab" id="tab-{pid}" data-panel="{pid}" aria-controls="panel-{pid}" aria-selected="{"true" if selected else "false"}" tabindex="{0 if selected else -1}"><span class="num" aria-hidden="true">{n}</span>{label}</button>'

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>First Baithak | SRK Academy of Music</title>
  <meta name="description" content="Private practice material for SRK Academy students.">
  <!-- Private page: unlisted. Not linked from the site, not in sitemap.xml, not indexed. -->
  <meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
  <meta name="googlebot" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
  <meta name="referrer" content="no-referrer">
  <meta name="theme-color" content="#6B0F1A">

  <link rel="icon" type="image/svg+xml" href="favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
  <link rel="apple-touch-icon" sizes="192x192" href="favicon-192.png">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Lora:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Playfair+Display:wght@700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/baithak.css?v={ver('css/baithak.css')}">
  <noscript><style>.bk-panel[hidden]{{display:block !important}} .bk-tabbar{{display:none}}</style></noscript>
</head>
<body>

  <header class="bk-header">
    <div class="wrap">
      <img class="bk-emblem" src="assets/images/srk-academy-logo-2026-gold.svg" width="1000" height="896" alt="SRK Academy of Music">
      <p class="bk-eyebrow">SRK Academy of Music &middot; Student Baithak</p>
      <h1>First Baithak</h1>
      <div class="bk-ornament" aria-hidden="true">&#10045; &#10045; &#10045;</div>
      <p class="bk-lead">Four compositions &mdash; listen, download the recordings and the swar notes, and practise along.</p>
      <p class="bk-invocation">|| Sri Gurubhyo Namaha ||</p>
    </div>
  </header>

  <section class="bk-howto" aria-labelledby="howto-title">
    <div class="wrap">
      <h2 id="howto-title">How to read the notation</h2>
      {RN.howto_html()}
    </div>
  </section>

  <div class="bk-tabbar">
    <div class="wrap">
      <div class="bk-tabs" role="tablist" aria-label="Compositions">
        {tab_btn(1, 'ganapatim', 'Shakti Sahita Ganapatim', True)}
        {tab_btn(2, 'durga', 'Raag Durga')}
        {tab_btn(3, 'shiv-kailash', 'Shiv Kailash')}
        {tab_btn(4, 'bhagyada-lakshmi', 'Bhagyada Lakshmi')}
      </div>
    </div>
  </div>

  <main>

    <!-- 1 · Shakti Sahita Ganapatim -->
    <section class="bk-panel" id="panel-ganapatim" role="tabpanel" aria-labelledby="tab-ganapatim">
      <div class="wrap">
        <div class="bk-panel-head">
          <h2>Shakti Sahita Ganapatim</h2>
          <div class="bk-ornament" aria-hidden="true">&#10045;</div>
          <p>Raag Shankarabharanam &middot; Dadra &middot; sitar and voice</p>
        </div>
        <article class="piece"><div class="piece-body">
          <h3 class="block-title">Listen</h3>
          <h4 class="track-label">Sitar and voice &mdash; guruji's recording</h4>
          {player('assets/baithak/audio/shakti-sahita-ganapatim.mp3', 'Shakti Sahita Ganapatim, sitar and voice', '3:14')}
          <h4 class="track-label">Pure tone &mdash; background score only, to play along</h4>
          {player('assets/baithak/audio/shakti-sahita-ganapatim-pure-tone.mp3', 'Shakti Sahita Ganapatim, pure tone', '3:14')}
          <div class="btn-row">{dl_audio('assets/baithak/audio/shakti-sahita-ganapatim.mp3', 'Shakti-Sahita-Ganapatim.mp3', '3.9 MB', 'Download sitar')}{dl_audio('assets/baithak/audio/shakti-sahita-ganapatim-pure-tone.mp3', 'Shakti-Sahita-Ganapatim-Pure-Tone.mp3', '3.9 MB', 'Download pure tone')}</div>
          <h3 class="block-title">Swar notes</h3>
          <div class="btn-row" style="margin:0 0 16px">{dl_notes('assets/baithak/notes/Shakti-Sahita-Ganapatim-notation.html', 'Shakti-Sahita-Ganapatim-notation.html')}</div>
          {KEY_GANAPATIM}
          <div class="notation" role="region" aria-label="Swar notation, Shakti Sahita Ganapatim" tabindex="0">
            <div class="nt">
{GANAPATIM}
            </div>
          </div>
        </div></article>
      </div>
    </section>

    <!-- 2 · Raag Durga -->
    <section class="bk-panel" id="panel-durga" role="tabpanel" aria-labelledby="tab-durga" hidden>
      <div class="wrap">
        <div class="bk-panel-head">
          <h2>Raag Durga</h2>
          <div class="bk-ornament" aria-hidden="true">&#10045;</div>
          <p>Two compositions &mdash; <em>Jai jai durge mata</em> in Ektal, and a Teen Taal gat</p>
        </div>

        <article class="piece">
          <header class="piece-head">
            <h3>Jai jai durge mata</h3>
            <span class="piece-tag">Ektal &middot; sitar + voice</span>
          </header>
          <div class="piece-body">
            <h4 class="block-title">Listen</h4>
            {player('assets/baithak/audio/jai-jai-durge-mata-ektal.mp3', 'Jai jai durge mata, Ektal', '6:11')}
            <div class="btn-row">{dl_audio('assets/baithak/audio/jai-jai-durge-mata-ektal.mp3', 'Raag-Durga-Jai-jai-durge-mata-Ektal.mp3', '7.4 MB')}</div>
            <h4 class="block-title">Swar notes</h4>
            <div class="btn-row" style="margin:0 0 16px">{dl_notes('assets/baithak/notes/Durga-ektal-notation.html', 'Durga-ektal-notation.html')}</div>
            {KEY_EKTAL}
            <div class="notation" role="region" aria-label="Swar notation, Jai jai durge mata, Ektal" tabindex="0">
              <div class="nt">
{EKTAL}
              </div>
            </div>
          </div>
        </article>

        <article class="piece">
          <header class="piece-head">
            <h3>Teen Taal</h3>
            <span class="piece-tag">Teen Taal &middot; sitar + tabla</span>
          </header>
          <div class="piece-body">
            <h4 class="block-title">Listen</h4>
            {player('assets/baithak/audio/durga-teen-taal.mp3', 'Raag Durga, Teen Taal', '3:47')}
            <div class="btn-row">{dl_audio('assets/baithak/audio/durga-teen-taal.mp3', 'Raag-Durga-Teen-Taal.mp3', '4.5 MB')}</div>
            <h4 class="block-title">Swar notes</h4>
            <div class="btn-row" style="margin:0 0 16px">{dl_notes('assets/baithak/notes/Durga-teen-taal-notation.html', 'Durga-teen-taal-notation.html')}</div>
            {KEY_TEEN}
            <div class="notation" role="region" aria-label="Swar notation, Raag Durga, Teen Taal" tabindex="0">
              <div class="nt">
{TEEN}
              </div>
            </div>
          </div>
        </article>
      </div>
    </section>

    <!-- 3 · Shiv Kailash -->
    <section class="bk-panel" id="panel-shiv-kailash" role="tabpanel" aria-labelledby="tab-shiv-kailash" hidden>
      <div class="wrap">
        <div class="bk-panel-head">
          <h2>Shiv Kailash</h2>
          <div class="bk-ornament" aria-hidden="true">&#10045;</div>
          <p>Rupak taal &middot; sitar and voice</p>
        </div>
        <article class="piece"><div class="piece-body">
          <h3 class="block-title">Listen</h3>
          {player('assets/baithak/audio/shiv-kailash.mp3', 'Shiv Kailash', '5:30')}
          <div class="btn-row">{dl_audio('assets/baithak/audio/shiv-kailash.mp3', 'Shiv-Kailash.mp3', '6.6 MB')}</div>
          <h3 class="block-title">Swar notes</h3>
          <div class="btn-row" style="margin:0 0 16px">{dl_notes('assets/baithak/notes/Shiv-Kailash-notation.html', 'Shiv-Kailash-notation.html')}</div>
          {KEY_SHIV}
          <div class="notation" role="region" aria-label="Swar notation, Shiv Kailash" tabindex="0">
            <div class="nt">
{SHIV}
            </div>
          </div>
        </div></article>
      </div>
    </section>

    <!-- 4 · Bhagyada Lakshmi -->
    <section class="bk-panel" id="panel-bhagyada-lakshmi" role="tabpanel" aria-labelledby="tab-bhagyada-lakshmi" hidden>
      <div class="wrap">
        <div class="bk-panel-head">
          <h2>Bhagyada Lakshmi</h2>
          <div class="bk-ornament" aria-hidden="true">&#10045;</div>
          <p>Recording and swar notes</p>
        </div>
        <article class="piece"><div class="piece-body">
          <h3 class="block-title">Listen</h3>
          {soon_audio()}
          {disabled_btns('audio')}
          <h3 class="block-title">Swar notes</h3>
          {soon_notes()}
          {disabled_btns('notes')}
        </div></article>
      </div>
    </section>

  </main>

  <footer class="bk-footer">
    <div class="wrap">
      <p class="sk">|| naada brahma ||</p>
      <p>SRK Academy of Music &middot; Shared privately with students &mdash; please keep this link within the baithak group.</p>
    </div>
  </footer>

  <script src="js/baithak.js?v={ver('js/baithak.js')}"></script>
</body>
</html>
'''

(ROOT / 'baithak.html').write_text(PAGE, encoding='utf-8')
print('wrote baithak.html', len(PAGE), 'bytes')
