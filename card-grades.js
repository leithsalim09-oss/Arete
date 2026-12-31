/* A grade for every single card (Leith, 31 Dec 2026). Rules: docs/play-cards.md, "A grade on every card".
   It says how well that card is known and nothing else: dates, the deck grade and the ratings do not read it.
   card.gr = { s: the grade, 0 to 3, t: when the card was last seen }. */
(function () {
  const A = window.A, F = A.fc, G = (A.cardGrade = {});
  G.LIST = ['', 'B', 'A', 'A*'];
  G.APART = 7; // days a card has to go unseen before the right answer that makes it A*

  // one answer. g: 0 Again to 3 Easy, where 2 and 3 are full marks. top: it was the hardest question the card has.
  // how: 'learn' (you had just been shown the answer), 'cram' (played early), or anything else
  G.step = (gr, g, top, how, now) => {
    const s = gr ? gr.s : 0, away = gr && gr.t ? Math.round((F.dayStart(now) - F.dayStart(gr.t)) / A.DAY) : 0;
    let n = s;
    if (g === 0) n = 0;
    else if (how === 'learn' || how === 'cram') n = s; // neither shows you would know it cold
    else if (g === 1) n = Math.max(0, s - 1);
    else n = Math.max(s, !top ? 1 : s >= 2 && away >= G.APART ? 3 : 2);
    return { s: n, t: now };
  };
  const how = (q) => (/learn/.test(q) ? 'learn' : q);

  // cards played before grades began: worked out from the answers still in the log. The log does not say which question was
  // asked, but a card on K that has been right twice since its last miss must have been asked K from then on
  const past = (c, log) => {
    if (!c.reps) return { s: 0, t: 0 };
    let gr = null, right = 0;
    log.forEach((r) => {
      gr = G.step(gr, r.g, c.type !== 'play' || (c.lv === 'K' && right >= 2), how(r.q), r.t);
      if (r.g === 0) right = 0; else if (r.g > 1) right++;
    });
    return gr || { s: c.queue === 'review' ? 1 : 0, t: c.sched || 0 };
  };
  const logOf = (ids) => { const by = {}; (A.state.revlog || []).forEach((r) => { if (ids.has(r.c)) (by[r.c] = by[r.c] || []).push(r); }); return by; };
  const read = (c, by) => c.gr || past(c, by[c.id] || []);

  // { g: '', 'B', 'A' or 'A*', met: it has been answered }, by card id
  G.of = (cards) => {
    const old = cards.filter((c) => !c.gr && c.reps), by = old.length ? logOf(new Set(old.map((c) => c.id))) : {}, out = {};
    cards.forEach((c) => { const gr = read(c, by); out[c.id] = { g: c.queue === 'new' ? '' : G.LIST[gr.s], met: c.queue !== 'new' && !!c.reps }; });
    return out;
  };
  // what an answer would do to a card, and doing it. Called before the answer is in the log
  G.next = (c, g, top, q, now) => G.step(read(c, c.gr ? {} : logOf(new Set([c.id]))), g, c.type !== 'play' || top, how(q), now || Date.now());

  // the line on a marked card
  G.say = (c, g, top, q) => {
    const was = G.of([c])[c.id].g, now = G.LIST[G.next(c, g, top, q).s];
    if (now === was) return '';
    return now ? ` This card is now <b>${now}</b>.` : ' This card loses its grade until you get it right again.';
  };
})();
