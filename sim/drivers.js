/* The drivers, their teams and ratings, copied from the live app's roster.js, and the race they give you.
   Qualifying: one question a session. The slowest six go out in Q1 and again in Q2, and dropped marks add seconds.
   Race: each car has its own steady pace, keeps its place on the grid at the start, and drops marks on each question that turn into time when the paper is marked.
   Everything a car does is worked out once from its rating and the paper, so it never changes under you. */
(function () {
  const TEAM = { bell: ['Bell Curve Racing', '#6FA8FF'], basel: ['Basel Problem Racing', '#9B8CFF'], prin: ['Principia Motorsport', '#E8C170'], enig: ['Enigma Engineering', '#7FD4B5'], path: ['Shortest Path Racing', '#4FD1C5'], hand: ['Invisible Hand Racing', '#C6A15B'], spirit: ['Animal Spirits', '#F08A8A'], note: ['Notebook Racing', '#B0B7C3'], pct: ['Ten Billion Percent', '#8FE06A'], marvel: ['Marvel Racing', '#FF6B6F'], arete: ['Areté Motorsport', '#F7D6CF'] };
  // name, team, talent, consistency, how much of it goes to Maths, Computer Science and Economics, shift in Q1, Q2 and Q3
  const LIST = [['Gauss', 'bell', 10, 9, 1, 0.3, 0.25], ['Noether', 'bell', 9, 9, 1, 0.3, 0.2], ['Euler', 'basel', 10, 10, 1, 0.35, 0.2], ['J. Bernoulli', 'basel', 8, 8, 1, 0.25, 0.35], ['Newton', 'prin', 10, 6, 1, 0.25, 0.4, [-60, 0, 50]], ['Ramanujan', 'prin', 9, 4, 1, 0.2, 0.1], ['Lovelace', 'enig', 8, 8, 0.6, 1, 0.2], ['Turing', 'enig', 9, 6, 0.8, 1, 0.2], ['Hopper', 'path', 8, 8, 0.4, 1, 0.15], ['Dijkstra', 'path', 8, 10, 0.5, 1, 0.1], ['Adam Smith', 'hand', 10, 9, 0.2, 0.1, 1], ['Ricardo', 'hand', 8, 7, 0.35, 0.1, 1], ['Keynes', 'spirit', 9, 6, 0.5, 0.1, 0.95, [-20, 0, 40]], ['Friedman', 'spirit', 8, 8, 0.4, 0.1, 1], ['L', 'note', 9, 10, 0.5, 0.6, 0.5], ['Light', 'note', 9, 7, 0.5, 0.4, 0.6, [-40, 0, 50]], ['Senku', 'pct', 10, 9, 0.8, 0.8, 0.3], ['Rick', 'pct', 10, 1, 0.8, 0.8, 0.4], ['Tony Stark', 'marvel', 9, 6, 0.7, 0.9, 0.6], ['Reed Richards', 'marvel', 10, 10, 0.9, 0.8, 0.5, [-50, 0, 0]]];
  const E = (r, q) => 1 / (1 + Math.pow(10, (q - r) / 400)), hash = (s) => { let h = 7; for (const c of String(s)) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h; };
  const rng = (seed) => { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
  const bell = (rnd) => Math.sqrt(-2 * Math.log(Math.max(1e-9, rnd()))) * Math.cos(2 * Math.PI * rnd());
  const DROP = { quali: 90 }; // seconds for a dropped mark in qualifying, as in the live app

  /* the 21 other cars for one paper. level: the rating of its grade */
  const field = (key, sid, level) => {
    const at = { maths: 4, cs: 5, econ: 6 }[sid], rnd = rng(hash(key));
    const cars = LIST.map((d) => { let r = 740 + d[2] * (0.4 + 0.6 * d[at]) * 130 + bell(rnd) * (11 - d[3]) * 14; if (d[0] === 'Rick') { const m = rnd(); r += m < 0.3 ? 150 : m > 0.7 ? -350 : 0; } return { name: d[0], team: TEAM[d[1]][0], c: TEAM[d[1]][1], r, cons: d[3], seg: d[7] || [0, 0, 0] }; });
    cars.push({ name: 'You, last month', team: TEAM.arete[0], c: TEAM.arete[1], r: level - 60, cons: 7, seg: [0, 0, 0] });
    cars.forEach((c, k) => { c.k = k; const e = E(c.r, level); c.share = Math.max(0.2, Math.min(0.97, 0.38 + 0.5 * e + bell(rnd) * (0.02 + (10 - c.cons) * 0.006))); c.pace = 0.9 + 0.2 * (1 - e) + bell(rnd) * 0.025; c.wave = rnd() * 6.3; });
    return cars;
  };
  /* one car's qualifying lap: the same sum as the live app */
  const lap = (key, c, q, seg, par) => { const rnd = rng(hash(key + c.name + seg + q.id)), e = E(c.r + c.seg[seg] + bell(rnd) * (11 - c.cons) * 6, q.r), t = par * (0.45 + 0.9 * Math.pow(1 - e, 1.2)) * Math.exp(bell(rnd) * (0.03 + (10 - c.cons) * 0.012)), miss = q.m * 0.8 * Math.pow(1 - e, 1.6), lost = Math.min(q.m, Math.floor(miss) + (rnd() < miss % 1 ? 1 : 0)); return t + lost * DROP.quali + (lost >= q.m ? par : 0); };
  /* the marks each car drops on each question: more on the later, harder ones, and adding up to its share */
  const drops = (key, c, units, marks) => { const rnd = rng(hash(key + c.name)), w = units.map((u, i) => u.m * (0.5 + i / units.length) * (0.4 + 1.2 * rnd())), all = w.reduce((a, x) => a + x, 0), lost = marks * (1 - c.share); let owed = 0; return units.map((u, i) => { owed += w[i] / all * lost; const d = Math.max(0, Math.min(u.m, Math.round(owed))); owed -= d; return d; }); };
  window.GRIDS = { TEAM, field, lap, drops, DROP, CUT: [16, 10, 0], CARS: [22, 16, 10], LEVEL: [1450, 1650, 1850], POINTS: [50, 36, 30, 24, 20, 16, 12, 8, 4, 2] };
})();
