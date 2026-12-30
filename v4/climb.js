/* Rounds, claim laps and defend laps: one question at a time, marked straight after. The rules are climb.js. Everything is saved after each
   answer (state.climbs[topic].cur, or .drill for drills, #/climb?t=...&k=drill), so a round or a lap can be left and picked up later, on any device. A lap's clock only runs while a
   question is open. Also what the Mocks books and the topic pages show of the bar. */
(function () {
  const A = window.A, V = A.v4, C = A.climb, esc = A.esc, $ = V.$, $$ = V.$$, enc = encodeURIComponent;
  const pct = (n) => Math.round(n) + '%', slot = () => (A.parseRoute().q.k === 'drill' ? 'drill' : 'cur'), cur = (id, at = slot()) => (C.rec(id) || {})[at] || null, name = (id) => V.bare(A.topic(id).topic.name), sidOf = (id) => A.topic(id).subject.id;
  const SES = (c, i) => { let n = 0; for (let k = 0; k < c.cuts.length; k++) { n += c.cuts[k]; if (i < n) return k; } return c.cuts.length - 1; };
  const lap = (c) => c.kind === 'claim' || c.kind === 'defend', book = (id, c) => `climb:${id}:${c.at}`, home = (id) => '#/wheel?t=' + enc(id);
  let from = '', shown = null, wait = 0; // from: the page it was started on. shown: the result on the screen
  const soon = () => { clearTimeout(wait); wait = setTimeout(A.save, 700); };

  /* ---------- the bar, wherever a topic is ---------- */
  // the letters you have, the one you are on, and how full it is
  V.climbBar = (t, id) => {
    const top = A.TOPIC_LADDER.indexOf(A.topicCap(id)), i = t && t.g ? A.TOPIC_LADDER.indexOf(t.g) : -1, n = t && t.next ? A.TOPIC_LADDER.indexOf(t.next) : -1;
    return `<ol class="rungs" aria-label="Grades">${A.TOPIC_LADDER.slice(0, Math.max(top, i) + 1).map((g, k) => `<li data-g="${g}" class="${k <= i ? 'done' : k === n ? 'now' : ''}"${k === i ? ' aria-current="true"' : ''}><u><s style="width:${k <= i ? 100 : k === n ? Math.max(t && t.prog ? 4 : 0, Math.round(t.prog * 100)) : 0}%"></s></u>${g}</li>`).join('')}</ol>`;
  };
  const press = (id, sub) => `data-act="cbGo" data-t="${esc(id)}"${sub ? ` data-sub="${esc(sub)}"` : ''}`;
  // Economics: ten multiple choice, or one question of 9, 15 or 25 marks. One with nothing in reach is shown but cannot be pressed
  V.kindBtns = (id, cls) => `<span class="${cls}" role="group" aria-label="Practise ${esc(name(id))}">${V.marksFor('econ').map((m) => `<button data-act="v4drill" data-t="${esc(id)}" data-m="${m}" aria-label="${m === 'mcq' ? 'Multiple choice' : m + '-marker'}"${V.mkHas('econ', id, m, A.parts.partly(id)) ? '' : ' disabled'}>${V.mkLabel(m)}</button>`).join('')}</span>`;
  // the end of a row in a Mocks book: written on the page, not a button stuck on it
  V.climbInk = (t, id, sub) => {
    const c = t && t.climb, hot = c && (c.cur || c.due || t.ready), none = !t || (!t.next && !t.g), next = t ? t.next : (C.rungs(id)[0] || {}).g, p = t ? t.prog : 0;
    // Economics: pick the kind of question from the row (Leith, 30 Dec 2026). A round, lap or defence that is waiting keeps its button beside them
    if (sidOf(id) === 'econ') return `${hot ? `<button class="inkgo hot" ${press(id, sub)}>${esc(C.word(t))}</button>` : ''}${V.kindBtns(id, 'inkk')}`;
    return `${next ? `<span class="inkbar" data-g="${next}" title="${pct(p * 100)} of the way to ${next}"><s style="width:${Math.round(p * 100)}%"></s></span>` : ''}<button class="inkgo${hot ? ' hot' : ''}" ${press(id, sub)}>${esc(none ? 'Go for ' + ((C.rungs(id)[0] || {}).g || 'B') : C.word(t))}</button>`;
  };
  // the panel on a topic's own page
  V.climbPanel = (id) => {
    const sid = sidOf(id), t = A.topicGrade(id), R = C.rungs(id); if (!R.length) return '<h2>Practise</h2><p class="soft">No paper questions on this yet.</p>';
    const c = t ? t.climb : C.look(id, '', 0), next = t ? t.next : R[0].g, parts = next ? C.partsOf(id, next) : [], half = A.parts.partly(id), mc = c.half;
    const h = c.due ? `Defend your ${t.g}` : !next ? `${t.g}, for now` : t && t.ready ? `Claim your ${next}` : `The climb to ${next}`;
    const word = t ? C.word(t) : `Go for ${next}`, sub = c.cur ? (lap(c.cur) ? `${c.cur.kind === 'claim' ? 'Claim' : 'Defend'} lap, question ${c.cur.i + 1} of ${c.cur.qs.length}` : `Question ${c.cur.i + 1} of ${c.cur.qs.length}`) : t && t.ready ? 'Three sessions, on questions you have not seen' : c.due ? 'One short lap' : sid === 'econ' ? 'Five multiple choice, or one 9-marker' : 'Two questions, marked as you go';
    return `<h2>${esc(h)}</h2><p class="soft">${esc(t ? C.say(t) : `Short rounds fill the bar. Then you claim ${next}.`)}${half ? ' Rounds stay on the parts you’ve done.' : ''}</p>
      ${next && !c.due ? (mc ? `<div class="two2">${[['Multiple choice', Math.min(100, mc.mc / mc.of * 100), `${mc.mc} of your last ten, needs ${mc.of}`], ['Written', mc.w, pct(mc.w)]].map(([a, p, b]) => `<div class="fillb" data-g="${next}"><span>${a}<em>${b}</em></span><u><s style="width:${p}%"></s></u></div>`).join('')}</div>` : `<div class="fillb" data-g="${next}"><u><s style="width:${c.p}%"></s></u></div>`) : ''}
      <button class="go big" ${press(id)}>${esc(word)}<small>${esc(sub)}</small></button>
      ${sid === 'econ' ? `<p class="soft kindt">Or pick the question</p>${V.kindBtns(id, 'kindb')}` : ''}
      ${next && parts.length > 1 ? `<ul class="cparts" aria-label="Parts of this topic">${parts.map((p) => `<li class="${c.left.includes(p) ? '' : 'on'}">${esc(p)}</li>`).join('')}</ul>` : ''}`;
  };

  /* ---------- starting ---------- */
  A.acts.cbGo = (el) => {
    const id = el.dataset.t, t = A.topicGrade(id); const at = el.dataset.k === 'drill' ? 'drill' : 'cur'; let c = cur(id, at); from = location.hash.startsWith('#/climb') ? from : location.hash; shown = null;
    if (!c) { c = C.start(id, el.dataset.k || (t ? C.kind(t) : 'round'), el.dataset.sub || ''); if (!c) { A.toast(A.parts.partly(id) ? 'No questions on the parts you’ve done yet' : 'No questions for this yet'); return; } }
    const to = '#/climb?t=' + enc(id) + (at === 'drill' ? '&k=drill' : ''); if (location.hash === to) A.render(); else location.hash = to; window.scrollTo(0, 0);
  };
  const another = (t) => { const w = C.word(t); return /^Go for|^Keep|^Easier/.test(w) && shown ? (t.climb.rest ? 'An easier round' : 'Another round') : w; };
  const again = (id) => `<button class="go" ${press(id)}>${esc(another(A.topicGrade(id)))}</button>`;

  /* ---------- a question, and its marking ---------- */
  const desk = `<div class="bg" id="desk"><img src="${V.img('desk')}" alt=""></div>`;
  const lines = (q) => { const m = A.qMarks(q); return q.subjectId === 'maths' ? Math.min(26, m * 2 + 3) : m > 9 ? 26 : m * 2 + 2; };
  const paper = (id, c, q, live) => (q.type === 'mcq' && A.aqa ? A.aqa.question(q, null, { live, pick: c.picks[q.id] }).replace(/data-act="aqPick"/g, 'data-act="cbPick"') : V.question(q, c.i + 1));
  const got = (c, q) => A.earned(q, c.ticks[q.id] || {});
  const strip = (id, c) => c.qs.map((x, i) => { const q = A.paperQById(x), g = c.got[x]; return `<i class="${g ? (g.got >= g.of ? 'done' : g.got ? 'part' : 'miss') : i === c.i ? 'cur' : ''}${lap(c) && i && SES(c, i) !== SES(c, i - 1) ? ' gap' : ''}" style="flex:${q ? A.qMarks(q) : 1}">${lap(c) && (!i || SES(c, i) !== SES(c, i - 1)) ? 'Q' + (SES(c, i) + 1) : g ? g.got + '/' + g.of : ''}</i>`; }).join('');
  const top = (id, c, go) => { const [g] = C.score(c), l = lap(c), mc = (A.paperQById(c.qs[c.i]) || {}).type === 'mcq'; return `<div class="panel sit"><span class="t" id="left"${l && c.ph === 'q' ? ' role="timer"' : ''}>${l ? (c.ph === 'q' ? '' : g + ' marks') : c.i + 1 + ' of ' + c.qs.length}</span><div class="pace cbp">${strip(id, c)}</div>${mc && c.ph !== 'q' ? '<span></span>' : V.TOOLS}<span class="sitr"><a class="plain" href="${from || home(id)}">Leave</a>${c.ph === 'q' ? V.views([['page', 'Full page'], ['split', 'Split view']]) : ''}${go}</span></div>`; };
  const title = (id, c) => `<div class="cbh"><h1>${esc(name(id))}</h1><p>${{ round: 'A round for ' + c.g, easy: 'An easier round', drill: 'Drills', warm: 'Keeping ' + c.g + ' warm', claim: `${c.g} claim lap, Q${SES(c, c.i) + 1}`, defend: `Defending ${c.g}, Q${SES(c, c.i) + 1}` }[c.kind]}</p></div>`;
  const scheme = (c, q) => `<div class="phead"><h2>${q.type === 'mcq' ? (got(c, q) ? 'Right.' : 'Not this one.') : 'Mark it'}</h2><b class="mono">${got(c, q)} / ${A.qMarks(q)}</b></div><div class="pts">${A.qSchemeRows(q, c.ticks[q.id] || {}, q.type === 'mcq' ? '' : 'cbTick', '', null, c.i + 1)}</div>${q.explanation ? (q.type === 'mcq' ? `<div class="note">${A.questionMath(q.explanation, q.subjectId)}</div>` : `<details><summary>What to include</summary><div>${A.questionMath(q.explanation, q.subjectId)}</div></details>`) : ''}${q.type === 'mcq' ? '' : '<p class="acts"><button class="ghost" data-act="cbAll" data-v="1">Full marks</button><button class="ghost" data-act="cbAll">No marks</button><button class="ghost" data-act="v4copy" data-q="${esc(q.id)}">Copy page</button></p>'}`;
  const sitting = (id, c) => {
    const q = A.paperQById(c.qs[c.i]), last = c.i === c.qs.length - 1, mc = q.type === 'mcq', cls = q.subjectId === 'econ' ? ' aq-paper' : q.subjectId === 'cs' ? ' eq-paper' : '';
    if (c.ph === 'q') { const go = `<button class="go" data-act="cbDone">${mc ? 'Check it' : 'Mark it'}</button>`; const page = `${title(id, c)}<div class="sheets pgrid${V.view() === 'split' ? ' split' : ''}"><div class="leaf"><article class="paper psh${cls}"><div class="psq"><div class="psi">${paper(id, c, q, true)}</div></div><div class="psw"><div class="pad" data-q="${esc(q.id)}" style="height:${(mc ? 6 : lines(q)) * 34}px"></div><button class="more" data-act="v4taller">Add more lines</button></div></article></div></div><div class="endbar">${go}</div>`; return V.laid(desk, top(id, c, go), page); }
    const go = `<button class="go" data-act="cbNext">${!last ? (lap(c) && SES(c, c.i + 1) !== SES(c, c.i) ? `End of Q${SES(c, c.i) + 1}` : 'Next question') : lap(c) ? 'Finish the lap' : c.kind === 'drill' ? 'Finish' : 'Finish the round'}</button>`;
    return `${desk}<div class="marking">${top(id, c, go)}${title(id, c)}<div class="sheets"><div class="leaf"><article class="paper${cls}">${paper(id, c, q, false)}<div class="pad" data-q="${esc(q.id)}" hidden></div></article><section class="panel msc" id="cbms">${scheme(c, q)}</section></div></div><div class="endbar">${go}</div></div>`;
  };

  /* ---------- the timing tower of a claim lap. Every car is a fixed standard, so pole is the same target every time ---------- */
  const cars = (id, g) => { const p = C.pole(sidOf(id), g), l = A.DRIVERS.slice(0, 9); return [{ id: 'pole', name: `Grade ${g} pole`, at: p, c: '#b35cff' }].concat(l.map((d, i) => ({ id: d.id, name: d.name, at: Math.round(p - 4 - i * (p - 25) / l.length), c: (A.TEAMS[d.team] || [])[1] || '#8a8780' }))); };
  const tower = (id, g, share, hit) => {
    const me = { you: true, name: 'You', at: share }, l = cars(id, g), all = l.concat(me).sort((a, b) => b.at - a.at || (a.you ? -1 : b.you ? 1 : 0));
    if (hit === false && all[0].you) { all.splice(0, 2, all[1], all[0]); } // enough marks, but not the multiple choice
    if (hit) { all.splice(all.indexOf(me), 1); all.unshift(me); }
    return { pos: all.indexOf(me) + 1, html: `<div class="cbt"><div class="twh"><span>Share of the marks</span></div><div class="tower" id="tower" style="height:calc(${all.length} * var(--row))">${all.map((c, i) => `<div class="r${c.you ? ' me' : ''}" data-i="${i}" style="--c:${c.you ? '#f7d6cf' : c.c};transform:translateY(calc(${c.you ? all.length - 1 : i > all.indexOf(me) ? i - 1 : i} * var(--row)))"><b></b><i></i><span>${esc(c.name)}</span><em>${Math.round(c.at)}%</em></div>`).join('')}</div></div>` };
  };
  const settle = () => { const run = () => $$('.cbt .r').forEach((r) => { r.style.transform = `translateY(calc(${r.dataset.i} * var(--row)))`; $('b', r).textContent = +r.dataset.i + 1; }); if (V.calm) run(); else setTimeout(run, 450); };
  // between two sessions
  const board = (id, c) => {
    const [g, of] = C.score(c), need = C.need(id, c), left = C.whole(c) - of, short = need - g, mq = C.mcq(c), badMc = mq && mq.done && mq.got < mq.need, gone = short > left || badMc, T = tower(id, c.g, of ? g / of * 100 : 0, badMc ? false : undefined), n = SES(c, c.i);
    const say = badMc ? `Q1 needed ${mq.need} of ${mq.of} right and you got ${mq.got}, so pole is gone. You can still run the lap for practice.` : gone ? 'There are not enough marks left for pole. You can still run the lap for practice.' : short <= 0 ? 'You already have the marks for pole.' : `${V.plural(short, 'more mark')} from the ${left} left and it is pole.`;
    return `${desk}<div class="head cbhd"><h1>Q${n} done. <i>P${T.pos}.</i></h1><p class="soft">${esc(name(id))}, ${esc(c.g)} ${c.kind} lap</p></div><div class="res cbr"><section class="panel rs1"><p class="posbig">${g}<small>out of ${of} so far</small></p>${mq && mq.done && !badMc ? `<p class="earn">Multiple choice ${mq.got} of ${mq.of}. That standard is met.</p>` : ''}<p class="rsay">${esc(say)}</p><p class="acts"><button class="go" data-act="cbOn">Start Q${n + 1}</button>${gone ? '<button class="ghost" data-act="cbEnd">End it here</button>' : `<a class="ghost" href="${from || home(id)}">Leave, it is saved</a>`}</p></section><section class="panel">${T.html}</section></div>`;
  };

  /* ---------- how it went ---------- */
  const fixes = (id) => { // what to go over when a grade rests
    const e = enc(id), n = A.fc.topicCards(id).length, v = A.lessonsFor(id)[0], weak = A.subStats(id).filter((z) => z.pct != null).sort((a, b) => a.pct - b.pct)[0];
    return `${weak && weak.pct < 0.7 ? `<p class="soft">${esc(weak.name)} is the part costing you most.</p>` : ''}<p class="acts">${n ? `<button class="ghost" data-act="v4play" data-topic="${esc(id)}">Cards</button>` : ''}${v ? `<a class="ghost" href="${home(id)}&videos=1">Videos</a>` : ''}</p>`;
  };
  const result = (id, o) => {
    const t = A.topicGrade(id), back = `<a class="ghost" href="${from || home(id)}">Stop here</a>`, rows = (A.state.papers.find((p) => p.id === o.paper) || { qres: [] }).qres;
    const meters = rows.length < 11 ? `<section class="panel rs2"><h2>Mark by mark</h2>${rows.map((x, i) => `<div class="meter" style="--c:${A.color(sidOf(id))}"><span>${i + 1}. ${esc(x.subtopic || name(id))}</span><span>${x.got} / ${x.marks}</span><i><b style="width:${x.marks ? x.got / x.marks * 100 : 0}%"></b></i></div>`).join('')}</section>` : '';
    if (o.kind === 'claim' || o.kind === 'defend') {
      const T = tower(id, o.g, o.share * 100, !!o.won), short = o.need - o.got, mq = o.mcq, badMc = mq && mq.got < mq.need;
      const h = o.kind === 'claim' ? (o.won ? `Pole. <i>${esc(o.g)} is yours.</i>` : `P${T.pos}. <i>Not this time.</i>`) : o.won ? `Defended. <i>Still ${esc(o.g)}.</i>` : o.lost ? `${esc(o.g)} is gone. <i>${o.to ? 'Down to ' + esc(o.to) : 'Back to working towards B'}.</i>` : `P${T.pos}. <i>One more chance.</i>`;
      const say = o.won ? (o.kind === 'claim' ? (t.next ? `${t.next} is open, and its bar has started.` : C.say(t)) : 'That holds it for another four weeks at least.') : `${badMc ? `Multiple choice was ${mq.got} of ${mq.of} and it needs ${mq.need}, however good the essays are.` : `${V.plural(short, 'mark')} short of pole.`} ${o.kind === 'claim' ? `You keep ${o.held ? 'your ' + o.held : 'where you are'} and most of the bar. A couple more rounds and you can go again tomorrow, on new questions.` : o.lost ? 'Half its bar is still there, so it is not a long way back.' : `Miss it again on another day and ${o.g} goes.`}`;
      return `${desk}<div class="head cbhd${o.won ? ' cbwin' : ''}">${o.won && o.kind === 'claim' ? `<span class="mega2" data-g="${esc(o.g)}">${esc(o.g)}</span>` : ''}<h1>${h}</h1><p class="soft">${esc(name(id))}</p></div><div class="res cbr"><section class="panel rs1"><p class="posbig">${o.got}<small>out of ${o.of}, pole was ${o.need}</small></p><p class="rsay">${esc(say)}</p><p class="acts">${o.won && t.next ? `<button class="go" ${press(id)}>${esc(C.word(t))}</button>` : ''}<a class="${o.won && t.next ? 'ghost' : 'go'}" href="${from || home(id)}">Done</a></p></section><section class="panel">${T.html}</section></div>${meters}`;
    }
    if (o.kind === 'drill') {
      const h = o.got === o.of ? 'All of them. <i>Sharp.</i>' : o.share >= 0.75 ? 'Nearly all there. <i>Go again.</i>' : o.share >= 0.5 ? 'Getting there. <i>Go again.</i>' : 'Worth another go. <i>Same skills.</i>', g = t && t.next ? C.word(t) : '';
      const low = rows.filter((x) => x.got < x.marks).sort((x, y) => x.got / x.marks - y.got / y.marks)[0];
      return `${desk}<div class="head cbhd"><h1>${h}</h1><p class="soft">${esc(name(id))}, drills</p></div><div class="res cbr"><section class="panel rs1"><p class="posbig">${o.got}<small>out of ${o.of}</small></p><p class="rsay">${o.got && low && low.subtopic ? esc(low.subtopic) + ' is the one to go over. ' : ''}Drills don’t move the grade bar.</p><p class="acts"><button class="go" ${press(id)} data-k="drill">More drills</button>${g ? `<button class="ghost" ${press(id)}>${esc(g)}</button>` : ''}${back}</p></section>${meters}</div>`;
    }
    const d = Math.round((o.to || 0) - o.from), moved = o.kind === 'round';
    const h = o.rest ? `${esc(o.g)} needs a rest. <i>Not you.</i>` : t.ready ? `The bar is full. <i>Claim your ${esc(t.next)}.</i>` : o.good ? 'Good round. <i>That’s how.</i>' : o.share < C.SET.BAD ? 'Tough one. <i>It happens.</i>' : 'Not bad. <i>Keep going.</i>';
    const say = o.rest ? `Two hard rounds in a row, so ${o.g} rests until ${V.date(o.rest, { weekday: 'long' })}. Nothing is lost. Go over it, and take easier rounds until then: a good one brings it back a day sooner.` : o.kind === 'easy' ? (o.sooner ? `That brings ${o.g} back a day sooner.` : 'Easier rounds do not move the bar. They get you ready for it.') : o.kind === 'warm' ? `${o.g} is fresh again.` : C.told(t, o);
    return `${desk}<div class="head cbhd"><h1>${h}</h1><p class="soft">${esc(name(id))}</p></div><div class="res cbr"><section class="panel rs1"><p class="posbig">${o.got}<small>out of ${o.of}</small></p>
      ${moved ? `<div class="fillb wide" data-g="${esc(o.g)}"><span>${esc(o.g)}<em>${d ? (d > 0 ? '+' : '−') + Math.abs(d) + '%' : 'no change'}</em></span><u><s id="cbfill" data-to="${o.to}" style="width:${o.from}%"></s></u></div>` : ''}<p class="rsay${moved && !o.rest ? ' one' : ''}">${esc(say)}</p>${o.rest ? fixes(id) : ''}<p class="acts">${again(id)}${back}</p></section>${meters}</div>`;
  };

  /* ---------- the page ---------- */
  const secs = (c) => (c.limit - c.ms) / 1000;
  A.routes.climb = {
    render(q) {
      const id = q.t; if (!id || !A.topic(id)) return `${desk}<div class="head"><h1>Nothing <i>here.</i></h1></div><p class="acts"><a class="go" href="#/wheel">Topics</a></p>`;
      const c = cur(id); if (!c) { const o = shown && shown.id === id ? shown.o : null; if (o) return result(id, o); return `${desk}<div class="head"><h1>${esc(name(id))}. <i>Ready when you are.</i></h1></div><p class="acts">${again(id)}<a class="ghost" href="${home(id)}">The topic</a></p>`; }
      while (c.i < c.qs.length && !A.paperQById(c.qs[c.i])) c.qs.splice(c.i, 1); // a question that has left the bank
      if (c.i >= c.qs.length) { shown = { id, o: C.finish(id, slot()) }; return shown.o ? result(id, shown.o) : A.routes.climb.render(q); }
      return c.ph === 'board' ? board(id, c) : sitting(id, c);
    },
    mount(q) {
      const id = q.t, c = id && A.topic(id) ? cur(id) : null, back = $('.mast .back'); if (back && id) { back.href = from || home(id); back.lastChild.textContent = 'Back'; }
      settle(); const f = $('#cbfill'); if (f) setTimeout(() => { f.style.width = f.dataset.to + '%'; }, V.calm ? 0 : 350);
      if (!c || c.ph === 'board') return; V.bigIn(); V.tools(); const Q = A.paperQById(c.qs[c.i]);
      V.loadBook(book(id, c)).then((b) => {
        const h = $('.pad[data-q]'); if (cur(id) !== c || !h) return; if (c.ph === 'q') { V.pad(h, b, Q.id); V.over(V.overOn($('.leaf')), b, Q.id); return; } V.over($('.leaf > .paper'), b, Q.id, { read: true });
        const S = b.pads[Q.id]; if (!S || !S.length) return; h.hidden = false; const z = h.clientWidth / 1000, tall = b.tall[Q.id]; delete b.tall[Q.id];
        h.style.height = Math.max(136, Math.ceil((Math.max(...S.map((s) => Math.max(...s.map((p) => p[1])))) * z + 24) / 34) * 34) + 'px'; V.pad(h, b, Q.id, { read: true }); if (tall) b.tall[Q.id] = tall;
      });
      if (c.ph !== 'q') return;
      let at = performance.now(), n = 0;
      const tick = () => {
        const now = performance.now(); if (!document.hidden && now - at < 5000) c.ms += now - at; at = now; if (++n % 20 === 0) { C.rec(id).t = Date.now(); A.save(); }
        if (!lap(c)) return; const s = secs(c), el = $('#left'); if (el) { el.textContent = V.mmss(Math.max(0, s)); el.classList.toggle('late', s < 60); }
        if (s <= 0 && c.ph === 'q') { c.over = true; A.toast('Time. Mark what you have.'); done(id); }
      };
      tick(); A.ui.intervals.push(setInterval(tick, 500));
    }
  };
  V.climbing = (id) => { const c = cur(id); return c && c.qs[c.i] ? { q: A.paperQById(c.qs[c.i]), picked: c.picks[c.qs[c.i]], book: book(id, c) } : null; }; // for Copy page (copy-page.js)
  const here = () => { const r = A.parseRoute(); return r.key === 'climb' ? r.q.t : ''; };
  const done = (id) => {
    const c = cur(id); if (!c || c.ph !== 'q') return; const q = A.paperQById(c.qs[c.i]);
    if (q.type === 'mcq') { if (c.picks[q.id] == null && !c.over) { A.toast('Pick an answer first'); return; } c.ticks[q.id] = c.picks[q.id] === q.answer ? { 0: true } : {}; }
    c.ph = 'm'; C.rec(id).t = Date.now(); A.save(); A.render(); window.scrollTo(0, 0);
  };
  const over = (id) => {
    const c = cur(id), l = lap(c), list = c.qs.filter((x) => c.got[x]).map((x) => ({ q: A.paperQById(x), ticks: { ...(c.ticks[x] || {}) }, picked: c.picks[x] })), key = book(id, c), o = C.finish(id, slot()); if (!o) return;
    shown = { id, o };
    const z = A.state.papers.find((p) => p.id === o.paper), clear = () => V.dropBook(key);
    if (l && z && V.keepPaper) V.loadBook(key).then((b) => { V.keepPaper({ id: 'p' + z.id, z: { id: 'p' + z.id, kind: 'race', sid: z.subjectId, name: z.title, at: z.ts, mins: Math.max(1, Math.round(z.time / 60000)), limit: Math.round(z.limit / 60000), rank: z.rank, grade: '' }, list: list.map((x) => ({ ...x, ink: (b.pads[x.q.id] || []).slice(), over: (b.over || {})[x.q.id] })) }); clear(); }).catch(clear); else clear();
  };
  A.acts.cbDone = () => done(here());
  A.acts.cbPick = (el) => { const id = here(), c = cur(id); if (!c || c.ph !== 'q') return; c.picks[el.dataset.q] = +el.dataset.i; soon(); el.parentNode.querySelectorAll('.aq-opt').forEach((b, j) => { const on = j === +el.dataset.i; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); }); };
  A.acts.cbNext = () => {
    const id = here(), c = cur(id); if (!c || c.ph !== 'm') return; const s = SES(c, c.i); C.mark(id, slot());
    if (c.i >= c.qs.length || c.over) over(id); else { if (lap(c) && SES(c, c.i) !== s) c.ph = 'board'; A.save(); }
    A.render(); window.scrollTo(0, 0);
  };
  A.acts.cbOn = () => { const c = cur(here()); if (c) { c.ph = 'q'; A.save(); A.render(); window.scrollTo(0, 0); } };
  A.acts.cbEnd = () => { const id = here(); if (cur(id)) { over(id); A.render(); window.scrollTo(0, 0); } };
  // only the mark scheme is drawn again, not the page
  const redraw = (k) => { const id = here(), c = cur(id), q = A.paperQById(c.qs[c.i]), box = $('#cbms'), was = $('details', box), open = was && was.open; soon(); box.innerHTML = scheme(c, q); if (open) $('details', box).open = true; A.mountQuestionMath(box); const b = k && $(k, box); if (b) b.focus({ preventScroll: true }); };
  const ticks = () => { const c = cur(here()), q = c.qs[c.i]; return (c.ticks[q] = c.ticks[q] || {}); };
  A.acts.cbTick = (el) => { const t = ticks(), i = +el.dataset.i; t[i] = !t[i]; redraw(`[data-i="${i}"]`); };
  A.acts.cbMark = (el) => { const c = cur(here()), q = A.paperQById(c.qs[c.i]), n = A.clamp(Math.round(+el.value) || 0, 0, +el.max); ticks()[+el.dataset.i] = n; if (el.value !== '') el.value = n; el.closest('.point').classList.toggle('on', n > 0); $('#cbms .phead .mono').textContent = `${got(c, q)} / ${A.qMarks(q)}`; soon(); };
  A.acts.cbAll = (el) => { const c = cur(here()), q = A.paperQById(c.qs[c.i]), t = {}; if (el.dataset.v) A.qRows(q).forEach((r, i) => { if (A.qx.rowMarks(r) && !/^ALT\b/i.test(r[0] || '')) t[i] = true; }); c.ticks[q.id] = t; redraw(el.dataset.v ? '[data-v]' : '[data-act=cbAll]:not([data-v])'); };

  /* ---------- a subject's grade: its topics, weighted by the marks they carry ---------- */
  V.subjectGrade = (sid, ids) => C.subject(V.topicsOf(sid).filter((t) => !ids || ids.includes(t.id)).map((t) => ({ id: t.id, w: t.w })));
  V.subjectLine = (x) => (x ? `${V.rk(x.g)}<span>${x.g ? 'Your grade across these topics' + (x.next ? `, ${x.p}% of the way to ${x.next}` : '') : `Working towards B, ${x.p}% there`}</span>` : '');
})();
