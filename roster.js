/* The grid: 20 rival drivers in 10 teams, plus you and your past-self ghost, 22 cars in all.
   Every driver has a talent and a focus per subject. Rating in a subject comes from both, so a genius who never studied
   Economics is good at it, but rarely beats Adam Smith. Lap times come from that rating against the question's own rating. */
(function () {
  const A = window.A;
  A.FIELD_OFFSET = -260;
  A.CARS = 22;
  A.CUTS = [16, 10, 0];
  A.SEG_CARS = [22, 16, 10];
  A.SEG_Q = [1450, 1650, 1850]; // the difficulty a question should have in Q1, Q2 and Q3

  A.TEAMS = {
    bell: ['Bell Curve Racing', '#6FA8FF', 'Gauss and Noether. The normal distribution is named after Gauss.'],
    basel: ['Basel Problem Racing', '#9B8CFF', 'Euler and Bernoulli. Named after the sum Euler solved.'],
    prin: ['Principia Motorsport', '#E8C170', 'Newton and Ramanujan. Calculus and wild intuition.'],
    enig: ['Enigma Engineering', '#7FD4B5', 'Lovelace and Turing. First programs, first machines.'],
    path: ['Shortest Path Racing', '#4FD1C5', 'Hopper and Dijkstra. Compilers and the shortest route.'],
    hand: ['Invisible Hand Racing', '#C6A15B', 'Adam Smith and Ricardo. Markets and trade.'],
    spirit: ['Animal Spirits', '#F08A8A', 'Keynes and Friedman. The two macro schools.'],
    note: ['Notebook Racing', '#B0B7C3', 'L and Light. Two minds, one notebook.'],
    pct: ['Ten Billion Percent', '#8FE06A', 'Senku and Rick. Science and chaos.'],
    marvel: ['Marvel Racing', '#FF6B6F', 'Tony Stark and Reed Richards. The geniuses of the Marvel universe.'],
    arete: ['Areté Motorsport', '#F7D6CF', 'You and your past self.']
  };

  // id, name, team, talent, pace, accuracy, consistency, focus {maths, cs, econ}, quirk, rating shift in Q1/Q2/Q3, moods
  const row = (id, name, team, T, pace, acc, cons, m, c, e, quirk, seg, moods) => ({ id, name, team, T, pace, acc, cons, f: { maths: m, cs: c, econ: e }, quirk, seg: seg || [0, 0, 0], moods });
  A.DRIVERS = [
    row('gauss', 'Gauss', 'bell', 10, 10, 10, 9, 1, 0.3, 0.25, 'The benchmark. Rarely loses.'),
    row('noether', 'Noether', 'bell', 9, 8, 10, 9, 1, 0.3, 0.2, 'Rigour. Almost never drops a mark.'),
    row('euler', 'Euler', 'basel', 10, 10, 9, 10, 1, 0.35, 0.2, 'Relentless. No bad weekends.'),
    row('bernoulli', 'J. Bernoulli', 'basel', 8, 8, 8, 8, 1, 0.25, 0.35, 'Steady points, week after week.'),
    row('newton', 'Newton', 'prin', 10, 10, 9, 6, 1, 0.25, 0.4, 'Grumpy in Q1, peaks in Q3.', [-60, 0, 50]),
    row('ramanujan', 'Ramanujan', 'prin', 9, 9, 6, 4, 1, 0.2, 0.1, 'Brilliant intuition, skips steps. Pole or out.'),
    row('lovelace', 'Lovelace', 'enig', 8, 8, 8, 8, 0.6, 1, 0.2, 'Sees the whole lap early.'),
    row('turing', 'Turing', 'enig', 9, 9, 9, 6, 0.8, 1, 0.2, 'Fast, and sometimes just disappears.'),
    row('hopper', 'Hopper', 'path', 8, 8, 9, 8, 0.4, 1, 0.15, 'The cleanest driver on the grid.'),
    row('dijkstra', 'Dijkstra', 'path', 8, 7, 10, 10, 0.5, 1, 0.1, 'Slow but never wrong.'),
    row('smith', 'Adam Smith', 'hand', 10, 7, 9, 9, 0.2, 0.1, 1, 'Quiet, consistent, unbeatable in Economics.'),
    row('ricardo', 'Ricardo', 'hand', 8, 8, 8, 7, 0.35, 0.1, 1, 'Wins when conditions suit him.'),
    row('keynes', 'Keynes', 'spirit', 9, 9, 8, 6, 0.5, 0.1, 0.95, 'Dominates when it gets hard.', [-20, 0, 40]),
    row('friedman', 'Friedman', 'spirit', 8, 9, 8, 8, 0.4, 0.1, 1, 'Aggressive and reliable.'),
    row('l', 'L', 'note', 9, 8, 10, 10, 0.5, 0.6, 0.5, 'Cold, precise, never off.'),
    row('light', 'Light', 'note', 9, 9, 8, 7, 0.5, 0.4, 0.6, 'Gets faster as the weekend goes on.', [-40, 0, 50]),
    row('senku', 'Senku', 'pct', 10, 9, 10, 9, 0.8, 0.8, 0.3, 'Ten billion percent.'),
    row('rick', 'Rick', 'pct', 10, 10, 5, 1, 0.8, 0.8, 0.4, 'The smartest here. Drunk or bored. Pole or P20.', [0, 0, 0], { sober: 30, bored: 40 }),
    row('stark', 'Tony Stark', 'marvel', 9, 9, 7, 6, 0.7, 0.9, 0.6, 'Fast, and a bit careless.'),
    row('reed', 'Reed Richards', 'marvel', 10, 8, 10, 10, 0.9, 0.8, 0.5, 'The most reliable. Slow to start.', [-50, 0, 0])
  ];
  const BY = {}; A.DRIVERS.forEach((d) => { BY[d.id] = d; }); A.driverById = (id) => BY[id];

  A.driverRating = (d, subjectId) => Math.round(1000 + d.T * (0.4 + 0.6 * (d.f[subjectId] != null ? d.f[subjectId] : 0.3)) * 130 + A.FIELD_OFFSET);
  const E = (r, q) => 1 / (1 + Math.pow(10, (q - r) / 400));
  const rngOf = (seed) => (A.rng ? A.rng(seed >>> 0) : (() => { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })());
  const gauss = (rnd) => { const u = Math.max(1e-9, rnd()), v = rnd(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
  const hash = (s) => { let h = 0; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; };

  // the form every car arrives in this weekend, fixed by the seed so the board never changes under you
  A.rollWeekend = (subjectId, userRating, seed) => {
    const rnd = rngOf(hash(String(seed))), cars = [];
    A.DRIVERS.forEach((d) => {
      let r = A.driverRating(d, subjectId) + gauss(rnd) * (11 - d.cons) * 18, mood = '';
      if (d.moods) { const roll = rnd() * 100; if (roll < d.moods.sober) { mood = 'sober'; r += 150; } else if (roll < d.moods.sober + d.moods.bored) mood = 'bored'; else { mood = 'hammered'; r -= 350; } }
      cars.push({ id: d.id, name: d.name, team: d.team, r, cons: d.cons, seg: d.seg, mood });
    });
    cars.push({ id: 'ghost', name: 'You, last month', team: 'arete', r: (userRating || 1500) - 60, cons: 7, seg: [0, 0, 0], mood: '' });
    return { seed: String(seed), cars };
  };

  // one car's time over a set of questions, in seconds, penalties included
  A.carLap = (weekend, car, qs, seg, penExam, penMcq, par) => {
    const rnd = rngOf(hash(weekend.seed + car.id + seg + qs.map((q) => q.id).join('')));
    let t = 0, pen = 0;
    qs.forEach((q) => {
      const mcq = A.fmtOf(q) === 'mcq', marks = A.qMarks(q), p = par ? par(q) : (mcq ? 50 : marks * 72);
      const r = car.r + (car.seg[seg] || 0) + gauss(rnd) * (11 - car.cons) * 6, e = E(r, A.qRating(q));
      t += p * (0.45 + 0.9 * Math.pow(1 - e, 1.2)) * Math.exp(gauss(rnd) * (0.03 + (10 - car.cons) * 0.012));
      const miss = marks * 0.8 * Math.pow(1 - e, 1.6), whole = Math.floor(miss);
      const lost = Math.min(marks, whole + (rnd() < miss - whole ? 1 : 0));
      pen += lost * (mcq ? penMcq : penExam) + (!mcq && lost >= marks ? p : 0); // a blank exam question also costs its par, as it does for you
    });
    return t + pen;
  };
  A.fieldLaps = (weekend, ids, qs, seg, penExam, penMcq, par) => weekend.cars.filter((c) => ids.indexOf(c.id) >= 0).map((c) => ({ id: c.id, name: c.name, team: c.team, mood: c.mood, t: A.carLap(weekend, c, qs, seg, penExam, penMcq, par) }));
})();
