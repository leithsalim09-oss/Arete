/* Lessons your teacher taught: how they arrive and where they are kept. The pages are v4/lessons.js and v4/board.js.
   ChatGPT (or Claude) sends a lesson as a Brain note called "Lesson for Areté: <title>" whose body is JSON. The inbox
   hands it here, so it becomes a lesson and not a note. Format and rules: docs/lessons.md.
   A.state.taught = [{ id, title, subject, topics, date, slides, board, parts, added, me }]
   me = { marks: { '2.0': 'got' | 'slip' | 'lost' }, seen: { 1: 1 }, open: { '2.0': 1 }, part, done } is what you did in it. */
(function () {
  const A = window.A, T = (A.taught = {});
  const HEAD = /^\s*Lesson for Aret[ée]\s*:\s*/i;
  T.NOTE = 'How to send a lesson to Areté';
  T.isLesson = (title) => HEAD.test(String(title || ''));
  T.all = (st) => (st || A.state).taught || [];
  T.byId = (id) => T.all().find((l) => l.id === id);

  /* ---------- reading what was sent ---------- */
  // LaTeX inside JSON needs its backslashes doubled, and a chat often forgets. "\sigma" is not valid JSON, so it is
  // doubled before reading. "\frac" and "\times" are valid and turn into a form feed or a tab, so those are put back after.
  const read = (body) => {
    let t = String(body || '').replace(/&#x20;|&#160;|&nbsp;/gi, ' ');
    const m = t.match(/\{[\s\S]*\}/); if (!m) throw new Error(/\{/.test(t) ? 'the JSON was cut off' : 'there is no JSON in it');
    t = m[0];
    try { return JSON.parse(t); } catch (e) { /* mend it below */ }
    t = t.replace(/\\(\\|["/bfnrt]|u[0-9a-fA-F]{4}|)/g, (x, c) => (c ? x : '\\\\')).replace(/,\s*([\]}])/g, '$1');
    try { return JSON.parse(t); } catch (e) { throw new Error('the JSON is broken or was cut off'); }
  };
  T.read = read; // card-fixes.js reads what a chat sent the same way
  const mend = (v) => (typeof v === 'string' ? v.replace(/\f/g, '\\f').replace(/\x08/g, '\\b').replace(/\t(?=[a-z])/g, '\\t').replace(/\r(?=[a-z])/g, '\\r').replace(/\n(?=(?:eq|u|abla|ot)(?![a-z]))/g, '\\n')
    : Array.isArray(v) ? v.map(mend) : v && typeof v === 'object' ? Object.keys(v).reduce((o, k) => { o[k] = /^(code|diagram)$/.test(k) ? v[k] : mend(v[k]); return o; }, {}) : v);

  const str = (v, n) => String(v == null ? '' : v).trim().slice(0, n || 4000);
  const list = (v) => (v == null || v === '' ? [] : Array.isArray(v) ? v : [v]).map((x) => str(x)).filter(Boolean);
  const num = (v) => (Number(v) > 0 ? Number(v) : 0);
  const slim = (o) => { Object.keys(o).forEach((k) => { const v = o[k]; if (v === '' || v === 0 || v == null || (Array.isArray(v) && !v.length)) delete o[k]; }); return o; };
  const table = (v) => (Array.isArray(v) ? v.filter(Array.isArray).map((r) => r.map((c) => str(c, 400))) : []);
  const extras = (b) => ({ diagram: b.diagram && ['axes', 'logic', 'svg'].indexOf(b.diagram.type) >= 0 ? b.diagram : null, code: Array.isArray(b.code) ? b.code.map(String) : null, table: table(b.table) });
  const link = (v) => (/^https?:\/\//i.test(str(v)) ? str(v, 600) : '');

  // turns what was sent into a lesson, or throws saying what is wrong
  T.build = (it, st) => {
    it = mend(it); const S = (st || A.state).subjects, x = A.norm(it.subject);
    const sub = S.find((s) => A.norm(s.id) === x || A.norm(s.name) === x) || S.find((s) => x && (A.norm(s.name).indexOf(x) >= 0 || x.indexOf(A.norm(s.name)) >= 0));
    if (!str(it.title)) throw new Error('it has no "title"');
    if (!sub) throw new Error('the subject "' + str(it.subject, 40) + '" is not one of yours');
    if (!Array.isArray(it.parts) || !it.parts.length) throw new Error('it has no "parts"');
    const parts = it.parts.map((p, i) => {
      const at = 'part ' + (i + 1); if (!p || !str(p.name)) throw new Error(at + ' has no "name"');
      const teach = (Array.isArray(p.teach) ? p.teach : p.teach ? [p.teach] : []).map((b) => (typeof b === 'string' ? { text: [str(b)] } : slim(Object.assign({ heading: str(b.heading, 200), text: list(b.text), list: list(b.list), formula: str(b.formula), steps: list(b.steps), link: link(b.link), label: str(b.label, 200) }, extras(b))))).filter((b) => Object.keys(b).length);
      const ask = (Array.isArray(p.ask) ? p.ask : []).map((a, j) => {
        const where = at + ', question ' + (j + 1), q = list(a && a.q), subs = a && Array.isArray(a.parts) ? a.parts : [];
        if (!q.length && !subs.length) throw new Error(where + ' has no "q"');
        const o = slim(Object.assign({ slide: num(a.slide), q, eq: str(a.eq), marks: num(a.marks), topic: str(a.topic, 160), working: list(a.working), workingSlide: num(a.workingSlide), onlyAnswer: str(a.onlyAnswer, 300), correction: str(a.correction, 1200),
          parts: subs.map((z) => slim({ before: str(z.before), eq: str(z.eq), q: str(z.q), marks: num(z.marks), working: list(z.working) })) }, extras(a)));
        if (o.parts ? o.parts.some((z) => !z.q || !z.working) : !o.working) throw new Error(where + ' needs "working"' + (o.parts ? ' and "q" in every part' : ''));
        return o;
      });
      return slim({ name: str(p.name, 60), title: str(p.title, 160), slide: num(p.slide), teach, ask, after: str(p.after, 600) });
    });
    parts.forEach((p) => { p.teach = p.teach || []; p.ask = p.ask || []; });
    const d = /^\d{4}-\d{2}-\d{2}$/.test(str(it.date)) ? str(it.date) : A.dayKey();
    return slim({ id: '', title: str(it.title, 120), subject: sub.id, topics: list(it.topics), date: d, slides: num(it.slides), page: /page/i.test(str(it.unit)) ? 1 : 0, board: list(it.board).slice(0, 2), parts, added: Date.now() });
  };

  // Saves a lesson that arrived. The same title again replaces it, keeping your marks on questions that did not change.
  // "more": true adds its parts to the end, for a lesson too long to send in one go. Returns { lesson, fresh } or { error }
  const key = (a) => JSON.stringify([a.q, (a.parts || []).map((p) => p.q)]);
  T.take = (body, st) => {
    st = st || A.state;
    try {
      const raw = typeof body === 'string' ? read(body) : body, l = T.build(raw, st), all = (st.taught = st.taught || []);
      const old = all.find((x) => x.subject === l.subject && x.title.toLowerCase() === l.title.toLowerCase());
      if (raw.more && !old) return { error: 'it adds to "' + l.title + '", which is not here' };
      if (raw.more) { const have = new Set(old.parts.map((p) => JSON.stringify([p.name, p.slide, p.ask.map(key)]))); old.parts = old.parts.concat(l.parts.filter((p) => !have.has(JSON.stringify([p.name, p.slide, p.ask.map(key)])))); return { lesson: old, fresh: false }; }
      if (!old) { l.id = A.uid(); l.me = {}; all.push(l); return { lesson: l, fresh: true }; }
      const was = {}, me = old.me || {}, marks = {}, open = {};
      old.parts.forEach((p, i) => p.ask.forEach((a, j) => { was[key(a)] = i + '.' + j; }));
      l.parts.forEach((p, i) => p.ask.forEach((a, j) => { const k = was[key(a)]; if (k && me.marks && me.marks[k]) { marks[i + '.' + j] = me.marks[k]; open[i + '.' + j] = 1; } }));
      all[all.indexOf(old)] = Object.assign(l, { id: old.id, me: { marks, open } });
      return { lesson: l, fresh: false };
    } catch (e) { return { error: e.message }; }
  };
  // a device whose app was too old to know lessons put them in the Brain as notes: they are moved here. True when any were
  T.adopt = (st) => {
    if (!st || !(st.notes || []).some((n) => T.isLesson(n.title))) return false;
    const n = st.notes.length;
    st.notes = st.notes.filter((x) => !T.isLesson(x.title) || !!T.take(x.body, st).error);
    return st.notes.length !== n;
  };

  /* ---------- how far you are ---------- */
  const me = (T.me = (l) => { const m = (l.me = l.me || {}); ['marks', 'seen', 'open', 'q'].forEach((k) => { m[k] = m[k] || {}; }); return m; });
  T.partDone = (l, i) => { const p = l.parts[i], m = me(l); return p.ask.length ? p.ask.every((_, j) => m.marks[i + '.' + j]) : !!m.seen[i]; };
  T.doneParts = (l) => l.parts.filter((_, i) => T.partDone(l, i)).length;
  T.nextPart = (l) => Math.max(0, l.parts.findIndex((_, i) => !T.partDone(l, i)));
  T.asks = (l) => l.parts.reduce((n, p) => n + p.ask.length, 0);
  T.slips = (l) => l.parts.flatMap((p, i) => p.ask.map((a, j) => ({ l, p, a, i, j, m: me(l).marks[i + '.' + j] }))).filter((x) => x.m === 'slip' || x.m === 'lost');
  T.topicOf = (l, a) => { const s = A.subject(l.subject), n = (a && a.topic) || (l.topics || [])[0]; return s && n ? A.findTopicIn(s, n) : null; };
  T.topicsOf = (l) => { const s = A.subject(l.subject), out = []; if (s) (l.topics || []).forEach((n) => { const t = A.findTopicIn(s, n); if (t && out.indexOf(t) < 0) out.push(t); }); return out; };

  /* ---------- a missed question joins the question bank, so Qualifying brings it back ---------- */
  // The bank writes maths as plain text (docs/question-format.md). Returns null when a formula uses something it cannot say.
  const SYM = { pi: 'π', theta: 'θ', alpha: 'α', beta: 'β', mu: 'μ', sigma: 'σ', lambda: 'λ', phi: 'φ', Phi: 'Φ', rho: 'ρ', delta: 'δ', Delta: 'Δ', infty: '∞', pm: '±', times: '×', cdot: '×', div: '÷', neq: '≠', ne: '≠', geq: '≥', ge: '≥', geqslant: '≥', leq: '≤', le: '≤', leqslant: '≤', approx: '≈', equiv: '≡', sim: '~', to: '→', rightarrow: '→', Rightarrow: '⇒', implies: '⇒', therefore: '∴', in: '∈', cup: '∪', cap: '∩', ldots: '...', dots: '...', cdots: '...', degree: '°', circ: '°', int: 'int', sum: 'sum', mid: '|', lt: '<', gt: '>' };
  T.plainTex = (s) => {
    const G = '\\{((?:[^{}]|\\{(?:[^{}]|\\{[^{}]*\\})*\\})*)\\}', wrap = (a) => (/^(\w+|[\d.]+)$/.test(a.trim()) ? a.trim() : '(' + a.trim() + ')');
    s = s.replace(/(\\[A-Za-z]+)(?=\\)/g, '$1 '); // \sim\mathrm N must not become \simN
    s = s.replace(/\\(?:left|right|displaystyle|limits|big|Big|bigl|bigr)(?![a-zA-Z])/g, '').replace(/\\[,;:! ]|\\q?quad(?![a-zA-Z])|~/g, ' ').replace(/\\([%$#&_{}])/g, (m, c) => (c === '{' ? '\uE001' : c === '}' ? '\uE002' : c));
    // \mathrm P, \sqrt n and \frac12 are allowed without braces
    s = s.replace(/\\(mathrm|mathbf|mathbb|text|overline|bar|sqrt)\s*([A-Za-z0-9])(?![a-zA-Z]*\{)/g, (m, c, x, i, all) => (/^\\[a-z]+[A-Za-z0-9]/.test(m) && !/\s/.test(m) && /[a-z]/.test(x) ? m : '\\' + c + '{' + x + '}'))
      .replace(/(\\[dt]?(?:frac|binom)\s*(?:\{[^{}]*\}|[0-9]))\s*([0-9A-Za-z])/g, '$1{$2}').replace(/\\([dt]?(?:frac|binom))\s*([0-9])(?=\{)/g, '\\$1{$2}');
    for (let k = 0; k < 6; k++) {
      s = s.replace(new RegExp('\\\\[dt]?frac\\s*' + G + '\\s*' + G), (m, a, b) => ' ' + wrap(a) + '/' + wrap(b)).replace(new RegExp('\\\\d?binom\\s*' + G + '\\s*' + G), 'C($1,$2)').replace(new RegExp('\\\\sqrt\\s*' + G), 'sqrt($1)')
        .replace(new RegExp('\\\\(?:mathrm|text|mathbf|mathbb|textbf|operatorname|mathit)\\s*' + G), '$1').replace(new RegExp('\\\\(?:overline|bar)\\s*' + G), '$1\u0304');
    }
    s = s.replace(/\\(?:overline|bar)\s+([A-Za-z])/g, '$1\u0304').replace(new RegExp('\\^' + G, 'g'), (m, a) => '^' + (/^[\w.]+$/.test(a) ? a : '(' + a + ')')).replace(new RegExp('_' + G, 'g'), '_$1')
      .replace(/\^\s*\\(?:circ|degree)(?![a-zA-Z])/g, '°').replace(/\\(sin|cos|tan|sec|cot|arcsin|arccos|arctan|ln|log|exp|lim)(?![a-zA-Z])/g, ' $1 ').replace(/\\sum(?!\s*_)/g, '∑ ').replace(/\\([A-Za-z]+)/g, (m, c) => (SYM[c] || m));
    if (/\\/.test(s)) return null;
    return s.replace(/([0-9)])(sqrt\()/g, '$1 $2').replace(/\s+([\^_])/g, '$1').replace(/\s*([~≈≥≤≠≡⇒])\s*/g, ' $1 ').replace(/[{}]/g, '').replace(/\uE001/g, '{').replace(/\uE002/g, '}').replace(/ {2,}/g, ' ').trim();
  };
  const MATH = (T.MATH = /\$([^\s$](?:[^$]*[^\s$])?)\$(?!\d)/g); // "$x$" is maths, "$5 to $7" is money
  const plain = (s) => { let bad = false; const t = String(s || '').replace(/\\\$/g, '\uE003').replace(MATH, (m, x) => { const p = T.plainTex(x); if (p === null) bad = true; return p || ''; }).replace(/\*\*/g, '').replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/\uE003/g, '$'); return bad ? null : t; };
  const all = (xs) => { const p = xs.map(plain); return p.includes(null) ? null : p; };
  // the last lines of the working carry the marks, one each, so the total is the teacher's
  const rows = (lines, marks) => { const p = all(lines); if (!p) return null; const n = Math.max(1, marks || p.length); return p.map((t, i) => { const back = p.length - i, m = i === p.length - 1 ? Math.max(1, n - p.length + 1) : back <= n ? 1 : 0; return [m ? 'B' + m : '', t]; }); };
  T.toBank = (l, a) => {
    const t = T.topicOf(l, a); if (!t) return null;
    const head = all((a.q || [])), eq = a.eq ? T.plainTex(a.eq) : ''; if (!head || eq === null) return null;
    const it = { type: 'exam', subject: l.subject, topic: t.name, source: 'Lesson: ' + l.title, style: 'exam', difficulty: 'standard', q: head.concat(eq || []).join('\n'), explanation: a.correction ? plain(a.correction) || '' : '' };
    if (a.diagram) it.diagram = a.diagram; if (a.code) it.code = a.code; if (a.table) return null;
    if (a.parts) {
      it.parts = a.parts.map((p, i) => { const q = all([p.before || '', p.eq ? '$' + p.eq + '$' : '', p.q]), sc = rows(p.working, p.marks); return q && sc ? { label: 'abcdefgh'[i], q: q.filter(Boolean).join('\n'), scheme: sc } : null; });
      if (it.parts.includes(null)) return null;
      if (!it.q) it.q = 'Answer each part.';
    } else { it.scheme = rows(a.working, a.marks); if (!it.scheme) return null; }
    const q = A.buildQuestion(it); return typeof q === 'string' ? null : q;
  };
  T.mark = (l, i, j, m) => {
    const k = i + '.' + j, a = l.parts[i].ask[j], id = l.id + ':' + k, Q = A.state.questions, at = Q.findIndex((q) => q.lesson === id), missed = m !== 'got';
    me(l).marks[k] = m;
    if (missed && at < 0) { const q = T.toBank(l, a); if (q) Q.push(Object.assign(q, { lesson: id, miss: true, missN: 1, lastSeen: Date.now(), lastScore: 0, lap: (A.state.lapN || {})[q.topicId] || 0 })); }
    if (!missed && at >= 0 && !Q[at].n) Q.splice(at, 1); // marked wrong by mistake: it was never asked anywhere else
    A.save();
  };
  T.inBank = (l, i, j) => A.state.questions.some((q) => q.lesson === l.id + ':' + i + '.' + j);
  T.remove = (id) => { A.state.taught = T.all().filter((l) => l.id !== id); A.save(); };

  /* ---------- finishing writes it up in the Brain, so ChatGPT and Claude know how it went ---------- */
  T.finish = (l) => {
    const m = me(l), n = T.asks(l), sl = T.slips(l), got = Object.values(m.marks).filter((x) => x === 'got').length, first = !m.done;
    l.parts.forEach((p, i) => { if (!p.ask.length) m.seen[i] = 1; }); m.done = m.done || Date.now();
    const say = (x) => '- ' + x.p.name + (x.p.ask.length > 1 ? ', question ' + (x.j + 1) : '') + (x.m === 'slip' ? ': slipped up. ' : ': could not start. ') + (x.a.q || [(x.a.parts || [{}])[0].q]).join(' ').slice(0, 220);
    const title = 'Lesson log: ' + l.title, left = n - Object.keys(m.marks).length;
    const body = `#learner #${l.subject}\n\nLeith went through this lesson from his teacher's slides in Areté (Lessons page), and marked himself against the working.\n\n- Lesson date: ${l.date}\n- Finished: ${A.dayKey()}\n- Topics: ${T.topicsOf(l).map((t) => t.name).join(', ') || (l.topics || []).join(', ')}\n- Score: ${got} of ${n} questions right${left ? `, ${left} not done` : ''}\n\n${sl.length ? '## Missed\n' + sl.map(say).join('\n') : left ? '' : 'Nothing missed.'}\n`;
    const note = A.brain.byTitle(title); if (note) { note.body = body; note.updated = Date.now(); A.save(); } else A.brain.create(title, body);
    return first;
  };
})();
