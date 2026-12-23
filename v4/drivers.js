/* The championship as a list of names, spaced by the points between them, beside the driver you are chasing. */
(function () {
  const A = window.A, V = A.v4, esc = A.esc, $ = V.$, $$ = V.$$, S = A.season;
  A.routes['drivers/all'] = A.routes.drivers; // teams, power rankings and every driver's numbers
  let foe = '', finish = 0;

  const nameOf = (id) => (id === 'you' ? 'You' : id === 'ghost' ? 'You, last month' : (A.driverById(id) || { name: id }).name);
  const teamOf = (id) => A.TEAMS[id === 'you' || id === 'ghost' ? 'arete' : A.driverById(id).team];
  const rating = (id, sid) => {
    if (id !== 'you' && id !== 'ghost') return A.driverRating(A.driverById(id), sid);
    const now = A.subjectRating(A.subject(sid)), then = id === 'ghost' ? A.valueAgo(sid, 28) : now;
    return then == null ? null : Math.round(then);
  };
  const table = () => S.standings().map((x) => ({ id: x.id, pts: x.total }));
  // the next school test, and the order the others would finish in on their ratings
  const nextRace = () => A.gp.all().filter((e) => !e.result && e.date >= V.today()).sort((a, b) => (a.date < b.date ? -1 : 1))[0] || null;
  const order = (e) => A.DRIVERS.slice().sort((a, b) => A.driverRating(b, e.subjectId) - A.driverRating(a, e.subjectId)).map((d) => d.id);

  const drawRoll = () => {
    const e = nextRace(), cars = table(), ord = e ? order(e) : [], pos = finish ? ord.length + 2 - finish : 0;
    if (pos) ord.splice(pos - 1, 0, 'you');
    const add = (id) => { const i = pos ? ord.indexOf(id) : -1; return i < 0 ? 0 : A.gp.PTS[i] || 0; };
    const all = cars.map((c, i) => ({ id: c.id, t: c.pts + add(c.id), i })).sort((a, b) => b.t - a.t || a.i - b.i), box = $('#roll'), was = new Map($$('button', box).map((b) => [b.dataset.id, b.offsetTop]));
    if (!was.size) box.innerHTML = all.map((c) => `<button data-act="v4foe" data-id="${c.id}"${c.id === 'you' ? ' class="me"' : ''}><small></small><span>${esc(nameOf(c.id))}</span><em></em></button>`).join('');
    all.forEach((c, i) => {
      const b = $(`[data-id="${c.id}"]`, box); $('small', b).textContent = i + 1; $('em', b).textContent = c.t;
      b.style.marginTop = i ? Math.min(70, (all[i - 1].t - c.t) * 3.4) + 'px' : 0;
      if (box.children[i] !== b) box.insertBefore(b, box.children[i]);
    });
    if (!V.calm && was.size) $$('button', box).forEach((b) => { const d = was.get(b.dataset.id) - b.offsetTop; if (d) b.animate([{ transform: `translateY(${d}px)` }, { transform: 'none' }], { duration: 520, easing: 'cubic-bezier(.2,.8,.25,1)' }); });
    const mine = all.findIndex((c) => c.id === 'you') + 1, got = add('you'), say = $('#fsay');
    if (say) {
      $('#fpos').innerHTML = pos ? `If you finish <b>P${pos}</b>` : `What could the ${esc(e.name)} change?`;
      say.textContent = pos ? `${got ? `You take ${got} points` : 'No points'} and ${mine > 1 ? `sit P${mine}.` : 'lead the championship.'}` : 'Drag to try a result.';
    }
    return all;
  };
  const drawDuel = () => {
    const cars = table(), pts = (id) => (cars.find((c) => c.id === id) || { pts: 0 }).pts, d = A.driverById(foe), t = teamOf(foe);
    $$('#roll button').forEach((b) => b.setAttribute('aria-pressed', b.dataset.id === foe));
    const bars = (label, a, b, base) => { const m = Math.max(a || 0, b || 0, 1), w = (v) => (v == null ? 0 : Math.max(0, 100 * (v - base) / Math.max(1, m - base))); return `<div class="vs"><p><b>${a == null ? '–' : A.fmt(a)}</b><span>${esc(label)}</span><b>${A.fmt(b)}</b></p><i class="y" style="width:${w(a)}%"></i><i style="width:${w(b)}%"></i></div>`; };
    $('#duel').innerHTML = foe === 'you' ? `<h2>You</h2><span class="mono">${esc(t[0])}</span>${V.subjects().map((s) => { const r = rating('you', s.id); return `<div class="stat">${esc(s.name)}<b>${r == null ? '–' : A.fmt(r)}</b></div>`; }).join('')}<p class="soft">Pick another driver to compare.</p>`
      : `<h2>You and ${foe === 'ghost' ? 'last month' : esc(nameOf(foe))}</h2><span class="mono">${esc(t[0])}</span>${d ? `<p class="soft">${esc(d.quirk)}</p>` : ''}${bars('Points', pts('you'), pts(foe), 0)}${V.subjects().map((s) => bars(s.name, rating('you', s.id), rating(foe, s.id), 1000)).join('')}`;
  };
  A.acts.v4foe = (el) => { foe = el.dataset.id; drawDuel(); };

  A.routes.drivers = {
    render() {
      const e = nextRace();
      return `<div class="bg"><img src="gallery/driver-night.webp?v=2" alt=""></div><div class="roll" id="roll" tabindex="0" aria-label="Championship, first to last"></div>
        <aside class="dinfo"><div id="duel" aria-live="polite"></div>${e ? `<div class="whatif"><label for="finish"><strong id="fpos"></strong><span id="fsay" aria-live="polite"></span></label><input id="finish" type="range" min="0" max="${A.DRIVERS.length + 1}" step="1" value="0" aria-label="Your finishing position in the ${esc(e.name)}"></div>` : ''}<a class="ghost" href="#/drivers/all">Teams and driver form</a></aside>`;
    },
    mount() {
      finish = 0; const all = drawRoll(), i = all.findIndex((c) => c.id === 'you');
      if (!foe) foe = i > 0 ? all[i - 1].id : (all[1] || all[0]).id;
      drawDuel();
      const r = $('#finish'); if (r) r.oninput = () => { finish = +r.value; drawRoll(); };
      const me = $('#roll .me'), roll = $('#roll'); if (me && roll.scrollHeight > roll.clientHeight) roll.scrollTop = me.offsetTop - roll.clientHeight * 0.45;
    }
  };
})();
