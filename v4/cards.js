/* Cards as a game of patience: a column for each topic's deck, face down until you know the card, slid out when it is due.
   The scheduler, the session and the decks are the app's own (flashcards.js, cards-decks.js). */
(function () {
  const A = window.A, V = A.v4, F = A.fc, esc = A.esc, $ = V.$, $$ = V.$$;

  // small suits for the corners: clubs for Comp Sci, spades for Maths, diamonds for Economics
  const SUIT = {
    cs: '<path d="M0-160a72 72 0 0 0-58 114.500A72 72 0 1 0-9 60c-1 40-13 70-45 98H54C22 130 10 100 9 60A72 72 0 1 0 58-45.500 72 72 0 0 0 0-160Z"/>',
    maths: '<path d="M0-172C-30-112-132-70-132 14c0 46 34 78 74 78 22 0 40-10 50-26 0 38-14 66-46 92h108C22 132 8 104 8 66c10 16 28 26 50 26 40 0 74-32 74-78C132-70 30-112 0-172Z"/>',
    econ: '<path d="M0-172C30-112 78-50 128 0 78 50 30 112 0 172-30 112-78 50-128 0-78-50-30-112 0-172Z"/>'
  };
  const pip = (sid) => (SUIT[sid] ? `<svg viewBox="-165 -178 330 356" aria-hidden="true">${SUIT[sid]}</svg>` : '');
  V.pip = pip;
  const corners = (c) => { const m = c.type === 'scheme' && c.points.length ? c.points.length : '', s = c.subjectId || F.subjects()[0].id; return `<span class="cnr">${m}${pip(s)}</span><span class="cnr br" aria-hidden="true">${m}${pip(s)}</span>`; };
  const plain = (c) => { const d = document.createElement('div'); d.innerHTML = F.faces(c).front; return d.textContent.replace(/\$+/g, '').replace(/\s+/g, ' ').trim(); };

  /* ---------- the table ---------- */
  const MOST = 60; // cards drawn in one column: a bigger deck shows an even sample
  let sid = '', cols = [], after = false; // after: the table of cards that wait until the mocks are over
  const withCards = () => F.subjects().filter((s) => F.all().some((c) => c.subjectId === s.id && c.queue !== 'suspended'));
  const layOut = (s) => {
    const now = Date.now(), held = A.playCards.holder(now), wait = A.playCards.waiting(now), all = F.all().filter((c) => c.subjectId === s.id && c.queue !== 'suspended' && wait(c) === after), due = new Set();
    (() => { const b = F.buried(now); return F.newOrder(all.filter((c) => c.queue === 'new' && !b.has(c.id)), now); })().slice(0, F.counts(s.name, now).new).forEach((c) => due.add(c.id));
    all.forEach((c) => { if (held(c)) return; if (c.queue === 'review' ? c.due <= now : c.queue !== 'new' && c.due < F.dayAdd(now, 1)) due.add(c.id); });
    const known = (c) => c.queue === 'review';
    const pile = (id, name, deck, l) => {
      const n = l.length, k = l.filter(known).length, step = n > MOST ? n / MOST : 1, pick = l.slice().sort((a, b) => known(a) - known(b) || a.pos - b.pos), show = Array.from({ length: Math.min(n, MOST) }, (_, i) => pick[Math.floor(i * step)]);
      const top = pick.filter((c) => known(c) && due.has(c.id))[0]; // a card you know and owe today goes on top, where you can read it
      if (top) { const i = show.indexOf(top); if (i >= 0) show.splice(i, 1); else show.pop(); show.push(top); }
      return { id, name, deck, n, k, on: !id || A.playCards.topicOn(s.id, id), some: !!id && A.parts.partly(id), sw: !!id && (!after || !F.all().some((c) => c.topicId === id && !wait(c))), due: l.filter((c) => due.has(c.id)).length, show: show.map((c) => ({ c, up: known(c), due: due.has(c.id) })) };
    };
    const out = s.topics.map((t) => [t, all.filter((c) => c.topicId === t.id)]).filter((x) => x[1].length).map(([t, l]) => pile(t.id, V.bare(t.name), F.deckFor(s.id, t.id), l));
    const rest = all.filter((c) => !s.topics.some((t) => t.id === c.topicId));
    return rest.length ? out.concat(pile('', 'Other cards', '', rest)) : out;
  };
  const tableHtml = () => cols.map((k, i) => `<div class="cl7${k.on || k.some || after ? '' : ' off'}" data-i="${i}">${k.id ? `<button class="rl7" data-act="v4play" data-topic="${esc(k.id)}">` : '<a class="rl7" href="#/cards/manage">'}<strong>${esc(k.name)}</strong><span>${k.k ? `${k.k} of ${k.n} known` : `${k.n} to learn`}</span>${k.id ? '</button>' : '</a>'}${k.sw ? `<button class="lrn7" data-act="fcLearnt" data-topic="${esc(k.id)}" aria-pressed="${k.on}" aria-label="${esc(k.name)}: ${k.on ? 'in Today' : k.some ? 'part of it is in Today. I’ve done the rest' : 'I’ve revised this'}">${k.on ? '✓ In Today' : k.some ? 'I’ve done the rest' : 'I’ve revised this'}</button>` : '<i></i>'}<div class="fan7" role="button" tabindex="0" aria-label="${esc(k.name)}, ${k.due} due today">${k.show.map((x, j) => `<i class="pk${x.up ? '' : ' down'}${x.due ? ' due' : ''}">${j === k.show.length - 1 && x.up ? `${corners(x.c)}<p>${esc(plain(x.c))}</p>` : ''}</i>`).join('')}</div></div>`).join('');
  const spread = (first) => {
    const box = $('#spreads'); if (!box || !box.clientWidth) return;
    const most = Math.max(...cols.map((k) => k.show.length), 2);
    $$('.fan7', box).forEach((f) => {
      const C = $$('.pk', f), st = A.clamp((f.clientHeight - C[0].offsetHeight) / (most - 1), 3, 11); f.dataset.st = st;
      C.forEach((c, j) => { c.style.top = j * st + 'px'; c.style.transitionDelay = first && !V.calm ? j * 9 + 'ms' : ''; });
    });
    if (!first || V.calm) return;
    box.classList.add('shut'); void box.offsetWidth; requestAnimationFrame(() => box.classList.remove('shut'));
    setTimeout(() => $$('.pk', box).forEach((c) => { c.style.transitionDelay = ''; }), 1100);
  };
  // the cards under the pointer lean out, and the one you are on is shown full size beside the column
  let live = null, at = -1;
  const rest = () => { if (!live) return; $$('.pk', live).forEach((c) => { c.style.transform = ''; }); live.classList.remove('hot'); live = null; at = -1; const p = $('#peek'); if (p) p.classList.remove('on'); };
  const riffle = (e) => {
    const col = e.target.closest('.cl7'); if (!col || e.target.closest('.rl7, .lrn7') || e.pointerType === 'touch') { rest(); return; }
    if (col !== live) { rest(); live = col; col.classList.add('hot'); }
    const fan = $('.fan7', col), r = fan.getBoundingClientRect(), st = +fan.dataset.st, C = $$('.pk', fan), y = e.clientY - r.top;
    if (y > (C.length - 1) * st + C[0].offsetHeight || y < -4) { rest(); return; }
    const f = A.clamp(Math.floor(y / st), 0, C.length - 1); if (f === at) return; at = f;
    C.forEach((c, j) => { const g = Math.exp(-((j - f) ** 2) / 7); c.style.transform = g > 0.02 ? `translateX(${(j === f ? 34 : 20) * g}px)` : ''; });
    const x = cols[col.dataset.i].show[f], p = $('#peek'), host = p.parentNode.getBoundingClientRect();
    p.innerHTML = `${corners(x.c)}<p>${esc(plain(x.c))}</p><small>${x.due ? 'Due today' : x.up ? 'You know this one' : 'Still to learn'}</small>`; p.classList.add('on');
    const pw = p.offsetWidth, ph = p.offsetHeight, right = r.right - host.left + 48;
    p.style.left = (right + pw < host.width - 10 ? right : r.left - host.left - pw - 16) + 'px'; p.style.top = A.clamp(r.top - host.top + f * st - ph * 0.3, 76, Math.max(76, host.height - ph - 100)) + 'px';
  };
  // a Comp Sci topic is learnt from its cards, so pressing it starts the day's set that Revise gives it
  V.topicSet = (id) => { const at = A.topic(id); return at && A.revise.learntByCards(at.subject.id) && !A.playCards.topicOn(at.subject.id, id) ? A.revise.cardsFor(id) : []; };
  // pressing a topic always plays it: the day's set, or today's cards if it is revised, otherwise all of them
  V.playTopic = (id) => {
    const at = A.topic(id); if (!at) return; const deck = F.deckFor(at.subject.id, id), n = F.readyCounts(deck), set = V.topicSet(id);
    if (set.length) { F.start('', false, { ids: set, label: V.tname(id), empty: 'Those cards are done for today' }); return; }
    if (n.new + n.learn + n.review) { F.start(deck, false); return; }
    const l = F.topicCards(id).filter((c) => c.queue !== 'suspended'), wait = l.map((c) => A.parts.short(c));
    if (l.length && wait.every((w) => w.length)) { A.toast(`These cards also need ${[...new Set(wait.flat().map((t) => V.bare(t.name)))].join(' and ')}. Revise that first`); return; }
    A.acts.fcRedo({ dataset: { topic: id, mode: 'all' } });
  };
  A.acts.v4play = (el) => V.playTopic(el.dataset.topic);
  const openDeck = (el) => { const k = cols[el.closest('.cl7').dataset.i]; if (k.id) V.playTopic(k.id); else location.hash = '#/cards/manage'; };
  // today's cards leave the table and stack up, then you start
  V.deal = () => {
    const box = $('#spreads'), D = $$('.pk.due', box); rest();
    if (V.calm || !D.length) { F.start('', false); return; }
    const cx = innerWidth / 2, cy = innerHeight / 2; box.classList.add('dealing');
    D.forEach((c, i) => { const r = c.getBoundingClientRect(); c.animate([{ transform: 'none' }, { transform: `translate(${cx - r.left - r.width / 2 + (i % 5 - 2) * 2}px,${cy - r.top - r.height / 2 - i * 0.5}px) rotate(${(i * 7 % 9) - 4}deg) scale(1.3)` }], { duration: 520, delay: i * 14, easing: 'cubic-bezier(.4,0,.1,1)', fill: 'both' }); });
    setTimeout(() => { if ($('#spreads') !== box) return; F.start('', false); if (V.key() === 'cards') setTimeout(() => { box.classList.remove('dealing'); D.forEach((c) => c.getAnimations().forEach((a) => a.cancel())); }, 300); }, 560 + D.length * 14);
  };
  A.acts.v4deal = () => V.deal();
  A.acts.v4deckSub = (el) => { sid = el.dataset.s; A.render(); };
  A.acts.v4after = () => { after = !after; A.render(); };

  A.routes.cards = {
    render() {
      const S = withCards(), c = F.readyCounts(''), n = c.new + c.learn + c.review, open = F.peek();
      if (!S.length) return '<div class="bg felt"></div><div class="dside7"><h1>No cards <i>yet</i></h1><p class="soft">Ask Claude to make cards for a topic, or add your own.</p><p class="acts"><a class="go" href="#/cards/manage">Add a card</a></p></div>';
      if (!S.some((s) => s.id === sid)) sid = S[0].id;
      const s = A.subject(sid), late = A.playCards.waiting(), wait = F.all().filter((x) => x.subjectId === sid && late(x)).length; if (!wait) after = false; cols = layOut(s);
      const parts = [c.new ? `${c.new} new` : '', c.learn ? `${c.learn} learning` : '', c.review ? `${c.review} to review` : ''].filter(Boolean).join(', ');
      return `<div class="bg felt"></div>
        <div class="dside7"><button class="stock" data-act="v4deal" aria-label="Deal today's cards"${n ? '' : ' disabled'}>${'<i class="pk down"></i>'.repeat(n ? 6 : 1)}</button><h1>${n ? `${V.plural(n, 'card')} <i>today</i>` : 'Done for <i>today</i>'}</h1><p class="soft">${n ? `${parts}, ${V.plural(V.cardMins(n), 'minute')}.` : 'Nothing is due.'}</p>
          <p class="acts">${n ? `<button class="go" data-act="v4deal">${open && open.n && !open.cram ? 'Start again' : 'Deal today’s cards'}</button>` : `<button class="ghost" data-act="fcRedo" data-subject="${s.id}" data-mode="wrong">Redo the ones you missed</button>`}${open && open.n ? '<a class="ghost" href="#/cards/study">Carry on</a>' : ''}${wait ? `<button class="ghost" data-act="v4after" aria-pressed="${after}">${after ? 'Mock cards' : 'After the mock'}</button>` : ''}</p>
          ${S.length > 1 ? `<div class="seg" role="group" aria-label="Subject">${S.map((x) => `<button data-act="v4deckSub" data-s="${x.id}" aria-pressed="${x.id === sid}">${esc(x.name)}</button>`).join('')}</div>` : ''}
          <ul class="ckey7">${after ? '<li class="say7">These join Today once the February mocks are over.</li><li>Tap a topic to play it now.</li>' : `<li><i class="pk"></i>Face up, you know it</li><li><i class="pk down"></i>Face down, still to learn</li><li><i class="pk out"></i>Slid out, due today</li><li class="tip7">Tap a topic to play its cards</li>`}</ul>
          <p class="tl4"><a href="#/cards/all">Every deck and card grades</a><a href="#/cards/manage">Add or edit cards</a></p></div>
        <div class="spreads7" id="spreads" style="--n:${Math.max(7, cols.length)}">${tableHtml()}</div><div class="peek7" id="peek" aria-hidden="true"></div>`;
    },
    mount() {
      A.playCards.warm(); live = null; at = -1; const box = $('#spreads'); if (!box) return;
      V.listen(box, {
        pointermove: riffle, pointerleave: rest,
        click: (e) => { const f = e.target.closest('.fan7'); if (f) openDeck(f); },
        keydown: (e) => { const f = e.target.closest('.fan7'); if (f && /^(Enter| )$/.test(e.key)) { e.preventDefault(); openDeck(f); } }
      });
      requestAnimationFrame(() => spread(true));
    }
  };
  addEventListener('resize', () => { if (V.key() === 'cards') spread(); });

  /* ---------- the card in your hand ---------- */
  let flying = false;
  const now = () => { const s = A.ui.review || F.restore(); return s ? { s, c: s.cur && F.all().find((x) => x.id === s.cur) } : null; };
  const rates = () => {
    const { s, c } = now(), t = Date.now(); let hint = -1;
    if (s.flipped && c.type === 'scheme') { const k = s.got.filter(Boolean).length; hint = k === c.points.length ? 2 : k ? 1 : 0; }
    $('#rate').innerHTML = s.flipped ? ['Again', 'Hard', 'Good', 'Easy'].map((n, i) => `<button data-act="grade" data-g="${i}"${i === hint && s.got.some(Boolean) ? ' class="hint"' : ''}>${n}<small>${F.label(c, i, t)}</small></button>`).join('') : '<button class="go" data-act="flip">Show answer</button>';
    const top = $('#show'), up = $('#flip').classList.contains('turned'); if (top) { top.textContent = up ? (['pads', 'over'].some((k) => (V.book('cards')[k][c.id] || []).length) ? 'See my writing' : 'See the question') : 'Show answer'; top.className = up ? 'ghost' : 'go'; }
    const b = s.flipped ? $('#rate button:nth-child(3)') : [top, $('#rate button')].find((x) => x && x.offsetParent); if (b) b.focus({ preventScroll: true });
  };
  const onStudy = () => V.key() === 'study' && $('#flip');
  const turn = () => { const { s } = now(); if (flying) return; const up = $('#flip').classList.toggle('turned'); if (up && !s.flipped) { s.flipped = true; F.keep(); } if (s.flipped) rates(); };
  const oldFlip = A.acts.flip, oldTick = A.acts.tick, grade = F.answer;
  const answer = (g) => { const s = A.ui.review; if (s && s.cur && s.flipped && !s.done) { const b = V.book('cards'); delete b.pads[s.cur]; delete b.over[s.cur]; delete b.tall[s.cur]; } grade(g); }; // done with the card, so its writing goes
  A.acts.flip = (el) => { if (onStudy()) turn(); else oldFlip(el); };
  A.acts.tick = (el) => {
    if (!onStudy()) { oldTick(el); return; }
    const { s } = now(), i = +el.dataset.i; s.got[i] = !s.got[i]; F.keep(); el.setAttribute('aria-pressed', !!s.got[i]); rates();
  };
  // the card leaves to the side you sent it, then the next one comes
  F.answer = (g) => {
    const f = onStudy(), r = now();
    if (!f || V.calm || !r || !r.s.flipped || r.s.done) { answer(g); return; }
    if (flying) return; flying = true;
    const a = f.animate([{ transform: getComputedStyle(f).transform }, { transform: `translateX(${(g < 2 ? -1 : 1) * Math.min(innerWidth * 0.31, 560)}px) rotateY(180deg) scale(.36)`, opacity: 0.2 }], { duration: 280, easing: 'ease-in', fill: 'forwards' });
    a.onfinish = a.oncancel = () => { if (!flying) return; flying = false; answer(g); };
  };
  // tap to turn it over, or drag it right for Good and left for Again. With a pencil in use, or on a tablet's question side,
  // the pencil and the hand never turn or drag the card: only the buttons do
  const grab = (f) => {
    let from = null, dx = 0;
    f.onpointerdown = (e) => { if (e.target.closest('button, a') || (e.pointerType !== 'mouse' && (e.pointerType === 'pen' || V.hasPen() || (innerWidth > 760 && !f.classList.contains('turned'))))) return; from = e.clientX; dx = 0; };
    f.onpointermove = (e) => { if (from === null) return; dx = e.clientX - from; if (f.classList.contains('turned') && Math.abs(dx) > 6) { if (!f.classList.contains('drag')) { f.classList.add('drag'); try { f.setPointerCapture(e.pointerId); } catch (_) { /* already lifted */ } } f.style.transform = `translateX(${dx}px) rotate(${dx / 50}deg) rotateY(180deg)`; } };
    f.onpointerup = () => { if (from === null) return; from = null; f.classList.remove('drag'); f.style.transform = ''; if (Math.abs(dx) < 8) { if (!String(getSelection())) turn(); } else if (f.classList.contains('turned') && Math.abs(dx) > 110) F.answer(dx > 0 ? 2 : 0); };
    f.onpointercancel = () => { from = null; f.classList.remove('drag'); f.style.transform = ''; };
  };

  const fin = (title, note, acts) => `<div class="study"><div class="fin"><h1>${title}</h1>${note ? `<p class="soft">${note}</p>` : ''}<p class="acts">${acts}</p></div></div>`;
  A.routes['cards/study'] = {
    render() {
      A.playCards.settle(); const r = now(), back = '<a class="ghost" href="#/cards">Back to the decks</a>';
      if (!r) return fin('Nothing <i>to study</i>', '', '<a class="go" href="#/cards">Back to the decks</a>');
      let { s, c } = r;
      if (!s.done && !c) { F.advance(); s = A.ui.review; c = s.cur && F.all().find((x) => x.id === s.cur); }
      if (s.done || !c) {
        const all = s.again + s.hard + s.good + s.easy, ok = all - s.again, wait = F.all().filter((x) => F.inDeck(x, s.deck) && /learn/.test(x.queue)).sort((a, b) => a.due - b.due)[0], mins = wait && !s.sprint && !s.cram ? Math.max(1, Math.round((wait.due - Date.now()) / 60000)) : 0;
        const nx = V.legs().find((x) => x.score == null && x.k !== 'c');
        const clock = s.sprint ? `${A.time(s.end - s.start + s.again * 5000 + s.hard * 2000)} with penalties. ` : '';
        // what the session did to each subject's rating
        const moved = s.r0 ? A.state.subjects.map((x) => { const a = s.r0[x.id], b = A.subjectRating(x), d = Math.round(b) - Math.round(a || 0); return b == null || (a != null && !d) ? '' : `${esc(x.name)} rating ${A.fmt(b)}${a == null ? ', your first' : d > 0 ? ', up ' + d : ', down ' + -d}.`; }).filter(Boolean).join(' ') : '';
        A.playCards.hide();
        return fin(`${ok} of ${all} <i>remembered</i>`, clock + (mins && mins < 720 ? `One you were learning comes back in ${V.plural(mins, 'minute')}. ` : '') + moved, `${nx ? `<button class="go" data-act="v4leg" data-k="${nx.k}">Next: ${esc(nx.long)}</button>` : ''}${back}${s.undo.length ? '<button class="ghost" data-act="fcUndo">Undo last answer</button>' : ''}`);
      }
      if (A.playCards.is(c)) return '<div class="study"><div></div><div class="fin" id="playhost"></div><div></div></div>'; // the card is laid over this (play-cards.js)
      A.playCards.hide();
      const f = F.faces(c), cn = s.sprint || s.cram ? null : F.counts(s.deck), left = cn ? cn.new + cn.learn + cn.review : s.list.length, deck = V.bare(c.deck.split('::').slice(1).pop() || c.deck);
      return `<div class="study"><div class="sttop"><button class="ghost" data-act="fcClose">Close</button><div><b style="width:${s.n + left ? 100 * s.n / (s.n + left) : 0}%"></b></div>${s.sprint ? '<span id="rv-time">0:00</span>' : ''}<span>${left} left</span><button class="ghost" data-act="fcUndo"${s.undo.length ? '' : ' disabled'}>Undo</button><button class="ghost" data-act="v4copy">Copy card</button><button class="go" id="show" data-act="flip">Show answer</button></div>
        <div class="table"><div class="heap l" aria-hidden="true">${'<i class="pk down"></i>'.repeat(Math.min(5, Math.max(0, left - 1)))}</div><div class="heap r" aria-hidden="true">${`<i class="pk">${corners(c)}</i>`.repeat(Math.min(5, s.n - s.again))}</div>
          <div class="flip${s.flipped ? ' turned' : ''}" id="flip"><div>${corners(c)}<p class="dn">${esc(deck)}</p><div class="fc-face ask">${f.front}</div><div class="pad jot"><p>Write your answer here with your pencil</p></div></div>
          <div class="bk">${corners(c)}<p class="dn">${c.type === 'scheme' ? V.plural(c.points.length, 'mark') + ', tap the ones you had' : esc(deck)}</p><div class="ans">${c.type === 'scheme' ? `<ul>${c.points.map((p, i) => `<li><button data-act="tick" data-i="${i}" aria-pressed="${!!s.got[i]}">${esc(p)}</button></li>`).join('')}</ul>` : ''}${f.back ? `<div class="fc-face">${f.back}</div>` : ''}</div></div></div></div>
        <div class="rate" id="rate"></div></div>`;
    },
    mount() {
      if ($('#playhost')) { const { s, c } = now(); A.playCards.show(s, c); return; }
      const f = $('#flip'); flying = false; if (!f) { const b = $('.fin .go'); if (b) b.focus(); return; }
      const { s, c } = now();
      rates(); grab(f); V.pad($('.jot'), V.book('cards'), c.id, { jot: true }); V.over($('#flip .ask'), V.book('cards'), c.id, { jot: true });
      if (!V.calm && !s.flipped) f.animate([{ transform: 'translateY(14px)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 300, easing: 'cubic-bezier(.2,.8,.2,1)' });
      if (s.sprint) { const el = $('#rv-time'), t = () => { el.textContent = A.clock(Date.now() - s.start); }; t(); A.ui.intervals.push(setInterval(t, 500)); }
    }
  };
})();
