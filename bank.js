/* The question bank. Questions arrive as JSON from Claude (or a file), and Qualifying serves them.
   This file knows the question formats, reads them in safely, and has the bank page, which lives in Settings. */
(function () {
  const A = window.A;
  const esc = A.esc;

  A.TYPES = { mcq: 'Multiple choice', num: 'Number answer', short: 'Short answer', self: 'Written, marked by you', exam: 'Exam question', trace: 'Trace table' };
  // the three ways you can be asked: auto-marked, exam style, or cards
  A.fmtOf = (q) => (q.type === 'exam' || q.type === 'self' || q.type === 'trace' ? 'exam' : 'mcq');
  /* ---------- Skill or Exam style ----------
     Every question is one of two styles (docs/question-styles.md):
     skill: a drill on one method, like a class test. Short, straight to the point.
     exam: written like a real exam paper (for Maths, a real Edexcel 9MA0 paper, see docs/exam-style.md).
     Qualifying mixes the two by how well you know the topic, and Topic papers use only Exam style. */
  A.STYLES = { skill: 'Skill', exam: 'Exam style' };
  A.readStyle = (v) => { const s = String(v || '').toLowerCase().replace(/[^a-z]/g, ''); return s === 'skill' || s === 'drill' ? 'skill' : s === 'exam' || s === 'examstyle' ? 'exam' : ''; };
  // the style of a question that does not say: one with a source is modelled on a real paper. Otherwise a Maths
  // question is Exam style only when it clearly reads like one (an exam question in 2 or more parts, 5 marks or more,
  // no question mark). In Economics and Computer Science, written questions are modelled on the board's questions.
  A.guessStyle = (q) => {
    if (q.source) return 'exam';
    if (A.fmtOf(q) !== 'exam' || q.type === 'trace') return 'skill';
    if (q.subjectId !== 'maths') return 'exam';
    return q.type === 'exam' && q.parts && q.parts.length >= 2 && A.qMarks(q) >= 5 && !/\?\s*$/.test(String(q.q || '')) ? 'exam' : 'skill';
  };
  A.styleOf = (q) => (q.style === 'exam' || q.style === 'skill' ? q.style : A.guessStyle(q));
  // How many built-in questions each topic has, by "band|type|style", for Claude's connector: packs never go to the cloud, so it
  // can't count them itself. The unseen Economics options (econ-mock) are left out, and so are parts counted with their whole question.
  A.packCounts = () => {
    const band = (r) => (r < 1350 ? 'easy' : r < 1650 ? 'standard' : r < 1900 ? 'hard' : r < 2150 ? 'exam' : 'stretch'), out = {}; // the connector's bandOf
    A.state.questions.forEach((q) => {
      if (!q.pack || q.partOf || q.pack === 'econ-mock') return;
      const t = out[q.topicId] = out[q.topicId] || {}, k = [band(q.r || 1500), q.type === 'exam' || q.type === 'mcq' ? q.type : '', A.styleOf(q)].join('|');
      t[k] = (t[k] || 0) + 1;
    });
    return out;
  };
  // How much of a lap is Exam style, from the topic rating: 10% at grade D (1250) or below, rising in a straight line
  // to 80% at A* (1900). A new topic starts at 1200, so it is mostly Skill drills until the rating climbs.
  A.EXAM_MIX = { low: 1250, high: 1900, min: 0.1, max: 0.8 };
  A.examShare = (topicId) => { const m = A.EXAM_MIX, r = A.topicNow(topicId).r; return A.clamp(m.min + ((r - m.low) / (m.high - m.low)) * (m.max - m.min), m.min, m.max); };
  // how many of n questions should be Exam style. A fraction is rounded up or down at random, so over many laps it averages out.
  A.examCount = (n, share) => { const x = n * share, f = Math.floor(x); return f + (Math.random() < x - f ? 1 : 0); };
  // pick n from a list already sorted best first, with `want` Exam style and the rest Skill. If one style runs out, the other fills in.
  A.styleMix = (sorted, n, want) => {
    const ex = sorted.filter((q) => A.styleOf(q) === 'exam'), sk = sorted.filter((q) => A.styleOf(q) !== 'exam');
    let e = Math.min(want, ex.length); const s = Math.min(n - e, sk.length); e = Math.min(ex.length, n - s);
    return ex.slice(0, e).concat(sk.slice(0, s));
  };
  // a sort penalty that leans a pick towards the style the topic needs (used by Ranked, which picks by difficulty)
  A.styleBias = (q, share) => (A.styleOf(q) === 'exam' ? 1 - share : share) * 300;

  const codeMarks = (c) => { const m = String(c || '').match(/(\d+)/); return m ? parseInt(m[1], 10) : /^ALT$/i.test(String(c)) ? 0 : 1; };
  // mark scheme rows, in whatever shape Claude sends them: [["M1","text"]], ["M1 text"], "M1 text\nA1 text", {"M1":"text"} or [{"code":"M1","text":"..."}]
  const schemeOf = (o) => (o ? (o.scheme != null ? o.scheme : o.mark_scheme != null ? o.mark_scheme : o.markScheme != null ? o.markScheme : o.markscheme) : null);
  const rowsOf = (sc) => {
    if (typeof sc === 'string') sc = sc.split(/\n+/);
    else if (sc && typeof sc === 'object' && !Array.isArray(sc)) sc = Object.keys(sc).map((k) => [k, sc[k]]);
    return (Array.isArray(sc) ? sc : []).map((r) => {
      if (Array.isArray(r)) return [String(r[0] == null ? '' : r[0]).trim(), String(r[1] == null ? '' : r[1]).trim()];
      if (r && typeof r === 'object') {
        const c = r.code != null ? r.code : r.mark != null ? r.mark : r.marks != null ? r.marks : r.type != null ? r.type : r.id != null ? r.id : '';
        const t = r.text != null ? r.text : r.desc != null ? r.desc : r.description != null ? r.description : r.note != null ? r.note : r.answer != null ? r.answer : r.point != null ? r.point : '';
        return [String(c).trim(), String(t).trim()];
      }
      const s = String(r).trim(), m = s.match(/^((?:d?[MAB]\d+(?:ft)?\*?)(?:\s+(?:d?[MAB]\d+(?:ft)?\*?))*)\s+(.*)$/);
      return m ? [m[1], m[2]] : ['', s];
    }).filter((r) => r[0] || r[1]);
  };
  // rows labelled ALT are an alternative method: they can be ticked, but they do not add to the question's total
  const sumRows = (rows) => rows.reduce((a, r) => a + (r[0] && !/^ALT\b/i.test(r[0]) ? r[0].split(/\s+/).reduce((b, c) => b + codeMarks(c), 0) : 0), 0);
  // how many marks a question is worth
  A.qMarks = (q) => {
    if (q.type === 'exam') return q.marks || 1;
    if (q.type === 'self') return Math.max(1, (q.scheme || []).length);
    if (q.type === 'trace') return q.marks || 1;
    return 1;
  };
  // a multiple choice question in a paper has one row: the key, worth its mark (papers.js ticks it from the circle filled in)
  A.qRows = (q) => (q.type === 'mcq' && Array.isArray(q.options) ? [['1', 'Answer: ' + 'ABCDEFGH'[q.answer] + '. ' + (q.options[q.answer] || ''), '']] : q.parts && q.parts.length ? q.parts.reduce((a, p) => a.concat(p.scheme.map((r) => [r[0], r[1], p.label])), []) : (q.scheme || []).map((r) => (Array.isArray(r) ? [r[0], r[1], ''] : [q.type === 'self' ? '1' : '', String(r), ''])));

  const BAND_BY_NAME = {}; A.BANDS.forEach((b) => { BAND_BY_NAME[b.id] = b.opp; BAND_BY_NAME[b.name.toLowerCase()] = b.opp; });

  // turns one item from a pasted list into a question, or returns a string saying what is wrong
  A.buildQuestion = (it) => {
    if (!it || typeof it !== 'object') return 'not an object';
    const type = String(it.type || '').toLowerCase();
    if (!A.TYPES[type]) return 'type must be mcq, exam, trace, num, short or self';
    const text = String(it.q || '').trim();
    if (!text) return 'missing "q"';
    const sub = A.findSubject(it.subject);
    if (!sub) return 'subject "' + it.subject + '" not found';
    let tp = A.findTopicIn(sub, it.topic);
    if (!tp) return 'topic "' + it.topic + '" not found in ' + sub.name;
    // Year 2 binomial (rational n) sent to 1.4.0 goes to its own topic, 1.4.6, when this save has it
    if (tp.id === 'm-1-4-0-binomial-expansion' && A.isYear2Binomial && A.isYear2Binomial([text, it.explanation, it.subtopic].concat((it.parts || []).map((p) => p && p.q)))) {
      const y2 = sub.topics.find((t) => t.id === 'm-1-4-6-binomial-expansion-rational-n'); if (y2) tp = y2;
    }
    // integration by parts sent to 1.8.4 (or to the old "Substitution and parts" name) goes to 1.8.7
    if (A.splitIntTopic) tp = A.splitIntTopic(sub, it.topic, tp, it);
    const q = { id: A.uid(), subjectId: sub.id, topicId: tp.id, subtopic: (sub.id === 'maths' ? A.broadSubtopic(tp.name, it.subtopic, text, it.explanation, A.schemeText(it)) : String(it.subtopic || '').trim()).slice(0, 80), type, q: A.stripMarks(text), explanation: String(it.explanation || '').trim(), source: String(it.source || '').trim().slice(0, 40), created: Date.now(), n: 0, c: 0 };
    if (sub.id === 'maths') { const dt = A.subDetail(q.subtopic, it.detail || it.subtopic); if (dt) q.detail = dt; }
    if (it.tpl) q.tpl = String(it.tpl).slice(0, 40); // built-in pack questions: the template (family) it was made from
    const d = it.difficulty;
    q.r = typeof d === 'number' ? A.clamp(d, 800, 2600) : (BAND_BY_NAME[String(d || '').toLowerCase()] || 1500);
    if (it.diagram) {
      if (typeof it.diagram !== 'object' || ['axes', 'logic', 'svg'].indexOf(it.diagram.type) < 0) return 'diagram type must be axes, logic or svg';
      q.diagram = it.diagram;
    }
    if (it.code != null) { if (!Array.isArray(it.code)) return '"code" must be a list of lines'; q.code = it.code.map((l) => String(l)); }
    if (type === 'mcq') {
      if (!Array.isArray(it.options) || it.options.length < 2 || it.options.length > 6) return 'mcq needs 2 to 6 options';
      const ans = Number(it.answer);
      if (!Number.isInteger(ans) || ans < 0 || ans >= it.options.length) return 'mcq answer must be the index of the correct option (starting at 0)';
      q.options = it.options.map((o) => String(o)); q.answer = ans;
    } else if (type === 'num') {
      const ans = Number(it.answer);
      if (it.answer === '' || it.answer == null || isNaN(ans)) return 'num answer must be a number';
      q.answer = ans; q.tol = it.tolerance != null ? Math.abs(Number(it.tolerance)) || 0.01 : 0.01;
    } else if (type === 'short') {
      if (!String(it.answer || '').trim()) return 'short needs an answer';
      q.answer = String(it.answer).trim();
    } else if (type === 'self') {
      if (!Array.isArray(it.scheme) || !it.scheme.length) return 'self needs a "scheme" list of mark points';
      q.scheme = it.scheme.map((p) => String(p));
    } else if (type === 'exam') {
      if (Array.isArray(it.parts) && it.parts.length) {
        q.parts = it.parts.map((p, i) => ({ label: String((p && p.label) || String.fromCharCode(97 + i)), q: A.stripMarks(String((p && p.q) || '').trim()), scheme: rowsOf(schemeOf(p)) }));
        if (q.parts.some((p) => !p.q || !p.scheme.length)) return 'every part needs "q" and a "scheme"';
        q.marks = q.parts.reduce((a, p) => a + sumRows(p.scheme), 0);
      } else {
        q.scheme = rowsOf(schemeOf(it));
        if (!q.scheme.length) return 'exam needs a "scheme" list like [["M1","method"],["A1","answer"]]';
        q.marks = sumRows(q.scheme);
      }
      if (it.marks != null && Number(it.marks) > 0 && Number(it.marks) !== q.marks) q.marks = q.marks || Number(it.marks);
      if (!q.marks) q.marks = Number(it.marks) || 1;
    } else if (type === 'trace') {
      const t = it.trace;
      if (!t || !Array.isArray(t.cols) || !Array.isArray(t.rows) || !t.rows.length) return 'trace needs "trace": {"cols":[...],"rows":[[...]]}';
      if (!t.rows.every((r) => Array.isArray(r) && r.length === t.cols.length)) return 'every trace row needs one value per column';
      const fill = Array.isArray(t.fill) && t.fill.length ? t.fill.map(Number) : [t.cols.length - 1];
      if (fill.some((c) => !Number.isInteger(c) || c < 0 || c >= t.cols.length)) return 'trace "fill" must list column numbers starting at 0';
      q.trace = { cols: t.cols.map(String), rows: t.rows.map((r) => r.map(String)), fill, print: t.print != null ? String(t.print) : '' };
      q.marks = t.rows.length * fill.length + (q.trace.print ? 1 : 0);
    }
    q.style = A.readStyle(it.style) || A.guessStyle(q);
    return q;
  };

  // remember when a question was last answered, so Qualifying can rest it for two weeks
  const baseMark = A.markQuestion;
  // a question seen in the last two weeks counts for less towards your rating, because you may just remember it
  A.RETRY_W = 0.4;
  A.retryW = (q) => (q && q.lastSeen && Date.now() - q.lastSeen < 14 * 86400000 ? A.RETRY_W : 1);
  A.markQuestion = (q, userR, score) => {
    baseMark(q, userR, score); q.lastSeen = Date.now(); q.lastScore = score; q.miss = score < 0.7;
    q.missN = q.miss ? (q.missN || 0) + 1 : 0; // misses in a row, so the wait grows if you keep missing it
    q.lap = (A.state.lapN || {})[q.topicId] || 0; // which lap on this topic it was last in
  };
  // count finished laps (Normal laps and Ranked weekends) per topic. Call once per lap, before markQuestion.
  A.lapDone = (topicId) => { const n = A.state.lapN = A.state.lapN || {}; n[topicId] = (n[topicId] || 0) + 1; };
  // A question you got wrong rests before it comes back: at least MISS_LAPS more laps on that topic go by without it,
  // and at least MISS_DAYS days pass. Miss it again and the wait grows. Once the wait is over it is pushed to the front.
  A.MISS_LAPS = [2, 3, 4]; A.MISS_DAYS = [1, 3, 7];
  A.missDue = (q) => {
    if (!q.miss) return false;
    const k = Math.min(A.MISS_LAPS.length, q.missN || 1) - 1, laps = ((A.state.lapN || {})[q.topicId] || 0) - (q.lap == null ? -99 : q.lap);
    return laps >= A.MISS_LAPS[k] && (!q.lastSeen || Date.now() - q.lastSeen >= A.MISS_DAYS[k] * 86400000);
  };

  A.parseQuestions = (text) => {
    let arr;
    try {
      // a paste copied out of a chat window can carry &#x20; and backslashes at the end of lines, which are not JSON
      let t = String(text).replace(/&#x20;|&#160;|&nbsp;/gi, ' ').replace(/\\[ \t]*\r?\n/g, '\n').trim();
      const m = t.match(/[\[{][\s\S]*[\]}]/);
      if (m) t = m[0];
      try { arr = JSON.parse(t); } catch (e1) {
        // second try: drop stray backslashes that are not valid JSON escapes, and trailing commas
        const t2 = t.replace(/\\(?!["\\\/bfnrtu])/g, '').replace(/,\s*([\]}])/g, '$1');
        arr = JSON.parse(t2);
      }
      if (arr && !Array.isArray(arr) && Array.isArray(arr.questions)) arr = arr.questions;
    } catch (e) { return { error: 'Could not read that as JSON. Paste exactly what Claude replied with, starting with [ and ending with ].' }; }
    if (!Array.isArray(arr)) return { error: 'Expected a list. It should start with [ and end with ].' };
    const added = [], skipped = [];
    arr.forEach((it, i) => { const r = A.buildQuestion(it); if (typeof r === 'string') skipped.push('Item ' + (i + 1) + ': ' + r); else added.push(r); });
    return { added, skipped };
  };

  /* ---------- which questions match a pick ---------- */
  A.qPool = (f) => A.state.questions.filter((q) => (!q.partOf || f.parts) && (!f.subjectId || q.subjectId === f.subjectId) && (!f.topicId || q.topicId === f.topicId) && (!f.sub || (q.subtopic || '') === f.sub) && (!f.fmt || A.fmtOf(q) === f.fmt) && (!f.noTrace || q.type !== 'trace') && (!f.style || A.styleOf(q) === f.style));
  A.subtopicsOf = (subjectId, topicId) => {
    const c = {};
    A.state.questions.filter((q) => q.subjectId === subjectId && q.topicId === topicId && q.subtopic).forEach((q) => { c[q.subtopic] = (c[q.subtopic] || 0) + 1; });
    return Object.keys(c).sort().map((k) => [k, c[k]]);
  };

  /* ---------- the prompt that makes Claude write questions in this format ---------- */
  A.questionPrompt = (o) => {
    const s = A.subject(o.subjectId), subj = s.id, broad = subj === 'maths' ? A.subtopicsFor(o.topicName) : null;
    const diagramNote = subj === 'econ'
      ? `For any question that needs a diagram, add a "diagram" like this and I will draw it. Coordinates run from 0 to 100 on both axes.
"diagram":{"type":"axes","alt":"Demand shifting right","xLabel":"Quantity","yLabel":"Price","curves":[{"id":"S","label":"S","pts":[[8,12],[92,86]],"color":"#7FD4B5"},{"id":"D1","label":"D1","pts":[[8,86],[92,12]],"color":"#E7EEF0"},{"id":"D2","label":"D2","pts":[[26,90],[100,25]],"color":"#B9ADFF"}],"shifts":[{"from":"D1","to":"D2"}],"points":[{"label":"E1","intersect":["S","D1"],"guides":true,"yTick":"P1","xTick":"Q1"},{"label":"E2","intersect":["S","D2"],"guides":true,"yTick":"P2","xTick":"Q2"}]}
Curves are straight lines through two points. A vertical line (LRAS) uses two points with the same x. Only use a diagram when the question needs one.`
      : subj === 'cs'
        ? `For a logic circuit question add a "diagram" like this and I will draw it. Gate types are AND, OR, NOT.
"diagram":{"type":"logic","alt":"AND, NOT and OR gates","inputs":[{"id":"A","y":40},{"id":"B","y":80},{"id":"C","y":150}],"gates":[{"id":"g1","type":"AND","x":120,"y":40,"from":["A","B"]},{"id":"g2","type":"NOT","x":120,"y":130,"from":["C"]},{"id":"g3","type":"OR","x":250,"y":85,"from":["g1","g2"]}],"output":{"from":"g3","label":"Q"}}
For code or pseudocode add "code":["line 1","line 2"]. For a trace table question use type "trace":
{"type":"trace","q":"Complete the trace table.","code":["total = 0","for i = 1 to 3","  total = total + i","next i"],"trace":{"cols":["i","total"],"rows":[["1","1"],["2","3"],["3","6"]],"fill":[1],"print":"6"}}
("fill" lists the columns I should ask the student to fill in. The other columns are shown.)`
        : 'If a question needs a figure, describe it in words inside "q". Diagrams are only drawn for Economics and Computer Science.';
    const exam = subj === 'maths'
      ? `{"type":"exam","q":"In this question you must show all stages of your working. Solutions relying entirely on calculator technology are not acceptable. The curve C has equation y = x^2 ln x, x > 0","parts":[{"label":"a","q":"Find dy/dx","scheme":[["M1","dy/dx = 2x ln x + x^2 x (1/x), product rule u = x^2, v = ln x"],["A1","dy/dx = 2x ln x + x"]]},{"label":"b","q":"Show that the integral of x^2 ln x from 1 to e is (2e^3 + 1)/9","scheme":[["M1","u = ln x, dv/dx = x^2, so du/dx = 1/x, v = x^3/3"],["A1","(x^3/3) ln x - ∫x^2/3 dx"],["A1","(x^3/3) ln x - x^3/9"],["dM1","[(x^3/3) ln x - x^3/9] from 1 to e = (e^3/3 - e^3/9) - (0 - 1/9)"],["A1","(2e^3 + 1)/9 cso"]]}],"difficulty":"hard","style":"exam","source":"2022 P1 Q12","explanation":"Short method note."}
Single-part questions use "scheme" instead of "parts". Write the mark scheme the way Edexcel does, with M1, A1, B1, dM1 and ft: one row per mark, and every row states the actual expression or value with this question's numbers (the method set up, the result after it, the final answer with cao, oe, awrt or cso), never just "attempts product rule" or "correct answer". Use ["", "..."] for an accepted alternative. Rules: docs/mark-schemes.md. ${o.style === 'skill' ? 'These are Skill drills, so one or two short parts and 1 to 4 marks is right, with no long scene setting.' : 'Write each Exam style question as a twin of a real Edexcel 9MA0 question (same structure, wording, part marks, kind of numbers and difficulty, a different function or context) and name that question in "source", for example "2022 P1 Q8". If you have the Areté connector, read the Brain note "Edexcel replication guide" first. Like a real paper: set the scene with statements and "Given that", then 2 to 4 parts of 1 to 5 marks, "Show that" with the answer given and then "Hence", the answer form stated (exact, in the form ..., to 3 significant figures, in set notation), about a third in a real-world context, and some combining two topics. No "Consider ...", no question marks, no one-line drills.'}`
      : `{"type":"exam","q":"Explain one cost of ...","marks":4,"scheme":[["1","Identifies a cost"],["1","Explains why"],["1","Applies it to the context"],["1","Develops the chain of reasoning"]],"difficulty":"hard","style":"exam","explanation":"Short note."}`;
    return `I am revising ${s.name} (${s.board}) and I want practice questions for my revision app. Use my files for the content and style, and follow any style guide I have given you for this subject.
Write ${o.n} questions on the topic "${o.topicName}"${o.sub ? ', sub-topic "' + o.sub + '"' : ''}. Format: ${o.fmt === 'exam' ? 'exam-style written questions' : o.fmt === 'mcq' ? 'multiple choice questions' : 'a mix of multiple choice and exam-style questions'}. Aim for ${o.band} difficulty overall, with a spread.
${o.style === 'exam' ? 'Style: Exam style. Every question must read like a real exam paper question for this board. Put "style":"exam" on every item.' : o.style === 'skill' ? 'Style: Skill. Drills on one method at a time, like a class test: short, straight to the method, no long scene setting. Put "style":"skill" on every item.' : 'Put "style" on every item: "skill" for a short drill on one method (like a class test) or "exam" for a question written like a real exam paper.'}

Reply with ONLY a JSON array and nothing else. Every item needs "subject":"${subj}", "topic":"${o.topicName}"${o.sub ? ', "subtopic":"' + o.sub + '"' : broad ? ', and a "subtopic" that is exactly one of: ' + broad.map((b) => '"' + b + '"').join(', ') : ', and a short, broad "subtopic" that several questions share (never one named after a single question)'}, plus one of these shapes.

Multiple choice (answer is the index of the correct option, starting at 0):
{"type":"mcq","q":"...","options":["...","...","...","..."],"answer":0,"difficulty":"standard","explanation":"..."}

Exam question, marked by me against the scheme:
${exam}

Number or short answers that the app marks itself:
{"type":"num","q":"...","answer":2.5,"tolerance":0.01,"difficulty":"hard","explanation":"..."}
{"type":"short","q":"...","answer":"merge sort|mergesort","difficulty":"easy","explanation":"..."}

${diagramNote}

difficulty must be one of: easy, standard, hard, exam, stretch. Write maths as plain text, not LaTeX: x^2 or x^(n+1) for powers, sqrt(x) for roots, C(7,3) for binomial coefficients, * or a spaced x for times (3 x 4), D_1 for subscripts. Do not put "(4 marks)" in the question text, the app shows the marks. Full rules: docs/question-format.md. Before you reply, work out every answer yourself and check each mark scheme and diagram description.`;
  };

  /* ---------- the bank page (reached from Settings) ---------- */
  A.routes.questions = {
    render(q) {
      const subs = A.state.subjects, bank = A.state.questions;
      const sid = q.s && A.subject(q.s) ? q.s : subs[0].id, tid = q.t && A.topic(q.t) ? q.t : '';
      const counts = subs.map((s) => `<a class="chip ${s.id === sid ? 'on' : ''}" href="#/questions?s=${s.id}" style="text-decoration:none">${esc(s.name)} (${bank.filter((x) => x.subjectId === s.id).length})</a>`).join('');
      const all = bank.filter((x) => x.subjectId === sid && (!tid || x.topicId === tid));
      const show = all.slice().sort((a, b) => (a.topicId < b.topicId ? -1 : a.topicId > b.topicId ? 1 : (a.subtopic || '').localeCompare(b.subtopic || ''))).slice(0, 80);
      const list = show.map((x) => {
        const t = A.topic(x.topicId), fmt = A.fmtOf(x) === 'exam' ? 'EXAM' : 'MCQ';
        return `<div class="line"><span class="tag2">${fmt}${A.qMarks(x) > 1 ? ' ' + A.qMarks(x) + 'M' : ''}</span><div style="flex:1 1 280px;min-width:0"><div style="font-size:15px">${A.questionMath(A.stripMarks(String(x.q).slice(0, 140)), x.subjectId)}${x.q.length > 140 ? '...' : ''}</div><div class="mono muted" style="font-size:11px;margin-top:2px">${A.styleOf(x) === 'exam' ? 'EXAM STYLE' : 'SKILL'}${x.source ? ' (' + esc(x.source.toUpperCase()) + ')' : ''}. ${esc(t ? t.topic.name : '')}${x.subtopic ? '. ' + esc(x.subtopic) : ''}${x.diagram ? '. DIAGRAM' : ''}${x.code ? '. CODE' : ''}. RATED ${A.fmt(A.qRating(x))}${x.n ? '. SEEN ' + x.n : ''}</div></div><button class="btn ghost sm" data-act="qStyle" data-id="${x.id}" aria-label="Change style">${A.styleOf(x) === 'exam' ? 'Make Skill' : 'Make Exam style'}</button><button class="btn ghost sm" data-act="delQ" data-id="${x.id}" aria-label="Delete question">Delete</button></div>`;
      }).join('');
      const bands = A.BANDS.map((b) => `<option value="${b.name.toLowerCase()}" ${b.id === 'standard' ? 'selected' : ''}>${b.name}</option>`).join('');
      const s0 = A.subject(sid);
      return `<section><div class="label">Settings</div><h1 class="h1" style="margin-top:6px">Question bank</h1><p class="soft" style="font-size:16px;line-height:1.5;margin-top:10px;max-width:640px">Qualifying serves questions from here. You do not need to look at this page often. Ask your Claude for questions, paste what it sends, and they appear in Qualifying under the right topic. Each question is a <b>Skill</b> drill or <b>Exam style</b>. Qualifying mixes them by your topic rating, and Topic papers use only Exam style. If one is in the wrong style, switch it below.</p><a class="btn ghost sm" href="#/settings" style="margin-top:10px;align-self:flex-start">Back to Settings</a></section>
        <section class="panel" style="gap:16px"><h2 class="label">Step 1. Ask Claude for questions</h2>
          <form data-form="promptGen" class="fr" style="align-items:flex-end"><label class="f">Subject<select name="subjectId" data-topics="#pt" data-subs="#ps">${A.subjectOptions(sid)}</select></label><label class="f" style="flex:2 1 240px">Topic<select name="topicId" id="pt">${A.topicOptions(sid, tid)}</select></label>
          <label class="f" style="flex:1 1 200px">Sub-topic (optional)<input name="sub" id="ps" maxlength="80" placeholder="for example Implicit differentiation"></label>
          <label class="f" style="flex:0 1 150px">Format<select name="fmt"><option value="exam">Exam questions</option><option value="mcq">Multiple choice</option><option value="mix">A mix</option></select></label>
          <label class="f" style="flex:0 1 150px">Style<select name="style"><option value="skill">Skill drills</option><option value="exam">Exam style</option><option value="">Claude decides</option></select></label>
          <label class="f" style="flex:0 1 110px">How many<input name="n" type="number" min="3" max="30" value="8" inputmode="numeric"></label><label class="f" style="flex:0 1 160px">Difficulty<select name="band">${bands}</select></label>
          <button class="btn sm" type="submit">Make the prompt</button></form><div id="promptOut"></div></section>
        <section class="panel" style="gap:14px"><h2 class="label">Step 2. Bring the questions in</h2>
          <form data-form="qImport" style="display:flex;flex-direction:column;gap:14px"><textarea name="json" rows="6" placeholder='[{"type":"mcq","subject":"maths","topic":"1.7.4","subtopic":"...","q":"...", ...}]' aria-label="Claude's reply"></textarea>
          <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center"><button class="btn sm" type="submit">Add these questions</button><label class="btn ghost sm" style="cursor:pointer">Or choose a .json file<input type="file" accept=".json,application/json,text/plain" data-act="qFile" style="display:none"></label></div></form><div id="importOut" class="note"></div></section>
        <section class="panel"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px"><h2 class="label">${esc(s0.name)} questions</h2><div style="display:flex;flex-wrap:wrap;gap:8px">${counts}</div></div>
          <label class="f" style="max-width:420px">Show topic<select data-act="qTopic" data-s="${sid}"><option value="">All topics</option>${A.topicOptions(sid, tid)}</select></label>
          ${A.lessonLinks(tid)}
          ${list || '<p class="note">No questions here yet.</p>'}${all.length > 80 ? `<p class="note">Showing 80 of ${all.length}. Pick a topic to narrow it down.</p>` : ''}
          <div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:6px"><button class="btn ghost sm" data-act="qExport">Export the whole bank</button></div></section>`;
    }
  };
  A.forms.promptGen = (f) => {
    const t = A.topic(f.topicId.value);
    if (!t) return;
    const text = A.questionPrompt({ subjectId: f.subjectId.value, topicName: t.topic.name, sub: f.sub.value.trim(), fmt: f.fmt.value, style: f.style.value, n: parseInt(f.n.value, 10) || 8, band: f.band.value });
    window.__prompt = text;
    document.getElementById('promptOut').innerHTML = `<textarea readonly rows="9" id="promptText" style="font-family:var(--mono);font-size:12px" aria-label="Prompt to paste into Claude">${esc(text)}</textarea><div style="margin-top:10px"><button class="btn sm" data-act="copyPromptText">Copy the prompt</button></div>`;
  };
  A.acts.copyPromptText = () => {
    const el = document.getElementById('promptText'); if (!el) return;
    const done = () => A.toast('Copied');
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(el.value).then(done, () => { el.select(); document.execCommand('copy'); done(); });
    else { el.select(); document.execCommand('copy'); done(); }
  };
  const importText = (text) => {
    const r = A.parseQuestions(text), out = document.getElementById('importOut');
    if (r.error) { if (out) out.innerHTML = `<span class="down">${esc(r.error)}</span>`; return; }
    A.state.questions = A.state.questions.concat(r.added); A.save();
    if (out) out.innerHTML = `<b class="up">${r.added.length} added.</b>${r.skipped.length ? ` <span class="down">${r.skipped.length} skipped:</span><br>${r.skipped.slice(0, 8).map(esc).join('<br>')}` : ''}`;
    if (r.added.length) { A.toast(r.added.length + ' questions added'); setTimeout(() => A.render(), 1200); }
  };
  A.forms.qImport = (f) => { importText(f.json.value); };
  A.acts.qFile = (el) => { const file = el.files && el.files[0]; if (!file) return; const r = new FileReader(); r.onload = () => { importText(String(r.result || '')); el.value = ''; }; r.readAsText(file); };
  A.acts.qStyle = (el) => { const x = A.state.questions.find((z) => z.id === el.dataset.id); if (!x) return; x.style = A.styleOf(x) === 'exam' ? 'skill' : 'exam'; A.save(); A.render(); };
  A.acts.delQ = (el) => { A.state.questions = A.state.questions.filter((x) => x.id !== el.dataset.id); A.save(); A.render(); };
  A.acts.qTopic = (el) => { location.hash = '#/questions?s=' + el.dataset.s + (el.value ? '&t=' + encodeURIComponent(el.value) : ''); };
  A.acts.qExport = () => {
    const out = A.state.questions.map((q) => {
      const t = A.topic(q.topicId), o = { type: q.type, subject: q.subjectId, topic: t ? t.topic.name : '', subtopic: q.subtopic || '', q: q.q, difficulty: Math.round(A.qRating(q)), explanation: q.explanation || '' };
      ['style', 'source', 'diagram', 'code', 'options', 'answer', 'parts', 'scheme', 'trace', 'marks'].forEach((k) => { if (q[k] != null && q[k] !== '') o[k] = q[k]; });
      if (q.tol != null) o.tolerance = q.tol;
      return o;
    });
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(out, null, 1)], { type: 'application/json' })); a.download = 'arete-question-bank.json'; document.body.appendChild(a); a.click(); a.remove();
  };
})();
