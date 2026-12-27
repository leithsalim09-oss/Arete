/* The unseen papers' page (#/unseen): a card for each, what is left to sit, and the marks of the ones you have done.
   It shows a paper's name, length and time, never what is in it. Rules: docs/unseen-papers.md. */
(function () {
  const A = window.A, V = A.v4, U = A.unseen, esc = A.esc;
  const desk = `<div class="bg" id="desk"><img src="${V.img('desk')}" alt=""></div>`;
  const SETS = [['feb', 'For the February mocks'], ['summer', 'For the summer exams']];
  const long = (m) => { m = Math.ceil(m); return m < 60 ? m + ' min' : Math.floor(m / 60) + ' h' + (m % 60 ? ' ' + m % 60 + ' min' : ''); };
  const card = (x) => {
    const s = A.subject(x.sid); if (!s) return '';
    const run = A.paperInProgress(), on = run && run.shape === 'unseen:' + x.id, z = U.sat(x.id), mins = U.limit(x);
    const o = { sid: x.sid, subject: s.name, name: x.name, mins: Math.ceil(mins), marks: x.marks, front: Object.assign(U.front(x), { ts: z ? z.ts : undefined }) };
    if (on) Object.assign(o, { act: 'v4carry', bin: true, data: '', tag: run.phase === 'mark' ? 'Waiting to be marked' : 'On the clock', why: '', go: run.phase === 'mark' ? 'Mark it' : 'Carry on' });
    else if (z) Object.assign(o, { act: 'unResult', data: `data-id="${esc(z.id)}"`, tag: 'Done ' + V.date(A.dayKey(z.ts), { day: 'numeric', month: 'long' }), why: `${z.got} out of ${z.marks}${A.shownGrade(z.earned) ? ', grade ' + z.earned : ''}.`, go: 'See the result' });
    else Object.assign(o, { act: 'unStart', data: `data-id="${x.id}"`, tag: 'Not opened', why: `${x.marks} marks, ${long(mins)}.`, go: 'Start' });
    if (!z) delete o.front.ts;
    return V.offer(o);
  };
  A.routes.unseen = {
    render: () => `${desk}<div class="head"><h1>Unseen papers. <i>One sitting each.</i></h1></div>${SETS.map(([k, t]) => { const l = U.LIST.filter((x) => x.set === k); return l.length ? `<h2 class="unset">${t}</h2><div class="shelf">${l.map(card).join('')}</div>` : ''; }).join('')}`
  };
  A.acts.unResult = (el) => { location.hash = '#/papers/result?id=' + encodeURIComponent(el.dataset.id); };
  let busy = false;
  A.acts.unStart = (el) => {
    const x = U.get(el.dataset.id); if (!x || busy) return;
    if (A.paperInProgress() && !confirm('A paper is already running. Throw it away and start this one?')) return;
    if (!confirm(`Start ${x.name} now? You see every question and the clock runs for ${long(U.limit(x))}.`)) return;
    busy = true; U.start(x).catch(() => A.toast('Could not open the paper. Check your connection')).then(() => { busy = false; });
  };

  // after a reload the questions are read again before the paper is drawn
  ['papers/sit', 'papers/mark'].forEach((k) => {
    const r = A.routes[k], { render, mount } = r;
    r.render = function (q) {
      const p = A.paperInProgress(); if (!p || U.ready(p)) return render.call(this, q);
      U.loadFor(p).then(() => { if (A.parseRoute().key === k) A.render(); }, () => { const h = document.querySelector('#unwait'); if (h) h.innerHTML = 'Could not open it. <i>Check your connection.</i>'; });
      return `${desk}<div class="head"><h1 id="unwait">Opening <i>your paper.</i></h1></div>`;
    };
    r.mount = function (q) { const p = A.paperInProgress(); if ((!p || U.ready(p)) && mount) mount.call(this, q); };
  });
})();
