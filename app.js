/* Router, event handling and start-up. */
(function () {
  const A = window.A;

  A.parseRoute = () => {
    const raw = (location.hash || '#/').replace(/^#\/?/, '');
    const qi = raw.indexOf('?');
    const path = (qi < 0 ? raw : raw.slice(0, qi)).replace(/\/$/, '');
    const q = {};
    if (qi >= 0) raw.slice(qi + 1).split('&').forEach((p) => { const kv = p.split('='); if (kv[0]) q[decodeURIComponent(kv[0])] = decodeURIComponent(kv[1] || ''); });
    const parts = path ? path.split('/') : [];
    let key = parts.join('/'), args = [];
    if (!key) key = 'home';
    else if (!A.routes[key]) { key = parts[0]; args = parts.slice(1); }
    if (!A.routes[key]) key = 'home';
    return { key, q, args, nav: key.split('/')[0] };
  };

  let lastKey = null;
  A.render = () => {
    A.ui.intervals.forEach(clearInterval);
    A.ui.intervals = [];
    if (A.sprint && A.state && A.sprint.sync()) A.save(); // books sprints for new tests, marks missed ones DNS
    const r = A.parseRoute();
    const view = A.routes[r.key];
    const y = window.scrollY;
    A.closeVault?.();
    document.body.dataset.design = 'gallery';
    document.body.dataset.page = r.key;
    const inner = view.render(r.q, r.args);
    document.getElementById('app').innerHTML = A.shell({ log: 'pitwall', live: 'pitwall', result: 'pitwall', study: 'pitwall', book: 'pitwall', calendar: 'pitwall', quali: 'home', questions: 'pitwall', papers: 'race', test: 'home', topics: 'brain', standings: 'drivers', race: 'drivers', countdown: 'telos', settings: '' }[r.nav] || r.nav, inner);
    A.applyTheme();
    if (view.mount) view.mount(r.q, r.args);
    A.mountQuestionMath(document.getElementById('app'));
    const sig = location.hash;
    if (sig !== lastKey) { window.scrollTo(0, 0); lastKey = sig; } else window.scrollTo(0, y);
  };

  /* ---------- clicks, forms, changes ---------- */
  document.addEventListener('click', (e) => {
    const el = e.target.closest('[data-act]');
    if (!el || el.matches('input, select, textarea')) return;
    const f = A.acts[el.dataset.act];
    if (f) { e.preventDefault(); f(el, e); }
  });
  document.addEventListener('submit', (e) => {
    const form = e.target.closest('form[data-form]');
    if (!form) return;
    e.preventDefault();
    const f = A.forms[form.dataset.form];
    if (f) f(form);
  });
  document.addEventListener('change', (e) => {
    const t = e.target;
    if (t.matches('[data-bind]')) {
      const path = t.dataset.bind.split('.');
      if (path[0] === 'book') { A.ui.book[path[1]] = t.value; A.render(); }
      return;
    }
    if (t.matches('[data-topics]')) {
      const target = document.querySelector(t.dataset.topics);
      if (target) target.innerHTML = A.topicOptions(t.value, '');
      return;
    }
    if (t.matches('[data-act]')) { const f = A.acts[t.dataset.act]; if (f) f(t, e); }
  });

  /* ---------- theme ---------- */
  const redrawDock = () => { const d = document.getElementById('dock'); if (d) d.innerHTML = A.dockHtml(); };
  A.acts.dock = () => { A.ui.dock = !A.ui.dock; redrawDock(); };
  A.acts.theme = (el) => { A.state.theme[el.dataset.k] = +el.dataset.v; A.save(); A.applyTheme(); redrawDock(); };
  A.acts['theme-reset'] = () => { A.state.theme = { acc: 0, surf: 0 }; A.save(); A.applyTheme(); redrawDock(); };

  /* ---------- settings and data ---------- */
  A.acts.setPref = (el) => { A.state.prefs = A.state.prefs || { extra: 0, pen: 90 }; A.state.prefs[el.dataset.k] = Number(el.value); A.save(); A.toast('Saved'); };
  A.acts.setExam = (el) => { A.subject(el.dataset.id).examDate = el.value; A.save(); A.toast('Exam date saved'); };
  A.acts.setTarget = (el) => { A.subject(el.dataset.id).target = el.value; A.save(); A.toast('Target saved'); };
  A.acts.setName = (el) => { A.state.name = el.value.trim() || 'You'; A.save(); A.toast('Saved'); };
  A.acts.demo = () => {
    if (A.hasData() && !confirm('This replaces everything with sample data' + (A.sync && A.sync.signedIn() ? ', and the cloud copy too' : '') + '. Continue?')) return;
    A.demo(); A.applyTheme(); location.hash = '#/'; A.render(); A.toast('Sample data loaded');
  };
  A.acts.wipe = () => {
    if (!confirm('Erase all your data' + (A.sync && A.sync.signedIn() ? ' on this device AND in the cloud' : ' on this device') + '? This cannot be undone. Export a backup first if unsure.')) return;
    A.reset(); A.applyTheme(); location.hash = '#/'; A.render();
  };
  A.acts.export = () => {
    const blob = new Blob([JSON.stringify(A.persistable(A.state), null, 2)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'arete-backup-' + A.dayKey() + '.json';
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  };
  A.acts.import = (el) => {
    const file = el.files && el.files[0];
    if (!file) return;
    const rd = new FileReader();
    rd.onload = () => {
      try {
        const data = JSON.parse(rd.result);
        if (!data || !data.subjects || !data.ratings) throw new Error('bad');
        if (!confirm('Replace everything on this device with this backup?')) return;
        A.reset(Object.assign(A.blank(), data)); A.applyTheme(); location.hash = '#/'; A.render(); A.toast('Backup restored');
      } catch (e) { A.toast('That file is not an Areté backup'); }
    };
    rd.readAsText(file);
  };

  /* ---------- go ---------- */
  A.boot(() => {
    if (A.hasData()) { A.snapshot(); A.save(); }
    A.applyTheme();
    window.addEventListener('hashchange', () => A.v4.go(A.render)); // Home's tiles grow into their pages (v4/core.js)
    A.render();
    if (A.sync) A.sync.start();
    A.cardFix.start();
  });

  if ('serviceWorker' in navigator && location.protocol.indexOf('http') === 0) {
    navigator.serviceWorker.register('sw.js').then((reg) => {
      // an app left open (or installed on a phone) keeps running yesterday's code, so look for an update whenever it comes back
      const look = () => { if (document.visibilityState === 'visible') reg.update().catch(() => {}); };
      document.addEventListener('visibilitychange', look); window.addEventListener('focus', look);
      setInterval(look, 30 * 60000); // and every half hour, for a window that is never hidden
    }).catch(() => {});
    // once a new version has taken over, load it straight away on Home and the Cards table, where nothing can be lost, and
    // anywhere else at the next change of page, never in the middle of a lap
    let fresh = false;
    navigator.serviceWorker.addEventListener('controllerchange', () => {
      if (fresh || !navigator.serviceWorker.controller) return;
      fresh = true; A.stale = true;
      const load = () => { (A.saveSettled ? A.saveSettled() : Promise.resolve()).then(() => location.reload()); }; // never mid-write
      if (/^(#\/?(home|cards)?)?$/.test(location.hash) && !document.querySelector('dialog[open]') && !/INPUT|TEXTAREA/.test((document.activeElement || {}).tagName)) load();
      else window.addEventListener('hashchange', load, { once: true });
    });
  }
})();
