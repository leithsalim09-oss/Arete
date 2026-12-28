/* The new Race sim, as a mock-up. Four states of one desk: pick a paper, sit it, mark it, see the race.
   Questions, mark schemes and the three papers were taken from the real app (export.cjs). Nothing here is saved. */
(function () {
  const esc = A.esc, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], W = window.WIN;
  const view = $('#view'), bar = $('#bar'), foot = $('#foot'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const D = window.DATA, SUB = Object.fromEntries(D.subjects.map((s) => [s.id, s])), TOPIC = {};
  D.subjects.forEach((s) => s.topics.forEach((t) => { TOPIC[t.id] = t; }));
  $('#logo svg').innerHTML = Array.from({ length: 12 }, (_, i) => `<path d="M18 1h4l-1 14h-2z" fill="currentColor" transform="rotate(${i * 30} 20 20)"/>`).join('');
  const bare = (n) => String(n).replace(/^[\d.]+ /, ''), plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const PACE = { maths: 1.2, econ: 1.5, cs: 1.65 }, RATE = { B: 1550, A: 1700, 'A*': 1900 }, passAt = (m) => Math.ceil(m * 0.75);
  const mmss = (s) => { s = Math.max(0, Math.round(s)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(s % 60).padStart(2, '0'); };
  const rk = (g) => `<span class="rk" data-g="${g}">${g}</span>`;
  const bank = {}, load = (sid) => bank[sid] || (bank[sid] = fetch('bank/' + sid + '.json').then((r) => r.json()));

  /* ---------- the covers: the same front page the app's mocks use for each board ---------- */
  const li = (l) => `<ul>${l.map((x) => `<li>${x}</li>`).join('')}</ul>`, boxes = (n) => '<i></i>'.repeat(n);
  const COVER = {
    maths: (o) => `<section class="ed-cover"><div class="edc-box"><div class="edc-check">Please check the examination details below before entering your candidate information</div>
      <div class="edc-name"><span>Candidate surname</span><span>Other names</span></div><div class="edc-nums"><div><span>Centre Number</span>${boxes(5)}</div><div><span>Candidate Number</span>${boxes(4)}</div></div>
      <div class="edc-level">Edexcel-style Level 3 GCE</div><div class="edc-title">${o.kind}</div>
      <div class="edc-row"><span>Time: ${o.mins} minutes</span><span class="edc-ref"><b>Paper<br>reference</b><span>9MA0</span></span></div>
      <div class="edc-subj"><b>Mathematics</b><b class="edc-adv">Advanced</b><span>${esc(o.name)}</span></div>
      <div class="edc-have"><div><b>You must have:</b><br>Mathematical Formulae and Statistical Tables (Green), calculator</div><div class="edc-tot"><span>Total Marks</span></div></div></div>
      <div class="edc-inst"><h3>Instructions</h3>${li(['Use <b>black</b> ink or ball-point pen.', 'Answer <b>all</b> questions and ensure that your answers to parts of questions are clearly labelled.', 'You should show sufficient working to make your methods clear. Answers without working may not gain full credit.', 'Inexact answers should be given to three significant figures unless otherwise stated.'])}
      <h3>Information</h3>${li([`There are ${o.n || 'several'} questions in this question paper. The total mark for this paper is ${o.marks}.`, 'The marks for <b>each</b> question are shown in brackets.'])}<h3>Advice</h3>${li(['Read each question carefully before you start to answer it.', 'Try to answer every question.', 'Check your answers if you have time at the end.'])}</div>
      <div class="edc-foot"><span class="edc-code">Areté</span><span class="edc-turn">Turn over ▶</span></div></section>`,
    econ: (o) => `<section class="aq-cover"><div class="aqc-board">AQA-style</div><div class="aqc-cand"><p>Please write clearly in block capitals.</p>
      <div class="aqc-nums"><span>Centre number</span><span class="aqc-boxes">${boxes(5)}</span><span>Candidate number</span><span class="aqc-boxes">${boxes(4)}</span></div>
      <div class="aqc-line"><span>Surname</span><i></i></div><div class="aqc-line"><span>Forename(s)</span><i></i></div><div class="aqc-line"><span>Candidate signature</span><i></i></div><div class="aqc-decl">I declare this is my own work.</div></div>
      <div class="aqc-level">A-level</div><div class="aqc-subj">ECONOMICS</div><div class="aqc-paper">${esc(o.name)}</div>
      <div class="aqc-when"><span>${o.kind}</span><span>Time allowed: ${o.mins} minutes</span></div>
      <div class="aqc-body"><div class="aqc-inst"><h3>Materials</h3><p>For this paper you must have:</p>${li(['a calculator.'])}<h3>Instructions</h3>${li(['Answer <b>all</b> questions.', 'Use black ink or black ball-point pen. Pencil should only be used for drawing.', 'You must answer the questions in the spaces provided.', 'Do all rough work in this answer book. Cross through any work that you do not want to be marked.'])}
      <h3>Information</h3>${li([`The maximum mark for this paper is ${o.marks}.`, 'The marks for questions are shown in brackets.', 'No deductions will be made for wrong answers.'])}</div>
      <table class="aqc-exam"><tr><th colspan="2">For Examiner’s Use</th></tr><tr><td>Section</td><td>Mark</td></tr><tr><td>A</td><td></td></tr><tr><td>B</td><td></td></tr><tr><td><b>TOTAL</b></td><td></td></tr></table></div>
      <div class="aqc-foot"><b>Areté</b><span>Turn over ▶</span></div></section>`,
    cs: (o) => `<section class="eq-cover"><div class="eqc-top"><b>GCE A LEVEL</b><span>Eduqas-style</span></div><h2>COMPUTER SCIENCE – A level<br>${esc(o.name)}</h2><p>${o.kind}</p><p>${o.mins} minutes</p>
      <div class="eqc-rest"><h3>ADDITIONAL MATERIALS</h3><p>Paper for your answers. Calculators may not be used.</p><h3>INSTRUCTIONS TO CANDIDATES</h3><p>Answer <b>all</b> questions.</p>
      <h3>INFORMATION FOR CANDIDATES</h3><p>The number of marks is given in brackets at the end of each question or part-question; you are advised to divide your time accordingly.</p><p>The total number of marks available is ${o.marks}.</p><p>You are reminded of the need for good English and orderly, clear presentation in your answers.</p></div></section>`
  };
  // got: a finished paper shows its mark in red pen
  const cover = (o, got) => `<div class="a4 a4-${o.sid}">${COVER[o.sid](o)}${got ? `<div class="redmark"><b>${got.got}</b><span>${got.of}</span></div>` : ''}</div>`;

  /* ---------- the papers on the desk ---------- */
  const EXAM = { econ: ['Economics mock', 'Tuesday 9 February'], maths: ['Maths mock', 'Wednesday 10 February'], cs: ['Computer Science mock', 'Thursday 11 February'] };
  const ready = D.offers.map((o) => ({ kind: 'Practice paper', sid: o.sid, name: bare(TOPIC[o.topic].name), rank: o.rank, marks: o.marks, mins: o.mins, n: o.ids.length, ids: o.ids, tag: 'ready' }));
  // made-up results, so the pile is not empty
  const done = [['maths', 'Trig in context', 'A', 41, 50, 58, '22 December'], ['cs', 'Hash tables', 'B', 33, 40, 61, '20 December'], ['econ', 'Fiscal policy', 'A', 26, 40, 66, '19 December'], ['maths', 'Differential equations', 'B', 37, 50, 63, '17 December'], ['econ', 'Elasticity', 'B', 31, 40, 55, '14 December']].map(([sid, name, rank, got, marks, took, day]) => ({ kind: 'Practice paper', sid, name, rank, got, marks, took, day, mins: Math.ceil(marks * PACE[sid]), sample: true }));
  const own = { sid: 'maths', rank: 'A', marks: 50, topics: ['m-1-8-7-integration-by-parts'].filter((x) => TOPIC[x]), chap: '' };
  if (!own.topics.length) own.topics = [SUB.maths.topics.find((t) => /parts/i.test(t.name)).id];
  const ownPaper = () => { const l = own.topics.map((id) => bare(TOPIC[id].name)); return { kind: 'Practice paper', sid: own.sid, rank: own.rank, marks: own.marks, mins: Math.ceil(own.marks * PACE[own.sid]), name: !l.length ? 'Pick a topic' : l.length > 3 ? l.slice(0, 2).join(', ') + ` and ${l.length - 2} more` : l.join(', ') }; };
  let at = 0, pick = 0, P = null, tick = 0;
  const items = () => [...ready.map((o) => ({ o, label: o.name })), { own: true, o: ownPaper(), label: 'Blank cover' }, { pile: true, o: done[pick], label: 'Finished' }];

  const leftText = (it) => {
    const o = it.o;
    if (it.own) {
      const s = SUB[own.sid], groups = [...new Set(s.topics.map((t) => t.group))]; if (!groups.includes(own.chap)) own.chap = (TOPIC[own.topics[0]] || {}).group || groups[0];
      const seg = (k, l) => `<div class="seg" role="group" aria-label="${k}">${l.map(([v, t]) => `<button data-own="${k}" data-v="${v}" aria-pressed="${String(own[k]) === String(v)}">${t}</button>`).join('')}</div>`;
      return `<h1>Fill in the cover</h1><div class="two">${seg('sid', D.subjects.map((z) => [z.id, z.name]))}${seg('rank', ['B', 'A', 'A*'].map((g) => [g, g]))}${seg('marks', [25, 50, 75, 100].map((m) => [m, m]))}</div>
        <div class="picker"><div class="chaps" role="group" aria-label="Chapters">${groups.map((g) => { const n = s.topics.filter((t) => t.group === g && own.topics.includes(t.id)).length; return `<button data-chap="${esc(g)}" aria-pressed="${g === own.chap}">${esc(g)}${n ? `<b>${n}</b>` : ''}</button>`; }).join('')}</div>
        <div class="tops" role="group" aria-label="Topics">${s.topics.filter((t) => t.group === own.chap).map((t) => `<button data-top="${t.id}" aria-pressed="${own.topics.includes(t.id)}"><i></i>${esc(bare(t.name))}</button>`).join('')}</div></div>
        <p class="acts"><button class="go" data-go="own"${own.topics.length ? '' : ' disabled'}>Sit it, ${o.mins} min</button><span class="soft">Pass with ${passAt(o.marks)}</span></p>`;
    }
    if (it.pile) return `<h1>Finished</h1><div class="hist">${done.map((z, i) => `<button data-pile="${i}" aria-pressed="${i === pick}"><span>${esc(z.name)}<small>${SUB[z.sid].name}, ${z.day}</small></span><b>${z.got} / ${z.marks}</b>${rk(z.rank)}<em class="${z.got >= passAt(z.marks) ? 'ok' : ''}">${z.got >= passAt(z.marks) ? 'Passed' : 'Missed'}</em></button>`).join('')}</div><p class="soft">Made-up results, for the mock-up.</p>`;
    const e = EXAM[o.sid];
    return `<h1>${esc(o.name)}</h1><p class="lead">${SUB[o.sid].name}. Picked for the ${e[0]} on ${e[1]}.</p>
      <dl class="facts"><div><dt>Grade</dt><dd>${rk(o.rank)}</dd></div><div><dt>Marks</dt><dd>${o.marks}</dd></div><div><dt>Pass with</dt><dd>${passAt(o.marks)}</dd></div><div><dt>Time</dt><dd>${o.mins} min</dd></div></dl>
      <p class="acts"><button class="go" data-go="${at}">Sit this paper</button></p>`;
  };
  const place = () => { const n = items().length; $$('.pp').forEach((el, i) => { const k = (i - at + n) % n; el.style.setProperty('--k', k); el.dataset.k = k; el.tabIndex = k ? 0 : -1; el.style.zIndex = n - k; }); const it = items()[at]; view.className = it.own ? 'own' : it.pile ? 'pile' : ''; };
  const names = () => { foot.innerHTML = `<nav class="names" aria-label="Papers">${items().map((it, i) => `<button data-at="${i}" aria-current="${i === at}">${it.pile ? `Finished <b>${done.length}</b>` : esc(it.label)}</button>`).join('')}</nav>`; };
  const deskText = () => { const y = $('.tops') && $('.tops').scrollTop; $('#say').innerHTML = leftText(items()[at]); names(); if (y && $('.tops')) $('.tops').scrollTop = y; };
  const move = (i) => { const n = items().length; at = (i + n) % n; place(); deskText(); };
  const desk = () => {
    P = null; clearInterval(tick); W.closeAll(true); state('desk'); bar.innerHTML = '<p class="crumb">Race sim</p>';
    view.innerHTML = `<section id="say"></section><section id="shelf" aria-label="Papers">${items().map((it, i) => `<button class="pp" data-pp="${i}" aria-label="${esc(it.label)}">${cover(it.o, it.pile ? { got: it.o.got, of: it.o.marks } : null)}</button>`).join('')}</section>`;
    place(); deskText();
  };
  const recover = (i) => { const it = items()[i]; $$('.pp')[i].innerHTML = cover(it.o, it.pile ? { got: it.o.got, of: it.o.marks } : null); };
  const state = (v) => { document.body.dataset.view = v; view.className = ''; scrollTo(0, 0); };

  /* ---------- putting a paper together ---------- */
  const start = async (o) => {
    const all = await load(o.sid); let qs;
    if (o.ids) qs = o.ids.map((id) => all.find((q) => q.id === id)).filter(Boolean);
    else {
      // topics take turns, each giving its question nearest the grade, until the marks are used up
      const R = RATE[o.rank], pools = own.topics.map((id) => all.filter((q) => q.t === id && q.m <= Math.max(25, o.marks * 0.6)).sort((a, b) => Math.abs(a.r - R) - Math.abs(b.r - R))); let left = o.marks; qs = [];
      for (let miss = 0, i = 0; miss < pools.length && left > 0; i++) { const l = pools[i % pools.length], k = l.findIndex((q) => q.m <= left + 1); if (k < 0) { miss++; continue; } miss = 0; const q = l.splice(k, 1)[0]; qs.push(q); left -= q.m; }
      qs.sort((a, b) => (a.k === 'mcq' ? 0 : 1) - (b.k === 'mcq' ? 0 : 1) || a.r - b.r);
    }
    if (!qs.length) return;
    let n = 1; qs = qs.map((q) => { const boxesIn = o.sid === 'econ' ? (q.h.match(/class="aq-num"/g) || [1]).length : 1, x = { ...q, n, last: n + boxesIn - 1 }; n += boxesIn; return x; });
    const marks = qs.reduce((a, q) => a + q.m, 0);
    P = { ...o, qs, marks, n: qs.length, asked: o.marks, mins: o.ids ? o.mins : Math.ceil(marks * PACE[o.sid]), u: -1, ticks: {}, picks: {}, flags: {}, ink: {}, tall: {}, spent: qs.map(() => 0), sample: false, t0: 0, used: 0 };
    // a page turn is one written question, or up to eight multiple choice
    P.units = []; qs.forEach((q, i) => { const u = P.units[P.units.length - 1]; if (q.k === 'mcq' && u && u.mcq && u.is.length < 8) u.is.push(i); else P.units.push({ mcq: q.k === 'mcq', is: [i] }); });
    sit();
  };
  // the question as the board prints it, with its number on this paper
  const two = (n) => String(n).padStart(2, '0');
  const print = (q, live) => {
    let h = q.h.replace(/>77\.</g, `>${q.n}.<`).replace(/Question 77\b/g, 'Question ' + q.n);
    if (P.sid === 'econ') { let n = q.n; h = h.replace(/<span class="aq-num" aria-label="Question \d+"><b>\d<\/b><b>\d<\/b><\/span>/g, () => { const s = two(n); return `<span class="aq-num" aria-label="Question ${n++}"><b>${s[0]}</b><b>${s[1]}</b></span>`; }); }
    if (q.k === 'mcq') { const d = document.createElement('div'); d.innerHTML = h; $$('.aq-opt', d).forEach((b, i) => { if (live) { b.disabled = false; b.removeAttribute('disabled'); b.dataset.opt = q.id; b.dataset.i = i; } const on = P.picks[q.id] === i; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); if (!live && i === q.a) b.classList.add('right'); if (!live && on && i !== q.a) b.classList.add('wrong'); }); h = d.innerHTML; }
    return h;
  };
  const qName = (q) => (P.sid === 'econ' ? (q.last > q.n ? two(q.n) + '–' + two(q.last) : two(q.n)) : String(q.n));
  const uName = (u) => (u.is.length > 1 ? `Questions ${two(P.qs[u.is[0]].n)} to ${two(P.qs[u.is[u.is.length - 1]].last)}` : 'Question ' + qName(P.qs[u.is[0]]));
  const uMarks = (u) => u.is.reduce((a, i) => a + P.qs[i].m, 0);

  /* ---------- sitting it ---------- */
  const TOOLS = { maths: ['formulae', 'calculator', 'rough'], econ: ['calculator', 'rough'], cs: ['rough'] }; // only what that exam allows
  const strip = () => `<div class="pace" role="group" aria-label="Questions">${P.units.map((u, i) => `<button data-u="${i}" style="flex:${uMarks(u)}" aria-label="${uName(u)}, ${plural(uMarks(u), 'mark')}">${u.is.length > 1 ? qName(P.qs[u.is[0]]) + '–' + two(P.qs[u.is[u.is.length - 1]].last) : qName(P.qs[u.is[0]])}</button>`).join('')}${document.body.dataset.view === 'sit' ? '<u id="should"></u>' : ''}</div>`;
  const sit = () => {
    W.closeAll(true); state('sit'); W.tool.last = [];
    bar.innerHTML = `<div class="race"><button id="left" title="Tap to hide the clock" aria-label="Time left">${mmss(P.mins * 60)}</button>${strip()}<button class="go" data-do="finish">Mark it</button></div>`;
    foot.innerHTML = `<div class="dock"><div class="tools" role="group" aria-label="Pen"><button data-ink="pen" aria-pressed="true">Pen</button><button data-ink="rub" aria-pressed="false">Rubber</button><button data-ink="undo">Undo</button></div><div class="tools" role="group" aria-label="On your desk">${TOOLS[P.sid].map((k) => `<button data-win="${k}" aria-pressed="false">${W.KINDS[k].name}</button>`).join('')}</div><p id="gap" role="status"></p><button class="plain" data-do="quit">DNF</button></div>`;
    turn(-1, true); clearInterval(tick); tick = setInterval(clock, 250);
  };
  const elapsed = () => (P.t0 ? (Date.now() - P.t0) / 1000 : 0);
  // time goes to the page that is open, shared by marks between the multiple choice on it
  const bank1 = () => { const now = Date.now(); if (P.u >= 0 && P.mark) { const u = P.units[P.u], d = (now - P.mark) / 1000, m = uMarks(u); u.is.forEach((i) => { P.spent[i] += d * P.qs[i].m / m; }); } P.mark = now; };
  const clock = () => {
    if (document.body.dataset.view !== 'sit') return; const left = P.mins * 60 - elapsed(), el = $('#left');
    if (!el.classList.contains('hid')) el.textContent = left >= 0 ? mmss(left) : '+' + mmss(-left); el.classList.toggle('late', left < 0);
    $('#should').style.left = Math.min(100, elapsed() / (P.mins * 60) * 100) + '%';
    if (P.u < 0) { $('#gap').textContent = 'The clock starts when you turn over.'; return; }
    const each = P.mins * 60 / P.marks, before = P.units.slice(0, P.u).reduce((a, u) => a + uMarks(u), 0) * each, here = uMarks(P.units[P.u]) * each, t = elapsed();
    $('#gap').innerHTML = t < before - 20 ? `<b class="up">${mmss(before - t)}</b> ahead of the pace` : t > before + here ? `<b class="dn">${mmss(t - before - here)}</b> behind the pace` : 'On pace';
  };
  const LINES = { maths: (m) => Math.max(20, m * 3), cs: (m) => Math.max(18, m * 3), econ: (m) => (m > 14 ? 60 : m > 8 ? 34 : 20) };
  const pages = (i) => {
    const u = P.units[i], last = i === P.units.length - 1, nx = `<button class="corner" data-do="next">${last ? 'Finish' : 'Turn over'} <span aria-hidden="true">▶</span></button>`;
    if (u.mcq) { const h = Math.ceil(u.is.length / 2), side = (l) => l.map((k) => print(P.qs[k], true)).join(''); return [`<div class="pg pgl qp"><div class="scr">${side(u.is.slice(0, h))}</div></div>`, `<div class="pg pgr qp"><div class="scr">${side(u.is.slice(h)) || '<p class="blank">Turn over for the next question</p>'}</div>${nx}</div>`]; }
    const q = P.qs[u.is[0]], n = P.tall[q.id] || LINES[P.sid](q.m);
    return [`<div class="pg pgl qp"><div class="scr">${print(q, true)}</div><button class="flag" data-do="flag" aria-pressed="${!!P.flags[i]}">${P.flags[i] ? 'Marked to come back to' : 'Come back to this'}</button></div>`,
      `<div class="pg pgr"><div class="scr"><div class="pad" data-q="${q.id}" style="height:${n * 34}px"></div><button class="more" data-do="more">Add more lines</button></div>${nx}</div>`];
  };
  const hang = () => { $$('.book > .pg .pad').forEach((h) => W.pad(h, P.ink, h.dataset.q)); };
  const turn = (i, first) => {
    if (!first) { bank1(); W.closeAll(); } const was = P.u; if (was === i && !first) return;
    if (i >= 0 && !P.t0) { P.t0 = P.mark = Date.now(); }
    const old = $('.book'), front = was < 0 ? $('.a4', view) : $('.book > .pgr', view), back = i > was; P.u = i;
    if (i < 0) { view.innerHTML = `<div class="closed"><div class="face">${cover(P)}</div><button class="over" data-do="next">Turn over and start the clock</button></div>`; clock(); return; }
    const [l, r] = pages(i), ghost = !calm && front ? front.cloneNode(true) : null, oldL = !calm && old ? $('.pgl', old).cloneNode(true) : null;
    if (ghost) { const a = $('canvas', front), b = $('canvas', ghost); if (a && b) { b.width = a.width; b.height = a.height; b.getContext('2d').drawImage(a, 0, 0); } }
    view.innerHTML = `<div class="book">${l}${r}</div><button class="arr back" data-do="prev" aria-label="Page back"${i ? '' : ' disabled'}><svg viewBox="0 0 24 24"><path d="M14.5 5.5 8 12l6.5 6.5"/></svg></button><button class="arr" data-do="next" aria-label="Next page"><svg viewBox="0 0 24 24"><path d="M9.5 5.5 16 12l-6.5 6.5"/></svg></button>`;
    hang();
    if (ghost && back && innerWidth > 1000) {
      const b = $('.book'), leaf = document.createElement('div'); leaf.className = 'leafturn'; const F = document.createElement('div'), K = document.createElement('div'); F.className = 'lf'; K.className = 'lb';
      if (was < 0) { const f = document.createElement('div'); f.className = 'face'; f.append(ghost); F.append(f); } else F.append(ghost); K.innerHTML = l; leaf.append(F, K); leaf.setAttribute('aria-hidden', 'true'); leaf.inert = true;
      if (oldL) { oldL.classList.add('under'); oldL.inert = true; b.append(oldL); } else b.classList.add('opening');
      b.append(leaf); const end = () => { leaf.remove(); if (oldL) oldL.remove(); b.classList.remove('opening'); }; leaf.addEventListener('animationend', end); setTimeout(end, 900);
    }
    $$('.pace button').forEach((b, k) => { b.setAttribute('aria-current', k === i); }); clock();
  };
  const finish = () => { bank1(); P.used = elapsed(); P.qs.forEach((q) => { if (q.k === 'mcq') P.ticks[q.id] = { 0: P.picks[q.id] === q.a }; }); mark(0); };

  /* ---------- marking it ---------- */
  const worth = (r, t) => (!t ? 0 : t === true ? r.m : Math.min(r.m, t));
  const got = (q) => { const t = P.ticks[q.id] || {}; if (!q.g) return Math.min(q.m, q.s.reduce((a, r, i) => a + worth(r, t[i]), 0)); let i = 0; return Math.min(q.m, q.g.reduce((a, g) => { let s = 0; for (let k = 0; k < g.n; k++) s += worth(q.s[i], t[i++]); return a + Math.min(g.w, s); }, 0)); };
  const total = () => P.qs.reduce((a, q) => a + got(q), 0);
  const isLvl = (r) => /^\d+$/.test(r.c) && r.m > 1;
  const rowsHtml = (q) => { let gi = 0, left = q.g ? q.g[0].n : 0; const t = P.ticks[q.id] || {};
    return q.s.map((r, i) => { let lab = ''; if (q.g) { while (left === 0 && gi < q.g.length - 1) left = q.g[++gi].n; if (left === q.g[gi].n && q.g.length > 1) lab = `<h3>${P.sid === 'econ' ? two(q.n + gi) : '(' + esc(r.l || q.g[gi].l) + ')'}</h3>`; left--; }
      if (!r.m) return `${lab}<p class="note">${r.h}</p>`;
      if (isLvl(r)) return `${lab}<div class="lvl"><span>${r.h}</span><div class="step"><button data-step="-1" data-q="${q.id}" data-i="${i}" aria-label="One less">−</button><output>${+t[i] || 0}</output><button data-step="1" data-q="${q.id}" data-i="${i}" aria-label="One more">+</button><small>out of ${r.m}</small></div></div>`;
      return `${lab}<button class="pt" data-tick="${q.id}" data-i="${i}" aria-pressed="${!!t[i]}"><i></i><span>${P.sid === 'maths' ? `<b>${esc(r.c.replace(/^ALT\s+/i, ''))}</b> ` : ''}${r.h}</span></button>`; }).join(''); };
  // what you wrote, and the examiner's red pen down the margin for every mark you give
  const reds = (q) => { const t = P.ticks[q.id] || {}; return q.s.map((r, i) => { const w = worth(r, t[i]); return !w ? '' : isLvl(r) ? `<span class="lv">${w}</span>` : `<span>✓${P.sid === 'maths' ? ' ' + esc(r.c.replace(/^ALT\s+/i, '')) : ''}</span>`; }).join(''); };
  const working = (q) => (P.ink[q.id] || []).length ? '<div class="pad" data-q="' + q.id + '"></div>' : P.sample && P.sid !== 'econ' ? `<div class="hand">${q.s.filter((r, i) => r.m && (P.ticks0[q.id] || {})[i]).map((r) => `<p>${r.h.replace(/ pending/, '')}</p>`).join('')}</div>` : `<p class="blank">${P.sample ? 'Your essay would be here, in your writing.' : 'You left this one blank.'}</p>`;
  const mark = (i) => {
    P.u = i; W.closeAll(true); clearInterval(tick); if (document.body.dataset.view !== 'mark') state('mark');
    const u = P.units[i], last = i === P.units.length - 1;
    bar.innerHTML = `<div class="race"><b id="left">${total()} <small>/ ${P.marks}</small></b>${strip()}<button class="go" data-do="result">See the result</button></div>`;
    foot.innerHTML = `<div class="dock"><p id="gap"></p><button class="ghost" data-do="mprev"${i ? '' : ' disabled'}>Back</button><button class="ghost" data-do="${last ? 'result' : 'mnext'}">${last ? 'See the result' : 'Next question'}</button></div>`;
    view.innerHTML = u.mcq ? `<div class="marking"><div class="pg qp one"><div class="scr">${u.is.map((k) => print(P.qs[k])).join('')}</div></div><section class="ms"><header><h2>Multiple choice</h2><b>${u.is.reduce((a, k) => a + got(P.qs[k]), 0)} / ${u.is.length}</b></header><p class="soft">Marked for you. The right answers are filled in green.</p><div class="mcl">${u.is.map((k) => { const q = P.qs[k], p = P.picks[q.id]; return `<div class="${got(q) ? 'y' : 'n'}"><b>${two(q.n)}</b><span>${p == null ? 'No answer' : 'You put ' + 'ABCD'[p]}</span><em>${got(q) ? 'Right' : 'It is ' + 'ABCD'[q.a]}</em></div>`; }).join('')}</div></section></div>`
      : (() => { const q = P.qs[u.is[0]]; return `<div class="marking"><div class="pg qp one"><div class="scr">${print(q)}<div class="ans"><div class="wk">${working(q)}</div><div class="reds" aria-hidden="true">${reds(q)}</div></div></div></div><section class="ms"><header><h2>${P.sid === 'econ' ? qName(q) : 'Question ' + q.n}</h2><b class="qgot">${got(q)} / ${q.m}</b></header><div class="rows">${rowsHtml(q)}</div><p class="acts"><button class="ghost" data-do="all">Full marks</button><button class="ghost" data-do="none">No marks</button></p></section></div>`; })();
    $$('.marking .pad').forEach((h) => { const S = P.ink[h.dataset.q], low = Math.max(...S.map((s) => Math.max(...s.map((z) => z[1])))); h.style.height = Math.max(136, low * h.clientWidth / 1000 + 24) + 'px'; W.pad(h, P.ink, h.dataset.q, true); });
    A.mountQuestionMath(view); score(); $$('.pace button').forEach((b, k) => b.setAttribute('aria-current', k === i));
  };
  const score = () => {
    const t = total(), need = passAt(P.marks) - t; $('#left').innerHTML = `${t} <small>/ ${P.marks}</small>`; $('#gap').innerHTML = need > 0 ? `<b>${need}</b> more to pass at grade ${P.rank}` : `<b class="up">Passed</b> at grade ${P.rank}`;
    $$('.pace button').forEach((b, i) => { const u = P.units[i], g = u.is.reduce((a, k) => a + got(P.qs[k]), 0); b.style.setProperty('--f', g / uMarks(u) * 100 + '%'); });
  };
  const remark = () => { const q = P.qs[P.units[P.u].is[0]]; $('.qgot').textContent = `${got(q)} / ${q.m}`; $('.reds').innerHTML = reds(q); score(); };

  /* ---------- the race: how far ahead of or behind the pace you were, all the way through ---------- */
  const result = () => {
    W.closeAll(true); clearInterval(tick); const t = total(), ok = t >= passAt(P.marks), each = P.mins * 60 / P.marks; state('result');
    let used = 0, due = 0; const pts = [{ x: 0, y: 0 }].concat(P.units.map((u) => { const s = u.is.reduce((a, i) => a + P.spent[i], 0), m = uMarks(u); used += s; due += m * each; return { u, s, m, a: m * each, x: used, y: due - used, g: u.is.reduce((a, i) => a + got(P.qs[i]), 0) }; }));
    const real = pts.slice(1), over = real.slice().sort((a, b) => (b.s - b.a) - (a.s - a.a))[0], lost = real.slice().sort((a, b) => (b.m - b.g) - (a.m - a.g))[0], end = pts[pts.length - 1].y;
    if (!P.filed) { P.filed = { kind: P.kind, sid: P.sid, name: P.name, rank: P.rank, marks: P.marks, mins: P.mins, day: 'today' }; done.unshift(P.filed); pick = 0; } P.filed.got = t;
    bar.innerHTML = '<p class="crumb">Race sim</p>'; foot.innerHTML = '';
    const slow = over.s - over.a > 30, say = [ok ? '' : `You needed ${passAt(P.marks) - t} more.`, lost.m > lost.g ? `${uName(lost.u)} cost the most, ${plural(lost.m - lost.g, 'mark')}.` : 'You dropped nothing.', slow ? `${uName(over.u) === uName(lost.u) ? 'It' : uName(over.u)} also ran ${mmss(over.s - over.a)} over.`.replace(/^(?!It)(.*) also/, '$1') : ''].filter(Boolean).join(' ');
    view.innerHTML = `<section class="rcover">${cover(P, { got: t, of: P.marks })}</section><section class="rsay"><h1>${ok ? `Passed at grade ${P.rank}` : `Not grade ${P.rank} yet`}</h1><p class="lead">${say}</p>
      <figure class="trace"><figcaption><h2>${Math.abs(end) < 30 ? 'You finished on the pace' : `You finished ${mmss(Math.abs(end))} ${end > 0 ? 'ahead of' : 'behind'} the pace`}</h2><p id="read" role="status"></p></figcaption><div class="plot"><svg role="img" aria-label="Your gap to the pace after each question"></svg></div></figure>
      <p class="acts"><button class="go" data-do="desk">Put it on the pile</button><button class="ghost" data-do="remark">Look at the marking</button></p></section>`;
    const svg = $('.trace svg'), read = $('#read'); let sel = real.indexOf(slow ? over : lost);
    const say2 = () => { const p = real[sel]; read.innerHTML = `<b>${uName(p.u)}</b> ${mmss(p.s)} used, ${mmss(p.a)} allowed, ${p.g} of ${p.m}`; };
    const draw = () => {
      if (!P || !svg.isConnected) return;
      const w = svg.clientWidth, h = svg.clientHeight, L = 58, R = 26, T = 26, B = 34, mx = Math.max(used, 1), top = Math.max(60, ...pts.map((p) => p.y)) * 1.15, bot = Math.min(-60, ...pts.map((p) => p.y)) * 1.15, X = (v) => L + v / mx * (w - L - R), Y = (v) => T + (top - v) / (top - bot) * (h - T - B), y0 = Y(0);
      const path = pts.map((p, i) => (i ? 'L' : 'M') + X(p.x).toFixed(1) + ' ' + Y(p.y).toFixed(1)).join(''), many = real.length > 12;
      svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
      svg.innerHTML = `<defs><clipPath id="cu"><rect x="0" y="0" width="${w}" height="${y0}"/></clipPath><clipPath id="cd"><rect x="0" y="${y0}" width="${w}" height="${h}"/></clipPath></defs>
        <path d="${path}L${X(mx)} ${y0}L${L} ${y0}Z" class="fu" clip-path="url(#cu)"/><path d="${path}L${X(mx)} ${y0}L${L} ${y0}Z" class="fd" clip-path="url(#cd)"/>
        <line x1="${L}" x2="${w - R}" y1="${y0}" y2="${y0}" class="base"/><text x="0" y="${y0 + 5}">Pace</text>${y0 - T > 34 ? `<text x="0" y="${T + 4}">Ahead</text>` : ''}${h - B - y0 > 34 ? `<text x="0" y="${h - B}">Behind</text>` : ''}<path d="${path}" class="ln"/>
        ${real.map((p, i) => { const x = X(p.x), y = Y(p.y), x1 = X(pts[i].x); return `<g data-k="${i}" class="${i === sel ? 'on' : ''}"><rect x="${x1}" y="0" width="${Math.max(1, x - x1)}" height="${h}"/><circle cx="${x}" cy="${y}" r="${i === sel ? 7 : 5}"/>${many && i % 2 && i !== sel ? '' : `<text x="${(x + x1) / 2}" y="${h - 8}" text-anchor="middle">${qName(P.qs[p.u.is[0]])}</text>`}</g>`; }).join('')}`;
      $$('g', svg).forEach((g) => { g.onpointerenter = g.onclick = () => { if (sel === +g.dataset.k) return; sel = +g.dataset.k; $$('g', svg).forEach((z) => { const on = z === g; z.classList.toggle('on', on); $('circle', z).setAttribute('r', on ? 7 : 5); }); say2(); }; });
    };
    say2(); draw(); new ResizeObserver(draw).observe(svg);
  };

  /* ---------- a paper already written, to look at marking and the result without sitting one ---------- */
  const pretend = () => {
    let s = 11; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647, each = P.mins * 60 / P.marks; P.sample = true; P.t0 = P.t0 || Date.now();
    P.qs.forEach((q, i) => { const hard = i / P.qs.length; P.spent[i] = q.m * each * (0.62 + rnd() * 0.5 + (hard > 0.4 ? 0.62 : 0)); const t = (P.ticks[q.id] = {});
      if (q.k === 'mcq') { P.picks[q.id] = rnd() < 0.78 ? q.a : (q.a + 1) % 4; t[0] = P.picks[q.id] === q.a; return; }
      const keep = 1 - hard * 0.75; q.s.forEach((r, k) => { if (!r.m) return; t[k] = isLvl(r) ? Math.round(r.m * 0.68) : k < q.s.length * keep || rnd() < 0.3; }); });
    P.used = P.spent.reduce((a, b) => a + b, 0); P.ticks0 = JSON.parse(JSON.stringify(P.ticks));
  };
  const jump = async (v) => { if (v === 'desk') { desk(); return; } if (!P) await start(items()[at].pile || !items()[at].o.name || (items()[at].own && !own.topics.length) ? ready[1] : items()[at].o); if (v === 'sit') { if (document.body.dataset.view !== 'sit') sit(); turn(0); return; } if (!P.sample && !P.qs.some((q) => P.ticks[q.id])) pretend(); if (v === 'mark') { const k = P.units.findIndex((u) => !u.mcq); mark(Math.max(0, k)); } else result(); };

  /* ---------- buttons ---------- */
  const DO = {
    next: () => { if (P.u === P.units.length - 1) finish(); else turn(P.u + 1); }, prev: () => turn(P.u - 1), finish, quit: () => desk(), desk: () => { at = items().length - 1; desk(); },
    flag: () => { const i = P.u, b = $('.flag'), on = (P.flags[i] = !P.flags[i]); b.setAttribute('aria-pressed', on); b.textContent = on ? 'Marked to come back to' : 'Come back to this'; $$('.pace button')[i].classList.toggle('flagged', on); },
    more: () => { const h = $('.book > .pgr .pad'), q = P.qs[P.units[P.u].is[0]], n = (P.tall[q.id] = (P.tall[q.id] || LINES[P.sid](q.m)) + 12); h.style.height = n * 34 + 'px'; },
    mnext: () => mark(P.u + 1), mprev: () => mark(P.u - 1), result, remark: () => mark(0),
    all: () => { const q = P.qs[P.units[P.u].is[0]]; P.ticks[q.id] = Object.fromEntries(q.s.map((r, i) => [i, r.m ? (isLvl(r) ? r.m : true) : 0])); mark(P.u); }, none: () => { P.ticks[P.qs[P.units[P.u].is[0]].id] = {}; mark(P.u); }
  };
  document.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b || b.disabled) return; const d = b.dataset;
    if (b.id === 'logo') desk();
    else if (b.id === 'left' && document.body.dataset.view === 'sit') { b.classList.toggle('hid'); if (b.classList.contains('hid')) b.textContent = 'Clock'; clock(); }
    else if (d.jump) jump(d.jump);
    else if (d.pp != null) { if (+d.pp === at) { const it = items()[at]; if (!it.pile && it.o.name !== 'Pick a topic') start(it.o); } else move(+d.pp); }
    else if (d.at != null) move(+d.at);
    else if (d.go != null) start(items()[at].o);
    else if (d.own) { own[d.own] = d.own === 'marks' ? +d.v : d.v; if (d.own === 'sid') { own.chap = ''; own.topics = [SUB[d.v].topics[d.v === 'maths' ? 40 : 7].id]; } deskText(); recover(3); const n = $(`[data-own="${d.own}"][data-v="${d.v}"]`); if (n) n.focus(); }
    else if (d.chap) { own.chap = d.chap; deskText(); }
    else if (d.top) { const i = own.topics.indexOf(d.top); if (i < 0) own.topics.push(d.top); else own.topics.splice(i, 1); deskText(); recover(3); const n = $(`[data-top="${d.top}"]`); if (n) n.focus({ preventScroll: true }); }
    else if (d.pile != null) { pick = +d.pile; deskText(); recover(4); }
    else if (d.u != null) { if (document.body.dataset.view === 'mark') mark(+d.u); else turn(+d.u); }
    else if (d.win) W.toggle(d.win);
    else if (d.ink) { if (d.ink === 'undo') { const f = W.tool.last.pop(); if (f) f(); } else { W.tool.rub = d.ink === 'rub'; $$('[data-ink]').forEach((z) => { if (z.dataset.ink !== 'undo') z.setAttribute('aria-pressed', (z.dataset.ink === 'rub') === W.tool.rub); }); document.body.classList.toggle('rubbing', W.tool.rub); } }
    else if (d.opt) { P.picks[d.opt] = P.picks[d.opt] === +d.i ? undefined : +d.i; $$(`[data-opt="${d.opt}"]`).forEach((z) => { const on = P.picks[d.opt] === +z.dataset.i; z.classList.toggle('on', on); z.setAttribute('aria-pressed', on); }); }
    else if (d.tick) { const t = (P.ticks[d.tick] = P.ticks[d.tick] || {}); t[d.i] = !t[d.i]; b.setAttribute('aria-pressed', t[d.i]); remark(); }
    else if (d.step) { const q = P.qs.find((z) => z.id === d.q), t = (P.ticks[q.id] = P.ticks[q.id] || {}); t[d.i] = Math.max(0, Math.min(q.s[d.i].m, (+t[d.i] || 0) + +d.step)); b.parentNode.querySelector('output').textContent = t[d.i]; remark(); }
    else if (d.do) DO[d.do]();
  });
  W.changed = () => $$('[data-win]').forEach((b) => b.setAttribute('aria-pressed', W.isOpen(b.dataset.win)));
  document.addEventListener('keydown', (e) => {
    const k = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0, v = document.body.dataset.view; if (!k || /INPUT|TEXTAREA/.test(e.target.tagName)) return;
    if (v === 'desk') move(at + k); else if (v === 'sit' && P.u + k >= 0 && P.u + k < P.units.length) turn(P.u + k); else if (v === 'mark' && P.units[P.u + k]) mark(P.u + k);
  });
  document.body.insertAdjacentHTML('beforeend', `<nav id="jump" aria-label="Jump around the mock-up"><span>Mock-up</span>${[['desk', 'Desk'], ['sit', 'Sitting'], ['mark', 'Marking'], ['result', 'Result']].map(([v, t]) => `<button data-jump="${v}">${t}</button>`).join('')}</nav>`);
  desk(); load('maths'); window.RACE = { jump, move, turn: (i) => turn(i) };
})();
