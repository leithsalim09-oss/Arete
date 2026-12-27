/* The Race sim page is the simulator in sim/, a page of its own inside this one. It fills the window over the app while the address is
   Race sim, or a paper that was started there (p.sim). This file opens it, closes it and tells it where to go; sim/live.js reads the app.
   A narrow window (a phone, an iPad held upright) keeps the plain page from v4/race.js, and so do sprints, mocks, drills and unseen papers. */
(function () {
  const A = window.A, V = A.v4, plain = A.routes.papers, sit = A.routes['papers/sit'], mark = A.routes['papers/mark'], result = A.routes['papers/result'];
  let host = null, frame = null, doneId = '';
  const wide = () => innerWidth >= 1000 && innerWidth > innerHeight, run = () => A.paperInProgress(), mine = () => !!(run() && run().sim);
  // which address the simulator answers now, or '' when the page is the app's own
  const owns = () => {
    const r = A.parseRoute();
    if (r.key === 'papers') return host || wide() ? 'papers' : '';
    if (r.key === 'papers/sit' || r.key === 'papers/mark') return mine() ? (run().phase === 'mark' ? 'papers/mark' : 'papers/sit') : '';
    return r.key === 'papers/result' && host && r.q.id === doneId ? r.key : '';
  };
  const close = () => { if (!host) return; host.remove(); host = frame = null; doneId = ''; document.documentElement.classList.remove('simon'); const a = document.getElementById('app'); if (a) a.inert = false; };
  const open = () => {
    const key = owns(); if (!key) { close(); return; }
    document.getElementById('app').inert = true; document.documentElement.classList.add('simon');
    if (!host) { host = document.createElement('div'); host.id = 'simhost'; host.innerHTML = '<iframe src="sim/index.html" title="Race sim" allow="web-share; clipboard-write; fullscreen"></iframe>'; document.body.append(host); frame = host.firstChild; frame.addEventListener('load', () => frame && frame.focus()); return; } // it asks V.sim.at() itself once it has loaded
    const R = frame.contentWindow && frame.contentWindow.RACE; if (R) R.go(key);
  };
  const over = (was, more) => ({ render(q, a) { return owns() ? '' : was.render(q, a); }, mount(q, a) { if (owns()) open(); else { close(); if (was.mount) was.mount(q, a); } }, ...more });
  A.routes.papers = over(plain); A.routes['papers/sit'] = over(sit); A.routes['papers/mark'] = over(mark); A.routes['papers/result'] = over(result);
  A.routes['papers/past'] = { render: () => V.pastPapers() };
  addEventListener('hashchange', () => { if (!owns()) close(); });
  V.sim = { at: owns, done(id) { doneId = id; } };
})();
