/* Small things Claude can do in Areté when Leith asks: mark a topic or parts of it as revised, pick a test's topics, and change today's Revise list.
   The connector sends one as a note called "Action for Areté: <what>" whose body is JSON, and the inbox hands it here.
   Leith chose the limits on 28 Dec 2026: nothing here can touch ratings, grades, marks or card progress. A new action needs the same care.
     { "do": "revised", "topic": id, "parts": [names], "undo": true }   no parts means the whole topic; undo means not revised after all
     { "do": "testTopics", "exam": id, "topics": [ids] }                 school tests only, and it replaces the list
     { "do": "today", "off": id, "until": "YYYY-MM-DD", "on": id }     off or on may be left out; no until means only today (R.change in revise.js)
   It uses the same functions as the buttons, so the plan for the day follows. The result goes in state.inboxLog, which the
   Claude page shows and the connector's arete_overview reads back. Check: node tools/checks/claude-actions.cjs */
(function () {
  const A = window.A, X = (A.claudeActs = {}), HEAD = /^\s*Action for Aret[ée]\s*:/i;
  X.is = (title) => HEAD.test(String(title || ''));
  const quote = (l) => l.map((n) => '"' + n + '"').join(', ');
  const DO = {
    revised(m) {
      const t = A.topic(String(m.topic || '')), R = A.revise, PC = A.playCards; if (!t) throw new Error('There is no topic ' + m.topic);
      const id = t.topic.id, sid = t.subject.id, name = t.topic.name, all = A.parts.of(id), on = () => PC.topicOn(sid, id), pick = R.list().find((p) => p.id === id), r = A.state.revise;
      if (m.undo) {
        if (pick && r.ticked[id] === 'on') R.tick(id);
        PC.setTopic(id, false); return name + ' is not marked as revised any more';
      }
      if (m.parts === undefined) {
        if (!on()) { if (pick) R.finish(id); else { PC.setTopic(id, true); delete r.worked[id]; } }
        return name + ' is marked as revised';
      }
      if (!Array.isArray(m.parts) || !m.parts.length) throw new Error('"parts" must be a list with at least one part');
      if (!all.length) throw new Error(name + ' has no parts. Mark the whole topic');
      const low = (x) => String(x).trim().toLowerCase(), want = all.filter((n) => m.parts.some((x) => low(x) === low(n))), odd = m.parts.filter((x) => !all.some((n) => low(n) === low(x)));
      if (odd.length) throw new Error(name + ' has no part called ' + quote(odd) + '. Its parts are ' + quote(all));
      A.parts.done(id).filter((n) => !want.includes(n)).forEach((n) => R.part(id, n)); // taken off first, so the topic is never finished on the way
      want.filter((n) => !A.parts.done(id).includes(n)).forEach((n) => R.part(id, n));
      return on() ? name + ' is marked as revised' : name + ': these parts are done: ' + want.join(', ');
    },
    testTopics(m) {
      const e = (A.state.exams || []).find((x) => x.id === m.exam); if (!e) throw new Error('There is no test ' + m.exam);
      if (!e.test) throw new Error(e.name + ' is a real exam, so its topics are not changed');
      const s = A.subject(e.subjectId), ids = [...new Set(Array.isArray(m.topics) ? m.topics : [])]; if (!ids.length) throw new Error('No topics were sent');
      const bad = ids.filter((id) => !s || !s.topics.some((t) => t.id === id)); if (bad.length) throw new Error('Not topics of this subject: ' + bad.join(', '));
      e.topicIds = ids;
      return s.name + ' test on ' + e.date + ': ' + ids.length + (ids.length === 1 ? ' topic' : ' topics') + ' picked';
    },
    today(m) { return A.revise.change({ off: m.off, until: m.until, on: m.on }); }
  };
  // returns { title, error }. Nothing is changed when there is an error
  X.take = (body) => {
    try { const m = JSON.parse(String(body || '')), f = Object.prototype.hasOwnProperty.call(DO, m.do) && DO[m.do]; if (!f) throw new Error('Areté does not know this action'); return { title: f(m), error: '' }; }
    catch (e) { return { title: 'Claude could not make a change', error: String((e && e.message) || e) }; }
  };
})();
