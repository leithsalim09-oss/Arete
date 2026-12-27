/* Cards arranged like the specification: one deck per topic (Subject::Topic, optional ::Sub-deck), listed in spec
   order with every topic shown, each deck graded E to S, a page per topic with its cards, Study due and Redo.
   Plan: plans/cards-redesign.md. Format: docs/flashcards.md. */
(function () {
  const A = window.A, F = A.fc, esc = A.esc;
  const MATURE = 21; // days: Anki's "mature", what memorised means here
  const QC = { new: 'var(--blue)', learn: 'var(--down)', review: 'var(--up)' };
  const num = (n, k) => `<span class="mono fc-n" style="color:${n ? QC[k] : 'var(--muted)'}">${n}</span>`;
  const plain = (s) => String(s || '').replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\{\{c\d+::([\s\S]*?)(::[^}]*)?\}\}/g, '[$1]').replace(/\s+/g, ' ').trim();
  const badge = (g, big) => (g ? `<span class="rk${big ? ' rk-big' : ''}" data-g="${g}">${g}</span>` : `<span class="rk${big ? ' rk-big' : ''}" style="background:transparent;border:1px dashed var(--line2);color:var(--muted)">--</span>`);
  const bar = (p, col) => `<span style="display:block;height:6px;border-radius:9px;background:var(--line);overflow:hidden"><i style="display:block;height:100%;width:${Math.max(0, Math.min(100, Math.round(p * 100)))}%;background:${col}"></i></span>`;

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
  const sLine = (s, cards) => {
    const ex = A.examDateOf(s);
    if (!ex) return '<p class="note">Add this subject\'s exam in Telos to see the date every deck should be at S.</p>';
    const sBy = dayBefore(ex), learnBy = new Date(sBy.getTime() - 30 * A.DAY), unseen = cards.filter((c) => c.queue === 'new').length;
    const days = Math.max(0, Math.ceil((learnBy.getTime() - Date.now()) / A.DAY)), per = unseen && days ? Math.ceil(unseen / days) : 0;
    const item = (k, v, title) => `<div title="${title}"><span class="label">${k}</span><b>${v}</b></div>`;
    // a new card takes about a month of reviews to be memorised, so every card should be learned a month before the S date
    return `<div class="fcx-sline">${item('Every deck at S by', fmt(sBy), 'The day before the exam')}${item('Learn every card by', fmt(learnBy), 'A new card takes about a month of reviews to be memorised')}${item('Pace needed', per ? per + ' new a day' : unseen ? 'Overdue' : 'All learned', unseen + ' cards not learned yet')}</div>`;
  };

  /* ---------- the Cards tab ---------- */
  const manage = A.routes.cards;
  A.routes['cards/manage'] = manage;
  // cards Claude replaced with corrected ones are tagged delete-me; one button clears them
  const isOld = (c) => (c.tags || []).indexOf('delete-me') >= 0;
  A.acts.fcDelOld = () => {
    const r = F.remove(isOld); A.save(); A.render();
    A.toast(r.cards + (r.cards === 1 ? ' old card deleted' : ' old cards deleted'));
  };
  A.routes.cards = {
    render(q) {
      const all = F.counts(''), cards = F.all(), ready = F.readyCounts('');
      const oldOnes = cards.filter(isOld).length;
      const later = all.learn - ready.learn;
      const waiting = later > 0 ? cards.filter(c => (c.queue === 'learn' || c.queue === 'relearn') && c.due > Date.now() + F.prefs().learnAhead * 60000).sort((a,b) => a.due - b.due)[0] : null;
      const subs = F.subjects(), sel = A.subject(q.s || A.ui.fcSubject) || subs[0];
      A.ui.fcSubject = sel.id;
      const live = A.ui.review && !A.ui.review.done ? A.ui.review : (F.peek ? F.peek() : null);
      const left = all.new + all.learn + all.review;

      /* today and the last 14 days, from the review log */
      const log = A.state.revlog || [], t0 = F.dayStart(), DAYS = 14, perDay = new Array(DAYS).fill(0);
      log.forEach((r) => { const d = Math.floor((t0 - F.dayStart(r.t)) / A.DAY + 0.5); if (d >= 0 && d < DAYS) perDay[DAYS - 1 - d]++; });
      const doneToday = perDay[DAYS - 1], peak = Math.max(1, ...perDay);
      let streak = 0; for (let i = DAYS - (doneToday ? 1 : 2); i >= 0 && perDay[i]; i--) streak++;
      const dayName = (i) => new Date(t0 - (DAYS - 1 - i) * A.DAY).toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric' });
      const week = perDay.map((n, i) => `<i class="${i === DAYS - 1 ? 'now' : ''}" style="height:${n ? Math.max(8, Math.round((n / peak) * 100)) : 3}%" title="${dayName(i)}: ${n} ${n === 1 ? 'card' : 'cards'}"></i>`).join('');

      /* every deck's grade, for the ladder */
      const LADDER = ['', 'B', 'A', 'A*', 'S'], ladder = {};
      LADDER.forEach((g) => { ladder[g] = 0; });
      const grades = {};
      A.state.subjects.forEach((s) => s.topics.forEach((t) => { const tc = cards.filter((c) => c.topicId === t.id); const gr = F.deckGrade(tc); if (gr) { grades[t.id] = gr; ladder[gr.g]++; } }));
      const decksAll = Object.keys(grades).length;

      const scards = cards.filter((c) => c.subjectId === sel.id), has = new Set(scards.map((c) => c.topicId));
      const groups = {}, gorder = [], empty = [];
      sel.topics.forEach((t) => { if (!has.has(t.id)) { empty.push(t); return; } const k = t.group || ''; if (!groups[k]) { groups[k] = []; gorder.push(k); } groups[k].push(t); });
      const few = sel.id === 'maths';
      let atS = 0; Object.keys(grades).forEach((id) => { if (has.has(id) && grades[id].g === 'S') atS++; });
      const pill = (n, k, w) => `<span class="fcx-pill" data-k="${k}"${n ? '' : ' data-zero'}><b>${n}</b> ${w}</span>`;
      const tile = (t) => {
        const gr = grades[t.id], cn = F.counts(F.deckFor(sel.id, t.id)), due = cn.new + cn.learn + cn.review;
        return `<a class="fcx-deck" href="#/cards/topic?id=${t.id}" style="--c:${sel.color}">
          <span class="fcx-deck-top">${badge(gr.g)}<span class="fcx-due">${due ? `${cn.new ? `<span data-k="new">${cn.new} new</span>` : ''}${cn.learn ? `<span data-k="learn">${cn.learn} learning</span>` : ''}${cn.review ? `<span data-k="review">${cn.review} due</span>` : ''}` : '<span class="muted">Nothing due</span>'}</span></span>
          <span class="fcx-deck-name">${t.group && !few ? `<small>${esc(t.group)}</small>` : ''}${esc(t.name)}</span>
          <span class="fcx-deck-foot"><span class="fcx-meter"><i style="width:${Math.round(gr.prog * 100)}%"></i></span><span class="fcx-deck-meta"><span>${gr.mature} of ${gr.total} memorised</span><span>${Math.round(gr.prog * 100)}%</span></span><span class="fcx-next">${esc(gr.next)}</span></span></a>`;
      };
      // one grid in spec order: a few decks per group left big gaps when every group had its own row
      const body = gorder.length ? `<div class="fcx-grid">${gorder.map((k) => groups[k].map(tile).join('')).join('')}</div>` : '';
      const unsorted = scards.filter((c) => !sel.topics.some((t) => t.id === c.topicId));
      const scn = F.counts(sel.name), wrong = F.wrongIds(scards), sdue = scn.new + scn.learn + scn.review;
      const tabs = subs.map((s) => { const c = F.counts(s.name), n = c.new + c.learn + c.review, on = s.id === sel.id; return `<a class="fcx-tab" href="#/cards?s=${s.id}" style="--c:${s.color}" aria-current="${on ? 'page' : 'false'}"><span class="fcx-dot"></span>${esc(s.name)}${n ? `<span class="fcx-tab-n">${n}</span>` : ''}</a>`; }).join('');
      const today = new Date().toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' });
      const shareDone = doneToday + left ? doneToday / (doneToday + left) : 1;

      return `<section class="fcx-hero">
          <img class="fcx-photo" src="gallery/flashcards.webp?v=aces" alt="" draggable="false"><span class="fcx-shade"></span>
          <div class="fcx-hero-in">
            <div class="fcx-cap">Cards · ${today}</div>
            <h1 class="fcx-title">${left ? `${left} <i>to study today</i>` : `All done <i>for today</i>`}</h1>
            <div class="fcx-pills">${pill(all.new, 'new', 'new')}${pill(all.learn, 'learn', 'learning')}${pill(all.review, 'review', 'to review')}</div>
            <div class="fcx-today"><span class="fcx-meter"><i style="width:${Math.round(shareDone * 100)}%"></i></span><span class="mono">${doneToday} DONE TODAY${streak > 1 ? ' · ' + streak + ' DAY STREAK' : ''}</span></div>
            <div class="fcx-actions"><button class="btn" data-act="fcStudy" data-deck="" ${ready.new + ready.learn + ready.review ? '' : 'disabled'}>${live ? 'Study all' : left ? 'Start studying' : 'Study all'}</button><button class="btn ghost" data-act="sprint" ${F.sprintIds('').length ? '' : 'disabled'}>Card sprint</button><a class="btn ghost" href="#/cards/manage">Manage cards</a></div>
          </div>
        </section>
        ${live ? `<a class="fcx-live" href="#/cards/study"><span>You have a cards session open${live.n ? ', ' + live.n + ' answered' : ''}</span><b>Carry on →</b></a>` : ''}
        ${waiting ? `<div class="study-tip">${later} learning ${later === 1 ? 'card is' : 'cards are'} due later. Next review at ${new Date(waiting.due).toLocaleTimeString('en-GB', { hour:'2-digit', minute:'2-digit' })}.</div>` : ''}
        ${oldOnes ? `<div class="study-tip" style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px"><span>${oldOnes} old ${oldOnes === 1 ? 'card was' : 'cards were'} replaced by corrected ones and ${oldOnes === 1 ? 'is' : 'are'} tagged delete-me.</span><button class="btn sm" data-act="fcDelOld">Delete ${oldOnes === 1 ? 'it' : 'them'}</button></div>` : ''}
        <section class="fcx-strip">
          <div class="fcx-box"><div class="fcx-box-h"><span class="label">Last 14 days</span><span class="mono muted">${perDay.reduce((a, b) => a + b, 0)} REVIEWS</span></div><div class="fcx-bars">${week}</div></div>
          <div class="fcx-box"><div class="fcx-box-h"><span class="label">Deck grades</span><span class="mono muted">${decksAll} ${decksAll === 1 ? 'DECK' : 'DECKS'} · GOAL ALL S</span></div><div class="fcx-ladder">${LADDER.map((g) => `<div${ladder[g] ? '' : ' data-zero'}><b>${ladder[g]}</b>${`<span class="rk" data-g="${g}">${g || '–'}</span>`}</div>`).join('')}</div></div>
        </section>
        <nav class="fcx-tabs" aria-label="Subjects">${tabs}</nav>
        <section class="fcx-subject" style="--c:${sel.color}">
          <div class="fcx-sub-h"><div><h2 class="fcx-sub-name">${esc(sel.name)}</h2><div class="mono muted fcx-sub-meta">${scards.length} CARDS · ${has.size} ${has.size === 1 ? 'DECK' : 'DECKS'} · ${atS} AT S</div></div>
            <div class="fcx-sub-act"><button class="btn sm" data-act="fcStudy" data-deck="${esc(sel.name)}" ${sdue ? '' : 'disabled'}>Study ${esc(sel.name)}${sdue ? ' (' + sdue + ')' : ''}</button><button class="btn ghost sm" data-act="fcRedo" data-subject="${sel.id}" data-mode="wrong" ${wrong.length ? '' : 'disabled'}>Redo the ones I got wrong (${wrong.length})</button></div></div>
          ${sLine(sel, scards)}
          ${body || `<div class="fcx-none"><p>No ${esc(sel.name)} cards yet.</p><p class="note">${few ? 'Maths cards are only formulas and identities, so only topics with cards show here.' : 'Ask Claude to make the cards after a lesson and they land here, one deck per topic.'}</p></div>`}
          ${unsorted.length ? `<p class="note">${unsorted.length} ${unsorted.length === 1 ? 'card has' : 'cards have'} no topic. Open Manage cards, Browse, and edit them to pick one.</p>` : ''}
          ${empty.length && !few ? `<details class="fcx-empty"><summary><span class="label">No cards yet</span><span class="mono muted">${empty.length} ${empty.length === 1 ? 'TOPIC' : 'TOPICS'}</span></summary><div>${empty.map((t) => `<a href="#/cards/topic?id=${t.id}">${esc(t.name)}</a>`).join('')}</div></details>` : ''}
        </section>`;
    }
  };

  /* ---------- one topic ---------- */
  A.routes['cards/topic'] = {
    render(q) {
      const tt = A.topic(q.id);
      if (!tt) return `<section class="panel"><h1 class="h1">Topic not found</h1><div><a class="btn" href="#/cards">Back to cards</a></div></section>`;
      const s = tt.subject, t = tt.topic, deck = F.deckFor(s.id, t.id), cards = F.topicCards(t.id), ready = cards.filter((c) => !A.parts.short(c).length), gr = F.deckGrade(cards);
      const cn = F.counts(deck), due = cn.new + cn.learn + cn.review, wrong = F.wrongIds(ready);
      const needs = (c) => { const l = A.parts.short(c); return l.length ? 'WAITS FOR ' + esc(l.map((x) => x.name).join(' AND ').toUpperCase()) : ''; };
      const find = (q.find || '').toLowerCase(), heldOne = A.playCards.waiting(), on = A.playCards.topicOn(s.id, t.id), aside = (A.state.cardsOld || []).filter((c) => c.topicId === t.id).length;
      const shown = cards.filter((c) => !find || (c.front + ' ' + c.back + ' ' + c.tags.join(' ') + ' ' + c.deck).toLowerCase().indexOf(find) >= 0).sort((a, b) => (a.deck < b.deck ? -1 : a.deck > b.deck ? 1 : a.pos - b.pos));
      const rowOf = (c) => c.type === 'play' ? `<button class="line" data-act="fcPlayOne" data-id="${c.id}" data-name="${esc(c.front)}" style="width:100%;text-align:left;color:inherit;background:none;border:0;border-bottom:1px solid var(--line);flex-wrap:nowrap;gap:10px;padding:10px 0;cursor:pointer"><div style="flex:1 1 0;min-width:0"><div style="font-size:15px;font-weight:600;overflow-wrap:anywhere">${esc(c.front)}</div><div class="mono muted" style="font-size:11px;margin-top:2px">${c.lv && c.queue !== 'new' ? { J: 'RECOGNISE IT', Q: 'RECALL IT', K: 'USE IT' }[c.lv] + '. ' : ''}${heldOne(c) ? 'AFTER THE MOCK. ' : ''}${needs(c) || F.dueText(c)}</div></div><span class="mono" style="flex:none;font-size:12px;color:var(--accent)">Play</span></button>` : `<a class="line" href="#/cards/edit?id=${c.id}" style="text-decoration:none;color:inherit;flex-wrap:nowrap;gap:10px;padding:10px 0"><div style="flex:1 1 0;min-width:0"><div style="font-size:15px;font-weight:600;overflow-wrap:anywhere">${esc(plain(c.type === 'reverse' ? c.back : c.front).slice(0, 180))}</div><div class="mono muted" style="font-size:11px;margin-top:2px">${{ basic: 'BASIC', reverse: 'REVERSED', cloze: 'CLOZE ' + (c.cloze || ''), scheme: 'MARK SCHEME' }[c.type] || 'BASIC'}. ${F.dueText(c)}${c.lapses ? '. ' + c.lapses + ' LAPSES' : ''}${c.tags.length ? '. #' + esc(c.tags.join(' #')) : ''}</div></div><span class="mono" style="flex:none;font-size:12px;color:var(--accent)">Edit</span></a>`;
      const bySub = {}, subOrder = [];
      shown.slice(0, 300).forEach((c) => { const k = F.subOf(c); if (!bySub[k]) { bySub[k] = []; subOrder.push(k); } bySub[k].push(c); });
      subOrder.sort((a, b) => (a === '' ? -1 : b === '' ? 1 : a.localeCompare(b)));
      const list = subOrder.map((k) => (k ? `<div class="label" style="font-size:11px;margin-top:12px">${esc(k)} (${bySub[k].length})</div>` : '') + bySub[k].map(rowOf).join('')).join('');
      const subs = Array.from(new Set(cards.map(F.subOf).filter(Boolean)));
      return `<section><a class="mono muted" href="#/cards?s=${s.id}" style="font-size:12px">${esc(s.name.toUpperCase())} CARDS</a><div style="display:flex;align-items:center;gap:16px;margin-top:10px;flex-wrap:wrap">${badge(gr && gr.g, true)}<div style="flex:1 1 220px;min-width:0"><h1 class="h1" style="font-size:clamp(26px,5vw,44px)">${esc(t.name)}</h1><div class="mono muted" style="font-size:12px;margin-top:4px">${gr ? gr.total + ' CARDS. ' + gr.mature + ' MEMORISED' + (gr.rec !== null ? '. RECALL ' + gr.rec + '%' : '') : 'NO CARDS YET'}</div></div></div></section>
        ${gr ? `<section class="panel" style="display:flex;flex-direction:column;gap:10px;flex:none">${bar(gr.prog, s.color)}<p class="note" style="margin:0">${esc(gr.next)}</p></section>` : `<section class="panel"></section>`}
        ${cards.length ? `<section class="panel" style="display:flex;flex-direction:row;flex-wrap:wrap;gap:12px 20px;align-items:center;justify-content:space-between"><p class="note" style="margin:0;flex:1 1 260px">${on ? 'This topic is in Today: a few new cards a day, then each one comes back at growing gaps.' : A.parts.partly(t.id) ? `You’ve done ${A.parts.done(t.id).length} of its ${A.parts.of(t.id).length} parts, so only their cards are in Today.` : 'This topic is not in Today. Switch it on once you have revised it, and its cards will keep it in your head.'}</p><button class="btn${on ? ' ghost' : ''}" data-act="fcLearnt" data-topic="${t.id}" aria-pressed="${on}">${on ? 'Take it out of Today' : A.parts.partly(t.id) ? 'I’ve done the rest' : 'I’ve revised this'}</button></section>` : ''}
        <section style="display:flex;flex-wrap:wrap;gap:10px;align-items:center"><button class="btn" data-act="fcStudy" data-deck="${esc(deck)}" ${due ? '' : 'disabled'}>Study due (${due})</button><span class="fc-nums">${num(cn.new, 'new')}${num(cn.learn, 'learn')}${num(cn.review, 'review')}</span><button class="btn ghost" data-act="fcRedo" data-topic="${t.id}" data-mode="all" ${ready.length ? '' : 'disabled'}>${cards.some((c) => c.type === 'play') ? 'Play the whole topic' : 'Redo this topic'} (${ready.filter((c) => c.queue !== 'suspended').length})</button><button class="btn ghost" data-act="fcRedo" data-topic="${t.id}" data-mode="wrong" ${wrong.length ? '' : 'disabled'}>Redo the ones I got wrong (${wrong.length})</button></section>
        
        <section class="panel" id="fc-topic-cards"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;align-items:flex-end"><h2 class="label">Cards in this topic</h2><form data-form="fcTopicFind" class="fr" style="flex:1 1 300px;justify-content:flex-end"><input type="hidden" name="id" value="${t.id}"><label class="f">Search<input name="find" value="${esc(q.find || '')}" placeholder="Text or tag"></label><button class="btn ghost sm" type="submit" style="align-self:flex-end">Find</button></form></div>
          <p class="note">${shown.length} ${shown.length === 1 ? 'card' : 'cards'}${shown.length > 300 ? ', first 300 shown' : ''}.</p>${list || '<p class="note">No cards here yet.</p>'}${aside ? `<p class="note"><a href="#/cards/old?t=${t.id}">${A.plural(aside, 'old card')} set aside</a></p>` : ''}</section>
        <form class="panel" data-form="fcAddTopic" style="gap:14px"><h2 class="label">Add a card to ${esc(t.name)}</h2><input type="hidden" name="topicId" value="${t.id}">
          <div class="fr"><label class="f">Type<select name="type"><option value="basic">Basic</option><option value="reversed">Basic and reversed</option><option value="cloze">Cloze</option><option value="scheme">Mark scheme. Tick the points</option></select></label><label class="f">Sub-deck (optional)<input name="sub" list="fc-subs" maxlength="60" placeholder="e.g. Floating point"><datalist id="fc-subs">${subs.map((x) => `<option value="${esc(x)}">`).join('')}</datalist></label></div>
          <label class="f">Front. For cloze, wrap answers like {{c1::answer}}<textarea name="front" required rows="3" maxlength="4000"></textarea></label>
          <label class="f">Back (cloze: extra info; mark scheme: one point per line)<textarea name="back" rows="4" maxlength="6000"></textarea></label>
          <div><button class="btn sm" type="submit">Add card</button></div></form>`;
    }
  };
  A.forms.fcTopicFind = (f) => { location.hash = '#/cards/topic?id=' + encodeURIComponent(f.id.value) + (f.find.value.trim() ? '&find=' + encodeURIComponent(f.find.value.trim()) : ''); };
  A.forms.fcAddTopic = (f) => {
    const tt = A.topic(f.topicId.value), type = f.type.value, front = f.front.value.trim(), back = f.back.value.trim();
    if (!tt || !front) return;
    if (type === 'cloze' && !F.clozeNums(front).length) { A.toast('A cloze card needs at least one {{c1::answer}} in the front.'); return; }
    if (type === 'scheme' && !back) { A.toast('Put each mark point on its own line in the back.'); return; }
    const r = F.upsert({ deck: F.deckFor(tt.subject.id, tt.topic.id, f.sub.value), type, front, back, subjectId: tt.subject.id, topicId: tt.topic.id, points: type === 'scheme' ? back.split('\n').map((x) => x.trim()).filter(Boolean) : undefined });
    A.save(); A.render();
    A.toast(r.added ? (r.added === 1 ? 'Card added' : r.added + ' cards added') : r.updated ? 'That front was already in the deck, so it was updated' : r.error || 'Nothing added');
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
