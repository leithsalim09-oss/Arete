/* A video in a window: Bicen Maths or EconplusDal, in YouTube's own player, with a sheet over it to write on (ink-layer.js).
   Nothing is asked of YouTube until a video is opened. Writing belongs to a moment: pause, or just put the pen down, and it is kept at that
   time, with a blue dot on the bar.
   The first play has to be a press on YouTube's own button, because an iPad only lets a video with sound start that way. So the sheet stays out
   of the way until the video has really started, and again whenever the hand button is on (to skip an advert, say). */
(function () {
  let api = null;
  const load = () => api || (api = new Promise((ok, no) => {
    if (window.YT && window.YT.Player) { ok(window.YT); return; }
    const s = document.createElement('script'), fail = () => { api = null; s.remove(); no(new Error('YouTube did not load')); }, late = setTimeout(fail, 12000);
    window.onYouTubeIframeAPIReady = () => { clearTimeout(late); ok(window.YT); }; s.onerror = () => { clearTimeout(late); fail(); }; s.src = 'https://www.youtube.com/iframe_api'; document.head.append(s);
  }));
  const clock = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`, SPEEDS = [1, 1.25, 1.5, 2];

  // w: the window. v: a row of Areté's lessons.js. ui: { svg, I, esc, box, keep, button }
  window.VideoWindow = function (w, el, v, ui) {
    const { svg, I, esc, box, keep } = ui, $ = (s) => el.querySelector(s), key = 'v-' + v.video, page = (t) => `https://www.youtube.com/watch?v=${v.video}${t > 1 ? `&t=${Math.floor(t)}s` : ''}`;
    let yt = null, len = (v.mins || 8) * 60, t = w.d.t || 0, on = false, begun = false, hands = false, speed = 1, tick = 0, saved = 0, over = false, stopAt = null, drag = false, notes = null, back = [];
    el.innerHTML = `<div class="stage"><div class="screen"><div class="yt"></div></div><div class="sorry" hidden></div></div>
      <div class="wrote" hidden><span></span><button class="undo">Undo</button><button class="wipe">Clear</button></div>
      <div class="play"><button class="pp" aria-label="Play">${svg(I.play)}</button><button class="b10" aria-label="Back 10 seconds">${svg(I.back)}</button><time></time><div class="line"><input type="range" min="0" max="${len}" step="1" aria-label="Where in the video"></div><button class="sp" aria-label="Speed">1×</button></div>`;
    const stage = $('.stage'), screen = $('.screen'), seek = $('.line input');
    const hand = ui.button(w, 'hand', 'Press YouTube’s own buttons', I.hand), out = ui.button(w, 'out', 'Open on YouTube', I.out);
    hand.setAttribute('aria-pressed', 'false'); hand.hidden = true; hand.onclick = () => { hands = !hands; hand.setAttribute('aria-pressed', hands); show(); };
    out.onclick = () => { if (yt && on) yt.pauseVideo(); window.open(page(t), '_blank', 'noopener'); };

    /* the writing */
    const note = () => (notes || []).find((q) => Math.abs(q.t - t) < 1.5), save = () => { box.set(key, notes); dots(); };
    const put = (time, s) => { const i = notes.findIndex((q) => Math.abs(q.t - time) < 1.5); if (i < 0) { if (s.length) notes.push({ t: time, s }); } else if (s.length) notes[i].s = s; else notes.splice(i, 1); save(); };
    const change = (s) => { const q = note(); back.push([q ? q.t : t, q ? q.s : []]); if (back.length > 100) back.shift(); put(q ? q.t : t, s); show(); };
    const dots = () => { el.querySelectorAll('.line i').forEach((i) => i.remove()); (notes || []).forEach((q) => { const i = document.createElement('i'); i.style.left = `calc(8px + (100% - 16px)*${Math.min(1, q.t / len)})`; i.title = 'Your writing at ' + clock(q.t); i.onclick = () => go(q.t); $('.line').append(i); }); };
    const lay = InkLayer(screen, { get: () => (on || !begun ? [] : (note() || { s: [] }).s), set: change, ready: () => { if (!notes) return false; if (on) pause(); return true; }, tap: () => press() });
    $('.undo').onclick = () => { const b = back.pop(); if (!b) return; put(...b); if (Math.abs(b[0] - t) >= 1.5) go(b[0]); show(); }; $('.wipe').onclick = () => { if (note()) change([]); };

    /* the player */
    const face = () => { const b = $('.pp'); b.innerHTML = svg(on ? I.stop : I.play); b.setAttribute('aria-label', on ? 'Pause' : 'Play'); };
    const show = () => {
      if (over) return; if (!drag) seek.value = t; $('time').innerHTML = `${clock(t)}<span> / ${clock(len)}</span>`; const q = !on && begun && note(); $('.wrote').hidden = !q && !(back.length && !on);
      $('.wrote span').textContent = q ? `Your writing at ${clock(q.t)}` : 'Rubbed out'; $('.undo').hidden = !back.length; $('.wipe').hidden = !q; screen.classList.toggle('through', !begun || hands); w.d.t = Math.round(t); lay.draw();
    };
    const pause = () => { on = false; if (yt && yt.pauseVideo) { t = yt.getCurrentTime() || t; yt.pauseVideo(); } face(); show(); keep(); };
    const press = () => { if (!yt || !yt.playVideo) return; if (on) pause(); else { stopAt = null; yt.playVideo(); } };
    const go = (time) => { if (!yt || !yt.seekTo) return; t = Math.max(0, Math.min(len, time)); if (!begun) stopAt = t; yt.seekTo(t, true); if (on && note()) pause(); t = Math.max(0, Math.min(len, time)); show(); keep(); }; // before the first play a jump starts the video, so it is stopped again there
    const watch = () => { clearInterval(tick); tick = setInterval(() => { if (!on || !yt.getCurrentTime) return; const c = yt.getCurrentTime() || 0; if (c > 0.3 && !begun) { begun = true; hand.hidden = false; show(); } if (!drag) t = c || t; if (!begun) return; if (performance.now() - saved > 5000) { saved = performance.now(); keep(); } show(); }, 250); };
    const state = (s) => {
      if (over) return; const d = yt.getDuration && yt.getDuration(); if (d && Math.abs(d - len) > 1) { len = d; seek.max = Math.floor(d); dots(); }
      if (s === 1) { if (stopAt !== null) { begun = true; hand.hidden = false; t = stopAt; stopAt = null; yt.pauseVideo(); show(); return; } on = true; ui.playing(w); face(); watch(); show(); }
      else if (s === 2 || s === 0) { clearInterval(tick); if (on) { t = s === 0 ? len : yt.getCurrentTime() || t; } on = false; face(); show(); keep(); }
    };
    const sorry = (why, retry) => {
      if (over) return; clearInterval(tick); on = false; face(); if (yt && yt.destroy) { try { yt.destroy(); } catch (_) { /* half made */ } } yt = null; screen.hidden = true; hand.hidden = true; $('.play').hidden = true; $('.wrote').hidden = true; const s = $('.sorry'); s.hidden = false;
      s.innerHTML = `<p>${esc(why)}</p><div>${retry ? '<button class="again">Try again</button>' : ''}<a href="${page(t)}" target="_blank" rel="noopener">Watch on YouTube</a></div>`; if (retry) s.querySelector('.again').onclick = start;
    };
    const start = () => {
      $('.sorry').hidden = true; screen.hidden = false; $('.play').hidden = false; begun = false; const old = screen.querySelector('.yt, iframe'), hole = document.createElement('div'); hole.className = 'yt'; if (old) old.replaceWith(hole); else screen.prepend(hole); show();
      load().then((YT) => {
        if (over) return; const late = setTimeout(() => sorry('The video didn’t load. Check your internet.', true), 15000);
        yt = new YT.Player(hole, { videoId: v.video, width: '100%', height: '100%', playerVars: { playsinline: 1, controls: 0, rel: 0, iv_load_policy: 3, disablekb: 1, start: Math.floor(t), origin: location.origin }, events: {
          onReady: () => { clearTimeout(late); if (!over) { state(-1); show(); } }, onStateChange: (e) => state(e.data),
          onError: (e) => { clearTimeout(late); sorry(e.data === 100 ? 'This video has been taken down.' : e.data === 101 || e.data === 150 ? `${v.teacher} doesn’t let this one play here.` : 'This one won’t play here.', false); }
        } });
      }).catch(() => sorry('YouTube didn’t load. Check your internet.', true));
    };
    $('.pp').onclick = press; $('.b10').onclick = () => go(t - 10);
    $('.sp').onclick = (e) => { speed = SPEEDS[(SPEEDS.indexOf(speed) + 1) % SPEEDS.length]; if (yt && yt.setPlaybackRate) yt.setPlaybackRate(speed); e.currentTarget.textContent = speed + '×'; };
    seek.oninput = () => { drag = true; t = +seek.value; show(); }; seek.onchange = () => { drag = false; go(+seek.value); };
    const fit = () => { const W = stage.clientWidth, H = stage.clientHeight, a = Math.min(W, H * 16 / 9); screen.style.width = a + 'px'; screen.style.height = a * 9 / 16 + 'px'; }, ro = new ResizeObserver(fit); ro.observe(stage); fit();
    box.get(key).then((l) => { notes = l; dots(); show(); }); start();
    w.pause = () => { if (on) pause(); }; w.writing = () => lay.writing; w.undo = () => $('.undo').click();
    w.end = () => { over = true; clearInterval(tick); ro.disconnect(); lay.end(); hand.remove(); out.remove(); if (yt && yt.destroy) { try { yt.destroy(); } catch (_) { /* half made */ } } w.pause = w.writing = w.undo = null; };
  };
})();
