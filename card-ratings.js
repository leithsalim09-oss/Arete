/* What your flashcards add to a topic rating and a subject rating. Rules and numbers: docs/card-ratings.md.
   Nothing is added up card by card: the cards' part is worked out from how well you know the deck right now, on top of
   the rating your questions gave you. So it cannot creep up over hundreds of cards, undo takes an answer back, two
   devices agree, and the rating from your questions is never written over.
   - A card answered right always moves the rating up (or leaves it, at the ceiling) and a miss always moves it down.
   - A card you have not played yet counts for nothing, up or down.
   - Cards alone stop at CEIL, inside grade A. A* has to come from questions. */
(function () {
  const A = window.A;
  const R = (A.cardRate = {});
  R.CEIL = 1750;      // the most cards can lift a rating to
  R.MISS = 150;       // points off if every card in the deck was missed last time
  R.SHARE = 0.35;     // the cards' weight on a topic whose rating is certain; it is 1 on a topic with no questions done
  R.MIN_TOPIC = 3; R.MIN_SUBJECT = 5; // cards played before they give a rating where questions have not
  const SMALL = 8;    // a deck smaller than this counts as this many, so one or two cards do not make a grade
  const FULL = 60;    // days between reviews at which a card counts as fully known

  /* ---------- one card: how well it is known now, 0 to 1, and whether the last answer was a miss ---------- */
  const card = (c, log, now) => {
    let days = 0, last = 0, miss = false;
    // the longest gap reached since the last miss. A review brought forward to fit before an exam does not lower it
    log.forEach((r) => {
      const ivl = r.ivl > 0 ? r.ivl : 0;
      last = r.t; miss = r.g === 0;
      days = r.g === 0 ? 0 : r.g === 1 ? ivl : Math.max(days, ivl, r.last > 0 ? r.last : 0);
    });
    if (!log.length) { miss = c.queue === 'relearn'; last = c.queue === 'review' && c.due ? c.due - (c.ivl || 0) * A.DAY : c.sched || now; }
    if (miss) return { s: 0, miss: 1 };
    days = Math.max(days, c.queue === 'review' ? c.ivl || 0 : 0, 0.2);
    const recall = 1 / (1 + Math.max(0, now - last) / A.DAY / (9 * days)); // 0.9 on the day it is due, then fading
    return { s: Math.min(1, Math.log(1 + days) / Math.log(1 + FULL)) * Math.min(1, recall / 0.9), miss: 0 };
  };

  /* ---------- every deck at once, kept until an answer or a card changes ---------- */
  const none = { total: 0, played: 0, known: 0, missed: 0 };
  let kept = null, saves = 0;
  const pools = (now) => {
    const st = A.state, log = st.revlog || [], end = log[log.length - 1], cards = st.cards || [];
    const key = [saves, Math.floor(now / 60000), cards.length, log.length, end ? end.id : ''].join('|');
    if (kept && kept.st === st && kept.key === key) return kept;
    const by = {}, topics = {}, subjects = {};
    log.forEach((r) => { if (r.q !== 'cram') (by[r.c] = by[r.c] || []).push(r); });
    cards.forEach((c) => {
      if (c.queue === 'suspended' || (c.tags || []).indexOf('delete-me') >= 0) return;
      const mine = by[c.id] || [], x = c.queue !== 'new' ? card(c, mine, now) : null;
      [[topics, c.topicId], [subjects, c.subjectId]].forEach(([m, id]) => {
        if (!id) return;
        const p = m[id] = m[id] || Object.assign({}, none);
        p.total++; if (x) { p.played++; p.known += x.s; p.missed += x.miss; }
      });
    });
    return (kept = { st, key, topics, subjects });
  };
  R.topic = (id, now) => pools(now || Date.now()).topics[id] || none;
  R.subject = (id, now) => pools(now || Date.now()).subjects[id] || none;

  /* ---------- a rating with its cards ---------- */
  // q: the rating from questions. w: how much the cards count, 0 to 1. p: the deck
  R.add = (q, w, p) => {
    if (!p.played) return q;
    const n = Math.max(SMALL, p.total);
    return q + w * (Math.max(0, R.CEIL - q) * Math.sqrt(p.known / n) - R.MISS * p.missed / n);
  };
  // the surer the questions are about a topic, the less its cards count
  R.weight = (rd) => R.SHARE + (1 - R.SHARE) * A.clamp((rd - A.MIN_RD) / (A.START_RD - A.MIN_RD), 0, 1);

  // "mix" is the rating Areté shows. Kept in the save as well, for the Claude connector, which cannot work it out
  const note = (id, now) => {
    const t = A.topicNow(id, now); if (!t.rated) return;
    const s = A.tstate(id), key = A.dayKey(now), r = Math.round(t.r * 10) / 10;
    A.state.ratings[id] = Object.assign({}, s, { mix: r, cardN: t.cards, hist: (s.hist || []).filter((h) => h[0] !== key).concat([[key, r]]).slice(-150) });
  };
  R.note = note;

  /* ---------- a card has just been answered ---------- */
  A.cardPlay = (c) => {
    const now = Date.now(), id = c.topicId;
    A.markActive(now);
    if (!id || !A.topic(id)) return;
    kept = null;
    const cur = A.state.ratings[id];
    if (cur && cur.last) { // work on the topic, so its rating stops rusting and its grade stops slipping
      if (A.settleGrade) A.settleGrade(id, now);
      const s = A.state.ratings[id], e = A.eff(s, now);
      A.state.ratings[id] = Object.assign({}, s, { r: e.r, rd: e.rd, last: now });
    }
    note(id, now);
  };

  /* ---------- once: cards used to add or take 4 points on the stored rating ---------- */
  // Those points come off, or they would count twice: a topic goes back to what its last question or paper left it at.
  // The old ratings are kept in state.cardRatesBackup.
  A.upgradeCardRates = (st) => {
    if (!st || st.cardRates1) return false;
    st.cardRates1 = Date.now();
    const lastM = {}, topicOf = {}, plays = {};
    (st.matches || []).forEach((m) => { if (Number.isFinite(m.after) && (!lastM[m.topicId] || m.ts > lastM[m.topicId].ts)) lastM[m.topicId] = m; });
    (st.cards || []).forEach((c) => { topicOf[c.id] = c.topicId; });
    (st.revlog || []).forEach((r) => { const id = topicOf[r.c], m = lastM[id]; if (m && r.t > m.ts && r.q !== 'cram') plays[id] = (plays[id] || 0) + 1; });
    const old = {};
    Object.keys(plays).forEach((id) => {
      const s = st.ratings[id], m = lastM[id]; if (!s || !s.n) return;
      const d = s.r - m.after; if (!d || Math.abs(d) > 4 * plays[id] + 0.5) return; // more than cards could have done: leave it
      old[id] = s; st.ratings[id] = Object.assign({}, s, { r: m.after });
    });
    if (Object.keys(old).length) st.cardRatesBackup = { at: st.cardRates1, ratings: old };
    return true;
  };
  // the cards already played get into the saved ratings and today's snapshot when the app opens
  R.refresh = () => {
    const now = Date.now(), p = pools(now).topics; let changed = false;
    Object.keys(p).forEach((id) => {
      if (!p[id].played || !A.topic(id)) return;
      const s = A.tstate(id), t = A.topicNow(id, now);
      if (t.rated && (s.mix == null || Math.abs(s.mix - t.r) >= 1 || s.cardN !== t.cards)) { note(id, now); changed = true; }
    });
    return changed;
  };
  const save = A.save;
  A.save = function () { saves++; return save.apply(this, arguments); };
})();
