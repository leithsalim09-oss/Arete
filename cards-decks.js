/* Cards arranged like the specification: one deck per topic (Subject::Topic, optional ::Sub-deck), listed in spec
   order, each deck graded, and Redo. The pages are drawn by v4/cards.js and v4/decks.js.
   Plan: plans/cards-redesign.md. Format: docs/flashcards.md. */
(function () {
  const A = window.A, F = A.fc, esc = A.esc;
  const MATURE = 21; // days: Anki's "mature", what memorised means here
  const plain = (s) => String(s || '').replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\{\{c\d+::([\s\S]*?)(::[^}]*)?\}\}/g, '[$1]').replace(/\s+/g, ' ').trim();

  /* ---------- deck names ---------- */
  F.cleanSub = (s) => String(s || '').replace(/::/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 60);
  F.deckFor = (sid, tid, sub) => {
    const s = A.subject(sid), t = s && s.topics.find((x) => x.id === tid);
    if (!s) return 'Default';
    const base = s.name + '::' + (t ? t.name : 'Unsorted'), x = F.cleanSub(sub);
    return x ? base + '::' + x : base;
  };
  F.subOf = (c) => { const p = c.deck.split('::'); return p.length > 2 ? p.slice(2).join(' / ') : ''; };
  const ORDER = ['cs', 'econ', 'maths'];
  F.subjects = () => A.state.subjects.slice().sort((a, b) => { const x = ORDER.indexOf(a.id), y = ORDER.indexOf(b.id); return (x < 0 ? 9 : x) - (y < 0 ? 9 : y); });

  /* ---------- deck grade, B to S ----------
     memorised = a review card with an interval of 21 days or more. Recall = good answers on reviews in the last 60 days
     (needs 5 or more reviews to count). S = every card memorised, none learning, no leeches, recall 90%+. */
  F.deckGrade = (cards) => {
    cards = cards.filter((c) => c.queue !== 'suspended');
    const total = cards.length;
    if (!total) return null;
    const ids = new Set(cards.map((c) => c.id)), t0 = Date.now() - 60 * A.DAY;
    const rl = (A.state.revlog || []).filter((r) => r.q === 'review' && r.t >= t0 && ids.has(r.c));
    const rec = rl.length >= 5 ? Math.round((100 * rl.filter((r) => r.g > 0).length) / rl.length) : null;
    const rev = (d) => cards.filter((c) => c.queue === 'review' && c.ivl >= d).length;
    const seen = cards.filter((c) => c.queue !== 'new').length, mature = rev(MATURE), d7 = rev(7), d3 = rev(3);
    const learning = cards.filter((c) => c.queue === 'learn' || c.queue === 'relearn').length, leech = cards.filter((c) => c.tags.indexOf('leech') >= 0).length;
    const recOk = (p) => rec === null || rec >= p;
    let g = 'E';
    if (mature === total && !learning && !leech && recOk(90)) g = 'S';
    else if (mature >= 0.9 * total && recOk(90)) g = 'A*';
    else if (mature >= 0.8 * total && recOk(85)) g = 'A';
    else if (d7 >= 0.8 * total) g = 'B';
    else if (seen === total && d3 >= 0.5 * total) g = 'C';
    else if (seen >= 0.25 * total) g = 'D';
    const need = (share, have) => Math.max(1, Math.ceil(share * total) - have), pl = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
    let next = '';
    if (g === 'E') next = 'Learn ' + pl(need(0.25, seen), 'more card') + ' before the next step';
    else if (g === 'D') next = seen < total ? 'Learn the last ' + pl(total - seen, 'new card') : pl(need(0.5, d3), 'more card') + ' to 3 days';
    else if (g === 'C') next = pl(need(0.8, d7), 'more card') + ' to 7 days for B';
    else if (g === 'B') next = mature < 0.8 * total ? pl(need(0.8, mature), 'more card') + ' memorised (21 days) for A' : 'Recall ' + rec + '%, needs 85% for A';
    else if (g === 'A') next = mature < 0.9 * total ? pl(need(0.9, mature), 'more card') + ' memorised for A*' : 'Recall ' + rec + '%, needs 90% for A*';
    else if (g === 'A*') next = mature < total ? pl(total - mature, 'card') + ' still to memorise for S' : learning ? pl(learning, 'card') + ' in learning' : leech ? pl(leech, 'leech') + ' to fix' : 'Recall ' + rec + '%, needs 90% for S';
    else next = 'Fully memorised. Keep reviewing to hold S.';
    return { g: A.shownGrade(g), low: g, total, // no C, D or E is ever shown (Leith, 26 Dec 2026). low is only for the sums
      seen, mature, learning, leech, rec, prog: mature / total, next };
  };
  F.topicCards = (tid) => F.all().filter((c) => c.topicId === tid);
  // what a topic's flashcard deck says about it, on the rating scale: the deck grade's floor plus a little for progress.
  // Needs 5 cards. A.topicGrade (grades.js) shows its letter; what cards add to a rating is in card-ratings.js.
  A.cardMemory = (tid) => {
    const held = A.playCards.waiting(), cards = F.topicCards(tid).filter((c) => !held(c) || c.queue !== 'new'); // a deck waiting for after the mocks says nothing yet
    if (cards.length < 5) return null;
    const d = F.deckGrade(cards);
    return d ? { g: d.g, r: A.GRADE_FLOOR[d.low] + 60 * d.prog } : null;
  };

  /* ---------- the subject's S line ---------- */
  const dayBefore = (key) => { const d = new Date(A.fromKey(key)); d.setDate(d.getDate() - 1); return d; };
  const fmt = (d) => d.toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'long' });
  // { by: every deck at S, learn: every card learnt by, pace: new cards a day that takes, unseen }, or null with no exam date.
  // A new card takes about a month of reviews to be memorised, so every card should be learned a month before the S date
  F.sLine = (s, cards) => {
    const ex = A.examDateOf(s); if (!ex) return null;
    const sBy = dayBefore(ex), learnBy = new Date(sBy.getTime() - 30 * A.DAY), unseen = cards.filter((c) => c.queue === 'new').length;
    const days = Math.max(0, Math.ceil((learnBy.getTime() - Date.now()) / A.DAY));
    return { by: fmt(sBy), learn: fmt(learnBy), pace: unseen && days ? Math.ceil(unseen / days) : 0, unseen };
  };

  /* ---------- Manage cards. The table, every deck and a topic's own page are v4/cards.js and v4/decks.js ---------- */
  A.routes['cards/manage'] = A.routes.cards;
  // cards Claude replaced with corrected ones are tagged delete-me; one button clears them
  const isOld = F.isOld = (c) => (c.tags || []).indexOf('delete-me') >= 0;
  A.acts.fcDelOld = () => {
    const r = F.remove(isOld); A.save(); A.render();
    A.toast(r.cards + (r.cards === 1 ? ' old card deleted' : ' old cards deleted'));
  };
  /* ---------- Redo: a topic, a subject, or the cards you got wrong lately ---------- */
  F.wrongIds = (cards) => {
    const ids = new Set(cards.filter((c) => c.queue !== 'suspended').map((c) => c.id)), t0 = Date.now() - 7 * A.DAY, out = new Set();
    (A.state.revlog || []).forEach((r) => { if (r.t >= t0 && r.g <= 1 && ids.has(r.c)) out.add(r.c); });
    return Array.from(out);
  };
  const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); const x = a[i]; a[i] = a[j]; a[j] = x; } return a; };
  /* ---------- the old cards, set aside when the ones you play took over ---------- */
  A.routes['cards/old'] = {
    render(q) {
      const old = A.state.cardsOld || [], back = F.all().filter((c) => c.kept), tid = q.t || '', all = old.concat(back).filter((c) => !tid || c.topicId === tid);
      const by = {}, order = []; all.sort((a, b) => (a.deck < b.deck ? -1 : a.deck > b.deck ? 1 : (a.pos || 0) - (b.pos || 0))).forEach((c) => { if (!by[c.deck]) { by[c.deck] = []; order.push(c.deck); } by[c.deck].push(c); });
      const row = (c) => `<div class="line" style="flex-wrap:nowrap;gap:10px;padding:10px 0"><div style="flex:1 1 0;min-width:0"><div style="font-size:15px;font-weight:600;overflow-wrap:anywhere">${esc(plain(c.type === 'reverse' ? c.back : c.front).slice(0, 180))}</div><div class="mono muted" style="font-size:11px;margin-top:2px">${c.kept ? 'BACK IN YOUR DECKS' : c.reps ? A.plural(c.reps, 'review').toUpperCase() : 'NEVER STUDIED'}</div></div><button class="btn ghost sm" data-act="${c.kept ? 'fcPutAway' : 'fcBring'}" data-id="${c.id}" style="flex:none">${c.kept ? 'Put away' : 'Bring back'}</button></div>`;
      const tt = tid && A.topic(tid);
      return `<section><a class="mono muted" href="#/cards/${tid ? 'topic?id=' + esc(tid) : 'manage'}" style="font-size:12px">${tt ? esc(tt.topic.name.toUpperCase()) : 'MANAGE CARDS'}</a><h1 class="h1" style="margin-top:8px">Old cards</h1><p class="note">The cards you play replaced these. Nothing was deleted: bring back any you miss, with the progress it had.</p></section>
        ${order.map((d) => `<section class="panel"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;align-items:center"><h2 class="label">${esc(d.replace(/::/g, ' / '))} (${by[d].length})</h2>${by[d].some((c) => !c.kept) ? `<button class="btn ghost sm" data-act="fcBring" data-deck="${esc(d)}">Bring back all of them</button>` : ''}</div>${by[d].map(row).join('')}</section>`).join('') || '<section class="panel"><p class="note">No old cards here.</p></section>'}`;
    }
  };
  const pickOld = (el) => (c) => (el.dataset.id ? c.id === el.dataset.id : c.deck === el.dataset.deck);
  A.acts.fcBring = (el) => { const n = A.playCards.bringBack(pickOld(el)); A.save(); A.render(); A.toast(A.plural(n, 'card') + ' back in your decks'); };
  A.acts.fcPutAway = (el) => { A.playCards.putAway(pickOld(el)); A.save(); A.render(); A.toast('Put away again'); };
  A.acts.fcRedo = (el) => {
    const tt = el.dataset.topic ? A.topic(el.dataset.topic) : null, sub = el.dataset.subject ? A.subject(el.dataset.subject) : null;
    const cards = tt ? F.topicCards(tt.topic.id).filter((c) => !A.parts.short(c).length) : sub ? F.all().filter((c) => c.subjectId === sub.id) : [];
    const ids = el.dataset.mode === 'wrong' ? F.wrongIds(cards) : cards.filter((c) => c.queue !== 'suspended').map((c) => c.id);
    const name = tt ? tt.topic.name : sub ? sub.name : '';
    F.start(tt ? F.deckFor(tt.subject.id, tt.topic.id) : sub ? sub.name : '', false, { ids: shuffle(ids), label: (el.dataset.mode === 'wrong' ? 'Redo the ones I got wrong: ' : tt && cards.some((c) => c.type === 'play') ? '' : 'Redo: ') + name, empty: 'No cards to redo here' });
  };
})();
