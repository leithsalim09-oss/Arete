/* Rating engine. Glicko-1: an Elo variant that also tracks how SURE it is about your rating.
   - Your rating moves when you beat or lose to questions of a given difficulty.
   - If you stop revising a topic, the uncertainty (RD) grows, and after two weeks the rating itself slowly rusts. */
(function () {
  const A = window.A;
  const Q = Math.LN10 / 400;
  const g = (rd) => 1 / Math.sqrt(1 + (3 * Q * Q * rd * rd) / (Math.PI * Math.PI));
  const E = (r, rj, rdj) => 1 / (1 + Math.pow(10, (-g(rdj) * (r - rj)) / 400));

  A.START_R = 1200;
  // how much a question counts, by its marks: 4 marks = 1, a 1 mark question about 0.6, a 9 mark one 1.5 (capped at 1.8)
  A.markW = (marks) => A.clamp(Math.sqrt(Math.max(1, marks || 1) / 4), 0.6, 1.8);
  A.START_RD = 350;
  A.MIN_RD = 40;

  // chance (0 to 1) of getting a question of rating `opp` right at rating `r`
  A.expected = (r, opp) => E(r, opp, 40);

  // uncertainty grows with idle days, capped at the starting value
  A.grow = (rd, days) => Math.min(A.START_RD, Math.sqrt(rd * rd + 1200 * Math.max(0, days)));

  // after 14 idle days a rating loses 0.6 points a day, to a maximum of 100
  A.rust = (days) => Math.min(100, Math.max(0, days - 14) * 0.6);

  // games: [{opp, score}] where score is 1 for a right answer and 0 for a wrong one
  A.glicko = (r, rd, games) => {
    if (!games.length) return { r, rd };
    let sumG2 = 0, sum = 0;
    const raw = [];
    games.forEach((m) => {
      // w: below 1 for a question seen very recently, and scaled by marks (A.markW), so a 9 mark question counts for more than a 2 mark one
      const rdj = m.rd || 40, gj = g(rdj), e = E(r, m.opp, rdj), w = m.w == null ? 1 : m.w;
      sumG2 += w * gj * gj * e * (1 - e);
      sum += w * gj * (m.score - e);
      raw.push(w * gj * (m.score - e));
    });
    const d2 = 1 / (Q * Q * sumG2);
    const denom = 1 / (rd * rd) + 1 / d2;
    // When the rating is very unsure, the raw formula can swing by thousands of points on one
    // lucky session. Cap a single update: about +/-225 for a brand new topic, +/-55 for a settled one.
    const limit = 40 + 0.6 * (rd - A.MIN_RD);
    const move = A.clamp((Q / denom) * sum, -limit, limit);
    // each question's share of the move, so a result can show what every question did to the rating.
    // A hard question right gives a big share (you were not expected to get it), an easy one dropped takes a big share.
    const parts = raw.map((x) => (sum ? (move * x) / sum : 0));
    return { r: r + move, rd: Math.max(A.MIN_RD, Math.sqrt(1 / denom)), parts };
  };

  // a topic's state as it is right now (rating after rust, uncertainty after idle time)
  A.eff = (s, now) => {
    if (!s.last) return { r: s.r, rd: s.rd, days: 0, rust: 0 };
    const days = Math.max(0, (now - s.last) / A.DAY);
    const rust = A.rust(days);
    return { r: s.r - rust, rd: A.grow(s.rd, days), days, rust };
  };

  A.rank = (r) => {
    let idx = 0;
    A.RANKS.forEach((x, i) => { if (r >= x.min) idx = i; });
    return { idx, name: A.RANKS[idx].name, car: A.RANKS[idx].car, min: A.RANKS[idx].min, next: A.RANKS[idx + 1] || null };
  };

  A.gradeFor = (r) => {
    for (let i = 0; i < A.GRADES.length; i++) if (r >= A.GRADES[i][1]) return A.GRADES[i][0];
    return 'U';
  };
  A.gradeMin = (grade) => {
    const f = A.GRADES.find((x) => x[0] === grade);
    return f ? f[1] : 1700;
  };
})();
