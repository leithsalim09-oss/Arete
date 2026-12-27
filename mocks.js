/* Mocks: the mid-year mock exams. Each is a normal
   exam in state.exams (a school test, so it is also a Grand Prix on the Pit wall) that carries topicIds and a few extra fields
   the Test area (test.js) reads: ctg (its key), marks, paper, note, leftOff, placeholder, and for Maths order (every topic,
   most important first), priorityIds and stats (a quiet line of marks per paper under each topic).
   To add one: put an entry in A.MOCKS, change the flag below (ctg8, ctg9, ...) so it is added once, and bump sw.js.
   Or add the exam in Telos and pick its topics on the Countdown page: any exam with topics shows up in the Test area.
   See docs/test-area.md. */
(function () {
  const A = window.A;
  const FLAG = 'ctg11'; // ctg11: Maths topics from the school's schemes of work, in three bands (25 Dec 2026). ctg10: the Econ mock sits as one context + one essay pair (23 Dec 2026). ctg9: Economics topics from the corrected school guidance (23 Dec 2026). ctg8: 1.8.7 split from 1.8.4
  const byCode = (s, c) => s.topics.find((t) => t.name.split(' ')[0] === c);
  const byName = (s, n) => s.topics.find((t) => t.name === n);

  /* Maths Pure Paper 1: how much each pure topic is worth, from the Brain note "Edexcel pure: topic importance ranking and S priorities"
     (12 pure papers, June 2018 to 2026). [code, marks per paper, papers of 12], most important first. A band text stands in where the
     note only gives a band. 1.8.4 was 5.4 marks on 9 papers before parts became 1.8.7 (22 Dec 2026); it is split by the marks of the real
     questions in docs/pure-guide-evidence.md (parts: 2018 P2 Q13, Nov 2021 P1 Q11, 2022 P1 Q12, 2024 P2 Q11). */
  const R = (c, m, p) => [c, m + ' marks a paper, ' + p + ' of 12 papers'];
  const B = (b) => (c) => [c, b];
  const about2 = B('about 2 marks a paper'), b15 = B('1.5 to 2 marks a paper'), b1 = B('1 to 1.5 marks a paper'), under1 = B('under 1 mark a paper'), found = B('foundation, needed inside other questions'), none = B('');
  const IMPORTANCE = [R('1.8.6', 6.2, 8), R('1.8.4', 3.9, 8), R('1.2.6', 4.7, 9), R('1.7.3', 4.3, 10), R('1.8.2', 4.3, 8), R('1.2.10', 4.2, 8), R('1.7.2', 3.9, 9), R('1.7.4', 3.8, 6), R('1.5.6', 3.6, 7),
    R('1.2.5', 3.3, 6), R('1.3.1', 3.1, 5), R('1.4.4', 3.1, 5), R('1.5.0', 2.9, 7), R('1.2.7', 2.9, 5), R('1.1.0', 2.8, 9), R('1.6.1', 2.8, 5),
    ['1.4.6', '2.4 marks a paper, under 1 recently'], about2('1.5.8'), about2('1.10.4'), about2('1.7.0'), about2('1.3.2'),
    R('1.8.7', 1.5, 4), b15('1.5.5'), b15('1.5.1'), b15('1.2.8'), b15('1.9.1'),
    b1('1.2.9'), b1('1.10.3'), b1('1.6.3'), b1('1.6.5'), b1('1.4.1'), b1('1.6.6'), b1('1.9.2'), b1('1.8.1'), b1('1.2.2'), b1('1.8.5'), b1('1.9.3'),
    under1('1.4.3'), under1('1.6.4'), under1('1.9.0'), under1('1.5.7'), under1('1.4.5'), under1('1.8.3'), under1('1.4.2'), under1('1.2.4'), under1('1.7.5'), under1('1.7.1'), under1('1.3.3'), under1('1.2.3'), under1('1.10.1'), under1('1.5.2'), under1('1.6.0'), under1('1.3.0'),
    found('1.5.4'), found('1.2.0'), found('1.2.1'), found('1.6.2'), found('1.5.3'), found('1.8.0'), none('1.4.0'), none('1.10.0'), none('1.10.2'), none('1.9.4')];
  // What the Maths mock covers (Leith, 25 Dec 2026): "pure everything weve done till then", from the school's two schemes of work.
  // Year 2 week 1 is Mon 14 Sep 2026, so with half term and Christmas out the week of the mocks (8 Feb) is week 19. Taught after
  // it, so not here: differential equations (weeks 20 and 21) and numerical methods (week 23). Proof is in: Year 1 week 26
  // teaches it, although Year 2 comes back to contradiction in week 24. 3D vectors are week 19 itself; Year 1 taught the rest.
  const TAUGHT_AFTER = ['1.7.5', '1.8.6', '1.9.0', '1.9.1', '1.9.2', '1.9.4'];
  // Leith's order: the main pure topics, then what the June 2026 Paper 1 had (docs/papers/2026-p1.md), then the rest
  const MAIN = ['1.8.4', '1.2.6', '1.7.3', '1.8.2', '1.2.10', '1.7.2', '1.7.4', '1.5.6', '1.2.5', '1.3.1', '1.4.4', '1.5.0', '1.2.7', '1.6.1'];
  const PAPER_2026 = ['1.2.8', '1.9.0', '1.9.1', '1.7.1', '1.3.0', '1.2.7', '1.3.3', '1.5.6', '1.8.1', '1.6.4', '1.5.0', '1.9.2', '1.8.3', '1.8.7', '1.5.7', '1.7.3', '1.8.4', '1.8.2', '1.5.5', '1.5.8', '1.2.6', '1.2.2', '1.4.4', '1.5.3', '1.8.6', '1.7.2', '1.1.0'];
  const band = (c) => (MAIN.indexOf(c) >= 0 ? 1 : PAPER_2026.indexOf(c) >= 0 ? 2 : 3);
  const mathsCodes = () => IMPORTANCE.map((x) => x[0]).filter((c) => TAUGHT_AFTER.indexOf(c) < 0).sort((a, b) => band(a) - band(b)); // sort keeps the importance order inside a band

  A.MOCKS = [
    // Economics: the school's corrected guidance (Brain note "Economics mock · February 2027 · corrected school guidance", 23 Dec 2026):
    // spec 3.1.3 (with elasticity), 3.1.6, 3.1.8, 3.2.2 to 3.2.6. Market structures, perfect competition and monopoly (3.1.5) are out.
    // One 40-mark micro section and one 40-mark macro section, no multiple choice. Order: how often each topic is set on real
    // AQA Papers 1 and 2 (docs/econ-replication.md section 5), every paper first.
    { ctg: 'econ-feb', fix: true, ordered: true, noMcq: true, pairs: true, subjectId: 'econ', name: 'Economics mock', date: '2027-02-09', placeholder: false, target: 'A*', marks: 80, paper: 'Mock paper',
      note: 'Target A*. 2 hours, 80 marks, no multiple choice. One 40-mark micro section and one 40-mark macro section, either can come first. The data section: one of two contexts (2, 4, 9, 25). The essay section: one of three essays (15 + 25). The two 25 markers are 50 of the 80 marks.',
      leftOff: 'Not on the February list, so not here: market structures, perfect competition and monopoly, production and costs, income and wealth, behavioural economics, the economic problem and measuring macro performance.',
      parts: [{ a: 'Data section: one of two contexts (2, 4, 9, 25)', b: '40 marks' }, { a: 'Essay section: one of three essays (15 + 25)', b: '40 marks' }, { a: 'One section is micro, the other macro', b: '' }, { a: 'Time', b: '2 hours' }],
      topics: (s) => ['The labour market', 'Market failure', 'Government intervention', 'Fiscal policy', 'The international economy', 'Macroeconomic objectives and policy',
        'Economic growth', 'Price determination in a competitive market', 'Elasticity', 'Financial markets and monetary policy', 'Supply-side policies', 'Aggregate demand and supply'].map((n) => byName(s, n)) },
    { ctg: 'maths-mid', fix: true, subjectId: 'maths', name: 'Maths mock', date: '2027-02-10', marks: 100, paper: 'Pure Paper 1',
      note: 'Pure only, 100 marks in 2 hours, in the week of 8 to 12 Feb: everything in Pure your school has taught by then. The main pure topics come first, then what was on the 2026 Paper 1, then the rest. The mock gives the first two groups 60% of its marks.',
      leftOff: 'Your school teaches these after the mock, so not here: differential equations, locating roots, iteration and Newton-Raphson. Statistics and Mechanics are not on it either.',
      topics: (s) => mathsCodes().map((c) => byCode(s, c)),
      priority: (s) => mathsCodes().filter((c) => band(c) < 3).map((c) => byCode(s, c)),
      bands: (s) => { const o = {}; mathsCodes().forEach((c) => { const t = byCode(s, c); if (t) o[t.id] = band(c); }); return o; }, // Revise goes through band 1 first, then 2, then 3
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
      const s = (st.subjects || []).find((x) => x.id === c.subjectId); if (!s) return;
      const topicIds = c.topics(s).filter(Boolean).map((t) => t.id), priorityIds = c.priority ? c.priority(s).filter(Boolean).map((t) => t.id) : [], stats = c.stats ? c.stats(s) : null;
      const have = st.exams.find((e) => e.ctg === c.ctg);
      if (have) {
        // an earlier version is brought up to date: the words always, the topics only for entries marked fix; a date you changed yourself is kept
        if (have.placeholder && have.placeholder === have.date) have.date = c.date;
        have.placeholder = '';
        Object.assign(have, { name: c.name, marks: c.marks, paper: c.paper, note: c.note, leftOff: c.leftOff });
        if (c.parts) have.parts = c.parts;
        if (c.noMcq) have.noMcq = true; else delete have.noMcq;
        if (c.pairs) have.pairs = true; else delete have.pairs;
        if (c.fix) { have.topicIds = topicIds; have.priorityIds = priorityIds; if (stats) have.stats = stats; if (c.bands) have.bands = c.bands(s); if (stats || c.ordered) have.order = priorityIds.concat(topicIds.filter((id) => priorityIds.indexOf(id) < 0)); }
        return;
      }
      const e = { id: A.uid(), subjectId: c.subjectId, name: c.name, date: c.date, test: true, ctg: c.ctg, topicIds, priorityIds, marks: c.marks, paper: c.paper, note: c.note, leftOff: c.leftOff };
      if (stats) e.stats = stats;
      if (stats || c.ordered) e.order = priorityIds.concat(topicIds.filter((id) => priorityIds.indexOf(id) < 0));
      if (c.bands) e.bands = c.bands(s);
      if (c.parts) e.parts = c.parts;
      if (c.noMcq) e.noMcq = true;
      if (c.pairs) e.pairs = true;
      if (c.target) e.target = c.target;
      st.exams.push(e);
    });
    return true;
  };
})();
