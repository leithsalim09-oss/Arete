/* Areté connector: a small MCP server that lets Claude read your Areté data and leave questions and notes.
   It runs as a Supabase Edge Function. Claude calls it at  https://<project>.supabase.co/functions/v1/arete-mcp/<your secret>
   It never writes into your app data directly. Questions and notes go into the ascent_inbox table, and the app imports them
   the next time it syncs, using the same checks as a normal paste. Plain JavaScript on purpose, so it can also be tested in Node. */

const norm = (s) => String(s == null ? '' : s).toLowerCase().replace(/[^a-z0-9.\-+ ]/g, ' ').replace(/\s+/g, ' ').trim();
const BANDS = { easy: 1200, standard: 1500, hard: 1800, exam: 2000, stretch: 2300 };
// Skill or Exam style, the same rules as bank.js in the app (A.guessStyle, A.examShare). See docs/question-styles.md.
const styleOf = (q) => {
  if (q.style === 'exam' || q.style === 'skill') return q.style;
  if (q.source) return 'exam';
  if (['exam', 'self'].indexOf(q.type) < 0) return 'skill';
  if (q.subjectId !== 'maths') return 'exam';
  const marks = q.marks || 0;
  return q.type === 'exam' && Array.isArray(q.parts) && q.parts.length >= 2 && marks >= 5 && !/\?\s*$/.test(String(q.q || '')) ? 'exam' : 'skill';
};
const examShare = (r) => Math.max(0.1, Math.min(0.8, 0.1 + ((r - 1250) / (1900 - 1250)) * 0.7));
// Ranks (grades): the same scale as the app (A.GRADES in data.js, A.GRADE_FLOOR in grades.js, papers.js, test.js).
// A rating at or above a floor reads as that rank. S (2050+) is the top tier above A*. See docs/ranks.md.
const RANK_FLOORS = [['S', 2050], ['A*', 1900], ['A', 1700], ['B', 1550], ['C', 1400], ['D', 1250], ['E', 1100]];
const rankOf = (r) => { for (const [g, f] of RANK_FLOORS) if (r >= f) return g; return 'U'; };
// a topic's rank from its rating never reads as S: S is only earned by passing an S paper in the app
const topicRankOf = (r) => { const g = rankOf(r); return g === 'S' ? 'A*' : g === 'U' ? 'E' : g; };
// "difficulty" may be a rank letter: it is sent as the middle of that rank's rating range
const RANK_R: Record<string, number> = { S: 2125, 'A*': 1975, A: 1800, B: 1625, C: 1475, D: 1325, E: 1175 };
const rankKey = (d) => { const x = String(d).trim().toUpperCase().replace(/\s+/g, '').replace(/STAR$/, '*').replace(/^ASTAR$/, 'A*'); return RANK_R[x] ? x : null; };
const rankIdx = (k) => { const i = RANK_FLOORS.findIndex((x) => k.indexOf(x[0] + ' rank') === 0); return i < 0 ? 99 : i; };
const RANK_TEXT = 'Ranks: every question and every topic has a numeric rating, and Areté reads ratings as ranks (grades), the same scale as A level grades: E from 1100, D from 1250, C from 1400, B from 1550 to 1699, A from 1700 to 1899, A* from 1900 to 2049, and S from 2050 (the top tier above A*, earned on a topic only by passing an S paper). Below 1100 is U. Topic papers and the Test area are set at a rank (for example a B or A paper picks questions rated around 1550 or 1700), and a topic moves up a rank by passing that rank\'s paper. The five difficulty words are only shortcuts for a starting rating: easy 1200 (E), standard 1500 (C), hard 1800 (A), exam 2000 (A*), stretch 2300 (S, beyond the spec). To aim a question at a rank, send "difficulty" as a number inside that rank (for example 1620 for B, 1780 for A, 1950 for A*) or as the rank itself ("B", "A", "A*"), which is sent as the middle of the rank.';
const bandOf = (r) => (r < 1350 ? 'easy' : r < 1650 ? 'standard' : r < 1900 ? 'hard' : r < 2150 ? 'exam' : 'stretch');

const findSubject = (subjects, h) => {
  const x = norm(h);
  return subjects.find((s) => norm(s.id) === x || norm(s.name) === x) || subjects.find((s) => x && (norm(s.name).indexOf(x) >= 0 || x.indexOf(norm(s.name)) >= 0));
};
const findTopic = (sub, h) => {
  const x = norm(h);
  if (!x) return null;
  return sub.topics.find((t) => norm(t.name) === x) || sub.topics.find((t) => norm(t.name).indexOf(x) === 0) || sub.topics.find((t) => norm(t.name).indexOf(x) >= 0) || sub.topics.find((t) => x.indexOf(norm(t.name)) >= 0);
};

const TOOLS = [
  { name: 'arete_overview', description: 'Read the student\'s Areté state: subjects, exam dates, targets, every topic with its rating, its rank (E, D, C, B, A, A* or S; ratings map to ranks as explained in the result) and when it was last practised, and how many questions each topic has at each rank. Call this first so questions are aimed at the weakest topics and use topic names exactly.', inputSchema: { type: 'object', properties: { subject: { type: 'string', description: 'Optional: maths, cs or econ. Leave out for all subjects.' } } } },
  { name: 'bank_summary', description: 'Count the questions in the bank by topic and by rank (E, D, C, B, A, A*, S, read from each question\'s rating: B is 1550 to 1699, A 1700 to 1899, A* 1900 to 2049), with the difficulty band (easy, standard, hard, exam, stretch) too, to see where the gaps are. Areté does have B, A and A* ranks.', inputSchema: { type: 'object', properties: { subject: { type: 'string' } } } },
  { name: 'read_notes', description: 'Read the student\'s Brain notes. With no title it lists every note title. With a title it returns that note in full, for example the Paper-writing guide or the Mistakes log.', inputSchema: { type: 'object', properties: { title: { type: 'string' } } } },
  { name: 'add_questions', description: 'Add practice questions to the student\'s question bank. Send a JSON array, each item shaped exactly like the Areté import format: {"type":"mcq"|"exam"|"num"|"short"|"self"|"trace","subject":"maths","topic":"<topic name from arete_overview>","subtopic":"...","q":"...","difficulty":"easy|standard|hard|exam|stretch" or a rating number such as 1620, or a rank "B"|"A"|"A*","style":"skill"|"exam","explanation":"..."} plus options and answer (mcq), marks and scheme (exam), answer and tolerance (num), and so on. Ranks: questions are rated, and a rating reads as a rank: C 1400 to 1549, B 1550 to 1699, A 1700 to 1899, A* 1900 to 2049, S 2050 and up. To aim at a rank, give "difficulty" as a number inside it or as the rank letter (sent as the middle of the rank). Write maths as plain text, not LaTeX: x^2 or x^(n+1) for powers, sqrt(x), C(7,3) for binomial coefficients, a spaced x or * for times. Leave "(n marks)" out of the question text, the app shows marks. Full rules: docs/question-format.md in the repo. Maths exam style questions must read like a real Edexcel 9MA0 paper (docs/exam-style.md): set the scene in "q" with plain statements ("A curve C has equation ...", "f(x) = ... where k is a constant", "Given that" with bullet facts, domains like x > 0), then 2 to 4 parts worth 1 to 5 marks each, 4 to 10 marks in total. Use Show that (with the answer given) for a result a later part needs, then Hence. Say the answer form (exact, in the form ..., where A is a constant to be found, to 3 significant figures, in set notation, for 0 <= theta < 360°). Start a question that needs algebra with "In this question you must show all stages of your working. Solutions relying entirely on calculator technology are not acceptable." Put about a third of questions in a context (a model to complete, use, interpret and criticise) and combine two topics where real papers do. No "Consider ...", no question marks, no batches of one-line drills. Every question must say "style": "skill" for a drill on one method like a class test (short, 1 to 4 marks, one or two parts, straight to the method, no long scene setting) or "exam" for a question written like a real paper as above. arete_overview shows how much of each topic should be exam style: lower rated topics need more skill drills, and topic papers use only exam style. For an exam style question modelled on a real paper, put the source in "source", for example "2022 P1 Q15 style". Never copy a real question. Mark schemes must read like an Edexcel mark scheme (docs/mark-schemes.md): one row per mark, ["M1","..."], ["dM1","..."], ["A1","..."], ["B1","..."], each row stating the actual expression or value it needs with the question\'s numbers, never just a description. M rows name the method and show it applied (["M1","u = x, dv/dx = cos 4x, so v = (1/4) sin 4x"], ["M1","dy/dx = 3(2x + 1)^2 x 2"]); A rows give the exact result (["A1","(x/4) sin 4x - ∫(1/4) sin 4x dx"], ["A1","x = 3/2, y = -5"]); the last A1 gives the final answer with its form and cao, oe, awrt or cso (for a show-that, cso). Use ["dM1",...] for a method that needs the previous M mark, and ["", "..."] (0 marks) for an accepted alternative or a note. Stats and mechanics reasons give the actual statement in context (["A1","0.0571 > 0.05 so insufficient evidence to reject H0: no evidence the mean time has increased"]). Work out every answer yourself before sending. To replace a mark scheme on a question already saved (see read_questions), send it again with exactly the same "q" text: it updates that question and keeps its progress. Questions are checked here, then imported the next time the app syncs.', inputSchema: { type: 'object', properties: { questions: { type: 'array', items: { type: 'object' } } }, required: ['questions'] } },
  { name: 'read_questions', description: 'Read the questions already saved in one topic of the student\'s bank (the ones Claude or the student added; the built-in generated packs are not included), as JSON in the add_questions format with their mark schemes. Each question shows "difficulty" (its current rating) and "rank" (the rank that rating reads as: B 1550 to 1699, A 1700 to 1899, A* 1900 to 2049, S 2050 and up). Use it to check or improve questions written earlier: to replace a question\'s mark scheme, send it again with add_questions with exactly the same "q" text and the new scheme or parts. It keeps the question\'s progress. Returns at most 40 at a time; use "offset" for the next page. "since" (YYYY-MM-DD) keeps only questions added on or after that day.', inputSchema: { type: 'object', properties: { topic: { type: 'string' }, subject: { type: 'string' }, since: { type: 'string' }, offset: { type: 'number' } }, required: ['topic'] } },
  { name: 'add_cards', description: 'Add Anki-style flashcards to the student\'s Areté decks. Send "cards", a JSON array of up to 100 items: {"deck":"Economics::Supply side","subject":"econ","topic":"<topic name from arete_overview, optional>","type":"basic"|"reversed"|"cloze"|"scheme","front":"...","back":"...","tags":["econ"],"points":["mark point", "..."] (scheme only),"diagram":{...} (optional, the same diagram format as add_questions),"diagramSide":"back"|"front"}. Cloze fronts use {{c1::answer}} or {{c1::answer::hint}}, one card per number. Simple HTML is allowed (b, i, br, ul, li, sub, sup, img with an https src). A card whose front already exists in that deck is updated and keeps its progress. Full format: docs/flashcards.md in the repo.', inputSchema: { type: 'object', properties: { cards: { type: 'array', items: { type: 'object' } } }, required: ['cards'] } },
  { name: 'add_note', description: 'Save a note into the student\'s Brain (Markdown, with #tags and [[links]]). Use it for summaries, plans and corrected explanations.', inputSchema: { type: 'object', properties: { title: { type: 'string' }, body: { type: 'string' } }, required: ['title', 'body'] } }
];

export function makeHandler(env, doFetch) {
  const rest = (path, opt) => doFetch(env.SUPABASE_URL + '/rest/v1/' + path, Object.assign({}, opt, { headers: Object.assign({ apikey: env.SUPABASE_SERVICE_ROLE_KEY, Authorization: 'Bearer ' + env.SUPABASE_SERVICE_ROLE_KEY, 'Content-Type': 'application/json' }, (opt && opt.headers) || {}) }));
  const loadData = async () => {
    const r = await rest('ascent_data?select=data,updated_at&user_id=eq.' + env.ARETE_USER_ID);
    if (!r.ok) throw new Error('Could not read Areté data (' + r.status + ')');
    const rows = await r.json();
    if (!rows.length) throw new Error('No Areté data in the cloud yet. Open Areté, sign in and sync once, then try again.');
    return rows[0].data || {};
  };
  const days = (ts) => (ts ? Math.max(0, Math.round((Date.now() - ts) / 86400000)) : null);

  const tools = {
    async arete_overview(a) {
      const d = await loadData(), qs = d.questions || [], out = [];
      (d.subjects || []).filter((s) => !a.subject || findSubject([s], a.subject)).forEach((s) => {
        out.push('## ' + s.name + ' (id ' + s.id + ', ' + (s.board || '') + ')  target ' + (s.target || '?') + (s.examDate ? ', exam ' + s.examDate : ''));
        (s.topics || []).forEach((t) => {
          const st = (d.ratings || {})[t.id], n = qs.filter((q) => q.topicId === t.id).length;
          const mine = qs.filter((q) => q.topicId === t.id), nEx = mine.filter((q) => styleOf(q) === 'exam').length;
          const rk = {}; mine.forEach((q) => { const g = rankOf(q.r || 1500); rk[g] = (rk[g] || 0) + 1; });
          const rkTxt = RANK_FLOORS.map((x) => x[0]).concat('U').filter((g) => rk[g]).map((g) => g + ' ' + rk[g]).join(', ');
          out.push('- ' + t.name + ' | rating ' + (st && st.n ? Math.round(st.r) + ' (rank ' + (st.g || topicRankOf(st.r)) + ')' : 'unrated') + (st && st.last ? ', last practised ' + days(st.last) + ' days ago' : '') + ' | ' + n + ' questions (' + (n - nEx) + ' skill, ' + nEx + ' exam style' + (rkTxt ? '; by rank ' + rkTxt : '') + ') | laps are ' + Math.round(examShare(st && st.n ? st.r : 1200) * 100) + '% exam style');
        });
      });
      const ex = (d.exams || []).map((e) => '- ' + (e.name || e.title || JSON.stringify(e)) + (e.date ? ' on ' + e.date : '')).join('\n');
      return out.join('\n') + (ex ? '\n\n## Exams and tests\n' + ex : '') + '\n\n' + RANK_TEXT + ' A topic\'s rank shown above is its earned grade where it has one, otherwise the rank its rating reads as.' + '\n\nUse the topic names above exactly in "topic". Weaker (lower rated) and unrated topics need the most questions. Every question is "style":"skill" (a short drill on one method, like a class test) or "style":"exam" (written like a real exam paper). Qualifying mixes them by the topic rating as shown, and topic papers use only exam style, so match the style to what the topic needs.';
    },
    async bank_summary(a) {
      const d = await loadData(), qs = d.questions || [], out = [];
      (d.subjects || []).filter((s) => !a.subject || findSubject([s], a.subject)).forEach((s) => {
        out.push('## ' + s.name);
        (s.topics || []).forEach((t) => {
          const mine = qs.filter((q) => q.topicId === t.id); if (!mine.length) { out.push('- ' + t.name + ': none'); return; }
          const c = {}; mine.forEach((q) => { const b = rankOf(q.r || 1500) + ' rank, ' + bandOf(q.r || 1500) + (q.type === 'exam' ? ' exam' : q.type === 'mcq' ? ' mcq' : '') + (styleOf(q) === 'exam' ? ' (exam style)' : ' (skill)'); c[b] = (c[b] || 0) + 1; });
          out.push('- ' + t.name + ': ' + mine.length + ' (' + Object.keys(c).sort((x, y) => rankIdx(x) - rankIdx(y)).map((k) => k + ' ' + c[k]).join(', ') + ')');
        });
      });
      return out.join('\n') + '\n\n' + RANK_TEXT;
    },
    async read_notes(a) {
      const d = await loadData(), notes = d.notes || [];
      if (!a.title) return notes.length ? notes.map((n) => '- ' + n.title).join('\n') : 'The Brain has no notes yet.';
      const n = notes.find((x) => norm(x.title) === norm(a.title)) || notes.find((x) => norm(x.title).indexOf(norm(a.title)) >= 0);
      return n ? '# ' + n.title + '\n\n' + n.body : 'No note called "' + a.title + '". Titles: ' + notes.map((x) => x.title).join(', ');
    },
    async read_questions(a) {
      const d = await loadData(), subs = d.subjects || [];
      const ss = a.subject ? [findSubject(subs, a.subject)].filter(Boolean) : subs;
      let t = null, s = null;
      ss.forEach((x) => { const f = !t && findTopic(x, a.topic); if (f) { t = f; s = x; } });
      if (!t) throw new Error('Topic "' + a.topic + '" not found. Call arete_overview for the exact names.');
      const from = a.since ? Date.parse(String(a.since)) : 0;
      const all = (d.questions || []).filter((q) => q.topicId === t.id && !q.pack && (!from || (q.created || 0) >= from));
      const off = Math.max(0, Math.floor(Number(a.offset) || 0)), page = all.slice(off, off + 40);
      const out = page.map((q) => {
        const o: Record<string, unknown> = { type: q.type, subject: s.id, topic: t.name, subtopic: q.subtopic, q: q.q, style: styleOf(q), difficulty: Math.round(q.r || 1500), rank: rankOf(q.r || 1500), marks: q.marks };
        ['detail', 'source', 'explanation', 'options', 'answer', 'scheme', 'parts', 'trace', 'diagram', 'code'].forEach((f) => { if (q[f] != null && q[f] !== '') o[f] = q[f]; });
        if (q.tol != null) o.tolerance = q.tol;
        o.added = q.created ? new Date(q.created).toISOString().slice(0, 10) : undefined;
        return o;
      });
      return (all.length ? 'Questions ' + (off + 1) + ' to ' + (off + page.length) + ' of ' + all.length + ' in ' + t.name + (off + page.length < all.length ? ' (send offset ' + (off + page.length) + ' for more)' : '') + ':\n' : 'No saved questions in ' + t.name + (from ? ' since ' + a.since : '') + '.') + (page.length ? JSON.stringify(out) : '');
    },
    async add_questions(a) {
      const items = a.questions;
      if (!Array.isArray(items) || !items.length) throw new Error('questions must be a non-empty array');
      if (items.length > 40) throw new Error('Send at most 40 questions at a time');
      const d = await loadData(), subs = d.subjects || [], bad = [], good = [];
      items.forEach((it, i) => {
        const tag = 'Question ' + (i + 1) + ': ';
        if (!it || typeof it !== 'object') { bad.push(tag + 'not an object'); return; }
        if (!String(it.q || '').trim()) { bad.push(tag + 'missing "q"'); return; }
        const s = findSubject(subs, it.subject); if (!s) { bad.push(tag + 'subject "' + it.subject + '" not found. Use ' + subs.map((x) => x.id).join(', ')); return; }
        if (!findTopic(s, it.topic)) { bad.push(tag + 'topic "' + it.topic + '" not found in ' + s.name + '. Call arete_overview for the exact names.'); return; }
        const t = String(it.type || '').toLowerCase();
        if (['mcq', 'exam', 'num', 'short', 'self', 'trace'].indexOf(t) < 0) { bad.push(tag + 'type must be mcq, exam, num, short, self or trace'); return; }
        if (t === 'mcq' && (!Array.isArray(it.options) || it.options.length < 2 || !Number.isInteger(Number(it.answer)) || Number(it.answer) < 0 || Number(it.answer) >= it.options.length)) { bad.push(tag + 'mcq needs options and answer as the index of the correct option, starting at 0'); return; }
        if (typeof it.difficulty === 'string' && rankKey(it.difficulty)) it.difficulty = RANK_R[rankKey(it.difficulty)];
        else if (typeof it.difficulty === 'string' && /^\s*\d{3,4}\s*$/.test(it.difficulty)) it.difficulty = Number(it.difficulty);
        if (typeof it.difficulty === 'string' && !BANDS[it.difficulty.toLowerCase()]) { bad.push(tag + 'difficulty must be easy, standard, hard, exam, stretch, a rating number such as 1650, or a rank (E, D, C, B, A, A*, S)'); return; }
        const style = String(it.style || '').toLowerCase().replace(/[^a-z]/g, '');
        if (style !== 'skill' && style !== 'exam' && style !== 'examstyle') { bad.push(tag + '"style" must be "skill" (a short drill on one method) or "exam" (written like a real paper)'); return; }
        it.style = style === 'skill' ? 'skill' : 'exam';
        good.push(it);
      });
      if (good.length) {
        const r = await rest('ascent_inbox', { method: 'POST', body: JSON.stringify({ user_id: env.ARETE_USER_ID, kind: 'questions', payload: good }) });
        if (!r.ok) throw new Error('Could not save to the inbox (' + r.status + '). Has the inbox SQL been run in Supabase?');
      }
      return 'Queued ' + good.length + ' of ' + items.length + ' questions. They appear in the student\'s Areté bank the next time the app is opened and synced.' + (bad.length ? '\nNot queued:\n' + bad.join('\n') + '\nFix those and send them again.' : '');
    },
    async add_cards(a) {
      const items = a.cards;
      if (!Array.isArray(items) || !items.length) throw new Error('cards must be a non-empty array');
      if (items.length > 100) throw new Error('Send at most 100 cards at a time');
      const d = await loadData(), subs = d.subjects || [], bad = [], good = [];
      items.forEach((it, i) => {
        const tag = 'Card ' + (i + 1) + ': ';
        if (!it || typeof it !== 'object') { bad.push(tag + 'not an object'); return; }
        const front = String(it.front || '').trim(), t = String(it.type || 'basic').toLowerCase();
        if (!front) { bad.push(tag + 'missing "front"'); return; }
        if (['basic', 'reversed', 'cloze', 'scheme'].indexOf(t) < 0) { bad.push(tag + 'type must be basic, reversed, cloze or scheme'); return; }
        if (t === 'cloze' && !/\{\{c\d+::/.test(front)) { bad.push(tag + 'a cloze front needs {{c1::answer}}'); return; }
        if (t === 'scheme' && !(Array.isArray(it.points) && it.points.length)) { bad.push(tag + 'a scheme card needs "points"'); return; }
        if ((t === 'basic' || t === 'reversed') && !String(it.back || '').trim() && !it.diagram) { bad.push(tag + 'missing "back"'); return; }
        if (it.subject && !findSubject(subs, it.subject)) { bad.push(tag + 'subject "' + it.subject + '" not found. Use ' + subs.map((x) => x.id).join(', ')); return; }
        if (it.diagram && (typeof it.diagram !== 'object' || ['axes', 'logic', 'svg'].indexOf(it.diagram.type) < 0)) { bad.push(tag + 'diagram type must be axes, logic or svg'); return; }
        good.push(it);
      });
      if (good.length) {
        const r = await rest('ascent_inbox', { method: 'POST', body: JSON.stringify({ user_id: env.ARETE_USER_ID, kind: 'cards', payload: good }) });
        if (!r.ok) throw new Error('Could not save to the inbox (' + r.status + '). Has the inbox SQL been run in Supabase?');
      }
      const decks = {}; (d.cards || []).forEach((c) => { decks[c.deck || 'Default'] = (decks[c.deck || 'Default'] || 0) + 1; });
      return 'Queued ' + good.length + ' of ' + items.length + ' cards. They appear in the student\'s Cards page the next time the app syncs.' + (bad.length ? '\nNot queued:\n' + bad.join('\n') : '') + (Object.keys(decks).length ? '\nExisting decks: ' + Object.keys(decks).map((k) => k + ' (' + decks[k] + ')').join(', ') : '');
    },
    async add_note(a) {
      const title = String(a.title || '').trim(), body = String(a.body || '');
      if (!title || !body.trim()) throw new Error('A note needs a title and a body');
      const r = await rest('ascent_inbox', { method: 'POST', body: JSON.stringify({ user_id: env.ARETE_USER_ID, kind: 'note', payload: { title: title.slice(0, 120), body: body.slice(0, 60000) } }) });
      if (!r.ok) throw new Error('Could not save to the inbox (' + r.status + ')');
      return 'Note "' + title + '" queued. It appears in the Brain the next time the app syncs.';
    }
  };

  const J = (obj, status) => new Response(JSON.stringify(obj), { status: status || 200, headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' } });
  const rpc = async (m) => {
    const id = m.id;
    if (m.method === 'initialize') return { jsonrpc: '2.0', id, result: { protocolVersion: (m.params && m.params.protocolVersion) || '2025-03-26', capabilities: { tools: {} }, serverInfo: { name: 'arete', version: '1.1.0' }, instructions: 'Areté is a personal A level revision app. Read the overview before writing questions or flashcards (add_cards), use topic names exactly, verify every answer before sending, and aim at the weakest topics. Areté has ranks: every question and topic rating reads as a rank E, D, C, B (1550+), A (1700+), A* (1900+) or S (2050+), and papers and the Test area are set at a rank, so aim difficulty at the rank asked for (a rating number or the rank letter). Tag every question "style":"skill" (a drill) or "style":"exam" (real paper style), matching the mix arete_overview shows. Write Maths exam style questions in real Edexcel style as described in add_questions and docs/exam-style.md: multi-part, set up with statements and Given that, Show that then Hence, stated answer forms, some in context.' } };
    if (m.method === 'ping') return { jsonrpc: '2.0', id, result: {} };
    if (m.method === 'tools/list') return { jsonrpc: '2.0', id, result: { tools: TOOLS } };
    if (m.method === 'tools/call') {
      const name = m.params && m.params.name, f = tools[name];
      if (!f) return { jsonrpc: '2.0', id, error: { code: -32602, message: 'Unknown tool ' + name } };
      try { return { jsonrpc: '2.0', id, result: { content: [{ type: 'text', text: String(await f((m.params && m.params.arguments) || {})) }] } }; }
      catch (e) { return { jsonrpc: '2.0', id, result: { isError: true, content: [{ type: 'text', text: String(e.message || e) }] } }; }
    }
    return { jsonrpc: '2.0', id, error: { code: -32601, message: 'Method not found' } };
  };

  return async (req) => {
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*', 'Access-Control-Allow-Methods': 'POST, GET, OPTIONS' } });
    const seg = new URL(req.url).pathname.split('/').filter(Boolean).pop() || '';
    if (!env.ARETE_TOKEN || env.ARETE_TOKEN.length < 24 || seg !== env.ARETE_TOKEN) return J({ error: 'Not found' }, 404);
    if (req.method !== 'POST') return J({ error: 'Use POST' }, 405);
    let body; try { body = await req.json(); } catch (e) { return J({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } }, 400); }
    if (Array.isArray(body)) { const out = (await Promise.all(body.filter((m) => m.id !== undefined).map(rpc))); return out.length ? J(out) : new Response(null, { status: 202 }); }
    if (body.id === undefined) return new Response(null, { status: 202 }); // a notification such as notifications/initialized
    return J(await rpc(body));
  };
}

// when Supabase runs this file
if (typeof Deno !== 'undefined') {
  const env = { SUPABASE_URL: Deno.env.get('SUPABASE_URL'), SUPABASE_SERVICE_ROLE_KEY: Deno.env.get('SUPABASE_SERVICE_ROLE_KEY'), ARETE_USER_ID: Deno.env.get('ARETE_USER_ID'), ARETE_TOKEN: Deno.env.get('ARETE_TOKEN') };
  Deno.serve(makeHandler(env, fetch));
}
