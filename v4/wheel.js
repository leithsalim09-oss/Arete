/* Topics as a wheel: a spoke per topic, as long as your grade and as wide as the marks it carries in the exam. */
(function () {
  const A = window.A, V = A.v4, esc = A.esc, L = A.TOPIC_LADDER;
  const HUE = V.HUE = { '': '#3a3d42', E: '#6c7178', D: '#8d7657', C: '#c6a14d', B: '#c2434f', A: '#3d93dc', 'A*': '#8a63e6', S: '#f3f5fb' };

  /* ---------- the exam a subject is working towards: the big mock if there is one, else the next test ---------- */
  V.examsOf = (sid) => A.focusExams().filter((e) => e.subjectId === sid);
  V.examFor = (sid) => { const l = V.examsOf(sid); return l.find((e) => (e.marks || 0) >= 80) || l[0] || null; };
  // "about 2 marks a paper" or "1.5 to 2 marks a paper" as a number
  const worth = (txt) => { const m = /^(under |about )?([\d.]+)(?: to ([\d.]+))? marks?/.exec(txt || ''); return !m ? 0 : m[1] === 'under ' ? 0.7 : m[3] ? (+m[2] + +m[3]) / 2 : +m[2]; };
  V.worth = worth;
  const topicsOf = (sid) => {
    const s = A.subject(sid), e = V.examFor(sid), stats = (e && e.stats) || null, order = (e && (e.order || e.topicIds)) || [];
    return s.topics.map((t) => {
      const g = A.topicGrade(t.id), i = order.indexOf(t.id);
      return { id: t.id, n: V.bare(t.name), group: t.group || '', g, at: g ? L.indexOf(g.g) + g.prog : 0, say: stats ? stats[t.id] || '' : '', w: stats ? worth(stats[t.id]) || 0.7 : i >= 0 ? 4 - i * 0.12 : 1.7 };
    }).sort((a, b) => b.w - a.w);
  };
  V.full = (sid) => { const l = topicsOf(sid), W = l.reduce((a, t) => a + t.w, 0); return W ? Math.round(l.reduce((a, t) => a + t.w * Math.min(1, t.at / 5), 0) / W * 100) : 0; };
  // grade first, then marks: what moving this topic up would be worth
  const gaps = (l) => l.slice().sort((a, b) => b.w * Math.max(0, 5 - b.at) - a.w * Math.max(0, 5 - a.at));

  const R0 = 118, R1 = 322, rad = (t) => (t.g ? R0 + (R1 - R0) * Math.min(1, t.at / 6.4 + 0.03) : R0 + 5);
  const arc = (a, b, r, q) => { const P = (g, k) => `${(Math.sin(g) * k).toFixed(1)} ${(-Math.cos(g) * k).toFixed(1)}`, big = b - a > Math.PI ? 1 : 0; return `M${P(a, q)}L${P(a, r)}A${r} ${r} 0 ${big} 1 ${P(b, r)}L${P(b, q)}A${q} ${q} 0 ${big} 0 ${P(a, q)}Z`; };
  V.wheelSvg = (sid, mini) => {
    const l = topicsOf(sid), W = (t) => 1 + t.w * 0.55, sum = l.reduce((a, t) => a + W(t), 0), box = mini ? 336 : 560, size = Math.min(16.5, 1350 / l.length); let at = 0;
    return `<svg viewBox="${-box} ${-box} ${box * 2} ${box * 2}" ${mini ? 'aria-hidden="true"' : `role="group" aria-label="${esc(A.subject(sid).name)} topics"`}>${l.map((t, i) => {
      const x = at, y = at += W(t) / sum * Math.PI * 2, a = x + 0.0035, b = y - 0.0035, m = (x + y) / 2, deg = m * 180 / Math.PI - 90, flip = m > Math.PI, g = t.g ? t.g.g : '', name = t.n.length > 29 ? t.n.slice(0, 28).replace(/[ ,]+\S*$/, '') + '…' : t.n;
      return `<g class="sp" ${mini ? '' : `data-id="${esc(t.id)}" role="button" tabindex="0" aria-label="${esc(t.n)}, ${g ? 'grade ' + g : 'no grade yet'}"`} style="--i:${i}"><path class="gh" d="${arc(a, b, R1, R0)}"/><path class="fl" fill="${HUE[g]}" d="${arc(a, b, rad(t), R0)}"/>${mini ? '' : `<path class="hit" d="${arc(a, b, box - 4, R0)}"/><text transform="rotate(${(flip ? deg + 180 : deg).toFixed(2)})" x="${flip ? -R1 - 12 : R1 + 12}" text-anchor="${flip ? 'end' : 'start'}" dy=".34em" font-size="${size.toFixed(1)}">${esc(name)}</text>`}</g>`;
    }).join('')}${mini ? '' : `${[1, 2, 3, 4, 5, 6].map((g) => `<circle class="rg" r="${(R0 + (R1 - R0) * (g / 6.4 + 0.03)).toFixed(1)}"/>`).join('')}<text class="big" text-anchor="middle" y="14">${V.full(sid)}%</text><text class="sm" text-anchor="middle" y="50">full</text>`}</svg>`;
  };

  /* ---------- how hard, and how long: shared with Mocks ---------- */
  const GR = ['C', 'B', 'A', 'A*', 'S'];
  // Economics: a kind of question, like the AQA papers (Leith, 23 Dec 2026). Others: a paper of that many marks
  V.marksFor = (sid) => (sid === 'econ' ? ['mcq', 9, 15, 25] : [10, 20, 40]);
  V.MCQ_SET = 10;
  V.mkLabel = (m) => (m === 'mcq' ? 'MCQ' : String(m));
  V.mkUnit = (sid) => (sid === 'econ' ? 'MCQ or marks' : 'marks');
  // a kind with nothing in the bank for this topic is shown but cannot be pressed
  V.mkHas = (sid, id, m) => sid !== 'econ' || A.paperPool({ subjectId: sid, topicIds: [id], kind: m }).length > 0;
  const mval = (v) => (v === 'mcq' ? v : +v);
  V.rank = () => { let g = 'A'; try { g = localStorage.getItem('arete.testRank') || 'A'; if (!GR.includes(g)) { g = 'A'; localStorage.setItem('arete.testRank', g); } } catch (e) { /* blocked */ } return g; };
  V.gseg = () => { const g = V.rank(); return `<div class="gseg" role="group" aria-label="Difficulty">${GR.map((x) => `<button data-act="v4rank" data-g4="${x}" aria-pressed="${x === g}">${x}</button>`).join('')}</div>`; };
  A.acts.v4rank = (el) => { try { localStorage.setItem('arete.testRank', el.dataset.g4); } catch (e) { /* blocked */ } V.$$('[data-g4]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.g4 === el.dataset.g4)); };
  A.acts.v4drill = (el) => V.drill(A.topic(el.dataset.t).subject.id, el.dataset.t, mval(el.dataset.m), V.rank());

  // harder than A*, on a page of its own that saves nothing (docs/maths-stretch.md)
  const stretchLink = (id) => {
    const at = A.topic(id), code = at && at.subject.id === 'maths' ? (/^[\d.]+(?= )/.exec(at.topic.name) || [''])[0] : '', n = (window.ARETE_STRETCH_TOPICS || {})[code];
    return n ? `<a href="stretch.html?from=${encodeURIComponent(id)}&name=${encodeURIComponent(V.bare(at.topic.name))}#${code}">Stretch</a>` : '';
  };

  /* ---------- the page ---------- */
  let sid = 'maths', chosen = '';
  const card = () => {
    const l = topicsOf(sid), t = l.find((x) => x.id === chosen), g = t.g, qs = A.paperPool({ subjectId: sid, topicIds: [t.id] }), has = qs.reduce((a, q) => a + A.qMarks(q), 0), st = A.tstate(t.id), cards = A.fc.topicCards(t.id).length;
    const say = [t.say ? 'Worth ' + t.say.replace(/^under 1 mark/, 'under a mark').replace(/, \d+ of \d+ papers$/, '') + '.' : '', g ? (g.next ? `${V.plural(Math.max(1, Math.round(A.GRADE_FLOOR[g.next] - g.r)), 'point')} to ${g.next}.` : 'Top grade.') : 'No grade yet.', g && g.src === 'cards' ? 'From your cards so far, no questions yet.' : '', st.last ? 'Practised ' + A.ago(st.last) + '.' : ''].filter(Boolean).join(' ');
    return `<div class="tnow">${V.rk(g ? g.g : '')}<h2>${esc(t.n)}</h2><p>${esc(say)}</p>${has ? `${V.gseg()}<div class="mks">${V.marksFor(sid).map((m) => `<button data-act="v4drill" data-t="${esc(t.id)}" data-m="${m}"${V.mkHas(sid, t.id, m) ? '' : ' disabled'}>${V.mkLabel(m)}<small>${m === 'mcq' ? V.MCQ_SET + ' questions' : 'marks'}</small></button>`).join('')}</div>` : '<p>No paper questions on this yet.</p>'}
      <p class="tl4">${A.state.questions.some((q) => q.topicId === t.id) ? `<button data-act="qtStart" data-t="${esc(t.id)}" data-z="standard">Qualify</button>` : ''}${cards ? `<a href="#/cards/topic?id=${encodeURIComponent(t.id)}">${V.plural(cards, 'card')}</a>` : ''}<a href="#/book?topic=${encodeURIComponent(t.id)}">Topic page</a>${stretchLink(t.id)}</p></div>
      <div class="tbest"><h3>Biggest gaps</h3>${gaps(l).slice(0, 4).map((b) => `<button data-act="v4spoke" data-id="${esc(b.id)}">${V.rk(b.g ? b.g.g : '')}${esc(b.n)}</button>`).join('')}</div>`;
  };
  const choose = (id, focus) => {
    chosen = id; const svg = V.$('#wheel svg'); if (!svg) return;
    V.$$('.sp', svg).forEach((g) => g.classList.toggle('on', g.dataset.id === id));
    const on = V.$('.on', svg); if (on) { svg.insertBefore(on, V.$('.rg', svg)); if (focus) on.focus(); } // drawn last, so its outline is not covered
    V.$('#tsel').innerHTML = card();
  };
  A.acts.v4spoke = (el) => choose(el.dataset.id);
  A.acts.v4subj = (el) => { sid = el.dataset.s; chosen = ''; if (/\?/.test(location.hash)) location.hash = '#/wheel'; else A.render(); };
  A.routes.wheel = {
    render(q) {
      const at = q.t && A.topic(q.t); if (at) { sid = at.subject.id; chosen = q.t; } else if (q.s && A.subject(q.s)) sid = q.s;
      if (!A.subject(sid)) sid = A.state.subjects[0].id;
      const l = topicsOf(sid); if (!l.some((t) => t.id === chosen)) chosen = gaps(l)[0].id;
      return `<div class="wside"><div class="seg" role="group" aria-label="Subject">${V.subjects().map((s) => `<button data-act="v4subj" data-s="${s.id}" aria-pressed="${s.id === sid}">${esc(s.name)}</button>`).join('')}</div><h1>Fill the <i>wheel.</i></h1><p class="soft">Every spoke is a topic. The longer it is, the better you know it. Wide ones are worth more marks.</p><ol class="gkey" aria-label="Grades from the middle to the rim">${L.map((g) => `<li><i style="background:${HUE[g]}"></i>${g}</li>`).join('')}</ol></div>
        <div class="wheel bg" id="wheel">${V.wheelSvg(sid)}</div><aside class="tcard" id="tsel" aria-live="polite"></aside>`;
    },
    mount() {
      choose(chosen);
      V.listen(V.$('#wheel'), {
        click: (e) => { const g = e.target.closest('.sp'); if (g) choose(g.dataset.id); },
        keydown: (e) => { const g = e.target.closest('.sp'); if (g && /^(Enter| )$/.test(e.key)) { e.preventDefault(); choose(g.dataset.id, true); } }
      });
    }
  };
})();
