/* Papers and results, inside the simulator: every paper you have handed in down the left, and the one you picked beside it with its marks,
   what it did to your ratings and what to practise next. Only draws: race.js has the buttons, app.js the data. */
(function () {
  if (!window.APP) return; const APP = window.APP, esc = A.esc, V = A.v4, $ = (s) => document.querySelector(s);
  const rk = (g) => (g ? `<span class="rk" data-g="${esc(g)}">${esc(g)}</span>` : '<span></span>'), min = (ms) => Math.max(1, Math.round(ms / 60000)), day = (ts, o) => V.date(A.dayKey(ts), o || { day: 'numeric', month: 'short' });
  const tone = (x) => (x.got >= x.marks ? 'p' : x.got / x.marks >= 0.6 ? 'g' : 'y'), stat = (big, small, c) => `<div${c ? ` class="${c}"` : ''}><dd>${big}</dd><dt>${small}</dt></div>`, signed = (d) => `<em class="${d < 0 ? 'dn' : 'up'}">${d < 0 ? '−' : '+'}${Math.abs(d)}</em>`;
  let sid = '', id = '', mast = () => '';

  const shown = () => APP.results().filter((z) => !sid || z.subjectId === sid);
  // a paper still running sits on top, to carry on or throw away
  const running = () => { const p = APP.running(); if (!p) return ''; const left = Math.round((p.start + p.limit - Date.now()) / 60000), say = p.phase === 'mark' ? 'Finished, and waiting to be marked' : left > 0 ? `Still running, ${V.plural(left, 'minute')} left` : 'Still running, and out of time'; return `<section class="live-p"><p><b>${esc(V.paperName(p))}</b><span>${say}</span></p><button class="line" data-do="dnf">DNF</button><button class="go" data-do="carry">${p.phase === 'mark' ? 'Mark it' : 'Carry on'}</button></section>`; };
  const row = (z) => `<button role="listitem" data-res="${esc(z.id)}" aria-current="${z.id === id}" style="--c:${A.color(z.subjectId)}"><i></i><span>${esc(V.paperName(z))}<small>${day(z.ts)}${z.race ? `, finished P${z.race.pos}` : ''}</small></span><b>${z.got}<small>/${z.marks}</small></b>${rk(A.shownGrade(APP.earned(z)))}</button>`;

  const detail = (z) => {
    if (!z) return `<section class="r-none"><h1>${sid ? 'Nothing here yet' : 'No results yet'}</h1><p class="soft">Finish a paper and its result shows here.</p><p class="acts"><button class="go" data-do="races">Pick a race</button></p></section>`;
    const l = z.qres, short = z.rank ? Math.max(0, Math.ceil(z.marks * A.passMark(z.rank) / 100) - z.got) : 0, spare = z.limit - z.time, num = APP.numbers(z), ms = APP.moves(z), one = ms.length === 1 && ms[0];
    const worst = l.map((x, i) => ({ x, i, lost: x.marks - x.got })).sort((a, b) => b.lost - a.lost)[0], w = worst && worst.lost ? worst : null, name = (x) => (x.subtopic && !/^mixed/i.test(x.subtopic) ? x.subtopic : V.tname(x.topicId || z.topicId));
    return `<section class="r-top"><p class="verdict">${!z.rank ? `${Math.round(z.got / z.marks * 100)}% of the marks` : z.passed ? `Passed at grade ${rk(z.rank)}` : `${V.plural(short, 'mark')} short of grade ${rk(z.rank)}`}</p><h1 class="big">${z.got}<small>/ ${z.marks}</small></h1><p class="what">${esc(V.paperName(z))}, ${day(z.ts, { weekday: 'long', day: 'numeric', month: 'long' })}</p>
      <dl>${z.race ? stat('P' + z.race.pos, `Finished, from P${z.race.from}`) : ''}${stat(min(z.time) + '<small> min</small>', Math.abs(spare) < 60000 ? 'Used all your time' : spare > 0 ? `${min(spare)} min to spare` : `${min(-spare)} min over time`, spare <= -60000 ? 'late' : '')}${one ? stat(`${one.after} ${signed(one.d)}`, 'Topic rating') : ''}</dl>${one && one.say ? `<p class="soft r-say">${esc(one.say)}</p>` : ''}</section>
      <section class="r-next">${w ? `<h2>Practise this next</h2><p class="skill">${esc(name(w.x))}</p><p class="soft">It cost you ${V.plural(w.lost, 'mark')} in question ${num[w.i]}.</p>` : '<h2>Full marks</h2><p class="skill">You dropped nothing</p>'}<p class="acts">${w && APP.canRace(w.x.topicId || z.topicId) ? `<button class="go" data-do="practise" data-t="${esc(w.x.topicId || z.topicId)}">Set up a 25-mark race</button>` : ''}${V.inSpace('p' + z.id) ? `<button class="line" data-do="space" data-id="${esc(z.id)}">Open in Space</button>` : ''}${z.sprintId ? `<button class="line" data-do="sprint" data-id="${esc(z.id)}">Sprint result</button>` : ''}</p></section>
      <section class="r-qs" tabindex="0" aria-label="Question by question"><h2>Question by question</h2><div class="r-grid">${l.map((x, i) => `<div data-c="${tone(x)}"><b>${num[i]}</b><span>${esc(name(x))}</span><em>${x.got} / ${x.marks}</em><i><u style="width:${x.marks ? x.got / x.marks * 100 : 0}%"></u></i></div>`).join('')}</div>${ms.length > 1 ? `<h2>Your ratings</h2><div class="r-grid r-rate">${ms.map((m) => `<div><span>${esc(m.name)}${m.say ? `<small>${esc(m.say)}</small>` : ''}</span><em>${m.after} ${signed(m.d)}</em></div>`).join('')}</div>` : ''}</section>`;
  };

  const draw = () => {
    const l = shown(), all = APP.results(), z = l.find((x) => x.id === id) || l[0], won = l.filter((x) => x.passed).length; id = z ? z.id : '';
    $('#view').innerHTML = `${mast()}<aside class="r-list"><header><h1>Results</h1>${all.length ? `<p class="soft">${V.plural(l.length, 'paper')}${won ? `, ${won} passed` : ''}</p>` : ''}</header>${running()}
      ${all.length ? `<div class="seg" role="group" aria-label="Subject">${[['', 'All'], ...['maths', 'cs', 'econ'].map(A.subject).filter(Boolean).map((s) => [s.id, { maths: 'Maths', cs: 'Comp Sci', econ: 'Economics' }[s.id]])].map(([v, t]) => `<button data-rsid="${v}" aria-pressed="${v === sid}">${t}</button>`).join('')}</div>` : ''}
      <div class="r-rows" role="list">${l.map(row).join('')}</div><button class="line" data-do="plain">Sit a paper without the race</button></aside><main class="r-one">${detail(z)}</main>`;
  };
  const RESULTS = (window.RESULTS = {
    open(m, want) { mast = m; if (want) { const z = APP.results().find((x) => x.id === want); if (z) { id = z.id; sid = ''; } } draw(); RESULTS.find(); },
    draw, find() { const b = $('.r-rows [aria-current=true]'); if (b) b.scrollIntoView({ block: 'nearest' }); },
    pick(want) { id = want; document.querySelectorAll('[data-res]').forEach((b) => b.setAttribute('aria-current', b.dataset.res === id)); $('.r-one').innerHTML = detail(shown().find((z) => z.id === id)); if (innerWidth <= 1000) $('.r-one').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); },
    subject(v) { sid = v; draw(); const b = $(`[data-rsid="${v}"]`); if (b) b.focus(); }
  });
})();
