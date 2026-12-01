/* The Claude inbox. The connector drops questions and notes into the ascent_inbox table. After every sync the app
   collects them, runs them through the same checks as a normal paste, saves them, then clears the inbox. */
(function () {
  const A = window.A;
  const I = (A.inbox = { busy: false });
  I.pull = async () => {
    const S = A.sync;
    if (I.busy || !S || !S.signedIn() || !S.req || !navigator.onLine) return;
    I.busy = true;
    try {
      const g = await S.req('/rest/v1/ascent_inbox?select=id,kind,payload&order=id.asc&limit=50');
      if (!g.ok || !Array.isArray(g.body) || !g.body.length) return;
      const log = A.state.inboxLog = A.state.inboxLog || [], seen = A.state.inboxSeen = A.state.inboxSeen || [], now = Date.now();
      let q = 0, n = 0, c = 0;
      g.body.forEach((row) => {
        if (seen.indexOf(row.id) >= 0) return; // already imported, only the cleanup failed last time
        if (row.kind === 'questions') {
          const r = A.parseQuestions(JSON.stringify(row.payload));
          if (r.error) { log.unshift({ ts: now, kind: 'questions', added: 0, skipped: [r.error] }); return; }
          A.state.questions = A.state.questions.concat(r.added); q += r.added.length;
          log.unshift({ ts: now, kind: 'questions', added: r.added.length, skipped: r.skipped.slice(0, 5) });
        } else if (row.kind === 'cards' && A.fc) {
          const r = A.fc.fromItems(row.payload);
          c += r.added + r.updated;
          log.unshift({ ts: now, kind: 'cards', added: r.added, updated: r.updated, skipped: r.skipped.slice(0, 5) });
        } else if (row.kind === 'note' && row.payload && row.payload.title) {
          A.brain.create(String(row.payload.title), String(row.payload.body || '')); n++;
          log.unshift({ ts: now, kind: 'note', added: 1, title: String(row.payload.title).slice(0, 80), skipped: [] });
        }
        seen.push(row.id);
      });
      A.state.inboxLog = log.slice(0, 30); A.state.inboxSeen = seen.slice(-200);
      A.save();
      await S.req('/rest/v1/ascent_inbox?id=in.(' + g.body.map((r) => r.id).join(',') + ')', { method: 'DELETE' });
      if (q || n || c) A.toast('From Claude: ' + [q ? q + ' questions' : '', c ? c + ' cards' : '', n ? n + (n === 1 ? ' note' : ' notes') : ''].filter(Boolean).join(' and '));
      if (/^#\/(questions|brain|claude|cards)/.test(location.hash)) A.render();
    } catch (e) { /* try again on the next sync */ }
    finally { I.busy = false; }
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
