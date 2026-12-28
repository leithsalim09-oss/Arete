/* Race sim as a racing simulator. Pick the paper, qualify for your place on the grid, then race from there: the race is already running when the paper opens. Sit it, mark it, see where you finish.
   The paper is a real one: app.js picks it from the bank, keeps it as you go and hands it in to be rated. Qualifying is today's quali, so it sets the grid and is rated too.
   One mark is one lap. The other 21 cars and all their times are made up by drivers.js from the app's driver ratings. */
(function () {
  if (!window.APP) return; const APP = window.APP, esc = A.esc, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], W = window.WIN, R = window.RESULTS, C = window.CIRCUIT, F = window.GRIDS;
  const view = $('#view'), stage = $('#stage'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const D = { subjects: APP.subjects() }, SUB = Object.fromEntries(D.subjects.map((s) => [s.id, s])), TOPIC = {};
  D.subjects.forEach((s) => s.topics.forEach((t) => { TOPIC[t.id] = t; }));
  const bare = (n) => String(n).replace(/^[\d.]+ /, ''), plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's'), two = (n) => String(n).padStart(2, '0'), sum = (l, f) => l.reduce((a, x) => a + f(x), 0);
  const RATE = { B: 1550, A: 1700, 'A*': 1900, S: 2050 }, passAt = (p) => Math.ceil(p.marks * A.passMark(p.rank) / 100);
  const mmss = (s) => { s = Math.max(0, Math.round(s)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return (h ? h + ':' + two(m) : m) + ':' + two(s % 60); };
  const signed = (s) => (Math.round(s) === 0 ? '0:00' : (s > 0 ? '+' : '−') + mmss(Math.abs(s))), rk = (g) => `<span class="rk" data-g="${g}">${g}</span>`;
  const ALLOW = { maths: ['formulae', 'calculator', 'rough'], econ: ['calculator', 'rough'], cs: ['rough'] }, SAY = { formulae: 'the formula booklet', calculator: 'a calculator', rough: 'rough paper' }; // only what that exam allows
  const GRID = {}; // the grid each paper's qualifying gave: the cars in order, with -1 for you
  const LOGO = `<svg viewBox="0 0 40 40" aria-hidden="true">${Array.from({ length: 12 }, (_, i) => `<path d="M18 1h4l-1 14h-2z" fill="currentColor" transform="rotate(${i * 30} 20 20)"/>`).join('')}</svg>`;
  const mast = (back) => `<header class="mast"><button class="logo" data-do="leave" aria-label="Back to Areté">${LOGO}<span>Areté</span></button><b>Race sim</b>${back ? '<button class="line" data-do="races">Back to the races</button>' : '<button class="line" data-do="list">Papers and results</button>'}</header>`;

  /* ---------- putting a paper together ---------- */
  const gather = async (o) => {
    const pl = o.ids ? o : APP.plan(o); if (!pl) return null; let qs = await APP.pack(o.sid, pl.ids, o.apart); if (!qs.length) return null;
    let n = 1; qs = qs.map((q) => { const boxes = o.sid === 'econ' ? (q.h.match(/class="aq-num"/g) || [1]).length : 1, x = { ...q, n, last: n + boxes - 1 }; n += boxes; return x; });
    const marks = sum(qs, (q) => q.m), units = [];
    qs.forEach((q, i) => { const u = units[units.length - 1]; if (q.k === 'mcq' && u && u.mcq && u.is.length < (units.length > 1 ? 6 : 5)) u.is.push(i); else units.push({ mcq: q.k === 'mcq', is: [i] }); });
    let at = 0; units.forEach((u) => { u.m = sum(u.is, (i) => qs[i].m); u.a = at / marks; at += u.m; u.b = at / marks; u.name = u.is.length > 1 ? qs[u.is[0]].n + '–' + qs[u.is[u.is.length - 1]].last : qs[u.is[0]].last > qs[u.is[0]].n ? qs[u.is[0]].n + '–' + qs[u.is[0]].last : String(qs[u.is[0]].n); });
    const key = o.key || [o.sid, pl.rank, pl.ids.join()].join(), cars = F.field(key, o.sid, RATE[pl.rank] || 1550); cars.forEach((c) => { c.drop = F.drops(key, c, units, marks); });
    if (!o.apart && !o.key) GRID[key] = APP.grid(o.sid, cars) || GRID[key];
    return { ...o, ...pl, key, cars, start: GRID[key] || null, pg: 0, qs, units, marks, u: 0, ticks: {}, picks: {}, flags: {}, ink: {}, over: {}, tall: {}, spent: qs.map(() => 0), seen: {}, t0: 0, used: 0 };
  };
  const print = (q, live) => {
    let h = q.h;
    if (P.sid === 'econ') { let n = q.n; h = h.replace(/<span class="aq-num" aria-label="Question \d+"><b>\d<\/b><b>\d<\/b><\/span>/g, () => { const s = two(n); return `<span class="aq-num" aria-label="Question ${n++}"><b>${s[0]}</b><b>${s[1]}</b></span>`; }); }
    if (q.k === 'mcq') { const d = document.createElement('div'); d.innerHTML = h; $$('.aq-opt', d).forEach((b, i) => { if (live) { b.disabled = false; b.removeAttribute('disabled'); b.removeAttribute('data-act'); b.dataset.opt = q.id; b.dataset.i = i; } const on = P.picks[q.id] === i; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); if (!live && i === q.a) b.classList.add('right'); if (!live && on && i !== q.a) b.classList.add('wrong'); }); h = d.innerHTML; }
    return `<div class="qink" data-on="${q.id}">${h}</div>`; // you can write on it (W.over)
  };
  const uName = (u) => (u.name.includes('–') ? 'Questions ' + u.name.replace('–', ' to ') : 'Question ' + u.name), each = () => P.mins * 60 / P.marks;

  const cover = (o, card) => A.examCover({ sid: o.sid, topicIds: o.topics || [...new Set(o.qs ? o.qs.map((q) => q.t) : [o.topic])], topic: o.name, mins: o.mins, marks: o.marks, ts: o.t0 || Date.now(), n: o.qs ? o.qs[o.qs.length - 1].last : 0, card });

  let P = null;
  /* ---------- the simulator: the room, and the cockpit, which moves between the whole page and the timing column ---------- */
  stage.innerHTML = `<div id="room" class="plate"><img src="img/room.webp" alt=""><div class="host"></div><img src="img/rig.webp" alt=""></div><img id="hero" src="img/finish.webp" alt=""><div id="shade"></div>`;
  const cab = document.createElement('div'); cab.id = 'cab'; const LED = 15;
  cab.innerHTML = `<div class="host"></div><img class="tub" src="img/cockpit.webp" alt=""><div class="wheel"><img src="img/wheel.webp" alt=""><div class="leds">${'<i></i>'.repeat(LED)}</div><div class="disp"><div><small>Lap</small><b data-r="lap"></b></div><div class="mid"><b data-r="speed"></b><small>km/h</small></div><div><small>Place</small><b data-r="place"></b></div><p data-r="time"></p></div></div>`; stage.prepend(cab);
  const out = Object.fromEntries($$('[data-r]', cab).map((b) => [b.dataset.r, b])), leds = $$('.leds i', cab), wheel = $('.wheel', cab), write = (k, v) => { if (out[k].textContent !== String(v)) out[k].textContent = v; };
  let drive = null, whole = false; // the live 3D drive, once it has loaded; without it the still pictures stay
  const seat = (parent, mode) => { if (cab.parentNode !== parent) parent.prepend(cab); cab.classList.toggle('whole', mode === 'full'); if (drive) drive.put(mode, $('.host', cab)); };
  const inRoom = () => { if (drive) { drive.put('room', $('#room .host')); drive.whole(whole); } }, rest = () => { if (drive) drive.put('', null); };
  const GLASS = [[[0, 0.5675], [0.1348, 0.5631], [0.1348, 0.6225], [0, 0.6294]], [[0.8652, 0.5631], [1, 0.5675], [1, 0.6294], [0.8652, 0.6225]]]; // the two mirrors in the cockpit picture, as shares of it: see art/mirrors.py

  /* ---------- the race: 21 other cars, and you. The nine nearest are drawn on the road ---------- */
  const N = [...Array(9).keys()], GAP = 4, live = { lap: 0, gap: [], slot: [] }, ord = (n) => 'P' + n; // GAP: seconds between two places on the grid
  const carOf = (k) => (k < 0 ? { name: 'You', c: '#F7D6CF' } : P.cars[k]), placeOn = (k) => P.start.indexOf(k), lost = () => each() * 3; // a dropped mark costs the time of three laps
  const done = (c, t) => Math.min(P.marks, t / (each() * c.pace) + (0.42 * Math.sin(t / 190 + c.wave) + 0.16 * Math.sin(t / 47 + c.wave * 3)) * Math.min(1, t / 120) + (placeOn(-1) - placeOn(c.k)) * GAP / each());
  const standing = () => { const t = elapsed(), l = P.cars.map((c) => ({ k: c.k, p: done(c, t) })); l.push({ k: -1, p: where() * P.marks }); return l.sort((a, b) => b.p - a.p || placeOn(a.k) - placeOn(b.k)); };
  // the finish: time on the road (three quarters of the time allowed at the least, so rushing never pays), the gap at the start, and time for every mark dropped on the questions marked so far
  const finishers = () => { const pen = (f) => sum(P.units.map((u, i) => (P.seen[i] ? f(u, i) : 0)), (x) => x) * lost(), l = P.cars.map((c) => ({ k: c.k, t: P.marks * each() * c.pace + placeOn(c.k) * GAP + pen((u, i) => c.drop[i]) })); l.push({ k: -1, t: Math.max(P.used, P.mins * 45) + placeOn(-1) * GAP + pen((u) => u.m - uGot(u)) }); return l.sort((a, b) => a.t - b.t || a.k - b.k); };
  /* the driver tower, as on the Qualify page: a row for each car, sliding when places change */
  const CARS = (l) => l.map((k) => `<div role="listitem" data-k="${k}"${k < 0 ? ' class="me"' : ''} style="--c:${carOf(k).c}"><em></em><i></i><span>${carOf(k).name}</span><b></b></div>`).join('');
  const rows = (l, say, cut, dim) => { const box = $('.cars'), put = (d, v) => { if (d.textContent !== v) d.textContent = v; }; if (!box) return; if (box.children.length < l.length) box.innerHTML = CARS([-1, ...P.cars.map((c) => c.k)]) + '<u class="cutl" hidden></u>'; $$('[data-k]', box).forEach((d) => { d.hidden = !l.some((z) => z.k === +d.dataset.k); }); l.forEach((z, i) => { const d = $(`[data-k="${z.k}"]`, box); if (d.dataset.y !== String(i)) { d.dataset.y = i; d.style.setProperty('--y', i); } put($('em', d), String(i + 1)); put($('b', d), String(say(z, i))); d.classList.toggle('dim', !!(dim && dim(z, i))); }); const u = $('.cutl', box); u.hidden = !cut; u.style.setProperty('--y', cut || 0); };
  // which cars get one of the nine places on the road: the nearest, and a car keeps its place while it is near
  const onRoad = (d, side) => { const S = drive.S, near = d.map((x, k) => k).sort((a, b) => Math.abs(d[a]) - Math.abs(d[b])).slice(0, 9), free = []; N.forEach((s) => { if (!near.includes(live.slot[s])) free.push(s); }); near.filter((k) => !live.slot.includes(k)).forEach((k) => { const s = free.pop(); live.slot[s] = k; S.others[s] = {}; drive.paint(s, P.cars[k].c); }); S.others = N.map((s) => { const k = live.slot[s]; return Object.assign(S.others[s] || {}, side(k, d[k])); }); };
  const flow = (dt) => { // called for every frame of the drive
    const v = document.body.dataset.view, D = drive, S = D.S; if (v === 'before') { const p = D.speedAt(S.me); S.speed += (p - S.speed) * Math.min(1, dt * 3); S.me += S.speed * dt; S.off = 0; const t = S.t = (S.t || 0) + dt; S.others = N.map((_, k) => Object.assign(S.others[k] || {}, { d: [17, 38, 74, 118, 190, 300, -26, -60, 460][k] + Math.sin(t / 9 + k * 1.7) * (k ? 9 : 5), side: k % 2 ? 1.5 : -1.3 })); }
    else if (v === 'sit' && P) {
      const e = each(), u = P.units[P.u], mine = where() * P.marks, slow = frac(u, P.u) >= 0.97 ? 0.6 : 1; live.pace = (live.pace || 1) + (slow - (live.pace || 1)) * Math.min(1, dt * 0.6); live.lap += dt / e * live.pace; const m = D.metres(live.lap), t = elapsed(); S.speed = D.speedAt(m) * D.LAP / e * live.pace; S.me = m; S.off = 0;
      live.real = P.cars.map((c, k) => { const w = done(c, t) - mine; live.gap[k] += (w - live.gap[k]) * Math.min(1, dt * 0.5); const d = D.metres(live.lap + live.gap[k]) - m; return ((d + D.LEN / 2) % D.LEN + D.LEN) % D.LEN - D.LEN / 2; });
      onRoad(live.real, (k, d) => ({ d: 13 * Math.asinh(d / 13), side: [-1.9, 0.3, 2.2][k % 3] })); // the road shows gaps closer than they are, in the same order; the map shows them as they are
    } else { S.speed *= 0.9; return; }
    if (v !== 'before') { const f = S.speed / 89, on = Math.round((0.25 + 0.75 * ((f * 7.6) % 1)) * LED * (f > 0.02 ? 1 : 0)); leds.forEach((z, i) => { z.className = i < on ? (i < 5 ? 'a' : i < 10 ? 'b' : 'c') : ''; }); wheel.style.transform = `rotate(${(D.steer() * 62).toFixed(2)}deg)`; write('speed', Math.round(S.speed * 3.6)); }
  };
  import('./drive.js').then((m) => { const d = m.make(); if (!d) return; drive = Object.assign(d, { metres: m.metres, LAP: m.lapTime, LEN: m.lapLength, tick: flow }); d.map(window.TRACK.wide); d.glass(GLASS); d.S.me = 1500; document.body.classList.add('live3d'); const v = document.body.dataset.view; if (v === 'before') inRoom(); else if (v === 'sit') d.put('small', $('.host', cab)); }).catch((e) => console.warn('No live drive:', e.message));
  const state = (v) => { W.closeAll(true); clearInterval(tick); document.body.dataset.view = v; document.body.classList.remove('watch', 'calmrace', 'wrote', 'handed'); sideBar(v); if (v === 'before') { seat(stage, 'full'); inRoom(); } else { if (cab.parentNode !== stage) stage.prepend(cab); cab.classList.add('whole'); rest(); } scrollTo(0, 0); };

  /* ---------- before: pick the race ---------- */
  let ready = [];
  const own = { sid: D.subjects[0].id, rank: 'next', marks: 50, topics: [D.subjects[0].topics[0].id], chap: '' };
  const ownName = () => { const l = own.topics.map((id) => bare(TOPIC[id].name)); return l.length > 2 ? l[0] + ` and ${l.length - 1} more` : l.join(' and '); };
  let pick = 0, tick = 0, race = null, turnNo = 0, building = false, builtFor = '';
  const OWN = () => ready.length, offer = () =>  (pick < OWN() ? ready[pick] : { sid: own.sid, name: ownName(), rank: own.rank, marks: own.marks, topics: own.topics.slice() });
  const before = () => {
    P = null; whole = false; ready = APP.offers(); if (pick !== 'own') pick = Math.min(+pick || 0, OWN()); else pick = OWN(); state('before'); building = false; if (drive) { live.slot = []; F && Object.values(F.TEAM).slice(0, 9).forEach((t, i) => drive.paint(i, t[1])); }
    view.innerHTML = `${mast()}<section id="title"></section><section id="wall" aria-label="Pick your paper"></section><div class="seg screen" role="group" aria-label="On the screen"><button data-screen="0" aria-pressed="${!whole}">From the seat</button><button data-screen="1" aria-pressed="${whole}">Whole track</button></div><section id="facts"></section><section id="build" hidden></section>`; choose(pick);
  };
  // the papers stand on the wraparound screen: each is a real button, bent to where its corners fall in the room picture (1440 by 900). Same screen and lens as art/simulator.py
  const onScreen = (a, h) => { const X = 5.2 * Math.sin(a), Y = 5.2 * Math.cos(a) + 4.55, Z = h - 2.02, t = Math.atan2(-0.4, 6.05), far = Y * Math.cos(t) + Z * Math.sin(t), up = Z * Math.cos(t) - Y * Math.sin(t), z = 23 / 36 * 1440; return [720 + X / far * z, 450 - up / far * z]; };
  const CW = 460, CH = 270, bend = (mid) => {
    const a = (mid - 14.6) * Math.PI / 180, b = (mid + 14.6) * Math.PI / 180, [p, q, u, v] = [[a, 3.1], [b, 3.1], [b, 1.55], [a, 1.55]].map((z) => onScreen(...z)), x1 = q[0] - u[0], y1 = q[1] - u[1], x2 = v[0] - u[0], y2 = v[1] - u[1], sx = p[0] - q[0] + u[0] - v[0], sy = p[1] - q[1] + u[1] - v[1], n = x1 * y2 - x2 * y1, g = (sx * y2 - x2 * sy) / n, h = (x1 * sy - sx * y1) / n;
    return `matrix3d(${[(q[0] - p[0] + g * q[0]) / CW, (q[1] - p[1] + g * q[1]) / CW, 0, g / CW, (v[0] - p[0] + h * v[0]) / CH, (v[1] - p[1] + h * v[1]) / CH, 0, h / CH, 0, 0, 1, 0, p[0], p[1], 0, 1].map((z) => +z.toFixed(8)).join()})`;
  }, BEND = [-46.5, -15.5, 15.5, 46.5].map(bend), fit = () => document.body.style.setProperty('--k', Math.max(innerWidth / 1440, innerHeight / 900)); addEventListener('resize', fit); fit();
  const choose = async (i) => {
    pick = i; const o = offer(), my = ++turnNo;
    const card = (k, top, name, foot, front) => `<button data-pick="${k}" aria-pressed="${k === pick}" style="transform:${BEND[k + slot]}"${front ? '' : ' class="nocover"'}>${front ? `<i>${front}</i>` : ''}<small>${top}</small><b>${esc(name)}</b><span>${foot}</span></button>`, slot = 3 - OWN(); // with no paper for a subject the others move up
    const wall = (r) => { $('#wall').innerHTML = ready.map((z, k) => card(k, SUB[z.sid].name, z.name, `${rk(z.rank)} ${z.marks} marks`, cover(z, true))).join('') + card(OWN(), r ? SUB[o.sid].name : 'Your own', r ? o.name : 'Build your own race', r ? `${rk(r.rank)} ${plural(r.marks, 'mark')}` : 'Choose the topics', r ? cover(r, true) : ''); }; wall(null);
    $('#title').innerHTML = `<h1>${esc(o.name)}</h1><p>${pick < OWN() ? esc(o.exam) : SUB[o.sid].name + ', your own race'}. You can use ${ALLOW[o.sid].map((k) => SAY[k]).join(', ').replace(/, ([^,]*)$/, ' and $1')}.</p>`;
    race = null; $('#facts').innerHTML = ''; const got = await gather(o); if (my !== turnNo || document.body.dataset.view !== 'before') return;
    if (!got) { $('#facts').innerHTML = '<p class="soft">The bank has no exam questions for that yet. Pick other topics or another grade.</p>'; return; } race = got; if (pick === OWN()) wall(race); const g = GRID[race.key], place = g ? g.indexOf(-1) + 1 : 0, stat = (t, big, small) => `<div><dt>${t}</dt><dd>${big}<small> ${small}</small></dd></div>`;
    $('#facts').innerHTML = `<dl>${stat('Race distance', race.marks, 'laps, one for each mark')}${stat('Race time', race.mins, 'min')}${stat('Target', passAt(race), 'marks to pass')}${place ? stat('You start', ord(place), 'from today’s quali') : stat('Your grid place', 'Not set', 'until you qualify')}</dl><div class="acts">${place ? '<button class="line" data-do="quali">Qualify again</button><button class="go" data-do="grid">Start the race</button>' : '<button class="go" data-do="quali">Do today’s quali</button>'}</div>`;
  };
  const build = () => {
    building = true; const s = SUB[own.sid], groups = [...new Set(s.topics.map((t) => t.group))], b = $('#build'), y = $('.tops') ? $('.tops').scrollTop : 0; if (!groups.includes(own.chap)) own.chap = (TOPIC[own.topics[0]] || {}).group || groups[0];
    const seg = (k, l) => `<div class="seg" role="group" aria-label="${k}">${l.map(([v, t]) => `<button data-own="${k}" data-v="${v}" aria-pressed="${String(own[k]) === String(v)}">${t}</button>`).join('')}</div>`;
    b.hidden = false; b.innerHTML = `<header><h2>Build your own race</h2><button class="line" data-do="shut">Close</button></header><div class="three">${seg('sid', D.subjects.map((z) => [z.id, z.name]))}${seg('rank', [['next', 'Next up'], ...['B', 'A', 'A*', 'S'].map((g) => [g, g])])}${seg('marks', [25, 50, 75, 100].map((m) => [m, m]))}</div>
      <div class="picker"><div class="chaps" role="group" aria-label="Chapters">${groups.map((g) => { const n = s.topics.filter((t) => t.group === g && own.topics.includes(t.id)).length; return `<button data-chap="${esc(g)}" aria-pressed="${g === own.chap}">${esc(g)}${n ? `<b>${n}</b>` : ''}</button>`; }).join('')}</div>
      <div class="tops" role="group" aria-label="Topics">${s.topics.filter((t) => t.group === own.chap).map((t) => `<button data-top="${t.id}" aria-pressed="${own.topics.includes(t.id)}"><i></i>${esc(bare(t.name))}</button>`).join('')}</div></div>
      <footer><p>${plural(own.marks, 'mark')}, about ${Math.ceil(own.marks * APP.pace(own.sid))} minutes</p><button class="go" data-do="use"${own.topics.length ? '' : ' disabled'}>Use this race</button></footer>`; if (y) $('.tops').scrollTop = y;
  };

  /* ---------- the start: no grid and no lights. The paper opens with every car at racing speed, and from here it is a real paper, kept as you go ---------- */
  const go = () => { P = P && P.quali ? P.race : race; if (!P) return; P.start = GRID[P.key]; if (!P.start) { DO.quali(); return; } turnNo++; sit(); };
  const begin = () => { if (P.p) return; APP.start(P); P.mark = Date.now(); };

  /* ---------- the timing column, shared by sitting and marking ---------- */
  const tower = () => `<div class="tower" role="group" aria-label="Sectors">${P.units.map((u, i) => `<button data-u="${i}" style="flex:${u.m} 1 0" aria-label="${uName(u)}, ${plural(u.m, 'mark')}"><i></i><b>${u.name}</b><span>${u.m}</span><em></em></button>`).join('')}</div>`;
  let small = null, big = null;
  W.fillMap = (b) => { const on = document.body.dataset.view === 'sit'; b.innerHTML = `<div></div>`; big = C.map(b.firstChild, on ? [] : P.units, { turns: true, live: on && P.cars.map((c) => c.c), line: on ? 7 : 12, big: true, box: '20 0 2560 1100' }); drawMaps(); };
  const drawMaps = () => { const l = [small, W.isOpen('map') || $('.win .map') ? big : null].filter((m) => m && m.host.isConnected), v = document.body.dataset.view, S = drive && drive.S; if (v === 'sit' && P) { const at = (m) => ((m / drive.LEN) % 1 + 1) % 1, t = elapsed(), me = S ? at(S.me) : (where() * P.marks) % 1, them = P.cars.map((c, k) => (S && live.real ? at(S.me + live.real[k]) : done(c, t) % 1)); l.forEach((m) => m.move(me, them)); } if (v === 'mark') l.forEach((m) => m.paint(P.units.map((u, i) => (P.seen[i] ? tone(u) : '')))); };

  /* ---------- sitting it ---------- */
  const elapsed = () => (P && P.t0 ? (Date.now() - P.t0) / 1000 : 0), spentOn = (u) => sum(u.is, (i) => P.spent[i]);
  // time goes to the page that is open, shared by marks between the multiple choice on it
  const book = () => { const now = Date.now(), u = P.units[P.u]; if (P.mark) { const d = (now - P.mark) / 1000; u.is.forEach((i) => { P.spent[i] += d * P.qs[i].m / u.m; }); } P.mark = now; };
  // how much of a sector is behind you: the share answered for multiple choice, with the one you are thinking about running on its time; for writing, its time so far, and all of it once you leave
  const frac = (u, i) => { /* i of -1 asks only whether it was answered */ if (u.mcq) { const n = u.is.length, a = u.is.filter((k) => P.picks[P.qs[k].id] != null).length; return i === P.u ? Math.max(a / n, Math.min((a + 0.95) / n, 1, spentOn(u) / (u.m * each()))) : a / n; } return i === P.u ? Math.min(0.97, spentOn(u) / (u.m * each())) : wrote(P, P.qs[u.is[0]]) ? 1 : 0; };
  const where = () => sum(P.units, (u) => frac(u, P.units.indexOf(u)) * u.m) / P.marks;
  const near = (l) => { const me = l.findIndex((z) => z.k < 0), a = l[me ? me - 1 : 1], g = Math.abs(a.p - l[me].p) * each(); return `${carOf(a.k).name} is ${mmss(g)} ${me ? 'ahead' : 'behind'}.`; };
  const clock = () => {
    if (P && P.quali) { lapClock(); return; } if (document.body.dataset.view !== 'sit') return; book(); const t = elapsed(), left = P.mins * 60 - t, el = $('#left'), l = standing(), me = l.findIndex((z) => z.k < 0), mine = l[me].p, u = P.units[P.u], time = left >= 0 ? mmss(left) : '+' + mmss(-left), s = spentOn(u);
    if (!el.classList.contains('hid')) $('strong', el).textContent = time; el.classList.toggle('late', left < 0); el.classList.toggle('long', time.length > 6); $('.twh span').textContent = left < 0 ? 'Over time' : 'Time left'; $('#mini').innerHTML = `<b>${el.classList.contains('hid') ? '' : time}</b>${ord(me + 1)}`;
    rows(l, (z) => (z.k < 0 ? 'Lap ' + Math.min(P.marks, Math.floor(mine) + 1) : z.p >= P.marks ? 'Finished' : (z.p > mine ? '−' : '+') + mmss(Math.abs(z.p - mine) * each())));
    $('#place').textContent = ord(me + 1) + ' on the road'; $('#gap').textContent = near(l); $('#now').innerHTML = P.pg ? `<span>${uName(u)}</span><b>${mmss(s)}</b><small>Target ${mmss(u.m * each())}</small>` : `<span>Front cover</span><b>${mmss(t)}</b><small>The clock is running</small>`; $('#now').classList.toggle('late', P.pg > 0 && s > u.m * each());
    write('lap', Math.min(P.marks, Math.floor(mine) + 1)); write('place', me + 1); write('time', time);
    $$('.tower button').forEach((b, i) => { const f = frac(P.units[i], i); b.classList.toggle('done', f >= 1 || (i !== P.u && f > 0)); b.setAttribute('aria-current', P.pg === i + 1); });
    drawMaps();
  };
  /* the page both Qualify and the race use: drivers on the left, the paper in the middle, the track on the right */
  let layout = 'page', B = null; try { layout = localStorage.getItem('racesim-view') || 'page'; } catch (_) { /* private window */ }
  // page: one big page to zoom and move. split: question beside writing. race: the drivers and the track either side. A lap being marked needs its mark scheme beside it
  const shown = () => (layout === 'page' && P && P.quali && P.stage === 'mark' ? (innerWidth > 1000 ? 'split' : 'race') : layout);
  const laid = () => { const v = shown(); document.body.classList.toggle('split', v !== 'race'); document.body.classList.toggle('full', v === 'page'); B.view(v); };
  const TOOL = { formulae: ['Formulas', 'sigma'], calculator: ['Calculator', 'calc'], rough: ['Rough paper', 'rough'] };
  // the side bar (v4/side.js): what that exam allows, and ChatGPT. On the result there is only ChatGPT
  const sideBar = (v) => { if (v === 'before' || v === 'results') window.SIDE.hide(); else window.SIDE.show(v === 'result' ? [] : ALLOW[P.sid].map((k) => [`data-win="${k}" aria-pressed="false"`, ...TOOL[k]])); };
  const views = () => `<div class="seg" role="group" aria-label="How the page is laid out">${[['page', 'Full page'], ['split', 'Split view'], ['race', 'With the race']].map(([v, t]) => `<button data-layout="${v}" aria-pressed="${layout === v}">${t}</button>`).join('')}</div>`;
  const track = (o) => `<header class="qtop"><button class="line" data-do="${P.quali ? 'home' : 'leave'}">Leave</button>${views()}<h1>${esc(o.title)}</h1><p id="mini" aria-hidden="true"></p>${o.steps || ''}</header>
    <aside class="tw"><div class="twh"><button id="left" aria-label="The clock. Tap to hide"><strong></strong></button><span></span></div><div class="cars" role="list" aria-label="Running order"></div></aside>
    <main class="desk"><div class="bookwrap"></div><div class="dock"><div class="tools" role="group" aria-label="Pen"><button data-ink="pen" aria-pressed="true">Pen</button><button data-ink="rub" aria-pressed="false">Rubber</button><button data-ink="undo">Undo</button><button data-do="copy">Copy page</button></div>${o.dock}</div></main>
    <aside class="lm">${o.right}</aside>`;
  /* each question has two facing pages, as in the real booklet: the question with writing lines under it, then a page of lines.
     The ink of the second page is kept under the question's id with ~2, a page you add under ~3 and on */
  const inkKeys = (q) => [q.id, ...Array.from({ length: 1 + (P.tall[q.id] || 0) }, (_, i) => `${q.id}~${i + 2}`)], wrote = (p, q) => Object.keys(p.ink).some((k) => k.split('~')[0] === q.id && p.ink[k].length);
  const lowest = (l) => Math.max(0, ...l.map((z) => Math.max(...z.map((v) => v[1]))));
  const inkOf = (p, q) => { let y = 0; return Object.keys(p.ink).filter((k) => k.split('~')[0] === q.id && p.ink[k].length).sort((a, b) => (+a.split('~')[1] || 1) - (+b.split('~')[1] || 1)).flatMap((k) => { const l = p.ink[k].map((z) => z.map((v) => [v[0], v[1] + y, v[2]])); y = lowest(l) + 60; return l; }); };
  const lines = (key, n = 6) => `<div class="pad" data-q="${key}" style="--n:${Math.max(n, Math.ceil((lowest(P.ink[key] || []) + 20) / A.sheetRow[P.sid]))}"></div>`;
  const paperOf = () => (P.paper = P.paper || A.realPaper(P.sid, P.topics || [...new Set(P.qs.map((q) => q.t))]));
  const sheet = (n, html, last) => A.sheet({ sid: P.sid, paper: paperOf(), n, last, html }), noTotal = (h) => h.replace(/<div class="ed-total">[\s\S]*?<\/div>/, '');
  const totals = (q, last) => (P.sid === 'maths' ? `<div class="xtot">(Total for Question ${q.n} is ${plural(q.m, 'mark')})</div>${last ? `<div class="xtot">TOTAL FOR PAPER IS ${plural(P.marks, 'MARK').toUpperCase()}</div>` : ''}` : last ? `<div class="xend">END OF ${P.sid === 'cs' ? 'PAPER' : 'QUESTIONS'}</div>` : '');
  // what opens a section: "Answer all questions", and in Economics how to fill in the circles
  const opens = (i) => {
    if (P.quali) return ''; if (P.sid === 'cs') return i ? '' : '<p class="eq-all">Answer <b>all</b> questions.</p>'; if (P.sid !== 'econ') return '';
    const u = P.units, a = u.findIndex((z) => z.mcq), b = u.findIndex((z) => !z.mcq), sec = (l) => `<div class="xsec"><b>Section ${l}</b><p>Answer <b>all</b> questions in this section.</p></div>`;
    return (i === a && b >= 0 ? sec('A') : i === b && a >= 0 ? sec('B') : '') + (i === a ? A.sheetChoice() || '' : '');
  };
  const onLeft = (i) => (opens(i).includes('xhow') ? 2 : 3); // the first page of multiple choice also shows how to answer, so it holds two
  const leaves = (i, live) => { // the two pages of one question, or of up to six multiple choice
    const u = P.units[i], n = P.quali ? 2 : 2 * i + 2, last = P.quali || i === P.units.length - 1, end = last && !P.quali, q = P.qs[u.is[0]], left = onLeft(i);
    if (u.mcq) { const side = (z) => z.map((k) => print(P.qs[k], live)).join(''), more = u.is.length > left, stop = end ? totals(q, true) : ''; return { l: sheet(n, opens(i) + side(u.is.slice(0, left)) + (more ? '' : stop), last), r: sheet(n + 1, more ? side(u.is.slice(left)) + stop : A.sheetBlank, last) }; }
    const head = P.sid === 'maths' ? `<div class="xhead">Question ${q.n} continued</div>` : '', extra = inkKeys(q).slice(1);
    return { l: sheet(n, opens(i) + noTotal(print(q, live)) + lines(q.id), last), r: extra.map((k, z) => sheet(z ? 0 : n + 1, head + lines(k, 20) + (z === extra.length - 1 ? totals(q, end) : ''), last)).join('') + '<button class="more" data-do="more">Add another page</button>' };
  };
  // the same pages once they are being marked: only those with something on them
  const marked = (i) => {
    const u = P.units[i], n = P.quali ? 2 : 2 * i + 2, q = P.qs[u.is[0]]; if (u.mcq) { const z = leaves(i); return z.l + (u.is.length > onLeft(i) ? z.r : ''); }
    const ink = inkKeys(q).filter((k) => (P.ink[k] || []).length), more = ink.filter((k) => k !== q.id);
    const wk = ink.length ? (more.length === ink.length ? '<div class="pad"></div>' : lines(q.id)) : '<div class="pad"><p class="blank">Nothing is written here. If you worked on paper, mark that.</p></div>';
    return sheet(n, `${opens(i)}${noTotal(print(q))}<div class="ans">${wk}<div class="reds" aria-hidden="true">${reds(q)}</div></div>${more.length ? '' : totals(q)}`, true) + more.map((k, z) => sheet(z ? 0 : n + 1, lines(k, 20) + (z === more.length - 1 ? totals(q) : ''), true)).join('');
  };
  const page = (n) => { // page 0 is the front cover, then two pages for each written question or set of multiple choice
    if (!P.quali && !n) return { cover: cover(P) }; const i = P.quali ? P.seg : n - 1, q = P.qs[P.units[i].is[0]]; if (!P.quali || P.stage !== 'mark') return leaves(i, true);
    return { l: marked(i), r: isEssay(q) ? `<section class="ms3"><h2>Marked by Claude</h2><p>A mark you drop adds ${F.DROP.quali} seconds.</p><div data-essay="${q.id}">${essayHtml(q)}</div></section>` : `<section class="ms3"><h2>Mark your lap</h2><p>Tick each mark you earned. A mark you drop adds ${F.DROP.quali} seconds.</p><div class="rows">${rowsHtml(q)}</div><p class="acts"><button class="line" data-do="copy">Copy page</button></p></section>` };
  };
  const ready2 = (el, n, on) => { [...el.querySelectorAll('.pad[data-q]')].forEach((h) => W.pad(h, P.ink, h.dataset.q, !on || P.stage === 'mark')); [...el.querySelectorAll('.qink')].forEach((h) => W.over(h, P.over, h.dataset.on, !on || P.stage === 'mark')); };
  const bookIn = (count, at) => { B = window.BOOKLET($('.bookwrap'), { count, page, ready: ready2, turned: (n) => turned(n), end: () => finish() }); laid(); if (at) B.go(at, true); };
  const sit = (pg = 0) => {
    state('sit'); W.tool.last = []; W.tool.rub = false; document.body.classList.remove('rubbing'); begin(); P.mark = Date.now(); live.slot = [];
    view.innerHTML = track({ title: P.name, dock: `<div class="pager"><button data-do="prev" aria-label="Page back"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><b id="pg"></b><button data-do="next">Turn over</button></div><button class="plain" data-do="flag" aria-pressed="false">Come back to this</button><span class="gapfill"></span><button class="go" data-do="finish">Finish</button>`,
      right: `<div class="racing"><button class="onboard" data-do="watch" aria-label="Watch the race full screen"></button><button class="mini" data-win="map" aria-label="Open the track map"></button></div><p id="now"></p>${tower()}<div class="say"><h2 id="place"></h2><p id="gap"></p><button class="plain" data-do="calmrace">Hide the race</button></div>` }) + '<button class="go paperup" data-do="watch">Back to the paper</button>';
    small = C.map($('.mini'), [], { line: 20, live: P.cars.map((c) => c.c), box: '40 60 2520 1000' }); live.real = null; live.lap = 0; live.gap = P.cars.map((c, k) => (placeOn(-1) - placeOn(k)) * GAP / each()); seat($('.onboard'), 'small');
    P.pg = pg; P.u = Math.max(0, pg - 1); bookIn(P.units.length + 1, pg); turned(pg); let n = 0; tick = setInterval(() => { clock(); if (++n % 20 === 0) APP.keep(P); }, 250); $$('.tower button').forEach((b, i) => b.classList.toggle('flagged', !!P.flags[i]));
  };
  const turned = (n) => { if (P.quali) return; book(); P.pg = n; P.u = Math.max(0, n - 1); W.closeAll(); $('#pg').textContent = n ? `Pages ${2 * n}–${2 * n + 1} of ${2 * P.units.length + 1}` : 'Front cover'; $('[data-do=prev]').disabled = !n; const nx = $('[data-do=next]'); nx.textContent = n ? 'Turn over' : 'Open the paper'; nx.disabled = n === P.units.length; const f = $('[data-do=flag]'); f.hidden = !n; $('[data-do=copy]').disabled = !n; f.setAttribute('aria-pressed', !!P.flags[P.u]); f.textContent = P.flags[P.u] ? 'Marked to come back to' : 'Come back to this'; clock(); APP.keep(P); };

  /* ---------- qualifying: three sessions, one real question each. Where you end up is where you start the race ---------- */
  const quali = async () => {
    const o = offer(), my = ++turnNo, r = race || await gather(o); if (!r || !APP.clear()) return; const t = APP.quali(o.sid, r.ids); if (!t) { DO.skipquali(r); return; } const p = await gather({ sid: o.sid, name: t.name, rank: r.rank, topics: [t.topic], ids: t.ids, mins: 30, apart: true }); if (my !== turnNo) return;
    P = Object.assign(p, { quali: true, race: r, cars: r.cars, seg: 0, stage: 'lap', laps3: [], left: [-1, ...r.cars.map((c) => c.k)], gone: [] }); state('quali'); small = null; startLap();
  };
  const rivalLaps = (n) => { const q = P.qs[n], par = q.m * APP.pace(P.sid) * 60; return Object.fromEntries(P.cars.map((c) => [c.k, F.lap(P.race.key, c, q, n, par)])); };
  const startLap = () => {
    const n = P.seg, names = ['Q1', 'Q2', 'Q3']; P.stage = 'lap'; P.u = n; P.t0 = Date.now(); P.used = 0; P.laps = rivalLaps(n); const cars = P.left.filter((k) => k >= 0).sort((a, b) => P.laps[a] - P.laps[b]); P.cut = P.laps[cars[(F.CUT[n] || 1) - 1]]; W.closeAll(true); W.tool.last = []; document.body.classList.remove('wrote'); live.cars = '';
    view.innerHTML = track({ title: P.name, steps: `<div class="steps">${names.map((z, i) => `<div class="${i === n ? 'cur' : i < n ? 'safe' : ''}">${z}<b>${i === n ? 'Now' : i < n ? P.was[i] : ''}</b></div>`).join('')}</div>`, dock: '<span class="gapfill"></span><button class="go" data-do="finish">Finish the lap</button>',
      right: `<div class="mini"></div><div class="sect"><div class="now">Your lap<b id="lapt"></b></div><div>${n < 2 ? 'The cut' : 'Pole'}<b>${mmss(P.cut)}</b></div><div>Lost mark<b>+${mmss(F.DROP.quali)}</b></div></div><div class="say"><h2 id="place"></h2><p id="gap"></p><div id="after"></div></div>` });
    small = C.map($('.mini'), [], { line: 16, live: P.cars.map((c) => c.c), box: '40 60 2520 1000' }); P.was = P.was || []; bookIn(1); clearInterval(tick); tick = setInterval(clock, 250); clock();
  };
  // your time so far, with what the dropped marks cost once the lap is being marked. A blank answer also costs the time it was worth
  const lapTime = () => { const q = P.qs[P.seg], t = P.stage === 'lap' ? elapsed() : P.used, g = got(q); return P.stage === 'lap' || ai(q).at === 'run' ? t : t + (q.m - g) * F.DROP.quali + (g ? 0 : q.m * APP.pace(P.sid) * 60); };
  const lapOrder = () => { const t = lapTime(); return P.left.map((k) => ({ k, t: k < 0 ? t : P.laps[k] })).sort((a, b) => a.t - b.t || a.k - b.k); };
  const lapClock = () => {
    const n = P.seg, q = P.qs[n], t = lapTime(), l = lapOrder(), on = P.stage === 'lap', me = l.findIndex((z) => z.k < 0), cut = F.CUT[n], el = $('#left'), over = (z) => !on || z.k < 0 || z.t <= t, safe = !cut || me < cut, wait = !on && ai(q).at === 'run', name = ['Q1', 'Q2', 'Q3'][n];
    if (!el.classList.contains('hid')) $('strong', el).textContent = mmss(t); $('.twh span').textContent = on ? 'Lap running' : 'With lost marks'; $('#mini').innerHTML = `<b>${mmss(t)}</b>${ord(me + 1)}`; $('#lapt').textContent = mmss(t);
    rows(l, (z) => (over(z) ? mmss(z.t) : 'On a lap'), cut, (z, i) => z.k >= 0 && (!over(z) || (!on && cut && i >= cut))); $('#place').textContent = wait ? 'Waiting for your mark' : ord(me + 1) + (on ? ' with full marks' : !cut ? ' on the grid' : safe ? `, through to Q${n + 2}` : `, out in ${name}`);
    $('#gap').textContent = wait ? 'The clock has stopped.' : on ? (cut ? `The fastest ${cut} go through. The rest start the race where they finish.` : 'The fastest car starts the race first.') : `${got(q)} out of ${q.m} marks. ${!cut ? 'That is where you start the race.' : safe ? `${mmss(P.cut - t)} inside the cut.` : `You start the race ${ord(me + 1)}.`}`;
    $('#after').innerHTML = on || wait ? '' : `<button class="go" data-do="settle">${cut && safe ? `Start Q${n + 2}` : `Race from ${ord(me + 1)}`}</button>`;
    if (small) small.move((t / P.cut) % 1, P.cars.map((c) => (P.left.includes(c.k) && (on ? t < P.laps[c.k] : false) ? t / P.laps[c.k] % 1 : -1)));
  };
  const endLap = () => { if (P.stage !== 'lap') return; P.used = elapsed(); P.stage = 'mark'; clearInterval(tick); W.closeAll(true); document.body.classList.add('wrote'); const q = P.qs[P.seg]; if (isEssay(q)) waitFor(q); laid(); if (shown() === 'race') { const z = $('.bk .scr'), m = $('.ms3', z); z.scrollTop = Math.max(0, m.offsetTop - z.clientHeight * 0.42); } lapClock(); };
  // the cars below the cut keep the places they have; if you are one of them, the others run the rest without you
  const settle = () => {
    const l = lapOrder().map((z) => z.k), n = P.seg, cut = F.CUT[n]; P.was = [...(P.was || []).slice(0, n), ord(l.indexOf(-1) + 1)]; P.laps3.push({ id: P.qs[n].id, got: got(P.qs[n]) }); if (!cut) { gridSet(l.concat(P.gone)); return; }
    P.gone = l.slice(cut).concat(P.gone); P.left = l.slice(0, cut); if (P.left.includes(-1)) { P.seg++; startLap(); return; }
    for (let i = n + 1; i < 3; i++) { const t = rivalLaps(i), z = P.left.slice().sort((a, b) => t[a] - t[b]); if (F.CUT[i]) P.gone = z.slice(F.CUT[i]).concat(P.gone); P.left = F.CUT[i] ? z.slice(0, F.CUT[i]) : z; } gridSet(P.left.concat(P.gone));
  };
  const gridSet = (l) => { if (P.quali) APP.keepQuali(P, P.laps3, l); GRID[P.race.key] = l; go(); };
  const finish = () => { if (P.quali) { endLap(); return; } book(); P.used = elapsed(); P.qs.forEach((q) => { if (q.k === 'mcq') P.ticks[q.id] = P.picks[q.id] === q.a ? { 0: true } : {}; else if (isEssay(q)) waitFor(q); }); APP.finish(P); mark(0); };

  /* ---------- marking it: each question's marks come in as a sector ---------- */
  const worth = (r, t) => (!t ? 0 : t === true ? r.m : Math.min(r.m, t));
  const got = (q) => { const t = P.ticks[q.id] || {}; if (!q.g) return Math.min(q.m, q.s.reduce((a, r, i) => a + worth(r, t[i]), 0)); let i = 0; return Math.min(q.m, q.g.reduce((a, g) => { let s = 0; for (let k = 0; k < g.n; k++) s += worth(q.s[i], t[i++]); return a + Math.min(g.w, s); }, 0)); };
  const uGot = (u) => sum(u.is, (i) => got(P.qs[i])), total = () => sum(P.qs, got), tone = (u) => { const g = uGot(u); return g >= u.m ? 'p' : g / u.m >= 0.6 ? 'g' : 'y'; }, TONE = { p: 'Full marks', g: 'Most of the marks', y: 'Marks dropped' };
  const isLvl = (r) => /^\d+$/.test(r.c) && r.m > 1, code = (r) => esc(r.c.replace(/^ALT\s+/i, ''));
  const rowsHtml = (q) => { let gi = 0, left = q.g ? q.g[0].n : 0; const t = P.ticks[q.id] || {};
    return q.s.map((r, i) => { let lab = ''; if (q.g) { while (left === 0 && gi < q.g.length - 1) left = q.g[++gi].n; if (left === q.g[gi].n && q.g.length > 1) lab = `<h3>${P.sid === 'econ' ? 'Question ' + (q.n + gi) : 'Part ' + esc(r.l || q.g[gi].l)}</h3>`; left--; }
      if (!r.m) return `${lab}<p class="note">${r.h}</p>`;
      if (isLvl(r)) return `${lab}<div class="lvl"><span>${r.h}</span><div class="step"><button data-step="-1" data-q="${q.id}" data-i="${i}" aria-label="One less">−</button><output>${+t[i] || 0}</output><button data-step="1" data-q="${q.id}" data-i="${i}" aria-label="One more">+</button><small>out of ${r.m}</small></div>${r.m > 5 ? `<input type="range" min="0" max="${r.m}" value="${+t[i] || 0}" data-range="${q.id}" data-i="${i}" aria-label="Your mark out of ${r.m}">` : ''}</div>`;
      return `${lab}<button class="pt" data-tick="${q.id}" data-i="${i}" aria-pressed="${!!t[i]}"><i></i><span>${P.sid === 'maths' ? `<b>${code(r)}</b> ` : ''}${r.h}</span></button>`; }).join(''); };
  const reds = (q) => { const t = P.ticks[q.id] || {}; if (isEssay(q)) return partsOf(q).map((p) => (partGot(q, p) ? `<span class="lv">${partGot(q, p)}</span>` : '')).join(''); return q.s.map((r, i) => { const w = worth(r, t[i]); return !w ? '' : isLvl(r) ? `<span class="lv">${w}</span>` : `<span>✓${P.sid === 'maths' ? ' ' + code(r) : ''}</span>`; }).join(''); };
  const mark = (i) => {
    const fresh = document.body.dataset.view !== 'mark'; if (fresh) { state('mark'); small = null; } P.u = i; document.body.classList.toggle('handed', !!P.done); const u = P.units[i], last = i === P.units.length - 1; if (u.mcq) P.seen[i] = true;
    if (fresh) { view.innerHTML = `<header class="tally"><p id="gap" role="status"></p>${tower()}</header><aside class="tw"><div class="twh"><div id="left"><strong></strong></div><span></span></div><div class="cars" role="list" aria-label="Finishing order"></div></aside><main class="desk"><div class="bookwrap"></div><div class="dock"><p class="legend"><span data-c="p">Full marks</span><span data-c="g">Most of them</span><span data-c="y">Marks dropped</span></p><span class="gapfill"></span><button class="line" data-do="mprev">Back</button><button class="go" data-do="mnext"></button></div></main>`; }
    const why = (q) => q.s[0].h.replace(/^\s*Answer:?\s*[A-D]\b\.?\s*/i, '').replace(/^[a-z]/, (z) => z.toUpperCase());
    $('.bookwrap').innerHTML = u.mcq ? `<div class="marking"><div class="pg qp"><div class="scr">${marked(i)}</div></div><section class="ms"><header><div><h2>${uName(u)}</h2><p class="soft">Multiple choice, marked for you</p></div><b class="qgot"></b></header><div class="mcl">${u.is.map((k) => { const q = P.qs[k], p = P.picks[q.id], ok = got(q); return `<div class="${ok ? 'y' : 'n'}"><b>${q.n}</b><p class="abcd">${[0, 1, 2, 3].map((z) => `<i class="${z === q.a ? 'right' : z === p ? 'wrong' : ''}">${'ABCD'[z]}</i>`).join('')}</p><em>${ok ? 'Right' : p == null ? `No answer. It is ${'ABCD'[q.a]}` : `You put ${'ABCD'[p]}. It is ${'ABCD'[q.a]}`}</em><p class="why">${why(q)}</p></div>`; }).join('')}</div></section></div>`
      : ((q) => `<div class="marking"><div class="pg qp"><div class="scr">${marked(i)}</div></div><section class="ms"><header><div><h2>${uName(u)}</h2><p class="soft">${isEssay(q) ? 'Marked by Claude' : P.done ? 'Handed in, so the marks are final' : 'Tick each mark you earned'}</p></div><b class="qgot"></b></header>${isEssay(q) ? `<div class="rows" data-essay="${q.id}">${essayHtml(q)}</div>` : `<div class="rows">${rowsHtml(q)}</div><p class="acts"><button class="line" data-do="all">Full marks</button><button class="line" data-do="none">No marks</button><button class="line" data-do="copy">Copy page</button></p>`}</section></div>`)(P.qs[u.is[0]]);
    $$('.marking .pad[data-q]').forEach((h) => { W.pad(h, P.ink, h.dataset.q, true); }); $$('.marking .qink').forEach((h) => W.over(h, P.over, h.dataset.on, true));
    $('[data-do=mprev]').disabled = !i; $('[data-do=mnext]').textContent = last ? 'See the result' : 'Next question'; APP.keep(P); $$('.tower button').forEach((b, k) => b.setAttribute('aria-current', k === i)); score();
  };
  const score = () => {
    const t = sum(P.units.filter((z, i) => P.seen[i]), uGot), need = passAt(P) - t, u = P.units[P.u], g = uGot(u); const l = finishers(), me = l.findIndex((z) => z.k < 0); $('#left strong').innerHTML = `${t}<small>/${P.marks}</small>`; $('.twh span').textContent = 'Your marks';
    rows(l, (z) => (z.k < 0 ? ord(me + 1) : (z.t < l[me].t ? '−' : '+') + mmss(Math.abs(z.t - l[me].t)))); $('#gap').innerHTML = `<b>${ord(me + 1)}</b>${need > 0 ? `${need} more to pass at grade ${P.rank}` : `Passed at grade ${P.rank}`}`;
    $('.qgot').innerHTML = `<span data-c="${P.seen[P.u] ? tone(u) : ''}">${ai(P.qs[u.is[0]]).at === 'run' ? '' : g}</span><small>/ ${u.m}</small>`; if (P.u === P.units.length - 1) { const b = $('[data-do=mnext]'); b.disabled = busy(); b.textContent = busy() ? 'Put the essay marks in first' : 'See the result'; } else $('[data-do=mnext]').disabled = false;
    $$('.tower button').forEach((b, i) => { const z = P.units[i]; b.dataset.c = P.seen[i] ? tone(z) : ''; b.style.setProperty('--f', (P.seen[i] ? 100 : 0) + '%'); $('em', b).textContent = P.seen[i] ? uGot(z) + ' / ' + z.m : ''; b.title = P.seen[i] ? TONE[tone(z)] : 'Not marked yet'; }); drawMaps();
  };
  /* written Economics has no mark scheme to tick: Claude marks it. You copy the question and mark scheme (essay.js) and your page into Claude, and put in the mark it gives for each part.
     P.ai: run while a mark is missing, blank when nothing was written, done. set: the parts that have their mark */
  const isEssay = (q) => P.sid === 'econ' && q.k !== 'mcq', ai = (q) => (P.ai = P.ai || {})[q.id] || {}, busy = () => P.qs.some((q) => ai(q).at === 'run');
  const partsOf = (q) => { let i = 0; return (q.g || [{ n: q.s.length, w: q.m }]).map((g) => { const from = i; i += g.n; return { from, to: i, w: g.w }; }); };
  const partGot = (q, p) => { const t = P.ticks[q.id] || {}; let n = 0; for (let i = p.from; i < p.to; i++) n += worth(q.s[i], t[i]); return Math.min(p.w, n); };
  const waitFor = (q) => { const blank = !inkOf(P, q).length; P.ai = P.ai || {}; P.ai[q.id] = { at: blank ? 'blank' : 'run', set: {} }; if (blank) P.seen[P.units.findIndex((x) => P.qs[x.is[0]] === q)] = true; };
  // a part's mark goes down the rows of its scheme until it is used up, so it is kept and rated like any other mark
  const setPart = (q, k, n) => {
    const l = partsOf(q), p = l[k], t = (P.ticks[q.id] = P.ticks[q.id] || {}), z = ai(q); n = Math.max(0, Math.min(p.w, n)); for (let i = p.from; i < p.to; i++) { const m = Math.min(q.s[i].m, n); t[i] = m && m === q.s[i].m && !isLvl(q.s[i]) ? true : m; n -= m; }
    z.set = { ...z.set, [k]: true }; if (z.at === 'blank' || l.every((x, i) => z.set[i])) z.at = 'done'; const box = $(`[data-essay="${q.id}"] [data-row="${k}"]`); $('output', box).textContent = partGot(q, p); const bar = $('input', box); if (bar) bar.value = partGot(q, p); remark();
  };
  const essayHtml = (q) => {
    const z = ai(q), l = partsOf(q), many = l.length > 1; if (P.done) return `<div class="ai"><p>Handed in, so the marks are final.</p>${l.map((p, k) => `<div class="step">${many ? `<b>${two(q.n + k)}</b>` : ''}<output>${partGot(q, p)}</output><small>out of ${p.w}</small></div>`).join('')}</div>`;
    return `<div class="ai"><p>${z.at === 'blank' ? 'You left this one blank. If you wrote it on paper, copy the question into Claude with photos of your answer.' : 'Copy the question, then your page, and paste both into Claude. Then put in the mark it gives you.'}</p><p class="acts"><button class="line" data-do="share" data-q="${q.id}">Copy the question</button>${z.at === 'blank' ? '' : `<button class="line" data-do="copy" data-q="${q.id}">Copy page</button>`}</p>
      <h3>${many ? 'The marks Claude gave' : 'The mark Claude gave'}</h3>${l.map((p, k) => `<div data-row="${k}"><div class="step">${many ? `<b>${two(q.n + k)}</b>` : ''}<button data-part="${k}" data-by="-1" data-q="${q.id}" aria-label="One less">−</button><output>${(z.set || {})[k] || z.at !== 'run' ? partGot(q, p) : '–'}</output><button data-part="${k}" data-by="1" data-q="${q.id}" aria-label="One more">+</button><small>out of ${p.w}</small></div>${p.w > 5 ? `<input type="range" min="0" max="${p.w}" value="${partGot(q, p)}" data-prange="${k}" data-q="${q.id}" aria-label="The mark out of ${p.w}">` : ''}</div>`).join('')}</div>`;
  };
  const remark = () => { if (P.quali) { $('.reds').innerHTML = reds(P.qs[P.seg]); lapClock(); return; } const q = P.qs[P.units[P.u].is[0]]; P.seen[P.u] = true; $('.reds').innerHTML = reds(q); score(); APP.keep(P); };

  /* ---------- the result ---------- */
  const result = () => {
    if (P.done) { showResult(); return; }
    const left = P.units.filter((u, i) => !P.seen[i]).length; if (left && !confirm(`${left === 1 ? 'One question isn’t' : left + ' questions aren’t'} marked yet and will count as no marks. Hand it in anyway?`)) return;
    P.units.forEach((u, i) => { P.seen[i] = true; }); P.done = APP.submit(P, (q) => inkOf(P, q)); APP.raced(P.done, { pos: finishers().findIndex((z) => z.k < 0) + 1, from: placeOn(-1) + 1 }); showResult();
  };
  const showResult = () => {
    state('result'); const t = total(), ok = t >= passAt(P), e = each(); let used = 0, due = 0;
    const real = P.units.map((u) => { const s = spentOn(u), a = u.m * e, g = uGot(u), blank = !frac(u, -1) && !uGot(u); used += s; due += blank ? s : a; return { u, blank, s, a, g, lost: u.m - g, c: tone(u) }; }); // a blank page gains no time
    const end = due - used, worst = real.slice().sort((a, b) => b.lost - a.lost || (b.s - b.a) - (a.s - a.a))[0];
    // one thing next: the skill in the question that cost most
    const wq = worst.u.is.map((i) => P.qs[i]).sort((a, b) => (b.m - got(b)) - (a.m - got(a)))[0], skill = wq.sub && !/^mixed/i.test(wq.sub) ? wq.sub : bare(TOPIC[wq.t].name), wl = wq.m - got(wq), table = finishers(), pos = table.findIndex((z) => z.k < 0), from = placeOn(-1), pts = F.POINTS[pos] || 0, over = t - passAt(P);
    const stat = (big, small, c = '') => `<div class="${c}"><dd>${big}</dd><dt>${small}</dt></div>`;
    view.innerHTML = `${mast()}<section class="finish"><p class="verdict">${ok ? `Passed at grade ${rk(P.rank)}` : `${plural(-over, 'mark')} short of grade ${rk(P.rank)}`}</p><h1 class="big">${t}<small>/ ${P.marks}</small></h1><p class="what">${esc(P.name)}</p>
      <dl>${stat(`<span class="place">${ord(pos + 1)}</span>`, `Finished, from ${ord(from + 1)}`)}${stat(`<span class="pts">${pts}</span>`, pts === 1 ? 'Point' : 'Points')}${stat(Math.abs(end) < 30 ? 'On time' : mmss(Math.abs(end)), Math.abs(end) < 30 ? 'at the finish' : end > 0 ? 'to spare' : 'over time', end > -30 ? '' : 'late')}</dl><p class="podium">${table.slice(0, 3).map((z, i) => `<span class="${z.k < 0 ? 'me' : ''}" style="--c:${carOf(z.k).c}"><b>${i + 1}</b>${carOf(z.k).name}</span>`).join('')}<button class="plain" data-do="board">Full race result</button></p></section>
      <section class="nextup"><h2>Practise this next</h2><p class="skill">${esc(skill)}</p><p class="soft">${wl ? `It cost you ${plural(wl, 'mark')} in question ${wq.n}.` : 'You dropped nothing here, but it took the longest.'}</p><p class="acts"><button class="go" data-do="again" data-t="${wq.t}">Set up a 25-mark race</button><button class="line" data-do="home">Back to the races</button></p></section>
      <section class="lapline"><header><h2>Your lap</h2><p class="soft">Tap a question to see its marking.</p>${P.done ? '<button class="line" data-do="grades">Your rating and grade</button>' : ''}<button class="line" data-do="times">See your times</button></header>${tower()}<p class="fine">The other drivers' times and marks are made up.</p></section>
      <section class="times" hidden aria-label="Your times"><header><h2>Your times</h2><p class="key2"><span>Time you used</span><span>Time allowed</span></p><button class="line" data-do="times">Close</button></header><div class="rows2"></div></section>
      <section class="times board" hidden aria-label="Full race result"><header><h2>Race result</h2><p class="soft">Time on the road, plus three laps for every mark dropped</p><button class="line" data-do="board">Close</button></header><div class="rows3">${table.map((z, i) => { const up = placeOn(z.k) - i, d = z.k < 0 ? P.marks - t : sum(P.cars[z.k].drop, (x) => x); return `<div${z.k < 0 ? ' class="me"' : ''} style="--c:${carOf(z.k).c}"><b>${i + 1}</b><i></i><span>${carOf(z.k).name}</span><small>${up ? (up > 0 ? 'Up ' : 'Down ') + Math.abs(up) : 'Same place'}</small><em>${P.marks - d} / ${P.marks}</em><em>${i ? '+' + mmss(z.t - table[0].t) : mmss(z.t)}</em><strong>${F.POINTS[i] || ''}</strong></div>`; }).join('')}</div></section>`;
    $$('.tower button').forEach((b, i) => { const p = real[i]; b.dataset.c = p.c; b.style.setProperty('--i', i / real.length); $('em', b).textContent = p.g + ' / ' + p.u.m; b.title = TONE[p.c]; }); const mx = Math.max(...real.map((p) => Math.max(p.s, p.a))) * 1.04;
    $('.rows2').innerHTML = real.map((p) => { const d = p.s - p.a; return `<div><b>${uName(p.u)}</b><span class="bar"><i style="width:${Math.min(p.s, p.a) / mx * 100}%"></i>${d > 0 ? `<i class="ov" style="left:${p.a / mx * 100}%;width:${d / mx * 100}%"></i>` : ''}<u style="left:${p.a / mx * 100}%"></u></span><span class="tm">${mmss(p.s)}</span><span class="df${d >= 5 ? ' late' : ''}">${p.blank ? 'Left blank' : Math.abs(d) < 5 ? 'On time' : mmss(Math.abs(d)) + (d > 0 ? ' over' : ' to spare')}</span><span class="mk" data-c="${p.c}">${p.g} / ${p.u.m}</span></div>`; }).join('');
  };

  /* ---------- buttons ---------- */
  const DO = {
    home: () => { turnNo++; before(); }, leave: () => APP.go(P && P.p && !P.done ? '#/papers/results' : '#/'), list: () => APP.go('#/papers/results'), grades: () => APP.go('#/papers/results?id=' + encodeURIComponent(P.done.id)),
    races: () => APP.go('#/papers'), plain: () => APP.go('#/papers/list'), carry: () => APP.go(A.v4.paperHash(APP.running())), dnf: () => { APP.drop(); R.draw(); }, space: (b) => APP.go('#/space?paper=p' + encodeURIComponent(b.dataset.id)), sprint: (b) => APP.go('#/papers/result?id=' + encodeURIComponent(b.dataset.id)),
    practise: (b) => { const t = TOPIC[b.dataset.t], s = D.subjects.find((z) => z.topics.includes(t)); Object.assign(own, { sid: s.id, rank: 'next', marks: 25, topics: [t.id], chap: t.group }); pick = 'own'; APP.go('#/papers'); }, skipquali: (r) => { const l = r.cars.slice().sort((a, b) => b.r - a.r).map((c) => c.k); l.splice(10, 0, -1); GRID[r.key] = l; race = r; P = null; go(); }, quali: () => quali(), settle: () => settle(), board: () => { const b = $('.board'); b.hidden = !b.hidden; }, grid: async () => { if (!race || !APP.clear()) return; const my = ++turnNo; if (!calm) { document.body.classList.add('climb'); await wait(260); } document.body.classList.remove('climb'); if (my === turnNo) go(); },
    watch: () => { const on = document.body.classList.toggle('watch'); W.closeAll(true); seat(on ? stage : $('.onboard'), on ? 'full' : 'small'); $(on ? '.paperup' : '.onboard').focus({ preventScroll: true }); }, calmrace: (b) => { const on = document.body.classList.toggle('calmrace'); b.textContent = on ? 'Show the race' : 'Hide the race'; }, shut: () => { building = false; $('#build').hidden = true; }, use: () => { building = false; $('#build').hidden = true; choose(OWN()); },
    next: () => B.next(1), prev: () => B.next(-1), finish: () => finish(),
    flag: (b) => { const on = (P.flags[P.u] = !P.flags[P.u]); b.setAttribute('aria-pressed', on); b.textContent = on ? 'Marked to come back to' : 'Come back to this'; $$('.tower button')[P.u].classList.toggle('flagged', on); APP.keep(P); },
    more: () => { const q = P.qs[P.units[P.u].is[0]]; P.tall[q.id] = (P.tall[q.id] || 0) + 1; B.redraw(); APP.keep(P); const l = $$('.bk .scr'), z = l[l.length - 1]; z.scrollTop = z.scrollHeight; },
    share: (b) => { const q = P.qs.find((z) => z.id === b.dataset.q); window.ESSAY.copy(q, b); }, copy: (b) => { const l = b.dataset.q ? [P.qs.find((z) => z.id === b.dataset.q)] : P.quali ? [P.qs[P.seg]] : P.units[P.u].is.map((i) => P.qs[i]); window.COPY.go(b, APP.copy(l.map((q) => ({ id: q.id, picked: P.picks[q.id], pad: inkOf(P, q), over: P.over[q.id] })))); }, mnext: () => { const q = P.qs[P.units[P.u].is[0]]; if (ai(q).at !== 'run') P.seen[P.u] = true; if (P.u === P.units.length - 1) result(); else mark(P.u + 1); }, mprev: () => mark(P.u - 1), times: () => { const b = $('.times'); b.hidden = !b.hidden; $('[data-do=times]', b.hidden ? $('.lapline') : b).focus({ preventScroll: true }); },
    all: () => { const q = P.qs[P.units[P.u].is[0]]; P.ticks[q.id] = Object.fromEntries(q.s.map((r, i) => [i, r.m && !r.alt ? (isLvl(r) ? r.m : true) : 0])); P.seen[P.u] = true; mark(P.u); }, none: () => { P.ticks[P.qs[P.units[P.u].is[0]].id] = {}; P.seen[P.u] = true; mark(P.u); },
    again: (b) => { const t = TOPIC[b.dataset.t]; Object.assign(own, { sid: P.sid, rank: P.rank, marks: 25, topics: [t.id], chap: t.group }); pick = 'own'; before(); }
  };
  document.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b || b.disabled) return; const d = b.dataset, v = document.body.dataset.view;
    if (b.id === 'left' && v !== 'mark') { const h = b.classList.toggle('hid'); $('strong', b).textContent = h ? 'Show' : ''; b.setAttribute('aria-label', h ? 'Show the time left' : 'Time left. Tap to hide'); clock(); }
    else if (d.res) R.pick(d.res); else if (d.rsid != null) R.subject(d.rsid);
    else if (d.screen) { whole = d.screen === '1'; if (drive) drive.whole(whole); $$('[data-screen]').forEach((z) => z.setAttribute('aria-pressed', z === b)); }
    else if (d.pick != null) { if (+d.pick === OWN()) { choose(OWN()); build(); } else { DO.shut(); choose(+d.pick); } }
    else if (d.own) { own[d.own] = d.own === 'marks' ? +d.v : d.v; if (d.own === 'sid') { own.chap = ''; own.topics = [SUB[d.v].topics[0].id]; } build(); $(`[data-own="${d.own}"][data-v="${d.v}"]`).focus(); }
    else if (d.chap) { own.chap = d.chap; build(); }
    else if (d.top) { const i = own.topics.indexOf(d.top); if (i < 0) own.topics.push(d.top); else own.topics.splice(i, 1); build(); $(`[data-top="${d.top}"]`).focus({ preventScroll: true }); }
    else if (d.u != null) { if (v !== 'sit') mark(+d.u); else B.go(+d.u + 1); }
    else if (d.layout) { layout = d.layout; try { localStorage.setItem('racesim-view', layout); } catch (_) { /* private window */ } $$('[data-layout]').forEach((z) => z.setAttribute('aria-pressed', z === b)); if (layout !== 'race' && document.body.classList.contains('watch')) DO.watch(); laid(); }
    else if (d.win) W.toggle(d.win);
    else if (d.ink) { if (d.ink === 'undo') { const f = W.tool.last.pop(); if (f) f(); } else { W.tool.rub = d.ink === 'rub'; $$('[data-ink]').forEach((z) => { if (z.dataset.ink !== 'undo') z.setAttribute('aria-pressed', (z.dataset.ink === 'rub') === W.tool.rub); }); document.body.classList.toggle('rubbing', W.tool.rub); } }
    else if (d.opt) { P.picks[d.opt] = P.picks[d.opt] === +d.i ? undefined : +d.i; $$(`[data-opt="${d.opt}"]`).forEach((z) => { const on = P.picks[d.opt] === +z.dataset.i; z.classList.toggle('on', on); z.setAttribute('aria-pressed', on); }); clock(); APP.keep(P); }
    else if (P && P.done && (d.tick || d.step)) return;
    else if (d.part) { const q = P.qs.find((z) => z.id === d.q); setPart(q, +d.part, partGot(q, partsOf(q)[+d.part]) + +d.by); }
    else if (d.tick) { const t = (P.ticks[d.tick] = P.ticks[d.tick] || {}); t[d.i] = !t[d.i]; b.setAttribute('aria-pressed', t[d.i]); remark(); }
    else if (d.step) { const q = P.qs.find((z) => z.id === d.q), t = (P.ticks[q.id] = P.ticks[q.id] || {}); t[d.i] = Math.max(0, Math.min(q.s[d.i].m, (+t[d.i] || 0) + +d.step)); b.parentNode.querySelector('output').textContent = t[d.i]; const z = $(`[data-range="${q.id}"][data-i="${d.i}"]`); if (z) z.value = t[d.i]; remark(); }
    else if (d.do) DO[d.do](b);
  });
  view.addEventListener('input', (e) => { const d = e.target.dataset; if (P && !P.done && d.prange) { setPart(P.qs.find((z) => z.id === d.q), +d.prange, +e.target.value); return; } if (!d.range || P.done) return; const t = (P.ticks[d.range] = P.ticks[d.range] || {}); t[d.i] = +e.target.value; $('output', e.target.parentNode).textContent = t[d.i]; remark(); });
  W.inked = () => APP.inked(P);
  W.changed = () => $$('[data-win]').forEach((b) => b.setAttribute('aria-pressed', W.isOpen(b.dataset.win)));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') { if (building) DO.shut(); else if ($('.board:not([hidden])')) DO.board(); else if ($('.times:not([hidden])')) DO.times(); else if (document.body.classList.contains('watch')) DO.watch(); } const k = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0, v = document.body.dataset.view; if (!k || !P || /INPUT|TEXTAREA/.test(e.target.tagName)) return;
    if (document.body.classList.contains('watch')) return; if (v === 'sit') { if (B.at() + k >= 0 && B.at() + k <= P.units.length) B.next(k); } else if (v === 'mark' && P.units[P.u + k]) mark(P.u + k);
  });
  // the drive rests while the pen is down, so ink never lags
  // it stays at rest between strokes, and moves on once you have stopped writing for a second
  let lifted = 0; const still = (on) => { if (drive) drive.hold = on; };
  view.addEventListener('pointerdown', (e) => { if (e.target.closest('.pad, .inkable')) { clearTimeout(lifted); still(true); } }, true); for (const t of ['pointerup', 'pointercancel']) addEventListener(t, () => { clearTimeout(lifted); lifted = setTimeout(() => still(false), 1000); }, true);
  window.RACE = { drive: () => drive, book: () => B, paper: () => P, leave: () => { if (P && document.body.dataset.view === 'sit') book(); APP.keep(P); } };
  // a race that was running when the page closed carries on where it was
  const carry = async (run) => {
    const my = ++turnNo;
    const p = await gather({ sid: run.subjectId, name: A.v4.paperName(run), rank: run.rank, topics: run.topicIds, ids: run.ids, marks: run.marks, mins: Math.round(run.limit / 60000), key: run.sim.key }); if (my !== turnNo) return; if (!p) { before(); return; }
    p.start = run.sim.grid; GRID[p.key] = p.start; await APP.resume(p, run); if (my !== turnNo) return; P = p; if (run.phase === 'mark') mark(Math.min(run.sim.u || 0, P.units.length - 1)); else sit(Math.min(run.sim.pg || 0, P.units.length));
  };
  // the address says which: #/papers is the simulator, #/papers/results is Papers and results. The app calls this whenever it draws the page
  let open = '';
  const show = () => {
    const a = APP.at(), k = a.key + (a.key === 'papers/results' ? a.q.id || '' : ''); if (k === open) return; open = k;
    if (a.key === 'papers/results') { window.RACE.leave(); turnNo++; P = null; building = false; state('results'); R.open(() => mast(true), a.q.id); return; }
    const run = APP.running(); if (run && run.sim) carry(run); else before();
  };
  window.RACE.show = show; show();
})();
