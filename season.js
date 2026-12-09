/* The season and the Drivers page.
   Season 1 starts on Wednesday 9 December 2026 (Leith reset it that day, so earlier points no longer count; it first
   began on 30 November). Each round runs Monday to Sunday, and round 1 is the short week from Wed 9 to Sun 13 December. Points come from sprints (mock papers
   booked before each school test, sprints.js), Qualifying (a ranked weekend scores pole points) and, once built,
   Grand Prix results (the school tests). Study hours score nothing since 8 Dec 2026.
   Rival results are worked out from seeds, so the standings never need storing and never change after a round closes. */
(function () {
  const A = window.A;
  const esc = A.esc;
  // ANCHOR is the Monday of round 1; START is when points begin to count
  const WEEK = 7 * 86400000, ANCHOR = new Date(2026, 11, 7).getTime(), START = new Date(2026, 11, 9).getTime();
  const S = (A.season = {});
  S.start = () => START;
  S.anchor = () => ANCHOR;
  S.round = (t) => Math.floor(((t || Date.now()) - ANCHOR) / WEEK) + 1;
  S.window = (n) => [Math.max(START, ANCHOR + (n - 1) * WEEK), ANCHOR + n * WEEK];
  S.begun = () => Date.now() >= START;
  S.closed = () => Math.max(0, S.round() - 1);
  const fmtDay = (t) => new Date(t).toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' });
  S.label = (n) => { const w = S.window(n); return new Date(w[0]).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }) + ' to ' + new Date(w[1] - 1).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }); };

  const hash = (s) => { let h = 0; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; };
  const rngOf = (seed) => A.rng(hash(String(seed)));
  const gauss = (rnd) => Math.sqrt(-2 * Math.log(Math.max(1e-9, rnd()))) * Math.cos(2 * Math.PI * rnd());
  const SUBJ = [['maths', 'Maths'], ['cs', 'Comp sci'], ['econ', 'Economics']];
  S.SUBJ = SUBJ;

  const DAY = 86400000;
  const bestRanked = (n, shift) => {
    const w = S.window(n), s = w[0] - (shift || 0), e = w[1] - (shift || 0);
    return (A.state.ranked || []).filter((x) => x.ts >= s && x.ts < e && x.pts > 0).reduce((b, x) => (!b || x.finalPos < b.finalPos ? x : b), null);
  };
  const avgRating = (d) => (A.driverRating(d, 'maths') + A.driverRating(d, 'cs') + A.driverRating(d, 'econ')) / 3;

  // one round: sprint points, Grand Prix points (school test results, not built yet) and quali points for all 22 cars.
  // Since 8 Dec 2026 study hours score nothing: only sprints, Qualifying and races do.
  S.roundTable = (n, partial) => {
    const w = S.window(n), sp = A.sprint ? A.sprint.pointsIn(w[0], w[1]) : {};
    const cars = A.DRIVERS.map((d) => ({ id: d.id, name: d.name, team: d.team, base: avgRating(d) + gauss(rngOf('q' + d.id + n)) * (11 - d.cons) * 18 }));
    cars.push({ id: 'ghost', name: 'You, last month', team: 'arete', base: 0 });
    cars.push({ id: 'you', name: 'You', team: 'arete', base: 0 });
    cars.forEach((c) => { c.sprint = sp[c.id] || 0; c.gp = 0; c.race = c.sprint + c.gp; });
    // qualifying: your best ranked weekend in the round, and a simulated order for the rivals
    const you = bestRanked(n), gh = bestRanked(n, 28 * 86400000), ais = cars.filter((c) => c.id !== 'you' && c.id !== 'ghost').sort((a, b) => b.base - a.base);
    let k = 0;
    ais.forEach((c) => { k++; let pos = k; if (you && pos >= you.finalPos) pos++; if (gh && pos >= gh.finalPos) pos++; c.quali = pos <= 10 ? 11 - pos : 0; });
    cars.forEach((c) => { if (c.id === 'you') c.quali = you ? you.pts : 0; if (c.id === 'ghost') c.quali = gh ? gh.pts : 0; c.total = c.race + c.quali; });
    return cars;
  };
  // the championship: every closed round, plus sprints already run in the round now
  S.standings = () => {
    const tot = {}, mk = (c) => (tot[c.id] = tot[c.id] || { id: c.id, name: c.name, team: c.team, sprint: 0, gp: 0, race: 0, quali: 0, total: 0 });
    for (let n = 1; n <= S.closed(); n++) S.roundTable(n, false).forEach((c) => { const t = mk(c); t.sprint += c.sprint; t.gp += c.gp; t.race += c.race; t.quali += c.quali; t.total += c.total; });
    if (S.begun() && A.sprint) { const w = S.window(S.round()), sp = A.sprint.pointsIn(w[0], w[1]); Object.keys(sp).forEach((id) => { const t = tot[id] || mk({ id, name: id === 'you' ? 'You' : id === 'ghost' ? 'You, last month' : (A.driverById(id) || {}).name, team: id === 'you' || id === 'ghost' ? 'arete' : (A.driverById(id) || {}).team }); t.sprint += sp[id]; t.race += sp[id]; t.total += sp[id]; }); }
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
    const n = S.round(), st = S.standings(), me = st.findIndex((x) => x.id === 'you') + 1, mine = st[me - 1] || { total: 0 }, nx = A.sprint ? A.sprint.next(now) : null;
    const sub = nx ? A.subject(nx.subjectId) : null, open = nx && A.sprint.isOpen(nx, now);
    const msg = nx ? (open ? 'Sprint open now: ' : 'Next sprint ') + (sub ? sub.name + ', ' : '') + (open ? A.sprint.title(nx) + '.' : A.sprint.fmt(A.sprint.opens(nx)) + '.') : 'No sprint booked. Add a school test and the sprints book themselves.';
    return `<a class="cardlink" href="#/pitwall" style="flex:none;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:16px 24px${open ? ';border-color:var(--accent)' : ''}"><span class="label">Season 1. Round ${n}</span><span style="font-size:16px;font-weight:500">${esc(msg)} You are P${me} in the championship on ${mine.total} ${mine.total === 1 ? 'point' : 'points'}.</span><span class="mono muted" style="font-size:12px">PIT WALL</span></a>`;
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
    const rows = st.map((t, i) => `<tr class="drow ${t.id === u.sel ? 'sel' : ''} ${teamOf(t.id) === 'arete' ? 'mine' : ''}" data-act="drvSel" data-id="${t.id}"><td class="pos">${i + 1}</td><td>${row(t.id)}</td><td class="r num">${t.quali}</td><td class="r num">${t.sprint || 0}</td><td class="r num">${t.gp || 0}</td><td class="r num" style="color:var(--glow2)">${t.total}</td><td class="r num muted">${i === 0 ? (t.total ? 'Leader' : '') : '-' + (lead - t.total)}</td></tr>`).join('');
    const sprints = begun && A.sprint ? A.sprint.roundHtml(n) : '';
    return `<div class="dcol"><div class="panel">${begun ? '' : `<div class="dstart"><span class="label" style="color:var(--accent)">Season 1</span><div class="h3">Lights out ${esc(fmtDay(START))}</div><p class="note" style="margin:0">Round 1 runs ${esc(S.label(1))}. Sprints and Qualifying score points. Everyone starts on zero.</p></div>`}
      <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span class="label">Driver championship</span><span class="mono muted" style="font-size:12px">${S.closed() ? 'AFTER ' + S.closed() + (S.closed() === 1 ? ' ROUND' : ' ROUNDS') : 'BEFORE ROUND 1'}</span></div>
      <p class="note" style="margin:0"><b style="color:var(--text);font-weight:500">Sprints:</b> the mock papers booked on the Pit wall before each school test. The top eight score 8, 7, 6, 5, 4, 3, 2 and 1. <b style="color:var(--text);font-weight:500">Qualifying:</b> your best ranked weekend of the round scores 10 for pole down to 1 for P10. <b style="color:var(--text);font-weight:500">Grand Prix:</b> the school tests themselves (entering your mark is coming next). Race sims and study time score no points.</p>
      <table class="dtab"><thead><tr><th>Pos</th><th>Driver</th><th class="r">Quali</th><th class="r">Sprint</th><th class="r">GP</th><th class="r">Total</th><th class="r">Gap</th></tr></thead><tbody>${rows}</tbody></table></div>${sprints}</div>`;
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
      <p class="note" style="margin:0">${esc(d ? d.quirk : id === 'you' ? 'Your driver. Sprints, Qualifying and the school tests are your races.' : 'Your past self. Your teammate.')}</p>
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
