/* The three subjects with a symbol and a book, and their topics as they are in the app now, so one you added or renamed is here too.
   window.SUBJECTS = [{ id, name, color, topics: [{ id, name, code, group }] }] */
(function () {
  let app = null; try { app = window.parent !== window && window.parent.A; } catch (_) { /* opened by itself, or somewhere else */ }
  const mine = (app && app.state && app.state.subjects) || [], first = app && app.defaultSubjects ? app.defaultSubjects() : [], pick = (l, id) => l.find((s) => s.id === id && (s.topics || []).length);
  window.SUBJECTS = [['maths', 'Maths', '#5B9BFF'], ['cs', 'Comp Sci', '#FF5A5F'], ['econ', 'Economics', '#FFB020']].map(([id, name, color]) => {
    const s = pick(mine, id) || pick(first, id) || { topics: [] };
    return { id, name, color, topics: s.topics.map((t) => { const code = (/^[\d.]+(?= )/.exec(t.name) || [''])[0]; return { id: t.id, name: t.name.slice(code.length).trim(), code, group: t.group || 'Other' }; }) };
  });
})();
