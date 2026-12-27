/* What Topics (topics.js) and Mocks share: what each topic is worth, its grade colour, and the buttons that start a paper on it. */
(function () {
  const A = window.A, V = A.v4, esc = A.esc;
  const HUE = V.HUE = { '': '#3a3d42', B: '#c2434f', A: '#3d93dc', 'A*': '#8a63e6', S: '#f3f5fb' };

  /* ---------- the exam a subject is working towards: the big mock if there is one, else the next test ---------- */
  V.examsOf = (sid) => A.focusExams().filter((e) => e.subjectId === sid);
  V.examFor = (sid) => { const l = V.examsOf(sid); return l.find((e) => (e.marks || 0) >= 80) || l[0] || null; };
  // "about 2 marks a paper" or "1.5 to 2 marks a paper" as a number
  const worth = (txt) => { const m = /^(under |about )?([\d.]+)(?: to ([\d.]+))? marks?/.exec(txt || ''); return !m ? 0 : m[1] === 'under ' ? 0.7 : m[3] ? (+m[2] + +m[3]) / 2 : +m[2]; };
  V.worth = worth;
  const topicsOf = (sid) => {
    const s = A.subject(sid), e = V.examFor(sid), stats = (e && e.stats) || null, order = (e && (e.rank || e.order || e.topicIds)) || [], extra = (sid === 'maths' && A.APPLIED_WORTH) || {};
    return s.topics.map((t) => {
      const g = A.topicGrade(t.id), i = order.indexOf(t.id);
      return { id: t.id, n: V.bare(t.name), group: t.group || '', g, at: A.topicLevel(g), say: stats ? stats[t.id] || '' : '', w: extra[t.name.split(' ')[0]] || (stats ? worth(stats[t.id]) || 0.7 : i >= 0 ? 4 - i * 0.12 : 1.7) };
    }).sort((a, b) => b.w - a.w);
  };
  V.topicsOf = topicsOf;

  /* ---------- how hard, and how long: shared with Mocks ---------- */
  const GR = ['next'].concat(A.TOPIC_LADDER);
  // Economics: a kind of question, like the AQA papers (Leith, 23 Dec 2026). Others: a paper of that many marks
  V.marksFor = (sid) => (sid === 'econ' ? ['mcq', 9, 15, 25] : [10, 20, 40]);
  V.MCQ_SET = 10;
  V.mkLabel = (m) => (m === 'mcq' ? 'MCQ' : String(m));
  V.mkUnit = (sid) => (sid === 'econ' ? 'MCQ or marks' : 'marks');
  // a kind with nothing in the bank at or under the grade being climbed is shown but cannot be pressed. No 40-mark context is a B,
  // so V.drill sets a mixed paper there instead
  V.mkHas = (sid, id, m, done) => sid !== 'econ' || A.paperPool({ subjectId: sid, topicIds: [id], kind: m, done }).some((q) => m === 40 || A.inReach(q));
  const mval = (v) => (v === 'mcq' ? v : +v);
  // the grade of a whole mock. Next up, the usual one, asks each topic at the grade it is climbing to (papers.js)
  V.rank = () => { let g = 'next'; try { g = localStorage.getItem('arete.paperRank') || 'next'; if (!GR.includes(g)) { g = 'next'; localStorage.setItem('arete.paperRank', g); } } catch (e) { /* blocked */ } return g; };
  V.gseg = () => { const g = V.rank(); return `<div class="gseg" role="group" aria-label="Difficulty">${GR.map((x) => `<button data-act="v4rank" data-g4="${x}" aria-pressed="${x === g}">${x === 'next' ? 'Next up' : x}</button>`).join('')}</div>`; };
  A.acts.v4rank = (el) => { try { localStorage.setItem('arete.paperRank', el.dataset.g4); } catch (e) { /* blocked */ } V.$$('[data-g4]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.g4 === el.dataset.g4)); };
  A.acts.v4drill = (el) => V.drill(A.topic(el.dataset.t).subject.id, el.dataset.t, mval(el.dataset.m), 'next');

  // harder than A*, on a page of its own that saves nothing (docs/maths-stretch.md)
  const stretchLink = (id) => {
    const at = A.topic(id), code = at && at.subject.id === 'maths' ? (/^[\d.]+(?= )/.exec(at.topic.name) || [''])[0] : '', n = (window.ARETE_STRETCH_TOPICS || {})[code];
    return n ? `<a href="stretch.html?from=${encodeURIComponent(id)}&name=${encodeURIComponent(V.bare(at.topic.name))}#${code}">Stretch</a>` : '';
  };
  V.stretchLink = stretchLink;
})();
