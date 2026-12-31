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
const bandOf = (r) => (r < 1350 ? 'easy' : r < 1650 ? 'standard' : r < 1900 ? 'hard' : r < 2150 ? 'exam' : 'stretch');

// Every question a topic has: the saved ones, and the built-in ones the app counted (A.packCounts in bank.js), by "band|type|style"
const countsOf = (d, topicId) => {
  const c = {}, built = (d.packCounts || {})[topicId] || {}, sum = (o) => Object.values(o).reduce((a, n) => a + n, 0);
  (d.questions || []).forEach((q) => { if (q.topicId !== topicId) return; const k = [bandOf(q.r || 1500), q.type === 'exam' || q.type === 'mcq' ? q.type : '', styleOf(q)].join('|'); c[k] = (c[k] || 0) + 1; });
  Object.keys(built).forEach((k) => { c[k] = (c[k] || 0) + built[k]; });
  return { c, n: sum(c), built: sum(built), exam: Object.keys(c).reduce((a, k) => a + (/\|exam$/.test(k) ? c[k] : 0), 0) };
};
const PACK_NOTE = (d) => (d.packCounts
  ? 'The counts include Areté\'s built-in questions, but not the unseen papers. read_questions shows only the saved ones.'
  : 'WARNING: these counts leave out Areté\'s built-in questions, thousands of them, so a topic showing 0 or none may already have plenty. They are counted once Areté has been opened and synced on its latest version.');

// the start of the card day, 4am in London, the same as F.dayStart in flashcards.js (this server's clock is UTC)
const cardDay = (ts) => {
  const wall = (t) => { const p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/London', hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric' }).formatToParts(t).forEach((x) => { p[x.type] = +x.value; }); return p; };
  const w = wall(ts), day = Date.UTC(w.year, w.month - 1, w.day - (w.hour < 4 ? 1 : 0), 4);
  return wall(day).hour === 4 ? day : day - 3600000; // an hour earlier in summer time
};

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
  { name: 'arete_overview', description: 'Read the student\'s Areté state: subjects, exam dates, targets, every topic with its rating and when it was last practised, and how many questions each topic has, built-in ones included. Call this first so questions are aimed at the weakest topics and use topic names exactly.', inputSchema: { type: 'object', properties: { subject: { type: 'string', description: 'Optional: maths, cs or econ. Leave out for all subjects.' } } } },
  { name: 'bank_summary', description: 'Count the questions in the bank by topic and difficulty band (easy, standard, hard, exam, stretch), built-in questions included, to see where the gaps are.', inputSchema: { type: 'object', properties: { subject: { type: 'string' } } } },
  { name: 'read_notes', description: 'Read the student\'s Brain notes. With no title it lists every note title. With a title it returns that note in full, for example the Paper-writing guide or the Mistakes log.', inputSchema: { type: 'object', properties: { title: { type: 'string' } } } },
  { name: 'add_questions', description: 'Add practice questions to the student\'s question bank. Send a JSON array, each item shaped exactly like the Areté import format: {"type":"mcq"|"exam"|"num"|"short"|"self"|"trace","subject":"maths","topic":"<topic name from arete_overview>","subtopic":"...","q":"...","difficulty":"easy|standard|hard|exam|stretch","style":"skill"|"exam","explanation":"..."} plus options and answer (mcq), marks and scheme (exam), answer and tolerance (num), and so on. Write maths as plain text, not LaTeX: x^2 or x^(n+1) for powers, sqrt(x), C(7,3) for binomial coefficients, a spaced x or * for times. Leave "(n marks)" out of the question text, the app shows marks. Full rules: docs/question-format.md in the repo. Maths exam style questions must read like a real Edexcel 9MA0 paper (docs/exam-style.md): set the scene in "q" with plain statements ("A curve C has equation ...", "f(x) = ... where k is a constant", "Given that" with bullet facts, domains like x > 0), then 2 to 4 parts worth 1 to 5 marks each, 4 to 10 marks in total. Use Show that (with the answer given) for a result a later part needs, then Hence. Say the answer form (exact, in the form ..., where A is a constant to be found, to 3 significant figures, in set notation, for 0 <= theta < 360°). Start a question that needs algebra with "In this question you must show all stages of your working. Solutions relying entirely on calculator technology are not acceptable." Put about a third of questions in a context (a model to complete, use, interpret and criticise) and combine two topics where real papers do. No "Consider ...", no question marks, no batches of one-line drills. Every question must say "style": "skill" for a drill on one method like a class test (short, 1 to 4 marks, one or two parts, straight to the method, no long scene setting) or "exam" for a question written like a real paper as above. arete_overview shows how much of each topic should be exam style: lower rated topics need more skill drills, and topic papers use only exam style. Before writing Maths questions, read the Brain note "Edexcel replication guide" (read_notes) and the Brain #reference note for each real paper you are twinning (for example "Edexcel 2022 Paper 1"); in the repo they are docs/edexcel-replication.md and docs/papers/. Every exam style question must be a twin of a real Edexcel question: same structure, wording, part marks, kind of numbers and difficulty, with a different function or context, and must name that question in "source", for example "2022 P1 Q8". Do not reuse a real question\'s exact expression and numbers. Mark schemes must read like an Edexcel mark scheme (docs/mark-schemes.md): one row per mark, ["M1","..."], ["dM1","..."], ["A1","..."], ["B1","..."], each row stating the actual expression or value it needs with the question\'s numbers, never just a description. M rows name the method and show it applied (["M1","u = x, dv/dx = cos 4x, so v = (1/4) sin 4x"], ["M1","dy/dx = 3(2x + 1)^2 x 2"]); A rows give the exact result (["A1","(x/4) sin 4x - ∫(1/4) sin 4x dx"], ["A1","x = 3/2, y = -5"]); the last A1 gives the final answer with its form and cao, oe, awrt or cso (for a show-that, cso). Use ["dM1",...] for a method that needs the previous M mark, and ["", "..."] (0 marks) for an accepted alternative or a note. Stats and mechanics reasons give the actual statement in context (["A1","0.0571 > 0.05 so insufficient evidence to reject H0: no evidence the mean time has increased"]). Work out every answer yourself before sending. To replace a mark scheme on a question already saved (see read_questions), send it again with exactly the same "q" text: it updates that question and keeps its progress. Questions are checked here, then imported the next time the app syncs.', inputSchema: { type: 'object', properties: { questions: { type: 'array', items: { type: 'object' } } }, required: ['questions'] } },
  { name: 'read_questions', description: 'Read the questions already saved in one topic of the student\'s bank (the ones Claude or the student added; the built-in generated packs are not included), as JSON in the add_questions format with their mark schemes. Use it to check or improve questions written earlier: to replace a question\'s mark scheme, send it again with add_questions with exactly the same "q" text and the new scheme or parts. It keeps the question\'s progress. Returns at most 40 at a time; use "offset" for the next page. "since" (YYYY-MM-DD) keeps only questions added on or after that day.', inputSchema: { type: 'object', properties: { topic: { type: 'string' }, subject: { type: 'string' }, since: { type: 'string' }, offset: { type: 'number' } }, required: ['topic'] } },
  { name: 'add_cards', description: 'Add Anki-style flashcards to the student\'s Areté decks. Send "cards", a JSON array of up to 100 items: {"deck":"Economics::Supply side","subject":"econ","topic":"<topic name from arete_overview, optional>","type":"basic"|"reversed"|"cloze"|"scheme","front":"...","back":"...","tags":["econ"],"points":["mark point", "..."] (scheme only),"diagram":{...} (optional, the same diagram format as add_questions),"diagramSide":"back"|"front"}. Cloze fronts use {{c1::answer}} or {{c1::answer::hint}}, one card per number. Simple HTML is allowed (b, i, br, ul, li, sub, sup, img with an https src). A card whose front already exists in that deck is updated and keeps its progress. To change a front without losing progress add "replaces":"<old front>"; to delete a card send it with "delete":true. Full format: docs/flashcards.md in the repo.', inputSchema: { type: 'object', properties: { cards: { type: 'array', items: { type: 'object' } } }, required: ['cards'] } },
  { name: 'add_lesson', description: 'Add a lesson from the student\'s teacher (a PDF or OneNote page) to the Lessons page. First read the Brain note "How to send a lesson to Areté" (read_notes) for the rules and every field. Use only what is on the slides, in the teacher\'s order and words, with no explanations of your own, and look at every page as an image. Send "lesson": {"title","subject","date","slides","topics":["..."],"board":["LaTeX"],"parts":[{"name","slide","teach":[{"heading","text","formula","steps"}],"ask":[{"q":["..."],"parts":[{"q","marks","working":["..."]}],"working":["..."],"marks","workingSlide","onlyAnswer","correction"}]}]}. Leave out "workingSlide" when the working is not on the slides, give "onlyAnswer" when they only show the answer, and use "correction" when an answer on them is wrong. The same title again replaces the lesson; "more": true adds parts to it.', inputSchema: { type: 'object', properties: { lesson: { type: 'object' } }, required: ['lesson'] } },
  { name: 'cards_to_fix', description: 'The flashcards the student said were wrong while playing them ("fix my cards"): their comment, what they answered, the mark Areté gave, and each card as JSON. Read the Brain note "How to fix a card in Areté" (read_notes) before fixing one, then send each fix with fix_card.', inputSchema: { type: 'object', properties: {} } },
  { name: 'card_progress', description: 'Read how the student is doing on their flashcards: the cards answered today and how each went, the started cards due again today, the cards missed most in the last 30 days, and the last 7 days by subject. Read only. Use it to choose what to teach next, or when they ask about their cards.', inputSchema: { type: 'object', properties: { subject: { type: 'string', description: 'Optional: maths, cs or econ. Leave out for all subjects.' }, topic: { type: 'string', description: 'Optional: a topic name from arete_overview.' } } } },
  { name: 'mark_revised', description: 'Mark a topic, or only some of its parts, as revised, when the student asks you to or has just finished it with you. Its cards then join Today and Qualifying asks about it. "parts" is the full list of the parts that are done, spelt as in Areté (arete_overview shows the parts done so far, and a wrong name comes back there with the right ones). Leave "parts" out only when the whole topic is done. "undo": true takes it back. It cannot change ratings, grades or card progress.', inputSchema: { type: 'object', properties: { subject: { type: 'string' }, topic: { type: 'string', description: 'The exact topic name from arete_overview.' }, parts: { type: 'array', items: { type: 'string' } }, undo: { type: 'boolean' } }, required: ['subject', 'topic'] } },
  { name: 'set_test_topics', description: 'Pick the topics of a coming school test, when the student has told you what is on it. It replaces the topics already picked. It works only on school tests, never on the real exams.', inputSchema: { type: 'object', properties: { subject: { type: 'string' }, date: { type: 'string', description: 'The date of the test, YYYY-MM-DD, from arete_overview.' }, topics: { type: 'array', items: { type: 'string' }, description: 'Every topic on the test, with exact names from arete_overview.' } }, required: ['subject', 'date', 'topics'] } },
  { name: 'change_today', description: 'Change the Revise list for today when the student asks: put a topic off ("off"), add one ("on"), or swap them by sending both. "until" is the day the topic put off comes back (YYYY-MM-DD, up to 21 days ahead and before its exam). Without it, it is off today only and comes first tomorrow. With no "on", Areté puts the next topic in its place. Use it only when the student asks. It does not mark anything as revised, and cannot change ratings, grades or card progress.', inputSchema: { type: 'object', properties: { off: { type: 'string', description: 'The exact name of the topic to put off, from arete_overview.' }, until: { type: 'string', description: 'YYYY-MM-DD, the day it comes back.' }, on: { type: 'string', description: 'The exact name of the topic to do today.' } } } },
  { name: 'change_app', description: 'Change other things in Areté when the student asks. "do" is one of: "tick" (topic; today\'s share on Revise is done, "undo": true takes it back), "dayOff" ("off": true or false for today), "addTest" (subject, name, date, topics), "moveTest" (subject, date, newDate), "removeTest" (subject, date), "editNote" (title, body: the whole new text), "deleteNote" (title), "undo" (puts back the last change made here or with change_progress, except tick and dayOff). School tests and mocks only, never the real exams. Say what will change before deleting or replacing anything.', inputSchema: { type: 'object', properties: { do: { type: 'string', enum: ['tick', 'dayOff', 'addTest', 'moveTest', 'removeTest', 'editNote', 'deleteNote', 'undo'] }, subject: { type: 'string' }, topic: { type: 'string', description: 'The exact topic name from arete_overview.' }, undo: { type: 'boolean' }, off: { type: 'boolean' }, name: { type: 'string' }, date: { type: 'string', description: 'YYYY-MM-DD' }, newDate: { type: 'string', description: 'YYYY-MM-DD' }, topics: { type: 'array', items: { type: 'string' } }, title: { type: 'string' }, body: { type: 'string' } }, required: ['do'] } },
  { name: 'change_progress', description: 'Change a topic\'s rating or grade, or its flashcard progress. FIRST tell the student exactly what would change, with the old and new value, and wait for a clear yes to that change in this conversation. A general yes to having the control is not enough. "agreed" is what they said, in their words. Never use it to make a rating look better than the work behind it: say so if you think it would. "do" is "rating" ("to": 800 to 2400), "grade" ("to": "B", "A", "A*", "S" or "" for none) or "cards" ("to": "new" starts them again, "today" makes them due, "off" and "on" switch them; "fronts" lists the cards, leave it out for all of the topic). change_app with "undo" puts it back.', inputSchema: { type: 'object', properties: { do: { type: 'string', enum: ['rating', 'grade', 'cards'] }, topic: { type: 'string', description: 'The exact topic name from arete_overview.' }, to: { type: 'string' }, fronts: { type: 'array', items: { type: 'string' } }, agreed: { type: 'string', description: 'The student\'s own yes to this exact change.' } }, required: ['do', 'topic', 'to', 'agreed'] } },
  { name: 'fix_card', description: 'Send a fixed flashcard from cards_to_fix. "card" holds the card\'s "id" and only the fields that change ("why", "start", "ctx", "J", "Q", "K"), each one complete. "changed" is one short line for the student saying what you changed. "tests" is a list of {"level":"Q","answer":"a typed answer","marks":1}: always include the student\'s own answer with the mark it should have had, and a full marks answer. Areté checks the card before using it, keeps the student\'s progress on it and keeps the old version. If a check fails the card does not change, and cards_to_fix says why.', inputSchema: { type: 'object', properties: { card: { type: 'object' }, changed: { type: 'string' }, tests: { type: 'array', items: { type: 'object' } } }, required: ['card', 'changed'] } },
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

  const exactTopic = (s, name) => s.topics.find((t) => norm(t.name) === norm(name)); // no guessing here: a near miss would change the wrong topic
  const act = async (what, body) => {
    const r = await rest('ascent_inbox', { method: 'POST', body: JSON.stringify({ user_id: env.ARETE_USER_ID, kind: 'note', payload: { title: ('Action for Areté: ' + what).slice(0, 120), body: JSON.stringify(body) } }) });
    if (!r.ok) throw new Error('Could not save to the inbox (' + r.status + ')');
    return 'Sent. Areté does it the next time it is open and synced. "Changes Claude sent" in arete_overview then says whether it worked.';
  };

  const tools = {
    async arete_overview(a) {
      const d = await loadData(), out = [PACK_NOTE(d), ''], topicName = (id) => { for (const s of d.subjects || []) { const t = (s.topics || []).find((x) => x.id === id); if (t) return t.name; } return id; };
      const revisedText = (e) => (e && e.on ? ' | revised' : e && (e.parts || []).length ? ' | parts done: ' + e.parts.join('; ') : '');
      (d.subjects || []).filter((s) => !a.subject || findSubject([s], a.subject)).forEach((s) => {
        out.push('## ' + s.name + ' (id ' + s.id + ', ' + (s.board || '') + ')  target ' + (s.target || '?') + (s.examDate ? ', exam ' + s.examDate : ''));
        (s.topics || []).forEach((t) => {
          const st = (d.ratings || {})[t.id], q = countsOf(d, t.id);
          out.push('- ' + t.name + ' | rating ' + (st && st.mix != null ? Math.round(st.mix) + (st.n ? '' : ' (from ' + st.cardN + ' flashcards only, no questions done yet)') : st && st.n ? Math.round(st.r) : 'unrated') + (st && st.last ? ', last practised ' + days(st.last) + ' days ago' : '') + ' | ' + q.n + ' questions (' + (q.n - q.exam) + ' skill, ' + q.exam + ' exam style' + (q.built ? ', ' + q.built + ' of them built in' : '') + ') | laps are ' + Math.round(examShare(st && st.mix != null ? st.mix : st && st.n ? st.r : 1200) * 100) + '% exam style' + revisedText((d.cardTopics || {})[t.id]));
        });
      });
      const ex = (d.exams || []).map((e) => '- ' + (e.name || e.title || JSON.stringify(e)) + (e.date ? ' on ' + e.date : '') + (!e.test || e.result || e.date < new Date().toISOString().slice(0, 10) ? '' : (e.topicIds || []).length ? ' | topics: ' + e.topicIds.map(topicName).join('; ') : ' | NO TOPICS PICKED, so Revise cannot plan for it')).join('\n');
      const did = (d.inboxLog || []).filter((z) => z.kind === 'action').slice(0, 8).map((z) => '- ' + new Date(z.ts).toISOString().slice(0, 16).replace('T', ' ') + ' UTC: ' + z.title + ((z.skipped || []).length ? '. NOT DONE: ' + z.skipped.join(' ') : '')).join('\n');
      // what Areté has put on today's Revise list (revise.js)
      const rv = d.revise || {}, nameOf = (id) => { for (const s of d.subjects || []) { const t = (s.topics || []).find((x) => x.id === id); if (t) return s.name + ': ' + t.name; } return id; };
      const rev = (rv.picks || []).map((p) => '- ' + nameOf(p.id) + ', about ' + p.m + ' min' + ((rv.ticked || {})[p.id] ? ' (done)' : '')).join('\n');
      return out.join('\n') + (rev ? '\n\n## Topics to revise on ' + rv.day + '\n' + rev : '') + (ex ? '\n\n## Exams and tests\n' + ex : '') + (did ? '\n\n## Changes Claude sent\n' + did : '') + '\n\nUse the topic names above exactly in "topic". Weaker (lower rated) and unrated topics need the most questions. Every question is "style":"skill" (a short drill on one method, like a class test) or "style":"exam" (written like a real exam paper). Qualifying mixes them by the topic rating as shown, and topic papers use only exam style, so match the style to what the topic needs.';
    },
    async bank_summary(a) {
      const d = await loadData(), out = [PACK_NOTE(d), ''];
      (d.subjects || []).filter((s) => !a.subject || findSubject([s], a.subject)).forEach((s) => {
        out.push('## ' + s.name);
        (s.topics || []).forEach((t) => {
          const { c, n, built } = countsOf(d, t.id); if (!n) { out.push('- ' + t.name + ': none'); return; }
          const label = (k) => { const [band, type, style] = k.split('|'); return band + (type ? ' ' + type : '') + (style === 'exam' ? ' (exam style)' : ' (skill)'); };
          out.push('- ' + t.name + ': ' + n + (built ? ', ' + built + ' of them built in' : '') + ' (' + Object.keys(c).map((k) => label(k) + ' ' + c[k]).join(', ') + ')');
        });
      });
      return out.join('\n');
    },
    async read_notes(a) {
      // Read the queue first. The app acknowledges notes only after uploading
      // inboxSeen, so a concurrent import is visible in at least one snapshot.
      const uid = encodeURIComponent(env.ARETE_USER_ID);
      const pending = await rest('ascent_inbox?select=id,payload&user_id=eq.' + uid + '&kind=eq.note&order=id.asc');
      if (!pending.ok) throw new Error('Could not read queued notes (' + pending.status + ')');
      const rows = await pending.json();
      const saved = await rest('ascent_data?select=notes:data->notes,seen:data->inboxSeen&user_id=eq.' + uid);
      if (!saved.ok) throw new Error('Could not read Brain notes (' + saved.status + ')');
      const [snapshot = {}] = await saved.json();
      const notes = snapshot.notes || [], seen = new Set(snapshot.seen || []);
      const titles = new Set(notes.map(n => n.title.toLowerCase()));
      for (const { id, payload } of rows) {
        if (seen.has(id) || !payload?.title) continue;
        let title = payload.title, suffix = 2;
        while (titles.has(title.toLowerCase())) title = payload.title + ' ' + suffix++;
        titles.add(title.toLowerCase());
        notes.push({ title, body: payload.body });
      }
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
        const o: Record<string, unknown> = { type: q.type, subject: s.id, topic: t.name, subtopic: q.subtopic, q: q.q, style: styleOf(q), difficulty: Math.round(q.r || 1500), marks: q.marks };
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
        if (typeof it.difficulty === 'string' && !BANDS[it.difficulty.toLowerCase()]) { bad.push(tag + 'difficulty must be easy, standard, hard, exam or stretch'); return; }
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
    async add_lesson(a) {
      const l = a.lesson, bad = [];
      if (!l || typeof l !== 'object') throw new Error('"lesson" must be an object');
      const title = String(l.title || '').trim(), parts = Array.isArray(l.parts) ? l.parts : [], full = (v) => (Array.isArray(v) ? v.length > 0 : !!String(v == null ? '' : v).trim());
      if (!title) bad.push('missing "title"');
      if (!parts.length) bad.push('missing "parts"');
      const d = await loadData(), s = findSubject(d.subjects || [], l.subject);
      if (!s) bad.push('subject "' + l.subject + '" not found. Use ' + (d.subjects || []).map((x) => x.id).join(', '));
      else (Array.isArray(l.topics) ? l.topics : []).forEach((t) => { if (!findTopic(s, t)) bad.push('topic "' + t + '" not found in ' + s.name + '. Call arete_overview for the exact names'); });
      parts.forEach((p, i) => {
        if (!p || !String(p.name || '').trim()) bad.push('part ' + (i + 1) + ' has no "name"');
        ((p && Array.isArray(p.ask) && p.ask) || []).forEach((q, j) => {
          const at = 'part ' + (i + 1) + ', question ' + (j + 1), subs = q && Array.isArray(q.parts) ? q.parts : [];
          if (!q || (!full(q.q) && !subs.length)) bad.push(at + ' has no "q"');
          else if (subs.length ? subs.some((z) => !z || !full(z.q) || !full(z.working)) : !full(q.working)) bad.push(at + ' needs "working"' + (subs.length ? ' and "q" in every part' : ''));
        });
      });
      if (bad.length) throw new Error('Not sent:\n' + bad.join('\n'));
      // it travels as a note, so the inbox table needs no change. The app turns it into a lesson (taught.js)
      const r = await rest('ascent_inbox', { method: 'POST', body: JSON.stringify({ user_id: env.ARETE_USER_ID, kind: 'note', payload: { title: ('Lesson for Areté: ' + title).slice(0, 120), body: JSON.stringify(l) } }) });
      if (!r.ok) throw new Error('Could not save to the inbox (' + r.status + ')');
      return 'Lesson "' + title + '" sent: ' + parts.length + ' parts, ' + parts.reduce((n, p) => n + ((Array.isArray(p.ask) && p.ask.length) || 0), 0) + ' questions. It appears on the Lessons page the next time Areté syncs.';
    },
    // flashcards.js keeps every answer in revlog: c card, t time, g 0 again, 1 hard, 2 good, 3 easy, q the queue it was in ('cram' is a redo)
    async card_progress(a) {
      const d = await loadData(), now = Date.now(), DAY = 86400000, t0 = cardDay(now), end = cardDay(t0 + 30 * 3600000);
      const sub = a.subject ? findSubject(d.subjects || [], a.subject) : null;
      if (a.subject && !sub) throw new Error('Subject "' + a.subject + '" not found. Use maths, cs or econ.');
      let topic = null;
      if (a.topic) { for (const s of sub ? [sub] : d.subjects || []) { topic = findTopic(s, a.topic); if (topic) break; } if (!topic) throw new Error('Topic "' + a.topic + '" not found. Call arete_overview for the exact names.'); }
      const names = {}; (d.subjects || []).forEach((s) => (s.topics || []).forEach((t) => { names[t.id] = s.name + ': ' + t.name; }));
      const cards = (d.cards || []).filter((c) => (!sub || c.subjectId === sub.id) && (!topic || c.topicId === topic.id)), byId = new Map(cards.map((c) => [c.id, c]));
      const text = (c) => '"' + String(c.front || c.id).replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 140) + '" (' + (names[c.topicId] || c.deck || 'no topic') + ')';
      const G = ['missed', 'hard', 'good', 'easy'], log = (d.revlog || []).filter((r) => byId.has(r.c) && r.t <= now).sort((x, y) => x.t - y.t);
      const out = ['Flashcards' + (topic ? ', ' + names[topic.id] : sub ? ', ' + sub.name : '') + '. This is the last synced save, so answers from the last few seconds may be missing.'];
      const list = (head, rows, none, max) => { out.push('', '## ' + head); out.push(rows.length ? rows.slice(0, max).join('\n') + (rows.length > max ? '\n- and ' + (rows.length - max) + ' more' : '') : none); };

      const today = new Map(); log.filter((r) => r.t >= t0).forEach((r) => { if (!today.has(r.c)) today.set(r.c, []); today.get(r.c).push(G[r.g] || '?'); });
      list('Answered today: ' + today.size + ' cards', [...today].map(([id, g]) => '- ' + text(byId.get(id)) + ': ' + g.join(', then ')), 'None yet.', 60);

      const due = cards.filter((c) => /^(learn|relearn|review)$/.test(c.queue) && (c.due || 0) < end).sort((x, y) => x.due - y.due);
      list('Started and due again today: ' + due.length + ' cards', due.map((c) => '- ' + text(c) + (c.queue === 'review' ? '' : ', still learning') + (c.due < t0 && c.queue === 'review' ? ', overdue' : '')), 'None.', 60);
      out.push('Today can also deal new cards. The app picks those, so they are not listed here. It holds back cards on topics that are not marked as revised, even when they are due.');

      const miss = {}; log.filter((r) => r.t >= now - 30 * DAY).forEach((r) => { const m = (miss[r.c] = miss[r.c] || { n: 0, bad: 0 }); m.n++; if (r.g === 0) m.bad++; });
      const worst = Object.keys(miss).filter((id) => miss[id].bad).sort((x, y) => miss[y].bad - miss[x].bad || miss[y].bad / miss[y].n - miss[x].bad / miss[x].n);
      list('Missed most in the last 30 days', worst.map((id) => '- ' + text(byId.get(id)) + ': missed ' + miss[id].bad + ' of ' + miss[id].n), 'No card has been missed.', 25);

      const week = log.filter((r) => r.t >= now - 7 * DAY);
      list('Last 7 days', (d.subjects || []).map((s) => { const r = week.filter((x) => byId.get(x.c).subjectId === s.id), ok = r.filter((x) => x.g > 0).length; return r.length ? '- ' + s.name + ': ' + r.length + ' answers, ' + Math.round((100 * ok) / r.length) + '% not missed' : ''; }).filter(Boolean), 'No cards answered.', 10);
      return out.join('\n');
    },
    // both of these travel as a note, like a lesson, and claude-actions.js in the app checks and does them
    async mark_revised(a) {
      const s = findSubject((await loadData()).subjects || [], a.subject), t = s && exactTopic(s, a.topic);
      if (!t) throw new Error('Topic "' + a.topic + '" not found. Use the exact name from arete_overview.');
      if (a.parts !== undefined && (!Array.isArray(a.parts) || !a.parts.length)) throw new Error('"parts" must be a list with at least one part. Leave it out when the whole topic is done');
      return act('revised ' + t.name, { do: 'revised', topic: t.id, parts: a.undo ? undefined : a.parts, undo: a.undo ? true : undefined });
    },
    async set_test_topics(a) {
      const d = await loadData(), s = findSubject(d.subjects || [], a.subject); if (!s) throw new Error('Subject "' + a.subject + '" not found. Use maths, cs or econ.');
      const e = (d.exams || []).filter((x) => x.subjectId === s.id && x.date === a.date && x.test); if (e.length !== 1) throw new Error((e.length ? 'More than one ' : 'No ') + s.name + ' school test on ' + a.date + '. See the dates in arete_overview.');
      if (!Array.isArray(a.topics) || !a.topics.length) throw new Error('Send at least one topic');
      const bad = a.topics.filter((n) => !exactTopic(s, n)); if (bad.length) throw new Error('Not found: ' + bad.join(', ') + '. Use the exact names from arete_overview. Nothing was changed.');
      return act('test topics', { do: 'testTopics', exam: e[0].id, topics: a.topics.map((n) => exactTopic(s, n).id) });
    },
    async change_today(a) {
      const subs = (await loadData()).subjects || [], id = (n) => { if (n === undefined) return undefined; for (const s of subs) { const t = exactTopic(s, n); if (t) return t.id; } throw new Error('Topic "' + n + '" not found. Use the exact name from arete_overview. Nothing was changed.'); };
      if (a.off === undefined && a.on === undefined) throw new Error('Send "off", "on" or both');
      if (a.until !== undefined && (a.off === undefined || !/^\d{4}-\d\d-\d\d$/.test(a.until))) throw new Error('"until" is a date, YYYY-MM-DD, for the topic in "off"');
      return act('today', { do: 'today', off: id(a.off), until: a.until, on: id(a.on) });
    },
    async change_app(a) {
      const d = await loadData(), subs = d.subjects || [], sub = () => { const s = findSubject(subs, a.subject); if (!a.subject || !s) throw new Error('Subject "' + a.subject + '" not found. Use maths, cs or econ.'); return s; };
      const topic = (l, n) => { for (const s of l) { const t = exactTopic(s, n); if (t) return t.id; } throw new Error('Topic "' + n + '" not found. Use the exact name from arete_overview. Nothing was changed.'); };
      const test = () => { const s = sub(), e = (d.exams || []).filter((x) => x.subjectId === s.id && x.date === a.date && x.test); if (e.length !== 1) throw new Error((e.length ? 'More than one ' : 'No ') + s.name + ' school test on ' + a.date + '. See the dates in arete_overview.'); return e[0].id; };
      if (a.do === 'tick') return act('tick', { do: 'tick', topic: topic(subs, a.topic), undo: a.undo ? true : undefined });
      if (a.do === 'dayOff') { if (typeof a.off !== 'boolean') throw new Error('"off" must be true or false'); return act('day off', { do: 'dayOff', off: a.off }); }
      if (a.do === 'addTest') { const s = sub(); return act('add test', { do: 'addTest', subject: s.id, name: a.name, date: a.date, topics: (a.topics || []).map((n) => topic([s], n)) }); }
      if (a.do === 'moveTest') return act('move test', { do: 'moveTest', exam: test(), date: a.newDate });
      if (a.do === 'removeTest') return act('remove test', { do: 'removeTest', exam: test() });
      if (a.do === 'editNote' || a.do === 'deleteNote') {
        if (!String(a.title || '').trim()) throw new Error('Send the title of the note'); if (a.do === 'editNote' && !String(a.body || '').trim()) throw new Error('Send the whole new text as "body"');
        if (String(a.body || '').length > 60000) throw new Error('The note is too long');
        return act(a.do === 'editNote' ? 'edit note' : 'delete note', { do: a.do, title: a.title, body: a.do === 'editNote' ? a.body : undefined });
      }
      if (a.do === 'undo') return act('undo', { do: 'undo' });
      throw new Error('"do" is not one of the changes listed');
    },
    async change_progress(a) {
      if (['rating', 'grade', 'cards'].indexOf(a.do) < 0) throw new Error('"do" must be rating, grade or cards');
      if (!String(a.agreed || '').trim()) throw new Error('Tell the student what would change and get their yes first, then send it in "agreed"');
      let id = ''; for (const s of (await loadData()).subjects || []) { const t = exactTopic(s, a.topic); if (t) { id = t.id; break; } } if (!id) throw new Error('Topic "' + a.topic + '" not found. Use the exact name from arete_overview. Nothing was changed.');
      return act(a.do, { do: a.do, topic: id, to: a.do === 'rating' ? Number(a.to) : String(a.to), fronts: a.do === 'cards' ? a.fronts : undefined, agreed: a.agreed });
    },
    async cards_to_fix() { return await tools.read_notes({ title: 'Cards to fix' }); },
    async fix_card(a) {
      const c = a.card, id = String((c && c.id) || '').trim();
      if (!c || typeof c !== 'object' || !id) throw new Error('"card" must be an object with the card\'s "id"');
      if (!['why', 'start', 'ctx', 'steps', 'code', 'J', 'Q', 'K'].some((k) => c[k] !== undefined)) throw new Error('Nothing changes. Send at least one of why, start, ctx, J, Q or K');
      // it travels as a note, so the inbox table needs no change. The app checks it and lays it over the card (card-fixes.js)
      const r = await rest('ascent_inbox', { method: 'POST', body: JSON.stringify({ user_id: env.ARETE_USER_ID, kind: 'note', payload: { title: ('Card fix for Areté: ' + id).slice(0, 120), body: JSON.stringify({ card: c, changed: a.changed, tests: a.tests }) } }) });
      if (!r.ok) throw new Error('Could not save to the inbox (' + r.status + ')');
      return 'Fix for ' + id + ' sent. Areté checks it the next time it is open. If it passes, the card leaves cards_to_fix. If not, cards_to_fix says why.';
    },
    async add_note(a) {
      const title = String(a.title || '').trim(), body = String(a.body || '');
      if (!title || !body.trim()) throw new Error('A note needs a title and a body');
      const r = await rest('ascent_inbox', { method: 'POST', body: JSON.stringify({ user_id: env.ARETE_USER_ID, kind: 'note', payload: { title: title.slice(0, 120), body: body.slice(0, 60000) } }) });
      if (!r.ok) throw new Error('Could not save to the inbox (' + r.status + ')');
      return 'Note "' + title + '" available to read_notes now. The app imports it on sync.';
    }
  };

  const J = (obj, status) => new Response(JSON.stringify(obj), { status: status || 200, headers: { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' } });
  const rpc = async (m) => {
    const id = m.id;
    if (m.method === 'initialize') return { jsonrpc: '2.0', id, result: { protocolVersion: (m.params && m.params.protocolVersion) || '2025-03-26', capabilities: { tools: {} }, serverInfo: { name: 'arete', version: '1.0.0' }, instructions: 'Areté is a personal A level revision app. When the student says "fix my cards", call cards_to_fix. Read the overview before writing questions or flashcards (add_cards), use topic names exactly, verify every answer before sending, and aim at the weakest topics. Tag every question "style":"skill" (a drill) or "style":"exam" (real paper style), matching the mix arete_overview shows. Write Maths exam style questions as twins of real Edexcel questions: first read the Brain note "Edexcel replication guide" and the #reference notes for the papers (read_notes), then follow add_questions. Name the real question each one twins in "source".' } };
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
