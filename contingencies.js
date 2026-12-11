/* Contingencies: Leith's name for the mock exams (mid-year and similar). Each is a normal exam in state.exams
   (a school test, so it is also a Grand Prix on the Pit wall) that carries topicIds and a few extra fields the
   Test area (test.js) reads: ctg (its key), marks, paper, note, leftOff, placeholder.
   To add one: put an entry in A.CONTINGENCIES, change the flag below (ctg2, ctg3, ...) so it is added once, and bump sw.js.
   Or add the exam in Telos and pick its topics on the Countdown page: any exam with topics shows up in the Test area.
   See docs/test-area.md. */
(function () {
  const A = window.A;
  const FLAG = 'ctg1';
  // pick topics by code (maths "1.7.3") or by name; `group` takes a whole chapter, `skip` removes codes
  const byCode = (s, c) => s.topics.find((t) => t.name.split(' ')[0] === c);
  const byName = (s, n) => s.topics.find((t) => t.name === n);
  const MATHS_P1_SKIP = ['1.7.5', '1.8.6']; // differential equations; proof (chapter 1.1) is left off too
  A.CONTINGENCIES = [
    { ctg: 'econ-feb', subjectId: 'econ', name: 'Economics mock', date: '2027-02-09', placeholder: false, target: 'A*', marks: 80, paper: 'Mock',
      note: 'The week of 9 Feb is the mock, so the date is the first day. Target A*. 2 hours, 80 marks, no multiple choice. Section A is one of two data contexts (2, 4, 9, 25). Section B is one of three essays (15 + 25). Practise the 9, 15 and 25 markers.',
      leftOff: 'Not on the February list, so not here: elasticity, costs, the labour market, income and wealth and the rest.',
      parts: [{ a: 'Section A: one data context (2, 4, 9, 25)', b: '40 marks' }, { a: 'Section B: one essay (15 + 25)', b: '40 marks' }, { a: 'Time', b: '2 hours' }],
      topics: (s) => ['Price determination in a competitive market', 'Perfect competition and monopoly', 'Market structures', 'Market failure', 'Government intervention', 'Aggregate demand and supply',
        'Measures of economic performance', 'Economic growth', 'Macroeconomic objectives and policy', 'Financial markets and monetary policy', 'Fiscal policy', 'Supply-side policies', 'The international economy'].map((n) => byName(s, n)) },
    { ctg: 'maths-mid', subjectId: 'maths', name: 'Maths mid-year', date: '2027-05-10', placeholder: true, marks: 100, paper: 'Pure Paper 1',
      note: 'Pure Paper 1, 100 marks in 2 hours. The date is a placeholder until the school confirms it. Differential equations and proof are left off, and one more topic is still to be named.',
      leftOff: 'Left off this paper, so not here: differential equations, proof, one more topic still to be named, and the statistics and mechanics chapters.',
      topics: (s) => s.topics.filter((t) => /^1\.(2|3|4|5|6|7|8|9|10)\./.test(t.name) && MATHS_P1_SKIP.indexOf(t.name.split(' ')[0]) < 0) },
    { ctg: 'cs-mock', subjectId: 'cs', name: 'Computer Science mock', date: '2027-05-11', placeholder: true, marks: 100, paper: 'Paper 2',
      note: 'Paper 2, 100 marks in 2 hours 45. The date and the topic list are a guess from the spec until the school confirms them. Cards are the main revision here, so each topic starts with its deck.',
      leftOff: 'The programming, algorithms and data structure topics are on Paper 1, so not here.',
      topics: (s) => ['Computer architecture', 'Operating systems', 'Data representation', 'Boolean logic', 'Networks', 'Databases and SQL', 'Cyber security', 'Legal and ethical issues'].map((n) => byName(s, n)) }
  ];
  A.upgradeContingencies = (st) => {
    if (st[FLAG]) return false;
    st[FLAG] = 1; st.exams = st.exams || [];
    A.CONTINGENCIES.forEach((c) => {
      if (st.exams.some((e) => e.ctg === c.ctg)) return;
      const s = (st.subjects || []).find((x) => x.id === c.subjectId); if (!s) return;
      const e = { id: A.uid(), subjectId: c.subjectId, name: c.name, date: c.date, test: true, ctg: c.ctg, topicIds: c.topics(s).filter(Boolean).map((t) => t.id),
        marks: c.marks, paper: c.paper, note: c.note, leftOff: c.leftOff };
      if (c.parts) e.parts = c.parts;
      if (c.target) e.target = c.target;
      if (c.placeholder) e.placeholder = c.date;
      st.exams.push(e);
    });
    return true;
  };
})();
