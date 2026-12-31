/* Every deck in spec order with its grade, and one topic's cards. Pressing a deck plays it (V.playTopic, v4/cards.js).
   The decks, grades and redo are the app's own (cards-decks.js). */
(function () {
  const A = window.A, V = A.v4, F = A.fc, esc = A.esc, enc = encodeURIComponent;
  const plain = (c) => { const d = document.createElement('div'); d.innerHTML = F.faces(c).front; return d.textContent.replace(/\$+/g, '').replace(/\s+/g, ' ').trim(); };
  const dueOf = (deck) => { const n = F.counts(deck); return n.new + n.learn + n.review; };
  const redo = (attrs, l) => { const n = F.wrongIds(l).length; return n ? `<button class="ghost" data-act="fcRedo" ${attrs} data-mode="wrong">Redo the ones you missed (${n})</button>` : ''; };
  const when = (c) => { if (c.queue === 'suspended') return 'Suspended'; if (c.queue === 'new') return 'New'; if (/learn/.test(c.queue)) return 'Learning'; const d = Math.round((F.dayStart(c.due) - F.dayStart()) / A.DAY); return d <= 0 ? 'Due today' : d === 1 ? 'Back tomorrow' : `Back in ${d} days`; };
  let sid = '';
  // the cards to play today in a topic, in order: the same ones its Play button deals
  const todayIn = (s, id) => {
    const set = V.topicSet(id); if (set.length) return set;
    const now = Date.now(), held = A.playCards.holder(now), bur = F.buried(now), l = F.topicCards(id).filter((c) => c.queue !== 'suspended' && !held(c) && !bur.has(c.id)), n = F.counts(F.deckFor(s.id, id), now), by = (a, b) => a.due - b.due;
    return l.filter((c) => /learn/.test(c.queue) && c.due < F.dayAdd(now, 1)).sort(by).concat(l.filter((c) => c.queue === 'review' && c.due <= now).sort(by).slice(0, n.review), F.newOrder(l.filter((c) => c.queue === 'new'), now).slice(0, n.new)).map((c) => c.id);
  };

  A.acts.v4decks = (el) => { sid = el.dataset.s; A.render(); };
  A.routes['cards/all'] = {
    render() {
      const all = F.all(), S = F.subjects().filter((s) => all.some((c) => c.subjectId === s.id)); if (!S.some((s) => s.id === sid)) sid = (S[0] || {}).id;
      if (!S.length) return '<div class="felt"></div><div class="thist"><aside><h1>No cards <i>yet</i></h1><p class="acts"><a class="go" href="#/cards/manage">Add a card</a></p></aside></div>';
      const s = A.subject(sid), mine = all.filter((c) => c.subjectId === sid), line = F.sLine(s, mine), due = dueOf(s.name), old = all.filter(F.isOld).length;
      const decks = s.topics.map((t) => ({ t, l: mine.filter((c) => c.topicId === t.id) })).map((x) => ({ ...x, g: F.deckGrade(x.l) })).filter((x) => x.g), top = decks.filter((x) => x.g.g === 'S').length;
      return `<div class="felt"></div><div class="thist"><aside><h1>Every <i>deck</i></h1>
          ${S.length > 1 ? `<div class="seg" role="group" aria-label="Subject">${S.map((x) => `<button data-act="v4decks" data-s="${x.id}" aria-pressed="${x.id === sid}">${esc(x.name)}</button>`).join('')}</div>` : ''}
          <dl><div><dt>Decks at S</dt><dd>${top}<i>/${decks.length}</i></dd></div><div><dt>Cards</dt><dd>${mine.length}</dd></div></dl>
          ${line ? `<p class="soft">To have every deck at S by ${line.by}, learn every card by ${line.learn}${line.unseen ? (line.pace ? `. That is ${line.pace} new a day` : ', which has passed') : ''}.</p>` : ''}
          <p class="acts">${due ? `<button class="go" data-act="fcStudy" data-deck="${esc(s.name)}">Study ${esc(s.name)} (${due})</button>` : ''}${redo(`data-subject="${sid}"`, mine)}${old ? `<button class="ghost" data-act="fcDelOld">Delete ${V.plural(old, 'replaced card')}</button>` : ''}</p>
          <p class="tl4"><a href="#/cards/manage">Add or edit cards</a></p></aside>
        <section class="hlist decks8"><h2>${esc(s.name)}</h2><ol>${decks.map(({ t, g }) => { const n = dueOf(F.deckFor(sid, t.id)); return `<li><div><button class="dk8" data-act="v4play" data-topic="${esc(t.id)}">${V.rk(g.g)}<span class="hw"><b>${esc(V.bare(t.name))}</b><small>${esc(g.next)}</small></span><span class="dn8">${n ? `${n} today` : V.plural(g.total, 'card')}</span></button><a class="sc8" href="#/cards/topic?id=${enc(t.id)}" aria-label="See the cards in ${esc(V.bare(t.name))}">See cards</a></div></li>`; }).join('')}</ol></section></div>`;
    }
  };

  A.routes['cards/topic'] = {
    render(q) {
      const at = A.topic(q.id); if (!at) return '<div class="felt"></div><div class="thist"><aside><h1>Topic not found</h1><p class="acts"><a class="go" href="#/cards">Back to the decks</a></p></aside></div>';
      const s = at.subject, id = at.topic.id, l = F.topicCards(id), g = F.deckGrade(l), on = A.playCards.topicOn(s.id, id), partly = A.parts.partly(id), late = A.playCards.waiting(), set = V.topicSet(id).length, due = set || dueOf(F.deckFor(s.id, id));
      const ready = l.filter((c) => c.queue !== 'suspended' && !A.parts.short(c).length), aside = (A.state.cardsOld || []).filter((c) => c.topicId === id).length; sid = s.id;
      const state = (c) => { const w = A.parts.short(c); return w.length ? 'Waits for ' + w.map((x) => V.bare(x.name)).join(' and ') : (late(c) ? 'After the mock. ' : '') + when(c); };
      const G = A.cardGrade.of(l), live = l.filter((c) => c.queue !== 'suspended'), star = live.filter((c) => G[c.id].g === 'A*').length, short = live.length - star;
      const todo = todayIn(s, id), at0 = new Map(todo.map((x, i) => [x, i])), now = l.filter((c) => at0.has(c.id)).sort((a, b) => at0.get(a.id) - at0.get(b.id)), later = l.filter((c) => !at0.has(c.id)).sort((a, b) => a.pos - b.pos);
      const row = (c) => { const x = G[c.id], inner = `${V.rk(x.g)}<span class="hw"><b>${esc(c.type === 'play' ? c.front : plain(c))}</b><small>${esc((x.met && !x.g ? 'Not yet. ' : '') + state(c))}</small></span><span class="dn8">${c.type === 'play' ? 'Play' : 'Edit'}</span>`; return `<li>${c.type === 'play' ? `<button class="dk8" data-act="fcPlayOne" data-id="${esc(c.id)}" data-name="${esc(c.front)}">${inner}</button>` : `<a class="dk8" href="#/cards/edit?id=${enc(c.id)}">${inner}</a>`}</li>`; };
      return `<div class="felt"></div><div class="thist"><aside><p class="crumb">${esc(s.name)}<span>${esc(at.topic.group || '')}</span></p><h1>${esc(V.bare(at.topic.name))}</h1>
          ${g ? `<dl><div><dt>Deck grade</dt><dd>${V.rk(g.g)}</dd></div><div><dt>Cards at A*</dt><dd>${star}<i>/${live.length}</i></dd></div>${g.rec === null ? '' : `<div><dt>Recall</dt><dd>${g.rec}%</dd></div>`}</dl><p class="soft">${short ? `${V.plural(short, 'card')} still to get to A*. When they all are, you know the content.` : 'Every card is at A*. You know the content, so go and use it in questions.'}</p>` : ''}
          <p class="acts">${due ? `<button class="go" data-act="v4play" data-topic="${esc(id)}">${set ? `Play ${V.plural(set, 'card')}` : `Play today’s ${due}`}</button>` : ''}${ready.length ? `<button class="${due ? 'ghost' : 'go'}" data-act="fcRedo" data-topic="${esc(id)}" data-mode="all">Play all ${ready.length}</button>` : ''}${redo(`data-topic="${esc(id)}"`, ready)}${l.length ? `<button class="ghost" data-act="fcLearnt" data-topic="${esc(id)}" aria-pressed="${on}">${on ? 'Take it out of Today' : partly ? 'I’ve done the rest' : 'I’ve revised this'}</button>` : ''}</p>
          <p class="tl4"><a href="#/cards/manage">Add or edit cards</a>${aside ? `<a href="#/cards/old?t=${enc(id)}">${V.plural(aside, 'old card')} set aside</a>` : ''}</p></aside>
        <section class="hlist decks8 cards8">${now.length ? `<h2>Do these today <i>${now.length}</i></h2><ol class="now8">${now.map(row).join('')}</ol>` : ''}${later.length ? `<h2>${now.length ? 'The rest' : 'All cards'} <i>${later.length}</i></h2><ol>${later.map(row).join('')}</ol>` : ''}${l.length ? '<p class="soft key8"><b>B</b> full marks. <b>A</b> full marks on the card’s hardest question. <b>A*</b> full marks on it again after a week without seeing the card. A miss starts it again.</p>' : '<h2>0 cards</h2><p class="soft">No cards here yet.</p>'}</section></div>`;
    }
  };
})();
