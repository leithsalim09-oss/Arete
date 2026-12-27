/* Race sim as a racing simulator, as a mock-up. Pick the race, get in, wait for the lights, sit the paper against nine cars, mark it, read the trace.
   Questions, mark schemes and the three papers came from the real app. Nothing here is saved.
   A sector is one written question, or a page of multiple choice. One mark is one lap.
   The nine other cars are made up: each has its own steady pace and its own final mark. */
(function () {
  const esc = A.esc, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], W = window.WIN, C = window.CIRCUIT;
  const view = $('#view'), stage = $('#stage'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const D = window.DATA, SUB = Object.fromEntries(D.subjects.map((s) => [s.id, s])), TOPIC = {};
  D.subjects.forEach((s) => s.topics.forEach((t) => { TOPIC[t.id] = t; }));
  const bare = (n) => String(n).replace(/^[\d.]+ /, ''), plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's'), two = (n) => String(n).padStart(2, '0'), sum = (l, f) => l.reduce((a, x) => a + f(x), 0);
  const PACE = { maths: 1.2, econ: 1.5, cs: 1.65 }, RATE = { B: 1550, A: 1700, 'A*': 1900 }, passAt = (m) => Math.ceil(m * 0.75);
  const mmss = (s) => { s = Math.max(0, Math.round(s)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return (h ? h + ':' + two(m) : m) + ':' + two(s % 60); };
  const signed = (s) => (Math.round(s) === 0 ? '0:00' : (s > 0 ? '+' : '−') + mmss(Math.abs(s))), rk = (g) => `<span class="rk" data-g="${g}">${g}</span>`;
  const ALLOW = { maths: ['formulae', 'calculator', 'rough'], econ: ['calculator', 'rough'], cs: ['rough'] }, SAY = { formulae: 'the formula booklet', calculator: 'a calculator', rough: 'rough paper' }; // only what that exam allows
  const bank = {}, load = (sid) => bank[sid] || (bank[sid] = fetch('bank/' + sid + '.json').then((r) => r.json()));
  const LOGO = `<svg viewBox="0 0 40 40" aria-hidden="true">${Array.from({ length: 12 }, (_, i) => `<path d="M18 1h4l-1 14h-2z" fill="currentColor" transform="rotate(${i * 30} 20 20)"/>`).join('')}</svg>`;
  const JUMP = `<nav class="jump" aria-label="Jump around the mock-up"><span>Mock-up</span>${[['before', 'Before'], ['sit', 'Sitting'], ['mark', 'Marking'], ['result', 'Result']].map(([v, t]) => `<button data-jump="${v}">${t}</button>`).join('')}</nav>`;
  const mast = () => `<header class="mast"><button class="logo" data-do="home">${LOGO}<span>Areté</span></button><b>Race sim</b>${JUMP}</header>`;

  /* ---------- putting a paper together ---------- */
  const gather = async (o) => {
    const all = await load(o.sid); let qs;
    if (o.ids) qs = o.ids.map((id) => all.find((q) => q.id === id)).filter(Boolean);
    else {
      // topics take turns, each giving its question nearest the grade, until the marks are used up
      const R = RATE[o.rank], pools = o.topics.map((id) => all.filter((q) => q.t === id && q.m <= Math.max(25, o.marks * 0.6)).sort((a, b) => Math.abs(a.r - R) - Math.abs(b.r - R))); let left = o.marks; qs = [];
      for (let miss = 0, i = 0; pools.length && miss < pools.length && left > 0; i++) { const l = pools[i % pools.length], k = l.findIndex((q) => q.m <= left + 1); if (k < 0) { miss++; continue; } miss = 0; const q = l.splice(k, 1)[0]; qs.push(q); left -= q.m; }
      qs.sort((a, b) => (a.k === 'mcq' ? 0 : 1) - (b.k === 'mcq' ? 0 : 1) || a.r - b.r);
    }
    if (!qs.length) return null;
    let n = 1; qs = qs.map((q) => { const boxes = o.sid === 'econ' ? (q.h.match(/class="aq-num"/g) || [1]).length : 1, x = { ...q, n, last: n + boxes - 1 }; n += boxes; return x; });
    const marks = sum(qs, (q) => q.m), units = [];
    qs.forEach((q, i) => { const u = units[units.length - 1]; if (q.k === 'mcq' && u && u.mcq && u.is.length < 8) u.is.push(i); else units.push({ mcq: q.k === 'mcq', is: [i] }); });
    let at = 0; units.forEach((u) => { u.m = sum(u.is, (i) => qs[i].m); u.a = at / marks; at += u.m; u.b = at / marks; u.name = u.is.length > 1 ? qs[u.is[0]].n + '–' + qs[u.is[u.is.length - 1]].last : qs[u.is[0]].last > qs[u.is[0]].n ? qs[u.is[0]].n + '–' + qs[u.is[0]].last : String(qs[u.is[0]].n); });
    return { ...o, qs, units, marks, mins: o.ids ? o.mins : Math.ceil(marks * PACE[o.sid]), u: 0, ticks: {}, picks: {}, flags: {}, ink: {}, tall: {}, spent: qs.map(() => 0), seen: {}, sample: false, t0: 0, used: 0 };
  };
  const print = (q, live) => {
    let h = q.h.replace(/>77\.</g, `>${q.n}.<`).replace(/Question 77\b/g, 'Question ' + q.n);
    if (P.sid === 'econ') { let n = q.n; h = h.replace(/<span class="aq-num" aria-label="Question \d+"><b>\d<\/b><b>\d<\/b><\/span>/g, () => { const s = two(n); return `<span class="aq-num" aria-label="Question ${n++}"><b>${s[0]}</b><b>${s[1]}</b></span>`; }); }
    if (q.k === 'mcq') { const d = document.createElement('div'); d.innerHTML = h; $$('.aq-opt', d).forEach((b, i) => { if (live) { b.disabled = false; b.removeAttribute('disabled'); b.dataset.opt = q.id; b.dataset.i = i; } const on = P.picks[q.id] === i; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); if (!live && i === q.a) b.classList.add('right'); if (!live && on && i !== q.a) b.classList.add('wrong'); }); h = d.innerHTML; }
    return h;
  };
  const uName = (u) => (u.name.includes('–') ? 'Questions ' + u.name.replace('–', ' to ') : 'Question ' + u.name), each = () => P.mins * 60 / P.marks;

  let P = null;
  /* ---------- the simulator: the room, and the cockpit, which moves between the whole page and the timing column ---------- */
  stage.innerHTML = `<div id="room" class="plate"><img src="img/room.webp" alt=""><div class="host"></div><img src="img/rig.webp" alt=""></div><div id="shade"></div>`;
  const cab = document.createElement('div'); cab.id = 'cab'; const LED = 15;
  cab.innerHTML = `<div class="host"></div><img class="tub" src="img/cockpit.webp" alt=""><div class="wheel"><img src="img/wheel.webp" alt=""><div class="leds">${'<i></i>'.repeat(LED)}</div><div class="disp"><div><small>Lap</small><b data-r="lap"></b></div><div class="mid"><b data-r="speed"></b><small>km/h</small></div><div><small>Place</small><b data-r="place"></b></div><p data-r="time"></p></div></div>`; stage.prepend(cab);
  const out = Object.fromEntries($$('[data-r]', cab).map((b) => [b.dataset.r, b])), leds = $$('.leds i', cab), wheel = $('.wheel', cab), write = (k, v) => { if (out[k].textContent !== String(v)) out[k].textContent = v; };
  let drive = null, whole = false; // the live 3D drive, once it has loaded; without it the still pictures stay
  const seat = (parent, mode) => { if (cab.parentNode !== parent) parent.prepend(cab); cab.classList.toggle('whole', mode === 'full'); if (drive) drive.put(mode, $('.host', cab)); };
  const inRoom = () => { if (drive) { drive.put('room', $('#room .host')); drive.whole(whole); } };

  /* ---------- the race: nine made-up rivals, and you ---------- */
  const N = [28, 34, 39, 52, 61, 68, 73, 85, 96], TIME = [1.03, 0.9, 1.1, 0.985, 1.15, 0.935, 1.06, 0.965, 1.01], SCORE = [0.65, 0.83, 0.55, 0.92, 0.48, 0.69, 0.41, 0.73, 0.6], GRID = [6, 0, 7, 3, 8, 1, 9, 2, 4], MINE = 5; // time against yours for every mark, share of the marks, place on the grid
  const live = { lap: 0, gap: N.map(() => 0), go: 0, v: 0, them: N.map(() => 0), tv: N.map(() => 0) }, ord = (n) => n + (['th', 'st', 'nd', 'rd'][n > 3 && n < 21 ? 0 : n % 10] || 'th');
  const done = (k, t) => { const x = t / (each() * TIME[k]) + 0.22 * Math.sin(t / 53 + k * 2.1) * Math.min(1, t / 90) + (MINE - GRID[k]) * 0.012; return Math.max(0, Math.min(P.marks, x)); };
  const standing = () => { const t = elapsed(), me = where() * P.marks, l = N.map((n, k) => ({ k, n, p: done(k, t) })); l.push({ k: -1, p: me }); l.sort((a, b) => b.p - a.p || (a.k < 0 ? 1 : b.k < 0 ? -1 : TIME[a.k] - TIME[b.k])); return l; };
  const placed = (share, seen) => { const l = N.map((n, k) => ({ k, n, p: Math.floor(SCORE[k] * seen) })); l.push({ k: -1, p: share }); return l.sort((a, b) => b.p - a.p || (a.k < 0 ? -1 : b.k < 0 ? 1 : 0)); };
  // five places: yours and the ones around it. Rows slide when places change
  const RUNNERS = `<div class="order" role="list" aria-label="Running order">${[-1, ...N.keys()].map((k) => `<div role="listitem" data-k="${k}"${k < 0 ? ' class="me"' : ''}><i></i><b>${k < 0 ? 'You' : 'Car ' + N[k]}</b><em></em></div>`).join('')}</div>`;
  const runners = (l, say) => { const box = $('.order'); if (!box) return; const me = l.findIndex((z) => z.k < 0), top = Math.max(0, Math.min(5, me - 2)); l.forEach((z, i) => { const d = $(`[data-k="${z.k}"]`, box), y = i - top; d.style.setProperty('--y', y); d.classList.toggle('off', y < 0 || y > 4); $('i', d).textContent = i + 1; $('em', d).textContent = say(z, l[me]); }); };
  const flow = (dt) => { // called for every frame of the drive
    const v = document.body.dataset.view, D = drive, S = D.S; if (v === 'before') { const p = D.speedAt(S.me); S.speed += (p - S.speed) * Math.min(1, dt * 3); S.me += S.speed * dt; S.off = 0; S.lit = 0; const t = S.t = (S.t || 0) + dt; S.others = N.map((_, k) => Object.assign(S.others[k] || {}, { d: [17, 38, 74, 118, 190, 300, -26, -60, 460][k] + Math.sin(t / 9 + k * 1.7) * (k ? 9 : 5), side: k % 2 ? 1.5 : -1.3 })); }
    else if (v === 'grid') {
      if (live.go) { const t = (performance.now() - live.go) / 1000, pull = (z, a) => Math.min(80, z + a * dt * (1 - z / 105)); if (t > 0.16) { live.v = pull(live.v, 14.6); N.forEach((_, k) => { const d = live.them[k] - live.at; if (d > 0 && d < 8.5 && Math.abs(S.others[k].side - S.off) < 2.2) live.v = Math.min(live.v, live.tv[k]); }); live.at += live.v * dt; } N.forEach((_, k) => { if (t > 0.12 + (k % 4) * 0.07) { live.tv[k] = pull(live.tv[k], 14.2 + (k * 7 % 5) * 0.45); live.them[k] += live.tv[k] * dt; } }); } else { live.at = -9 - MINE * 8 - 3.6; live.v = 0; N.forEach((_, k) => { live.them[k] = -9 - GRID[k] * 8 - 2.6; live.tv[k] = 0; }); }
      S.me = live.at; S.speed = live.v; S.off = 3.3 * Math.max(0, 1 - Math.max(0, live.at + 40) / 170); S.others = N.map((_, k) => Object.assign(S.others[k] || {}, { d: live.them[k] - live.at, side: (GRID[k] % 2 ? 3.3 : -2.9) * Math.max(0.45, 1 - Math.max(0, live.them[k] + 40) / 300) }));
    } else if (v === 'sit' && P) {
      const e = each(), u = P.units[P.u], mine = where() * P.marks, slow = frac(u, P.u) >= 0.97 ? 0.6 : 1; live.pace = (live.pace || 1) + (slow - (live.pace || 1)) * Math.min(1, dt * 0.6); live.lap += dt / e * live.pace; const m = D.metres(live.lap), t = elapsed(); S.speed = D.speedAt(m) * D.LAP / e * live.pace; S.me = m; S.off = 0; S.lit = 0;
      S.others = N.map((_, k) => { const w = done(k, t) - mine; live.gap[k] += (w - live.gap[k]) * Math.min(1, dt * 0.5); let d = D.metres(live.lap + live.gap[k]) - m; d = ((d + D.LEN / 2) % D.LEN + D.LEN) % D.LEN - D.LEN / 2; return Object.assign(S.others[k] || {}, { d, side: [-1.9, 0.3, 2.2][k % 3] }); });
    } else { S.speed *= 0.9; return; }
    if (v !== 'before') { const f = S.speed / 89, on = v === 'grid' && !live.go ? 0 : Math.round((0.25 + 0.75 * ((f * 7.6) % 1)) * LED * (f > 0.02 ? 1 : 0)); leds.forEach((z, i) => { z.className = i < on ? (i < 5 ? 'a' : i < 10 ? 'b' : 'c') : ''; }); wheel.style.transform = `rotate(${(D.steer() * 62).toFixed(2)}deg)`; write('speed', Math.round(S.speed * 3.6)); if (v === 'grid') { write('lap', 1); write('place', MINE + 1); write('time', mmss(P.mins * 60 - (live.go ? (performance.now() - live.go) / 1000 : 0))); } }
  };
  import('./drive.js').then((m) => { const d = m.make(); if (!d) return; drive = Object.assign(d, { metres: m.metres, LAP: m.lapTime, LEN: m.lapLength, tick: flow }); d.map(window.TRACK.wide); d.S.me = 1500; document.body.classList.add('live3d'); const v = document.body.dataset.view; if (v === 'before') inRoom(); else if (v === 'grid') d.put('full', $('.host', cab)); else if (v === 'sit') d.put('small', $('.host', cab)); }).catch((e) => console.warn('No live drive:', e.message));
  const lit = (n) => { if (drive) drive.S.lit = n; $$('.five i').forEach((z, i) => z.classList.toggle('on', i < n)); };
  const state = (v) => { W.closeAll(true); clearInterval(tick); document.body.dataset.view = v; document.body.classList.remove('bare', 'watch', 'calmrace'); if (cab.parentNode !== stage) seat(stage, 'full'); if (v === 'before') inRoom(); else if (v === 'grid') seat(stage, 'full'); scrollTo(0, 0); };

  /* ---------- before: pick the race ---------- */
  const EXAM = { econ: 'Economics mock, 9 February', maths: 'Maths mock, 10 February', cs: 'Computer Science mock, 11 February' };
  const ready = D.offers.map((o) => ({ sid: o.sid, name: bare(TOPIC[o.topic].name), rank: o.rank, marks: o.marks, mins: o.mins, ids: o.ids }));
  const own = { sid: 'maths', rank: 'A', marks: 50, topics: ['m-1-8-7-integration-by-parts'], chap: '' };
  const ownName = () => { const l = own.topics.map((id) => bare(TOPIC[id].name)); return l.length > 2 ? l[0] + ` and ${l.length - 1} more` : l.join(' and '); };
  let pick = 1, tick = 0, race = null, turnNo = 0, building = false, builtFor = '';
  const offer = () => (pick < 3 ? ready[pick] : { sid: own.sid, name: ownName(), rank: own.rank, marks: own.marks, topics: own.topics.slice() });
  const before = () => {
    P = null; state('before'); lit(0); building = false;
    view.innerHTML = `${mast()}<section id="title"></section><section id="races" aria-label="Races"></section><div class="seg screen" role="group" aria-label="On the screen"><button data-screen="0" aria-pressed="${!whole}">From the seat</button><button data-screen="1" aria-pressed="${whole}">Whole track</button></div><section id="facts"></section><section id="build" hidden></section>`; choose(pick);
  };
  const choose = async (i) => {
    pick = i; const o = offer(), my = ++turnNo;
    $('#races').innerHTML = `<h2>Pick your race</h2>${ready.map((r, k) => `<button data-pick="${k}" aria-pressed="${k === pick}"><span>${esc(r.name)}<small>${EXAM[r.sid]}</small></span>${rk(r.rank)}<em>${r.marks} marks</em></button>`).join('')}<button data-pick="3" aria-pressed="${pick === 3}"><span>Build your own<small>Choose topics, grade and marks</small></span></button>`;
    $('#title').innerHTML = `<h1>${esc(o.name)}</h1><p>${SUB[o.sid].name} at grade ${rk(o.rank)}</p>`;
    race = await gather(o); if (my !== turnNo || document.body.dataset.view !== 'before' || !race) return;
    $('#facts').innerHTML = `<dl><div><dt>Race distance</dt><dd>${race.marks}<small> laps, one for each mark</small></dd></div><div><dt>Race time</dt><dd>${race.mins}<small> min</small></dd></div><div><dt>Target</dt><dd>${passAt(race.marks)}<small> marks to pass</small></dd></div></dl><button class="go" data-do="grid">Get in the car</button>`;
  };
  const build = () => {
    building = true; const s = SUB[own.sid], groups = [...new Set(s.topics.map((t) => t.group))], b = $('#build'), y = $('.tops') ? $('.tops').scrollTop : 0; if (!groups.includes(own.chap)) own.chap = (TOPIC[own.topics[0]] || {}).group || groups[0];
    const seg = (k, l) => `<div class="seg" role="group" aria-label="${k}">${l.map(([v, t]) => `<button data-own="${k}" data-v="${v}" aria-pressed="${String(own[k]) === String(v)}">${t}</button>`).join('')}</div>`;
    b.hidden = false; b.innerHTML = `<header><h2>Build your own race</h2><button class="line" data-do="shut">Close</button></header><div class="three">${seg('sid', D.subjects.map((z) => [z.id, z.name]))}${seg('rank', ['B', 'A', 'A*'].map((g) => [g, g]))}${seg('marks', [25, 50, 75, 100].map((m) => [m, m]))}</div>
      <div class="picker"><div class="chaps" role="group" aria-label="Chapters">${groups.map((g) => { const n = s.topics.filter((t) => t.group === g && own.topics.includes(t.id)).length; return `<button data-chap="${esc(g)}" aria-pressed="${g === own.chap}">${esc(g)}${n ? `<b>${n}</b>` : ''}</button>`; }).join('')}</div>
      <div class="tops" role="group" aria-label="Topics">${s.topics.filter((t) => t.group === own.chap).map((t) => `<button data-top="${t.id}" aria-pressed="${own.topics.includes(t.id)}"><i></i>${esc(bare(t.name))}</button>`).join('')}</div></div>
      <footer><p>${plural(own.marks, 'mark')}, about ${Math.ceil(own.marks * PACE[own.sid])} minutes</p><button class="go" data-do="use"${own.topics.length ? '' : ' disabled'}>Use this race</button></footer>`; if (y) $('.tops').scrollTop = y;
  };

  /* ---------- the grid: five red lights, then the clock ---------- */
  const toGrid = () => {
    P = race; if (!P) return; turnNo++; live.go = 0; state('grid'); lit(0); document.body.classList.remove('off');
    view.innerHTML = `${mast()}<section id="brief"><h1>${esc(P.name)}</h1><p>${P.marks} marks in ${P.mins} minutes, starting ${ord(MINE + 1)} of 10. You can use ${ALLOW[P.sid].map((k) => SAY[k]).join(', ').replace(/, ([^,]*)$/, ' and $1')}.</p><p class="acts"><button class="go" data-do="lights">Start the lights</button><button class="line" data-do="home">Get out</button></p><p class="soft">The clock starts when all five go out.</p></section><div class="five" aria-hidden="true">${'<i></i>'.repeat(5)}</div>`;
  };
  const lights = async () => {
    const my = ++turnNo, gone = () => my !== turnNo || document.body.dataset.view !== 'grid'; $('#brief').classList.add('quiet');
    await wait(calm ? 100 : 700); for (let i = 1; i <= 5; i++) { if (gone()) return; lit(i); await wait(calm ? 250 : 950); }
    await wait(calm ? 300 : 500 + Math.random() * 1500); if (gone()) return; lit(0); P.t0 = P.mark = Date.now(); live.go = performance.now(); await wait(calm || !drive ? 100 : 4200); if (gone()) return; sit(0);
  };

  /* ---------- the timing column, shared by sitting and marking ---------- */
  const tower = () => `<div class="tower" role="group" aria-label="Sectors">${P.units.map((u, i) => `<button data-u="${i}" style="flex:${u.m} 1 0" aria-label="${uName(u)}, ${plural(u.m, 'mark')}"><i></i><b>${u.name}</b><span>${u.m}</span><em></em></button>`).join('')}</div>`;
  let small = null, big = null;
  W.fillMap = (b) => { const live = document.body.dataset.view === 'sit'; b.innerHTML = `<div></div>${live ? '<p class="key"><span class="k1">You</span><span class="k2">The other nine</span></p>' : ''}`; big = C.map(b.firstChild, live ? [] : P.units, { turns: true, live, line: live ? 7 : 12, big: true, box: '20 0 2560 1100' }); drawMaps(); };
  const drawMaps = () => { const l = [small, W.isOpen('map') || $('.win .map') ? big : null].filter((m) => m && m.host.isConnected), v = document.body.dataset.view, S = drive && drive.S; if (v === 'sit' && P) { const at = (m) => ((m / (S ? drive.LEN : 1)) % 1 + 1) % 1, me = S ? at(S.me) : where(), them = N.map((_, k) => (S && S.others[k] ? at(S.me + S.others[k].d) : done(k, elapsed()) % 1)); l.forEach((m) => m.move(me, them)); } if (v === 'mark') l.forEach((m) => m.paint(P.units.map((u, i) => (P.seen[i] ? tone(u) : '')))); };

  /* ---------- sitting it ---------- */
  const elapsed = () => (P && P.t0 ? (Date.now() - P.t0) / 1000 : 0), spentOn = (u) => sum(u.is, (i) => P.spent[i]);
  // time goes to the page that is open, shared by marks between the multiple choice on it
  const book = () => { const now = Date.now(), u = P.units[P.u]; if (P.mark) { const d = (now - P.mark) / 1000; u.is.forEach((i) => { P.spent[i] += d * P.qs[i].m / u.m; }); } P.mark = now; };
  // how much of a sector is behind you: the share answered for multiple choice, with the one you are thinking about running on its time; for writing, its time so far, and all of it once you leave
  const frac = (u, i) => { /* i of -1 asks only whether it was answered */ if (u.mcq) { const n = u.is.length, a = u.is.filter((k) => P.picks[P.qs[k].id] != null).length; return i === P.u ? Math.max(a / n, Math.min((a + 0.95) / n, 1, spentOn(u) / (u.m * each()))) : a / n; } const wrote = (P.ink[P.qs[u.is[0]].id] || []).length > 0; return i === P.u ? Math.min(0.97, spentOn(u) / (u.m * each())) : wrote ? 1 : 0; };
  const where = () => sum(P.units, (u) => frac(u, P.units.indexOf(u)) * u.m) / P.marks;
  const clock = () => {
    if (document.body.dataset.view !== 'sit') return; book(); const t = elapsed(), all = P.mins * 60, left = all - t, el = $('#left'), l = standing(), me = l.findIndex((z) => z.k < 0), near = l[me ? me - 1 : 1], g = Math.abs(near.p - l[me].p) * each();
    if (!el.classList.contains('hid')) $('b', el).textContent = left >= 0 ? mmss(left) : '+' + mmss(-left); el.classList.toggle('late', left < 0);
    $('#gap').innerHTML = `<b>${ord(me + 1)}</b> of 10`; $('small', el).textContent = `Time left, lap ${Math.min(P.marks, Math.floor(l[me].p) + 1)} of ${P.marks}`; runners(l, (z, m) => (z.k < 0 ? '' : z.p >= P.marks ? 'Finished' : mmss(Math.abs(z.p - m.p) * each())));
    write('lap', Math.min(P.marks, Math.floor(l[me].p) + 1)); write('place', me + 1); write('time', left >= 0 ? mmss(left) : '+' + mmss(-left));
    $$('.tower button').forEach((b, i) => { const u = P.units[i], f = frac(u, i), s = spentOn(u), d = s - u.m * each(), em = $('em', b); b.style.setProperty('--f', f * 100 + '%');
      if (i !== P.u && f < 1) { em.textContent = P.flags[i] ? 'Come back' : ''; em.className = ''; } else { em.textContent = i === P.u ? (d > 0 ? signed(d) : mmss(-d) + ' left') : signed(d); em.className = d > 0 ? 'dn' : i === P.u ? '' : 'up'; } });
    drawMaps();
  };
  const sit = (i) => {
    state('sit'); W.tool.last = []; if (!P.t0) P.t0 = P.mark = Date.now();
    view.innerHTML = `<aside class="side"><button class="onboard" data-do="watch" aria-label="Watch the race full screen"></button><button id="left" aria-label="Time left. Tap to hide"><small>Time left</small><b></b></button><div class="field"><p id="gap"></p><button class="hush" data-do="calmrace">Hide race</button>${RUNNERS}</div>${tower()}<button class="mini" data-win="map" aria-label="Open the track map"></button></aside>
      <main class="desk"><div class="bookwrap"></div><div class="dock"><div class="tools" role="group" aria-label="Pen"><button data-ink="pen" aria-pressed="true">Pen</button><button data-ink="rub" aria-pressed="false">Rubber</button><button data-ink="undo">Undo</button></div><div class="tools" role="group" aria-label="On your desk">${ALLOW[P.sid].map((k) => `<button data-win="${k}" aria-pressed="false">${k === 'calculator' ? 'Calculator' : W.KINDS[k].name}</button>`).join('')}</div><button class="line" data-do="bare">Hide timing</button><span class="gapfill"></span>${JUMP}<button class="go" data-do="finish">Finish</button></div></main><button class="go paperup" data-do="watch">Back to the paper</button>`;
    W.tool.rub = false; document.body.classList.remove('rubbing'); small = C.map($('.mini'), [], { line: 20, live: true, box: '40 60 2520 1000' });
    if (drive) live.lap = drive.laps(live.go && live.at > 0 ? live.at : 0); live.go = 0; live.gap = live.gap.map((_, k) => (MINE - GRID[k]) * 0.012); seat($('.onboard'), 'small'); turn(i, true); tick = setInterval(clock, 250);
  };
  const LINES = { maths: (m) => Math.max(22, m * 3), cs: (m) => Math.max(20, m * 3), econ: (m) => (m > 14 ? 60 : m > 8 ? 34 : 22) };
  const turn = (i, first) => {
    if (!first) { if (i === P.u) return; book(); W.closeAll(); } const back = i < P.u; P.u = i; const u = P.units[i], last = i === P.units.length - 1; let l, r;
    if (u.mcq) { const h = Math.ceil(u.is.length / 2), side = (z) => z.map((k) => print(P.qs[k], true)).join(''); l = `<div class="scr">${side(u.is.slice(0, h))}</div>`; r = `<div class="scr">${side(u.is.slice(h))}</div>`; }
    else { const q = P.qs[u.is[0]], n = P.tall[q.id] || LINES[P.sid](q.m); l = `<div class="scr">${print(q, true)}</div>`; r = `<div class="scr"><div class="pad" data-q="${q.id}" style="height:${n * 34}px"></div><button class="more" data-do="more">Add more lines</button></div>`; }
    $('.bookwrap').innerHTML = `<div class="book ${first ? 'first' : back ? 'back' : 'on'}"><div class="pg pgl qp">${l}${i ? '<button class="corner prev" data-do="prev">Page back</button>' : ''}<button class="corner flag" data-do="flag" aria-pressed="${!!P.flags[i]}">${P.flags[i] ? 'Marked to come back to' : 'Come back to this'}</button></div><div class="pg pgr qp">${r}<button class="corner next" data-do="${last ? 'finish' : 'next'}">${last ? 'Finish' : 'Turn over'}</button></div></div>`;
    $$('.pad', view).forEach((h) => W.pad(h, P.ink, h.dataset.q)); $$('.tower button').forEach((b, k) => b.setAttribute('aria-current', k === i)); clock();
  };
  const finish = () => { book(); P.used = elapsed(); P.qs.forEach((q) => { if (q.k === 'mcq') P.ticks[q.id] = { 0: P.picks[q.id] === q.a }; }); mark(0); };

  /* ---------- marking it: each question's marks come in as a sector ---------- */
  const worth = (r, t) => (!t ? 0 : t === true ? r.m : Math.min(r.m, t));
  const got = (q) => { const t = P.ticks[q.id] || {}; if (!q.g) return Math.min(q.m, q.s.reduce((a, r, i) => a + worth(r, t[i]), 0)); let i = 0; return Math.min(q.m, q.g.reduce((a, g) => { let s = 0; for (let k = 0; k < g.n; k++) s += worth(q.s[i], t[i++]); return a + Math.min(g.w, s); }, 0)); };
  const uGot = (u) => sum(u.is, (i) => got(P.qs[i])), total = () => sum(P.qs, got), tone = (u) => { const g = uGot(u); return g >= u.m ? 'p' : g / u.m >= 0.6 ? 'g' : 'y'; }, TONE = { p: 'Full marks', g: 'Most of the marks', y: 'Marks dropped' };
  const isLvl = (r) => /^\d+$/.test(r.c) && r.m > 1, code = (r) => esc(r.c.replace(/^ALT\s+/i, ''));
  const rowsHtml = (q) => { let gi = 0, left = q.g ? q.g[0].n : 0; const t = P.ticks[q.id] || {};
    return q.s.map((r, i) => { let lab = ''; if (q.g) { while (left === 0 && gi < q.g.length - 1) left = q.g[++gi].n; if (left === q.g[gi].n && q.g.length > 1) lab = `<h3>${P.sid === 'econ' ? 'Question ' + (q.n + gi) : 'Part ' + esc(r.l || q.g[gi].l)}</h3>`; left--; }
      if (!r.m) return `${lab}<p class="note">${r.h}</p>`;
      if (isLvl(r)) return `${lab}<div class="lvl"><span>${r.h}</span><div class="step"><button data-step="-1" data-q="${q.id}" data-i="${i}" aria-label="One less">−</button><output>${+t[i] || 0}</output><button data-step="1" data-q="${q.id}" data-i="${i}" aria-label="One more">+</button><small>out of ${r.m}</small></div></div>`;
      return `${lab}<button class="pt" data-tick="${q.id}" data-i="${i}" aria-pressed="${!!t[i]}"><i></i><span>${P.sid === 'maths' ? `<b>${code(r)}</b> ` : ''}${r.h}</span></button>`; }).join(''); };
  const reds = (q) => { const t = P.ticks[q.id] || {}; return q.s.map((r, i) => { const w = worth(r, t[i]); return !w ? '' : isLvl(r) ? `<span class="lv">${w}</span>` : `<span>✓${P.sid === 'maths' ? ' ' + code(r) : ''}</span>`; }).join(''); };
  const working = (q) => ((P.ink[q.id] || []).length ? `<div class="pad" data-q="${q.id}"></div>` : P.sample && P.sid !== 'econ' ? `<div class="hand">${q.s.filter((r, i) => r.m && (P.ticks0[q.id] || {})[i]).map((r) => `<p>${r.h.replace(/ pending/, '')}</p>`).join('')}</div>` : `<p class="blank">${P.sample ? 'Your essay would be here, in your writing.' : 'You left this one blank.'}</p>`);
  const made = () => (P.sample ? '<p class="made">Made-up answers and times, for the mock-up</p>' : '');
  const mark = (i) => {
    const fresh = document.body.dataset.view !== 'mark'; if (fresh) { state('mark'); small = null; } P.u = i; const u = P.units[i], last = i === P.units.length - 1; if (u.mcq) P.seen[i] = true;
    if (fresh) { view.innerHTML = `<aside class="side"><div id="left"><small>Marks so far</small><b></b></div><div class="field"><p id="gap" role="status"></p>${RUNNERS}</div>${tower()}<button class="mini" data-win="map" aria-label="Open the track map"></button></aside><main class="desk"><div class="bookwrap"></div><div class="dock"><p class="legend"><span data-c="p">Full marks</span><span data-c="g">Most of them</span><span data-c="y">Marks dropped</span></p><span class="gapfill"></span>${JUMP}<button class="line" data-do="mprev">Back</button><button class="go" data-do="mnext"></button></div></main>`; small = C.map($('.mini'), P.units, { line: 20, box: '40 60 2520 1000' }); }
    $('.bookwrap').innerHTML = u.mcq ? `<div class="marking"><div class="pg qp"><div class="scr">${u.is.map((k) => print(P.qs[k])).join('')}</div></div><section class="ms">${made()}<header><h2>Multiple choice</h2><b class="qgot"></b></header><p class="soft">Marked for you. The right answers are green on the page.</p><div class="mcl">${u.is.map((k) => { const q = P.qs[k], p = P.picks[q.id]; return `<div class="${got(q) ? 'y' : 'n'}"><b>${q.n}</b><span>${p == null ? 'No answer' : 'You put ' + 'ABCD'[p]}</span><em>${got(q) ? 'Right' : 'It is ' + 'ABCD'[q.a]}</em></div>`; }).join('')}</div></section></div>`
      : ((q) => `<div class="marking"><div class="pg qp"><div class="scr">${print(q)}<div class="ans"><div class="wk">${working(q)}</div><div class="reds" aria-hidden="true">${reds(q)}</div></div></div></div><section class="ms">${made()}<header><h2>${uName(u)}</h2><b class="qgot"></b></header><p class="soft">Tick each mark you earned.</p><div class="rows">${rowsHtml(q)}</div><p class="acts"><button class="line" data-do="all">Full marks</button><button class="line" data-do="none">No marks</button></p></section></div>`)(P.qs[u.is[0]]);
    $$('.marking .pad').forEach((h) => { const S = P.ink[h.dataset.q], low = Math.max(...S.map((s) => Math.max(...s.map((z) => z[1])))); h.style.height = Math.max(136, low * h.clientWidth / 1000 + 24) + 'px'; W.pad(h, P.ink, h.dataset.q, true); });
    $('[data-do=mprev]').disabled = !i; $('[data-do=mnext]').textContent = last ? 'See the result' : 'Next question'; $$('.tower button').forEach((b, k) => b.setAttribute('aria-current', k === i)); A.mountQuestionMath(view); score();
  };
  const score = () => {
    const t = sum(P.units.filter((z, i) => P.seen[i]), uGot), need = passAt(P.marks) - t, u = P.units[P.u], g = uGot(u); $('#left b').innerHTML = `${t}<small> / ${P.marks}</small>`; $('#gap').innerHTML = need > 0 ? `<b>${need}</b> more to pass at grade ${P.rank}` : `<b class="up">Passed</b> at grade ${P.rank}`;
    const so = sum(P.units.filter((z, i) => P.seen[i]), (z) => z.m); runners(placed(t, so), (z) => z.p + (z.k < 0 ? '' : ' marks'));
    $('.qgot').innerHTML = `<span data-c="${P.seen[P.u] ? tone(u) : ''}">${g} / ${u.m}</span>`;
    $$('.tower button').forEach((b, i) => { const z = P.units[i]; b.dataset.c = P.seen[i] ? tone(z) : ''; b.style.setProperty('--f', (P.seen[i] ? 100 : 0) + '%'); $('em', b).textContent = P.seen[i] ? uGot(z) + ' / ' + z.m : ''; b.title = P.seen[i] ? TONE[tone(z)] : 'Not marked yet'; }); drawMaps();
  };
  const remark = () => { const q = P.qs[P.units[P.u].is[0]]; P.seen[P.u] = true; $('.reds').innerHTML = reds(q); score(); };

  /* ---------- the result ---------- */
  const result = () => { P.units.forEach((u, i) => { P.seen[i] = true; }); FLAG(showResult); };
  const showResult = () => {
    state('result'); const t = total(), ok = t >= passAt(P.marks), e = each(), pts = [{ x: 0, y: 0 }]; let used = 0, due = 0, m = 0;
    const real = P.units.map((u) => { const s = spentOn(u), a = u.m * e, g = uGot(u), blank = !P.sample && !frac(u, -1); used += s; due += blank ? s : a; // a blank page gains no time
      m += u.m; const p = { u, blank, s, a, g, x0: m - u.m, x: m, y: due - used, lost: u.m - g, c: tone(u) }; pts.push(p); return p; });
    const end = pts[pts.length - 1].y, worst = real.slice().sort((a, b) => b.lost - a.lost || (b.s - b.a) - (a.s - a.a))[0], slow = real.slice().sort((a, b) => (b.s - b.a) - (a.s - a.a))[0];
    // one thing next: the skill in the question that cost most
    const wq = worst.u.is.map((i) => P.qs[i]).sort((a, b) => (b.m - got(b)) - (a.m - got(a)))[0], skill = wq.sub || bare(TOPIC[wq.t].name), wl = wq.m - got(wq);
    const wk = P.ticks[wq.id] || {}, step = wq.k === 'mcq' ? null : wq.s.find((r, i) => r.m && !isLvl(r) && !/^ALT/i.test(r.c) && !worth(r, wk[i]) && r.h.replace(/<[^>]+>/g, '').replace(/[^a-z ]/gi, '').trim().length > 16);
    const gapSay = Math.abs(end) < 30 ? 'on time' : `${mmss(Math.abs(end))} ${end > 0 ? 'inside' : 'over'} the time`, field = placed(t, P.marks), pos = field.findIndex((z) => z.k < 0) + 1, next = field[pos - 2];
    view.innerHTML = `${mast()}<div class="photo ${ok ? 'won' : ''}" aria-hidden="true"><img src="img/${ok ? 'fist' : 'grid'}.webp" alt=""></div>
      <section class="finish"><p class="big">${t}<small>/ ${P.marks}</small></p><h1>${ok ? `Passed at grade ${rk(P.rank)}` : `${passAt(P.marks) - t} short of grade ${rk(P.rank)}`}</h1><p>${esc(P.name)}. You finished ${gapSay}.</p><p class="podium"><b>${ord(pos)}</b><span>of 10 cars${next ? `<small>Car ${next.n} was next ahead, with ${plural(next.p, 'mark')}</small>` : '<small>Nobody scored more</small>'}</span></p><p class="soft tiny">The other nine cars are made up. A pass always lands you on the podium.</p>${made()}</section>
      <section class="data"><div class="toprow"><div class="lapmap"></div><div class="nextup"><h2>Practise this next</h2><p class="skill">${esc(skill)}</p><p>${wl ? `It cost you ${plural(wl, 'mark')} in question ${wq.n}, ${real.some((p) => p !== worst && p.lost >= wl) ? 'as much as any other' : 'more than any other'}.` : `You dropped nothing here, but it took the longest against its time.`}</p>${step ? `<p class="step1">Start with: ${step.h}</p>` : ''}<button class="go" data-do="again" data-t="${wq.t}">Set up a 25-mark race on it</button></div></div>
      <figure class="trace"><svg role="img" aria-label="Time gained and lost, time used and marks for each question"></svg><div class="read" role="status"></div></figure>
      <p class="acts"><button class="line" data-do="home">Back to the races</button><button class="line" data-do="remark">Look at the marking</button></p></section>`;
    A.mountQuestionMath(view); const lm = C.map($('.lapmap'), P.units, { turns: true, line: 13, box: '20 10 2560 1060' }); lm.paint(real.map((p) => p.c));
    const svg = $('.trace svg'), read = $('.read'); let sel = real.indexOf(worst.lost ? worst : slow);
    const say = () => {
      const p = real[sel], d = p.s - p.a, miss = p.u.mcq ? p.u.is.filter((i) => !got(P.qs[i])).map((i) => P.qs[i].n) : [], q = P.qs[p.u.is[0]], k = P.ticks[q.id] || {};
      const rows = p.u.mcq || !p.lost ? [] : q.s.map((r, i) => [r, worth(r, k[i])]).filter(([r, w]) => r.m && w < r.m && !/^ALT/i.test(r.c)).slice(0, 2);
      read.innerHTML = `<div><b>${uName(p.u)}</b><span>${p.g} of ${plural(p.u.m, 'mark')}</span><span>${mmss(p.s)} used, ${mmss(p.a)} allowed</span><span>${p.blank ? 'Left blank' : Math.abs(d) < 5 ? 'On time' : d > 0 ? mmss(d) + ' lost' : mmss(-d) + ' gained'}</span></div><div class="missed">${!p.lost ? 'Nothing dropped.' : p.u.mcq ? `Wrong: ${miss.join(', ')}.` : rows.map(([r]) => `<p>${isLvl(r) ? 'Level mark: ' : 'Missed: '}${isLvl(r) ? `${worth(r, k[q.s.indexOf(r)])} of ${r.m}` : r.h}</p>`).join('')}</div>`;
      A.mountQuestionMath(read); $$('g.col', svg).forEach((g, i) => g.classList.toggle('on', i === sel)); $$('.sec', lm.host).forEach((s, i) => s.classList.toggle('on', i === sel));
    };
    const draw = () => {
      if (!P || !svg.isConnected) return; const w = svg.clientWidth, h = svg.clientHeight, L = 96, R = 8, M = P.marks, X = (v) => L + v / M * (w - L - R);
      const hm = 34, ht = Math.max(44, h * 0.2), hg = h - hm - ht - 26 - 24, y1 = hg + 24, y2 = y1 + ht + 26, hi = Math.max(60, ...pts.map((p) => p.y)) * 1.12, lo = Math.min(-60, ...pts.map((p) => p.y)) * 1.12, Y = (v) => 6 + (hi - v) / (hi - lo) * (hg - 12), z = Y(0), mx = Math.max(...real.map((p) => Math.max(p.s, p.a)));
      const line = pts.map((p, i) => (i ? 'L' : 'M') + X(p.x).toFixed(1) + ' ' + Y(p.y).toFixed(1)).join('');
      svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
      svg.innerHTML = `<defs><clipPath id="cu"><rect width="${w}" height="${z}"/></clipPath><clipPath id="cd"><rect y="${z}" width="${w}" height="${h}"/></clipPath></defs>
        <text x="0" y="${z + 5}">On time</text>${z > 40 ? `<text x="0" y="18">${signed(hi / 1.12)}</text><text x="0" y="34" class="dim">gained</text>` : ''}${hg - z > 46 ? `<text x="0" y="${hg - 18}">${signed(lo / 1.12)}</text><text x="0" y="${hg - 2}" class="dim">lost</text>` : ''}
        <text x="0" y="${y1 + ht / 2 + 5}">Time used</text><text x="0" y="${y2 + hm / 2 + 5}">Marks</text>
        ${real.map((p, i) => { const a = X(p.x0), b = X(p.x), cw = b - a, bw = Math.min(26, cw * 0.5), c = (a + b) / 2, H = (v) => v / mx * (ht - 4), lab = `${p.g}/${p.u.m}`; return `<g class="col" data-k="${i}"><rect class="hit" x="${a}" y="0" width="${cw}" height="${h}"/><line class="gr" x1="${b}" x2="${b}" y1="0" y2="${y1 + ht}"/><rect class="tm" x="${c - bw / 2}" y="${y1 + ht - H(p.s)}" width="${bw}" height="${H(p.s)}" rx="2"/><line class="al" x1="${c - bw / 2 - 5}" x2="${c + bw / 2 + 5}" y1="${y1 + ht - H(p.a)}" y2="${y1 + ht - H(p.a)}"/><rect class="mk" data-c="${p.c}" x="${a + 1}" y="${y2}" width="${Math.max(2, cw - 2)}" height="${hm}" rx="3"/>${cw > lab.length * 8 + 4 ? `<text class="on-mk" x="${c}" y="${y2 + hm / 2 + 6}">${lab}</text>` : ''}${cw > 20 ? `<text class="qn" x="${c}" y="${y2 - 8}">${cw > 80 ? uName(p.u) : p.u.name}</text>` : ''}</g>`; }).join('')}
        <g class="over"><path d="${line}L${X(M)} ${z}L${L} ${z}Z" class="fu" clip-path="url(#cu)"/><path d="${line}L${X(M)} ${z}L${L} ${z}Z" class="fd" clip-path="url(#cd)"/><line x1="${L}" x2="${w - R}" y1="${z}" y2="${z}" class="base"/><path d="${line}" class="ln" pathLength="1"/>${pts.slice(1).map((p) => `<circle cx="${X(p.x)}" cy="${Y(p.y)}" r="4"/>`).join('')}</g>`;
      $$('g.col', svg).forEach((g) => { g.onpointerenter = g.onclick = () => { if (sel !== +g.dataset.k) { sel = +g.dataset.k; say(); } }; });
    };
    draw(); say(); new ResizeObserver(() => { draw(); $$('g.col', svg).forEach((g, i) => g.classList.toggle('on', i === sel)); }).observe(svg);
  };

  /* ---------- a paper already written, to look at marking and the result without sitting one ---------- */
  const pretend = () => {
    let s = 11; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647, e = each(); P.sample = true; P.t0 = P.t0 || Date.now();
    P.qs.forEach((q, i) => { const hard = i / P.qs.length; P.spent[i] = q.m * e * (0.66 + rnd() * 0.4 + (hard > 0.5 ? 0.42 : 0)); const t = (P.ticks[q.id] = {});
      if (q.k === 'mcq') { P.picks[q.id] = rnd() < 0.82 ? q.a : (q.a + 1) % 4; t[0] = P.picks[q.id] === q.a; return; }
      const bad = i === P.qs.length - 2, keep = bad ? 0.45 : 1.12 - hard * 0.6; q.s.forEach((r, k) => { if (r.m) t[k] = isLvl(r) ? Math.round(r.m * 0.8) : k < q.s.length * keep || (!bad && rnd() < 0.25); }); });
    P.used = sum(P.spent, (x) => x); P.ticks0 = JSON.parse(JSON.stringify(P.ticks));
  };
  const jump = async (v) => {
    turnNo++; live.go = 0; if (v === 'before') { before(); return; } if (!P) P = race || await gather(offer());
    if (v === 'sit') { if (P.sample || document.body.dataset.view !== 'sit') { P = await gather(P); sit(0); } return; }
    if (!P.sample && !P.qs.some((q) => Object.keys(P.ticks[q.id] || {}).length || (P.ink[q.id] || []).length || P.picks[q.id] != null)) pretend(); else if (document.body.dataset.view === 'sit') { finish(); if (v === 'mark') return; }
    if (v === 'mark') { P.units.forEach((u, i) => { P.seen[i] = P.sample && i < Math.ceil(P.units.length / 2); }); mark(Math.max(0, Math.min(P.units.length - 1, Math.ceil(P.units.length / 2)))); } else result();
  };

  /* ---------- buttons ---------- */
  const DO = {
    home: () => { turnNo++; before(); }, grid: async () => { if (!race) return; const my = ++turnNo; if (!calm) { document.body.classList.add('climb'); await wait(750); } document.body.classList.remove('climb'); if (my === turnNo) toGrid(); }, lights,
    watch: () => { const on = document.body.classList.toggle('watch'); W.closeAll(true); seat(on ? stage : $('.onboard'), on ? 'full' : 'small'); $(on ? '.paperup' : '.onboard').focus({ preventScroll: true }); }, calmrace: (b) => { const on = document.body.classList.toggle('calmrace'); b.textContent = on ? 'Show race' : 'Hide race'; }, shut: () => { building = false; $('#build').hidden = true; }, use: () => { building = false; $('#build').hidden = true; choose(3); },
    next: () => turn(P.u + 1), prev: () => turn(P.u - 1), finish, bare: (b) => { b.textContent = document.body.classList.toggle('bare') ? 'Show timing' : 'Hide timing'; if (document.body.classList.contains('bare')) W.close('map'); },
    flag: (b) => { const on = (P.flags[P.u] = !P.flags[P.u]); b.setAttribute('aria-pressed', on); b.textContent = on ? 'Marked to come back to' : 'Come back to this'; $$('.tower button')[P.u].classList.toggle('flagged', on); },
    more: () => { const h = $('.pad', view), q = P.qs[P.units[P.u].is[0]], n = (P.tall[q.id] = (P.tall[q.id] || LINES[P.sid](q.m)) + 12); h.style.height = n * 34 + 'px'; },
    mnext: () => { P.seen[P.u] = true; if (P.u === P.units.length - 1) result(); else mark(P.u + 1); }, mprev: () => mark(P.u - 1), remark: () => mark(0),
    all: () => { const q = P.qs[P.units[P.u].is[0]]; P.ticks[q.id] = Object.fromEntries(q.s.map((r, i) => [i, r.m ? (isLvl(r) ? r.m : true) : 0])); P.seen[P.u] = true; mark(P.u); }, none: () => { P.ticks[P.qs[P.units[P.u].is[0]].id] = {}; P.seen[P.u] = true; mark(P.u); },
    again: (b) => { const t = TOPIC[b.dataset.t]; Object.assign(own, { sid: P.sid, rank: P.rank, marks: 25, topics: [t.id], chap: t.group }); pick = 3; before(); }
  };
  document.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b || b.disabled) return; const d = b.dataset, v = document.body.dataset.view;
    if (b.id === 'left' && v === 'sit') { const h = b.classList.toggle('hid'); $('b', b).textContent = h ? 'Show' : ''; b.setAttribute('aria-label', h ? 'Show the time left' : 'Time left. Tap to hide'); clock(); }
    else if (d.jump) jump(d.jump);
    else if (d.screen) { whole = d.screen === '1'; if (drive) drive.whole(whole); $$('[data-screen]').forEach((z) => z.setAttribute('aria-pressed', z === b)); }
    else if (d.pick != null) { if (+d.pick === 3) { choose(3); build(); } else { DO.shut(); choose(+d.pick); } }
    else if (d.own) { own[d.own] = d.own === 'marks' ? +d.v : d.v; if (d.own === 'sid') { own.chap = ''; own.topics = [SUB[d.v].topics[d.v === 'maths' ? 40 : 7].id]; } build(); $(`[data-own="${d.own}"][data-v="${d.v}"]`).focus(); }
    else if (d.chap) { own.chap = d.chap; build(); }
    else if (d.top) { const i = own.topics.indexOf(d.top); if (i < 0) own.topics.push(d.top); else own.topics.splice(i, 1); build(); $(`[data-top="${d.top}"]`).focus({ preventScroll: true }); }
    else if (d.u != null) { if (v === 'mark') mark(+d.u); else turn(+d.u); }
    else if (d.win) W.toggle(d.win);
    else if (d.ink) { if (d.ink === 'undo') { const f = W.tool.last.pop(); if (f) f(); } else { W.tool.rub = d.ink === 'rub'; $$('[data-ink]').forEach((z) => { if (z.dataset.ink !== 'undo') z.setAttribute('aria-pressed', (z.dataset.ink === 'rub') === W.tool.rub); }); document.body.classList.toggle('rubbing', W.tool.rub); } }
    else if (d.opt) { P.picks[d.opt] = P.picks[d.opt] === +d.i ? undefined : +d.i; $$(`[data-opt="${d.opt}"]`).forEach((z) => { const on = P.picks[d.opt] === +z.dataset.i; z.classList.toggle('on', on); z.setAttribute('aria-pressed', on); }); clock(); }
    else if (d.tick) { const t = (P.ticks[d.tick] = P.ticks[d.tick] || {}); t[d.i] = !t[d.i]; b.setAttribute('aria-pressed', t[d.i]); remark(); }
    else if (d.step) { const q = P.qs.find((z) => z.id === d.q), t = (P.ticks[q.id] = P.ticks[q.id] || {}); t[d.i] = Math.max(0, Math.min(q.s[d.i].m, (+t[d.i] || 0) + +d.step)); b.parentNode.querySelector('output').textContent = t[d.i]; remark(); }
    else if (d.do) DO[d.do](b);
  });
  W.changed = () => $$('[data-win]').forEach((b) => b.setAttribute('aria-pressed', W.isOpen(b.dataset.win)));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') { if (building) DO.shut(); else if (document.body.classList.contains('watch')) DO.watch(); } const k = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0, v = document.body.dataset.view; if (!k || !P || /INPUT|TEXTAREA/.test(e.target.tagName)) return;
    if (document.body.classList.contains('watch')) return; if (v === 'sit' && P.units[P.u + k]) turn(P.u + k); else if (v === 'mark' && P.units[P.u + k]) mark(P.u + k);
  });
  // the drive rests while the pen is down, so ink never lags
  view.addEventListener('pointerdown', (e) => { if (drive && e.target.closest('.pad')) drive.hold = true; }, true); for (const t of ['pointerup', 'pointercancel']) addEventListener(t, () => { if (drive) drive.hold = false; }, true);
  before(); window.RACE = { jump, drive: () => drive };
})();
