/* Small things Claude can do in Areté when Leith asks: mark a topic or parts of it as revised, pick a test's topics, and change today's Revise list.
   The connector sends one as a note called "Action for Areté: <what>" whose body is JSON, and the inbox hands it here.
   Leith chose the limits on 28 Dec 2026 (nothing could touch ratings, grades or card progress) and changed them on 31 Dec 2026: Claude may
   have every control, but has to tell Leith and get a yes before a rating, a grade or card progress moves. So those carry "agreed",
   Leith's own words, and are refused without it. They say the old and new value, and "undo" puts the last change back (state.claudeUndo).
   Marks and answers already given are never changed: they are the record of what happened.
     { "do": "revised", "topic": id, "parts": [names], "undo": true }   no parts means the whole topic; undo means not revised after all
     { "do": "testTopics", "exam": id, "topics": [ids] }                 school tests only, and it replaces the list
     { "do": "today", "off": id, "until": "YYYY-MM-DD", "on": id }     off or on may be left out; no until means only today (R.change in revise.js)
     { "do": "tick", "topic": id, "undo": true }                          today's share is done, or not after all
     { "do": "dayOff", "off": true }                                      today is a day off (false: a school day)
     { "do": "addTest", "subject": id, "name": "", "date": "", "topics": [ids] }   { "do": "moveTest", "exam": id, "date": "" }   { "do": "removeTest", "exam": id }
     { "do": "editNote", "title": "", "body": "" }                         { "do": "deleteNote", "title": "" }
     { "do": "rating", "topic": id, "to": 1500, "agreed": "" }             { "do": "grade", "topic": id, "to": "A", "agreed": "" }   "" is no grade
     { "do": "cards", "topic": id, "fronts": [text], "to": "new|today|off|on", "agreed": "" }   no fronts means every card of the topic
     { "do": "undo" }
   It uses the same functions as the buttons, so the plan for the day follows. The result goes in state.inboxLog, which the
   Claude page shows and the connector's arete_overview reads back. Check: node tools/checks/claude-actions.cjs */
(function () {
  const A = window.A, X = (A.claudeActs = {}), HEAD = /^\s*Action for Aret[ée]\s*:/i;
  X.is = (title) => HEAD.test(String(title || ''));
  const quote = (l) => l.map((n) => '"' + n + '"').join(', ');
  const top = (id) => { const t = A.topic(String(id || '')); if (!t) throw new Error('There is no topic ' + id); return t; };
  const copy = (x) => (x === undefined ? undefined : JSON.parse(JSON.stringify(x)));
  const keep = (title, items) => { A.state.claudeUndo = [{ at: Date.now(), title, items }].concat(A.state.claudeUndo || []).slice(0, 10); return title; };
  const agreed = (m) => { if (!String(m.agreed || '').trim()) throw new Error('This needs Leith’s yes first'); return String(m.agreed).trim().slice(0, 200); };
  const theTest = (id) => { const e = (A.state.exams || []).find((x) => x.id === id); if (!e) throw new Error('There is no test ' + id); if (!e.test) throw new Error(e.name + ' is a real exam, so it stays as it is'); return e; };
  const theDate = (d) => { const s = String(d || ''), t = new Date(s + 'T12:00:00Z'); if (!/^\d{4}-\d\d-\d\d$/.test(s) || isNaN(t) || t.toISOString().slice(0, 10) !== s) throw new Error('The date must be YYYY-MM-DD'); if (s < A.revise.today()) throw new Error('That date has gone'); return s; };
  const theNote = (title) => { const n = A.brain.byTitle(String(title || '')); if (!n) throw new Error('There is no note called ' + title); if (n.body.indexOf('Areté refreshes this note') >= 0) throw new Error(n.title + ' comes from the repo, so change it there'); return n; };
  const DO = {
    tick(m) {
      const t = top(m.topic), R = A.revise, p = R.list().find((x) => x.id === t.topic.id); if (!p) throw new Error(t.topic.name + ' is not on today’s list');
      if (R.done(p) === !m.undo) return t.topic.name + (m.undo ? ' is not ticked' : ' is already ticked');
      R.tick(p.id); return t.topic.name + (m.undo ? ' is not ticked any more' : ' is ticked for today');
    },
    dayOff(m) { if (typeof m.off !== 'boolean') throw new Error('"off" must be true or false'); A.revise.setDay(m.off); return 'Today is set as a ' + (m.off ? 'day off' : 'school day'); },
    addTest(m) {
      const s = A.subject(m.subject), name = String(m.name || '').trim().slice(0, 40), date = theDate(m.date), ids = [...new Set(m.topics || [])]; if (!s) throw new Error('There is no subject ' + m.subject); if (!name) throw new Error('The test needs a name');
      if (ids.some((id) => !s.topics.some((t) => t.id === id))) throw new Error('Some topics are not in ' + s.name);
      if ((A.state.exams || []).some((e) => e.subjectId === s.id && e.date === date)) throw new Error('There is already one in ' + s.name + ' on ' + date);
      const e = { id: A.uid(), subjectId: s.id, name, date, test: true, topicIds: ids }; A.state.exams.push(e);
      return keep(name + ' added on ' + date, [['exams', e.id]]);
    },
    moveTest(m) { const e = theTest(m.exam), was = copy(e); e.date = theDate(m.date); return keep(e.name + ' moved from ' + was.date + ' to ' + e.date, [['exams', e.id, was]]); },
    removeTest(m) { const e = theTest(m.exam); A.state.exams = A.state.exams.filter((x) => x !== e); return keep(e.name + ' on ' + e.date + ' removed', [['exams', e.id, copy(e)]]); },
    editNote(m) { const n = theNote(m.title), was = copy(n); if (!String(m.body || '').trim()) throw new Error('The note would be empty'); n.body = String(m.body); n.updated = Date.now(); return keep('Note changed: ' + n.title, [['notes', n.id, was]]); },
    deleteNote(m) { const n = theNote(m.title); A.state.notes = A.state.notes.filter((x) => x !== n); return keep('Note deleted: ' + n.title, [['notes', n.id, copy(n)]]); },
    rating(m) {
      const t = top(m.topic), id = t.topic.id, to = m.to; agreed(m); if (!Number.isFinite(to) || to < 800 || to > 2400) throw new Error('A rating is from 800 to 2400');
      const was = copy(A.state.ratings[id]), old = A.topicNow(id), now = Date.now(), s = A.tstate(id);
      A.state.ratings[id] = Object.assign({}, s, { r: to, last: s.last || now, n: Math.max(1, s.n || 0) }); if (A.cardRate) A.cardRate.refresh();
      return keep(t.topic.name + ': rating from questions changed from ' + (old.rated && s.n ? Math.round(old.q) : 'none') + ' to ' + to, [['ratings', id, was]]);
    },
    grade(m) {
      const t = top(m.topic), id = t.topic.id, why = agreed(m), was = copy(A.state.ratings[id]), clim = copy((A.state.climbs || {})[id]), old = (A.topicGrade(id) || {}).g || '', to = m.to;
      if (to !== '' && !A.climb.rungs(id).some((x) => x.g === to)) throw new Error(t.topic.name + ' has no grade ' + to + '. It has ' + A.climb.rungs(id).map((x) => x.g).join(', '));
      A.setGrade(id, to, 'claude', Date.now(), 'Changed by Claude. Leith said: ' + why);
      return keep(t.topic.name + ': grade changed from ' + (old || 'none') + ' to ' + (to || 'none'), [['ratings', id, was], ['climbs', id, clim]]);
    },
    cards(m) {
      const t = top(m.topic), all = A.fc.topicCards(t.topic.id), low = (x) => String(x || '').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim().toLowerCase(), now = Date.now(); agreed(m);
      if (!['new', 'today', 'off', 'on'].includes(m.to)) throw new Error('"to" must be new, today, off or on');
      const odd = (m.fronts || []).filter((f) => !all.some((c) => low(c.front) === low(f))); if (odd.length) throw new Error('No card called ' + quote(odd) + ' in ' + t.topic.name);
      const l = all.filter((c) => (!m.fronts || m.fronts.some((f) => low(c.front) === low(f))) && (m.to === 'on' ? c.queue === 'suspended' : m.to === 'today' ? /learn|review/.test(c.queue) : m.to === 'new' ? c.queue !== 'new' : c.queue !== 'suspended'));
      if (!l.length) throw new Error('No cards need that change'); const was = l.map((c) => ['cards', c.id, copy(c)]);
      l.forEach((c) => {
        if (m.to === 'new') A.fc.fresh(c); else if (m.to === 'today') c.due = Math.min(c.due, now); else if (m.to === 'off') { c._was = c.queue; c.queue = 'suspended'; } else { c.queue = c._was || (c.reps ? 'review' : 'new'); delete c._was; }
        c.mod = c.sched = now;
      });
      if (A.cardRate) A.cardRate.refresh();
      return keep(t.topic.name + ': ' + A.plural(l.length, 'card') + { new: ' put back to new', today: ' due today', off: ' switched off', on: ' switched back on' }[m.to], was);
    },
    undo() {
      const u = (A.state.claudeUndo || [])[0]; if (!u) throw new Error('There is nothing to undo');
      u.items.forEach(([k, id, was]) => {
        if (k === 'ratings' || k === 'climbs') { const o = (A.state[k] = A.state[k] || {}); if (was) o[id] = k === 'climbs' ? Object.assign(was, { t: Date.now() }) : was; else delete o[id]; return; }
        const i = A.state[k].findIndex((x) => x.id === id);
        if (k === 'cards') { if (i >= 0) { const c = A.state.cards[i]; Object.keys(c).forEach((f) => { delete c[f]; }); Object.assign(c, was, { mod: Date.now(), sched: Date.now() }); } return; } // newer than the change, so a sync keeps it
        if (!was) { if (i >= 0) A.state[k].splice(i, 1); } else if (i >= 0) A.state[k][i] = was; else A.state[k].push(was);
      });
      A.state.claudeUndo = A.state.claudeUndo.slice(1); if (A.cardRate) A.cardRate.refresh(); return 'Put back: ' + u.title;
    },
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
