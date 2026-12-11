/* The Pit wall (#/pitwall, also #/calendar): the next sprint, Race sim and Qualifying buttons, the season as a
   month grid and as one lap of a circuit. Every school test (exams with test: true) is a Grand Prix. Real exam papers
   show as exams. Sprints (sprints.js) are booked before each test. Ranked weekends (Qualifying), race sims (papers)
   and race sim time fill in the days you have done. The season runs from Wednesday 9 December 2026 (reset that day) to Sunday 9 May 2027,
   the day before the first exam: 23 weekly rounds. Booked Qualifying (plans/school-test-races.md) is not built yet. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const DAY = 86400000, START = new Date(2026, 11, 9), ANCHOR = new Date(2026, 11, 7), END = new Date(2027, 4, 9), ROUNDS = 22;
  const MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const DN = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  const ui = () => (A.ui.cal = A.ui.cal || { s: 'all', d: A.dayKey(Date.now()), m: null, r: null });
  const midnight = (t) => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d; };
  const today = () => midnight(Date.now());
  const roundOf = (d) => Math.floor((midnight(d) - ANCHOR) / DAY / 7) + 1;
  const inSeason = (d) => d >= START && d <= END;
  const short = (d) => DN[d.getDay()].slice(0, 3) + ' ' + d.getDate() + ' ' + MN[d.getMonth()].slice(0, 3);
  const kd = (k) => midnight(A.fromKey(k));
  const subj = (id) => A.subject(id) || { name: '', color: 'var(--muted)' };

  /* ---------- everything that happened or will happen, by day ---------- */
  const events = (sid) => {
    const by = {}, add = (k, e) => { (by[k] = by[k] || []).push(e); };
    const ok = (s) => sid === 'all' || s === sid;
    (A.state.exams || []).forEach((e) => { if (!e.date || !ok(e.subjectId)) return;
      add(e.date, { kind: e.test ? 'gp' : 'exam', s: e.subjectId, title: e.name, href: '#/countdown?id=' + e.id, ex: e }); });
    (A.state.ranked || []).forEach((r) => { if (!ok(r.subjectId)) return; const t = A.topic(r.topicId);
      add(A.dayKey(r.ts), { kind: 'quali', s: r.subjectId, title: t ? t.topic.name : 'Ranked weekend', res: r.finalPos ? 'P' + r.finalPos : 'Out', pts: r.pts, href: '#/quali' }); });
    (A.sprint ? A.sprint.all() : []).forEach((x) => { if (!ok(x.subjectId)) return;
      add(x.day, { kind: 'sprint', s: x.subjectId, title: A.sprint.title(x), res: x.status === 'done' ? 'P' + x.pos : x.status === 'dns' ? 'DNS' : '', pts: x.pts, href: x.paperId ? '#/papers/result?id=' + x.paperId : '#/pitwall', sp: x }); });
    (A.state.papers || []).forEach((p) => { if (!ok(p.subjectId) || p.sprintId) return;
      add(A.dayKey(p.ts), { kind: 'paper', s: p.subjectId, title: A.topicsLabel ? A.topicsLabel(p.subjectId, p.topicIds || [p.topicId]) : 'Paper', res: p.got + '/' + p.marks, href: '#/papers/result?id=' + p.id }); });
    const hours = {};
    (A.state.papers || []).forEach((p) => { if (!ok(p.subjectId)) return; const k = A.dayKey(p.ts); hours[k] = (hours[k] || 0) + A.paperMs(p) / 3600000; });
    return { by, hours };
  };
  const ORDER = { gp: 0, exam: 1, sprint: 2, paper: 3, quali: 4 };
  const chip = (e) => {
    const c = subj(e.s).color;
    const cls = e.kind === 'gp' ? 'gp' : e.kind === 'exam' ? 'ex' : e.kind === 'sprint' ? 'sp' : e.kind === 'paper' ? 'pa' : 'qu';
    const txt = e.kind === 'gp' ? e.title : e.kind === 'exam' ? subj(e.s).name + ' ' + e.title : e.kind === 'sprint' ? 'Sprint' + (e.res ? ' · ' + e.res : '') : e.kind === 'paper' ? 'Race sim · ' + e.res : 'Q · ' + e.res + ' ' + e.title;
    return `<span class="cal-chip ${cls}" style="--c:${c}">${esc(txt)}</span>`;
  };
  const KIND = { gp: 'Grand Prix', exam: 'Exam', sprint: 'Sprint', paper: 'Race sim', quali: 'Qualifying' };

  /* ---------- the circuit: corners [x, y, fillet], driven clockwise from the start line at x=300 ---------- */
  const C = [[860, 322, 40], [880, 232, 28], [946, 176, 38], [936, 56, 44], [770, 40, 28], [716, 118, 22], [650, 126, 22], [604, 52, 30], [430, 40, 60], [334, 132, 40], [404, 196, 30], [310, 256, 34], [214, 158, 40], [72, 170, 50], [66, 300, 40], [150, 322, 40]];
  const PTS = [], KERB = [], TURN = [];
  C.forEach((p, i) => {
    const n = C.length, a = C[(i + n - 1) % n], b = C[(i + 1) % n];
    const ua = [a[0] - p[0], a[1] - p[1]], ub = [b[0] - p[0], b[1] - p[1]], la = Math.hypot(ua[0], ua[1]), lb = Math.hypot(ub[0], ub[1]);
    const t = Math.min(p[2], la / 2.1, lb / 2.1), s = [p[0] + ua[0] / la * t, p[1] + ua[1] / la * t], e = [p[0] + ub[0] / lb * t, p[1] + ub[1] / lb * t], k = [];
    for (let j = 0; j <= 12; j++) { const u = j / 12; const q = [(1 - u) * (1 - u) * s[0] + 2 * u * (1 - u) * p[0] + u * u * e[0], (1 - u) * (1 - u) * s[1] + 2 * u * (1 - u) * p[1] + u * u * e[1]]; PTS.push(q); k.push(q); }
    KERB.push(k);
    const mid = k[6], vx = p[0] - mid[0], vy = p[1] - mid[1], l = Math.hypot(vx, vy) || 1;
    TURN.push([p[0] + vx / l * 20, p[1] + vy / l * 20]);
  });
  const poly = (ps) => 'M' + ps.map((q) => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L');
  const LOOP = [[300, 322]].concat(PTS, [[300, 322]]);
  const CUM = [0]; for (let i = 1; i < LOOP.length; i++) CUM.push(CUM[i - 1] + Math.hypot(LOOP[i][0] - LOOP[i - 1][0], LOOP[i][1] - LOOP[i - 1][1]));
  const TOT = CUM[CUM.length - 1];
  const at = (f) => { const s = A.clamp(f, 0, 1) * TOT; let i = 1; while (i < CUM.length - 1 && CUM[i] < s) i++;
    const u = (s - CUM[i - 1]) / (CUM[i] - CUM[i - 1] || 1); return [LOOP[i - 1][0] + (LOOP[i][0] - LOOP[i - 1][0]) * u, LOOP[i - 1][1] + (LOOP[i][1] - LOOP[i - 1][1]) * u]; };
  const span = (f0, f1) => { const ps = []; for (let k = 0; k <= 160; k++) ps.push(at(f0 + (f1 - f0) * k / 160)); return poly(ps); };
  const SEASON = Math.round((END - START) / DAY) + 1;
  const fracOf = (d) => (Math.round((midnight(d) - START) / DAY) + 0.5) / SEASON;
  const pos = (q) => `left:${(q[0] / 10).toFixed(2)}%;top:${(q[1] / 4).toFixed(2)}%`;
  const TRACK = poly(PTS) + 'Z', KERBS = KERB.map(poly);
  const SECTORS = [[0, 1 / 3, '#FFD23F'], [1 / 3, 2 / 3, '#3BE08A'], [2 / 3, 1, '#B04CFF']].map((s) => `<path d="${span(s[0], s[1])}" fill="none" stroke="${s[2]}" stroke-width="1.6" stroke-linecap="round" opacity="0.5"/>`).join('');
  let GRID = ''; for (let i = 0; i < 8; i++) { const x = 286 - i * 13, y = i % 2 ? 328 : 316; GRID += `<path d="M${x + 7} ${y - 3}H${x}V${y + 3}H${x + 7}" fill="none" stroke="#E7EEF0" stroke-width="1.2" opacity="0.85"/>`; }
  let GAR = ''; for (let x = 252; x <= 730; x += 22) GAR += `<rect x="${x}" y="361" width="17" height="11" rx="1.5" fill="#101C22" stroke="#2C3C44"/>`;
  const PIT = 'M168 333 C188 352 204 352 236 352 H764 C796 352 808 350 830 333';
  const STATIC = `<path d="${TRACK}" fill="none" stroke="#0A1418" stroke-width="70" stroke-linejoin="round"/>
    ${KERBS.map((k) => `<path d="${k}" fill="none" stroke="#2A251D" stroke-width="54" stroke-linecap="round" opacity="0.7"/>`).join('')}
    <path d="${PIT}" fill="none" stroke="#C9D3D6" stroke-width="10.5"/><path d="${PIT}" fill="none" stroke="#18232A" stroke-width="8.5"/>
    <path d="M240 338H760" stroke="#56666E" stroke-width="2"/>${GAR}
    ${KERBS.map((k) => `<path d="${k}" fill="none" stroke="#E7EEF0" stroke-width="26" stroke-linejoin="round"/><path d="${k}" fill="none" stroke="#D2343C" stroke-width="26" stroke-dasharray="5 5" stroke-linejoin="round"/>`).join('')}
    <path d="${TRACK}" fill="none" stroke="#D9E2E5" stroke-width="20.5" stroke-linejoin="round"/><path d="${TRACK}" fill="none" stroke="#1A252B" stroke-width="18" stroke-linejoin="round"/>${SECTORS}`;
  const STATIC_TOP = `${GRID}<path d="M296.5 313V331" stroke="#E7EEF0" stroke-width="3.5" stroke-dasharray="3 3"/><path d="M300 313V331" stroke="#E7EEF0" stroke-width="3.5" stroke-dasharray="3 3" stroke-dashoffset="3"/>
    <path d="M440 313V331M740 313V331" stroke="#3BE08A" stroke-width="1.2" opacity="0.7"/>
    <text x="590" y="303" text-anchor="middle" fill="#3BE08A" opacity="0.8" font-family="JetBrains Mono, monospace" font-size="9" letter-spacing="2">DRS ZONE</text>
    <text x="500" y="392" text-anchor="middle" fill="#56666E" font-family="JetBrains Mono, monospace" font-size="9" letter-spacing="3">PIT LANE</text>
    ${TURN.map((t, i) => `<text x="${t[0].toFixed(1)}" y="${t[1].toFixed(1)}" text-anchor="middle" dominant-baseline="middle" fill="#6E8189" font-family="JetBrains Mono, monospace" font-size="9">${i + 1}</text>`).join('')}`;
  const MONTHS = [[new Date(2027, 0, 1), 'Jan'], [new Date(2027, 1, 1), 'Feb'], [new Date(2027, 2, 1), 'Mar'], [new Date(2027, 3, 1), 'Apr'], [new Date(2027, 4, 1), 'May']].map((m) => {
    const f = fracOf(m[0]), a = at(f), b = at(f + 0.004); let nx = -(b[1] - a[1]), ny = b[0] - a[0]; const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
    const side = ((a[0] - 500) * nx + (a[1] - 185) * ny) > 0 ? -1 : 1;
    return `<span class="cal-ml label" style="${pos([a[0] + nx * 30 * side, a[1] + ny * 30 * side])}">${m[1]}</span>`; }).join('');

  const circuitHtml = (ev) => {
    const c = ui(), now = today(), cur = A.clamp(roundOf(now), 1, ROUNDS), sel = c.r || cur;
    const gps = {}, inRound = {};
    (A.state.exams || []).forEach((e) => { if (!e.date || !e.test) return; const r = roundOf(kd(e.date)); if (r >= 1 && r <= ROUNDS) (gps[r] = gps[r] || []).push(e); });
    Object.keys(ev.by).forEach((k) => { const d = kd(k), r = roundOf(d); if (r >= 1 && r <= ROUNDS) (inRound[r] = inRound[r] || []).push.apply(inRound[r], ev.by[k]); });
    let marks = '';
    for (let r = 1; r <= ROUNDS; r++) {
      const q = at((r - 0.5) / ROUNDS), gp = (gps[r] || [])[0], cls = gp ? 'gp' : r === ROUNDS ? 'fin' : r < cur ? 'done' : r === cur ? 'now' : '';
      marks += `<button class="cal-rk ${cls} ${r === sel ? 'on' : ''}" style="${pos(q)}" data-act="calRound" data-r="${r}" aria-label="Round ${r}${gp ? ', Grand Prix: ' + esc(gp.name) : ''}" aria-pressed="${r === sel}"><span>${gp || r === ROUNDS ? '' : r}</span></button>`;
    }
    const car = inSeason(now) ? `<i class="cal-car" style="${pos(at(fracOf(now)))}"></i><span class="cal-carl mono" style="${pos(at(fracOf(now)))}">You · day ${Math.round((now - START) / DAY) + 1}</span>` : '';
    const done = inSeason(now) ? `<path d="${span(0, fracOf(now))}" fill="none" stroke="#F7D6CF" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>` : now > END ? `<path d="${TRACK}" fill="none" stroke="#F7D6CF" stroke-width="4.5"/>` : '';
    const w = A.season.window(sel), list = (inRound[sel] || []).slice().sort((a, b) => ORDER[a.kind] - ORDER[b.kind]);
    const g = (gps[sel] || [])[0];
    const head = g ? esc(g.name) + '.' : sel === ROUNDS ? 'The chequered flag.' : sel < cur ? 'Round done.' : sel === cur ? 'This round.' : 'Qualifying and Practice.';
    const lines = list.slice(0, 5).map((e) => `<a class="cal-rl" href="${e.href}"><span class="mono" style="color:${e.kind === 'gp' ? 'var(--glow2)' : subj(e.s).color}">${e.kind === 'gp' ? 'GP' : e.kind === 'quali' ? 'Q' : e.kind === 'sprint' ? 'SP' : e.kind === 'paper' ? 'RS' : 'EX'}</span><span style="flex:1;min-width:0">${esc(e.title)}</span><span class="mono muted">${esc(e.res || '')}</span></a>`).join('');
    const note = sel === ROUNDS ? 'Flag on Sunday 9 May. The exams start on Monday.' : list.length ? '' : sel > cur ? 'No race yet. Add a school test in Telos to put a Grand Prix here.' : 'Nothing logged this round.';
    const st = A.season.begun() ? A.season.standings() : [], me = st.findIndex((x) => x.id === 'you');
    const show = st.slice(0, 5).concat(me >= 5 ? [st[me]] : []);
    const table = st.length ? show.map((x) => `<div class="cal-st ${x.id === 'you' ? 'me' : ''}"><span class="mono muted">${st.indexOf(x) + 1}</span><span style="flex:1">${esc(x.id === 'you' ? 'You' : x.name)}</span><span class="mono">${x.total}</span></div>`).join('') : '';
    return `<section class="panel cal-circ" aria-label="Season circuit"><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap">
        <div><span class="label">Season circuit. One lap to the exams</span><h2 class="cal-h">Lights out 9 Dec. <em>Flag 9 May.</em></h2></div>
        <div class="cal-legend"><span><i style="background:#FFD23F"></i>Sector 1, Dec to Jan</span><span><i style="background:#3BE08A"></i>Sector 2, Feb to Mar</span><span><i style="background:#B04CFF"></i>Sector 3, Apr to May</span></div></div>
      <div class="cal-circrow"><div class="cal-track"><svg viewBox="0 0 1000 400" aria-hidden="true">${STATIC}${done}${STATIC_TOP}</svg>${MONTHS}${marks}${car}</div>
        <div class="cal-side"><div class="hubbox"><div style="display:flex;justify-content:space-between"><span class="label">Round ${sel}</span><span class="mono muted" style="font-size:12px">${esc(A.season.label(sel))}</span></div>
          <span class="h3">${head}</span>${lines}${note ? `<p class="note" style="margin:0;font-size:13px">${note}</p>` : ''}</div>
          ${table ? `<div><div class="label" style="font-size:10.5px;padding-bottom:6px">Championship</div>${table}<a class="note" href="#/drivers" style="font-size:13px">Full standings</a></div>` : ''}</div></div></section>`;
  };

  /* ---------- the page ---------- */
  const nextRace = () => (A.state.exams || []).filter((e) => e.date && A.daysBetweenKeys(A.dayKey(Date.now()), e.date) >= 0)
    .sort((a, b) => (a.test === b.test ? (a.date < b.date ? -1 : 1) : a.test ? -1 : 1))[0];
  const nextHtml = () => {
    const e = nextRace();
    if (!e) return `<div class="panel sm cal-next"><span class="label">Next Grand Prix</span><span class="h3">No school test yet.</span><p class="note" style="margin:0">Add one in Telos and tick "A school test". It becomes a Grand Prix on the calendar and the circuit.</p><div><a class="btn sm" href="#/telos">Add a school test</a></div></div>`;
    const d = A.daysBetweenKeys(A.dayKey(Date.now()), e.date), s = subj(e.subjectId), rdy = (e.topicIds || []).length && A.examReadiness ? Math.round(A.examReadiness(e) * 100) : null;
    const lit = d <= 5 ? Math.max(0, 5 - d) : 0;
    const lights = [0, 1, 2, 3, 4].map((i) => `<i class="${i < lit ? 'on' : ''}"></i>`).join('');
    const dt = kd(e.date);
    return `<div class="panel sm cal-next"><div style="display:flex;justify-content:space-between;align-items:center"><span class="label" style="color:${s.color}">Next ${e.test ? 'Grand Prix' : 'exam'}</span><span class="cal-lights" role="img" aria-label="${lit} of 5 start lights on">${lights}</span></div>
      <span class="h3" style="font-size:36px">${esc(e.name)}</span><span class="mono soft" style="font-size:13px">${esc(s.name)} · ${esc(short(dt))}</span>
      <div class="cal-kpi"><div><span class="label">To go</span><b>${d === 0 ? 'Today' : d + 'd'}</b></div><div><span class="label">Ready</span><b>${rdy == null ? '--' : rdy + '%'}</b></div><div><span class="label">Round</span><b>${inSeason(dt) ? 'R' + roundOf(dt) : '--'}</b></div></div>
      ${rdy == null ? '<p class="note" style="margin:0;font-size:13px">Pick its topics to see how ready you are.</p>' : ''}<div><a class="btn sm" href="#/countdown?id=${e.id}">Open countdown</a></div></div>`;
  };

  A.routes.calendar = {
    render() {
      const c = ui(), now = today(), ev = events(c.s);
      const mk = c.m || (inSeason(now) ? A.dayKey(now).slice(0, 7) : '2026-12');
      const y = +mk.slice(0, 4), m = +mk.slice(5, 7) - 1, first = new Date(y, m, 1);
      const gridStart = new Date(y, m, 1 - ((first.getDay() + 6) % 7));
      const first2 = new Date(2026, 11, 1), last = new Date(2027, 4, 1);
      let weeks = '', agenda = '', rounds = [];
      for (let w = 0; w < 6; w++) {
        const ws = new Date(gridStart.getFullYear(), gridStart.getMonth(), gridStart.getDate() + w * 7);
        if (w > 0 && ws.getMonth() !== m) break;
        const r = roundOf(ws), rl = r >= 1 && r <= ROUNDS ? 'R' + r : '';
        if (rl) rounds.push(r);
        weeks += `<span class="cal-r mono ${r === roundOf(now) ? 'now' : ''}">${rl}</span>`;
        for (let i = 0; i < 7; i++) {
          const d = new Date(ws.getFullYear(), ws.getMonth(), ws.getDate() + i), k = A.dayKey(d), list = (ev.by[k] || []).slice().sort((a, b) => ORDER[a.kind] - ORDER[b.kind]);
          const isT = +d === +now, inM = d.getMonth() === m, h = ev.hours[k];
          const cls = ['cal-day', isT ? 'today' : '', k === c.d ? 'on' : '', inM ? '' : 'out', inSeason(d) ? '' : 'off'].join(' ');
          const flag = isT ? 'Today' : +d === +END ? 'Flag' : '';
          weeks += `<button class="${cls}" data-act="calDay" data-k="${k}" aria-pressed="${k === c.d}" aria-label="${esc(short(d))}${list.length ? ', ' + esc(list.map((e) => KIND[e.kind] + ' ' + e.title).join(', ')) : ''}">
            <span class="cal-dh"><span class="mono">${d.getDate()}</span><span class="label">${flag}</span></span>${list.slice(0, 3).map(chip).join('')}${list.length > 3 ? `<span class="mono muted" style="font-size:10px">+${list.length - 3} more</span>` : ''}${h ? `<span class="cal-h8 mono">${h >= 1 ? h.toFixed(1) + 'h' : Math.round(h * 60) + 'm'}</span>` : ''}</button>`;
          if (inM && (list.length || isT)) agenda += `<button class="cal-ag ${k === c.d ? 'on' : ''} ${isT ? 'today' : ''}" data-act="calDay" data-k="${k}"><span class="cal-agd"><span class="label">${DN[d.getDay()].slice(0, 3)}</span><span class="num" style="font-size:20px">${d.getDate()}</span></span><span class="cal-agl">${list.map(chip).join('') || '<span class="note" style="font-size:13px">Nothing yet today</span>'}</span></button>`;
        }
      }
      const sd = kd(c.d), sl = (ev.by[c.d] || []).slice().sort((a, b) => ORDER[a.kind] - ORDER[b.kind]), sh = ev.hours[c.d];
      const sel = `<div class="panel sm cal-sel"><div style="display:flex;justify-content:space-between"><span class="label">${inSeason(sd) ? 'Round ' + roundOf(sd) : 'Off season'}</span><span class="label" style="color:var(--glow2)">${+sd === +now ? 'Today' : ''}</span></div>
        <span class="h3">${esc(DN[sd.getDay()] + ' ' + sd.getDate() + ' ' + MN[sd.getMonth()])}</span>
        ${sl.map((e) => `<a class="cal-ev" href="${e.href}"><span class="label" style="font-size:10px;color:${e.kind === 'gp' ? 'var(--glow2)' : subj(e.s).color}">${KIND[e.kind]} · ${esc(subj(e.s).name)}</span><span style="display:flex;justify-content:space-between;gap:10px;align-items:baseline"><span style="font-size:17px;font-weight:500">${esc(e.title)}</span><span class="num" style="font-size:18px">${esc(e.res || '')}</span></span>${(e.kind === 'quali' || e.kind === 'sprint') && e.pts ? `<span class="mono muted" style="font-size:12px">+${e.pts} ${e.kind === 'quali' ? 'pole' : 'sprint'} points</span>` : ''}${e.kind === 'sprint' && e.sp.status === 'booked' ? `<span class="mono muted" style="font-size:12px">${e.sp.marks} marks${e.sp.full ? ', full length' : ''}. Booked</span>` : ''}</a>`).join('')}
        ${sh ? `<div class="cal-ev" style="cursor:default"><span class="label" style="font-size:10px">Race sim time</span><span style="font-size:15px">${A.focusText ? A.focusText(sh * 3600000) : sh.toFixed(1) + ' h'} on papers</span></div>` : ''}
        ${!sl.length && !sh ? `<p class="note" style="margin:0">${sd > now ? 'Nothing booked yet.' : 'Nothing logged.'} Sprints, Qualifying and race sims all show up here.</p>` : ''}</div>`;
      const subs = [['all', 'All', 'var(--text)']].concat(A.state.subjects.map((s) => [s.id, s.name, s.color]));
      const seg = `<div class="seg" role="group" aria-label="Subject">${subs.map((s) => `<button class="${c.s === s[0] ? 'on' : ''}" data-act="calSub" data-v="${s[0]}" aria-pressed="${c.s === s[0]}"><i class="cal-dot" style="background:${s[2]}"></i>${esc(s[1])}</button>`).join('')}</div>`;
      const st = A.season.begun() ? A.season.standings() : [], me = st.findIndex((x) => x.id === 'you') + 1, ahead = me > 1 ? st[me - 2] : null;
      const champ = me ? `P${me} in the championship${ahead ? (ahead.total - st[me - 1].total ? `, <span class="mono" style="color:var(--text)">${ahead.total - st[me - 1].total} pts</span> behind ${esc(ahead.name)}` : `, level on points with ${esc(ahead.name)}`) : ', leading'}` : '';
      const prevOk = new Date(y, m, 1) > first2, nextOk = new Date(y, m, 1) < last;
      const mr = rounds.length ? `Rounds ${rounds[0]} to ${rounds[rounds.length - 1]}` : 'Off season';
      const live = A.paperInProgress ? A.paperInProgress() : null;
      return `<section style="display:flex;flex-direction:column;gap:14px"><span class="label">Pit wall. Season 1, round ${A.clamp(roundOf(now), 1, ROUNDS)} of ${ROUNDS}</span>
          <h1 class="h1">Pit wall. <em>Every test a race.</em></h1>
          <div class="pw-acts"><a class="pw-act" href="#/papers"><span class="label">Race sim</span><b>Sit a paper</b><span class="note">Moves your ratings and grades. Its time is your race sim time. No points.</span></a>
            ${A.testNext && A.testNext() ? (() => { const L = A.focusExams(), n = L[0], dt = (e) => new Date(A.fromKey(e.date)).toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' }), d = A.daysBetweenKeys(A.dayKey(Date.now()), n.date), others = L.slice(1, 4).map((e) => esc(e.name.replace(/ contingency$/, '')) + ' ' + esc(dt(e))).join(', ');
              return `<a class="pw-act on" href="#/test?exam=${n.id}"><span class="label">Test area. Next exam</span><b>${esc(n.name)}, ${esc(dt(n))}</b><span class="note">${d === 0 ? 'Today' : d + (d === 1 ? ' day' : ' days') + ' to go'}. ${(n.topicIds || []).length} topics.${others ? ' Then ' + others + '.' : ''}</span></a>`; })() : ''}
            <a class="pw-act" href="#/quali"><span class="label">Qualifying</span><b>Ranked weekend</b><span class="note">Pole to P10 scores 10 to 1 points.</span></a>
            ${live ? `<a class="pw-act on" href="#/papers/${live.phase === 'mark' ? 'mark' : 'sit'}"><span class="label">${live.sprintId ? 'Sprint' : 'Race sim'} running</span><b>Carry on</b><span class="note">Started ${esc(new Date(live.start).toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' }))}.</span></a>` : ''}</div>
          <div class="cal-bar">${seg}<a class="btn sm ghost" href="#/telos">Add a school test</a><span class="soft cal-champ">${champ}</span></div></section>
        <section class="row" style="align-items:flex-start">
          <div class="panel cal-month" style="flex:999 1 620px"><div class="cal-mh"><div style="display:flex;align-items:baseline;gap:14px;flex-wrap:wrap"><span class="h3" style="font-size:34px">${MN[m]} ${y}</span><span class="label" style="font-size:11px">${mr}</span></div>
              <div style="display:flex;gap:6px"><button class="cal-nav" data-act="calMonth" data-v="-1" aria-label="Previous month" ${prevOk ? '' : 'disabled'}>‹</button><button class="cal-nav" data-act="calMonth" data-v="1" aria-label="Next month" ${nextOk ? '' : 'disabled'}>›</button></div></div>
            <div class="cal-grid"><span class="cal-r"></span>${['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].map((x) => `<span class="cal-dow label">${x}</span>`).join('')}${weeks}</div>
            <div class="cal-agenda">${agenda || '<p class="note">Nothing this month yet.</p>'}</div>
            <div class="cal-legend"><span><i class="gp"></i>Grand Prix, a school test</span><span><i class="ex"></i>Exam paper</span><span><i class="qu"></i>Qualifying</span><span><i class="sp"></i>Sprint</span><span><i class="pa"></i>Race sim</span><span class="mono muted" style="font-size:12px">1.5h = race sim time</span></div></div>
          <div class="cal-col">${A.sprint ? A.sprint.panelHtml() : ''}${sel}${nextHtml()}</div></section>
        ${circuitHtml(ev)}`;
    }
  };

  A.routes.pitwall = A.routes.calendar;

  A.acts.calDay = (el) => { ui().d = el.dataset.k; A.render(); };
  A.acts.calSub = (el) => { ui().s = el.dataset.v; A.render(); };
  A.acts.calRound = (el) => { ui().r = +el.dataset.r; A.render(); };
  A.acts.calMonth = (el) => {
    const c = ui(), mk = c.m || (inSeason(today()) ? A.dayKey(today()).slice(0, 7) : '2026-12');
    const d = new Date(+mk.slice(0, 4), +mk.slice(5, 7) - 1 + (+el.dataset.v), 1);
    c.m = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0'); A.render();
  };
})();
