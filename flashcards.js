/* Flashcards that work like Anki.
   Decks (with :: subdecks), new / learning / review queues, daily limits, learning and relearning steps,
   Again / Hard / Good / Easy with Anki's SM-2 scheduler (the "v3" defaults), the next interval on each button,
   Basic, Basic and reversed, Cloze and mark-scheme cards, images and diagrams, CSV / Anki text import
   (re-importing updates cards with the same front and keeps their progress), undo, suspend and leech tagging.
   The full format is in docs/flashcards.md. */
(function () {
  const A = window.A;
  const F = (A.fc = {});
  const MIN = 60000, HOUR = 3600000;

  /* ---------- deck options (one preset for every deck, Anki's defaults) ---------- */
  // newBy: new cards a day for each subject (the paces agreed in December 2026: Comp Sci first). newPerDay is for any
  // deck that is not a subject's.
  F.DEF = { newBy: { cs: 15, econ: 10, maths: 3 }, newPerDay: 20, revPerDay: 200, steps: [1, 10], relearn: [10], gradIvl: 1, easyIvl: 4, startEase: 2.5, easyBonus: 1.3, hardIvl: 1.2, ivlMod: 1, maxIvl: 36500, minIvl: 1, leech: 8, learnAhead: 20 };
  F.prefs = () => { const p = Object.assign({}, F.DEF, A.state.cardPrefs || {}); p.newBy = Object.assign({}, F.DEF.newBy, (A.state.cardPrefs || {}).newBy || {}); return p; };
  // the new cards a day for a deck: its subject's own number, else newPerDay
  F.newLimit = (deck, p, now) => {
    p = p || F.prefs(); const top = String(deck || '').split('::')[0], s = (A.state.subjects || []).find((x) => x.name === top);
    return s && p.newBy[s.id] != null ? Math.max(p.newBy[s.id], F.newNeed(s.id, now)) : p.newPerDay;
  };
  // The new cards a day it takes to have met every card on a coming exam a week before it. Your own number is the least, so a
  // missed week or more cards from ChatGPT make the day bigger by themselves. A number set to 0 stays 0.
  F.PACE = { by: 7, most: 40 };
  F.newNeed = (sid, now) => {
    if (!A.focusExams || !F.prefs().newBy[sid]) return 0;
    const t0 = F.dayStart(now), wait = A.playCards ? A.playCards.waiting(now) : () => false, met = {}, left = {}; let sum = 0, need = 0;
    A.state.cards.forEach((c) => { if (c.subjectId !== sid || c.topicId === '' || c.queue !== 'new' || wait(c)) return; left[c.topicId] = (left[c.topicId] || 0) + 1; });
    (A.state.revlog || []).forEach((r) => { if (r.t >= t0 && r.q === 'new') met[r.c] = 1; });
    A.state.cards.forEach((c) => { if (met[c.id] && c.subjectId === sid) left[c.topicId] = (left[c.topicId] || 0) + 1; }); // today's number does not shrink as you play
    A.focusExams().filter((e) => e.subjectId === sid).forEach((e) => {
      const d = Math.round((examTs(e) - t0) / A.DAY); if (d < 2) return;
      e.topicIds.forEach((id) => { sum += left[id] || 0; delete left[id]; });
      need = Math.max(need, sum / Math.max(1, d - F.PACE.by));
    });
    return Math.min(F.PACE.most, Math.ceil(need));
  };

  /* ---------- exams: a card's next exam is the soonest one (with topics) that has the card's topic ---------- */
  const examTs = (e) => { const d = new Date(e.date + 'T12:00:00'); return F.dayStart(d.getTime()); };
  F.examDays = (c, now) => {
    if (!A.focusExams || !c.subjectId) return Infinity;
    const t0 = F.dayStart(now), e = A.focusExams().find((x) => x.subjectId === c.subjectId && (x.topicIds || []).indexOf(c.topicId) >= 0);
    return e ? Math.round((examTs(e) - t0) / A.DAY) : Infinity;
  };
  // a review never jumps over the card's next exam: it lands 2 days before it instead (only when that is 1 day away or
  // more), so every card is seen once more just before the exam. Plain Anki intervals take over again after it.
  // They do not all land on one day: each card has its own day, 2 to 9 days before, or the last days would hold hundreds. A card
  // seen in those last 9 days comes back once more only if its own wait is short (under twice the days left).
  const EXAM_GAP = 2, EXAM_SPREAD = 8;
  const ownDay = (id) => { let h = 7; for (const ch of String(id)) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return h % EXAM_SPREAD; };
  F.examCap = (c, now, ivl = 0) => { const d = F.examDays(c, now), far = d - EXAM_GAP; if (far < 1) return Infinity; if (far > EXAM_SPREAD) return far - ownDay(c.id); return ivl >= 2 * d ? Infinity : far; };

  /* ---------- siblings (a reversed card's two sides, a cloze's numbers) wait for tomorrow once one is studied ---------- */
  F.buried = (now) => {
    now = now || Date.now();
    const t0 = F.dayStart(now), cards = A.state.cards || [], nidOf = {}, hot = new Set(), out = new Set();
    cards.forEach((c) => { if (c.nid) nidOf[c.id] = c.nid; });
    (A.state.revlog || []).forEach((r) => { if (r.t >= t0 && r.t <= now && r.q !== 'cram' && nidOf[r.c]) hot.add(r.c); });
    const nids = {}; hot.forEach((id) => { nids[nidOf[id]] = (nids[nidOf[id]] || new Set()).add(id); });
    cards.forEach((c) => { if (c.nid && (c.queue === 'learn' || c.queue === 'relearn')) nids[c.nid] = (nids[c.nid] || new Set()).add(c.id); });
    if (A.playCards) { const held = A.playCards.holder(now); cards.forEach((c) => { if (held(c)) out.add(c.id); }); } // topics that are switched off, and after-the-mock cards
    cards.forEach((c) => { const n = c.nid && nids[c.nid]; if (n && (c.queue === 'new' || c.queue === 'review') && !n.has(c.id)) out.add(c.id); });
    return out;
  };
  // new cards come in exam order: the soonest exam's topics first, then cards tagged for the February mock, then the
  // order they were added in (spec order, deck by deck)
  F.newOrder = (cards, now) => {
    const k = new Map(cards.map((c) => [c.id, [F.examDays(c, now), (c.tags || []).indexOf('feb-mock') >= 0 ? 0 : 1, c.pos || 0]]));
    // topics you switched on yourself come first and take turns, whichever exam they are for
    const mine = A.playCards ? cards.filter(A.playCards.chosen).sort((a, b) => (a.pos || 0) - (b.pos || 0)) : [], turn = {};
    mine.forEach((c) => { turn[c.topicId] = (turn[c.topicId] || 0) + 1; k.set(c.id, [-1, turn[c.topicId], c.pos || 0]); });
    const out = cards.slice().sort((a, b) => { const x = k.get(a.id), y = k.get(b.id); return x[0] - y[0] || x[1] - y[1] || x[2] - y[2]; });
    return A.playCards ? A.playCards.spread(out, now) : out;
  };

  /* ---------- days roll over at 4am, like Anki ---------- */
  F.dayStart = (ts) => { const d = new Date(ts ?? Date.now()); if (d.getHours() < 4) d.setDate(d.getDate() - 1); d.setHours(4, 0, 0, 0); return d.getTime(); };
  F.dayAdd = (ts, days) => { const d = new Date(F.dayStart(ts)); d.setDate(d.getDate() + Math.round(days)); return d.getTime(); };

  /* ---------- bring older Areté cards into the Anki shape ---------- */
  F.fix = (c) => {
    if (c._v === 2) return c;
    if (!c.deck) { const s = A.subject(c.subjectId); c.deck = s ? s.name : 'Default'; }
    if (!c.queue) {
      if ((c.reps || 0) > 0) { c.queue = 'review'; c.ivl = Math.max(1, Math.round(c.ivl || 1)); c.due = F.dayStart(c.due || Date.now()); }
      else { c.queue = 'new'; c.ivl = 0; }
    }
    if (!c.type) c.type = 'basic';
    if (!Array.isArray(c.tags)) c.tags = [];
    if (c.pos == null) c.pos = c.created || Date.now();
    if (!c.ease) c.ease = 0;
    c.step = c.step || 0; c.reps = c.reps || 0; c.lapses = c.lapses || 0;
    c._v = 2;
    return c;
  };
  F.all = () => { A.state.cards = A.state.cards || []; A.state.cards.forEach(F.fix); return A.state.cards; };

  /* ---------- the scheduler ---------- */
  const fuzz = (ivl) => {
    if (ivl < 2.5) return Math.round(ivl);
    const d = 1 + 0.15 * Math.min(Math.max(ivl - 2.5, 0), 4.5) + 0.1 * Math.min(Math.max(ivl - 7, 0), 13) + 0.05 * Math.max(ivl - 20, 0);
    const lo = Math.max(2, Math.round(ivl - d)), hi = Math.round(ivl + d);
    return lo + Math.floor(Math.random() * (hi - lo + 1));
  };
  const hardDelay = (steps, step) => {
    if (step > 0) return steps[step];
    if (steps.length > 1) return (steps[0] + steps[1]) / 2;
    return Math.min(steps[0] * 1.5, steps[0] + 1440);
  };
  // what answering card c with grade g (0 Again, 1 Hard, 2 Good, 3 Easy) would do. Returns the changed fields.
  F.next = (c, g, now, real) => {
    const p = F.prefs(), q = c.queue || 'new';
    now = now || Date.now();
    const cap = (n) => Math.min(p.maxIvl, Math.max(p.minIvl, n));
    const near = F.examDays(c, now) !== Infinity;
    const toReview = (ivl, extra, floor = 1, ceiling = Infinity) => { ivl = cap(Math.max(floor, Math.min(ceiling, real ? fuzz(ivl) : Math.round(ivl)))); if (near) ivl = Math.min(ivl, F.examCap(c, now, ivl)); return Object.assign({ queue: 'review', ivl, step: 0, due: F.dayAdd(now, ivl) }, extra || {}); };
    if (c.type === 'play') { const o = A.playCards.next(c, g, now, { toReview, p }); if (o) return o; }
    if (q === 'new' || q === 'learn' || q === 'relearn') {
      const re = q === 'relearn', steps = (re ? p.relearn : p.steps).filter((x) => x > 0), step = q === 'new' ? 0 : Math.min(c.step || 0, Math.max(0, steps.length - 1));
      const ease = c.ease || p.startEase;
      const done = (bonus) => (re ? toReview(Math.max(c.ivl || 1, p.minIvl) + bonus, { ease }) : toReview(bonus ? p.easyIvl : p.gradIvl, { ease }));
      if (!steps.length || g === 3) return done(g === 3 ? 1 : 0);
      const lq = re ? 'relearn' : 'learn';
      if (g === 0) return { queue: lq, step: 0, due: now + steps[0] * MIN, ease };
      if (g === 1) return { queue: lq, step, due: now + hardDelay(steps, step) * MIN, ease };
      if (step + 1 < steps.length) return { queue: lq, step: step + 1, due: now + steps[step + 1] * MIN, ease };
      return done(0);
    }
    // review
    const ease = c.ease || p.startEase, ivl = Math.max(1, c.ivl || 1);
    const late = Math.max(0, Math.round((F.dayStart(now) - F.dayStart(c.due || now)) / A.DAY));
    if (g === 0) {
      const nivl = cap(ivl * 0), steps = p.relearn.filter((x) => x > 0), ne = Math.max(1.3, ease - 0.2);
      const out = { lapses: (c.lapses || 0) + 1, ease: ne, ivl: nivl };
      if (steps.length) Object.assign(out, { queue: 'relearn', step: 0, due: now + steps[0] * MIN });
      else Object.assign(out, { queue: 'review', step: 0, due: F.dayAdd(now, nivl) });
      return out;
    }
    const hard = Math.max(ivl + 1, ivl * p.hardIvl * p.ivlMod);
    const good = Math.max(hard + 1, (ivl + late / 2) * ease * p.ivlMod);
    const easy = Math.max(good + 1, (ivl + late) * ease * p.easyBonus * p.ivlMod);
    // Keep random spacing inside disjoint bands. Hard must still advance the card,
    // and choosing Easy must never give a shorter interval than Good.
    const low = Math.floor((hard + good) / 2), high = Math.floor((good + easy) / 2);
    if (g === 1) return toReview(hard, { ease: Math.max(1.3, ease - 0.15) }, ivl + 1, low);
    if (g === 2) return toReview(good, { ease }, low + 1, high);
    return toReview(easy, { ease: ease + 0.15 }, high + 1);
  };
  // Anki style labels: <1m, 10m, 1d, 4d, 1.2mo, 1.5y
  F.label = (c, g, now) => {
    now = now || Date.now();
    const n = F.next(c, g, now, false);
    if (n.queue === 'review') {
      const d = n.ivl;
      if (d < 30) return d + 'd';
      if (d < 365) return (Math.round(d / 3) / 10) + 'mo';
      return (Math.round(d / 36.5) / 10) + 'y';
    }
    const m = (n.due - now) / MIN;
    if (m < 1) return '<1m';
    if (m < 60) return Math.round(m) + 'm';
    if (m < 1440) return (Math.round(m / 6) / 10) + 'h';
    return Math.round(m / 1440) + 'd';
  };

  /* ---------- decks ---------- */
  F.inDeck = (c, deck) => !deck || c.deck === deck || c.deck.indexOf(deck + '::') === 0;
  F.deckNames = () => {
    const set = new Set();
    F.all().forEach((c) => { const parts = c.deck.split('::'); for (let i = 1; i <= parts.length; i++) set.add(parts.slice(0, i).join('::')); });
    return Array.from(set).sort((a, b) => a.localeCompare(b));
  };
  const todayLog = (deck, now) => {
    const t0 = F.dayStart(now), ids = new Set(F.all().filter((c) => F.inDeck(c, deck)).map((c) => c.id));
    return (A.state.revlog || []).filter((r) => r.t >= t0 && r.t <= now && ids.has(r.c));
  };
  // the numbers Anki shows next to a deck: new (blue), learning (red), to review (green)
  // the numbers Anki shows next to a deck: new (blue), learning (red), to review (green).
  // Daily limits apply to each subject (top-level deck) and to the deck itself, so a topic never shows more
  // than its subject has left, and "all decks" is the sum of the subjects: the numbers always add up.
  const own = (deck, now) => {
    const p = F.prefs(), bur = F.buried(now), mine = F.all().filter((c) => F.inDeck(c, deck) && c.queue !== 'suspended'), cards = mine.filter((c) => !bur.has(c.id));
    const log = todayLog(deck, now), newDone = log.filter((r) => r.q === 'new').length, revDone = log.filter((r) => r.q === 'review').length;
    const end = F.dayAdd(now, 1);
    const nw = cards.filter((c) => c.queue === 'new').length, rv = cards.filter((c) => c.queue === 'review' && c.due <= now).length;
    return {
      new: Math.max(0, Math.min(nw, F.newLimit(deck, p, now) - newDone)),
      learn: cards.filter((c) => (c.queue === 'learn' || c.queue === 'relearn') && c.due < end).length,
      review: Math.max(0, Math.min(rv, Math.min(p.revPerDay, F.catchUp(deck, rv + revDone, now)) - revDone)),
      total: mine.length, studied: log.length
    };
  };
  // After days away the reviews that piled up come back over about three days, the longest overdue first, not all at once. In the
  // last two weeks before the subject's exam nothing is held back
  F.catchUp = (deck, n, now) => {
    if (n <= 90) return n;
    const s = (A.state.subjects || []).find((x) => x.name === String(deck).split('::')[0]), e = s && A.focusExams && A.focusExams().find((x) => x.subjectId === s.id);
    return e && (examTs(e) - F.dayStart(now)) / A.DAY > 14 ? Math.max(90, Math.ceil(n / 3)) : n;
  };
  // the day before a test with weak topics, "all decks" is without the other subjects' reviews and new cards (R.rests in revise.js).
  // Their own decks still open. A card half learnt today is finished
  F.resting = (top) => { const s = (A.state.subjects || []).find((x) => x.name === top); return !!(s && A.revise && A.revise.rests && A.revise.rests(s.id)); };
  F.tops = () => Array.from(new Set(F.all().map((c) => c.deck.split('::')[0])));
  F.counts = (deck, now) => {
    now = now || Date.now();
    if (!deck) {
      const out = { new: 0, learn: 0, review: 0, total: 0, studied: 0 };
      F.tops().forEach((t) => { const c = own(t, now); if (F.resting(t)) c.new = c.review = 0; Object.keys(out).forEach((k) => { out[k] += c[k]; }); });
      return out;
    }
    const c = own(deck, now), top = deck.split('::')[0];
    if (top !== deck) { const t = own(top, now); c.new = Math.min(c.new, t.new); c.review = Math.min(c.review, t.review); }
    return c;
  };
  // Today's totals include future steps. Only actionable work should hold up Qualifying.
  F.readyCounts = (deck, now = Date.now()) => {
    const counts = F.counts(deck, now);
    const until = now + F.prefs().learnAhead * MIN;
    const bur = F.buried(now); // a half-learnt card of a topic that is switched off is never dealt, so it is not counted
    counts.learn = F.all().filter(c => F.inDeck(c, deck) && !bur.has(c.id) && (c.queue === 'learn' || c.queue === 'relearn') && c.due <= until).length;
    return counts;
  };
  // used by Home and Qualifying: cards waiting right now (learning and review, not new)
  A.dueCards = (filter) => { const held = A.playCards ? A.playCards.holder() : () => false; return F.all().filter((c) => !held(c) && c.queue !== 'suspended' && c.queue !== 'new' && c.due <= Date.now() && (!filter || filter(c))).sort((a, b) => a.due - b.due); };

  /* ---------- picking the next card, the way Anki does ---------- */
  F.pick = (s, now) => {
    now = now || Date.now();
    const p = F.prefs();
    if (s.sprint || s.cram) { while (s.list.length) { const c = F.all().find((x) => x.id === s.list[0]); if (c) return c; s.list.shift(); } return null; }
    const bur = F.buried(now), skip = s.skip || [], cards = F.all().filter((c) => F.inDeck(c, s.deck) && c.queue !== 'suspended' && !bur.has(c.id) && skip.indexOf(c.id) < 0);
    const learning = cards.filter((c) => (c.queue === 'learn' || c.queue === 'relearn')).sort((a, b) => a.due - b.due);
    const gap = s.gap || {}, turn = (c) => (gap[c.id] === undefined ? c.due <= now : gap[c.id] <= (s.n || 0)), ready = learning.find(turn);
    if (ready) return ready;
    const cn = F.counts(s.deck, now);
    const room = {}, ok = (c, k) => { const t = c.deck.split('::')[0]; if (!room[t]) room[t] = !s.deck && F.resting(t) ? { new: 0, review: 0 } : F.counts(s.deck && s.deck.split('::')[0] === t ? s.deck : t, now); return room[t][k] > 0; };
    const reviews = cn.review ? cards.filter((c) => c.queue === 'review' && c.due <= now && ok(c, 'review')).sort((a, b) => a.due - b.due || (a.id < b.id ? -1 : 1)) : [];
    const news = cn.new ? F.newOrder(cards.filter((c) => c.queue === 'new' && ok(c, 'new')), now) : [];
    if (reviews.length && news.length) {
      // spread new cards evenly through the reviews
      const every = Math.max(1, Math.floor(cn.review / cn.new));
      if ((s.sinceNew || 0) >= every) return news[0];
      return reviews[0];
    }
    if (reviews.length) return reviews[0];
    if (news.length) return news[0];
    // nothing else is left: the one that has waited longest
    const last = learning.filter((c) => gap[c.id] !== undefined || c.due <= now + p.learnAhead * MIN).sort((a, b) => (gap[a.id] || 0) - (gap[b.id] || 0) || a.due - b.due)[0];
    if (last) return last;
    return null;
  };

  /* ---------- rendering a card ---------- */
  const OK_TAGS = { B: 1, I: 1, U: 1, EM: 1, STRONG: 1, BR: 1, DIV: 1, P: 1, SPAN: 1, SUB: 1, SUP: 1, UL: 1, OL: 1, LI: 1, IMG: 1, TABLE: 1, THEAD: 1, TBODY: 1, TR: 1, TD: 1, TH: 1, HR: 1, CODE: 1, PRE: 1, H1: 1, H2: 1, H3: 1, H4: 1, FONT: 1 };
  F.clean = (html) => {
    const doc = new DOMParser().parseFromString('<div>' + String(html || '') + '</div>', 'text/html');
    const walk = (n) => {
      let out = '';
      n.childNodes.forEach((k) => {
        if (k.nodeType === 3) { out += A.esc(k.nodeValue); return; }
        if (k.nodeType !== 1) return;
        const tag = k.tagName;
        if (tag === 'SCRIPT' || tag === 'STYLE') return;
        if (!OK_TAGS[tag]) { out += walk(k); return; }
        if (tag === 'IMG') { const src = k.getAttribute('src') || ''; if (src && !/^\s*javascript:/i.test(src)) out += '<img src="' + A.esc(src) + '" alt="' + A.esc(k.getAttribute('alt') || '') + '">'; return; }
        if (tag === 'BR' || tag === 'HR') { out += '<' + tag.toLowerCase() + '>'; return; }
        const t = tag === 'FONT' ? 'span' : tag.toLowerCase();
        out += '<' + t + '>' + walk(k) + '</' + t + '>';
      });
      return out;
    };
    return walk(doc.body.firstChild || doc.body);
  };
  const isHtml = (s) => /<(br|img|b|i|u|div|p|span|ul|ol|li|sub|sup|table|em|strong|hr|code|pre|font)\b[^>]*>|&nbsp;|&amp;/i.test(String(s || ''));
  const media = (html) => html.replace(/<img src="([^"]*)" alt="([^"]*)">/g, (m, src, alt) => {
    const raw = src.replace(/&amp;/g, '&'), key = mediaKey(raw);
    if (/^(data:image\/|https:\/\/)/i.test(raw)) return '<img src="' + src + '" alt="' + alt + '" loading="lazy">';
    const d = (A.state.media || {})[key];
    return d ? '<img src="' + d + '" alt="' + (alt || A.esc(raw)) + '">' : '<span class="fc-missing">Missing image: ' + A.esc(raw) + '. Add it under Images on the Cards page.</span>';
  });
  const mediaKey = (name) => String(name || '').split(/[\\/]/).pop().trim().toLowerCase();
  const text = (c, s) => {
    if (c.html) return F.clean(s);
    const t = c.subjectId === 'maths' && A.mathHtml ? A.mathHtml(s) : A.esc(s);
    return t.replace(/\n/g, '<br>');
  };
  const CLOZE = /\{\{c(\d+)::([\s\S]*?)(?:::([^}]*?))?\}\}/g;
  F.clozeNums = (s) => { const set = new Set(); String(s || '').replace(CLOZE, (m, n) => { set.add(+n); return m; }); return Array.from(set).sort((a, b) => a - b); };
  F.faces = (c) => {
    let front, back;
    if (c.type === 'cloze') {
      const src = text(c, c.front);
      front = src.replace(CLOZE, (m, n, ans, hint) => (+n === c.cloze ? '<span class="fc-cloze">[' + (hint ? hint : '...') + ']</span>' : ans));
      back = src.replace(CLOZE, (m, n, ans) => (+n === c.cloze ? '<span class="fc-cloze">' + ans + '</span>' : ans)) + (c.back ? '<div class="fc-extra">' + text(c, c.back) + '</div>' : '');
    } else if (c.type === 'reverse') { front = text(c, c.back); back = text(c, c.front); }
    else { front = text(c, c.front); back = c.type === 'scheme' ? '' : text(c, c.back); }
    const dg = c.diagram && A.diagramHtml ? A.diagramHtml(c.diagram) : '';
    if (dg) { if (c.diagramSide === 'front') front += '<div class="fc-dg">' + dg + '</div>'; else back += '<div class="fc-dg">' + dg + '</div>'; }
    return { front: media(front), back: media(back) };
  };

  /* ---------- images: shrunk so they fit in the synced save ---------- */
  F.mediaBytes = () => Object.values(A.state.media || {}).reduce((n, d) => n + d.length, 0);
  F.MEDIA_CAP = 2500000;
  F.readImage = (file) => new Promise((res) => {
    const rd = new FileReader();
    rd.onload = () => {
      const img = new Image();
      img.onload = () => {
        const sc = Math.min(1, 900 / Math.max(img.width, img.height));
        const cv = document.createElement('canvas');
        cv.width = Math.max(1, Math.round(img.width * sc)); cv.height = Math.max(1, Math.round(img.height * sc));
        const x = cv.getContext('2d');
        x.fillStyle = '#fff'; x.fillRect(0, 0, cv.width, cv.height); x.drawImage(img, 0, 0, cv.width, cv.height);
        let d = cv.toDataURL('image/webp', 0.82);
        if (d.indexOf('data:image/webp') !== 0) d = cv.toDataURL('image/jpeg', 0.85);
        res(d);
      };
      img.onerror = () => res(null);
      img.src = rd.result;
    };
    rd.onerror = () => res(null);
    rd.readAsDataURL(file);
  });
  F.addImages = async (files) => {
    A.state.media = A.state.media || {};
    let n = 0; const skipped = [];
    for (const f of files) {
      if (!/^image\//.test(f.type) && !/\.(png|jpe?g|gif|webp|svg)$/i.test(f.name)) continue;
      const d = await F.readImage(f);
      if (!d) { skipped.push(f.name + ' could not be read'); continue; }
      const key = mediaKey(f.name), prev = A.state.media[key];
      if (F.mediaBytes() - (prev ? prev.length : 0) + d.length > F.MEDIA_CAP) { skipped.push(f.name + ': image storage is full (2.5 MB). Delete some images first.'); continue; }
      A.state.media[key] = d; n++;
    }
    return { n, skipped };
  };

  /* ---------- making cards ---------- */
  let seq = 0; // keeps cards added together in the order they were sent
  const blank = (o) => Object.assign({ id: A.uid(), subjectId: '', topicId: '', type: 'basic', front: '', back: '', points: [], tags: [], deck: 'Default', created: Date.now(), mod: Date.now(), pos: Date.now() + (seq++ % 1000) / 1000, queue: 'new', due: Date.now(), ivl: 0, ease: 0, reps: 0, lapses: 0, step: 0, html: false, _v: 2 }, o);
  // a "note" becomes one or more cards: Basic 1, Basic and reversed 2, Cloze one per c1, c2...
  F.makeCards = (n) => {
    const base = { nid: A.uid(), deck: n.deck || 'Default', subjectId: n.subjectId || '', topicId: n.topicId || '', front: n.front, back: n.back || '', tags: n.tags || [], html: !!n.html, diagram: n.diagram || null, diagramSide: n.diagramSide || 'back', points: n.points || [] };
    const t = n.type || 'basic';
    if (t === 'cloze') return F.clozeNums(n.front).map((k, i) => blank(Object.assign({}, base, { type: 'cloze', cloze: k, pos: Date.now() + i / 100 + Math.random() / 1000 })));
    if (t === 'reversed') return [blank(Object.assign({}, base, { type: 'basic' })), blank(Object.assign({}, base, { type: 'reverse' }))];
    return [blank(Object.assign({}, base, { type: t === 'scheme' ? 'scheme' : 'basic' }))];
  };
  // add a note, or update the one in the same deck with the same front (keeps progress), like Anki's import
  F.upsert = (n) => {
    const cards = F.all(), key = (s) => String(s || '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim().toLowerCase();
    const same = cards.filter((c) => c.type !== 'play' && c.deck === (n.deck || 'Default') && key(c.front) === key(n.front) && (c.type === 'cloze') === (n.type === 'cloze'));
    if (same.length) {
      same.forEach((c) => { c.mod = Date.now(); c.back = n.back || ''; c.tags = n.tags || c.tags; c.html = !!n.html; if (n.diagram) { c.diagram = n.diagram; c.diagramSide = n.diagramSide || 'back'; } if (n.points) c.points = n.points; if (n.subjectId) c.subjectId = n.subjectId; if (n.topicId) c.topicId = n.topicId; });
      return { added: 0, updated: 1 };
    }
    const made = F.makeCards(n);
    if (!made.length) return { added: 0, updated: 0, error: 'a cloze card needs at least one {{c1::...}}' };
    A.state.cards = cards.concat(made);
    return { added: made.length, updated: 0 };
  };

  /* ---------- CSV and Anki text import ---------- */
  F.parseDelimited = (txt, sep) => {
    const rows = []; let row = [], f = '', q = false;
    for (let i = 0; i < txt.length; i++) {
      const ch = txt[i];
      if (q) {
        if (ch === '"') { if (txt[i + 1] === '"') { f += '"'; i++; } else q = false; }
        else f += ch;
      } else if (ch === '"' && f === '') q = true;
      else if (ch === sep) { row.push(f); f = ''; }
      else if (ch === '\n' || ch === '\r') { if (ch === '\r' && txt[i + 1] === '\n') i++; row.push(f); rows.push(row); row = []; f = ''; }
      else f += ch;
    }
    if (f !== '' || row.length) { row.push(f); rows.push(row); }
    return rows.filter((r) => r.some((x) => x.trim() !== ''));
  };
  const SEPS = { comma: ',', tab: '\t', semicolon: ';', pipe: '|', space: ' ', colon: ':' };
  // returns { notes: [...], missing: [image names], error }
  F.parseImport = (txt, opt) => {
    txt = String(txt || '').replace(/^﻿/, '');
    const head = {}, lines = txt.split(/\r?\n/);
    let i = 0;
    while (i < lines.length && /^#[a-z ]+:/i.test(lines[i])) { const m = lines[i].match(/^#([a-z ]+):(.*)$/i); head[m[1].trim().toLowerCase()] = m[2].trim(); i++; }
    const body = lines.slice(i).join('\n');
    let sep = head.separator ? (SEPS[head.separator.toLowerCase()] || head.separator) : null;
    if (!sep) {
      const first = body.split('\n').slice(0, 5).join('\n');
      const c = (ch) => first.split(ch).length;
      sep = c('\t') > 1 ? '\t' : c(';') > c(',') ? ';' : ',';
    }
    const rows = F.parseDelimited(body, sep);
    if (!rows.length) return { error: 'No rows found in that file.' };
    const col = (k) => (head[k + ' column'] ? Number(head[k + ' column']) - 1 : -1);
    let fi = 0, bi = 1, ti = col('tags'), di = col('deck'), ni = col('notetype'), xi = -1, si = -1, start = 0;
    if (head.columns) {
      const names = head.columns.split(sep).map((x) => x.trim().toLowerCase());
      names.forEach((n, k) => { if (/^(tags?)$/.test(n)) ti = k; else if (n === 'deck') di = k; else if (/^(notetype|note type)$/.test(n)) ni = k; });
    }
    const hdr = rows[0].map((x) => x.trim().toLowerCase());
    if (hdr.some((x) => /^(front|back|question|answer|text|tags?|deck|extra|back extra|type)$/.test(x))) {
      start = 1; fi = -1; bi = -1;
      hdr.forEach((x, k) => {
        if (/^(front|question|text|q)$/.test(x) && fi < 0) fi = k;
        else if (/^(back|answer|a)$/.test(x) && bi < 0) bi = k;
        else if (/^(back extra|extra)$/.test(x)) xi = k;
        else if (/^tags?$/.test(x)) ti = k;
        else if (x === 'deck') di = k;
        else if (/^(type|notetype|note type)$/.test(x)) ni = k;
        else if (/^(marks|points|mark scheme)$/.test(x)) si = k;
      });
      if (fi < 0) fi = 0;
      if (bi < 0 && rows[0].length > 1) bi = fi === 0 ? 1 : 0;
    }
    const forceHtml = head.html === 'true';
    const notes = [], missing = new Set(), have = opt.images || {};
    rows.slice(start).forEach((r) => {
      const front = (r[fi] || '').trim();
      if (!front) return;
      let back = bi >= 0 ? (r[bi] || '').trim() : '';
      if (xi >= 0 && (r[xi] || '').trim()) back += (back ? '<br><br>' : '') + r[xi].trim();
      let type = 'basic';
      const nt = ni >= 0 ? String(r[ni] || '').toLowerCase() : String(head.notetype || '').toLowerCase();
      if (/cloze/.test(nt) || /\{\{c\d+::/.test(front)) type = 'cloze';
      else if (/revers/.test(nt)) type = 'reversed';
      else if (/scheme/.test(nt)) type = 'scheme';
      const tags = ((ti >= 0 ? r[ti] : '') + ' ' + (head.tags || '')).split(/[\s,]+/).map((x) => x.trim()).filter(Boolean);
      const deck = opt.forceDeck ? opt.deck : (di >= 0 && r[di] && r[di].trim()) || head.deck || opt.deck || 'Default';
      const html = forceHtml || isHtml(front) || isHtml(back);
      const n = { front, back, tags, deck, type, html, subjectId: opt.subjectId || '', topicId: opt.topicId || '' };
      if (type === 'scheme') n.points = (si >= 0 ? r[si] : back).split(/\n|<br\s*\/?>/i).map((x) => x.replace(/<[^>]*>/g, '').trim()).filter(Boolean);
      (front + ' ' + back).replace(/<img[^>]+src=["']?([^"'>\s]+)/gi, (m, src) => { const k = mediaKey(src); if (!/^(data:|https?:)/i.test(src) && !have[k] && !(A.state.media || {})[k]) missing.add(src); return m; });
      notes.push(n);
    });
    return { notes, missing: Array.from(missing) };
  };

  /* ---------- deleting many cards at once ---------- */
  // deleted card ids are remembered for 60 days, so syncing with another device does not bring them back
  F.tomb = (ids) => {
    const t = (A.state.cardDel = A.state.cardDel || {}), now = Date.now();
    ids.forEach((id) => { t[id] = now; });
    Object.keys(t).forEach((k) => { if (t[k] < now - 60 * A.DAY) delete t[k]; });
  };
  // Removes the cards that match, their review history, and any images that only those cards used.
  F.remove = (match) => {
    const gone = F.all().filter(match);
    if (!gone.length) return { cards: 0, images: 0 };
    const ids = new Set(gone.map((c) => c.id));
    A.state.cards = A.state.cards.filter((c) => !ids.has(c.id));
    F.tomb(ids);
    gone.forEach((c) => { if (c.type === 'play') (A.state.playGone = A.state.playGone || {})[c.pid] = Date.now(); }); // or it would be made again
    A.state.revlog = (A.state.revlog || []).filter((r) => !ids.has(r.c));
    const used = (list) => { const k = new Set(); list.forEach((c) => (c.front + ' ' + c.back).replace(/<img[^>]+src=["']?([^"'>\s]+)/gi, (m, src) => { k.add(mediaKey(src)); return m; })); return k; };
    const was = used(gone), still = used(A.state.cards);
    let images = 0;
    if (A.state.media) was.forEach((k) => { if (!still.has(k) && A.state.media[k]) { delete A.state.media[k]; images++; } });
    A.ui.review = null; // its undo history could bring deleted cards back
    return { cards: gone.length, images };
  };

  F.fresh = (c) => { Object.assign(c, { queue: 'new', ivl: 0, ease: 0, step: 0, due: Date.now(), reps: 0, lapses: 0, mod: Date.now(), sched: Date.now() }); delete c._was; delete c.lv; delete c.seen; delete c.gr; };
  // Puts every card back to new and clears all review history. The cards, decks and images stay.
  F.resetAll = () => {
    const cards = F.all();
    cards.forEach((c) => { F.fresh(c); });
    A.state.revlog = [];
    A.ui.review = null; // its undo history could bring old progress back
    return cards.length;
  };

  /* ---------- the study session ---------- */
  F.start = (deck, sprint, cram) => {
    F.all(); if (A.playCards) A.playCards.settle();
    const s = { deck: deck || '', sprint: !!sprint, cram: cram ? cram.label : '', day: F.dayStart(), list: [], cur: null, flipped: false, got: [], start: Date.now(), shown: Date.now(), again: 0, hard: 0, good: 0, easy: 0, n: 0, sinceNew: 0, undo: [], done: false };
    if (cram) {
      s.list = cram.ids.slice();
      if (!s.list.length) { A.toast(cram.empty || 'No cards to redo here'); return; }
    } else if (sprint) {
      s.list = F.sprintIds(deck);
      if (!s.list.length) { A.toast('No cards are due or new in this deck today'); return; }
    } else {
      const cn = F.readyCounts(deck);
      if (!cn.new && !cn.learn && !cn.review && !F.pick(s)) { A.toast('Nothing to study in this deck right now'); return; }
    }
    if (A.subjectRating) s.r0 = Object.fromEntries((A.state.subjects || []).map((x) => [x.id, A.subjectRating(x)])); // for the line at the end
    A.ui.review = s;
    s.cur = F.pick(s); s.cur = s.cur && s.cur.id;
    F.keep();
    location.hash = '#/cards/study';
    if (location.hash === '#/cards/study') A.render();
  };
  A.startReview = (sprint) => F.start('', sprint);
  // a Qualifying card sprint: due cards in the deck first, then today's new cards, up to 20
  F.sprintIds = (deck) => {
    const due = A.dueCards((c) => F.inDeck(c, deck)).map((c) => c.id);
    const room = Math.min(F.counts(deck).new, Math.max(0, 20 - due.length));
    const bur = F.buried(), nw = F.newOrder(F.all().filter((c) => c.queue === 'new' && F.inDeck(c, deck) && !bur.has(c.id))).slice(0, room).map((c) => c.id);
    return due.concat(nw).slice(0, 20);
  };

  F.answer = (g) => { if (F.grade(g)) A.render(); };
  F.grade = (g) => {
    const s = A.ui.review;
    if (!s || !s.flipped || s.done) return;
    const c = F.all().find((x) => x.id === s.cur);
    if (!c) return;
    const now = Date.now(), before = JSON.parse(JSON.stringify(c)), q = c.queue, play = c.type === 'play', re = (s.re = s.re || {});
    const cram = s.cram && !(play && A.playCards.counts(c));
    c.gr = A.cardGrade.next(c, g, !!(play && s.played && s.played.top), cram ? 'cram' : q, now); // its own grade (card-grades.js)
    const p = F.prefs(), undoRe = Object.assign({}, re), before0 = s.list.slice();
    if (s.cram && play && cram) { if (g === 0 && !re[c.id]) { re[c.id] = 1; s.list.push(c.id); } } // once more at the end, then it rests
    if (cram) {
      // Redo: the schedule is left alone, but a card you miss comes back later in this redo and is due tomorrow
      if (g === 0) { if (!play) s.list.push(c.id); if (c.queue === 'review' && c.due > F.dayAdd(now, 1)) { c.due = F.dayAdd(now, 1); c.sched = now; } }
      c.mod = now;
    } else {
      const ch = F.next(c, g, now, true);
      Object.assign(c, ch);
      c.reps = (c.reps || 0) + 1; c.mod = now; c.sched = now;
      // a card being learnt waits for a number of other cards, not for minutes (PC.LEARN in play-cards.js)
      if (play && /learn/.test(c.queue) && !s.sprint) { const k = A.playCards.gap(c); if (s.cram) s.list.splice(Math.min(s.list.length, 1 + k), 0, c.id); else (s.gap = s.gap || {})[c.id] = s.n + 1 + k; }
      if (!play && q === 'review' && g === 0 && c.lapses >= p.leech && (c.lapses - p.leech) % Math.max(1, Math.ceil(p.leech / 2)) === 0 && c.tags.indexOf('leech') < 0) { c.tags.push('leech'); A.toast('Leech: you keep missing this card. It is tagged "leech" so you can rewrite it.'); }
    }
    if (play && s.played) { c.lv = s.played.lv; c.seen = s.played.seen; }
    A.state.revlog = A.state.revlog || [];
    const entry = { id: A.uid(), c: c.id, t: now, g, q: cram ? 'cram' : q, ivl: c.queue === 'review' ? c.ivl : -Math.round((c.due - now) / 1000), last: before.ivl || 0, ms: Math.min(60000, play && s.played ? s.played.ms : now - s.shown) };
    A.state.revlog.push(entry);
    const cutoff = now - 60 * A.DAY;
    if (A.state.revlog.length > 4000 || (A.state.revlog[0] && A.state.revlog[0].t < cutoff)) A.state.revlog = A.state.revlog.filter((r) => r.t >= cutoff).slice(-4000);
    s.undo.push({ card: before, log: entry.id, sinceNew: s.sinceNew, list: before0, re: undoRe, g });
    if (s.undo.length > 20) s.undo.shift();
    if (q === 'new') s.sinceNew = 0; else s.sinceNew = (s.sinceNew || 0) + 1;
    ['again', 'hard', 'good', 'easy'].forEach((k, i) => { if (i === g) s[k]++; });
    s.n++;
    if (A.cardPlay && !cram) A.cardPlay(c, Math.min(g, 2));
    if (s.sprint || s.cram) s.list.shift();
    F.advance();
    A.save(); F.keep();
    return true;
  };
  F.advance = () => {
    const s = A.ui.review;
    const nx = F.pick(s);
    s.flipped = false; s.pend = null; s.got = []; s.shown = Date.now();
    if (nx) { s.cur = nx.id; return; }
    s.cur = null; s.done = true; s.end = Date.now();
    A.snapshot(Date.now());
    if (s.sprint) {
      const raw = s.end - s.start, q = { id: A.uid(), ts: Date.now(), mode: 'cards', subjectId: null, topicId: '', label: 'Card sprint' + (s.deck ? ': ' + s.deck.replace(/::/g, ' / ') : ''), time: raw, wrong: s.again + s.hard, total: raw + s.again * 5000 + s.hard * 2000 };
      A.state.qualis.push(q); s.qid = q.id;
    }
  };
  F.undo = () => {
    const s = A.ui.review;
    if (s && s.pend) { s.pend = null; s.flipped = false; s.shown = Date.now(); F.keep(); A.render(); return; } // the card just marked is asked again
    if (!s || !s.undo.length) { A.toast('Nothing to undo'); return; }
    const u = s.undo.pop(), i = A.state.cards.findIndex((x) => x.id === u.card.id);
    u.card.mod = u.card.sched = Date.now(); // newer than the answer it undoes, so a sync merge keeps the undone card
    if (i >= 0) A.state.cards[i] = u.card;
    A.state.revlog = (A.state.revlog || []).filter((r) => r.id !== u.log);
    s.sinceNew = u.sinceNew; s.list = u.list; s.re = u.re || {}; s.pend = null; s.n = Math.max(0, s.n - 1);
    const k = ['again', 'hard', 'good', 'easy'][u.g]; s[k] = Math.max(0, s[k] - 1);
    if (s.done && s.qid) { A.state.qualis = A.state.qualis.filter((x) => x.id !== s.qid); s.qid = null; }
    s.done = false; s.cur = u.card.id; s.flipped = u.card.type !== 'play'; s.shown = Date.now();
    A.save(); F.keep(); A.render(); A.toast('Undone');
  };

  /* ---------- the session survives a reload, the phone closing the tab, or an app update ---------- */
  const SKEY = 'arete-card-session';
  F.keep = () => { try { const s = A.ui.review; if (s && !s.done) localStorage.setItem(SKEY, JSON.stringify(s)); else localStorage.removeItem(SKEY); } catch (e) { /* storage full */ } };
  F.restore = () => {
    try {
      const s = JSON.parse(localStorage.getItem(SKEY) || 'null');
      if (!s || s.done || s.day !== F.dayStart()) { localStorage.removeItem(SKEY); return null; }
      A.ui.review = s; if (s.pend) A.playCards.settle(); // marked, then the app was closed: the answer counts
      if (s.done) return s;
      s.shown = Date.now();
      const held = A.playCards && !s.cram && !s.sprint ? A.playCards.holder() : () => false; // its topic was switched off meanwhile
      if (!s.cur || !F.all().some((c) => c.id === s.cur && !held(c))) { s.flipped = false; F.advance(); }
      return s;
    } catch (e) { return null; }
  };
  F.peek = () => { try { const s = JSON.parse(localStorage.getItem(SKEY) || 'null'); return s && !s.done && s.day === F.dayStart() ? s : null; } catch (e) { return null; } };
  F.drop = () => { A.ui.review = null; try { localStorage.removeItem(SKEY); } catch (e) { /* ignore */ } };

  /* ---------- small helpers for the pages ---------- */
  F.dueText = (c) => {
    if (c.queue === 'suspended') return 'SUSPENDED';
    if (c.queue === 'new') return 'NEW';
    if (c.due <= Date.now()) return (c.queue === 'review' ? 'DUE' : 'LEARNING');
    const d = Math.round((F.dayStart(c.due) - F.dayStart()) / A.DAY);
    return c.queue === 'review' ? 'DUE IN ' + d + (d === 1 ? ' DAY' : ' DAYS') + ' (IVL ' + c.ivl + 'D)' : 'LEARNING, ' + Math.max(1, Math.round((c.due - Date.now()) / MIN)) + ' MIN';
  };
  F.retention = (days) => {
    const t0 = Date.now() - days * A.DAY, r = (A.state.revlog || []).filter((x) => x.t >= t0 && x.q === 'review');
    return r.length ? { pct: Math.round((100 * r.filter((x) => x.g > 0).length) / r.length), n: r.length } : null;
  };
  F.forecast = (n) => {
    const out = [], cards = F.all().filter((c) => c.queue === 'review');
    for (let d = 0; d < n; d++) { const end = F.dayAdd(Date.now(), d + 1); const st = d ? F.dayAdd(Date.now(), d) : 0; out.push(cards.filter((c) => c.due < end && c.due >= st).length); }
    return out;
  };
})();

/* Cards sent by Claude through the connector (add_cards). Each item: {deck, subject, topic, type, front, back, tags, points, diagram, diagramSide}. */
(function () {
  const A = window.A, F = A.fc;
  F.noteKey = (s) => String(s || '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim().toLowerCase();
  // Rewrites the note whose front was `oldFront` (same deck and type) with a new front, keeping each card's schedule.
  // Cloze: cards whose number is still in the new front keep their progress, dropped numbers are deleted, new ones added.
  F.replaceFront = (deck, oldFront, n) => {
    const k = F.noteKey(oldFront), isCloze = n.type === 'cloze';
    const old = F.all().filter((c) => c.deck === deck && F.noteKey(c.front) === k && c.type !== 'play' && (c.type === 'cloze') === isCloze);
    if (!old.length) return false;
    const now = Date.now();
    old.forEach((c) => { c.front = n.front; c.back = n.back || ''; c.tags = n.tags.length ? n.tags : c.tags; c.html = !!n.html; if (n.points) c.points = n.points; c.mod = now; });
    if (isCloze) {
      const want = F.clozeNums(n.front), have = new Set(old.map((c) => c.cloze));
      F.remove((c) => old.indexOf(c) >= 0 && want.indexOf(c.cloze) < 0);
      const add = want.filter((x) => !have.has(x));
      if (add.length) {
        const made = F.makeCards(Object.assign({ deck, subjectId: old[0].subjectId, topicId: old[0].topicId }, n)).filter((c) => add.indexOf(c.cloze) >= 0);
        made.forEach((c) => { c.nid = old[0].nid; });
        A.state.cards = F.all().concat(made);
      }
    }
    return true;
  };
  F.fromItems = (items) => {
    let added = 0, updated = 0; const skipped = [];
    (Array.isArray(items) ? items : []).forEach((it, i) => {
      const tag = 'Card ' + (i + 1) + ': ';
      if (!it || typeof it !== 'object') { skipped.push(tag + 'not an object'); return; }
      const front = String(it.front || '').trim();
      if (!front) { skipped.push(tag + 'missing "front"'); return; }
      let type = String(it.type || 'basic').toLowerCase();
      if (['basic', 'reversed', 'cloze', 'scheme'].indexOf(type) < 0) { skipped.push(tag + 'type must be basic, reversed, cloze or scheme'); return; }
      if (type === 'basic' && /\{\{c\d+::/.test(front)) type = 'cloze';
      const sub = it.subject && A.findSubject ? A.findSubject(it.subject) : null;
      const tp = sub && it.topic && A.findTopicIn ? A.findTopicIn(sub, it.topic) : null;
      if (it.diagram && (typeof it.diagram !== 'object' || ['axes', 'logic', 'svg'].indexOf(it.diagram.type) < 0)) { skipped.push(tag + 'diagram type must be axes, logic or svg'); return; }
      const back = String(it.back || '');
      const points = type === 'scheme' ? (Array.isArray(it.points) ? it.points.map(String) : back.split('\n')).map((x) => x.trim()).filter(Boolean) : undefined;
      if (type === 'scheme' && !points.length) { skipped.push(tag + 'a scheme card needs "points"'); return; }
      if (type !== 'cloze' && type !== 'scheme' && !back.trim() && !it.diagram) { skipped.push(tag + 'missing "back"'); return; }
      const tags = (Array.isArray(it.tags) ? it.tags : String(it.tags || '').split(/[\s,]+/)).map((x) => String(x).trim()).filter(Boolean);
      // a card with a subject goes in its topic's deck (Subject::Topic), with an optional sub-deck ("subdeck", or
      // whatever follows the topic in "deck"); a topic that is not found goes to Subject::Unsorted
      let deck = String(it.deck || (sub ? sub.name : 'Claude')).trim().replace(/\s*::\s*/g, '::');
      if (sub) {
        const parts = deck.split('::'), extra = it.subdeck || (tp && parts.length > 2 && A.norm(parts[1]) === A.norm(tp.name) ? parts.slice(2).join(' ') : '');
        deck = F.deckFor(sub.id, tp ? tp.id : '', extra);
      }
      const html = /<(br|img|b|i|u|sub|sup|ul|ol|li|table)\b/i.test(front + back);
      // "delete": true removes the card(s) with this front in this deck
      if (it.delete === true) { const k = F.noteKey(front), n = F.remove((c) => c.deck === deck && F.noteKey(c.front) === k).cards; if (n) updated += n; else skipped.push(tag + 'no card with that front to delete'); return; }
      // "replaces": the old front. The card is rewritten in place, so its progress is kept and no duplicate is left
      if (it.replaces && F.replaceFront(deck, String(it.replaces), { type, front, back, tags, html, points })) { updated++; return; }
      const r = F.upsert({ deck, type, front, back, tags, html, points, subjectId: sub ? sub.id : '', topicId: tp ? tp.id : '', diagram: it.diagram || null, diagramSide: it.diagramSide === 'front' ? 'front' : 'back' });
      if (r.error) skipped.push(tag + r.error); else { added += r.added; updated += r.updated; }
    });
    return { added, updated, skipped };
  };
})();

/* Merging cards from two copies of the save (this device and the cloud), card by card, so studying on the phone and
   the laptop before they sync loses nothing. The newest change to each card wins (cards carry "mod"), deleted cards
   stay deleted (cardDel), review history and images are joined. A card's progress (its schedule) is merged on its own:
   it comes from the copy that was last studied ("sched", else more reviews), so Claude resending a card's wording on
   one device never undoes a review made on another. */
(function () {
  const A = window.A;
  const SCHED = ['queue', 'ivl', 'ease', 'step', 'due', 'reps', 'lapses', '_was', 'sched', 'lv', 'seen', 'goes', 'gr'];
  A.mergeCards = (a, b) => {
    a = a || {}; b = b || {};
    const del = Object.assign({}, a.cardDel || {}), bd = b.cardDel || {};
    Object.keys(bd).forEach((k) => { del[k] = Math.max(del[k] || 0, bd[k]); });
    const resetAt = Math.max(a.cardsResetAt || 0, b.cardsResetAt || 0);
    const stamp = (c) => c.mod || c.created || 0;
    const by = {};
    (a.cards || []).concat(b.cards || []).forEach((c) => {
      if (!c || !c.id) return;
      if ((c.created || 0) < resetAt) return;
      if (del[c.id] && del[c.id] >= stamp(c)) return;
      const o = by[c.id];
      if (!o) { by[c.id] = c; return; }
      const content = stamp(c) > stamp(o) || (stamp(c) === stamp(o) && (c.reps || 0) > (o.reps || 0)) ? c : o;
      const sc = (x) => [x.sched || 0, x.reps || 0, stamp(x)], a1 = sc(c), b1 = sc(o);
      const progress = a1[0] !== b1[0] ? (a1[0] > b1[0] ? c : o) : a1[1] !== b1[1] ? (a1[1] > b1[1] ? c : o) : content;
      if (progress === content) { by[c.id] = content; return; }
      const m = Object.assign({}, content);
      SCHED.forEach((k) => { if (progress[k] === undefined) delete m[k]; else m[k] = progress[k]; });
      by[c.id] = m;
    });
    // the same card added on two devices (e.g. both pulled the same Claude inbox row) has two ids: keep the studied one
    const key = (c) => (c.type === 'play' ? c.id : [c.deck, c.type, c.cloze || '', String(c.front || '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim().toLowerCase()].join('|')), byKey = {};
    Object.keys(by).forEach((id) => {
      const c = by[id], k = key(c), o = byKey[k];
      if (!o) { byKey[k] = c; return; }
      const win = (c.reps || 0) > (o.reps || 0) || ((c.reps || 0) === (o.reps || 0) && stamp(c) > stamp(o)) ? c : o, lose = win === c ? o : c;
      delete by[lose.id]; del[lose.id] = Math.max(stamp(lose), Date.now()); byKey[k] = win;
    });
    const cards = Object.keys(by).map((k) => by[k]).sort((x, y) => (x.pos || 0) - (y.pos || 0));
    const ids = new Set(cards.concat(a.cardsOld || [], b.cardsOld || []).map((c) => c.id)), seen = new Set(), revlog = [];
    (a.revlog || []).concat(b.revlog || []).forEach((r) => { const k = r.id || r.c + ':' + r.t; if (seen.has(k) || !ids.has(r.c)) return; seen.add(k); revlog.push(r); });
    revlog.sort((x, y) => x.t - y.t);
    const out = { cards, revlog: revlog.slice(-4000), media: Object.assign({}, b.media || {}, a.media || {}), cardDel: del };
    if (resetAt) out.cardsResetAt = resetAt;
    return A.playCards ? A.playCards.mergeOld(a, b, out) : out;
  };
})();
