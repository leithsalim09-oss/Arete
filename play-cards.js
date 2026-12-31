/* Cards you play: you answer, Areté marks it. The scheduler, the session and Today are flashcards.js; this file
   - gives every card in play-index.js a place in the save (type "play"), carrying progress over from the old cards it
     replaces, and sets those old cards aside (state.cardsOld) so any of them can be brought back;
   - keeps out of Today the topics you have not switched on, and after-the-mock cards until the February mocks are over;
   - shows the card itself, a page of its own (play/index.html) laid over the study screen.
   How it works and how to add cards: docs/play-cards.md. */
(function () {
  const A = window.A, F = A.fc, P = A.PLAY, esc = A.esc;
  const PC = (A.playCards = {});
  const IDX = (PC.IDX = {}), byOld = {}, dropped = {};
  P.cards.forEach((r, i) => { IDX[r[0]] = { pid: r[0], subj: r[1], topicId: r[2], tier: r[3], file: P.files[r[4]], name: r[5], olds: r[6] || [], pos: i + 1 }; });
  // Comp Sci cards come in the order they are taught (card-order.js), in the places their topic already has
  Object.entries(A.cardOrder || {}).forEach(([topicId, ids]) => {
    const l = Object.values(IDX).filter((d) => d.topicId === topicId), at = l.map((d) => d.pos), n = new Map(ids.split(' ').map((id, i) => ['cs-' + id, i])), k = (d) => (n.has(d.pid) ? n.get(d.pid) : n.size);
    l.sort((a, b) => k(a) - k(b)).forEach((d, i) => { d.pos = at[i]; });
  });
  P.live.forEach((s) => { byOld[s] = {}; dropped[s] = new Set(P.old[s]); });
  Object.values(IDX).forEach((d) => d.olds.forEach((k) => { (byOld[d.subj][k] = byOld[d.subj][k] || []).push(d.pid); }));
  const isPlay = (PC.is = (c) => !!c && c.type === 'play');
  const idOf = (pid) => 'play-' + pid; // the same on every device, so two devices never make two copies

  /* ---------- after the mock: held back until the last February mock is over ---------- */
  const MOCKS = ['econ-feb', 'maths-mid', 'cs-mock'];
  PC.mocksOver = (now) => {
    const last = (A.state.exams || []).filter((e) => MOCKS.indexOf(e.ctg) >= 0 && e.date).map((e) => e.date).sort().pop() || '2027-02-11';
    return A.dayKey(now || Date.now()) > last;
  };
  // a card Today must not offer: it waits for the mocks to finish, or this device's app is too old to know it
  PC.waiting = (now) => {
    const over = PC.mocksOver(now), T = A.state.cardTopics || {};
    return (c) => isPlay(c) && !over && !!IDX[c.pid] && IDX[c.pid].tier > 2 && !(T[c.topicId] && T[c.topicId].on && allLate(c.topicId));
  };
  // topics with nothing for the February mock: switching one on brings its cards in early
  const early = new Set(Object.values(IDX).filter((d) => d.tier < 3).map((d) => d.topicId)), late = new Set(Object.values(IDX).map((d) => d.topicId).filter((t) => !early.has(t)));
  const allLate = (t) => late.has(t);

  /* ---------- "I've revised this": only topics that are on reach Today ---------- */
  // Today only goes over topics Leith has already revised, in every subject (Leith, 25 Dec 2026), so a topic is off until it
  // is revised. What to revise each day is revise.js. state.cardTopics holds only the topics somebody has switched. Progress is never touched.
  const START = { 'm-1-2-6-graphs-of-functions': Date.UTC(2026, 11, 25) }; // modulus: the one topic revised when this began
  const isOn = (T, subjectId, topicId) => { const e = T[topicId]; return e ? !!e.on : !topicId || !!START[topicId]; };
  PC.revisedAt = (topicId) => { const e = (A.state.cardTopics || {})[topicId]; return e ? e.t || 0 : START[topicId] || 0; };
  PC.topicOn = (subjectId, topicId) => isOn(A.state.cardTopics || {}, subjectId, topicId) && !(allLate(topicId) && !PC.mocksOver() && !(A.state.cardTopics || {})[topicId]);
  PC.setTopic = (topicId, on) => { (A.state.cardTopics = A.state.cardTopics || {})[topicId] = { on: on ? 1 : 0, t: Date.now() }; };
  // topics switched on by hand take turns, so one learnt today is not stuck behind the last one's cards
  PC.chosen = (c) => { const e = (A.state.cardTopics || {})[c.topicId]; return !!(e && (e.on || (e.parts || []).length)); };
  // big question cards (ma-big-) take a few minutes each, so Today gives one new one a day, before the quick Maths ones.
  // The rest wait at the back
  PC.long = (c) => isPlay(c) && /^ma-big-/.test(c.pid || '');
  PC.spread = (list, now) => {
    const big = list.filter(PC.long); if (!big.length) return list;
    const t0 = F.dayStart(now), rest = list.filter((c) => !PC.long(c));
    if (!(A.state.revlog || []).some((r) => r.t >= t0 && r.q === 'new' && /^play-ma-big-/.test(r.c))) { const i = rest.findIndex((c) => c.subjectId === 'maths'); rest.splice(i < 0 ? rest.length : i, 0, big.shift()); }
    return rest.concat(big);
  };
  A.acts.fcLearnt = (el) => {
    const tt = A.topic(el.dataset.topic); if (!tt) return; const on = !PC.topicOn(tt.subject.id, tt.topic.id), name = tt.topic.name;
    PC.setTopic(tt.topic.id, on); A.save(); A.render();
    A.toast(on ? name + ' is in Today now' : name + ' is out of Today. Its progress is kept');
  };
  // everything Today must not offer
  PC.holder = (now) => { const wait = PC.waiting(now), T = A.state.cardTopics || {}; return (c) => (isPlay(c) && !IDX[c.pid]) || !(isOn(T, c.subjectId, c.topicId) || A.parts.card(c)) || wait(c) || A.parts.short(c).length > 0; }; // half a topic: only the cards on the parts that are done, and no card that also needs a topic not revised yet (parts.js)
  PC.held = (c, now) => PC.holder(now)(c);

  /* ---------- the new cards join the save, the old ones are set aside ---------- */
  // Runs every time a save is opened, arrives from the cloud or is merged, and gives the same result every time.
  const oldPids = (c) => (byOld[c.subjectId] ? byOld[c.subjectId][F.noteKey(c.front)] : null);
  const goes = (c) => !isPlay(c) && !c.kept && byOld[c.subjectId] && (oldPids(c) || dropped[c.subjectId].has(F.noteKey(c.front)));
  const when = (c) => c.sched || (c.reps ? c.mod || c.created || 1 : 0);
  // several old cards can become one: it takes the progress of the weakest one that has been studied
  const progress = (olds) => {
    const seen = olds.filter((c) => (c.reps || 0) > 0 && (c._was || c.queue) !== 'new'); if (!seen.length) return null;
    const strength = (c) => (/learn/.test(c._was || c.queue) ? 0 : c.ivl || 1), c = seen.sort((a, b) => strength(a) - strength(b) || (a.due || 0) - (b.due || 0) || (a.id < b.id ? -1 : 1))[0];
    return { queue: c.queue === 'suspended' ? c._was || 'review' : c.queue, ivl: c.ivl || 0, ease: c.ease || 0, step: c.step || 0, due: c.due, reps: c.reps, lapses: c.lapses || 0, sched: Math.max(...seen.map(when)) };
  };
  A.upgradeCards = (st) => {
    if (!st || !st.subjects) return false;
    A.cardFix.adopt(st);
    st.cards = st.cards || []; const aside = {}, now = Date.now(); let moved = 0;
    (st.cardsOld || []).forEach((c) => { aside[c.id] = c; });
    st.cards = st.cards.filter((c) => {
      if (!goes(c)) return true;
      const o = aside[c.id];
      if (!o || when(c) > when(o)) aside[c.id] = Object.assign({}, c, { aside: (o && o.aside) || now });
      moved++; return false;
    });
    st.cardsOld = Object.values(aside);
    const have = {}, olds = {}, gone = st.playGone || {}, to = {};
    st.cards.forEach((c) => { if (isPlay(c)) have[c.pid] = c; });
    st.cardsOld.forEach((c) => { const p = oldPids(c); if (!p) return; to[c.id] = idOf(p[0]); p.forEach((pid) => (olds[pid] = olds[pid] || []).push(c)); });
    // answers already given on an old card count for the new one: today's numbers, recall and the last 14 days
    if (st.cardsOld.length) (st.revlog || []).forEach((r) => { if (to[r.c]) r.c = to[r.c]; });
    Object.values(IDX).forEach((d) => {
      if (gone[d.pid]) return;
      const s = st.subjects.find((x) => x.id === d.subj), t = s && s.topics.find((x) => x.id === d.topicId); if (!s) return;
      const deck = s.name + '::' + (t ? t.name : 'Unsorted'), tags = d.tier < 3 ? ['feb-mock'] : ['after-mock'];
      let c = have[d.pid];
      if (!c) { c = { id: idOf(d.pid), pid: d.pid, type: 'play', front: d.name, back: '', points: [], queue: 'new', due: 0, ivl: 0, ease: 0, reps: 0, lapses: 0, step: 0, html: false, _v: 2, created: now, mod: now }; st.cards.push(c); moved++; }
      Object.assign(c, { front: d.name, deck, subjectId: d.subj, topicId: d.topicId, tags, pos: d.pos });
      const p = olds[d.pid] && progress(olds[d.pid]);
      if (p && p.sched > (c.sched || 0)) { delete c._was; delete c.gr; Object.assign(c, p); }
    });
    // three new Maths cards a day (Leith, Dec 2026); only a number nobody chose is changed
    const nb = (st.cardPrefs || {}).newBy; if (!st.mathsPace3) { st.mathsPace3 = 1; if (nb && nb.maths === 5) nb.maths = 3; }
    return moved > 0;
  };

  /* ---------- old cards: bring back, put away ---------- */
  PC.bringBack = (match) => {
    const st = A.state, back = (st.cardsOld || []).filter(match), ids = new Set(back.map((c) => c.id)), now = Date.now();
    st.cardsOld = (st.cardsOld || []).filter((c) => !ids.has(c.id));
    back.forEach((c) => { delete c.aside; c.kept = now; c.mod = now; st.cards.push(c); });
    return back.length;
  };
  PC.putAway = (match) => {
    const now = Date.now(); let n = 0;
    F.all().forEach((c) => { if (c.kept && match(c)) { delete c.kept; c.mod = now; n++; } });
    if (n) A.upgradeCards(A.state);
    A.state.cardsOld.forEach((c) => { if (match(c)) { c.aside = now; } });
    return n;
  };
  // two copies of the save: a card is where its latest move put it
  PC.mergeOld = (a, b, out) => {
    const by = {};
    (a.cardsOld || []).concat(b.cardsOld || []).forEach((c) => { const o = by[c.id]; if (!o) { by[c.id] = c; return; } const w = when(c) > when(o) ? c : o; by[c.id] = Object.assign({}, w, { aside: Math.max(c.aside || 0, o.aside || 0) }); });
    out.cards = out.cards.filter((c) => { const o = by[c.id]; if (!o) return true; if (c.kept && c.kept > (o.aside || 0)) { delete by[c.id]; return true; } if (when(c) > when(o)) by[c.id] = Object.assign({}, c, { aside: o.aside, kept: undefined }); return false; });
    out.cardsOld = Object.values(by).filter((c) => !(out.cardDel[c.id]));
    out.playGone = Object.assign({}, a.playGone || {}, b.playGone || {});
    const notes = Object.assign({}, a.cardNotes || {}); Object.keys(b.cardNotes || {}).forEach((k) => { if (!notes[k] || (b.cardNotes[k].t || 0) > (notes[k].t || 0)) notes[k] = b.cardNotes[k]; });
    out.cardNotes = notes;
    A.cardFix.merge(a, b, out); A.climb.merge(a, b, out);
    const T = Object.assign({}, a.cardTopics || {}); Object.keys(b.cardTopics || {}).forEach((k) => { if (!T[k] || (b.cardTopics[k].t || 0) > (T[k].t || 0)) T[k] = b.cardTopics[k]; });
    out.cardTopics = T;
    return out;
  };

  /* ---------- scheduling: Areté grades it, from the marks and the time ---------- */
  // New: back in 4 days for full marks, 9 if it was quick too, tomorrow for half. Less than half is learnt in this session
  // (PC.LEARN). After that the usual intervals, except that half marks halves the wait.
  /* Leith, 28 Dec 2026: "i have no clue what this is. its gonna show me the answer then imma do a lot of cards afterwards so
     imma forget". A missed card came back once, ten minutes later, and then waited for tomorrow even if it was missed again.
     Now it comes back after about 3 other cards until it gets full marks, then once more after about 10, and only then waits for
     tomorrow. GOES is the most times one card is asked in a day, so a hard one cannot take over. The gaps are counted in cards,
     not minutes, in s.gap (F.grade). A big Maths question takes minutes, so it is asked once more at most. */
  PC.LEARN = { GAPS: [3, 10], GOES: 4, LONG: 2 };
  PC.gap = (c) => PC.LEARN.GAPS[Math.min(c.step || 0, PC.LEARN.GAPS.length - 1)];
  PC.next = (c, g, now, h) => {
    const q = c.queue || 'new', ease = c.ease || h.p.startEase;
    const day = F.dayStart(now), n = (c.goes && c.goes.d === day ? c.goes.n : 0) + 1, goes = { d: day, n }; // times asked today
    if (g === 0 && !/learn/.test(q)) return Object.assign({ queue: q === 'new' ? 'learn' : 'relearn', step: 0, goes, due: now + 3 * 60000, ease: q === 'new' ? ease : Math.max(1.3, ease - 0.2), ivl: 0 }, q === 'new' ? {} : { lapses: (c.lapses || 0) + 1 });
    if (/learn/.test(q)) {
      const step = g < 2 ? 0 : (c.step || 0) + 1;
      if (step >= PC.LEARN.GAPS.length || n >= (PC.long(c) ? PC.LEARN.LONG : PC.LEARN.GOES)) return h.toReview(1, { ease, goes }, 1, 1);
      return { queue: q, step, goes, due: now + (step ? 10 : 3) * 60000, ease, ivl: 0 };
    }
    if (q === 'new') return g === 1 ? h.toReview(1, { ease }, 1, 1) : g === 2 ? h.toReview(4, { ease }, 3, 5) : h.toReview(9, { ease }, 8, 10);
    if (g === 1) { const n = Math.max(1, Math.round((c.ivl || 1) / 2)); return h.toReview(n, { ease: Math.max(1.3, ease - 0.15) }, n, n); }
    return null; // Good and Easy on a review: as every other card
  };

  /* ---------- the card itself: one page, kept open between cards ---------- */
  let box = null, ready = null, shown = '';
  const frame = () => {
    if (ready) return ready;
    box = document.createElement('div'); box.id = 'playbox'; box.hidden = true;
    box.style.cssText = 'position:fixed;inset:0;z-index:60;background:#0c0c0c';
    box.innerHTML = '<iframe title="Card" src="play/index.html" allow="clipboard-write" style="display:block;border:0;width:100%;height:100%"></iframe>';
    document.body.append(box);
    ready = new Promise((ok, no) => {
      const f = box.firstChild, t0 = Date.now();
      const look = setInterval(() => { let w = null; try { w = f.contentWindow && f.contentWindow.PLAY; } catch (e) { /* not ours yet */ } if (w) { clearInterval(look); ok(w); } else if (Date.now() - t0 > 20000) { clearInterval(look); no(new Error('The card page did not load')); } }, 30);
    });
    ready.catch(() => { box.remove(); box = null; ready = null; });
    return ready;
  };
  PC.page = frame; // card-fixes.js reads and checks cards on it
  PC.warm = () => { frame().catch(() => {}); }; // the page is there before the first card is dealt
  PC.hide = () => { shown = ''; if (box && !box.hidden) { box.hidden = true; try { box.firstChild.contentWindow.PLAY.clear(); } catch (e) { /* not loaded */ } } };
  const words = (n) => (n === 1 ? 'tomorrow' : 'in ' + (n < 30 ? n + ' days' : n < 365 ? Math.round(n / 30) + (Math.round(n / 30) === 1 ? ' month' : ' months') : 'over a year'));
  const backIn = (s, c, g, left) => {
    if (s.cram && !PC.counts(c)) return g === 0 ? ((s.re || {})[c.id] ? 'It is <b>back tomorrow</b>.' : 'It comes back <b>at the end of this run</b>.') : 'You played this one early, so its next date stays the same.';
    const n = F.next(c, g, Date.now(), false);
    if (/learn/.test(n.queue)) { const k = PC.gap(n); return left > k + 1 ? `It comes back <b>after about ${k} more cards</b>.` : 'It comes back <b>later in this session</b>.'; }
    return `It is <b>back ${words(n.ivl)}</b>.`;
  };
  // in a whole-topic run, a card you have not met or that is due counts; one that is not due yet keeps its date
  PC.counts = (c) => c.queue === 'new' || /learn/.test(c.queue) || (c.queue === 'review' && c.due <= Date.now());

  PC.show = (s, c) => {
    const d = IDX[c.pid], key = c.id + ':' + s.n + ':' + s.shown;
    if (shown === key) return; shown = key;
    const cn = s.sprint || s.cram ? null : F.counts(s.deck), left = cn ? cn.new + cn.learn + cn.review : s.list.length;
    const seen = JSON.parse(JSON.stringify(c.seen || {}));
    frame().then((page) => {
      if (shown !== key) return;
      box.hidden = false;
      return page.show({
        pid: c.pid, file: d.file, lv: c.lv || (c.reps && d.subj === 'cs' ? 'Q' : undefined), seen, // a card studied before it had levels does not go back to J
        // Learn comes once, before the first question on a card never answered (reps). `met` lives in the session, not on the card
        first: !c.reps && !(s.met || {})[c.id], learnFile: (P.learn || []).includes(d.topicId) ? 'learn-' + d.topicId + '.js' : '',
        learnt: (ms) => { (s.met = s.met || {})[c.id] = 1; if (s.sprint) s.start += ms; F.keep(); }, // a sprint's clock stops while you learn
        left, done: s.n, deck: s.cram || '', again: /learn/.test(c.queue) || !!(s.re || {})[c.id], fix: A.cardFix.of(c.pid),
        canUndo: s.undo.length > 0, get clock() { return s.sprint ? s.start : 0; }, note: (A.state.cardNotes || {})[c.pid] || null,
        backIn: (g) => backIn(s, c, g, left),
        close: () => { PC.settle(); A.acts.fcClose(); },
        undo: () => F.undo(),
        graded: (g, top) => A.cardGrade.say(c, g, top, s.cram && !PC.counts(c) ? 'cram' : c.queue),
        // marked: kept at once, so closing the app now does not lose the answer
        marked: (r) => { s.pend = { id: c.id, g: r.g, lv: r.lv, seen, ms: r.ms, got: r.got, total: r.total, top: r.top }; s.flipped = true; F.keep(); },
        next: () => { if (PC.settle()) A.render(); },
        say: (n) => { const all = (A.state.cardNotes = A.state.cardNotes || {}); if (n.v || n.txt) all[c.pid] = Object.assign({ t: Date.now() }, n); else delete all[c.pid]; A.save(); A.cardFix.soon(); }
      });
    }).catch((e) => {
      if (shown !== key) return; shown = '';
      if (box) box.hidden = true;
      const host = document.getElementById('playhost');
      if (host) host.innerHTML = `<h1>This card <i>did not load</i></h1><p class="soft">${esc(navigator.onLine ? 'Something went wrong fetching it.' : 'You are offline and this card is not saved on this device yet.')} Your progress is safe.</p><p class="acts"><button class="go" data-act="playRetry">Try again</button><button class="ghost" data-act="playSkip">Skip it for now</button><a class="ghost" href="#/cards">Back to the decks</a></p>`;
      if (window.console) console.error(e);
    });
  };
  A.acts.playRetry = () => { shown = ''; A.render(); };
  A.acts.playSkip = () => { const s = A.ui.review; if (!s) return; s.skip = (s.skip || []).concat(s.cur); if (s.list.length) s.list.shift(); F.advance(); F.keep(); A.render(); };
  // the answer waiting in the session goes into the schedule, then the next card
  PC.settle = () => {
    const s = A.ui.review, p = s && s.pend; if (!p) return false;
    const c = F.all().find((x) => x.id === p.id); s.pend = null;
    if (!c || s.cur !== p.id) { s.flipped = false; F.keep(); return false; }
    shown = ''; s.played = p; s.flipped = true; F.grade(p.g); s.played = null; F.keep();
    return true;
  };
  A.acts.fcPlayOne = (el) => F.start('', false, { ids: [el.dataset.id], label: el.dataset.name || 'One card' });
  addEventListener('hashchange', () => { if (!/^#\/cards\/(study|review)/.test(location.hash)) PC.hide(); });
})();
