/* The question bank, and Qualifying "topic lap" with real questions.
   Questions are rated like everything else: when you beat a question its rating drops a little,
   when it beats you its rating rises. That keeps difficulty honest over time. */
(function () {
  const A = window.A;

  /* ---------- question logic ---------- */
  A.qRating = (q) => q.r || 1500;
  A.TYPES = { mcq: 'Multiple choice', num: 'Number answer', short: 'Short text answer', self: 'Written, marked by you' };

  A.norm = (s) => String(s == null ? '' : s).toLowerCase().replace(/[^a-z0-9.\-+ ]/g, ' ').replace(/\s+/g, ' ').trim();
  A.checkAnswer = (q, v) => {
    if (q.type === 'num') {
      const x = parseFloat(String(v).replace(/,/g, ''));
      return !isNaN(x) && Math.abs(x - Number(q.answer)) <= (q.tol != null ? q.tol : 0.01);
    }
    if (q.type === 'short') { const n = A.norm(v); return String(q.answer).split('|').some((a) => A.norm(a) === n); }
    return false;
  };
  A.answerText = (q) => {
    if (q.type === 'mcq') return q.options[q.answer];
    if (q.type === 'num') return String(q.answer);
    if (q.type === 'short') return String(q.answer).split('|')[0];
    return (q.scheme || []).join('; ');
  };

  A.pickQuestions = (topicId, n, target) => {
    const pool = A.state.questions.filter((q) => q.topicId === topicId && !q.partOf).map((q) => ({ q, k: Math.abs(A.qRating(q) - target) + Math.random() * 150 }));
    pool.sort((a, b) => a.k - b.k);
    const chosen = A.styleMix ? A.styleMix(pool.map((x) => x.q), n, A.examCount(n, A.examShare(topicId))) : pool.slice(0, n).map((x) => x.q);
    for (let i = chosen.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); const t = chosen[i]; chosen[i] = chosen[j]; chosen[j] = t; }
    return chosen;
  };
  A.markQuestion = (q, userR, score) => {
    const e = A.expected(userR, A.qRating(q));
    q.r = Math.round((A.qRating(q) + 16 * (e - score)) * 10) / 10;
    q.n = (q.n || 0) + 1;
    q.c = (q.c || 0) + (score >= 0.5 ? 1 : 0);
  };

  const BAND_BY_NAME = {}; A.BANDS.forEach((b) => { BAND_BY_NAME[b.id] = b.opp; BAND_BY_NAME[b.name.toLowerCase()] = b.opp; });
  A.findSubject = (h) => {
    const x = A.norm(h);
    return A.state.subjects.find((s) => A.norm(s.id) === x || A.norm(s.name) === x) || A.state.subjects.find((s) => x && (A.norm(s.name).indexOf(x) >= 0 || x.indexOf(A.norm(s.name)) >= 0));
  };
  A.findTopicIn = (sub, h) => {
    const x = A.norm(h);
    if (!x) return null;
    return sub.topics.find((t) => A.norm(t.name) === x) || sub.topics.find((t) => A.norm(t.name).indexOf(x) === 0) || sub.topics.find((t) => A.norm(t.name).indexOf(x) >= 0) || sub.topics.find((t) => x.indexOf(A.norm(t.name)) >= 0) ||
      // names a topic had before it was split (store.js): 1.8.4 here, then parts questions go on to 1.8.7 in A.buildQuestion
      (A.INT_SPLIT && x.indexOf(A.norm('Substitution and parts')) >= 0 ? sub.topics.find((t) => t.id === A.INT_SPLIT.sub) : null);
  };

  // turns one item from a pasted JSON list into a question, or returns a string saying what is wrong
  A.buildQuestion = (it) => {
    if (!it || typeof it !== 'object') return 'not an object';
    const type = String(it.type || '').toLowerCase();
    if (!A.TYPES[type]) return 'type must be mcq, num, short or self';
    const text = String(it.q || '').trim();
    if (!text) return 'missing "q"';
    const sub = A.findSubject(it.subject);
    if (!sub) return 'subject "' + it.subject + '" not found';
    const tp = A.findTopicIn(sub, it.topic);
    if (!tp) return 'topic "' + it.topic + '" not found in ' + sub.name;
    const q = { id: A.uid(), subjectId: sub.id, topicId: tp.id, type, q: text, explanation: String(it.explanation || '').trim(), created: Date.now(), n: 0, c: 0 };
    const d = it.difficulty;
    q.r = typeof d === 'number' ? A.clamp(d, 800, 2600) : (BAND_BY_NAME[String(d || '').toLowerCase()] || 1500);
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
    } else {
      if (!Array.isArray(it.scheme) || !it.scheme.length) return 'self needs a "scheme" list of mark points';
      q.scheme = it.scheme.map((p) => String(p));
    }
    return q;
  };
  A.parseQuestions = (text) => {
    let arr;
    try {
      let t = text.trim();
      const m = t.match(/\[[\s\S]*\]/);
      if (m) t = m[0];
      arr = JSON.parse(t);
    } catch (e) { return { error: 'Could not read that as JSON. Paste exactly what Claude replied with, starting with [ and ending with ].' }; }
    if (!Array.isArray(arr)) return { error: 'Expected a list. It should start with [ and end with ].' };
    const added = [], skipped = [];
    arr.forEach((it, i) => { const r = A.buildQuestion(it); if (typeof r === 'string') skipped.push('Item ' + (i + 1) + ': ' + r); else added.push(r); });
    return { added, skipped };
  };

  A.questionPrompt = (subjectId, topicName, n, band) => {
    const s = A.subject(subjectId);
    return `I am revising ${s.name} (${s.board}) and want practice questions for my revision app.
Write ${n} exam-style questions on the topic "${topicName}". Aim for ${band} difficulty overall, with a spread.

Reply with ONLY a JSON array and nothing else. Every item needs "subject": "${s.id}" and "topic": "${topicName}", plus one of these shapes:

{"type":"mcq","q":"...","options":["...","...","...","..."],"answer":0,"difficulty":"standard","explanation":"..."}
  (answer is the index of the correct option, starting at 0)
{"type":"num","q":"...","answer":2.5,"tolerance":0.01,"difficulty":"hard","explanation":"..."}
  (one number as the answer)
{"type":"short","q":"...","answer":"merge sort|mergesort","difficulty":"easy","explanation":"..."}
  (a short text answer, with accepted alternatives separated by |)
{"type":"self","q":"Describe ...","scheme":["mark point 1","mark point 2","mark point 3","mark point 4"],"difficulty":"hard","explanation":"..."}
  (a written answer that I mark myself against the points)

difficulty must be one of: easy, standard, hard, exam, stretch.
Write maths as plain text, not LaTeX: x^2 or x^(n+1) for powers, sqrt(x) for roots, C(7,3) for binomial coefficients, * or a spaced x for times (3 x 4), D_1 for subscripts. Do not put "(4 marks)" in the question text, the app shows the marks. Full rules: docs/question-format.md. Check every answer carefully before you reply.`;
  };

  /* ---------- demo questions ---------- */
  A.demoQuestions = () => {
    const out = [];
    const add = (sid, hint, o) => {
      const sub = A.subject(sid), tp = A.findTopicIn(sub, hint);
      if (!tp) return;
      const q = A.buildQuestion(Object.assign({ subject: sid, topic: tp.name }, o));
      if (typeof q !== 'string') out.push(q);
    };
    add('maths', '1.7.3', { type: 'mcq', q: 'What is d/dx of x^2 e^x ?', options: ['2x e^x', 'x^2 e^x + 2x e^x', 'x^2 e^x', '2x e^x - x^2 e^x'], answer: 1, difficulty: 'standard', explanation: 'Product rule: u = x^2, v = e^x gives x^2 e^x + 2x e^x.' });
    add('maths', '1.7.3', { type: 'num', q: 'Let y = x^3. Find dy/dx when x = 2.', answer: 12, difficulty: 'easy', explanation: 'dy/dx = 3x^2, so 3 x 4 = 12.' });
    add('maths', '1.7.3', { type: 'mcq', q: 'What is d/dx of ln(3x) ?', options: ['3/x', '1/(3x)', '1/x', 'ln 3'], answer: 2, difficulty: 'standard', explanation: 'ln(3x) = ln 3 + ln x, so the derivative is 1/x.' });
    add('maths', '1.7.3', { type: 'num', q: 'Find the gradient of y = (x + 1)^4 at x = 1.', answer: 32, difficulty: 'standard', explanation: 'Chain rule: 4(x + 1)^3 = 4 x 8 = 32.' });
    add('maths', '1.7.3', { type: 'self', q: 'Differentiate y = x^2 / (x + 1) using the quotient rule.', scheme: ['Quotient rule set up: (v u\' - u v\') / v^2', 'u\' = 2x and v\' = 1', 'dy/dx = (x^2 + 2x) / (x + 1)^2'], difficulty: 'hard', explanation: 'Numerator: (x + 1)(2x) - x^2 = x^2 + 2x.' });
    add('maths', '1.8.7', { type: 'mcq', q: 'Using integration by parts, the integral of x e^x dx is', options: ['x e^x - e^x + c', 'x e^x + e^x + c', 'e^x + c', 'x^2 e^x / 2 + c'], answer: 0, difficulty: 'standard', explanation: 'u = x, dv = e^x dx gives x e^x - integral of e^x dx.' });
    add('maths', '1.8.4', { type: 'num', q: 'Evaluate the integral from 0 to 1 of 2x e^(x^2) dx. Give your answer to 3 decimal places.', answer: 1.718, tolerance: 0.001, difficulty: 'hard', explanation: 'Substitute u = x^2: the integral is e - 1 = 1.718.' });
    add('cs', 'Algorithms', { type: 'mcq', q: 'What is the worst case time complexity of a binary search?', options: ['O(n)', 'O(log n)', 'O(n log n)', 'O(1)'], answer: 1, difficulty: 'easy', explanation: 'The search space halves each step.' });
    add('cs', 'Algorithms', { type: 'short', q: 'Which sorting algorithm repeatedly splits the list in half and then merges the sorted halves?', answer: 'merge sort|mergesort', difficulty: 'easy', explanation: 'Merge sort is divide and conquer, O(n log n).' });
    add('cs', 'Algorithms', { type: 'mcq', q: 'Which data structure does a breadth first search use?', options: ['Stack', 'Queue', 'Heap', 'Hash table'], answer: 1, difficulty: 'standard', explanation: 'A queue visits nodes level by level.' });
    add('cs', 'Algorithms', { type: 'self', q: "Describe Dijkstra's algorithm.", scheme: ['Start node distance 0, all others infinity', 'Visit the unvisited node with the smallest distance', 'Update each neighbour if a shorter path is found', 'Mark the visited node as complete', 'Repeat until the destination is visited'], difficulty: 'hard', explanation: 'Greedy shortest path on weighted graphs without negative edges.' });
    add('cs', 'Boolean logic', { type: 'mcq', q: 'NOT (A AND B) is equivalent to', options: ['NOT A AND NOT B', 'NOT A OR NOT B', 'A OR B', 'A AND NOT B'], answer: 1, difficulty: 'standard', explanation: "De Morgan's law." });
    add('econ', 'Elasticity', { type: 'mcq', q: 'If PED is -2.5, a 10% price rise causes quantity demanded to fall by', options: ['4%', '25%', '12.5%', '2.5%'], answer: 1, difficulty: 'standard', explanation: '%change in quantity = PED x %change in price = 2.5 x 10 = 25%.' });
    add('econ', 'Elasticity', { type: 'self', q: 'Explain two factors that affect price elasticity of demand.', scheme: ['Factor 1 identified, such as availability of substitutes', 'Explained: more substitutes make demand more elastic', 'Factor 2 identified, such as time period or necessity', 'Explained: demand is more elastic over a longer time'], difficulty: 'standard', explanation: 'Two developed points score full marks.' });
    add('econ', 'Market failure', { type: 'short', q: 'What name is given to a cost or benefit that falls on a third party who is not part of the transaction?', answer: 'externality|externalities|an externality', difficulty: 'easy', explanation: 'Externalities cause market failure.' });
    return out;
  };

  /* ---------- QUESTION BANK page ---------- */
  A.routes.questions = {
    render(q) {
      const subs = A.state.subjects, bank = A.state.questions;
      const sid = q.s && A.subject(q.s) ? q.s : subs[0].id;
      const counts = subs.map((s) => `<a class="chip ${s.id === sid ? 'on' : ''}" href="#/questions?s=${s.id}" style="text-decoration:none">${A.esc(s.name)} (${bank.filter((x) => x.subjectId === s.id).length})</a>`).join('');
      const list = bank.filter((x) => x.subjectId === sid).sort((a, b) => (a.topicId < b.topicId ? -1 : 1)).slice(0, 60).map((x) => {
        const t = A.topic(x.topicId);
        return `<div class="line"><span class="tag" style="background:${A.color(x.subjectId)}">${x.type.toUpperCase()}</span><div style="flex:1 1 280px;min-width:0"><div style="font-size:15px;font-weight:600">${A.questionMath(x.q, x.subjectId)}</div><div class="mono muted" style="font-size:11px;margin-top:2px">${A.esc(t ? t.topic.name : '')}. RATING ${A.fmt(A.qRating(x))}. ${x.n ? x.c + '/' + x.n + ' RIGHT' : 'NOT ATTEMPTED'}</div></div><button class="btn ghost sm" data-act="delQ" data-id="${x.id}" aria-label="Delete question">Delete</button></div>`;
      }).join('');
      const sub = A.subject(sid);
      const bands = A.BANDS.map((b) => `<option value="${b.name.toLowerCase()}" ${b.id === 'standard' ? 'selected' : ''}>${b.name}</option>`).join('');
      return `<section><h1 class="h1">Question bank</h1><p class="soft" style="font-size:16px;line-height:1.5;margin-top:10px;max-width:640px">Qualifying asks you questions from here. The easiest way to fill it is to ask Claude for questions in a set format and paste the reply in. That costs nothing extra with Claude Pro.</p></section>
        <section class="panel" style="gap:16px"><h2 class="label">Step 1. Ask Claude for questions</h2>
          <form data-form="promptGen" class="fr" style="align-items:flex-end"><label class="f">Subject<select name="subjectId" data-topics="#pt">${A.subjectOptions(sid)}</select></label><label class="f" style="flex:2 1 240px">Topic<select name="topicId" id="pt">${A.topicOptions(sid, '')}</select></label>
          <label class="f" style="flex:0 1 110px">How many<input name="n" type="number" min="3" max="30" value="10" inputmode="numeric"></label><label class="f" style="flex:0 1 160px">Difficulty<select name="band">${bands}</select></label><div><button class="btn sm" type="submit">Make prompt</button></div></form>
          <div id="promptOut"></div></section>
        <form class="panel" data-form="qImport" style="gap:14px"><h2 class="label">Step 2. Paste Claude's reply</h2><textarea name="json" rows="6" required placeholder='[{"type":"mcq","subject":"maths","topic":"...","q":"...", ...}]' aria-label="Claude's JSON reply" style="font-family:var(--mono);font-size:13px"></textarea><div><button class="btn sm" type="submit">Add to question bank</button></div><div id="importOut" class="note"></div></form>
        <details class="panel sm"><summary style="cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:600">Or add one question by hand</summary>
          <form data-form="qAdd" style="display:flex;flex-direction:column;gap:14px;margin-top:10px"><div class="fr"><label class="f">Subject<select name="subjectId" data-topics="#qa">${A.subjectOptions(sid)}</select></label><label class="f" style="flex:2 1 220px">Topic<select name="topicId" id="qa">${A.topicOptions(sid, '')}</select></label>
          <label class="f">Type<select name="type">${Object.keys(A.TYPES).map((k) => `<option value="${k}">${A.TYPES[k]}</option>`).join('')}</select></label><label class="f">Difficulty<select name="band">${bands}</select></label></div>
          <label class="f">Question<textarea name="q" required rows="2" maxlength="800"></textarea></label>
          <label class="f">Options, one per line (multiple choice only)<textarea name="options" rows="4" maxlength="800"></textarea></label>
          <div class="fr"><label class="f">Answer. Multiple choice: option number (1 to 4). Number: the number. Short: the text, alternatives separated by |<input name="answer" maxlength="200"></label><label class="f" style="flex:0 1 160px">Tolerance (number only)<input name="tol" value="0.01" inputmode="decimal"></label></div>
          <label class="f">Mark points, one per line (written only)<textarea name="scheme" rows="3" maxlength="800"></textarea></label><label class="f">Explanation, shown after you answer<textarea name="explanation" rows="2" maxlength="800"></textarea></label>
          <div><button class="btn sm" type="submit">Add question</button></div></form></details>
        <section class="panel"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px"><h2 class="label">${A.esc(sub.name)} questions</h2><div style="display:flex;flex-wrap:wrap;gap:8px">${counts}</div></div>${list || '<p class="note">No questions yet for this subject.</p>'}</section>`;
    }
  };
  A.forms.promptGen = (f) => {
    const t = A.topic(f.topicId.value);
    if (!t) return;
    const text = A.questionPrompt(f.subjectId.value, t.topic.name, parseInt(f.n.value, 10) || 10, f.band.value);
    document.getElementById('promptOut').innerHTML = `<textarea readonly rows="9" id="promptText" style="font-family:var(--mono);font-size:12px" aria-label="Prompt to paste into Claude">${A.esc(text)}</textarea><div style="margin-top:10px"><button class="btn sm" type="button" data-act="copyPrompt">Copy prompt</button></div><p class="note" style="margin-top:8px">Paste this into a Claude chat, then copy Claude's whole reply into Step 2.</p>`;
  };
  A.acts.copyPrompt = () => {
    const el = document.getElementById('promptText');
    if (!el) return;
    const done = () => A.toast('Copied');
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(el.value).then(done, () => { el.select(); document.execCommand('copy'); done(); });
    else { el.select(); document.execCommand('copy'); done(); }
  };
  A.forms.qImport = (f) => {
    const r = A.parseQuestions(f.json.value);
    const out = document.getElementById('importOut');
    if (r.error) { out.innerHTML = `<span class="down">${A.esc(r.error)}</span>`; return; }
    A.state.questions = A.state.questions.concat(r.added);
    A.save();
    out.innerHTML = `<b class="up">${r.added.length} added.</b>${r.skipped.length ? ` <span class="down">${r.skipped.length} skipped:</span><br>${r.skipped.slice(0, 8).map(A.esc).join('<br>')}` : ''}`;
    if (r.added.length) { f.json.value = ''; A.toast(r.added.length + ' questions added'); }
  };
  A.forms.qAdd = (f) => {
    const type = f.type.value, ans = f.answer.value.trim();
    const it = { type, subject: f.subjectId.value, topic: (A.topic(f.topicId.value) || { topic: { name: '' } }).topic.name, q: f.q.value, difficulty: f.band.value, explanation: f.explanation.value };
    if (type === 'mcq') { it.options = f.options.value.split('\n').map((x) => x.trim()).filter(Boolean); it.answer = parseInt(ans, 10) - 1; }
    else if (type === 'num') { it.answer = ans === '' ? NaN : Number(ans); it.tolerance = Number(f.tol.value) || 0.01; }
    else if (type === 'short') it.answer = ans;
    else it.scheme = f.scheme.value.split('\n').map((x) => x.trim()).filter(Boolean);
    const r = A.buildQuestion(it);
    if (typeof r === 'string') { A.toast(r); return; }
    A.state.questions.push(r); A.save(); A.render(); A.toast('Question added');
  };
  A.acts.delQ = (el) => { A.state.questions = A.state.questions.filter((x) => x.id !== el.dataset.id); A.save(); A.render(); };

})();
