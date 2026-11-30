/* The season and the Drivers page.
   Season 1 starts on Monday 30 November 2026. Each round runs Monday to Sunday. Study time in Sessions is the race:
   the hours you log are ranked against the field and score F1 points. A ranked qualifying weekend scores pole points too.
   Rival results are worked out from seeds, so the standings never need storing and never change after a round closes. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const WEEK = 7 * 86400000, START = new Date(2026, 10, 30).getTime();
  const S = (A.season = {});
  S.start = () => START;
  S.round = (t) => Math.floor(((t || Date.now()) - START) / WEEK) + 1;
  S.window = (n) => [START + (n - 1) * WEEK, START + n * WEEK];
  S.begun = () => Date.now() >= START;
  S.closed = () => Math.max(0, S.round() - 1);
  const fmtDay = (t) => new Date(t).toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' });
  S.label = (n) => { const w = S.window(n); return new Date(w[0]).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }) + ' to ' + new Date(w[1] - 1).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }); };

  const hash = (s) => { let h = 0; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; };
  const rngOf = (seed) => A.rng(hash(String(seed)));
  const gauss = (rnd) => Math.sqrt(-2 * Math.log(Math.max(1e-9, rnd()))) * Math.cos(2 * Math.PI * rnd());
  const SUBJ = [['maths', 'Maths'], ['cs', 'Comp sci'], ['econ', 'Economics']];
  S.SUBJ = SUBJ;

  /* ---------- hours ---------- */
  const meanHours = (d) => 5 + ((d.acc + d.cons) / 2) * 0.9;
  const rivalHours = (d, n) => {
    const rnd = rngOf('h' + d.id + n); let h = meanHours(d) + gauss(rnd) * (11 - d.cons) * 0.7, mood = '';
    if (d.moods) { const roll = rnd() * 100; if (roll < d.moods.sober) { mood = 'sober'; h *= 1.3; } else if (roll < d.moods.sober + d.moods.bored) mood = 'bored'; else { mood = 'hangover'; h *= 0.3; } }
    return { h: Math.max(0.2, h), mood };
  };
  /* Rivals log hours day by day: some days big, some days nothing, so the board moves even when you do nothing. */
  const DAY = 86400000;
  const dayWeights = (d, n) => { const rnd = rngOf('w' + d.id + n), w = []; for (let i = 0; i < 7; i++) w.push(rnd() < 0.12 ? 0.04 : Math.exp(gauss(rnd) * 0.55)); const t = w.reduce((a, b) => a + b, 0); return w.map((x) => x / t); };
  // how much of a day the rivals have done by a given time: nothing before 7, all of it by 22
  const dayFrac = (t) => { const x = new Date(t), h = x.getHours() + x.getMinutes() / 60; return A.clamp((h - 7) / 15, 0, 1); };
  const rivalSoFar = (d, n, now) => { const w = dayWeights(d, n), tot = rivalHours(d, n).h, el = (now - S.window(n)[0]) / DAY, full = Math.min(7, Math.floor(el)); let s = 0; for (let i = 0; i < full; i++) s += w[i]; if (full < 7) s += w[full] * dayFrac(now); return tot * s; };
  // one day's hours for everyone: day starts at local midnight
  S.dayTable = (t) => {
    const d0 = new Date(t); d0.setHours(0, 0, 0, 0); const start = d0.getTime(), n = S.round(start), i = Math.round((start - S.window(n)[0]) / DAY);
    if (n < 1) return null;
    const now = Date.now(), f = start === new Date(now).setHours(0, 0, 0, 0) ? dayFrac(now) : 1;
    const cars = A.DRIVERS.map((d) => ({ id: d.id, name: d.name, team: d.team, hours: rivalHours(d, n).h * dayWeights(d, n)[i] * f }));
    cars.push({ id: 'you', name: 'You', team: 'arete', hours: A.state.studies.filter((x) => x.ts >= start && x.ts < start + DAY).reduce((a, x) => a + x.ms, 0) / 3600000 });
    return cars.sort((a, b) => b.hours - a.hours);
  };
  const userHours = (n, shift) => { const w = S.window(n), s = w[0] - (shift || 0), e = w[1] - (shift || 0); return A.state.studies.filter((x) => x.ts >= s && x.ts < e).reduce((a, x) => a + x.ms, 0) / 3600000; };
  const bestRanked = (n, shift) => {
    const w = S.window(n), s = w[0] - (shift || 0), e = w[1] - (shift || 0);
    return (A.state.ranked || []).filter((x) => x.ts >= s && x.ts < e && x.pts > 0).reduce((b, x) => (!b || x.finalPos < b.finalPos ? x : b), null);
  };
  const avgRating = (d) => (A.driverRating(d, 'maths') + A.driverRating(d, 'cs') + A.driverRating(d, 'econ')) / 3;

  // one round: hours, race points, quali points for all 22 cars
  S.roundTable = (n, partial) => {
    const now = Date.now();
    const cars = A.DRIVERS.map((d) => { const r = rivalHours(d, n); return { id: d.id, name: d.name, team: d.team, hours: partial ? rivalSoFar(d, n, now) : r.h, mood: r.mood, base: avgRating(d) + gauss(rngOf('q' + d.id + n)) * (11 - d.cons) * 18 }; });
    cars.push({ id: 'ghost', name: 'You, last month', team: 'arete', hours: userHours(n, 28 * 86400000) * (partial ? 1 : 1), mood: '', base: 0 });
    cars.push({ id: 'you', name: 'You', team: 'arete', hours: userHours(n), mood: '', base: 0 });
    // race: the hours are the race
    cars.slice().sort((a, b) => b.hours - a.hours).forEach((c, i) => { c.racePos = i + 1; c.race = c.hours > 0 ? (A.FP[i] || 0) : 0; });
    // qualifying: your best ranked weekend in the round, and a simulated order for the rivals
    const you = bestRanked(n), gh = bestRanked(n, 28 * 86400000), ais = cars.filter((c) => c.id !== 'you' && c.id !== 'ghost').sort((a, b) => b.base - a.base);
    let k = 0;
    ais.forEach((c) => { k++; let pos = k; if (you && pos >= you.finalPos) pos++; if (gh && pos >= gh.finalPos) pos++; c.quali = pos <= 10 ? 11 - pos : 0; });
    cars.forEach((c) => { if (c.id === 'you') c.quali = you ? you.pts : 0; if (c.id === 'ghost') c.quali = gh ? gh.pts : 0; c.total = c.race + c.quali; });
    return cars;
  };
  // the championship over every closed round
  S.standings = () => {
    const tot = {}, mk = (c) => (tot[c.id] = tot[c.id] || { id: c.id, name: c.name, team: c.team, race: 0, quali: 0, total: 0, hours: 0 });
    for (let n = 1; n <= S.closed(); n++) S.roundTable(n, false).forEach((c) => { const t = mk(c); t.race += c.race; t.quali += c.quali; t.total += c.total; t.hours += c.hours; });
    A.DRIVERS.forEach((d) => mk({ id: d.id, name: d.name, team: d.team })); mk({ id: 'ghost', name: 'You, last month', team: 'arete' }); mk({ id: 'you', name: 'You', team: 'arete' });
    return Object.keys(tot).map((k) => tot[k]).sort((a, b) => b.total - a.total || b.quali - a.quali || (a.name < b.name ? -1 : 1));
  };

  /* ---------- the banner for Home ---------- */
  A.seasonBannerHtml = () => {
    const now = Date.now();
    if (!S.begun()) {
      const hrs = Math.max(0, Math.ceil((START - now) / 3600000));
      return `<a class="cardlink" href="#/drivers" style="flex:none;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:16px 24px;border-color:var(--accent)"><span class="label">Season 1</span><span style="font-size:16px;font-weight:500">Lights out ${esc(fmtDay(START))}. Round 1 starts in ${hrs} ${hrs === 1 ? 'hour' : 'hours'}.</span><span style="color:var(--accent);font-size:14px">See the grid</span></a>`;
    }
    const n = S.round(), w = S.window(n), live = S.roundTable(n, true), you = live.find((c) => c.id === 'you'), pos = you ? you.racePos : 0, st = S.standings(), me = st.findIndex((x) => x.id === 'you') + 1;
    return `<a class="cardlink" href="#/drivers" style="flex:none;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:16px 24px"><span class="label">Season 1. Round ${n}</span><span style="font-size:16px;font-weight:500">${A.focusText ? A.focusText(you.hours * 3600000) : you.hours.toFixed(1) + ' h'} logged this round. ${you.hours > 0 ? 'Running P' + pos + ' in the race.' : 'Log a session to score race points.'}${S.closed() ? ' You are P' + me + ' in the championship.' : ''}</span><span class="mono muted" style="font-size:12px">ENDS ${esc(new Date(w[1] - 1).toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' }).toUpperCase())}</span></a>`;
  };

  /* ---------- the Drivers page ---------- */
  const ini = (n) => { if (n === 'You, last month') return 'YL'; const p = n.replace('J. ', '').split(' '); return (p.length > 1 ? p[0][0] + p[1][0] : n.slice(0, 2)).toUpperCase(); };
  const mon = (id, team) => `<span class="dmon" style="background:${A.TEAMS[team][1]}">${ini(id === 'you' ? 'You' : (A.driverById(id) || { name: id === 'ghost' ? 'You, last month' : id }).name)}</span>`;
  const nameOf = (id) => (id === 'you' ? A.state.name && A.state.name !== 'You' ? A.state.name : 'You' : id === 'ghost' ? 'You, last month' : A.driverById(id).name);
  const teamOf = (id) => (id === 'you' || id === 'ghost' ? 'arete' : A.driverById(id).team);
  const ratingOf = (id, sid) => {
    if (id === 'you') { const r = A.subjectRating(A.subject(sid)); return r == null ? null : Math.round(r); }
    if (id === 'ghost') { const v = A.valueAgo ? A.valueAgo(sid, 28) : null, r = A.subjectRating(A.subject(sid)); return v != null ? Math.round(v) : r == null ? null : Math.round(r - 60); }
    return A.driverRating(A.driverById(id), sid);
  };
  const overallOf = (id) => { const v = SUBJ.map((s) => ratingOf(id, s[0])).filter((x) => x != null); return v.length ? Math.round(v.reduce((a, b) => a + b, 0) / v.length) : null; };
  const formLine = (id, sid) => {
    const d = A.driverById(id), base = sid === 'o' ? overallOf(id) : ratingOf(id, sid), out = []; if (base == null) return [];
    for (let i = 0; i < 8; i++) { const rnd = rngOf('f' + id + sid + i); out.push(base + gauss(rnd) * (d ? (11 - d.cons) * 9 : 12) + (i - 7) * 3); }
    return out;
  };
  const spark = (v, color) => { if (v.length < 2) return ''; const mn = Math.min.apply(null, v), mx = Math.max.apply(null, v); return `<svg viewBox="0 0 120 38" width="100%" height="44" preserveAspectRatio="none" role="img" aria-label="Rating over the last 8 weekends"><polyline fill="none" stroke="${color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke" points="${v.map((y, i) => (i * 120 / 7).toFixed(1) + ',' + (34 - (y - mn) / (mx - mn || 1) * 30).toFixed(1)).join(' ')}"/></svg>`; };
  const ui = () => A.ui.drv || (A.ui.drv = { view: 'champ', sub: 'o', sel: 'you' });
  const row = (id, extra) => `<div class="who">${mon(id, teamOf(id))}<div><b>${esc(nameOf(id))}</b><small>${esc(A.TEAMS[teamOf(id)][0])}</small></div>${extra || ''}</div>`;

  const champ = () => {
    const u = ui(), st = S.standings(), n = S.round(), begun = S.begun(), lead = st[0] ? st[0].total : 0;
    const rows = st.map((t, i) => `<tr class="drow ${t.id === u.sel ? 'sel' : ''} ${teamOf(t.id) === 'arete' ? 'mine' : ''}" data-act="drvSel" data-id="${t.id}"><td class="pos">${i + 1}</td><td>${row(t.id)}</td><td class="r num">${t.quali}</td><td class="r num">${t.race}</td><td class="r num" style="color:var(--glow2)">${t.total}</td><td class="r num muted">${i === 0 ? (t.total ? 'Leader' : '') : '-' + (lead - t.total)}</td></tr>`).join('');
    let race = '';
    if (begun) {
      const live = S.roundTable(n, true).slice().sort((a, b) => a.racePos - b.racePos);
      race = `<div class="panel"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span class="label">This round's race. Study time</span><span class="mono muted" style="font-size:12px">ROUND ${n}. ${esc(S.label(n).toUpperCase())}</span></div><p class="note" style="margin:0">Provisional. Rivals are shown at the pace they have kept so far this round. Your hours are real.</p>
        <table class="dtab"><thead><tr><th>Pos</th><th>Driver</th><th class="r">Hours</th><th class="r">Points</th></tr></thead><tbody>${live.map((c) => `<tr class="drow ${c.id === u.sel ? 'sel' : ''} ${c.team === 'arete' ? 'mine' : ''}" data-act="drvSel" data-id="${c.id}"><td class="pos">${c.racePos}</td><td>${row(c.id, c.mood === 'hangover' ? ' <span class="tag2 am">hangover</span>' : '')}</td><td class="r num">${c.hours.toFixed(1)} h</td><td class="r num" style="color:var(--glow2)">${c.race}</td></tr>`).join('')}</tbody></table></div>`;
    }
    let daily = '';
    if (begun) {
      const part = (title, tb, note) => !tb ? '' : `<div style="flex:1 1 260px;min-width:0"><span class="label">${title}</span><p class="note" style="margin:4px 0 8px">${note}</p>${tb.slice(0, 6).concat(tb.slice(6).filter((c) => c.id === 'you')).map((c) => `<div class="line" style="${c.id === 'you' ? 'color:var(--glow2)' : ''}"><span style="flex:1">${esc(c.name)}</span><span class="num">${c.hours.toFixed(1)} h</span></div>`).join('')}</div>`;
      const td = S.dayTable(Date.now()), yd = S.dayTable(Date.now() - DAY);
      daily = `<div class="panel"><span class="label">Daily log</span><div style="display:flex;flex-wrap:wrap;gap:24px">${part('Today so far', td, 'Rivals log through the day. Your hours are what you log.')}${yd ? part('Yesterday', yd, 'Final hours from the day before.') : '<div style="flex:1 1 260px"><span class="label">Yesterday</span><p class="note" style="margin:4px 0 0">The season started today, so there is no yesterday yet.</p></div>'}</div></div>`;
    }
    return `<div class="dcol"><div class="panel">${begun ? '' : `<div class="dstart"><span class="label" style="color:var(--accent)">Season 1</span><div class="h3">Lights out ${esc(fmtDay(START))}</div><p class="note" style="margin:0">Round 1 runs ${esc(S.label(1))}. Study time in Sessions is the race, and a ranked qualifying weekend scores pole points. Results land on Sunday night. Everyone starts on zero.</p></div>`}
      <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span class="label">Driver championship</span><span class="mono muted" style="font-size:12px">${S.closed() ? 'AFTER ' + S.closed() + (S.closed() === 1 ? ' ROUND' : ' ROUNDS') : 'BEFORE ROUND 1'}</span></div>
      <p class="note" style="margin:0"><b style="color:var(--text);font-weight:500">Study time is the race:</b> the hours you log each round are ranked against the field and the top ten score 25, 18, 15, 12, 10, 8, 6, 4, 2 and 1. <b style="color:var(--text);font-weight:500">Qualifying scores too:</b> your best ranked weekend of the round scores 10 for pole, 9 for P2, down to 1 for P10.</p>
      <table class="dtab"><thead><tr><th>Pos</th><th>Driver</th><th class="r">Quali</th><th class="r">Race</th><th class="r">Total</th><th class="r">Gap</th></tr></thead><tbody>${rows}</tbody></table></div>${race}${daily}</div>`;
  };
  const power = () => {
    const u = ui(), k = u.sub, ids = A.DRIVERS.map((d) => d.id).concat(['you', 'ghost']);
    const val = (id) => (k === 'o' ? overallOf(id) : ratingOf(id, k)), list = ids.slice().sort((a, b) => (val(b) == null ? -1 : val(b)) - (val(a) == null ? -1 : val(a)));
    const body = list.map((id, i) => {
      const d = A.driverById(id), r = val(id), f = d && k !== 'o' ? d.f[k] : null; let tag = '';
      if (f != null) tag = f >= 0.95 ? '<span class="tag2 ok">specialist</span>' : '<span class="tag2 vi">visiting</span>';
      if (d && d.moods) tag += ' <span class="tag2 am">chaotic</span>';
      return `<tr class="drow ${id === u.sel ? 'sel' : ''} ${teamOf(id) === 'arete' ? 'mine' : ''}" data-act="drvSel" data-id="${id}"><td class="pos">${i + 1}</td><td>${row(id)}</td><td class="r num" style="color:var(--glow2)">${r == null ? '--' : r.toLocaleString('en-GB')}</td><td style="width:120px">${f != null ? `<div class="dbar" title="Time given to this subject"><i style="width:${Math.round(f * 100)}%"></i></div>` : ''}</td><td class="r">${tag}</td></tr>`;
    }).join('');
    return `<div class="panel"><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center"><span class="label">Power rankings</span><div class="seg" role="group" aria-label="Subject">${[['o', 'Overall']].concat(SUBJ).map((s) => `<button class="${k === s[0] ? 'on' : ''}" data-act="drvSub" data-k="${s[0]}">${s[1]}</button>`).join('')}</div></div>
      <p class="note" style="margin:0">${k === 'o' ? 'Average across all three subjects.' : 'Rating in this subject. The bar is how much of their time each driver gave it. Visitors are brilliant but rarely beat a specialist.'} Yours comes from your real topic ratings.</p>
      <table class="dtab"><thead><tr><th>#</th><th>Driver</th><th class="r">Rating</th><th>${k === 'o' ? '' : 'Time given'}</th><th></th></tr></thead><tbody>${body}</tbody></table></div>`;
  };
  const teams = () => {
    const st = S.standings(), tot = {}; st.forEach((t) => { tot[t.team] = (tot[t.team] || 0) + t.total; });
    const keys = Object.keys(A.TEAMS).sort((a, b) => (tot[b] || 0) - (tot[a] || 0) || (a < b ? -1 : 1));
    return `<div class="panel"><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap"><span class="label">Constructors</span><span class="mono muted" style="font-size:12px">BOTH DRIVERS' POINTS COUNT</span></div><div class="dteams">${keys.map((t, i) => {
      const ms = t === 'arete' ? ['you', 'ghost'] : A.DRIVERS.filter((d) => d.team === t).map((d) => d.id);
      return `<div class="dteam"><div class="dstripe" style="background:${A.TEAMS[t][1]}"></div><div class="dhead"><b style="font-weight:500;font-size:17px">${esc(A.TEAMS[t][0])}</b><span class="num" style="color:var(--glow2)">${tot[t] || 0}</span></div><span class="mono muted" style="font-size:11px">P${i + 1}</span><p class="note" style="font-size:13.5px;margin:0">${esc(A.TEAMS[t][2])}</p>${ms.map((id) => `<a href="#/drivers" class="who" data-act="drvSel" data-id="${id}" style="padding:4px 0">${mon(id, t)}<b style="font-weight:500">${esc(nameOf(id))}</b></a>`).join('')}</div>`; }).join('')}</div></div>`;
  };
  const bar = (n) => `<div class="dbar"><i style="width:${n * 10}%"></i></div>`;
  const chance = (you, them, cons) => { const spread = 400 + (10 - (cons == null ? 6 : cons)) * 50, p = 1 / (1 + Math.pow(10, (them - you) / spread)); return Math.max(1, Math.round(p * 100)); };
  const profile = () => {
    const u = ui(), id = u.sel, d = A.driverById(id), team = teamOf(id), t = A.TEAMS[team];
    const stats = d ? `<div class="dstat"><span>Talent</span>${bar(d.T)}<span class="n">${d.T}</span></div><div class="dstat"><span>Pace</span>${bar(d.pace)}<span class="n">${d.pace}</span></div><div class="dstat"><span>Accuracy</span>${bar(d.acc)}<span class="n">${d.acc}</span></div><div class="dstat"><span>Consistency</span>${bar(d.cons)}<span class="n">${d.cons}</span></div>` : '';
    const mood = d && d.moods ? `<div class="dsub"><span class="label">Weekend mood. Rolled every weekend</span><div style="display:flex;height:10px;border-radius:9px;overflow:hidden;margin-top:10px"><i style="width:${d.moods.sober}%;background:#7FD4B5"></i><i style="width:${d.moods.bored}%;background:#E8C170"></i><i style="width:${100 - d.moods.sober - d.moods.bored}%;background:#F08A8A"></i></div><div style="display:flex;justify-content:space-between;margin-top:6px" class="note"><span>Sober ${d.moods.sober}%. Fastest car</span><span>Hammered ${100 - d.moods.sober - d.moods.bored}%. Blunders</span></div></div>` : '';
    const subs = SUBJ.map((s) => {
      const k = s[0], r = ratingOf(id, k), me = ratingOf('you', k), f = d ? d.f[k] : null;
      return `<div class="dsub"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:10px"><b style="font-weight:500">${s[1]}</b><span class="num" style="color:var(--glow2);font-size:18px" id="rt-${k}">${r == null ? '--' : r.toLocaleString('en-GB')}</span></div>${f != null ? `<div style="display:flex;justify-content:space-between" class="note"><span>Time given <b id="fv-${k}" style="color:var(--text);font-weight:500">${Math.round(f * 100)}%</b></span><span>${f >= 0.95 ? 'specialist' : 'visiting'}</span></div><input type="range" min="0" max="100" value="${Math.round(f * 100)}" data-act="drvWhat" data-k="${k}" aria-label="Time given to ${s[1]}">` : ''}
        <div class="note" style="margin-top:4px">${id === 'you' ? 'Your real rating from Qualifying.' : me == null ? 'You have no rating here yet.' : 'You: ' + me.toLocaleString('en-GB') + '. ' + (r > me ? 'They are ' + (r - me) + ' ahead. Your chance in a given weekend: ' + chance(me, r, d ? d.cons : 7) + '%.' : 'You are ' + (me - r) + ' ahead.')}</div></div>`;
    }).join('');
    const st = S.standings(), pos = st.findIndex((x) => x.id === id) + 1, line = st[pos - 1];
    return `<div class="panel"><div style="display:flex;gap:16px;align-items:center"><div class="davatar" style="background:${t[1]}">${ini(nameOf(id))}</div><div style="min-width:0"><div class="dbig">${esc(nameOf(id))}</div><div class="mono muted" style="margin-top:4px;font-size:11px">${esc(t[0]).toUpperCase()}</div></div></div>
      <p class="note" style="margin:0">${esc(d ? d.quirk : id === 'you' ? 'Your driver. Study time is your race.' : 'Your past self. Your teammate.')}</p>
      <div class="line" style="border-top:1px solid var(--line)"><span style="flex:1">Championship</span><span class="num">P${pos} <span class="muted" style="font-size:13px">${line ? line.total + ' pts' : ''}</span></span></div>${stats}${mood}${d ? `<div class="dsub"><span class="label">Rating, last 8 weekends. Simulated</span>${spark(formLine(id, 'o'), t[1])}</div>` : ''}${subs}${d ? `<p class="note" style="margin:0">Drag a slider to see what if ${esc(d.name.split(' ')[0])} gave a subject more or less of their time. Talent stays the same. Focus decides the rating.</p>` : ''}</div>`;
  };
  A.routes.drivers = {
    render() {
      const u = ui();
      return `<section><div class="label">${S.begun() ? 'Season 1. Round ' + S.round() : 'Season 1. Starts today'}</div><h1 class="h1" style="margin-top:6px">The grid. <em>22 cars.</em></h1></section>
        <div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center"><div class="seg" role="group" aria-label="Drivers view">${[['champ', 'Championship'], ['power', 'Power rankings'], ['teams', 'Teams']].map((s) => `<button class="${u.view === s[0] ? 'on' : ''}" data-act="drvView" data-k="${s[0]}">${s[1]}</button>`).join('')}</div><a class="btn ghost sm" href="#/standings">Past versions of you</a></div>
        <div class="dgrid"><div>${u.view === 'champ' ? champ() : u.view === 'power' ? power() : teams()}</div><div class="dside">${profile()}</div></div>`;
    }
  };
  A.acts.drvView = (el) => { ui().view = el.dataset.k; A.render(); };
  A.acts.drvSub = (el) => { ui().sub = el.dataset.k; A.render(); };
  A.acts.drvSel = (el) => { ui().sel = el.dataset.id; const y = window.scrollY; A.render(); window.scrollTo(0, y); };
  // the what-if slider only redraws numbers, not the page
  document.addEventListener('input', (e) => {
    const t = e.target; if (!t.matches || !t.matches('input[data-act=drvWhat]')) return;
    const d = A.driverById(ui().sel), k = t.dataset.k, f = t.value / 100; if (!d) return;
    const fv = document.getElementById('fv-' + k), rt = document.getElementById('rt-' + k);
    if (fv) fv.textContent = t.value + '%'; if (rt) rt.textContent = Math.round(1000 + d.T * (0.4 + 0.6 * f) * 130 + A.FIELD_OFFSET).toLocaleString('en-GB');
  });
})();
