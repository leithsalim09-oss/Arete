/* The real exams of summer 2027: every paper, with its date and what is on it. Until 26 Dec 2026 each subject had only its
   first paper and no topics, so Revise stopped the day after it, and Qualifying, papers and card dates could not aim at any
   of them once the February mocks were over. Dates: Pearson 9MA0, AQA 7136 and Eduqas A500 timetables for summer 2027.
   Added once (flag finals27). A date changed in Telos is kept, and so are topics picked by hand. Rules: docs/revise.md. */
(function () {
  const A = window.A;
  const names = (l) => (s) => l.map((n) => s.topics.find((t) => t.name === n)).filter(Boolean);
  // Economics, most often set first (docs/econ-replication.md section 5)
  const MICRO = ['The labour market', 'Market failure', 'Government intervention', 'Market structures', 'Perfect competition and monopoly', 'Price determination in a competitive market', 'Income and wealth distribution', 'Production, costs and revenue', 'Elasticity', 'Individual economic decision making', 'Economic methodology and the economic problem'];
  const MACRO = ['Fiscal policy', 'The international economy', 'Macroeconomic objectives and policy', 'Economic growth', 'Financial markets and monetary policy', 'Supply-side policies', 'Aggregate demand and supply', 'Measures of economic performance'];
  const C2 = ['Computer architecture', 'Networks', 'Data representation', 'Databases and SQL', 'Operating systems', 'Hash tables', 'Cyber security'];
  const part = (re) => (s) => s.topics.filter((t) => re.test(t.name));
  const PURE = part(/^1\./), APPLIED = part(/^[23]\./), rest = (s) => { const two = names(C2)(s); return s.topics.filter((t) => !two.includes(t)); };
  const all = (s) => MICRO.concat(MACRO).map((n) => s.topics.find((t) => t.name === n)).filter(Boolean);
  A.FINALS = [
    { fin: 'econ-1', sid: 'econ', name: 'Paper 1', date: '2027-05-10', marks: 80, mins: 120, topics: names(MICRO), essay: 1 },
    { fin: 'econ-2', sid: 'econ', name: 'Paper 2', date: '2027-05-17', marks: 80, mins: 120, topics: names(MACRO), essay: 1 },
    { fin: 'maths-1', sid: 'maths', name: 'Paper 1', date: '2027-05-26', marks: 100, mins: 120, topics: PURE },
    { fin: 'econ-3', sid: 'econ', name: 'Paper 3', date: '2027-06-07', marks: 80, mins: 120, topics: all },
    { fin: 'cs-1', sid: 'cs', name: 'Component 1', date: '2027-06-07', marks: 100, mins: 165, topics: rest },
    { fin: 'maths-2', sid: 'maths', name: 'Paper 2', date: '2027-06-09', marks: 100, mins: 120, topics: PURE },
    { fin: 'cs-2', sid: 'cs', name: 'Component 2', date: '2027-06-15', marks: 100, mins: 165, topics: names(C2) },
    { fin: 'maths-3', sid: 'maths', name: 'Paper 3', date: '2027-06-16', marks: 100, mins: 120, topics: APPLIED }
  ];
  /* Marks each Statistics and Mechanics topic is worth on Paper 3, so the big ones come first. These are estimates,
     in line with the real papers (docs/paper3-guide.md). They order the list and are never shown. */
  A.APPLIED_WORTH = { '2.4.1': 8, '2.5.2': 6, '2.5.1': 6, '2.4.0': 6, '2.3.1': 6, '2.2.1': 5, '2.2.2': 4, '2.3.0': 3, '2.1.0': 2, '2.2.0': 3, '2.2.3': 2, '2.4.2': 3, '2.3.2': 2, '2.5.0': 2,
    '3.7.4': 9, '3.9.0': 9, '3.8.5': 8, '3.7.3': 8, '3.8.3': 7, '3.7.2': 6, '3.8.4': 5, '3.8.1': 4, '3.7.1': 3, '3.8.2': 2, '3.8.0': 2, '3.7.0': 1, '3.6.0': 1 };

  A.upgradeFinals = (st) => {
    if (st.finals27) return false;
    st.finals27 = 1; st.exams = st.exams || [];
    A.FINALS.forEach((f) => {
      const s = (st.subjects || []).find((x) => x.id === f.sid); if (!s) return;
      const mine = st.exams.filter((e) => e.subjectId === f.sid && !e.test && !e.result), n = f.name.slice(-1);
      // the one already there: this paper by its number, or by its date
      let e = mine.find((x) => x.fin === f.fin) || mine.find((x) => !x.fin && new RegExp('(paper|component) *' + n + '\\b', 'i').test(x.name || '')) || mine.find((x) => !x.fin && x.date === f.date);
      if (!e) { e = { id: 'fin-' + f.fin, subjectId: f.sid, name: f.name, date: f.date }; st.exams.push(e); } // the same id on every device
      const ids = f.topics(s).map((t) => t.id), stats = f.sid === 'maths' && A.MOCKS ? A.MOCKS.find((m) => m.ctg === 'maths-mid').stats(s) : null;
      e.fin = f.fin; if (f.sid === 'cs' && /^paper \d$/i.test(e.name || '')) e.name = f.name;
      if (!(e.topicIds || []).length) e.topicIds = ids;
      e.marks = e.marks || f.marks; e.target = e.target || 'A*';
      if (stats) e.stats = stats;
      if (f.sid === 'econ') { e.order = f.topics(s).map((t) => t.id); e.rank = all(s).map((t) => t.id); }
      if (f.essay) { e.noMcq = true; e.pairs = true; }
    });
    return true;
  };
})();
