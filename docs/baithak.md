# Baithak page — complete handover for a fresh AI session

Machine-oriented. Everything needed to continue work on `baithak.html` without the original session.
Read this first; `docs/page-baithak.md` is the shorter human summary and may lag behind.
Last updated: 30 Dec 2026, website commit `2ca34e4` (pushed, live verified).

---

## 1. What the page is

- URL: **https://sitarsiva.in/baithak.html** (also reachable at sitarsivaramakrishna.github.io/baithak.html).
- Private practice material for SRK Academy students of sitarist **B. Sivaramakrishna Rao** ("guruji").
  Built by his student **Bharadwaj** (the user).
- Four deep-linked tabs, each with audio player(s), audio download button(s), a Facts line and swar notation
  with a download button. Standalone page: own CSS/JS, no site nav, no site footer, no analytics.
- Purpose of the audio: guruji plays each piece for students to learn. Students practise along, often on a
  phone, often repeatedly — hence loop mode and fine-grained slow speeds.
- "Pure tone" = background score only (keyboard + beats), no sitar/voice — karaoke-style track to play along to.

## 2. Privacy rules — hard constraints

- **Never link to baithak.html from any page, nav, footer, sitemap.xml, robots.txt or README.**
  Listing it in robots.txt would publish the URL. It is shared by direct link only.
- Head carries `noindex, nofollow, noarchive, nosnippet, noimageindex` (robots + googlebot) and
  `referrer: no-referrer`. No GA, no OG/Twitter tags.
- It is **unlisted, not access-controlled**: the GitHub repo is public, so anyone with the paths can read
  the page and `assets/baithak/`. This was a deliberate user choice over a Firebase-gated page.
- `docs/` and `CLAUDE.md` are excluded from the Jekyll build by `_config.yml`, so this file and the md
  sources under `docs/baithak-build/sources/` are **not** published on the site. The published notation
  lives only in `baithak.html` and `assets/baithak/notes/*.html`.

## 3. Repos and paths

Two separate git repos. The user works on macOS (zsh). Paths are case-insensitive on disk; both
`~/Mine/code/...` and `~/mine/code/...` resolve to the same place.

| Thing | Path |
|---|---|
| Website repo (this one) | `/Users/nbharadwaj/Mine/code/sitarsivaramakrishna.github.io` |
| Notation source repo | `/Users/nbharadwaj/mine/Sitar/first_baithak` |
| Source repo remote | `https://github.com/bharath12345/first_baithak.git` (branch main) |
| Website remote | github.com/sitarsivaramakrishna/sitarsivaramakrishna.github.io (branch main) |

**first_baithak is 4 commits ahead of origin/main as of 30 Dec 2026 — committed locally, never pushed.**
The user has only ever asked to push the website. Ask before pushing first_baithak.

first_baithak layout:
```
durga/                       Durga-ektal-notation.{md,html}, Durga-teen-taal-notation.{md,html},
                             README.md, build/scripts/ (render_html.py, verify_notation_html.py,
                             parse_notation.py, build_video*.py, make_teental_md.py, ...), recordings
shakti_sahita_ganapatim/     swar.txt (guruji's handwriting typed up), Shakti-Sahita-Ganapatim-notation.{md,html},
                             shakti_sahita_ganapatim.mpeg, README.md, build/{make_md.py,alignment.json}
shiv_kailash/                swar.txt, Shiv-Kailash-notation.{md,html}, shiv_kailash.mpeg,
                             README.md, build/{make_md.py,alignment.json}
bhagyada_lakshmi/            empty as of 30 Dec 2026 — no audio, no notes yet
```

## 4. Current tab contents

Deep links: `#ganapatim`, `#durga`, `#shiv-kailash`, `#bhagyada-lakshmi`.
Panel ids are `panel-<name>` (NOT the bare hash) so a deep link doesn't scroll past the header.

| # | Tab | Audio | Notes | Taal / tempo |
|---|-----|-------|-------|--------------|
| 1 | Shakti Sahita Ganapatim | 2 tracks: sitar+voice, pure tone | yes, 47 lines | Dadra (6 beats), 70 bpm |
| 2 | Raag Durga | 2 pieces: *Jai jai durge mata* (Ektal, sitar+voice, 6:11) and *Teen Taal* (sitar+tabla, 3:47) | yes both, 147 + 53 lines | Ektal 12 beats 160 bpm; Teen Taal 16 beats 160 bpm |
| 3 | Shiv Kailash | 1 track, 5:30 | yes, 46 lines | Rupak 7 beats (3+2+2), 150 bpm |
| 4 | Bhagyada Lakshmi | coming soon | coming soon | — |

"Coming soon" = `soon_audio()` / `soon_notes()` placeholders plus `disabled_btns()` (non-link `<span>`,
not an `<a>`), so no dead links.

### Audio files (`assets/baithak/audio/`)
All copied from `.mpeg` files that actually contain MP3 data (ID3 + MPEG layer III). Just renamed to `.mp3`.
Sizes shown on buttons are decimal MB (bytes / 1e6).

| File | Length | Size | Source |
|---|---|---|---|
| shakti-sahita-ganapatim.mp3 | 3:14.29 | 3.9 MB | first_baithak/shakti_sahita_ganapatim/shakti_sahita_ganapatim.mpeg |
| shakti-sahita-ganapatim-pure-tone.mp3 | 3:14.29 (identical) | 3.9 MB | `~/Downloads/pure-tone.shakti_sahita_ganapatim.mpeg`, 160 kbps 48 kHz joint stereo |
| jai-jai-durge-mata-ektal.mp3 | 6:11 | 7.4 MB | first_baithak/durga |
| durga-teen-taal.mp3 | 3:47 | 4.5 MB | first_baithak/durga |
| shiv-kailash.mp3 | 5:30 | 6.6 MB | first_baithak/shiv_kailash/shiv_kailash.mpeg |

Total ~26 MB of audio in the repo. Download filenames differ from storage names, e.g. pure tone downloads
as `Shakti-Sahita-Ganapatim-Pure-Tone.mp3`.

## 5. Build pipeline — how to change anything

**`baithak.html` is GENERATED. Never hand-edit it.** Edit `docs/baithak-build/build.py` (or the md
sources), then rebuild and verify:

```sh
cd /Users/nbharadwaj/Mine/code/sitarsivaramakrishna.github.io
python3 docs/baithak-build/build.py     # writes baithak.html + all 4 assets/baithak/notes/*.html
python3 docs/baithak-build/verify.py    # must print "BAITHAK: ALL OK"
```

build.py is deterministic (verified by md5 across runs). It:
1. Parses each md in `PIECES` via `render_notation.parse()`.
2. Regenerates every standalone download `assets/baithak/notes/<Name>.html` via `RN.standalone(doc)`,
   plus a byte-identical `<Name>.txt` used by the download button (see §10).
3. Builds notation fragments via `RN.fragment(doc)` and Facts boxes via `key(doc)` → `RN.legend_html(doc)`.
4. Interpolates everything into one big `PAGE` f-string (tabs, players, buttons, notation) and writes baithak.html.
5. Adds cache-busting `?v=<md5[:8]>` to the css/js links via `ver(rel)` (see §10).

`verify.py` extracts each `<div class="nt">` block from baithak.html in `SOURCES` page order and runs
`verify_notation_html.py` on both the page fragment and the download file. **When adding a piece, add its
md to `SOURCES` in page order** or the block↔md mapping breaks.

### Deploy + live verification (the user expects this after every change)
```sh
git add <files> && git commit -m "..." && git push
sleep 5; id=$(gh run list -L1 --json databaseId -q '.[0].databaseId'); gh run watch $id --exit-status
sleep 20
curl -s "https://sitarsiva.in/baithak.html?x=$RANDOM" | cmp - baithak.html && echo PAGE-MATCH
```
GitHub Pages deploys from main automatically (legacy Jekyll build). `gh` CLI is authenticated.
Pages caches up to ~10 min, so tell the user to hard-refresh if they don't see a change.
The user once reported a piece "not on the site" simply because it hadn't been pushed yet — always push
and verify live when the work is meant to be visible.

## 6. The md files are the source of truth for notation

Each piece has `<Piece>-notation.md` in first_baithak, mirrored byte-identically in
`docs/baithak-build/sources/`. **Edit the first_baithak copy, then `cp` it into sources/.**
Structure:

```
# <Title line>                        -> <h1> of the standalone download
**Marks:** ...                        -> md-only, never rendered
**Facts:** ...                        -> rendered above the notation; **x** becomes bold
```                                   -> fenced block: the notation itself
Section heading                       (column 0, no time)      -> .h
    0:33   (1)sa ri ma ...            (indent + m:ss + text)   -> .l with time
           (1)pa 1 2 ...              (indented, no time)      -> .l continuation
<blank> or [SPACE]                    -> .g vertical gap
```
```

Rules:
- Every physical line in the fence becomes exactly one HTML line with **identical visible text**
  (all swars, beat markers, commas, chikari digits, lyrics, spacing/staircase alignment).
  Spans only add colour. `content_html()` asserts the round-trip per line.
- `⚠ ...` and `(?) ...` comments are **md-only analysis notes** and are cut from HTML
  (`COMMENT` regex). The `Marks:` legend line is dropped; a Facts line is truncated at the first `(?)`/`⚠`.
- Unicode is NFC-normalized. **`p̣` (p + U+0323, dot below) must NOT become `ṗ` (U+1E57, dot above)** —
  the verifier fails on U+1E57. Komal ni is written `n̲i̲` = n,i each followed by U+0332 (combining
  low line), as the user chose.
- The old one-page renderer dropped everything after a second `(n)` marker in a row (34 of 156 ektal lines
  were wrong). That bug is why the faithful renderer + verifier exist. Do not reintroduce "compact" rendering.
- `build/make_md.py` + `alignment.json` in each piece folder are ONE-TIME generators (Dec 2026) that built
  the md from swar.txt + audio alignment. **Do not re-run them over hand-edited md.**

### Header conventions after 28 Dec 2026
The md header holds ONLY `Marks:` and `Facts:`. The shared "How to read the notation" key is **not** in the
md — it lives in `render_notation.py` as the `HOWTO` list, emitted by `howto_html()`. It appears once on the
page (between header and tab bar, `.bk-howto`) and at the top of every download (`.how`).
Facts lines (exact current text):
- Ganapatim: `**Raag Shankarabharanam** · arohi: sa ri ga ma pa dha ni sa' · avarohi: sa' ni dha pa ma ga ri sa · **Dadra** = 6 beats per cycle · play at 70 beats per minute`
- Durga Ektal: `**Raag Durga** · arohi: sa ri ma pa dha sa' · avarohi: sa' dha pa ma ri sa · **Ektal** = 12 beats per cycle · play at 160 beats per minute`
- Durga Teen Taal: same raag/arohi/avarohi · `**Teen Taal** = 16 beats per cycle · play at 160 beats per minute · (?) analysis says each mukhda cycle starts on a mandra-sounding ḍha` (the `(?)` part is cut from HTML)
- Shiv Kailash: `**Raag Bilawal** (arohi) and **Raag Khamaj** (avarohi) · arohi: sa ri ga ma pa dha ni sa' · avarohi: sa' n̲i̲ dha pa ma ga ri sa · **Rupak** = 7 beats per cycle (3 + 2 + 2) · play at 150 beats per minute`

The user explicitly removed: all cycle/line timings, "ends on a long sa at …", all voice/singer octave
remarks, "no voice in this recording", the "Grid:" line, and the stray "150 beats per minute" line in the
Ektal md. **Do not add these back.** Sa = C# for all pieces, stated once in HOWTO.
HOWTO also notes octaves are not yet marked in Ganapatim and Shiv Kailash, and that underlined = komal.

## 7. Renderer details (`docs/baithak-build/render_notation.py`)

Public API: `parse(md_text)`, `fragment(doc)`, `legend_html(doc)`, `howto_html()`, `standalone(doc)`.
CLI: `render_notation.py <md> <out.html>`.

- `PREFIX_COLS = 11` — width of the md's indent+time column (`"    0:33   "`).
- Token classes: `.t` time, `.bt` `(n)` beat, `.ck` chikari digit, `.hd` `_` hold, `.ly` lyric,
  `.s` swar run, `.in` indent, `.xi` extra indent, `.p` prefix column, `.c` content, `.h` heading, `.g` gap.
- `SWAR_RUN` matches `sa|ri|ga|ma|pa|dha|ni` with optional `'`, joined by `-,.`; anything else word-like
  becomes `.ly` (lyric). A line whose first token is a lyric gets class `l sah`.
- `.c span{white-space:pre}` keeps tokens like `ma-ma` from splitting at the hyphen; `.c{white-space:pre-wrap}`
  wraps long lines at spaces only. On phones (≤700px) `.p .in{display:none}` hides the md's leading spaces
  and `.xi{font-size:.4em}` compresses the staircase indent — **text unchanged, only presentation**.
- `legend_html()` HTML-escapes the body first, then converts `**x**` → `<strong>x</strong>` (safe: `*` is
  not HTML-special). HOWTO is hard-coded trusted markup.
- `standalone()` = full self-contained HTML page (own `PAGE_CSS` + `NOTATION_CSS`, dark-mode + print rules,
  `noindex`), with `.how` key, `.leg` Facts, `.box > .nt` notation, footer "SRK Academy of Music".

**Mirror copy:** `first_baithak/durga/build/scripts/render_html.py` must stay identical except the
`Usage (CLI):` docstring line (`render_html.py` vs `render_notation.py`). Sync with:
```sh
sed 's/Usage (CLI):  render_notation.py/Usage (CLI):  render_html.py/' \
  docs/baithak-build/render_notation.py > ~/mine/Sitar/first_baithak/durga/build/scripts/render_html.py
```
`verify_notation_html.py` is identical in both repos.
After editing an md in first_baithak, regenerate its local html and check it matches the website download:
```sh
cd ~/mine/Sitar/first_baithak
python3 durga/build/scripts/render_html.py <piece>/<P>-notation.md <piece>/<P>-notation.html
python3 durga/build/scripts/verify_notation_html.py <piece>/<P>-notation.md <piece>/<P>-notation.html   # IDENTICAL
cmp <piece>/<P>-notation.html <website>/assets/baithak/notes/<P>-notation.html
```

## 8. Page structure and styling

- `css/baithak.css` — standalone (does NOT load `css/style.css`). Palette/fonts mirror the main site:
  maroon `#6B0F1A`, maroon-dark `#4A0A12`, deep-red `#8B1A2B`, gold `#C9A84C`, cream `#FDF6E3`,
  warm-white `#FFFDF7`. Fonts: Playfair Display (headings), Lora (body), JetBrains Mono (notation),
  from Google Fonts.
- Sections in order: `.bk-header` (emblem `assets/images/srk-academy-logo-2026-gold.svg`, eyebrow, h1
  "First Baithak", ornament, lead, "|| Sri Gurubhyo Namaha ||") → `.bk-howto` (shared key) →
  `.bk-tabbar` (sticky, 4 tabs) → `<main>` with 4 `.bk-panel` → `.bk-footer` ("shared privately").
- Each piece: `article.piece` > `.piece-body` with `h3/h4.block-title` "Listen"/"Swar notes",
  player(s), `.btn-row` downloads, `.key > .md-legend` Facts, `.notation > .nt` notation.
- Two-track pieces: `h4.track-label` above each player, then one `.btn-row` with both audio buttons.
  Button labels are short on purpose ("Download sitar", "Download pure tone") — longer labels wrapped
  badly at 390px. Other tabs still use the default "Download audio".
- `.key .md-legend strong` = bold raag/taal. Old `.key h4/ul/li/.also/.sw` rules were removed when the
  per-tab legends went away; `.sw` now only exists inside `.bk-howto`.
- Print CSS hides header/tabbar/footer/buttons/players and shows all panels.
- No minified baithak assets (unlike the main site's style.min.css / main.min.js).

## 9. JavaScript (`js/baithak.js`, vanilla, no modules)

Two IIFE parts.

**Tabs:** roving tabindex, ArrowLeft/Right/Home/End, `aria-selected`, `history.replaceState` for the hash,
`hashchange` listener, deep link on load. `select()` calls `pauseAll(null)` so a hidden tab never keeps
playing. `<noscript>` CSS unhides all panels and hides the tab bar, so the page works without JS.

**Players** (one per `.player`, all independent):
- Native `<audio controls preload="none">` is the no-JS fallback; JS hides it (`.is-enhanced`) and shows
  `.p-ui`.
- Play/pause toggles `.is-playing` and swaps the play/pause SVGs; `pauseAll()` ensures only one audio
  plays at a time across the whole page.
- Seek: `input[type=range]` 0–1000 mapped to duration, `--pct` for the fill, `aria-valuetext`.
- ±10 s skip buttons (`data-skip`).
- Speed buttons `data-rate`: **0.75, 0.8, 0.85, 0.9, 0.95, 1** (1 pressed by default). 0.5× was removed
  as useless; the four 0.8–0.95 options were added for practice. `preservesPitch`/`moz`/`webkit` all true.
- **Loop mode** (added 29 Dec 2026): `.p-loop` toggle next to play/pause, `aria-pressed`, gold when on.
  Sets the **native `audio.loop`** so repetition continues with the phone screen locked (not verified on a
  real phone — desktop Chrome only). `.p-rounds` shows "Round n" (`aria-live="polite"`, hidden when off).
  Round counting: in the `timeupdate` handler, if `audio.loop && !userSeek && lastT > duration-2 && t < 2`
  then `round++`. Manual seeks/skips set `userSeek = true`, and the `seeked` handler clears it and resets
  `lastT`, so user navigation never counts as a round. Toggling loop resets round to 1.
  `ended` (loop off) resets to 0:00 and clears `.is-playing`.

## 10. Caching + download gotchas (important)

GitHub Pages serves `baithak.css`/`baithak.js` with a cache lifetime. After the loop feature shipped, a
cached old JS with new HTML would have made the loop button dead. Fix: build.py appends
`?v=<md5 of file, first 8 hex>` to both links (`ver()`). **Keep this mechanism**; if you add another
static asset that JS depends on, version it the same way. The HTML itself is cached ~10 min by Pages, so
live checks should use a query string (`?x=$RANDOM`) and users should hard-refresh.

**Netskope RBI blank downloads (1 Jan 2027):** on the user's network, downloading a `text/html` file saves
Netskope's "Remote Browser Isolation" shell instead of the notation; all four saved files were blank and
contained no notation. The repo HTML itself was fine. Fix: build.py also writes each notation as
`assets/baithak/notes/<Name>.txt` (identical bytes, served `text/plain`), and `dl_notes()` links to that
`.txt` while keeping `download="<Name>.html"`. The saved file is therefore a real standalone HTML file.
`verify.py` asserts the `.txt` and `.html` bytes match and that each page link has the right pair.
Do not point the buttons back at `.html` directly. If adding a piece, no extra step: build.py makes both.

## 11. Testing recipe (used throughout; works on this machine)

- Playwright is installed globally (npm). Import it via:
  ```js
  import { createRequire } from 'module'; import { execSync } from 'child_process';
  const require = createRequire(execSync('npm root -g').toString().trim() + '/');
  const { chromium } = require('playwright');
  const b = await chromium.launch({ channel: 'chrome', args: ['--autoplay-policy=no-user-gesture-required'] });
  ```
- **`python3 -m http.server` does not support HTTP Range requests**, so audio seek/skip/loop-to-end fail
  locally. Use a tiny Range-capable node server instead (one was written at /tmp/bk2/serve.mjs; recreate
  if /tmp was cleaned): serve 206 with `Content-Range` when a `Range: bytes=a-b` header arrives.
  GitHub Pages itself supports Range, so seeking works live.
- Checks worth running after player changes: play A then B (A must pause), loop off stops at end,
  loop on wraps and increments Round, user seek/skip does NOT increment, loop at 0.75× still wraps,
  tab switch pauses, no `pageerror`, no horizontal overflow at 1280/390/360px.
- Speed buttons: at ≤480px `.p-speed` takes its own row (`flex:1 1 100%`), buttons shrink
  (font .72rem, padding 3px 5px) and `.player` padding narrows. All six fit one row from 360px up;
  at 320px they wrap to two rows (acceptable).
- Screenshot full-page clips can throw "Clipped area is either empty or outside the resulting image" if
  the y offset exceeds the page height — measure first or use element screenshots.
- Audio analysis tooling (only needed for NEW pieces): librosa 1.0 venv at
  `~/mine/Sitar/first_baithak/durga/.venv/bin/python` (run with `-I`). Used for beat grids, pyin pitch,
  HPSS, onset detection. PIL is available in that venv, not in system python3.

## 12. How a new piece was made (Ganapatim / Shiv Kailash recipe)

1. Read guruji's `swar.txt` (typed-up handwritten notes). Every line must appear verbatim in the md.
2. Analyse the audio for the beat grid and line start times (a subagent did independent alignment;
   cross-checked with first-note pitch matching: 23/23 for Shiv Kailash).
   - Ganapatim: Dadra, matra 0.383 s, cycle 2.2965 s, each line 4.59 s; every line starts on sam → `(1)`.
   - Shiv Kailash: Rupak, matra 0.40005 s, cycle 2.8003 s, `sam_n = 2.8677 + 2.8003·n`; guruji had already
     marked `(1)`/`(4)` in swar.txt; all starts within ±0.07 s of the notated beat.
3. Generate md with section headings (Sitar/Singing/sthayi/antara/etc.), times floored to m:ss.
4. Add `(?)` md-only notes for anything uncertain; never silently change guruji's swars.
5. Render + verify IDENTICAL; copy md to website sources; wire into build.py; rebuild; verify; browser-test;
   commit; push; verify live.
6. Write a `README.md` in the piece folder (see the existing two for format).

Open musical questions the user decided (don't revisit): Ganapatim pairs are **sitar first, then sung**
(confirmed by ear after a subagent claimed the opposite); the sargam is sung with the sitar; the ending is
together, one cycle each; Shiv Kailash swar.txt lines 22–23 are omitted because the recording doesn't have
them; extra rest cycles found in the audio were added and marked `(?)`; "cylce" typo fixed to "cycle";
lyric spelling kept as written (e.g. `gurughuam` in the Ganapatim ending vs `guruguham` in the pallavi).
Octaves are NOT marked in Ganapatim/Shiv Kailash (machine octave detection unreliable on sitar overtones).

## 13. Outstanding work / known leftovers

- **Tab 4 Bhagyada Lakshmi**: no audio, no notes. `first_baithak/bhagyada_lakshmi/` is empty. Waiting on
  the user. When it arrives, follow §12 and §5 (PIECES, tab markup, verify.py SOURCES).
- **More pure-tone tracks**: only Ganapatim has one. Add others the same way when provided
  (`<piece>-pure-tone.mp3`, second labelled player + second download button via `dl_audio(..., label)`).
- Durga video subtitle still says "150 BPM" in `first_baithak/durga/build/scripts/build_video_rolling.py`
  (hard-coded, not read from the md). The Ektal md now says 160 bpm. Only matters if the video is rebuilt;
  left alone deliberately.
- `first_baithak/durga/build/scripts/parse_notation.py` still maps `p̣` → `ṗ` (the old bug). It feeds the
  video pipeline, not the website. Reported to the user, documented in the durga README, not fixed.
- Teen Taal download `<h1>` still reads "teen taal piece (sitar + tabla, no voice)" — only the Facts line
  was de-voiced, per the user's instruction scope.
- The shared HOWTO mentions chikari digits for all pieces though Ganapatim/Shiv Kailash have none
  (accepted consequence of one shared key).
- `docs/baithak-build/__pycache__/` is untracked; there is no .gitignore — don't commit it.
- first_baithak: 4 local commits unpushed (see §3).

## 14. User preferences (from Bharadwaj)

- **Correctness and verification over speed.** Check changes thoroughly; he asked for this explicitly.
- Ask questions liberally but **one at a time**; use subagents to parallelise where it helps.
- Simple English, concise replies; practical suggestions over open-ended questions.
- **Commit/push only when asked or when the work is clearly meant to be live** (for this page, he expects
  changes on sitarsiva.in and once complained when something wasn't pushed). first_baithak: commit, don't push.
- Commit messages end with `Co-Authored-By: Claude Code <noreply@anthropic.com>`.
- The md is the source of truth; accuracy of notation outranks compactness or single-page fitting.
- Don't re-add things he asked to remove (§6 list). Keep "Shakti Sahita Ganapatim" in full, not "Ganapatim",
  in user-facing text.

## 15. Commit history (website, baithak-related)

| Commit | What |
|---|---|
| e5afc5a | Rag Durga video on sitarist.html; created private baithak page |
| a435fe9 | Faithful md→HTML renderer (fixed dropped lines) |
| 85a7b9d | Shakti Sahita Ganapatim notes (tab 1) |
| 4c57d7e | Shiv Kailash notes (tab 3) |
| 81ba792 | Shared how-to-read key; bold raag/taal Facts with arohi/avarohi + tempo; speeds 0.75–1× |
| 67a1833 | Loop mode with round counter; cache-busting css/js links |
| 2ca34e4 | Pure-tone track for Shakti Sahita Ganapatim |

first_baithak: b9cdc12 (faithful renderer + renames + recordings), 8623b7e (Ganapatim md/html),
36e94eb (Shiv Kailash), 093b639 (md headers Facts-only; HOWTO moved into renderer).
