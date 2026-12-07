/* Areté connector: a small MCP server that lets Claude read your Areté data and leave questions and notes.
   It runs as a Supabase Edge Function. Claude calls it at  https://<project>.supabase.co/functions/v1/arete-mcp/<your secret>
   It never writes into your app data directly. Questions and notes go into the ascent_inbox table, and the app imports them
   the next time it syncs, using the same checks as a normal paste. Plain JavaScript on purpose, so it can also be tested in Node. */

const norm = (s) => String(s == null ? '' : s).toLowerCase().replace(/[^a-z0-9.\-+ ]/g, ' ').replace(/\s+/g, ' ').trim();
const BANDS = { easy: 1200, standard: 1500, hard: 1800, exam: 2000, stretch: 2300 };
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
  { name: 'arete_overview', description: 'Read the student\'s Areté state: subjects, exam dates, targets, every topic with its rating and when it was last practised, and how many questions each topic has. Call this first so questions are aimed at the weakest topics and use topic names exactly.', inputSchema: { type: 'object', properties: { subject: { type: 'string', description: 'Optional: maths, cs or econ. Leave out for all subjects.' } } } },
  { name: 'bank_summary', description: 'Count the questions in the bank by topic and difficulty band (easy, standard, hard, exam, stretch), to see where the gaps are.', inputSchema: { type: 'object', properties: { subject: { type: 'string' } } } },
  { name: 'read_notes', description: 'Read the student\'s Brain notes. With no title it lists every note title. With a title it returns that note in full, for example the Paper-writing guide or the Mistakes log.', inputSchema: { type: 'object', properties: { title: { type: 'string' } } } },
  { name: 'add_questions', description: 'Add practice questions to the student\'s question bank. Send a JSON array, each item shaped exactly like the Areté import format: {"type":"mcq"|"exam"|"num"|"short"|"self"|"trace","subject":"maths","topic":"<topic name from arete_overview>","subtopic":"...","q":"...","difficulty":"easy|standard|hard|exam|stretch","explanation":"..."} plus options and answer (mcq), marks and scheme (exam), answer and tolerance (num), and so on. Write maths as plain text, not LaTeX: x^2 or x^(n+1) for powers, sqrt(x), C(7,3) for binomial coefficients, a spaced x or * for times. Leave "(n marks)" out of the question text, the app shows marks. Full rules: docs/question-format.md in the repo. Maths exam questions must read like a real Edexcel 9MA0 paper (docs/exam-style.md): set the scene in "q" with plain statements ("A curve C has equation ...", "f(x) = ... where k is a constant", "Given that" with bullet facts, domains like x > 0), then 2 to 4 parts worth 1 to 5 marks each, 4 to 10 marks in total. Use Show that (with the answer given) for a result a later part needs, then Hence. Say the answer form (exact, in the form ..., where A is a constant to be found, to 3 significant figures, in set notation, for 0 <= theta < 360°). Start a question that needs algebra with "In this question you must show all stages of your working. Solutions relying entirely on calculator technology are not acceptable." Put about a third of questions in a context (a model to complete, use, interpret and criticise) and combine two topics where real papers do. No "Consider ...", no question marks, no batches of one-line drills. Put the style source in "source", for example "2022 P1 Q15 style". Never copy a real question. Work out every answer yourself before sending. Questions are checked here, then imported the next time the app syncs.', inputSchema: { type: 'object', properties: { questions: { type: 'array', items: { type: 'object' } } }, required: ['questions'] } },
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
          out.push('- ' + t.name + ' | rating ' + (st && st.n ? Math.round(st.r) : 'unrated') + (st && st.last ? ', last practised ' + days(st.last) + ' days ago' : '') + ' | ' + n + ' questions');
        });
      });
      const ex = (d.exams || []).map((e) => '- ' + (e.name || e.title || JSON.stringify(e)) + (e.date ? ' on ' + e.date : '')).join('\n');
      return out.join('\n') + (ex ? '\n\n## Exams and tests\n' + ex : '') + '\n\nUse the topic names above exactly in "topic". Weaker (lower rated) and unrated topics need the most questions.';
    },
    async bank_summary(a) {
      const d = await loadData(), qs = d.questions || [], out = [];
      (d.subjects || []).filter((s) => !a.subject || findSubject([s], a.subject)).forEach((s) => {
        out.push('## ' + s.name);
        (s.topics || []).forEach((t) => {
          const mine = qs.filter((q) => q.topicId === t.id); if (!mine.length) { out.push('- ' + t.name + ': none'); return; }
          const c = {}; mine.forEach((q) => { const b = bandOf(q.r || 1500) + (q.type === 'exam' ? ' exam' : q.type === 'mcq' ? ' mcq' : ''); c[b] = (c[b] || 0) + 1; });
          out.push('- ' + t.name + ': ' + mine.length + ' (' + Object.keys(c).map((k) => k + ' ' + c[k]).join(', ') + ')');
        });
      });
      return out.join('\n');
    },
    async read_notes(a) {
      const d = await loadData(), notes = d.notes || [];
      if (!a.title) return notes.length ? notes.map((n) => '- ' + n.title).join('\n') : 'The Brain has no notes yet.';
      const n = notes.find((x) => norm(x.title) === norm(a.title)) || notes.find((x) => norm(x.title).indexOf(norm(a.title)) >= 0);
      return n ? '# ' + n.title + '\n\n' + n.body : 'No note called "' + a.title + '". Titles: ' + notes.map((x) => x.title).join(', ');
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
        if (typeof it.difficulty === 'string' && !BANDS[it.difficulty.toLowerCase()]) { bad.push(tag + 'difficulty must be easy, standard, hard, exam or stretch'); return; }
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
    if (m.method === 'initialize') return { jsonrpc: '2.0', id, result: { protocolVersion: (m.params && m.params.protocolVersion) || '2025-03-26', capabilities: { tools: {} }, serverInfo: { name: 'arete', version: '1.0.0' }, instructions: 'Areté is a personal A level revision app. Read the overview before writing questions or flashcards (add_cards), use topic names exactly, verify every answer before sending, and aim at the weakest topics. Write Maths exam questions in real Edexcel style as described in add_questions and docs/exam-style.md: multi-part, set up with statements and Given that, Show that then Hence, stated answer forms, some in context.' } };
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
