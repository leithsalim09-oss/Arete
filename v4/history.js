/* A topic's history: everything you have done on it, newest first. Qualifying, race sims, mocks and logged sessions come from the saved
   state; marks you gave a page in Space come from Space itself (V.spaceMarks, v4/space.js), so changing one there changes it here. */
(function () {
  const A = window.A, V = A.v4, esc = A.esc, L = A.TOPIC_LADDER;
  const day = (ts) => { const k = A.dayKey(ts), n = -V.daysTo(k); return n === 0 ? 'Today' : n === 1 ? 'Yesterday' : V.date(k, { weekday: 'short', day: 'numeric', month: 'short', ...(k.slice(0, 4) === V.today().slice(0, 4) ? {} : { year: 'numeric' }) }); };
  const time = (ts) => new Date(ts).toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' });

  // one row for each go: { at, kind, name, got, of, unit, move, link }
  V.topicHistory = (id) => {
    const out = [], S = A.state, used = new Set(), { marks, laps } = V.spaceMarks(id), near = (l, ts) => l.find((x) => Math.abs(x.at - ts) < 300000);
    (S.papers || []).forEach((z) => {
      const q = (z.qres || []).filter((x) => (x.topicId || z.topicId) === id), ids = z.matchIds || [z.matchId]; ids.forEach((x) => used.add(x)); if (!q.length) return;
      const m = (S.matches || []).find((x) => ids.includes(x.id) && x.topicId === id), many = new Set(z.qres.map((x) => x.topicId || z.topicId)).size > 1;
      out.push({ at: z.ts, kind: /^(mock|unseen)/.test(z.shape || '') ? 'Mock' : z.sprintId ? 'Sprint' : z.drill ? 'Drills' : 'Race sim', name: many ? V.paperName(z) + `, ${V.plural(q.length, 'question')} on this` : z.sub || '', got: q.reduce((a, x) => a + x.got, 0), of: q.reduce((a, x) => a + x.marks, 0), unit: 'marks', move: m && m.delta, link: '#/papers/result?id=' + encodeURIComponent(z.id) });
    });
    (S.qualis || []).forEach((z) => { if (z.topicId !== id || z.mode === 'cards') return; used.add(z.matchId); const m = (S.matches || []).find((x) => x.id === z.matchId), ex = z.marks > 0; out.push({ at: z.ts, kind: 'Qualifying lap', name: z.sub || '', got: ex ? z.got == null ? z.scored : z.got : z.n ? z.n - z.wrong : null, of: ex ? z.marks : z.n || null, unit: ex ? 'marks' : 'questions', move: m && m.delta, link: '#/quali/result?id=' + encodeURIComponent(z.id) }); });
    (S.matches || []).forEach((m) => {
      if (m.topicId !== id || used.has(m.id)) return;
      if (m.source !== 'ranked') { out.push({ at: m.ts, kind: 'Session', name: '', got: m.correct, of: m.n, unit: 'questions', move: m.delta, link: '#/result/' + encodeURIComponent(m.id) }); return; }
      const w = (S.ranked || []).find((x) => x.topicId === id && Math.abs(x.ts - m.ts) < 5000), z = near(laps, m.ts), pc = m.sessionScore == null ? m.correct / m.n : m.sessionScore;
      out.push({ at: m.ts, kind: 'Qualifying', name: [w && (w.pole ? 'Pole' : w.finalPos ? 'P' + w.finalPos : w.out ? 'Out in Q' + w.out : ''), w && w.sub].filter(Boolean).join(', '), got: z ? z.got : null, of: z ? z.of : null, pc: Math.round(pc * 100), unit: 'marks', move: m.delta, link: z ? '#/space?paper=' + encodeURIComponent(z.id) : '' });
    });
    marks.forEach((p) => out.push({ at: p.at, kind: 'Space', name: p.name, got: p.got, of: p.of, unit: 'marks', link: '#/space?page=' + encodeURIComponent(p.id) }));
    return out.map((x) => ({ ...x, pc: x.pc == null ? (x.of ? Math.round(100 * x.got / x.of) : null) : x.pc })).sort((a, b) => b.at - a.at);
  };

  const row = (x) => {
    const inner = `<span class="hw"><b>${esc(x.kind)}</b>${x.name ? `<small>${A.questionMath ? A.questionMath(x.name) : esc(x.name)}</small>` : ''}</span><span class="hday">${day(x.at)}<small>${time(x.at)}</small></span><span class="hs">${x.of ? `${x.got}<i>/${x.of}</i>` : x.pc == null ? '–' : x.pc + '%'}<small>${x.of ? `${x.pc}%${x.unit === 'questions' ? ' of questions' : ''}` : ''}</small></span><span class="hm">${x.move == null ? '' : `${x.move >= 0 ? '+' : '−'}${Math.abs(Math.round(x.move))}<small>rating</small>`}</span>`;
    return `<li>${x.link ? `<a href="${esc(x.link)}">${inner}</a>` : `<div>${inner}</div>`}</li>`;
  };
  const moves = (id) => { // the grade each time it changed
    const l = ((A.state.ratings[id] || {}).gHist || []).map(([ts, g]) => [ts, A.shownGrade(g)]).filter((x, i, all) => !i || x[1] !== all[i - 1][1]).slice(-8).reverse();
    return l.length ? `<h2>Grades</h2><ol class="hg">${l.map(([ts, g], i) => { const was = l[i + 1]; return `<li>${V.rk(g)}<span>${was ? (L.indexOf(g) > L.indexOf(was[1]) ? 'Up from ' : 'Down from ') + (was[1] || 'under B') : g ? 'First grade' : 'Working towards B'}</span><small>${day(ts)}</small></li>`; }).join('')}</ol>` : '';
  };
  V.pages.history = 'topics';
  A.routes.history = {
    render(q) {
      const at = q.t && A.topic(q.t); if (!at) return '<div class="bg"></div><div class="thist"><aside><h1>Topic not found</h1></aside></div>';
      const id = q.t, l = V.topicHistory(id), g = A.topicGrade(id), m = l.filter((x) => x.of && x.unit === 'marks'), got = m.reduce((a, x) => a + x.got, 0), of = m.reduce((a, x) => a + x.of, 0);
      return `<div class="bg" data-g="${g ? g.g : ''}"></div><div class="thist"><aside><p class="crumb">${esc(at.subject.name)}<span>${esc(at.topic.group || '')}</span></p><h1>${esc(V.bare(at.topic.name))}</h1>
        <dl><div><dt>Grade now</dt><dd>${V.rk(g ? g.g : '')}</dd></div><div><dt>Times practised</dt><dd>${l.length}</dd></div><div><dt>Marks</dt><dd>${of ? `${got}<i>/${of}</i>` : '–'}</dd></div></dl>${moves(id)}</aside>
        <section class="hlist"><h2>History</h2>${l.length ? `<ol>${l.map(row).join('')}</ol>` : '<p class="soft">Nothing yet. Qualifying, papers and the marks you give a page in Space all show here.</p>'}</section></div>`;
    },
    mount(q) { const b = V.$('.mast .back'); if (b) { b.href = '#/wheel' + (q.t ? '?t=' + encodeURIComponent(q.t) : ''); b.lastChild.textContent = q.t ? 'Topic' : 'Topics'; } }
  };
})();
