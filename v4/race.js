/* Race sim: papers that are ready to sit, one you build yourself, the paper with room to write on it, then the mark
   scheme beside your own working. Picking questions, timing, marking and ratings are papers.js; this only draws. */
(function () {
  const A = window.A, V = A.v4, esc = A.esc, $ = V.$, $$ = V.$$;
  const old = { pick: A.routes.papers, sit: A.routes['papers/sit'] };
  A.routes['papers/build'] = old.pick; // the full picker: sub-topics, sources, prompts for more questions

  const P = () => A.paperInProgress();
  const tids = (p) => (p.topicIds && p.topicIds.length ? p.topicIds : [p.topicId]);
  const qsOf = (p) => p.ids.map(A.paperQById).filter(Boolean);
  const pace = (sid) => (A.PAPER_PACE[sid] || 1.2) * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100);
  const mins = (ms) => Math.round(ms / 60000);
  const desk = `<div class="bg" id="desk"><img src="${V.img('desk')}" alt=""></div>`;
  const pc = (z) => (z.marks ? Math.round(z.got / z.marks * 100) : 0);
  const nameOf = (p) => V.paperName(p);

  /* ---------- the papers on the desk ---------- */
  // each card is the front of the real paper for that subject (exam-covers.js), dated today
  const plain = (o) => `<div class="cover"><span class="nm">Name</span><h3>${esc(o.subject)}</h3><h4>${esc(o.name)}</h4><div class="bx"><span>Time<b>${o.mins} min</b></span><span>Total marks<b>${o.marks}</b></span></div><ul><li>Answer all questions.</li><li>Show your working.</li></ul><div class="ft"><span>${esc(o.code || '')}</span><span>Areté practice paper</span></div></div>`; // a subject Leith added himself has no real paper to copy
  const cover = (o) => A.examCover(Object.assign({ sid: o.sid, topicIds: o.topicIds || [], topic: o.name, mins: o.mins, marks: o.marks, card: true }, o.front)) || plain(o);
  // the paper in progress is a card with two buttons in it, so it can also be thrown away; the others are one big button
  const offer = (o) => { const t = o.bin ? 'div' : 'button'; return `<${t} class="panel offer" data-act="${o.act}" ${o.data} style="--c:${A.color(o.sid)}">${o.pic || cover(o)}<span class="tx"><span class="mono">${esc(o.tag)}</span><h2>${esc(o.name)}</h2><p>${esc(o.why)}</p>${o.bin ? `<span class="two"><button class="go" data-act="${o.act}">${esc(o.go)}</button><button class="ghost" data-act="v4drop">DNF</button></span>` : `<span class="go">${esc(o.go)}</span>`}</span></${t}>`; };
  V.offer = offer; // the unseen papers' page (unseen.js) uses the same cards
  const offers = () => {
    const out = [], run = P(), S = (id) => (A.subject(id) || {}).name || '';
    if (run) { const left = mins(run.start + run.limit - Date.now()); out.push({ pic: A.paperCover(run, { card: true, n: run.ids.length }), act: 'v4carry', bin: true, data: '', sid: run.subjectId, subject: S(run.subjectId), name: nameOf(run), mins: mins(run.limit), marks: run.marks, tag: S(run.subjectId) + (run.rank ? ', grade ' + run.rank : ''), why: run.phase === 'mark' ? 'You have finished this one. It is waiting to be marked.' : left > 0 ? `${V.plural(left, 'minute')} left on the clock.` : 'The time has run out, but you can still finish it.', go: run.phase === 'mark' ? 'Mark it' : 'Carry on' }); }
    const sp = A.sprint.all().find((s) => A.sprint.isOpen(s));
    if (sp && !(run && run.sprintId === sp.id)) { const t = A.sprint.title(sp).split('. '); out.push({ act: 'spSit', data: `data-id="${esc(sp.id)}"`, sid: sp.subjectId, subject: S(sp.subjectId), name: t[0], topicIds: ((A.state.exams || []).find((e) => e.id === sp.examId) || {}).topicIds, mins: Math.round(sp.marks * pace(sp.subjectId)), marks: sp.marks, tag: S(sp.subjectId) + ' sprint, open now', why: 'Scores championship points against the grid.', go: 'Start the sprint' }); }
    // the topic holding each subject back the most, next exam first
    A.focusExams().map((e) => e.subjectId).filter((s, i, a) => a.indexOf(s) === i).forEach((sid) => {
      if (out.length > 2) return;
      const e = V.examFor(sid), m = (sid === 'econ' ? [40, 25, 15] : [40, 25, 20]).find((k) => V.weakest(e, k).length && (sid !== 'econ' || V.mkHas(sid, V.weakest(e, k)[0], k))), id = m && V.weakest(e, m)[0]; if (!id) return;
      const g = A.topicGrade(id), up = A.nextPaperGrade([id]), next = up === 'S' && A.parts.partly(id) ? 'A*' : up; // half a topic gets no S paper (V.drill)
      out.push({ act: 'v4offer', data: `data-s="${sid}" data-t="${esc(id)}" data-m="${m}"`, sid, subject: S(sid), topicIds: [id], name: V.tname(id), mins: Math.ceil(m * pace(sid)), marks: m, tag: `${S(sid)}, grade ${next}`, why: g ? `Your weakest topic for the ${e.name}. ${g.next ? `It fills your bar to ${g.next}.` : 'Keep it warm.'}` : `Not started yet, and the ${e.name} needs it.`, go: `Sit it, ${Math.ceil(m * pace(sid))} min` });
    });
    return out;
  };
  const home = (p) => (A.unseen.is(p) ? '#/unseen' : p.shape ? '#/test?subject=' + p.subjectId : '#/papers/list'); // where a paper was picked
  A.acts.v4carry = () => { const p = P(); if (p) location.hash = V.paperHash(p); };
  A.acts.v4offer = (el) => V.drill(el.dataset.s, el.dataset.t, +el.dataset.m, 'next');
  A.acts.v4start = () => { if (!P() || confirm('A paper is already running. Throw it away and start this one?')) A.acts.pStart(); };
  // a paper that is not handed in lives only on this device: throwing it away takes its writing too, and nothing is marked or
  // rated. Its questions still rest for 14 days (paperAt, set at the start), so the next paper is a different one. A sprint stays booked.
  A.acts.v4drop = () => {
    const p = P(); if (!p || !confirm(`DNF this paper on ${nameOf(p)}? The paper and your writing go for good, and it won't count towards anything.`)) return;
    A.ui.paper = null; A.paperKeep(); V.dropBook('paper:' + p.start); A.toast('DNF. Paper gone');
    if (/^(papers\/(list|results)|unseen)$/.test(A.parseRoute().key)) A.render(); else location.replace(home(p));
  };
  A.acts.pDrop = A.acts.v4drop; // the full picker's button does the same

  /* ---------- build your own ---------- */
  let chap = '';
  const seg = (k, l, cur) => `<div class="seg" role="group" aria-label="${k}">${l.map(([v, t]) => `<button data-act="pSel" data-k="${k}" data-v="${v}" aria-pressed="${String(v) === String(cur)}">${esc(String(t))}</button>`).join('')}</div>`;
  const build = () => {
    const x = A.paperSel(), s = A.subject(x.subject), plan = A.paperShow(x);
    const groups = []; s.topics.forEach((t) => { const n = t.group || 'Topics', g = groups.find((z) => z[0] === n); if (g) g[1].push(t); else groups.push([n, [t]]); });
    const inG = (g) => g[1].filter((t) => x.topics.includes(t.id)).length;
    if (!groups.some((g) => g[0] === chap)) chap = (groups.find(inG) || groups[0])[0];
    const cur = groups.find((g) => g[0] === chap), ids = Object.keys(plan.topicsIn), rank = plan.rank, sizes = A.PAPER_SIZES.map((m) => [m, m]); if (!A.PAPER_SIZES.includes(x.marks)) sizes.push([x.marks, x.marks]);
    const note = !plan.qs.length ? 'No exam questions for this pick yet.' : plan.marks < x.marks - 3 ? `The bank only has enough for ${plan.marks} marks here.` : plan.R && plan.on < plan.marks - 2 && !plan.sCover ? `${plan.on} of these marks are at grade ${rank}. The nearest questions fill the rest.` : '';
    return `<div class="phead"><h2>Build your own</h2><p class="mono">${plan.marks} marks, ${plan.minutes} min${rank ? `, pass at ${Math.ceil(plan.marks * A.passMark(rank) / 100)}` : ''}</p></div>
      <div class="rowf"><fieldset><legend>Subject</legend>${seg('subject', V.subjects().map((z) => [z.id, z.name]), x.subject)}</fieldset><fieldset><legend>Grade</legend>${seg('grade', [['next', 'Next up']].concat(A.PAPER_GRADES.slice().reverse().map((g) => [g, g])), x.grade)}</fieldset><fieldset><legend>Marks</legend>${seg('marks', sizes, x.marks)}</fieldset></div>
      ${groups.length > 1 ? `<div class="chaps" role="group" aria-label="Chapters">${groups.map((g) => `<button data-act="v4chap" data-g="${esc(g[0])}" aria-pressed="${g[0] === chap}">${esc(g[0])}${inG(g) ? `<b>${inG(g)}</b>` : ''}</button>`).join('')}</div>` : ''}
      <div class="chips" role="group" aria-label="Topics">${cur[1].map((t) => `<button data-act="pTopic" data-g="${esc(chap)}" data-v="${esc(t.id)}" aria-pressed="${x.topics.includes(t.id)}">${esc(V.bare(t.name))}</button>`).join('')}${cur[1].length > 1 ? `<button class="all" data-act="pChapter" data-g="${esc(chap)}">${inG(cur) === cur[1].length ? 'Take them all out' : 'All of them'}</button>` : ''}</div>
      ${ids.length ? `<div><p class="soft" style="padding-bottom:8px">How the marks fall</p><div class="strip" style="--c:${s.color}">${ids.map((id, i) => `<div style="flex:${plan.topicsIn[id]};--n:${Math.min(i, 8)}" title="${esc(V.tname(id))}"><b>${plan.topicsIn[id]}</b><span>${esc(V.tname(id))}</span></div>`).join('')}</div></div>` : ''}
      <p class="acts"><button class="go" data-act="v4start"${plan.qs.length ? '' : ' disabled'}>Start the paper</button><a class="ghost" href="#/papers/build">More options</a>${note ? `<span class="soft">${esc(note)}</span>` : ''}</p>`;
  };
  A.acts.v4chap = (el) => { chap = el.dataset.g; $('#own').innerHTML = build(); const b = $$('.chaps button').find((z) => z.dataset.g === chap); if (b) b.focus(); };
  // picking something redraws only this panel, so the page stays where it is
  ['pSel', 'pTopic', 'pChapter'].forEach((k) => {
    const f = A.acts[k];
    A.acts[k] = (el, e) => {
      if (A.parseRoute().key !== 'papers/list') { f(el, e); return; }
      const draw = A.render, d = Object.assign({}, el.dataset);
      if (d.k === 'subject') chap = '';
      A.render = () => {}; try { f(el, e); } finally { A.render = draw; }
      $('#own').innerHTML = build();
      const b = $$('#own button').find((z) => z.dataset.act === d.act && z.dataset.v === d.v && z.dataset.k === d.k && z.dataset.g === d.g); if (b) b.focus({ preventScroll: true });
    };
  });
  const history4 = () => {
    const l = (A.state.papers || []).filter((z) => z.shape !== 'round').sort((a, b) => b.ts - a.ts); if (!l.length) return ''; if (V.canSim) return '<p class="acts" style="margin-top:16px"><a class="ghost" href="#/papers/results">Papers and results</a></p>';
    return `<section class="panel hist"><h2>Your race sims</h2>${l.slice(0, 10).map((z) => `<a class="stat" href="#/papers/result?id=${encodeURIComponent(z.id)}"><span>${esc(nameOf(z))}</span><span class="dt">${V.date(A.dayKey(z.ts), { day: 'numeric', month: 'long' })}</span><span>${z.got} / ${z.marks}</span>${V.rk(z.earned || (z.rank ? A.paperEarned(z.rank, pc(z)) : ''))}</a>`).join('')}</section>`;
  };
  A.routes['papers/list'] = {
    render() {
      return `${desk}<div class="head"><h1>Papers. <i>Sit one without the race.</i></h1></div><div class="shelf">${offers().map(offer).join('')}</div><section class="panel own" id="own">${build()}</section>${history4()}`;
    }
  };

  /* ---------- sitting it ---------- */
  const none = `${desk}<div class="head"><h1>No paper <i>running.</i></h1></div><p class="acts"><a class="go" href="#/papers">Open the Race sim</a></p>`;
  // an Economics paper is numbered like AQA's, one number a part (aqa-sheet.js), so the strip shows its first number
  const numOf = (p, qs) => { const pl = A.paperPlanInfo(p, qs); return (i) => (pl ? A.aqa.numLabel(pl[i]).split('–')[0] : String(i + 1)); };
  const strip = (p, qs) => { const n = numOf(p, qs); return qs.map((q, i) => (p.phase === 'sit' && !A.unseen.answering(p, q) ? '' : `<button data-act="v4to" data-i="${i}" style="flex:${A.qMarks(q)}" aria-label="Question ${n(i)}, ${V.plural(A.qMarks(q), 'mark')}">${p.subjectId === 'econ' && A.qMarks(q) < 2 ? '' : n(i)}</button>`)).join(''); };
  const BIN = '<button class="plain binb" data-act="v4drop">DNF</button>';
  const sitBar = (p, qs) => `<div class="panel sit"><span class="t" id="left" role="timer"></span><div class="pace">${strip(p, qs)}<u id="should" title="Where you should be by now"></u></div>${V.TOOLS}<span class="sitr">${V.views([['page', 'Full page'], ['split', 'Split view']])}${BIN}<button class="go" data-act="pFinish">Mark it</button></span></div>`;
  // split view: each question beside its writing space, the question kept in view while you write down the page. Otherwise the whole paper is
  // one big page to zoom and move (v4/big.js). The buttons are in v4/quali.js (v4view)
  const splitOn = () => V.view() === 'split';
  // where you can write on a question: its whole sheet, or its own column when the writing space is beside it
  V.overOn = (leaf) => { const a = leaf && (leaf.matches('article') ? leaf : $('article', leaf)); return a && (splitOn() && $('.psi', a) || a); };
  A.acts.v4to = (el) => { const q = $$('[data-leaf]')[+el.dataset.i]; if (q) q.scrollIntoView({ behavior: V.calm ? 'auto' : 'smooth', block: 'start' }); };
  const lines = (q) => { const m = A.qMarks(q); return q.subjectId === 'maths' ? Math.min(26, m * 2 + 3) : m > 9 ? 26 : m * 2 + 2; };
  // in a booklet the writing space also runs on to the foot of the page (.xp in sheet.css)
  const padHtml = (q, page) => `<div class="pad" data-q="${esc(q.id)}" style="height:${(page ? Math.min(10, lines(q)) : lines(q)) * 34}px"></div><button class="more" data-act="v4taller">Add more lines</button>`;
  // a diagram drawn for the dark app is turned black on white, like the paper
  V.question = (q, n, info) => (q.diagram && q.diagram.type !== 'svg' && q.subjectId !== 'maths' && q.subjectId !== 'econ' && !(info && info.paper) ? A.paperQ(q, n).replace('<figure class="dia">', '<figure class="dia ed-dark">') : A.paperQ(q, n, info));
  const clock = (p) => {
    const el = $('#left'); if (!el) return; const used = (Date.now() - p.start) / 1000, all = p.limit / 1000, left = all - used;
    el.textContent = left >= 0 ? V.mmss(left) : '+' + V.mmss(-left); el.classList.toggle('late', left < 0);
    $('#should').style.left = Math.min(100, used / all * 100) + '%';
  };
  A.routes['papers/sit'] = {
    render() {
      const p = P(); if (!p) return none;
      if (p.phase === 'mark') { location.replace('#/papers/mark'); return ''; }
      const qs = qsOf(p), end = '<div class="endbar"><button class="go" data-act="pFinish">Finish and mark it</button><a class="ghost" href="#/papers/list">Leave, the clock keeps running</a><button class="ghost bine" data-act="v4drop">DNF</button></div>';
      // the real booklet (Edexcel for Maths, AQA for Economics, Eduqas for Computer Science), exactly as papers.js sets it, with the
      // writing space where its printed lines go: one pad at the end of each question, none for multiple choice
      const d = document.createElement('div'); d.innerHTML = old.sit.render({});
      const w = $('.ed-wrap', d); if (!w) return V.laid(desk, sitBar(p, qs), `<div class="sheets pgrid${splitOn() ? ' split' : ''}">${qs.map((q, i) => `<div class="leaf" data-leaf="${i}"><article class="paper psh"><div class="psq"><div class="psi">${V.question(q, i + 1)}</div></div><div class="psw">${padHtml(q)}</div></article></div>`).join('')}</div>${end}`); // a subject he added himself
      $$('.ed-question', w).forEach((a, i) => {
        a.dataset.leaf = i; const ls = $$('.ed-lines', a), pad = `<div class="padbox">${A.unseen.pick(p, qs[i]) || padHtml(qs[i], true)}</div>`;
        if (ls.length) ls[ls.length - 1].insertAdjacentHTML('afterend', pad); else if (qs[i].type !== 'mcq') a.insertAdjacentHTML('beforeend', pad);
        ls.forEach((l) => l.remove());
        const box = $(':scope > .padbox', a); if (!box) return;
        // split view: everything but the writing (stem, extracts, parts) goes in the left column
        const L = document.createElement('div'), Rt = document.createElement('div'); L.className = 'psq'; Rt.className = 'psw';
        [...a.childNodes].forEach((n) => { if (n !== box) L.append(n); }); Rt.append(box); const sum = $(':scope > .ed-total', L); if (sum) Rt.append(sum); const I = document.createElement('div'); I.className = 'psi'; I.append(...L.childNodes); L.append(I); a.append(L, Rt); a.classList.add('psh'); // "(Total for Question 1 is 4 marks)" is printed under the lines
      });
      w.classList.add('pgrid'); if (splitOn()) w.classList.add('split');
      const t = $('.ed-toggle', w); if (t) t.closest('label').remove();
      return V.laid(desk, sitBar(p, qs), w.outerHTML + end);
    },
    mount() {
      const p = P(); if (!p || p.phase === 'mark') return;
      V.bigIn();
      clock(p); A.ui.intervals.push(setInterval(() => clock(p), 500)); V.tools();
      V.loadBook('paper:' + p.start).then((b) => { if (P() === p) { $$('.pad[data-q]').forEach((h) => V.pad(h, b, h.dataset.q)); qsOf(p).forEach((q, i) => V.over(V.overOn($(`[data-leaf="${i}"]`)), b, q.id)); } });
    }
  };

  /* ---------- marking it: your page on the left, its mark scheme on the right ---------- */
  const got = (p, q) => A.earned(q, p.ticks[q.id] || {});
  const total = (p, qs) => qs.reduce((a, q) => a + got(p, q), 0);
  const scheme = (p, q, i, info) => `<div class="phead"><h2>Question ${info ? A.aqa.numLabel(info) : i + 1}</h2><b class="mono">${got(p, q)} / ${A.qMarks(q)}</b></div><div class="pts">${A.qSchemeRows(q, p.ticks[q.id] || {}, 'pTick', ` data-q="${esc(q.id)}"`, info && A.aqa.schemeFix(info))}</div>${q.explanation ? `<details><summary>What to include</summary><div>${A.questionMath(q.explanation, q.subjectId)}</div></details>` : ''}<p class="acts"><button class="ghost" data-act="pAll" data-q="${esc(q.id)}">Full marks</button><button class="ghost" data-act="pNone" data-q="${esc(q.id)}">No marks</button><button class="ghost" data-act="v4copy" data-q="${esc(q.id)}">Copy page</button></p>`;
  A.routes['papers/mark'] = {
    render() {
      const p = P(); if (!p) return none;
      if (p.phase !== 'mark') { location.replace('#/papers/sit'); return ''; }
      const qs = qsOf(p), pl = A.paperPlanInfo(p, qs) || [];
      return `${desk}<div class="marking"><div class="panel sit"><span class="t" id="left">${total(p, qs)} / ${p.marks}</span><div class="pace">${strip(p, qs)}</div><span class="sitr">${BIN}<button class="go" data-act="pSubmit">See your grade</button></span></div>
        <div class="sheets">${qs.map((q, i) => `<div class="leaf" data-leaf="${i}"><article class="paper${p.subjectId === 'econ' ? ' aq-paper' : p.subjectId === 'cs' ? ' eq-paper' : ''}">${V.question(q, i + 1, pl[i] || { paper: true })}<div class="pad" data-q="${esc(q.id)}" hidden></div></article><section class="panel msc" data-ms="${esc(q.id)}">${scheme(p, q, i, pl[i])}</section></div>`).join('')}</div><div class="endbar"><button class="go" data-act="pSubmit">See your grade</button></div></div>`;
    },
    mount() {
      const p = P(); if (!p || p.phase !== 'mark') return; pips(p);
      V.loadBook('paper:' + p.start).then((b) => {
        if (P() !== p) return; $$('.leaf > .paper').forEach((h) => V.over(h, b, $('.pad', h).dataset.q, { read: true }));
        $$('.pad[data-q]').forEach((h) => {
          const S = b.pads[h.dataset.q]; if (!S || !S.length) return;
          // only as tall as what you wrote
          h.hidden = false; const z = h.clientWidth / 1000, low = Math.max(...S.map((s) => Math.max(...s.map((q) => q[1])))); const tall = b.tall[h.dataset.q]; delete b.tall[h.dataset.q];
          h.style.height = Math.max(136, Math.ceil((low * z + 24) / 34) * 34) + 'px'; V.pad(h, b, h.dataset.q, { read: true }); if (tall) b.tall[h.dataset.q] = tall;
        });
      });
    }
  };
  const pips = (p) => $$('.pace button').forEach((b, i) => { const q = qsOf(p)[i], g = got(p, q); b.classList.toggle('done', g >= A.qMarks(q)); b.classList.toggle('part', g > 0 && g < A.qMarks(q)); });
  // one question is redrawn, not the page
  const redraw = (id, k) => {
    const p = P(), qs = qsOf(p), i = qs.findIndex((q) => q.id === id), box = $$('[data-ms]').find((b) => b.dataset.ms === id); if (!box) return;
    const was = $('details', box), show = was && was.open, pl = A.paperPlanInfo(p, qs); box.innerHTML = scheme(p, qs[i], i, pl && pl[i]); if (show) $('details', box).open = true;
    A.mountQuestionMath(box); $('#left').textContent = total(p, qs) + ' / ' + p.marks; pips(p);
    const b = k && $(k, box); if (b) b.focus({ preventScroll: true });
  };
  const at = () => A.parseRoute().key === 'papers/mark' && P() && P().phase === 'mark';
  const tick = A.acts.pTick, all = A.acts.pAll, zero = A.acts.pNone;
  A.acts.pTick = (el) => { if (!at()) { tick(el); return; } const p = P(), t = (p.ticks[el.dataset.q] = p.ticks[el.dataset.q] || {}), i = +el.dataset.i; t[i] = !t[i]; A.paperKeep(); redraw(el.dataset.q, `[data-i="${i}"]`); };
  // a mark typed in: only the numbers change, so the box you move to next keeps its focus
  const typed = A.acts.pMark;
  A.acts.pMark = (el) => {
    if (!at()) { typed(el); return; }
    const p = P(), id = el.dataset.q, q = A.paperQById(id), t = (p.ticks[id] = p.ticks[id] || {}), n = A.clamp(Math.round(+el.value) || 0, 0, +el.max);
    t[+el.dataset.i] = n; if (el.value !== '') el.value = n; A.paperKeep(); el.closest('.point').classList.toggle('on', n > 0);
    $('.phead .mono', el.closest('[data-ms]')).textContent = `${got(p, q)} / ${A.qMarks(q)}`; $('#left').textContent = total(p, qsOf(p)) + ' / ' + p.marks; pips(p);
  };
  const quietly = (f, el, k) => { if (!at()) { f(el); return; } const draw = A.render; A.render = () => {}; try { f(el); } finally { A.render = draw; } redraw(el.dataset.q, k); };
  A.acts.pAll = (el) => quietly(all, el, '[data-act=pAll]');
  A.acts.pNone = (el) => quietly(zero, el, '[data-act=pNone]');

  /* ---------- the result ---------- */
  const KIND = { up: 'Up to ', down: 'Down to ', first: 'First grade: ', held: 'Kept ', warn: 'Kept ' }, moved = (g) => (/^(bar|due|still|held)$/.test(g.kind) && g.why ? g.why : A.shownGrade(g.to) ? (KIND[g.kind] || 'Still ') + g.to : 'Working towards B'); // papers from before 26 Dec 2026 have the old kinds
  V.moved = moved; // the results page in the simulator says it the same way (sim/app.js)
  A.routes['papers/result'] = {
    render(q) {
      const z = (A.state.papers || []).find((x) => x.id === q.id); if (!z) return none;
      const s = A.subject(z.subjectId) || { name: '', color: '#fff' }, ids = tids(z), multi = ids.length > 1, need = z.rank ? A.passMark(z.rank) : 0, short = Math.max(0, Math.ceil(z.marks * need / 100) - z.got), over = mins(z.time - z.limit), ms = (z.matchIds || [z.matchId]).map((id) => A.state.matches.find((m) => m.id === id)).filter(Boolean);
      const by = {}; z.qres.forEach((x) => { const k = x.topicId || ids[0]; by[k] = by[k] || [0, 0]; by[k][0] += x.got; by[k][1] += x.marks; });
      const worst = Object.keys(by).sort((a, b) => (by[b][1] - by[b][0]) - (by[a][1] - by[a][0]))[0], lost = worst ? by[worst][1] - by[worst][0] : 0, moves = z.gradeMoves || [];
      const h1 = z.rank ? (z.passed ? `Passed <i>at grade ${esc(z.rank)}.</i>` : 'Not yet. <i>Close the gap.</i>') : `${pc(z)}% <i>of the marks.</i>`;
      const say = [short && z.rank && !z.passed ? `You needed ${short} more for grade ${z.rank}.` : '', lost && multi ? `${V.tname(worst)} cost the most, ${V.plural(lost, 'mark')}.` : '', !lost ? 'Full marks.' : '', over > 0 ? `You went ${V.plural(over, 'minute')} over.` : `Done in ${mins(z.time)} of ${V.plural(mins(z.limit), 'minute')}.`].filter(Boolean).join(' ');
      return `${desk}<div class="head"><h1>${h1}</h1><p class="soft">${esc(nameOf(z))}</p></div>
        <div class="res"><section class="panel rs1"><p class="posbig">${z.got}<small>out of ${z.marks}</small></p>${A.shownGrade(z.earned) ? `<p class="earn">${V.rk(z.earned)} on a grade ${esc(z.rank)} paper</p>` : ''}<p class="rsay">${esc(say)}</p>
          ${moves.length || ms.length ? `<div>${ms.map((m) => { const g = moves.find((v) => v.topicId === m.topicId), d = Math.round(m.delta); return `<div class="stat"><span>${esc(V.tname(m.topicId))}${g ? `<small>${esc(moved(g))}</small>` : ''}</span><b>${A.fmt(m.after)} <em class="${d >= 0 ? 'up' : 'dn'}">${d >= 0 ? '+' : '−'}${Math.abs(d)}</em></b></div>`; }).join('')}</div>` : ''}
          <p class="acts">${lost && A.state.questions.some((x) => x.topicId === worst) ? `<button class="go" data-act="qtStart" data-t="${esc(worst)}" data-z="standard">Practise ${esc(V.tname(worst))}</button>` : ''}<a class="${lost ? 'ghost' : 'go'}" href="${z.shape ? home(z) : '#/papers'}">Back to ${A.unseen.is(z) ? 'Unseen papers' : z.shape ? 'Mocks' : 'Race sim'}</a></p></section>
        <section class="panel rs2"><h2>Mark by mark</h2>${z.qres.map((x, i) => `<div class="meter" style="--c:${s.color}"><span>${i + 1}. ${esc(x.subtopic || V.tname(x.topicId))}</span><span>${x.got} / ${x.marks}</span><i><b style="width:${x.marks ? x.got / x.marks * 100 : 0}%"></b></i></div>`).join('')}</section></div>${z.sprintId ? `<div class="oldies">${A.sprint.resultHtml(z)}</div>` : ''}`;
    }
  };
})();
