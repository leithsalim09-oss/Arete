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

  /* ---------- deck grade, E to S ----------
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
    if (g === 'E') next = 'Learn ' + pl(need(0.25, seen), 'more card') + ' for D';
    else if (g === 'D') next = seen < total ? 'Learn the last ' + pl(total - seen, 'new card') + ' for C' : pl(need(0.5, d3), 'more card') + ' to 3 days for C';
    else if (g === 'C') next = pl(need(0.8, d7), 'more card') + ' to 7 days for B';
    else if (g === 'B') next = mature < 0.8 * total ? pl(need(0.8, mature), 'more card') + ' memorised (21 days) for A' : 'Recall ' + rec + '%, needs 85% for A';
    else if (g === 'A') next = mature < 0.9 * total ? pl(need(0.9, mature), 'more card') + ' memorised for A*' : 'Recall ' + rec + '%, needs 90% for A*';
    else if (g === 'A*') next = mature < total ? pl(total - mature, 'card') + ' still to memorise for S' : learning ? pl(learning, 'card') + ' in learning' : leech ? pl(leech, 'leech') + ' to fix' : 'Recall ' + rec + '%, needs 90% for S';
    else next = 'Fully memorised. Keep reviewing to hold S.';
    return { g, total, seen, mature, learning, leech, rec, prog: mature / total, next };
  };
  F.topicCards = (tid) => F.all().filter((c) => c.topicId === tid);
  // what a topic's flashcard deck says about it, on the rating scale: the deck grade's floor plus a little for progress.
  // Needs 5 cards, so a couple of stray cards do not rate a topic. Used by A.topicGrade (grades.js).
  A.cardMemory = (tid) => {
    const cards = F.topicCards(tid);
    if (cards.length < 5) return null;
    const d = F.deckGrade(cards);
    return d ? { g: d.g, r: A.GRADE_FLOOR[d.g] + 60 * d.prog } : null;
  };

  /* ---------- the subject's S line ---------- */
  const dayBefore = (key) => { const d = new Date(A.fromKey(key)); d.setDate(d.getDate() - 1); return d; };
  const fmt = (d) => d.toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'long' });
  const sLine = (s, cards) => {
    const ex = A.examDateOf(s);
    if (!ex) return '<p class="note">Add this subject\'s exam in Telos to see the date every deck should be at S.</p>';
    const sBy = dayBefore(ex), learnBy = new Date(sBy.getTime() - 30 * A.DAY), unseen = cards.filter((c) => c.queue === 'new').length;
    const days = Math.max(0, Math.ceil((learnBy.getTime() - Date.now()) / A.DAY));
    const pace = unseen && days ? ` That is about ${Math.ceil(unseen / days)} new ${Math.ceil(unseen / days) === 1 ? 'card' : 'cards'} a day for the ${unseen} not learned yet.` : unseen ? ` ${unseen} cards are not learned yet and the learn-by date has passed.` : '';
    return `<p class="note">Every deck at S by <b>${fmt(sBy)}</b>, the day before the exam. A new card takes about a month of reviews to be memorised, so learn every card by about <b>${fmt(learnBy)}</b>.${pace}</p>`;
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
      const scards = cards.filter((c) => c.subjectId === sel.id);
      const groups = {}, gorder = [];
      // Maths cards are only formulas and identities to memorise, so Maths lists just the topics that have cards
      const few = sel.id === 'maths', has = new Set(scards.map((c) => c.topicId));
      sel.topics.filter((t) => !few || has.has(t.id)).forEach((t) => { const k = t.group || ''; if (!groups[k]) { groups[k] = []; gorder.push(k); } groups[k].push(t); });
      let atS = 0, withCards = 0;
      const row = (t) => {
        const tc = scards.filter((c) => c.topicId === t.id), gr = F.deckGrade(tc);
        if (gr) { withCards++; if (gr.g === 'S') atS++; }
        const cn = tc.length ? F.counts(F.deckFor(sel.id, t.id)) : null;
        return `<a class="line" href="#/cards/topic?id=${t.id}" style="text-decoration:none;color:inherit;gap:12px;align-items:center">${badge(gr && gr.g)}<span style="flex:1 1 200px;min-width:0;display:flex;flex-direction:column;gap:6px"><span style="font-size:15px;font-weight:600">${esc(t.name)}</span>${gr ? bar(gr.prog, sel.color) : ''}<span class="mono muted" style="font-size:11px">${gr ? gr.mature + ' OF ' + gr.total + ' MEMORISED' : 'NO CARDS YET'}</span></span>${cn ? `<span class="fc-nums">${num(cn.new, 'new')}${num(cn.learn, 'learn')}${num(cn.review, 'review')}</span>` : ''}</a>`;
      };
      const body = gorder.map((k) => `${k ? `<div class="label" style="font-size:11px;margin-top:10px">${esc(k)}</div>` : ''}${groups[k].map(row).join('')}`).join('');
      const unsorted = scards.filter((c) => !sel.topics.some((t) => t.id === c.topicId));
      const scn = F.counts(sel.name), wrong = F.wrongIds(scards);
      const tabs = subs.map((s) => `<a class="btn ${s.id === sel.id ? '' : 'ghost'} sm" href="#/cards?s=${s.id}" style="${s.id === sel.id ? 'background:' + s.color + ';border-color:' + s.color + ';color:#03080B' : 'color:' + s.color}" aria-current="${s.id === sel.id ? 'page' : 'false'}">${esc(s.name)}</a>`).join('');
      return `<section style="display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px"><div><div class="label" style="letter-spacing:0.2em">Cards</div><h1 class="h1" style="margin-top:6px">${all.new + all.learn + all.review} to study today</h1><div class="fc-nums" style="margin-top:8px">${num(all.new, 'new')}<span class="mono muted">NEW</span>${num(all.learn, 'learn')}<span class="mono muted">LEARNING</span>${num(all.review, 'review')}<span class="mono muted">TO REVIEW</span></div></div>
        <div style="display:flex;flex-wrap:wrap;gap:10px"><button class="btn" data-act="fcStudy" data-deck="" ${ready.new + ready.learn + ready.review ? '' : 'disabled'}>Study all</button><button class="btn ghost" data-act="sprint" ${F.sprintIds('').length ? '' : 'disabled'}>Card sprint</button><a class="btn ghost" href="#/cards/manage">Manage cards</a></div></section>
        ${waiting ? `<div class="study-tip">${later} learning ${later === 1 ? 'card is' : 'cards are'} due later. Next review at ${new Date(waiting.due).toLocaleTimeString('en-GB', { hour:'2-digit', minute:'2-digit' })}.</div>` : ''}
        ${live ? `<a class="cardlink" href="#/cards/study" style="flex:none;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:16px 22px;border-color:var(--accent)"><span style="font-size:15px;font-weight:600">You have a cards session open${live.n ? ', ' + live.n + ' answered' : ''}</span><span style="font-size:14px;font-weight:700;color:var(--accent)">Carry on</span></a>` : ''}
        ${oldOnes ? `<div class="study-tip" style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px"><span>${oldOnes} old ${oldOnes === 1 ? 'card was' : 'cards were'} replaced by corrected ones and ${oldOnes === 1 ? 'is' : 'are'} tagged delete-me.</span><button class="btn sm" data-act="fcDelOld">Delete ${oldOnes === 1 ? 'it' : 'them'}</button></div>` : ''}
        <nav style="display:flex;flex-wrap:wrap;gap:8px" aria-label="Subjects">${tabs}</nav>
        <section class="panel col" style="gap:10px"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;align-items:flex-end"><div><h2 class="h3" style="color:${sel.color}">${esc(sel.name)}</h2><div class="mono muted" style="font-size:12px;margin-top:4px">${scards.length} CARDS. ${atS} OF ${few ? withCards : sel.topics.length} DECKS AT S</div></div>
          <div style="display:flex;flex-wrap:wrap;gap:8px"><button class="btn sm" data-act="fcStudy" data-deck="${esc(sel.name)}" ${scn.new + scn.learn + scn.review ? '' : 'disabled'}>Study ${esc(sel.name)} (${scn.new + scn.learn + scn.review})</button><button class="btn ghost sm" data-act="fcRedo" data-subject="${sel.id}" data-mode="wrong" ${wrong.length ? '' : 'disabled'}>Redo the ones I got wrong (${wrong.length})</button></div></div>
          ${sLine(sel, scards)}${few ? `${body ? '' : '<p class="note">No Maths cards yet.</p>'}` : ''}${body}${unsorted.length ? `<div class="label" style="font-size:11px;margin-top:10px">Not in a topic</div><p class="note">${unsorted.length} ${unsorted.length === 1 ? 'card has' : 'cards have'} no topic. Open Manage cards, Browse, and edit them to pick one.</p>` : ''}</section>`;
    }
  };

  /* ---------- one topic ---------- */
  A.routes['cards/topic'] = {
    render(q) {
      const tt = A.topic(q.id);
      if (!tt) return `<section class="panel"><h1 class="h1">Topic not found</h1><div><a class="btn" href="#/cards">Back to cards</a></div></section>`;
      const s = tt.subject, t = tt.topic, deck = F.deckFor(s.id, t.id), cards = F.topicCards(t.id), gr = F.deckGrade(cards);
      const cn = F.counts(deck), due = cn.new + cn.learn + cn.review, wrong = F.wrongIds(cards);
      const find = (q.find || '').toLowerCase();
      const shown = cards.filter((c) => !find || (c.front + ' ' + c.back + ' ' + c.tags.join(' ') + ' ' + c.deck).toLowerCase().indexOf(find) >= 0).sort((a, b) => (a.deck < b.deck ? -1 : a.deck > b.deck ? 1 : a.pos - b.pos));
      const rowOf = (c) => `<a class="line" href="#/cards/edit?id=${c.id}" style="text-decoration:none;color:inherit;flex-wrap:nowrap;gap:10px;padding:10px 0"><div style="flex:1 1 0;min-width:0"><div style="font-size:15px;font-weight:600;overflow-wrap:anywhere">${esc(plain(c.type === 'reverse' ? c.back : c.front).slice(0, 180))}</div><div class="mono muted" style="font-size:11px;margin-top:2px">${{ basic: 'BASIC', reverse: 'REVERSED', cloze: 'CLOZE ' + (c.cloze || ''), scheme: 'MARK SCHEME' }[c.type] || 'BASIC'}. ${F.dueText(c)}${c.lapses ? '. ' + c.lapses + ' LAPSES' : ''}${c.tags.length ? '. #' + esc(c.tags.join(' #')) : ''}</div></div><span class="mono" style="flex:none;font-size:12px;color:var(--accent)">Edit</span></a>`;
      const bySub = {}, subOrder = [];
      shown.slice(0, 300).forEach((c) => { const k = F.subOf(c); if (!bySub[k]) { bySub[k] = []; subOrder.push(k); } bySub[k].push(c); });
      subOrder.sort((a, b) => (a === '' ? -1 : b === '' ? 1 : a.localeCompare(b)));
      const list = subOrder.map((k) => (k ? `<div class="label" style="font-size:11px;margin-top:12px">${esc(k)} (${bySub[k].length})</div>` : '') + bySub[k].map(rowOf).join('')).join('');
      const subs = Array.from(new Set(cards.map(F.subOf).filter(Boolean)));
      return `<section><a class="mono muted" href="#/cards?s=${s.id}" style="font-size:12px">${esc(s.name.toUpperCase())} CARDS</a><div style="display:flex;align-items:center;gap:16px;margin-top:10px;flex-wrap:wrap">${badge(gr && gr.g, true)}<div style="flex:1 1 220px;min-width:0"><h1 class="h1" style="font-size:clamp(26px,5vw,44px)">${esc(t.name)}</h1><div class="mono muted" style="font-size:12px;margin-top:4px">${gr ? gr.total + ' CARDS. ' + gr.mature + ' MEMORISED' + (gr.rec !== null ? '. RECALL ' + gr.rec + '%' : '') : 'NO CARDS YET'}</div></div></div></section>
        ${gr ? `<section class="panel" style="display:flex;flex-direction:column;gap:10px;flex:none">${bar(gr.prog, s.color)}<p class="note" style="margin:0">${esc(gr.next)}</p></section>` : `<section class="panel"></section>`}
        <section style="display:flex;flex-wrap:wrap;gap:10px;align-items:center"><button class="btn" data-act="fcStudy" data-deck="${esc(deck)}" ${due ? '' : 'disabled'}>Study due (${due})</button><span class="fc-nums">${num(cn.new, 'new')}${num(cn.learn, 'learn')}${num(cn.review, 'review')}</span><button class="btn ghost" data-act="fcRedo" data-topic="${t.id}" data-mode="all" ${cards.length ? '' : 'disabled'}>Redo this topic (${cards.filter((c) => c.queue !== 'suspended').length})</button><button class="btn ghost" data-act="fcRedo" data-topic="${t.id}" data-mode="wrong" ${wrong.length ? '' : 'disabled'}>Redo the ones I got wrong (${wrong.length})</button></section>
        
        <section class="panel" id="fc-topic-cards"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;align-items:flex-end"><h2 class="label">Cards in this topic</h2><form data-form="fcTopicFind" class="fr" style="flex:1 1 300px;justify-content:flex-end"><input type="hidden" name="id" value="${t.id}"><label class="f">Search<input name="find" value="${esc(q.find || '')}" placeholder="Text or tag"></label><button class="btn ghost sm" type="submit" style="align-self:flex-end">Find</button></form></div>
          <p class="note">${shown.length} ${shown.length === 1 ? 'card' : 'cards'}${shown.length > 300 ? ', first 300 shown' : ''}.</p>${list || '<p class="note">No cards here yet.</p>'}</section>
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
  A.acts.fcRedo = (el) => {
    const tt = el.dataset.topic ? A.topic(el.dataset.topic) : null, sub = el.dataset.subject ? A.subject(el.dataset.subject) : null;
    const cards = tt ? F.topicCards(tt.topic.id) : sub ? F.all().filter((c) => c.subjectId === sub.id) : [];
    const ids = el.dataset.mode === 'wrong' ? F.wrongIds(cards) : cards.filter((c) => c.queue !== 'suspended').map((c) => c.id);
    const name = tt ? tt.topic.name : sub ? sub.name : '';
    F.start(tt ? F.deckFor(tt.subject.id, tt.topic.id) : sub ? sub.name : '', false, { ids: shuffle(ids), label: (el.dataset.mode === 'wrong' ? 'Redo the ones I got wrong: ' : 'Redo: ') + name, empty: 'No cards to redo here' });
  };
})();
