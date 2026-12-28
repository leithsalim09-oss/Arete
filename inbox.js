/* The Claude inbox. The connector drops questions and notes into the ascent_inbox table. After every sync the app
   collects them, runs them through the same checks as a normal paste, saves them, then clears the inbox. */
(function () {
  const A = window.A;
  const I = (A.inbox = { busy: false });
  // A question whose text matches one already saved (same subject, not a built-in pack question) replaces that
  // question's content (mark scheme, parts, marks, answer, explanation) and keeps its id, rating and history. This is
  // how Claude sends a better mark scheme for a question it wrote earlier. Returns how many were new.
  const CONTENT = ['type', 'topicId', 'subtopic', 'detail', 'explanation', 'source', 'scheme', 'parts', 'marks', 'answer', 'options', 'tol', 'trace', 'diagram', 'code', 'style'];
  const key = (q) => q.subjectId + '|' + String(q.q || '').replace(/\s+/g, ' ').trim().toLowerCase();
  I.mergeQuestions = (list) => {
    const have = {};
    A.state.questions.forEach((q) => { if (!q.pack) have[key(q)] = q; });
    let fresh = 0;
    list.forEach((nq) => {
      const old = have[key(nq)];
      if (!old) { A.state.questions.push(nq); have[key(nq)] = nq; fresh++; return; }
      CONTENT.forEach((f) => { if (nq[f] !== undefined) old[f] = nq[f]; else if (f === 'scheme' || f === 'parts') delete old[f]; });
      old.updated = Date.now();
    });
    return fresh;
  };
  // Probe only for an ID. Keep full sync and conflict handling in sync.js.
  let checking = false;
  setInterval(async () => {
    const S = A.sync;
    if (checking || I.busy || document.hidden || A.penDown && A.penDown() || !navigator.onLine ||
        !S?.signedIn() || S.busy || !S.syncedThisRun || S.s.dirty) return;
    checking = true;
    try {
      const result = await S.req('/rest/v1/ascent_inbox?select=id&kind=eq.note&limit=1');
      if (result.ok && result.body?.length && !document.hidden && !S.s.dirty) await S.sync();
    } catch { /* regular sync will retry */ }
    finally { checking = false; }
  }, 5000);

  I.pull = async (confirmed = new Set()) => {
    const S = A.sync;
    if (I.busy || !S || !S.signedIn() || !S.req || !navigator.onLine) return;
    I.busy = true;
    try {
      const g = await S.req('/rest/v1/ascent_inbox?select=id,kind,payload&order=id.asc&limit=50');
      if (!g.ok || !Array.isArray(g.body) || !g.body.length) return;
      const log = A.state.inboxLog = A.state.inboxLog || [], seen = A.state.inboxSeen = A.state.inboxSeen || [], now = Date.now();
      const fresh = g.body.some(row => !seen.includes(row.id));
      let q = 0, n = 0, c = 0, l = 0, x = 0;
      g.body.forEach((row) => {
        if (seen.indexOf(row.id) >= 0) return; // already imported, only the cleanup failed last time
        if (row.kind === 'questions') {
          const r = A.parseQuestions(JSON.stringify(row.payload));
          if (r.error) { log.unshift({ ts: now, kind: 'questions', added: 0, skipped: [r.error] }); return; }
          const fresh = I.mergeQuestions(r.added); q += r.added.length;
          log.unshift({ ts: now, kind: 'questions', added: fresh, updated: r.added.length - fresh, skipped: r.skipped.slice(0, 5) });
        } else if (row.kind === 'cards' && A.fc) {
          const r = A.fc.fromItems(row.payload);
          c += r.added + r.updated;
          log.unshift({ ts: now, kind: 'cards', added: r.added, updated: r.updated, skipped: r.skipped.slice(0, 5) });
        } else if (row.kind === 'note' && row.payload && A.taught && A.taught.isLesson(row.payload.title)) {
          // a lesson travels as a note (docs/lessons.md). One that can't be read stays in the Brain, so whoever sent it can look
          const r = A.taught.take(row.payload.body), title = String(row.payload.title).slice(0, 120);
          if (r.error) { A.state.lessonBad = { title, why: r.error }; if (!A.brain.byTitle(title)) A.brain.create(title, String(row.payload.body || '')); } else { l++; delete A.state.lessonBad; }
          log.unshift({ ts: now, kind: 'lesson', added: r.error ? 0 : 1, title: r.error ? title : r.lesson.title, skipped: r.error ? [r.error] : [] });
        } else if (row.kind === 'note' && row.payload && A.cardFix && A.cardFix.isFix(row.payload.title)) {
          A.cardFix.take(row.payload.title, row.payload.body); // a fixed card travels as a note too (card-fixes.js), and is checked before it is used
          log.unshift({ ts: now, kind: 'card fix', added: 1, title: String(row.payload.title).slice(0, 80), skipped: [] });
        } else if (row.kind === 'note' && row.payload && A.claudeActs && A.claudeActs.is(row.payload.title)) {
          const r = A.claudeActs.take(row.payload.body); x += r.error ? 0 : 1; // something Leith asked Claude to do (claude-actions.js)
          log.unshift({ ts: now, kind: 'action', added: r.error ? 0 : 1, title: r.title, skipped: r.error ? [r.error] : [] });
        } else if (row.kind === 'note' && row.payload && row.payload.title) {
          // A note already in the Brain with the same title is not copied again when the body is the same, or when it is a
          // repo knowledge note also sent live (the repo copy wins and brain-knowledge.json keeps it fresh)
          const same = A.brain.byTitle && A.brain.byTitle(String(row.payload.title)), body = String(row.payload.body || '');
          if (!same || (same.body !== body && body.indexOf('in the Areté repo. Areté refreshes this note') < 0)) { A.brain.create(String(row.payload.title), String(row.payload.body || '')); n++; }
          log.unshift({ ts: now, kind: 'note', added: 1, title: String(row.payload.title).slice(0, 80), skipped: [] });
        }
        seen.push(row.id);
      });
      A.state.inboxLog = log.slice(0, 30); A.state.inboxSeen = seen.slice(-200);
      if (fresh) A.save();
      // Never remove a note while it exists only on this device.
      const done = g.body.filter(row => row.kind !== 'note' || confirmed.has(row.id));
      if (done.length) await S.req('/rest/v1/ascent_inbox?id=in.(' + done.map((r) => r.id).join(',') + ')', { method: 'DELETE' });
      if (x) A.toast('Claude changed something: ' + log.find((z) => z.kind === 'action' && z.added).title);
      else if ((q || n || c || l) && !A.updating) A.toast((l && !(q || n || c) ? 'New: ' : 'From Claude: ') + [l ? A.plural(l, 'lesson') : '', q ? q + ' questions' : '', c ? c + ' cards' : '', n ? n + (n === 1 ? ' note' : ' notes') : ''].filter(Boolean).join(' and '));
      if (/^#\/(questions|brain|claude|cards|lessons|revise|countdown|telos)/.test(location.hash)) A.render();
    } catch (e) { /* try again on the next sync */ }
    finally { I.busy = false; if (A.cardFix) A.cardFix.soon(); }
  };
  // a manual check, with a plain reason when nothing arrives
  I.check = async () => {
    const S = A.sync;
    if (!S || !S.signedIn()) return 'This device is not signed in to cloud sync. Sign in under Settings, Cloud sync, then try again.';
    if (!navigator.onLine) return 'This device is offline.';
    let g; try { g = await S.req('/rest/v1/ascent_inbox?select=id&limit=50'); } catch (e) { return 'Could not reach Supabase.'; }
    if (!g.ok) return 'Could not read the inbox (error ' + g.status + '). Check the inbox SQL has been run in Supabase.';
    if (!g.body.length) return 'The inbox is empty. Nothing from Claude is waiting.';
    const n = g.body.length; await I.pull();
    return n + (n === 1 ? ' item' : ' items') + ' from Claude imported. See the list below.';
  };
  A.acts.inboxCheck = async () => { const m = document.getElementById('inboxMsg'); if (m) m.textContent = 'Checking...'; const t = await I.check(), m2 = document.getElementById('inboxMsg'); if (m2) m2.textContent = t; A.toast(t.length > 60 ? t.slice(0, 57) + '...' : t); };
})();
