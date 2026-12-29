/* Baithak page: accessible tabs (deep-linked) + custom audio players.
   Plain vanilla JS. Without JS, every panel is still reachable via the
   native <audio controls> fallback and the in-page anchor links. */
(function () {
  'use strict';

  /* ---------- Tabs ---------- */
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.bk-tab'));
  var panels = Array.prototype.slice.call(document.querySelectorAll('.bk-panel'));

  function pauseAll(except) {
    document.querySelectorAll('.player audio').forEach(function (a) {
      if (a !== except && !a.paused) a.pause();
    });
  }

  function select(id, opts) {
    opts = opts || {};
    var match = tabs.filter(function (t) { return t.dataset.panel === id; })[0] || tabs[0];
    tabs.forEach(function (t) {
      var on = t === match;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
    });
    panels.forEach(function (p) { p.hidden = p.id !== 'panel-' + match.dataset.panel; });
    pauseAll(null); // never let a hidden tab keep playing
    if (opts.focus) match.focus();
    if (opts.updateHash !== false) {
      try { history.replaceState(null, '', '#' + match.dataset.panel); } catch (e) { /* file:// etc. */ }
    }
    try { match.scrollIntoView({ block: 'nearest', inline: 'center' }); } catch (e) {}
  }

  tabs.forEach(function (tab, i) {
    tab.addEventListener('click', function () { select(tab.dataset.panel); });
    tab.addEventListener('keydown', function (e) {
      var j = null;
      if (e.key === 'ArrowRight') j = (i + 1) % tabs.length;
      else if (e.key === 'ArrowLeft') j = (i - 1 + tabs.length) % tabs.length;
      else if (e.key === 'Home') j = 0;
      else if (e.key === 'End') j = tabs.length - 1;
      if (j !== null) { e.preventDefault(); select(tabs[j].dataset.panel, { focus: true }); }
    });
  });

  function fromHash() {
    var id = (location.hash || '').replace('#', '');
    select(id, { updateHash: false });
  }
  window.addEventListener('hashchange', fromHash);
  fromHash();

  /* ---------- Audio players ---------- */
  function fmt(s) {
    if (!isFinite(s) || s < 0) s = 0;
    var m = Math.floor(s / 60), r = Math.floor(s % 60);
    return m + ':' + (r < 10 ? '0' : '') + r;
  }

  function fmtDur(s) { return isFinite(s) ? fmt(Math.round(s)) : '0:00'; }

  document.querySelectorAll('.player').forEach(function (player) {
    var audio = player.querySelector('audio');
    var ui = player.querySelector('.p-ui');
    if (!audio || !ui) return;

    var play = ui.querySelector('.p-play');
    var seek = ui.querySelector('.p-seek');
    var cur = ui.querySelector('.p-cur');
    var dur = ui.querySelector('.p-dur');
    var speedBtns = ui.querySelectorAll('.p-speed button');
    var skipBtns = ui.querySelectorAll('.p-skip button');
    var loopBtn = ui.querySelector('.p-loop');
    var rounds = ui.querySelector('.p-rounds');
    var round = 1, lastT = 0, userSeek = false;

    // Loop mode: audio.loop repeats natively (keeps going with the screen locked);
    // a wrap from the end back to the start counts as a new round.
    function paintRounds() {
      rounds.hidden = !audio.loop;
      rounds.textContent = 'Round ' + round;
    }
    if (loopBtn) {
      loopBtn.addEventListener('click', function () {
        audio.loop = !audio.loop;
        loopBtn.setAttribute('aria-pressed', audio.loop ? 'true' : 'false');
        loopBtn.setAttribute('title', audio.loop ? 'Loop is on: click to stop repeating' : 'Loop: repeat continuously');
        round = 1;
        paintRounds();
      });
    }

    player.classList.add('is-enhanced');
    ui.hidden = false;

    function paintSeek() {
      var d = audio.duration || 0;
      var pct = d ? (audio.currentTime / d) * 100 : 0;
      seek.style.setProperty('--pct', pct + '%');
      seek.value = d ? (audio.currentTime / d) * 1000 : 0;
      cur.textContent = fmt(audio.currentTime);
      seek.setAttribute('aria-valuetext', fmt(audio.currentTime) + ' of ' + fmt(d));
    }

    play.addEventListener('click', function () {
      if (audio.paused) { pauseAll(audio); audio.play().catch(function () {}); }
      else audio.pause();
    });
    audio.addEventListener('play', function () {
      pauseAll(audio);
      player.classList.add('is-playing');
      play.setAttribute('aria-label', 'Pause');
    });
    audio.addEventListener('pause', function () {
      player.classList.remove('is-playing');
      play.setAttribute('aria-label', 'Play');
    });
    audio.addEventListener('ended', function () {
      player.classList.remove('is-playing');
      play.setAttribute('aria-label', 'Play');
      audio.currentTime = 0;
      paintSeek();
    });
    audio.addEventListener('timeupdate', function () {
      var t = audio.currentTime, d = audio.duration || 0;
      if (audio.loop && !userSeek && d && lastT > d - 2 && t < 2) { round++; paintRounds(); }
      lastT = t;
      paintSeek();
    });
    audio.addEventListener('loadedmetadata', function () { dur.textContent = fmtDur(audio.duration); paintSeek(); });
    audio.addEventListener('durationchange', function () { if (audio.duration) dur.textContent = fmtDur(audio.duration); });

    // manual seeks / skips never count as a new round (a native loop wrap leaves userSeek false)
    audio.addEventListener('seeked', function () {
      if (userSeek) { userSeek = false; lastT = audio.currentTime; }
    });
    seek.addEventListener('input', function () {
      userSeek = true;
      if (audio.duration) audio.currentTime = (seek.value / 1000) * audio.duration;
      paintSeek();
    });

    speedBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        audio.playbackRate = parseFloat(b.dataset.rate);
        speedBtns.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      });
    });
    skipBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        var d = audio.duration || Infinity;
        userSeek = true;
        audio.currentTime = Math.max(0, Math.min(d, audio.currentTime + parseFloat(b.dataset.skip)));
      });
    });

    // Keep pitch when slowing down for practice (default in modern browsers; set explicitly)
    audio.preservesPitch = true;
    audio.mozPreservesPitch = true;
    audio.webkitPreservesPitch = true;
  });
})();
