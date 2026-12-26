/* All the app's data lives in one object, saved to the browser (localStorage).
   Everything the screens show is worked out from it by the functions below. */
(function () {
  const A = window.A;
  const KEY = 'ascent.v1';

  A.blank = () => ({
    v: 1, created: Date.now(), name: 'You', onboarded: false, theme: { acc: 0, surf: 0 },
    subjects: A.defaultSubjects(), ratings: {}, matches: [], qualis: [], cards: [], snaps: [], activity: [], questions: [], studies: [],
    active: null, activeQ: null, exams: [], resultsDate: '', notes: [], prefs: { extra: 0, pen: 90 }, ranked: [], papers: [], sprints: [], qfeedback: []
  });

  /* ---------- upgrades to saved data. Each one is safe to run again. See docs/data-format.md ---------- */
  // Dec 2026: Economics "Fiscal and supply-side policies" became two topics. The old id stays on "Fiscal policy",
  // so its rating, history, questions and cards keep working. "Supply-side policies" is added after it, starts from
  // the same rating, and takes the questions and cards that are clearly about supply-side policy.
  const OLD_FISCAL = 'e-fiscal-and-supply-side-policies', SUPPLY = 'e-supply-side-policies';
  const SUPPLY_RE = /supply[\s-]*side|\blras\b|long[\s-]*run aggregate supply|privati[sz]|deregulat/i;
  const FISCAL_RE = /fiscal|budget|taxation|government spending|deficit|national debt|multiplier/i;
  const splitFiscal = (st) => {
    const econ = (st.subjects || []).find((s) => s.id === 'econ');
    if (!econ || !econ.topics) return false;
    const i = econ.topics.findIndex((t) => t.id === OLD_FISCAL);
    if (i < 0 || econ.topics.some((t) => t.id === SUPPLY)) return false;
    const old = econ.topics[i];
    if (old.name === 'Fiscal and supply-side policies') old.name = 'Fiscal policy';
    econ.topics.splice(i + 1, 0, { id: SUPPLY, name: 'Supply-side policies', group: old.group || 'Macroeconomics' });
    const r = st.ratings && st.ratings[OLD_FISCAL];
    if (r && !st.ratings[SUPPLY]) st.ratings[SUPPLY] = JSON.parse(JSON.stringify(r));
    const isSupply = (parts) => { const t = parts.filter(Boolean).join(' '); return SUPPLY_RE.test(t) && !FISCAL_RE.test(t); };
    (st.questions || []).forEach((q) => { if (q.topicId === OLD_FISCAL && isSupply([q.q, q.subtopic, q.explanation].concat(q.options || []))) q.topicId = SUPPLY; });
    (st.cards || []).forEach((c) => { if (c.topicId === OLD_FISCAL && isSupply([c.front, c.back, c.deck].concat(c.tags || []))) c.topicId = SUPPLY; });
    return true;
  };
  // Dec 2026: Year 2 binomial expansion (any rational n: negative and fractional powers, validity, partial fractions)
  // was filed under 1.4.0 with Year 1, so a 1.4.0 lap was almost all Year 1. It is now its own topic, 1.4.6, with its
  // own rating (starting fresh). Once, 1.4.0 questions and cards that are clearly Year 2 move to it, and the built-in
  // Year 2 questions (A.SEEDS in seeds.js) are added. 1.4.0 keeps its id, name and rating. See docs/data-format.md.
  const BIN1 = 'm-1-4-0-binomial-expansion', BIN2 = 'm-1-4-6-binomial-expansion-rational-n', BIN2_NAME = '1.4.6 Binomial expansion, rational n';
  // a negative or fractional power, a root or reciprocal of a bracket with x in it, a validity condition, or partial fractions
  const YEAR2_RE = /\^ ?\(? ?-|\^ ?\(? ?\d+ ?\/ ?\d|sqrt ?\([^)]*x|cube root|\d ?\/ ?\(\d* ?[+-]? ?\d*x|\bvalid|\|x\| ?<|partial fraction|rational (power|index|n|value)|any rational|(negative|fractional) (power|index|indices|integer power)|non-integer/i;
  A.isYear2Binomial = (parts) => YEAR2_RE.test(parts.filter(Boolean).join(' '));
  const splitBinomial = (st) => {
    const maths = (st.subjects || []).find((s) => s.id === 'maths');
    if (!maths || !maths.topics || !maths.topics.some((t) => t.id === BIN1)) return false;
    let changed = false;
    if (!maths.topics.some((t) => t.id === BIN2)) {
      // after the last 1.4.x topic, so it sits with Sequences and series
      let at = -1; maths.topics.forEach((t, i) => { if (/^1\.4\./.test(t.name)) at = i; });
      const g = maths.topics.find((t) => t.id === BIN1).group || 'Sequences and series';
      maths.topics.splice(at + 1, 0, { id: BIN2, name: BIN2_NAME, group: g });
      changed = true;
    }
    if (!st.binSplit1) {
      st.binSplit1 = 1; changed = true;
      (st.questions || []).concat(st.shelvedQuestions || []).forEach((q) => {
        if (q.topicId !== BIN1) return;
        if (q.subtopic === 'Fractional and negative powers' || A.isYear2Binomial([q.q, q.explanation, q.detail].concat((q.parts || []).map((p) => p.q)))) q.topicId = BIN2;
      });
      (st.cards || []).forEach((c) => { if (c.topicId === BIN1 && A.isYear2Binomial([c.front, c.back])) c.topicId = BIN2; });
    }
    // the built-in Year 2 questions, once, skipping any whose text is already in the bank
    if (!st.binSeed1 && A.SEEDS && A.buildQuestion) {
      st.binSeed1 = 1; changed = true;
      const prev = A.state; A.state = st;
      try {
        const have = {}; (st.questions || []).forEach((q) => { have[String(q.q).trim()] = 1; });
        const add = (A.SEEDS.binomial2 || []).map((it) => A.buildQuestion(it)).filter((q) => q && typeof q === 'object' && q.topicId === BIN2 && !have[q.q.trim()]);
        st.questions = (st.questions || []).concat(add);
      } finally { A.state = prev; }
    }
    return changed;
  };
  // Dec 2026 (22 Dec): Maths "1.8.4 Substitution and parts" became two topics, at Leith's ask. The old id stays on
  // "1.8.4 Integration by substitution", so its rating, grade, history, papers and questions keep working. "1.8.7
  // Integration by parts" is added straight after it and starts as a copy of the old rating and grade (the history
  // was earned on both methods). Once, every saved 1.8.4 question and card that uses integration by parts moves to
  // 1.8.7, and that includes questions that use both methods (parts is nearly always the final, harder step).
  // Exams that listed 1.8.4 get 1.8.7 too. Pack questions name their own topic (tools/bankgen). See docs/data-format.md.
  const INT_SUB = 'm-1-8-4-substitution-and-parts', INT_PARTS = 'm-1-8-7-integration-by-parts';
  const INT_SUB_NAME = '1.8.4 Integration by substitution', INT_PARTS_NAME = '1.8.7 Integration by parts';
  A.INT_SPLIT = { sub: INT_SUB, parts: INT_PARTS };
  const PARTS_RE = /by parts|\bparts (twice|once|again)\b|tabular|reverse product|\buv ?-|uv minus|dv ?\/ ?dx ?=/i;
  // true when a question (its sub-topic, detail, text, parts and explanation) uses integration by parts. The mark scheme
  // is not read: substitution schemes often add "Alternative: parts with ...".
  A.usesParts = (it) => {
    const s = String((it && it.subtopic) || '') + ' ' + String((it && it.detail) || '');
    if (/\bparts\b/i.test(s)) return true;
    return PARTS_RE.test([it && it.q, it && it.explanation, it && it.front, it && it.back].concat(((it && it.parts) || []).map((p) => p && p.q)).filter(Boolean).join(' '));
  };
  // on import: an item sent to the old combined topic, or to "1.8.4" without saying substitution, goes to parts when it uses parts
  A.splitIntTopic = (sub, hint, tp, it) => {
    if (!tp || tp.id !== INT_SUB || !sub) return tp;
    if (/integration by substitution/.test(A.norm ? A.norm(hint) : String(hint).toLowerCase())) return tp;
    const p = sub.topics.find((t) => t.id === INT_PARTS);
    return p && A.usesParts(it) ? p : tp;
  };
  const splitIntegration = (st) => {
    const maths = (st.subjects || []).find((s) => s.id === 'maths');
    if (!maths || !maths.topics) return false;
    const i = maths.topics.findIndex((t) => t.id === INT_SUB);
    if (i < 0) return false;
    let changed = false;
    const old = maths.topics[i];
    if (old.name === '1.8.4 Substitution and parts') { old.name = INT_SUB_NAME; changed = true; }
    if (!maths.topics.some((t) => t.id === INT_PARTS)) { maths.topics.splice(i + 1, 0, { id: INT_PARTS, name: INT_PARTS_NAME, group: old.group || 'Integration' }); changed = true; }
    if (!st.intSplit1) {
      st.intSplit1 = 1; changed = true;
      st.ratings = st.ratings || {};
      const r = st.ratings[INT_SUB];
      if (r && !st.ratings[INT_PARTS]) st.ratings[INT_PARTS] = JSON.parse(JSON.stringify(r));
      const bk = st.ratingsBackup && st.ratingsBackup.ratings; // the 11 Dec reset's backup, so a restore keeps both topics
      if (bk && bk[INT_SUB] && !bk[INT_PARTS]) bk[INT_PARTS] = JSON.parse(JSON.stringify(bk[INT_SUB]));
      (st.questions || []).concat(st.shelvedQuestions || []).forEach((q) => { if (q.topicId === INT_SUB && !q.pack && A.usesParts(q)) q.topicId = INT_PARTS; });
      (st.cards || []).forEach((c) => { if (c.topicId === INT_SUB && A.usesParts(c)) c.topicId = INT_PARTS; });
      (st.exams || []).forEach((e) => {
        ['topicIds', 'priorityIds', 'order'].forEach((k) => { const a = e[k]; if (Array.isArray(a) && a.indexOf(INT_SUB) >= 0 && a.indexOf(INT_PARTS) < 0) a.splice(a.indexOf(INT_SUB) + 1, 0, INT_PARTS); });
      });
    }
    return changed;
  };
  // Dec 2026: Maths sub-topics are a few broad names per topic, so picking one in Qualifying gives a useful set.
  // Older questions often had a sub-topic named after the question itself ("Chain rule on sin(ln x)"). Those are
  // mapped onto the broad names by keyword: the sub-topic first, then the question text, else the topic's fallback.
  // "multi" is used when a sub-topic names more than one group (for example "Product and chain rule").
  // The list is also used on import, and in the prompt and docs (docs/question-format.md).
  const CTX = /context|model|salary|wage|pay rise|saving|invest|loan|ladder|stack|rows? of|seats|£|\bmetres?\b|\bkm\b|population|athlete|runner|training/;
  const PROOF = /\bprove|\bproof|derive|derivation|show that the sum/;
  A.SUBTOPICS = {
    // 1.4.0 is Year 1 only (positive whole n). Rational and negative n (Year 2) is its own topic, 1.4.6.
    '1.4.0': { fallback: 'Expansions and coefficients', groups: [
      ['Approximations', /approximat|estimat|\b\d\.\d{2,}\b/],
      ['Finding unknowns', /unknown|find (the value of |the values of )?(a|b|k|n|p|q)\b|given that the coefficient|find the constant/],
      ['Expansions and coefficients', /coefficient|term|expan|pascal|choose|ncr/]] },
    '1.4.6': { fallback: 'Expanding with rational n', groups: [
      ['With partial fractions', /partial fraction/],
      ['Approximations', /approximat|estimat|\b\d\.\d{2,}\b/],
      ['Finding unknowns', /unknown|find (the value of |the values of )?(a|b|k|n|p|q)\b|given that the coefficient|find the constant/],
      ['Validity', /valid|\|x\||range of values of x/],
      ['Expanding with rational n', /coefficient|term|expan|fraction|negative|rational/]] },
    '1.4.1': { fallback: 'nth term', groups: [
      ['Increasing, decreasing and periodic', /increas|decreas|periodic|period\b|order \d|monoton|converg|diverg|oscillat|limit/],
      ['Recurrence relations', /recurren|_\(?n ?\+ ?1|iterat|defined by/],
      ['nth term', /nth|n-th|general term|position/]] },
    '1.4.2': { fallback: 'Evaluating sums', groups: [
      ['Writing in sigma notation', /writ|express|notation for|in sigma|in the form/],
      ['Sigma with AP and GP', /arithmetic|geometric|\bap\b|\bgp\b|common (ratio|difference)/],
      ['Evaluating sums', /evaluat|sum|value|calculat/]] },
    '1.4.3': { fallback: 'nth term', groups: [
      ['Proving the sum formula', PROOF],
      ['Problems in context', CTX],
      ['Sum of terms', /\bsum|s_|total/],
      ['nth term', /nth|term|common difference/]] },
    '1.4.4': { fallback: 'nth term', groups: [
      ['Proving the sum formula', PROOF],
      ['Sum to infinity', /infinity|infinite|∞|converg|\|r\| ?</],
      ['Problems in context', CTX],
      ['Sum of terms', /\bsum|s_|total/],
      ['nth term', /nth|term|common ratio/]] },
    // fallback is Chain rule: a question here that names no rule is almost always a chain rule one ("Differentiate (3x+1)^-2").
    // "show that" is not a sign of a mixed question, so it is not in the Mixed list.
    '1.7.3': { fallback: 'Chain rule', multi: 'Mixed and proving', groups: [
      ['Mixed and proving', /mixed|\bprov|proof|combin|derive|derivation|all three/],
      ['Chain rule', /chain|composite|function of a function/],
      ['Product rule', /product/],
      ['Quotient rule', /quotient/]] },
    '1.7.4': { fallback: 'Mixed', multi: 'Mixed', groups: [
      ['Mixed', /mixed|combin/],
      ['Implicit differentiation', /implicit/],
      ['Parametric differentiation', /parametric|parameter/]] },
    // 1.8.4 and 1.8.7 were one topic until 22 Dec 2026 (splitIntegration above)
    '1.8.4': { fallback: 'Integration by substitution', multi: 'Mixed with other topics', groups: [
      ['Mixed with other topics', /mixed|combin|choos|partial fraction|binomial expansion/],
      ['Integration by substitution', /substitut|\bu ?=/]] },
    '1.8.7': { fallback: 'Integration by parts', multi: 'Mixed with other topics', groups: [
      ['Mixed with other topics', /mixed|combin|choos|substitut|trapezium/],
      ['Integration by parts', /by parts|\bparts\b|tabular|reverse product/]] },
    '1.9.3': { fallback: 'Using the rule', groups: [
      ['Working backwards', /backward|unknown (y )?values|values of a and b|show that a \+ ?2b/],
      ['Exact value and error', /exact (value|area)|percentage error/],
      ['In context', /context|river|canal|stream|channel|speed|distance travelled|meadow|lawn|field|pitch/],
      ['Over and underestimates', /overestimat|underestimat|over and under|accura|concav|convex|improv/],
      ['Using the rule', /trapezium|estimat|table|strip|ordinate/]] },
    '2.4.1': { fallback: 'Finding probabilities', groups: [
      ['Finding the mean or standard deviation', /unknown (mean|standard deviation|sd|variance)|find (the )?(value of )?(the )?(mean|μ|mu|σ|sigma|standard deviation)|mean and (the )?standard deviation/],
      ['Inverse normal', /inverse|percentile|percentage point|quartile|such that p\(/],
      ['Approximations and modelling', /approximat|model|suitab|assumption|binomial|continuity|symmetr/],
      ['Finding probabilities', /probab|p\(/]] }
  };
  const subCode = (name) => String(name || '').split(' ')[0];
  A.subtopicsFor = (topicName) => { const c = A.SUBTOPICS[subCode(topicName)]; if (!c) return null; const n = c.groups.map((g) => g[0]).filter((x, i, a) => a.indexOf(x) === i && x !== c.multi); return c.multi ? n.concat([c.multi]) : n; };
  // the broad sub-topic for a question on this topic, or the sub-topic unchanged when the topic has no list
  // Order: the sub-topic, then what the explanation, question text and mark scheme name together, then the fallback.
  // The mark scheme only counts for the named rules, not for Mixed ("combine the terms" is not a mixed question),
  // but a scheme with "Product rule" and "Chain rule" rows makes the question Mixed and proving.
  A.broadSubtopic = (topicName, subtopic, text, explanation, scheme) => {
    const c = A.SUBTOPICS[subCode(topicName)], s = String(subtopic || '').trim();
    if (!c) return s;
    const names = A.subtopicsFor(topicName), exact = names.find((n) => n.toLowerCase() === s.toLowerCase());
    if (exact) return exact;
    const pick = (t) => {
      t = String(t || '').toLowerCase();
      if (!t) return null;
      const hit = c.groups.filter((g) => g[1].test(t)).map((g) => g[0]).filter((n, i, a) => a.indexOf(n) === i);
      if (!hit.length) return null;
      return c.multi && hit.length > 1 ? c.multi : hit[0];
    };
    const fromS = pick(s);
    if (fromS) return fromS;
    if (!c.multi) return pick(explanation) || pick(text) || pick(scheme) || c.fallback;
    // topics with a Mixed group: add up every rule named anywhere, so two rules make it Mixed
    const words = (String(explanation || '') + ' ' + String(text || '')).toLowerCase(), sch = String(scheme || '').toLowerCase();
    const hit = c.groups.filter((g) => g[1].test(words) || (g[0] !== c.multi && sch && g[1].test(sch))).map((g) => g[0]).filter((n, i, a) => a.indexOf(n) === i);
    if (!hit.length) return c.fallback;
    return c.multi && hit.length > 1 ? c.multi : hit[0];
  };
  // every mark scheme row of a question (or of a pasted item) as one string, so the sub-topic can see which rules it uses
  A.schemeText = (q) => {
    const rows = (sc) => (Array.isArray(sc) ? sc.map((r) => (Array.isArray(r) ? r.join(' ') : String(r || ''))).join(' ') : '');
    return [rows(q && q.scheme)].concat(((q && q.parts) || []).map((p) => rows(p && p.scheme))).join(' ');
  };
  // the detailed sub-topic someone wrote ("Negative powers"), kept beside the broad one when it differs
  const DETAIL_FIX = { 'negative fractional powers': 'Negative powers' };
  A.subDetail = (broad, subtopic) => {
    let s = String(subtopic || '').trim();
    s = DETAIL_FIX[s.toLowerCase()] || s;
    return s && s.toLowerCase() !== String(broad || '').toLowerCase() ? s.slice(0, 80) : '';
  };
  const broadSubtopics = (st) => {
    const maths = (st.subjects || []).find((s) => s.id === 'maths');
    if (!maths || !maths.topics) return false;
    const names = {}; maths.topics.forEach((t) => { names[t.id] = t.name; });
    let changed = false;
    // Dec 2026 fix: chain rule questions with a detailed sub-topic ("Negative fractional powers") fell through to
    // "Mixed and proving". Once, look again at every 1.7.3 question filed there, using its detail, explanation and text.
    const refile = !st.subFix1733;
    if (refile) { st.subFix1733 = 1; changed = true; }
    // Second pass: that fix sent questions that use two rules (product and chain) to Chain rule, because only the
    // explanation and text were read. Once, look again at every 1.7.3 question with its mark scheme too.
    const refile2 = !st.subFix1733b;
    if (refile2) { st.subFix1733b = 1; changed = true; }
    (st.questions || []).forEach((q) => {
      if (q.subjectId !== 'maths' || !names[q.topicId]) return;
      if (q.detail && DETAIL_FIX[q.detail.toLowerCase()]) { q.detail = DETAIL_FIX[q.detail.toLowerCase()]; changed = true; }
      const is1733 = subCode(names[q.topicId]) === '1.7.3';
      const again = is1733 && ((refile && q.subtopic === 'Mixed and proving') || refile2);
      const b = A.broadSubtopic(names[q.topicId], again ? q.detail || '' : q.subtopic, q.q, q.explanation, A.schemeText(q));
      if (b !== (q.subtopic || '')) {
        const d = A.subDetail(b, q.subtopic);
        if (d && !q.detail && !again) q.detail = d;
        q.subtopic = b; changed = true;
      }
    });
    return changed;
  };
  // Dec 2026: the December assessment has only one short Normal distribution question (2.4.1), so long ones
  // (more than 6 marks) came out of the bank. Once per save: they move to shelvedQuestions, which Qualifying never
  // serves, so they can be put back after the test. Long questions added later are kept.
  const NORMAL_LONG = 6;
  const shelveLongNormal = (st) => {
    if (st.shelfNormal2412) return false;
    st.shelfNormal2412 = 1;
    const maths = (st.subjects || []).find((s) => s.id === 'maths');
    const t = maths && (maths.topics || []).find((x) => subCode(x.name) === '2.4.1');
    if (t && st.questions) {
      const long = st.questions.filter((q) => q.topicId === t.id && A.qMarks(q) > NORMAL_LONG);
      if (long.length) {
        st.shelvedQuestions = (st.shelvedQuestions || []).concat(long);
        st.questions = st.questions.filter((q) => long.indexOf(q) < 0);
      }
    }
    return true;
  };
  // Dec 2026: every question is now Skill (a drill, like a class test) or Exam style (like a real paper). Once, each
  // saved question without a style gets one from A.guessStyle (bank.js): Exam style if it has a source or clearly reads
  // like a real paper question, otherwise Skill. Questions that already have a style keep it. See docs/question-styles.md.
  const tagStyles = (st) => {
    if (st.styleTag1 || !A.guessStyle) return false;
    st.styleTag1 = 1;
    (st.questions || []).concat(st.shelvedQuestions || []).forEach((q) => { if (q.style !== 'exam' && q.style !== 'skill') q.style = A.guessStyle(q); });
    return true;
  };
  // Dec 2026: Normal laps and the old stopwatch laps were removed from Qualifying (only Ranked is left). A stopwatch lap
  // left running in activeQ is dropped, as it can no longer be finished. Saved laps in qualis are kept.
  // The Dec 2026 mock bank rebuild (docs/mock-bank/, Leith's go 17 Dec 2026): a rebuilt topic's old questions sent
  // by the connector move to shelvedQuestions once, like shelveLongNormal, so attempt history keeps them. The old
  // pack questions on these topics are simply no longer built (tools/bankgen/gen.py MOCK_TOPICS, keep in step).
  const MOCK_RETIRED = ['1.8.4', '1.2.6', '1.7.3', '1.8.2', '1.2.10', '1.7.2', '1.7.4', '1.5.6', '1.2.5', '1.3.1', '1.4.4', '1.5.0', '1.2.7', '1.6.1', '1.4.6', '1.5.8', '1.10.4', '1.7.0', '1.3.2', '1.5.5', '1.5.1', '1.2.8', '1.9.1', '1.2.9', '1.10.3', '1.6.3', '1.6.5', '1.4.1', '1.6.6', '1.9.2', '1.8.1', '1.2.2', '1.8.5', '1.4.3', '1.6.4', '1.9.0', '1.5.7', '1.4.5', '1.8.3', '1.4.2', '1.2.4', '1.7.1', '1.3.3', '1.2.3', '1.10.1', '1.5.2', '1.6.0', '1.3.0', '1.5.4', '1.2.0', '1.2.1', '1.6.2', '1.5.3', '1.4.0', '1.10.0', '1.10.2', '1.9.4', '1.1.0', '1.7.5', '1.8.6', '1.8.0'];
  // Parametric area (1.3.2) is not in the mock rebuild yet, so those questions stay out on the topic.
  const MOCK_KEEP = { '1.3.2': /area|integra|∫/i };
  const retireMockTopics = (st) => {
    const done = st.mockRetired || {}, todo = MOCK_RETIRED.filter((c) => !done[c]);
    if (!todo.length) return false;
    const maths = (st.subjects || []).find((s) => s.id === 'maths');
    todo.forEach((code) => {
      done[code] = Date.now();
      const t = maths && (maths.topics || []).find((x) => subCode(x.name) === code);
      if (!t || !st.questions) return;
      const keep = MOCK_KEEP[code], old = st.questions.filter((q) => q.topicId === t.id && !q.pack && !(keep && keep.test([q.subtopic, q.q].concat((q.parts || []).map((p) => p.q)).join(' '))));
      if (old.length) {
        st.shelvedQuestions = (st.shelvedQuestions || []).concat(old);
        st.questions = st.questions.filter((q) => old.indexOf(q) < 0);
      }
    });
    st.mockRetired = done;
    return true;
  };
  // The trapezium rule questions sent on 16 Dec 2026 came with an unfinished source label, and a few answers sat right on
  // a rounding boundary (the unrounded y values give the other last digit). Checked and put right on 25 Dec 2026.
  const TRAP_FIX = [
    ['x/(e^x - 1)', 'awrt 0.668', '0.668 or 0.669'], ['x sqrt(9 - x^2)', 'awrt 7.300', '7.300 or 7.301'],
    ['(x^2 + 1)^(1/3)', 'awrt 4.520', '4.520 or 4.521']];
  const fixTrapezium = (st) => {
    let changed = false;
    (st.questions || []).concat(st.shelvedQuestions || []).forEach((q) => {
      if (q.pack || !/^Edexcel trapezium rule \(real twin/.test(q.source || '') && !/trapezium rule/.test(q.q || '')) return;
      if (/^Edexcel trapezium rule \(real twin/.test(q.source || '')) { q.source = 'Spec 9.4 (trapezium rule)'; changed = true; }
      [q].concat(q.parts || []).forEach((p) => {
        if (p !== q && p.q.indexOf('resurfacing the flower bed') >= 0) { p.q = p.q.replace('resurfacing the flower bed', 'replanting the flower bed'); changed = true; }
        (p.scheme || []).forEach((r) => TRAP_FIX.forEach((f) => { if (Array.isArray(r) && r[1] === f[1] && q.q.indexOf(f[0]) >= 0) { r[1] = f[2]; changed = true; } }));
      });
    });
    return changed;
  };
  const dropOldLap = (st) => { if (!st.activeQ) return false; st.activeQ = null; return true; };
  // Built-in question packs (A.SEEDS.packs, files packs-*.js). They are NOT saved in the browser or the cloud:
  // thousands of questions would fill localStorage. They are added to st.questions in memory on every load,
  // marked q.pack, with a stable id "pk_<id>". Only what changed on a pack question (rating, times seen, a moved
  // topic...) is saved, in st.packState[id], and a deleted one is remembered in st.packDel[id]. See docs/data-format.md.
  A.packBase = {};
  // Economics practice by kind of question (Leith, 23 Dec 2026: "MCQ, 9, 15, 25"). Every 9, 15 or 25-mark part of a longer
  // Economics question (a 40-mark context or essay pair) is also its own question, with the same extracts: pack "econ-parts",
  // id pk_part_<question id>_<part label>, partOf the whole one. Rebuilt on every load like the packs, so only its progress is
  // saved. They are only served when a kind is asked for (A.paperPool kind), never in Qualifying, mocks or mixed papers.
  A.PART_KINDS = [9, 15, 25];
  const partQuestions = (st, ov, del) => {
    const add = [], have = {};
    (st.questions || []).forEach((q) => { if (q.partOf) have[q.id] = 1; });
    (st.questions || []).forEach((q) => {
      if (q.subjectId !== 'econ' || q.type !== 'exam' || q.partOf || !q.parts || q.parts.length < 2) return;
      q.parts.forEach((p) => {
        const m = (p.scheme || []).reduce((a, r) => a + (Number(r[0]) || 0), 0), id = 'pk_part_' + q.id + '_' + p.label;
        if (A.PART_KINDS.indexOf(m) < 0 || have[id] || del[id]) return;
        let base = A.packBase[id];
        if (!base) {
          base = A.packBase[id] = { id, subjectId: q.subjectId, topicId: q.topicId, subtopic: q.subtopic || '', type: 'exam', q: q.q, explanation: q.explanation || '', source: q.source || '', created: 0, n: 0, c: 0,
            r: m === 9 ? Math.min(q.r, 1880) : q.r, // a 9-marker on its own tops out at A: what makes a context A* is its 25
            parts: [JSON.parse(JSON.stringify(p))], marks: m, style: q.style, pack: 'econ-parts', partOf: q.id };
          if (q.diagram) base.diagram = q.diagram;
          Object.keys(base).forEach((k) => { if (base[k] === undefined) delete base[k]; });
        }
        add.push(Object.assign(JSON.parse(JSON.stringify(base)), ov[id] || {}));
      });
    });
    if (add.length) st.questions = st.questions.concat(add);
  };
  A.mergePacks = (st) => {
    if (!st || !A.SEEDS || !A.SEEDS.packs || !A.buildQuestion) return false;
    const prev = A.state; A.state = st;
    try {
      const ov = st.packState || {}, del = st.packDel || {}, have = {}, text = {};
      (st.questions || []).forEach((q) => { if (q.pack) have[q.id] = 1; else text[String(q.q).trim()] = 1; });
      const add = [];
      Object.keys(A.SEEDS.packs).forEach((name) => (A.SEEDS.packs[name] || []).forEach((it) => {
        const id = 'pk_' + it.id;
        if (have[id] || del[id]) return;
        let base = A.packBase[id];
        if (!base) {
          const q = A.buildQuestion(it);
          if (!q || typeof q !== 'object') return;
          q.id = id; q.pack = name; q.created = 0;
          base = A.packBase[id] = q;
        }
        if (text[base.q.trim()]) return;
        add.push(Object.assign(JSON.parse(JSON.stringify(base)), ov[id] || {}));
      }));
      if (add.length) st.questions = (st.questions || []).concat(add);
      partQuestions(st, ov, del);
      return false; // nothing to save: packs are rebuilt on every load
    } finally { A.state = prev; }
  };
  // the state as it should be saved: pack questions taken out, only their changes kept
  A.persistable = (st) => {
    if (!st || !(st.questions || []).some((q) => q.pack)) return st;
    const ov = {}, present = {};
    const qs = st.questions.filter((q) => {
      if (!q.pack) return true;
      const b = A.packBase[q.id];
      if (!b) return true;
      present[q.id] = 1;
      const d = {}; let any = false;
      Object.keys(q).forEach((k) => { if (JSON.stringify(q[k]) !== JSON.stringify(b[k])) { d[k] = q[k]; any = true; } });
      if (any) ov[q.id] = d;
      return false;
    });
    const del = Object.assign({}, st.packDel || {});
    Object.keys(A.packBase).forEach((id) => { if (!present[id]) del[id] = 1; });
    return Object.assign({}, st, { questions: qs, packState: ov, packDel: del });
  };
  // Leith asked to clear the old cards and start fresh (8 December 2026): every card, its review history and the card
  // images go, once. Cards made before that moment never come back, even from a device that has not updated yet.
  A.CARDS_RESET_AT = Date.parse('2026-12-08T15:00:00Z');
  const resetCards = (st) => {
    if (!st.cardsResetAt) {
      st.cards = []; st.revlog = []; st.media = {}; st.cardsResetAt = A.CARDS_RESET_AT;
      return true;
    }
    const before = (st.cards || []).length;
    st.cards = (st.cards || []).filter((c) => (c.created || 0) >= st.cardsResetAt);
    if (st.cards.length !== before) { const ids = new Set(st.cards.map((c) => c.id)); st.revlog = (st.revlog || []).filter((r) => ids.has(r.c)); return true; }
    return false;
  };
  // One-time reset (Leith, 2026-12-11): topic ratings, topic grades and promotion progress all live in state.ratings, so every topic
  // goes back to unrated. The old values are kept, unseen, in state.ratingsBackup ({ at, ratings }) so they can be put back.
  // Cards, questions, papers, qualifying results and championship points are not touched.
  const resetRatings1 = (st) => {
    if (st.ratingsReset1) return false;
    st.ratingsReset1 = Date.now();
    if (st.ratings && Object.keys(st.ratings).length) { st.ratingsBackup = { at: st.ratingsReset1, ratings: st.ratings }; st.ratings = {}; }
    return true;
  };
  A.upgrade = (st) => { if (st) { resetCards(st); splitFiscal(st); splitBinomial(st); splitIntegration(st); broadSubtopics(st); shelveLongNormal(st); retireMockTopics(st); fixTrapezium(st); tagStyles(st); dropOldLap(st); if (A.taught) A.taught.adopt(st); if (A.upgradeGrades) A.upgradeGrades(st); if (A.upgradeMocks) A.upgradeMocks(st); if (A.upgradeFinals) A.upgradeFinals(st); if (A.upgradeRaces) A.upgradeRaces(st); if (A.upgradeRaces2) A.upgradeRaces2(st); if (A.upgradeCards) A.upgradeCards(st); resetRatings1(st); if (A.upgradeCardRates) A.upgradeCardRates(st); A.mergePacks(st); } return st; };

  // The save normally lives in localStorage. Safari on iPad allows only about 5 MB there (the Brain's exam knowledge alone
  // is over 2 MB once saved), so when a save no longer fits it moves to IndexedDB, which has far more room, and stays
  // there. FLAG marks that. A missing localStorage save is also looked for in IndexedDB.
  const FLAG = 'ascent.v1.where';
  let big = false, saveOff = false;
  const idbOpen = () => new Promise((ok, no) => {
    const r = indexedDB.open('arete-state', 1);
    r.onupgradeneeded = () => r.result.createObjectStore('kv');
    r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); r.onblocked = () => no(new Error('blocked'));
  });
  const idbGet = () => idbOpen().then((db) => new Promise((ok, no) => {
    const g = db.transaction('kv').objectStore('kv').get(KEY);
    g.onsuccess = () => { ok(g.result); db.close(); }; g.onerror = () => { no(g.error); db.close(); };
  }));
  const idbPut = (json) => idbOpen().then((db) => new Promise((ok, no) => {
    const t = db.transaction('kv', 'readwrite'); t.objectStore('kv').put(json, KEY);
    t.oncomplete = () => { ok(); db.close(); }; t.onerror = t.onabort = () => { no(t.error); db.close(); };
  }));
  let lastSaveWarn = 0;
  const warn = (msg) => { if (Date.now() - lastSaveWarn > 60000 && A.toast) { lastSaveWarn = Date.now(); A.toast(msg); } };
  let pending = null, writing = false, fails = 0, idle = [];
  const settle = () => { const w = idle; idle = []; w.forEach((f) => f()); };
  const writeBig = (json) => {
    pending = json;
    if (writing) return; // the write in progress picks up the newest copy when it finishes
    writing = true;
    const next = () => {
      const j = pending; pending = null;
      idbPut(j).then(() => {
        fails = 0;
        if (!big) {
          // the old, out of date copy goes, so it can never be loaded instead, and the small saves get their room back
          big = true;
          try { localStorage.removeItem(KEY); localStorage.setItem(FLAG, 'idb'); } catch (e) { /* the missing save is enough */ }
          try { if (navigator.storage && navigator.storage.persist) navigator.storage.persist(); } catch (e) { /* optional */ }
        }
      }).catch(() => {
        // a failed write (often the iPad putting the app to sleep part way) is tried again, so the newest answers are
        // never left unsaved just because nothing else changed afterwards
        if (!pending) pending = j;
        fails++;
        if (fails >= 3) warn('This device could not save. Your latest answers may be lost on reload (cloud sync still uploads them).');
      }).then(() => {
        if (pending) { if (fails) setTimeout(next, Math.min(5000, 400 * fails)); else next(); }
        else { writing = false; settle(); }
      });
    };
    next();
  };
  A.savedIn = () => (big ? 'indexeddb' : 'localstorage');
  // resolves once the save on this device has finished writing (at once in localStorage), for a reload to wait on
  A.saveSettled = () => new Promise((ok) => { if (!writing) ok(); else { idle.push(ok); setTimeout(ok, 4000); } });

  A.load = (raw) => {
    try {
      if (raw === undefined) raw = localStorage.getItem(KEY);
      if (raw) A.state = Object.assign(A.blank(), JSON.parse(raw));
    } catch (e) { /* ignore a broken save */ }
    if (!A.state) A.state = A.blank();
    const rc = resetCards(A.state);
    const a = splitFiscal(A.state), e = splitBinomial(A.state), si = splitIntegration(A.state), b = broadSubtopics(A.state), c = shelveLongNormal(A.state), m = retireMockTopics(A.state), tz = fixTrapezium(A.state), d = tagStyles(A.state), f = dropOldLap(A.state), g = A.upgradeGrades ? A.upgradeGrades(A.state) : false, h = A.upgradeMocks ? A.upgradeMocks(A.state) : false, i = resetRatings1(A.state), j = A.upgradeRaces ? A.upgradeRaces(A.state) : false, fin = A.upgradeFinals ? A.upgradeFinals(A.state) : false, k = A.upgradeRaces2 ? A.upgradeRaces2(A.state) : false, l = A.taught ? A.taught.adopt(A.state) : false;
    if (A.upgradeCards) A.upgradeCards(A.state); // gives the same result every time, so it does not count as a change to upload
    const cr = A.upgradeCardRates ? A.upgradeCardRates(A.state) : false;
    if (rc || a || tz || si || b || c || m || d || e || f || g || h || i || j || k || l || fin || cr) A.save();
    A.mergePacks(A.state);
  };
  // load the save, from IndexedDB when it lives there, then run go()
  A.boot = (go) => {
    let raw = null;
    try { raw = localStorage.getItem(KEY); big = localStorage.getItem(FLAG) === 'idb'; } catch (e) { /* blocked */ }
    if (raw && !big) { A.load(raw); go(); return; }
    if (typeof indexedDB === 'undefined') { A.load(raw); go(); return; }
    idbGet().then((v) => {
      if (v) { big = true; A.load(v); return; }
      if (big && !raw) saveOff = true; // the save should be there but is not: never write a blank one over it
      A.load(raw);
    }).catch(() => {
      if (big) saveOff = true; // could not read it this time: leave it alone rather than overwrite it
      A.load(raw);
    }).then(() => {
      go();
      if (saveOff && A.toast) A.toast('Areté could not open the saved data on this device. Close the app fully and open it again.');
    });
  };
  A.save = () => {
    if (saveOff) return false;
    let json;
    try { json = JSON.stringify(A.persistable(A.state)); } catch (e) { return false; }
    if (!big) {
      try { localStorage.setItem(KEY, json); return true; }
      catch (e) { if (typeof indexedDB === 'undefined') { warn('This device could not save (storage is full). Your latest answers may be lost on reload (cloud sync still uploads them).'); return false; } }
    }
    writeBig(json);
    return true;
  };
  A.reset = (next) => { A.state = A.upgrade(next) || A.blank(); A.save(); };

  /* ---------- lookups ---------- */
  A.subject = (id) => A.state.subjects.find((s) => s.id === id);
  A.topic = (id) => {
    for (const s of A.state.subjects) { const t = s.topics.find((x) => x.id === id); if (t) return { subject: s, topic: t }; }
    return null;
  };
  A.tstate = (id) => A.state.ratings[id] || { r: A.START_R, rd: A.START_RD, last: null, n: 0, hist: [] };

  /* ---------- ratings ---------- */
  // a topic's rating now: q from its questions, r with its flashcards counted too (card-ratings.js), cards = cards played.
  // rated: there is enough to go on, from questions or from cards alone
  A.topicNow = (id, t) => {
    t = t || Date.now();
    const s = A.tstate(id), e = A.eff(s, t), C = A.cardRate, p = C ? C.topic(id, t) : { played: 0 };
    return Object.assign({ n: s.n, last: s.last, cards: p.played, rated: s.n > 0 || !!(C && p.played >= C.MIN_TOPIC) }, e, { q: e.r, r: C ? C.add(e.r, C.weight(e.rd), p) : e.r });
  };

  // The average of the topics with questions done, plus what the subject's whole set of cards adds. With no questions done
  // it starts from START_R. The more topics have questions, the less the cards count.
  const rated = (subj) => subj.topics.filter((tp) => A.tstate(tp.id).n > 0);
  A.subjectRating = (subj, t) => {
    t = t || Date.now();
    const on = rated(subj), C = A.cardRate, p = C ? C.subject(subj.id, t) : { played: 0 };
    if (!on.length && !(C && p.played >= C.MIN_SUBJECT)) return null;
    const now = on.map((tp) => A.eff(A.tstate(tp.id), t));
    const q = on.length ? now.reduce((a, e) => a + e.r, 0) / on.length : A.START_R;
    return C ? C.add(q, (now.reduce((a, e) => a + C.weight(e.rd), 0) + subj.topics.length - on.length) / Math.max(1, subj.topics.length), p) : q;
  };
  // the same, or null while a subject has only cards: what rivals are measured against, as cards say how much of a
  // subject you have covered and not how hard a question you can do
  A.subjectForm = (subj, t) => (rated(subj).length ? A.subjectRating(subj, t) : null);
  // the average of your subjects. A subject with only cards waits for its first questions, unless they all have only cards
  A.overall = (t) => {
    const of = (f) => A.state.subjects.map((s) => f(s, t)).filter((x) => x != null), form = of(A.subjectForm), v = form.length ? form : of(A.subjectRating);
    return v.length ? v.reduce((a, b) => a + b, 0) / v.length : null;
  };
  A.hasData = () => A.overall() != null;
  // average rating points currently lost to rust, across the topics you have started in a subject
  A.subjectRust = (subj, t) => {
    const v = subj.topics.map((tp) => A.tstate(tp.id)).filter((s) => s.n > 0).map((s) => A.eff(s, t || Date.now()).rust);
    return v.length ? v.reduce((a, b) => a + b, 0) / v.length : 0;
  };

  // play some questions on a topic. games: [{opp, score}]
  A.play = (topicId, games, ts) => {
    if (A.settleGrade) A.settleGrade(topicId, ts); // a grade that slipped while the topic was left alone stays slipped
    const cur = A.tstate(topicId);
    const e = A.eff(cur, ts);
    const before = A.topicNow(topicId, ts).r;
    const out = A.glicko(e.r, e.rd, games);
    // keep the topic grade fields (g, gSrc, gAt, fails, gHist: see grades.js) and anything else saved on the topic
    A.state.ratings[topicId] = Object.assign({}, cur, { r: out.r, rd: out.rd, last: ts, n: cur.n + games.length });
    const after = A.topicNow(topicId, ts).r, key = A.dayKey(ts);
    const hist = (cur.hist || []).filter((h) => h[0] !== key).concat([[key, Math.round(after * 10) / 10]]);
    Object.assign(A.state.ratings[topicId], { hist: hist.slice(-150), mix: Math.round(after * 10) / 10 });
    if (A.firstGrade) A.firstGrade(topicId, 'lap', ts); // an unrated topic gets its first grade from its first lap
    A.markActive(ts);
    // the questions' shares are of the move you see, which is a little smaller when the topic's cards count too
    const k = out.r !== e.r ? (after - before) / (out.r - e.r) : 1;
    return { before, after, parts: (out.parts || []).map((x) => (k > 0 ? x * k : x)) };
  };
  A.markActive = (ts) => {
    const k = A.dayKey(ts);
    if (A.state.activity.indexOf(k) < 0) { A.state.activity.push(k); A.state.activity.sort(); }
  };

  A.streak = () => {
    const set = new Set(A.state.activity);
    let d = Date.now();
    if (!set.has(A.dayKey(d))) d -= A.DAY;
    let n = 0;
    while (set.has(A.dayKey(d))) { n++; d -= A.DAY; }
    return n;
  };

  /* ---------- daily snapshots of your rating (these are the "past you" versions) ---------- */
  A.snapshot = (ts) => {
    ts = ts || Date.now();
    if (A.cardRate) A.cardRate.refresh(); // the ratings in the save count the cards as they are today
    const o = A.overall(ts);
    if (o == null) return;
    const s = {};
    A.state.subjects.forEach((sub) => { const r = A.subjectRating(sub, ts); if (r != null) s[sub.id] = Math.round(r * 10) / 10; });
    const key = A.dayKey(ts);
    A.state.snaps = A.state.snaps.filter((x) => x.d !== key);
    A.state.snaps.push({ d: key, o: Math.round(o * 10) / 10, s });
    A.state.snaps.sort((a, b) => (a.d < b.d ? -1 : 1));
  };

  const snapVal = (snap, scope) => (scope === 'all' ? snap.o : snap.s[scope]);
  A.series = (scope) => A.state.snaps.map((x) => ({ d: x.d, v: snapVal(x, scope) })).filter((x) => x.v != null);
  A.current = (scope) => (scope === 'all' ? A.overall() : A.subjectRating(A.subject(scope)));

  // value of the series `days` ago (latest snapshot on or before that day), or null
  A.valueAgo = (scope, days) => {
    const key = A.dayKey(Date.now() - days * A.DAY);
    let hit = null;
    A.series(scope).forEach((p) => { if (p.d <= key) hit = p; });
    return hit ? hit.v : null;
  };

  // the earliest exam you have for a subject: from the Telos exam list, or the single date in Settings
  A.examDateOf = (subj) => {
    // a school test (e.test) has its own countdown, but the projections aim at the real exams
    const dates = (A.state.exams || []).filter((e) => e.subjectId === subj.id && e.date && !e.test).map((e) => e.date);
    if (subj.examDate) dates.push(subj.examDate);
    return dates.length ? dates.sort()[0] : '';
  };
  A.exam = (subj) => {
    const d = A.examDateOf(subj);
    if (!d) return null;
    return Math.round((A.fromKey(d) - Date.now()) / A.DAY);
  };

  // straight line from your first rating to the rating your target grade needs on exam day
  A.paceFor = (subj) => {
    const ser = A.series(subj.id);
    const exd = A.examDateOf(subj);
    if (!ser.length || !exd) return null;
    const start = ser[0], total = A.daysBetweenKeys(start.d, exd);
    if (total <= 0) return A.gradeMin(subj.target);
    const done = A.clamp(A.daysBetweenKeys(start.d, A.dayKey()), 0, total);
    return start.v + (A.gradeMin(subj.target) - start.v) * (done / total);
  };
  A.pace = (scope) => {
    if (scope !== 'all') return A.paceFor(A.subject(scope));
    const v = A.state.subjects.map(A.paceFor).filter((x) => x != null);
    return v.length ? v.reduce((a, b) => a + b, 0) / v.length : null;
  };

  // where the current trend takes you by exam day, as a grade
  A.projected = (subj) => {
    const cur = A.subjectRating(subj);
    if (cur == null) return null;
    const ser = A.series(subj.id).slice(-30);
    let slope = 0;
    if (ser.length >= 4) {
      const x0 = A.fromKey(ser[0].d), pts = ser.map((p) => [(A.fromKey(p.d) - x0) / A.DAY, p.v]);
      const n = pts.length, sx = pts.reduce((a, p) => a + p[0], 0), sy = pts.reduce((a, p) => a + p[1], 0);
      const sxy = pts.reduce((a, p) => a + p[0] * p[1], 0), sxx = pts.reduce((a, p) => a + p[0] * p[0], 0);
      slope = (n * sxy - sx * sy) / (n * sxx - sx * sx || 1);
    }
    const days = A.exam(subj) != null ? Math.max(0, A.exam(subj)) : 90;
    const proj = cur + A.clamp(slope * days, -300, 400);
    return { rating: proj, grade: A.gradeFor(proj), slope, days };
  };

  /* ---------- driver standings: you against past versions of you ---------- */
  A.standings = (scope) => {
    const cur = A.current(scope);
    const ser = A.series(scope);
    const list = [];
    if (cur == null) return { rows: [], you: null };
    const pace = A.pace(scope);
    if (pace != null) list.push({ key: 'pace', name: 'Pace Car', sub: 'The rating you need today to stay on course for your target grade', tag: '#FF3B3B', r: pace });
    list.push({ key: 'you', name: 'You today', sub: 'Your rating right now', tag: 'var(--accent)', r: cur });
    const wk = A.valueAgo(scope, 7), mo = A.valueAgo(scope, 28);
    if (wk != null) list.push({ key: 'wk', name: 'You last week', sub: 'Your rating 7 days ago', tag: '#8A93A6', r: wk });
    if (mo != null) list.push({ key: 'mo', name: 'You last month', sub: 'Your rating 4 weeks ago', tag: '#6B7385', r: mo });
    if (ser.length > 1) list.push({ key: 'd1', name: 'You on day one', sub: 'Where you started', tag: '#4A5160', r: ser[0].v });
    const peak = Math.max(cur, ...ser.map((p) => p.v));
    if (peak > cur + 0.5) list.push({ key: 'peak', name: 'Peak You', sub: 'Your best rating so far', tag: '#FFB020', r: peak });
    list.sort((a, b) => b.r - a.r);
    return { rows: list, you: list.findIndex((x) => x.key === 'you') + 1, cur, peak, pace };
  };

  // every week you race: this week's gain against the gain of every earlier week
  A.championship = () => {
    const ser = A.series('all');
    if (ser.length < 2) return { total: 0, weeks: [], pos: null };
    const monday = (k) => { const d = new Date(A.fromKey(k)); const dow = (d.getDay() + 6) % 7; return A.dayKey(d.getTime() - dow * A.DAY); };
    const ends = {};
    ser.forEach((p) => { ends[monday(p.d)] = p.v; });
    // only weeks from the season start count (Leith reset the season on 9 December 2026); the week before is the baseline
    const all = Object.keys(ends).sort(), from = A.dayKey(A.season ? A.season.anchor() : 0), first = all.findIndex((k) => k >= from);
    const keys = first < 0 ? all.slice(-1) : all.slice(Math.max(0, first - 1));
    const gains = [];
    for (let i = 1; i < keys.length; i++) gains.push(ends[keys[i]] - ends[keys[i - 1]]);
    const weeks = gains.map((gn, i) => {
      const sorted = gains.slice(0, i + 1).slice().sort((a, b) => b - a);
      const pos = sorted.indexOf(gn) + 1;
      return { pos, pts: A.FP[pos - 1] || 0, label: 'W' + (i + 1), provisional: i === gains.length - 1 };
    });
    return { total: weeks.reduce((a, w) => a + w.pts, 0), weeks: weeks.slice(-6), pos: weeks.length ? weeks[weeks.length - 1].pos : null };
  };

  // topic rating now against about 4 weeks ago
  A.headToHead = () => {
    const out = [];
    const key = A.dayKey(Date.now() - 28 * A.DAY);
    A.state.subjects.forEach((sub) => sub.topics.forEach((tp) => {
      const s = A.tstate(tp.id);
      if (!A.topicNow(tp.id).rated || !(s.hist || []).length) return;
      let past = null;
      s.hist.forEach((h) => { if (h[0] <= key) past = h[1]; });
      if (past == null) past = s.hist[0][1];
      const now = A.topicNow(tp.id).r;
      out.push({ name: tp.name, subject: sub, delta: now - past });
    }));
    out.sort((a, b) => b.delta - a.delta);
    return out;
  };

  // what to revise next: low rating or long idle
  A.suggest = () => {
    const now = Date.now();
    let best = null;
    A.state.subjects.forEach((sub) => sub.topics.forEach((tp) => {
      const s = A.tstate(tp.id);
      if (!s.n) return;
      const e = A.topicNow(tp.id, now);
      const score = e.r - 0.9 * (e.rd - A.MIN_RD);
      if (!best || score < best.score) best = { score, subject: sub, topic: tp, e };
    }));
    if (best) return best;
    const sub = A.state.subjects[0];
    return sub && sub.topics[0] ? { subject: sub, topic: sub.topics[0], e: null, score: 0 } : null;
  };

  /* ---------- flashcards: the scheduler lives in flashcards.js ---------- */
  // what an answer does to the ratings (A.cardPlay) is in card-ratings.js

  /* ---------- qualifying ---------- */
  A.qualiKey = (q) => q.mode + ':' + (q.topicId || q.label || '') + (q.n ? ':' + q.n : '');
  A.qualiGrid = (key) => A.state.qualis.filter((q) => A.qualiKey(q) === key).sort((a, b) => a.total - b.total);
})();
