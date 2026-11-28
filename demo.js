/* Sample data so you can see the whole app working. Replace it any time from Settings. */
(function () {
  const A = window.A;

  const find = (sub, frag) => sub.topics.find((t) => t.name === frag) || sub.topics.find((t) => t.name.indexOf(frag) >= 0);

  A.demo = () => {
    A.state = A.blank();
    const st = A.state;
    st.onboarded = true;
    const now = Date.now();
    const exam = (n) => A.dayKey(now + n * A.DAY);
    st.subjects[0].examDate = exam(168); st.subjects[0].target = 'A';
    st.subjects[1].examDate = exam(175); st.subjects[1].target = 'A';
    st.subjects[2].examDate = exam(183); st.subjects[2].target = 'B';

    const mkExam = (sid, name, n) => ({ id: A.uid(), subjectId: sid, name, date: exam(n) });
    st.exams = [mkExam('maths', 'Paper 1', 168), mkExam('maths', 'Paper 2', 172), mkExam('maths', 'Paper 3', 179), mkExam('cs', 'Paper 1', 175), mkExam('cs', 'Paper 2', 182), mkExam('econ', 'Paper 1', 183), mkExam('econ', 'Paper 2', 187), mkExam('econ', 'Paper 3', 190)];
    st.resultsDate = exam(232);
    const [maths, cs, econ] = st.subjects;
    const plan = {
      maths: ['1.8.4', '1.7.3', '1.2.5', '1.5.5', '1.4.3', '1.6.2', '2.4.1', '1.10.2', '1.2.9', '1.3.1'].map((f) => find(maths, f)),
      cs: ['Algorithms', 'Data structures', 'Boolean logic', 'Networks', 'Programming fundamentals', 'Databases and SQL'].map((f) => find(cs, f)),
      econ: ['Elasticity', 'Market failure', 'Production, costs', 'Government intervention', 'Financial markets', 'Aggregate demand'].map((f) => find(econ, f))
    };
    const subs = { maths, cs, econ };
    const R = A.rng(7);
    const skill = {};
    Object.keys(plan).forEach((k) => plan[k].forEach((t, i) => { skill[t.id] = (k === 'maths' ? 1640 : k === 'cs' ? 1500 : 1430) + R() * 120 - i * 10; }));
    const bandFor = (sk) => (sk > 2000 ? A.BANDS[3] : sk > 1750 ? A.BANDS[2] : sk > 1450 ? A.BANDS[1] : A.BANDS[0]);
    const evening = new Date(); evening.setHours(19, 30, 0, 0);

    for (let d = 84; d >= 0; d--) {
      const ts = Math.min(evening.getTime() - d * A.DAY, now - 120000);
      Object.keys(plan).forEach((k) => {
        const p = k === 'maths' ? 0.62 : k === 'cs' ? 0.5 : (d > 22 ? 0.5 : 0.03);
        if (R() > p) return;
        const topics = plan[k].filter(Boolean);
        const tp = topics[Math.floor(R() * topics.length)];
        const band = bandFor(skill[tp.id]);
        const n = 8 + Math.floor(R() * 5);
        let correct = 0;
        const games = [];
        for (let i = 0; i < n; i++) {
          const ok = R() < A.expected(skill[tp.id] + 90, band.opp);
          if (ok) correct++;
          games.push({ opp: band.opp, score: ok ? 1 : 0 });
        }
        const res = A.play(tp.id, games, ts);
        skill[tp.id] += 9 + R() * 9;
        st.matches.push({ id: A.uid(), ts, subjectId: k, topicId: tp.id, n, correct, band: band.id, opp: band.opp, before: res.before, after: res.after, delta: res.after - res.before, minutes: 20 + Math.floor(R() * 30), source: 'manual' });
      });
      A.snapshot(ts);
    }

    // qualifying laps: topic laps getting faster, exam pace improving, card sprints
    const alg = find(cs, 'Algorithms');
    [91.2, 88.9, 90.1, 87.4, 86.6, 85.1, 84.0, 83.9, 86.3, 84.3].forEach((sec, i, arr) => {
      const wrong = Math.max(0, 5 - Math.round(i / 2));
      const raw = (sec - wrong * 5) * 1000;
      const ts = now - (arr.length - 1 - i) * 7 * A.DAY - 3600000;
      st.qualis.push({ id: A.uid(), ts, mode: 'topic', subjectId: 'cs', topicId: alg.id, label: alg.name, time: raw, wrong, total: raw + wrong * 5000 });
    });
    const intg = find(maths, '1.8.4');
    [88, 80, 76, 72.4].forEach((sec, i, arr) => {
      const ts = now - (arr.length - 1 - i) * 9 * A.DAY - 7200000;
      st.qualis.push({ id: A.uid(), ts, mode: 'topic', subjectId: 'maths', topicId: intg.id, label: intg.name, time: sec * 1000 - 10000, wrong: 2, total: sec * 1000 });
    });
    [1.9, 1.7, 1.6, 1.45, 1.35, 1.25].forEach((mpm, i, arr) => {
      const ts = now - (arr.length - 1 - i) * 7 * A.DAY - 5400000;
      st.qualis.push({ id: A.uid(), ts, mode: 'exam', subjectId: 'maths', topicId: intg.id, label: 'Past paper question', marks: 8, scored: 5 + Math.round(i / 2), time: 8 * mpm * 60000, wrong: 0, total: 8 * mpm * 60000 });
    });
    [212, 205, 196, 192].forEach((sec, i, arr) => {
      st.qualis.push({ id: A.uid(), ts: now - (arr.length - 1 - i) * 5 * A.DAY - 1800000, mode: 'cards', subjectId: null, topicId: '', label: 'Card sprint', time: sec * 1000 - 8000, wrong: 4, total: sec * 1000 });
    });

    // flashcards
    const mk = (subjectId, topic, type, front, back, points, due, ivl, reps) => st.cards.push({ id: A.uid(), subjectId, topicId: topic ? topic.id : '', type, front, back: back || '', points: points || [], created: now - 20 * A.DAY, due, ivl, ease: 2.5, reps, lapses: 0 });
    const past = (h) => now - h * 3600000, fut = (d) => now + d * A.DAY;
    mk('maths', find(maths, '1.7.3'), 'basic', 'State the product rule.', 'd/dx (uv) = u dv/dx + v du/dx', [], past(5), 6, 3);
    mk('maths', find(maths, '1.8.4'), 'basic', 'State the formula for integration by parts.', 'Integral of u (dv/dx) dx = uv minus integral of v (du/dx) dx', [], past(30), 6, 3);
    mk('maths', find(maths, '1.5.5'), 'basic', 'Write sin 2A in terms of A.', 'sin 2A = 2 sin A cos A', [], past(2), 1, 1);
    mk('maths', find(maths, '1.5.5'), 'basic', 'Write cos 2A in its three forms.', 'cos 2A = cos^2 A - sin^2 A = 2cos^2 A - 1 = 1 - 2 sin^2 A', [], fut(2), 6, 2);
    mk('maths', find(maths, '1.4.3'), 'basic', 'Sum of the first n terms of an arithmetic series.', 'S(n) = n/2 [2a + (n - 1)d]', [], past(8), 3, 2);
    mk('maths', find(maths, '1.2.9'), 'basic', 'What is the derivative of ln x?', '1/x', [], fut(5), 10, 4);
    mk('cs', find(cs, 'Sorting algorithms'), 'scheme', 'Describe how a merge sort works. (4 marks)', '', ['Split the list into halves repeatedly until each sublist has one item', 'Compare the first items of two sorted sublists', 'Merge them into one sorted list, repeating until everything is merged', 'Time complexity is O(n log n)'], past(3), 1, 1);
    mk('cs', find(cs, 'Searching algorithms'), 'scheme', 'Describe how a binary search works. (4 marks)', '', ['The list must already be sorted', 'Compare the target with the middle item', 'Discard the half that cannot contain the target', 'Repeat until the item is found or no items remain'], past(1), 0, 0);
    mk('cs', find(cs, 'Graph and path algorithms'), 'scheme', "Describe Dijkstra's algorithm. (5 marks)", '', ['Set the start node distance to 0 and all others to infinity', 'Visit the unvisited node with the smallest distance', 'Update the distance of each neighbour if a shorter path is found', 'Mark the visited node as complete', 'Repeat until the destination is visited'], past(10), 3, 2);
    mk('cs', find(cs, 'Stacks and queues'), 'scheme', 'State two differences between a stack and a queue. (2 marks)', '', ['A stack is last in, first out (LIFO)', 'A queue is first in, first out (FIFO)'], fut(3), 6, 2);
    mk('cs', find(cs, 'Boolean logic'), 'basic', "State De Morgan's laws.", 'NOT (A AND B) = (NOT A) OR (NOT B). NOT (A OR B) = (NOT A) AND (NOT B).', [], past(6), 3, 2);
    mk('cs', find(cs, 'Boolean logic'), 'basic', 'What is the output of a NAND gate when both inputs are 1?', '0', [], fut(1), 3, 2);
    mk('econ', find(econ, 'Elasticity'), 'basic', 'Define price elasticity of demand.', 'The responsiveness of quantity demanded to a change in price: % change in quantity demanded divided by % change in price.', [], past(48), 6, 3);
    mk('econ', find(econ, 'Market failure'), 'basic', 'Define market failure.', 'When the free market leads to an inefficient allocation of resources.', [], past(400), 6, 3);
    mk('econ', find(econ, 'Market failure'), 'basic', 'Give two examples of positive externalities.', 'Education and vaccinations.', [], past(300), 3, 2);
    mk('econ', find(econ, 'Economic methodology'), 'basic', 'Define opportunity cost.', 'The next best alternative given up when a choice is made.', [], past(60), 6, 3);

    st.questions = A.demoQuestions();
    for (let d = 0; d < 12; d++) {
      const sid = ['maths', 'cs', 'econ'][d % 3], sub = subs[sid], tp = plan[sid][d % plan[sid].length];
      if (!tp || (sid === 'econ' && d < 22 && d > 0 && false)) continue;
      const ms = (25 + Math.floor(R() * 50)) * 60000;
      st.studies.push({ id: A.uid(), ts: now - d * A.DAY - 3600000, subjectId: sid, topicId: tp.id, tyre: 'medium', ms, laps: Math.floor(ms / 225000), fastest: 83 + R() * 3 });
    }
    A.snapshot(now);
    A.save();
  };
})();
