/* Home: a wall of photo tiles. Each one grows into its page. */
(function () {
  const A = window.A, V = A.v4, esc = A.esc, F = A.fc;
  A.routes.workspace = A.routes.home; // the page this replaced, still there under its own address

  /* ---------- the cards due today, subject by subject ---------- */
  const due = (deck) => { const c = F.readyCounts(deck); return c.new + c.learn + c.review; };
  // how many of today's cards each deck has. New cards come in exam order (F.newOrder), up to the daily limit
  const dueList = () => {
    const now = Date.now(), bur = F.buried(now), all = F.all().filter((c) => c.queue !== 'suspended' && !bur.has(c.id));
    const row = (s) => {
      const by = {}, put = (c) => { const n = V.tname(c.topicId) || V.bare(c.deck.split('::').pop()); by[n] = (by[n] || 0) + 1; };
      new Set(all.filter((c) => c.subjectId === s.id).map((c) => c.deck.split('::')[0])).forEach((top) => {
        const n = F.readyCounts(top); if (F.resting(top)) n.review = n.new = 0; const l = all.filter((c) => c.subjectId === s.id && F.inDeck(c, top)), until = now + F.prefs().learnAhead * 60000;
        l.filter((c) => /learn$/.test(c.queue) && c.due <= until).forEach(put);
        l.filter((c) => c.queue === 'review' && c.due <= now).sort((a, b) => a.due - b.due).slice(0, n.review).forEach(put);
        F.newOrder(l.filter((c) => c.queue === 'new'), now).slice(0, n.new).forEach(put);
      });
      const decks = Object.entries(by).sort((a, b) => b[1] - a[1]);
      return { s, decks, n: decks.reduce((a, x) => a + x[1], 0) };
    };
    return F.subjects().map(row).sort((a, b) => b.n - a.n).map(({ s, n, decks }) => `<li class="${s.id}${n ? '' : ' none'}">${V.pip(s.id)}<b>${esc(s.name)}</b>${n ? `<strong>${n}</strong><small>${esc(decks.slice(0, 2).map((d) => d.join(' ')).join(', '))}${decks.length > 2 ? `, ${decks.length - 2} more` : ''}</small>` : `<em>${F.resting(s.name) ? 'Back tomorrow' : s.topics.some((t) => A.playCards.topicOn(s.id, t.id) || A.parts.partly(t.id)) ? 'None due' : 'None yet'}</em>`}</li>`).join('');
  };

  /* ---------- what each tile says ---------- */
  const inDays = (n) => (n === 0 ? 'Today' : n === 1 ? 'Tomorrow' : n + ' days');
  // the next dated exam or test, whether or not its topics are picked
  V.nextExam = () => (A.state.exams || []).filter((e) => e.date && e.date >= V.today() && !e.result).sort((a, b) => (a.date < b.date ? -1 : 1))[0] || null;
  const seasonTile = () => {
    const e = V.nextExam(); if (!e) return '<h1>The <i>season.</i></h1><span>Add a test to start the countdown</span>';
    const n = V.daysTo(e.date), head = n === 0 ? `<h1>${esc(e.name)} <i>today.</i></h1>` : `<h1>${V.plural(n, 'day')} to ${e.test ? 'the' : esc((A.subject(e.subjectId) || {}).name || '')} <i>${esc(e.name)}.</i></h1>`;
    const tgt = e.target || (A.subject(e.subjectId) || {}).target || 'A', worst = (e.topicIds || []).map((id) => [id, A.readiness(id, tgt)]).sort((a, b) => a[1] - b[1])[0];
    return head + `<span>${worst ? `${Math.round(A.examReadiness(e) * 100)}% ready. ${esc(V.tname(worst[0]))} is the weak one.` : V.date(e.date)}</span>`;
  };
  const driverTile = () => {
    const S = A.season; if (!S.begun()) return ['Drivers', 'The championship has not started'];
    const all = S.standings().filter((x) => x.id !== 'ghost'), i = all.findIndex((x) => x.id === 'you'), me = all[i], by = all[i - 1], gap = i ? by.total - me.total : all[1] ? me.total - all[1].total : 0;
    return ['P' + (i + 1), i ? (gap ? `${V.plural(gap, 'point')} behind ${by.name}` : `Level with ${by.name}`) : `${V.plural(gap, 'point')} clear`];
  };
  const raceTile = () => {
    const run = A.paperInProgress(); if (run) return run.phase === 'mark' ? 'Your paper is waiting to be marked' : 'Carry on your paper';
    const s = A.sprint.next(); if (!s) return 'Sit a timed paper';
    return A.sprint.title(s).replace(/ of \d+\. .*|\. .*/, '') + (A.sprint.isOpen(s) ? ', open now' : ', ' + V.date(s.day, { weekday: 'short', day: 'numeric', month: 'short' }));
  };
  const lap = () => {
    const C = window.Circuit, W = C.VIEW, e = V.nextExam(), a = V.lapAt(V.today()), b = e ? V.lapAt(e.date) : a, c = e ? A.color(e.subjectId) : '#fff', p = C.at(a), q = C.at(b);
    return `<svg id="wmap" viewBox="0 0 ${W.w} ${W.h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="${V.lapPath(0, a)}" stroke="#f7d6cf" stroke-width="2.4"/>${b > a ? `<path d="${V.lapPath(a, b)}" stroke="${c}" stroke-width="2" stroke-dasharray="1 5"/><circle cx="${q[0] - W.x}" cy="${q[1] - W.y}" r="5" fill="${c}"/>` : ''}<circle cx="${p[0] - W.x}" cy="${p[1] - W.y}" r="5" fill="#fff"/></svg>`;
  };
  const tile = (cls, to, href, img, title, sub, more = '') => `<article class="tile ${cls}" data-to="${to}">${img}<a href="#/${href}">${title}${sub === '' ? '' : `<span>${esc(sub)}</span>`}</a>${more}</article>`;
  const photo = (src) => `<img src="${src}" alt="">`;

  A.routes.home = {
    render() {
      const n = due(''), e = A.focusExams().find((x) => x.ctg) || A.focusExams().find((x) => (x.marks || 0) >= 80), run = A.paperInProgress(), d = driverTile(), notes = (A.state.notes || []).length, sid = (V.nextExam() || {}).subjectId || 'maths';
      return `<div class="wall" id="wall">
        ${tile('wR', 'papers', run ? 'papers/' + (run.phase === 'mark' ? 'mark' : 'sit') : 'papers', photo(V.img('desk')), '<h2>Race sim</h2>', raceTile())}
        ${V.reviseTile()}
        ${tile('wC', 'cards', 'cards', photo(V.img('flashcards-tile')), `<div class="chd"><h2>Cards</h2><span>${n ? n + ' today' : 'Done for today'}</span></div><ul class="wdue">${dueList()}</ul>`, '')}
        ${tile('wM', 'mocks', 'test', photo(V.img('books-tile')), '<h2>Mocks</h2>', e ? inDays(V.daysTo(e.date)) : 'Practise by topic')}
        ${tile('wS', 'season', 'season', photo(V.img('circuit-tile')) + lap(), seasonTile(), '')}
        ${tile('wT', 'topics', 'wheel?s=' + sid, `<div class="wquilt">${V.quiltSvg(sid)}</div>`, '<h2>Topics</h2>', 'Next: ' + (V.tname(A.revise.next(sid)) || V.nextTopic(sid).n))}
        ${tile('wX', 'space', 'space', photo('v4/img/space.webp'), '<h2>Space</h2>', V.pagesTotal())}
        ${tile('wL', 'lessons', 'lessons', photo('v4/img/lessons-tile.webp'), '<h2>Lessons</h2>', V.lessonTile())}
        ${tile('wD', 'drivers', 'drivers', photo('gallery/driver-night.webp?v=2'), `<h2>${esc(d[0])}</h2>`, d[1])}
        ${tile('wB', 'brain', 'brain', photo(V.img('brain')), '<h2>Brain</h2>', notes ? V.plural(notes, 'note') : 'Your notes')}
      </div>`;
    }
  };
})();
