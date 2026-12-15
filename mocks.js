/* Mocks: the mid-year mock exams. Each is a normal
   exam in state.exams (a school test, so it is also a Grand Prix on the Pit wall) that carries topicIds and a few extra fields
   the Test area (test.js) reads: ctg (its key), marks, paper, note, leftOff, placeholder, and for Maths order (every topic,
   most important first), priorityIds and stats (a quiet line of marks per paper under each topic).
   To add one: put an entry in A.MOCKS, change the flag below (ctg8, ctg9, ...) so it is added once, and bump sw.js.
   Or add the exam in Telos and pick its topics on the Countdown page: any exam with topics shows up in the Test area.
   See docs/test-area.md. */
(function () {
  const A = window.A;
  const FLAG = 'ctg8';
  const byCode = (s, c) => s.topics.find((t) => t.name.split(' ')[0] === c);
  const byName = (s, n) => s.topics.find((t) => t.name === n);

  /* Maths Pure Paper 1: how much each pure topic is worth, from the Brain note "Edexcel pure: topic importance ranking and S priorities"
     (12 pure papers, June 2018 to 2026). [code, marks per paper, papers of 12], most important first. A band text stands in where the
     note only gives a band. */
  const R = (c, m, p) => [c, m + ' marks a paper, ' + p + ' of 12 papers'];
  const B = (b) => (c) => [c, b];
  const about2 = B('about 2 marks a paper'), b15 = B('1.5 to 2 marks a paper'), b1 = B('1 to 1.5 marks a paper'), under1 = B('under 1 mark a paper'), found = B('foundation, needed inside other questions'), none = B('');
  const IMPORTANCE = [R('1.8.6', 6.2, 8), R('1.8.4', 5.4, 9), R('1.2.6', 4.7, 9), R('1.7.3', 4.3, 10), R('1.8.2', 4.3, 8), R('1.2.10', 4.2, 8), R('1.7.2', 3.9, 9), R('1.7.4', 3.8, 6), R('1.5.6', 3.6, 7),
    R('1.2.5', 3.3, 6), R('1.3.1', 3.1, 5), R('1.4.4', 3.1, 5), R('1.5.0', 2.9, 7), R('1.2.7', 2.9, 5), R('1.1.0', 2.8, 9), R('1.6.1', 2.8, 5),
    ['1.4.6', '2.4 marks a paper, under 1 recently'], about2('1.5.8'), about2('1.10.4'), about2('1.7.0'), about2('1.3.2'),
    b15('1.5.5'), b15('1.5.1'), b15('1.2.8'), b15('1.9.1'),
    b1('1.2.9'), b1('1.10.3'), b1('1.6.3'), b1('1.6.5'), b1('1.4.1'), b1('1.6.6'), b1('1.9.2'), b1('1.8.1'), b1('1.2.2'), b1('1.8.5'), b1('1.9.3'),
    under1('1.4.3'), under1('1.6.4'), under1('1.9.0'), under1('1.5.7'), under1('1.4.5'), under1('1.8.3'), under1('1.4.2'), under1('1.2.4'), under1('1.7.5'), under1('1.7.1'), under1('1.3.3'), under1('1.2.3'), under1('1.10.1'), under1('1.5.2'), under1('1.6.0'), under1('1.3.0'),
    found('1.5.4'), found('1.2.0'), found('1.2.1'), found('1.6.2'), found('1.5.3'), none('1.4.0'), none('1.10.0'), none('1.10.2'), none('1.9.4')];
  // priority tier: the topics from another school's mid-year mock (Brain note, Oct 2020 Pure Paper 1) and every topic on the June 2026 Paper 1 (Brain note "Edexcel 2026 Paper 1").
  // Forming differential equations (1.7.5), differential equations (1.8.6) and proof (1.1.0) are not on Leith's mock.
  const OTHER_SCHOOL = ['1.4.0', '1.4.1', '1.4.2', '1.4.3', '1.4.4', '1.4.6', '1.2.6', '1.2.7', '1.2.2', '1.3.1', '1.6.0', '1.6.1', '1.6.2', '1.6.3', '1.6.4', '1.6.5', '1.6.6', '1.5.5', '1.5.6', '1.7.3', '1.7.4', '1.2.9', '1.8.5', '1.8.4'];
  const PAPER_2026 = ['1.2.8', '1.9.0', '1.9.1', '1.7.2', '1.2.7', '1.3.3', '1.8.2', '1.5.0', '1.9.2', '1.8.3', '1.8.4', '1.5.7', '1.5.6', '1.7.3', '1.3.0', '1.5.5', '1.5.8', '1.2.10', '1.2.6', '1.4.4', '1.8.6', '1.1.0'];
  const NOT_ON_MOCK = ['1.7.5', '1.8.6', '1.1.0'];
  const mathsCodes = () => IMPORTANCE.map((x) => x[0]).filter((c) => NOT_ON_MOCK.indexOf(c) < 0);

  A.MOCKS = [
    { ctg: 'econ-feb', fix: true, subjectId: 'econ', name: 'Economics mock', date: '2027-02-11', placeholder: false, target: 'A*', marks: 80, paper: 'Mock paper',
      note: '11 February is provisional. Target A*. 2 hours plus 30 minutes extra, 80 marks, no multiple choice. Section A is one of two data contexts (2, 4, 9, 25). Section B is one of three essays (15 + 25). Practise the 9, 15 and 25 markers.',
      leftOff: 'Includes elasticity and the labour market. Excludes standalone market structures, perfect competition and monopoly.',
      parts: [{ a: 'Section A: one data context (2, 4, 9, 25)', b: '40 marks' }, { a: 'Section B: one essay (15 + 25)', b: '40 marks' }, { a: 'Time', b: '150 minutes with extra time' }],
      topics: (s) => ['Price determination in a competitive market', 'Elasticity', 'The labour market', 'Market failure', 'Government intervention', 'Aggregate demand and supply',
        'Measures of economic performance', 'Economic growth', 'Macroeconomic objectives and policy', 'Financial markets and monetary policy', 'Fiscal policy', 'Supply-side policies', 'The international economy'].map((n) => byName(s, n)) },
    { ctg: 'maths-mid', fix: true, subjectId: 'maths', name: 'Maths mock', date: '2027-02-10', marks: 100, paper: 'Pure Paper 1',
      note: 'Pure Paper 1, 100 marks in 2 hours, in the week of 8 to 12 Feb. It is nearly all of the pure topics, ordered by how much they are worth. Priority first: the topics from another school\'s mid-year mock and every topic on the 2026 paper. The mock gives the priority topics 60% of its marks.',
      leftOff: 'Left off this paper, so not here: differential equations, proof, one more topic still to be named, and the statistics and mechanics chapters.',
      topics: (s) => mathsCodes().map((c) => byCode(s, c)),
      priority: (s) => mathsCodes().filter((c) => OTHER_SCHOOL.indexOf(c) >= 0 || PAPER_2026.indexOf(c) >= 0).map((c) => byCode(s, c)),
      stats: (s) => { const o = {}; IMPORTANCE.forEach((x) => { const t = byCode(s, x[0]); if (t && x[1]) o[t.id] = x[1]; }); return o; } },
    { ctg: 'cs-mock', fix: true, subjectId: 'cs', name: 'Computer Science mock', date: '2027-02-11', marks: 100, paper: 'Component 2',
      note: 'Component 2 (Computer Architecture, Data, Communication and Applications), 100 marks in 2 hours 45, in the week of 8 to 12 Feb. Topics are matched from the Eduqas spec. Cards are the main revision here, so each topic starts with its deck.',
      leftOff: 'Component 1 topics, so not here: programming, algorithms, data structures, Boolean logic, software development and legal and ethical issues.',
      topics: (s) => ['Computer architecture', 'Networks', 'Data representation', 'Databases and SQL', 'Operating systems', 'Hash tables', 'Cyber security'].map((n) => byName(s, n)) }
  ];
  A.upgradeMocks = (st) => {
    if (st[FLAG]) return false;
    st[FLAG] = 1; st.exams = st.exams || [];
    A.MOCKS.forEach((c) => {
      if (st.ctg7 && c.ctg !== 'econ-feb') return;
      const s = (st.subjects || []).find((x) => x.id === c.subjectId); if (!s) return;
      const topicIds = c.topics(s).filter(Boolean).map((t) => t.id), priorityIds = c.priority ? c.priority(s).filter(Boolean).map((t) => t.id) : [], stats = c.stats ? c.stats(s) : null;
      const have = st.exams.find((e) => e.ctg === c.ctg);
      if (have) {
        // an earlier version is brought up to date: the words always, the topics only for entries marked fix; a date you changed yourself is kept
        if (c.ctg === 'econ-feb') {
          if (have.date === '2027-02-09') have.date = c.date;
          have.parts = c.parts;
        }
        if (have.placeholder && have.placeholder === have.date) have.date = c.date;
        have.placeholder = '';
        Object.assign(have, { name: c.name, marks: c.marks, paper: c.paper, note: c.note, leftOff: c.leftOff });
        if (c.fix) { have.topicIds = topicIds; have.priorityIds = priorityIds; if (stats) { have.stats = stats; have.order = priorityIds.concat(topicIds.filter((id) => priorityIds.indexOf(id) < 0)); } }
        return;
      }
      const e = { id: A.uid(), subjectId: c.subjectId, name: c.name, date: c.date, test: true, ctg: c.ctg, topicIds, priorityIds, marks: c.marks, paper: c.paper, note: c.note, leftOff: c.leftOff };
      if (stats) { e.stats = stats; e.order = priorityIds.concat(topicIds.filter((id) => priorityIds.indexOf(id) < 0)); }
      if (c.parts) e.parts = c.parts;
      if (c.target) e.target = c.target;
      st.exams.push(e);
    });
    return true;
  };
})();
