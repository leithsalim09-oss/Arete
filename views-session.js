/* Sessions are pure focus time. You start the clock, a car runs laps, and the sectors flash
   purple, green or yellow. Nothing here changes your rating: ratings come from Qualifying questions
   and from results you log. */
(function () {
  const A = window.A;

  const hash = (s) => { let h = 0; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; };
  const P = '#B04CFF', G = '#3BE08A', Y = '#FFD60A';

  // Lap and sector times are a show, not a measurement. They are generated from the session id,
  // so the same session always shows the same laps. Purple means a best sector so far this session.
  A.lapInfo = (id, count) => {
    const rnd = A.rng(hash(id));
    const base = [12.4, 14.1, 11.6];
    const best = [base[0] + 0.7, base[1] + 0.7, base[2] + 0.7];
    const laps = [];
    for (let k = 0; k < count; k++) {
      const prev = laps[k - 1], secs = [];
      for (let s = 0; s < 3; s++) {
        const t = Math.round((base[s] + (rnd() - 0.5) * 2.2 - Math.min(k, 8) * 0.03) * 1000) / 1000;
        let c = Y;
        if (t < best[s]) { c = P; best[s] = t; }
        else if (prev ? t < prev.secs[s].t : t < base[s]) c = G;
        secs.push({ t, c });
      }
      laps.push({ secs, total: secs[0].t + secs[1].t + secs[2].t });
    }
    return laps;
  };

  A.liveElapsed = (a, now) => now - a.start - a.paused - (a.pauseAt ? now - a.pauseAt : 0);

  A.acts.startLive = () => {
    const b = A.ui.book, ty = A.TYRES.find((t) => t.id === b.tyre);
    if (!b.topicId) return;
    A.state.active = { id: A.uid(), subjectId: b.subjectId, topicId: b.topicId, tyre: b.tyre, start: Date.now(), paused: 0, pauseAt: 0, planned: ty.minutes * 60000, plannedLaps: ty.laps };
    A.save(); location.hash = '#/live';
  };

  // One lap takes about 38 seconds of real time, and the lap time shown is that real time.
  function state(a) {
    const now = Date.now(), el = A.liveElapsed(a, now);
    const info = A.lapInfo(a.id, Math.floor(el / 33000) + 2);
    let t = 0, lapIdx = 0, within = 0;
    for (let k = 0; k < info.length; k++) {
      const dur = info[k].total * 1000;
      if (el < t + dur || k === info.length - 1) { lapIdx = k; within = A.clamp((el - t) / dur, 0, 1); break; }
      t += dur;
    }
    const secs = info[lapIdx].secs, tot = info[lapIdx].total, at = within * tot;
    const sectorsDone = at >= secs[0].t + secs[1].t ? 2 : at >= secs[0].t ? 1 : 0;
    const start = sectorsDone === 0 ? 0 : sectorsDone === 1 ? secs[0].t : secs[0].t + secs[1].t;
    const prog = (sectorsDone + A.clamp((at - start) / secs[sectorsDone].t, 0, 1)) / 3;
    return { el, lapIdx, within, sectorsDone, prog, info };
  }

  A.routes.live = {
    render() {
      const a = A.state.active;
      if (!a) return `<section class="panel"><h1 class="h1">No session running</h1><div><a class="btn" href="#/book">Book a session</a></div></section>`;
      const sub = A.subject(a.subjectId), tp = sub.topics.find((t) => t.id === a.topicId);
      const st = state(a), info = st.info, cur = info[st.lapIdx];
      const segs = [0, 1, 2].map((i) => `<path pathLength="300" d="${A.TRACK}" fill="none" stroke="${i < st.sectorsDone ? cur.secs[i].c : 'transparent'}" stroke-width="9" stroke-dasharray="98 202" stroke-dashoffset="${-100 * i}" style="transition:stroke 0.4s"/>`).join('');
      const done = info.slice(0, st.lapIdx);
      const fastest = done.length ? Math.min.apply(null, done.map((l) => l.total)) : null;
      const rows = done.slice(-5).reverse().map((l, i) => {
        const n = done.length - i;
        return `<div style="display:flex;align-items:center;gap:12px;padding:10px 0;border-top:1px solid var(--line)"><span class="mono muted" style="flex:0 0 52px;font-size:13px">LAP ${n}</span><span class="mono" style="flex:1;font-size:16px;font-weight:700">${A.time(l.total * 1000)}</span><span style="display:flex;gap:3px">${l.secs.map((s) => `<i style="width:18px;height:8px;border-radius:2px;background:${s.c}"></i>`).join('')}</span>${l.total === fastest ? '<span class="tag" style="background:#B04CFF;color:#fff">FASTEST</span>' : '<span style="width:70px"></span>'}</div>`;
      }).join('');
      const sectorChips = [0, 1, 2].map((i) => `<div style="flex:1 1 90px;padding:10px 12px;background:var(--panel2);border-radius:8px;border-bottom:4px solid ${i < st.sectorsDone ? cur.secs[i].c : 'var(--line2)'}"><div class="mono muted" style="font-size:11px">SECTOR ${i + 1}</div><div class="mono" style="font-size:16px;font-weight:700">${i < st.sectorsDone ? (cur.secs[i].t).toFixed(3) : '--.---'}</div></div>`).join('');
      return `<section class="row" style="align-items:flex-start"><div class="panel col" style="flex:1 1 440px"><div class="track"><svg viewBox="0 0 780 400" role="img" aria-label="Track map with your car. Sector colours appear as you complete each sector."><path d="${A.TRACK}" fill="none" stroke="var(--panel2)" stroke-width="30" stroke-linejoin="round"/><path id="trk" d="${A.TRACK}" fill="none" stroke="var(--line2)" stroke-width="4"/>${segs}<line x1="98" y1="226" x2="128" y2="270" stroke="var(--text)" stroke-width="4"/><circle id="car" r="11" fill="#FF3B3B" stroke="var(--text)" stroke-width="3"/></svg></div></div>
        <div class="col" style="flex:1 1 340px;display:flex;flex-direction:column;gap:16px">
          <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><h2 class="label" style="color:${sub.color}">${A.esc(sub.name)}. ${A.esc(tp ? tp.name : '')}</h2><span class="mono" style="font-size:13px;font-weight:700;color:${a.pauseAt ? 'var(--yellow)' : 'var(--up)'}">${a.pauseAt ? 'IN THE PITS' : 'ON TRACK'}</span></div>
          <div class="timer" id="lv-time" style="font-size:72px">${A.clock(st.el)}</div>
          <div class="mono muted" style="font-size:14px">LAP ${st.lapIdx + 1}. TARGET ${A.clock(a.planned)}. ${A.TYRES.find((t) => t.id === a.tyre).name.toUpperCase()} TYRE</div>
          <div class="bar" role="img" aria-label="Progress through the session"><i id="lv-bar" style="width:${A.clamp((st.el / a.planned) * 100, 0, 100)}%"></i></div>
          <div style="display:flex;flex-wrap:wrap;gap:8px">${sectorChips}</div>
          <div style="display:flex;flex-wrap:wrap;gap:10px"><button class="btn ghost sm" data-act="pit">${a.pauseAt ? 'Back on track' : 'Pit stop'}</button><button class="btn sm" data-act="finishLive">Chequered flag. Finish</button><button class="btn ghost sm" data-act="cancelLive">Cancel</button></div>
          ${rows ? `<div><div class="label" style="margin:8px 0 4px">Lap times</div>${rows}</div>` : '<p class="note">Your first lap times appear when you complete a lap. Laps and sector colours are for fun. They do not change your rating.</p>'}
        </div></section>`;
    },
    mount() {
      const a = A.state.active;
      if (!a) return;
      const trk = document.getElementById('trk'), car = document.getElementById('car');
      if (!trk) return;
      const L = trk.getTotalLength();
      const first = state(a);
      const tick = () => {
        const s = state(a);
        if (s.lapIdx !== first.lapIdx || s.sectorsDone !== first.sectorsDone) { A.render(); return; }
        const pt = trk.getPointAtLength(s.prog * L * 0.999);
        car.setAttribute('cx', pt.x); car.setAttribute('cy', pt.y);
        document.getElementById('lv-time').textContent = A.clock(s.el);
        document.getElementById('lv-bar').style.width = A.clamp((s.el / a.planned) * 100, 0, 100) + '%';
      };
      tick();
      A.ui.intervals.push(setInterval(tick, 50));
    }
  };

  A.acts.pit = () => {
    const a = A.state.active; if (!a) return;
    if (a.pauseAt) { a.paused += Date.now() - a.pauseAt; a.pauseAt = 0; } else a.pauseAt = Date.now();
    A.save(); A.render();
  };
  A.acts.cancelLive = () => { if (confirm('Cancel this session? The time will not be saved.')) { A.state.active = null; A.save(); location.hash = '#/book'; } };
  A.acts.finishLive = () => {
    const a = A.state.active; if (!a) return;
    const ms = A.liveElapsed(a, Date.now());
    if (ms < 10000) { A.toast('Study for at least 10 seconds first'); return; }
    const st = state(a), info = st.info.slice(0, st.lapIdx);
    const rec = { id: a.id, ts: Date.now(), subjectId: a.subjectId, topicId: a.topicId, tyre: a.tyre, ms, laps: st.lapIdx, fastest: info.length ? Math.min.apply(null, info.map((l) => l.total)) : null };
    A.state.studies.push(rec);
    A.state.active = null;
    A.markActive(Date.now());
    A.save();
    location.hash = '#/study/' + rec.id;
  };

  /* race sim time in the last N days: only time spent sitting papers (sprints included) counts since Dec 2026.
     A paper left open is capped at twice its time allowance. Old Sessions no longer count. */
  A.paperMs = (p) => Math.min(p.time || 0, (p.limit || p.time || 0) * 2);
  A.studyMs = (days, subjectId) => {
    const since = Date.now() - days * A.DAY;
    return (A.state.papers || []).filter((p) => p.ts >= since && (!subjectId || p.subjectId === subjectId)).reduce((a, p) => a + A.paperMs(p), 0);
  };
  // "12 min" under an hour, "1.4 h" above
  A.focusText = (ms) => (ms < 60000 ? Math.round(ms / 1000) + ' s' : ms < 3600000 ? Math.round(ms / 60000) + ' min' : A.hours(ms) + ' h');
  // the newest sessions, as rows
  A.sessionRows = (n) => A.state.studies.slice().sort((a, b) => b.ts - a.ts).slice(0, n).map((s) => {
    const tp = A.topic(s.topicId);
    return `<a class="line hrow" href="#/study/${s.id}"><span style="width:10px;height:10px;border-radius:3px;background:${tp ? tp.subject.color : 'var(--muted)'};flex:0 0 10px"></span><span style="flex:1 1 220px;min-width:0"><span style="font-size:16px">${A.esc(tp ? tp.topic.name : 'Session')}</span><span class="mono muted" style="display:block;font-size:11px;margin-top:2px">${A.esc(tp ? tp.subject.name.toUpperCase() : '')}. ${A.ago(s.ts).toUpperCase()}${s.laps ? '. ' + s.laps + ' LAPS' : ''}</span></span><span class="num" style="font-size:16px">${A.focusText(s.ms)}</span></a>`;
  }).join('');
  A.hours = (ms) => { const h = ms / 3600000; return h < 10 ? h.toFixed(1) : String(Math.round(h)); };

  A.routes.study = {
    render(q, args) {
      const s = A.state.studies.find((x) => x.id === args[0]);
      if (!s) return `<section class="panel"><h1 class="h1">Session not found</h1><div><a class="btn" href="#/">Home</a></div></section>`;
      const tp = A.topic(s.topicId);
      return `<section><div class="label" style="color:${tp ? tp.subject.color : 'inherit'}">${A.esc(tp ? tp.subject.name + '. ' + tp.topic.name : '')}</div><h1 class="h1" style="margin-top:6px">Chequered flag</h1></section>
        <section class="row"><div class="panel col" style="flex:2 1 360px"><div class="label">Focus time</div><div class="timer" style="font-size:clamp(56px,10vw,104px)">${A.clock(s.ms)}</div><div class="note">${A.plural(s.laps, 'lap')} completed${s.fastest ? '. Fastest lap ' + A.time(s.fastest * 1000) : ''}.</div></div>
        <div class="panel col" style="flex:1 1 280px"><div class="label">This week</div><div class="num" style="font-size:56px">${A.focusText(A.studyMs(7))}</div><div class="note">Total focus time over the last 7 days.</div></div></section>
        <section class="panel out"><h2 class="label">Now prove it</h2><p class="note" style="font-size:16px">Focus time does not change your rating. Test yourself to see what stuck.</p><div style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn" href="#/quali?topic=${s.topicId}">Qualify on this topic</a><a class="btn ghost" href="#/log">Log results from elsewhere</a><a class="btn ghost" href="#/book">Book another</a></div></section>`;
    }
  };
})();
