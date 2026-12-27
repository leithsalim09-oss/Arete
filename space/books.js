/* The three books from Mocks (v4/mocks.js), holding everything you have written. Same covers, same way of opening; inside, the pages are
   night sky (open-*.webp). A book opens on its contents: papers and pages on the left, topics on the right. A topic or a paper gets a spread of its own.
   A: { esc, plural, subject(k), items(k, kind), topics(k), topic(id), set(id), cards(list), badge(z), grade(g), when(t), develop(el), changed(), inside } */
window.Books = function (host, A) {
  const $ = (s, r = host) => r.querySelector(s), $$ = (s, r = host) => [...r.querySelectorAll(s)], { esc, plural } = A;
  const INK = { cs: '#d13445', maths: '#3a6be0', econ: '#cf9a26' }, KEYS = Object.keys(INK), KINDS = [['', 'All'], ['note', 'Notes'], ['lesson', 'Lessons'], ['quali', 'Quali'], ['race', 'Race sims'], ['mock', 'Mocks']], NAME = { quali: 'Qualifying', race: 'Race sim', mock: 'Mock', lesson: 'Lesson' };
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = matchMedia('(hover:none)').matches, narrow = () => innerWidth < 900, img = (n) => `${n}.webp`;
  let open = '', at = { v: 'list' }, leaf = 0, kind = '', moving = false, lit = '', timer = 0, on = false;

  /* ---------- the shelf ---------- */
  const front = (k) => `<span class="fr4"><img class="art" src="${img('cover-' + k)}" alt=""><img class="glow4" src="${img('glow-' + k)}" alt=""><span class="sheen"></span></span>`;
  // where each book stands in the sky (sky.js); on a phone they keep a size you can read
  // moving about only slides and scales the whole shelf, which costs the iPad next to nothing; settle() then sets the books in place, sharp again
  let fresh = false, set0 = null, still = 0; const stand = () => { const w = A.spots(), { k, z, at: p } = w, h = z * Math.max(k * 80, Math.min(148, k * 92)); set0 = w; return `--bh:${h.toFixed(1)}px;` + KEYS.map((s) => `--${s}x:${p[s][0].toFixed(1)}px;--${s}y:${(p[s][1] - h * 0.02).toFixed(1)}px`).join(';'); };
  const shelf = () => `<div class="bk3${fresh ? ' in' : ''}" style="${stand()}"><div class="stage4">${KEYS.map((k) => { const s = A.subject(k); return `<button class="b4" data-book="${k}" style="--k:${INK[k]};left:var(--${k}x);top:var(--${k}y)" aria-label="Open ${esc(s.name)}"><span class="vol">${front(k)}</span></button>`; }).join('')}</div></div>`;
  const light = (k) => { if (k === lit || !$('.bk3')) return; lit = k; $$('.b4').forEach((b) => { const o = b.dataset.book === k; b.classList.toggle('on', o); if (!o) { const v = $('.vol', b); v.style.setProperty('--tx', '0deg'); v.style.setProperty('--ty', '0deg'); } }); $('.bk3').classList.toggle('some', !!k); };
  const lean = (b, e) => { const r = b.getBoundingClientRect(), u = (e.clientX - r.left) / r.width - 0.5, v = (e.clientY - r.top) / r.height - 0.5, w = $('.vol', b); w.style.setProperty('--ty', u * 30 + 'deg'); w.style.setProperty('--tx', -v * 20 + 'deg'); w.style.setProperty('--gx', (u + 0.5) * 100 + '%'); w.style.setProperty('--gy', (v + 0.5) * 100 + '%'); };
  const tour = () => { clearInterval(timer); if (!touch || calm) return; let i = -1; const next = () => { if (on && !open && !moving && $('.bk3')) light(KEYS[i = (i + 1) % 3]); }; timer = setInterval(next, 3600); setTimeout(next, 700); };

  /* ---------- what is on the pages ---------- */
  const row = (o) => `<li class="ct${o.two ? ' two' : ''}"><button class="nm" ${o.act}>${o.badge || ''}<span>${esc(o.name)}${o.small ? `<small>${esc(o.small)}</small>` : ''}</span></button><i></i><em>${o.end || ''}</em></li>`;
  const score = (z) => (z.of ? `${z.got}/${z.of}` : z.kind === 'lesson' && z.done ? `${z.done} of ${z.parts} parts` : '');
  const contents = () => {
    const s = A.subject(open), l = A.items(open, kind), none = { '': 'Nothing in this book yet. Start a page, or finish a paper and it lands here.', note: 'No pages of your own yet.', lesson: 'No lessons yet. They land here once you have added one in Lessons.', quali: 'No Qualifying papers yet. They land here when you finish a lap.', race: 'No race sims yet. They land here once you have marked one.', mock: 'No mocks yet. They land here once you have marked one.' }[kind];
    return `<div class="pgh"><h1>${esc(s.name)}</h1><div class="kinds" role="group" aria-label="Show">${KINDS.map(([k, n]) => `<button data-kind="${k}" aria-pressed="${k === kind}">${n}</button>`).join('')}</div></div>
      <ol class="run">${l.map((z) => (z.kind ? row({ two: 1, act: `data-set="${esc(z.id)}"`, badge: A.badge(z), name: z.name, small: `${z.name === NAME[z.kind] || /mock$/i.test(z.name) ? '' : NAME[z.kind] + ', '}${A.when(z.at)}${z.sample ? ', sample' : ''}`, end: score(z) }) : row({ two: 1, act: `data-id="${esc(z.id)}"`, badge: '<b class="rk pgi"><svg aria-hidden="true"><use href="#i-page"/></svg></b>', name: z.name, small: `${z.topic}, ${A.when(z.at)}${z.sample ? ', sample' : ''}`, end: z.end }))).join('') || `<li class="bare">${none}</li>`}</ol>`;
  };
  const topicRows = (l) => `<ol>${l.map((t) => (t.sec ? `<li class="sec">${esc(t.sec)}</li>` : row({ act: `data-t="${esc(t.id)}"`, badge: A.grade(t.g), name: t.name, end: t.n ? plural(t.n, 'page') : '' }))).join('')}</ol>`;
  // the topics, dealt out over as many pages as they need
  const deal = () => {
    const T = A.topics(open); if (narrow()) return [T]; const cap = Math.max(5, Math.floor(($('.tome').clientHeight * 0.87 - 64) / 40)), out = []; let p = [];
    T.forEach((t, i) => { if (p.length >= cap || (t.sec && p.length >= cap - 1)) { out.push(p); p = []; } p.push(t); }); if (p.length) out.push(p); return out;
  };
  const topicPage = () => {
    const t = A.topic(at.id), here = A.items(open, '').filter((z) => z.kind && z.tids.includes(t.id)), list = (name, l) => (l.length ? `<ol><li class="sec">${name}</li>${l.map((z) => row({ two: 1, act: `data-set="${esc(z.id)}"`, badge: A.badge(z), name: z.name, small: `${NAME[z.kind]}, ${A.when(z.at)}`, end: score(z) })).join('')}</ol>` : '');
    return [`<div class="pgh"><h1>${esc(t.name)}</h1><p>${[esc(t.group), t.g ? 'Grade ' + t.g : '', t.n ? plural(t.n, 'page') : ''].filter(Boolean).join(', ')}</p><div class="hrow"><button class="go" data-new="${esc(t.id)}">New page</button>${A.inside ? `<button class="ghost" data-topic="${esc(t.id)}">Practise</button>` : ''}</div></div>${list('Lessons on this', here.filter((z) => z.kind === 'lesson'))}${list('Papers with this in', here.filter((z) => z.kind !== 'lesson'))}`,
      t.cards.length ? `<div class="grid">${A.cards(t.cards)}</div>` : `<div class="blank"><b>Nothing here yet.</b><p>Start a page and it is kept in this book.</p></div>`];
  };
  const lessonPage = (z) => { // your teacher's parts and the questions, and how each one went
    const P = z.pages, left = P.find((p) => p.mark === null && p.key.includes('.'));
    return [`<div class="pgh"><h1>${esc(z.name)}</h1><p>Lesson, ${A.when(z.at)}, ${z.done} of ${plural(z.parts, 'part')} done</p>
      ${z.of ? `<div class="tot4"><b>${z.got}</b><span>right out of ${z.of}</span></div>` : ''}<div class="hrow"><button class="go" data-id="${esc(P[0].id)}">Look through it</button><button class="ghost" data-lesson="${esc(z.lesson)}">${left ? 'Carry on in Lessons' : 'Open the lesson'}</button></div></div>
      <ol>${P.map((p) => row({ act: `data-id="${esc(p.id)}"`, badge: `<b class="rk num">${p.n}</b>`, name: p.lab, end: p.mark && p.mark.say ? `<span class="${{ got: 'full', lost: 'nil' }[p.mark.how] || ''}">${esc(p.mark.say)}</span>` : '' })).join('')}</ol>`,
      `<div class="grid">${A.cards(P.map((p) => ({ page: p, set: z })), true)}</div>`];
  };
  const paperPage = () => {
    const z = A.set(at.id); if (z.kind === 'lesson') return lessonPage(z); const P = z.pages, worst = [...P].sort((a, b) => (b.mark.of - b.mark.got) - (a.mark.of - a.mark.got))[0], lost = worst ? worst.mark.of - worst.mark.got : 0, many = new Set(P.map((p) => p.tid)).size > 1;
    const say = [z.mins ? (z.limit ? `Done in ${z.mins} of ${plural(z.limit, 'minute')}.` : `Done in ${plural(z.mins, 'minute')}.`) : '', lost ? `Question ${worst.n}${many ? `, ${worst.topic},` : ''} cost the most, ${plural(lost, 'mark')}.` : 'Full marks.'].filter(Boolean).join(' ');
    return [`<div class="pgh"><h1>${esc(z.name)}</h1><p>${[/mock$/i.test(z.name) ? '' : NAME[z.kind], z.rank ? `grade ${esc(z.rank)} paper` : '', A.when(z.at), z.sample ? 'sample' : ''].filter(Boolean).join(', ').replace(/^./, (c) => c.toUpperCase())}</p>
      <div class="tot4"><b>${z.got}</b><span>out of ${z.of}</span>${z.place ? `<strong>P${z.place}</strong>` : z.grade ? A.grade(z.grade) : ''}</div><p>${esc(say)}</p><div class="hrow"><button class="go" data-id="${esc(P[0].id)}">Look through it</button><button class="ghost" data-bin="${esc(z.id)}">Delete</button></div></div>
      <ol>${P.map((p) => row({ act: `data-id="${esc(p.id)}"`, badge: `<b class="rk num">${p.lab ? esc(p.lab) : p.n}</b>`, name: many ? p.topic : z.runs && p.lab ? `Session ${p.lab.slice(1, 2)}${z.runs[p.lab.slice(1, 2) - 1] ? `, P${z.runs[p.lab.slice(1, 2) - 1]}` : ''}` : p.name, end: `<span class="${p.mark.got >= p.mark.of ? 'full' : p.mark.got ? '' : 'nil'}">${p.mark.got}/${p.mark.of}</span>` })).join('')}</ol>`,
      `<div class="grid">${A.cards(P.map((p) => ({ page: p, set: z })), true)}</div>`];
  };
  const spread = () => { // the two pages as they should look now
    if (at.v === 'topic') return topicPage(); if (at.v === 'set' && A.set(at.id)) return paperPage(); at = { v: 'list' };
    const P = deal(); if (narrow()) return [contents(), topicRows(P[0])]; const last = Math.max(0, Math.ceil((P.length - 1) / 2)); leaf = Math.min(leaf, last); const l = leaf ? topicRows(P[leaf * 2 - 1] || []) : contents(), r = topicRows(P[leaf * 2] || []);
    return [l + (leaf ? '<button class="turn l" data-turn="-1" aria-label="Back a page"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 6-6 6 6 6"/></svg></button>' : ''), r + (leaf < last ? '<button class="turn r" data-turn="1" aria-label="Turn the page"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6 6 6-6 6"/></svg></button>' : '')];
  };
  const nodes = (html) => { const d = document.createElement('div'); d.innerHTML = html; return [...d.childNodes]; };
  const fill = () => { const [l, r] = spread(); $('.pgl').replaceChildren(...nodes(l)); $('.pgr').replaceChildren(...nodes(r)); $$('.pg').forEach((p) => { p.scrollTop = 0; }); A.develop(host); A.changed(); };
  // the page lifts, turns over the spine and lands. d is the way it turns; change says what comes next
  const flip = (d, change) => {
    if (moving) return; const T = $('.tome'), L = $('.pgl', T), Rt = $('.pgr', T); change(); if (calm || narrow()) { fill(); T.scrollIntoView && narrow() && host.scrollTo(0, 0); return; }
    moving = true; const [l, r] = spread(), now = [nodes(l), nodes(r)], f = document.createElement('div'), fwd = d > 0; f.className = 'lf ' + (fwd ? 'fwd' : 'rev'); f.inert = true;
    f.innerHTML = `<div class="fa"><section class="pg ${fwd ? 'pgr' : 'pgl'}"></section></div><div class="fb"><section class="pg ${fwd ? 'pgl' : 'pgr'}"></section></div>`;
    const [a, b] = $$('.pg', f), turn = fwd ? Rt : L, stay = fwd ? L : Rt; a.append(...turn.childNodes); b.append(...now[fwd ? 0 : 1]); turn.replaceChildren(...now[fwd ? 1 : 0]); turn.scrollTop = 0; T.append(f); stay.inert = true; A.develop(host); A.changed();
    f.animate([{ transform: 'rotateY(0)' }, { transform: `rotateY(${fwd ? -180 : 180}deg)` }], { duration: 760, easing: 'cubic-bezier(.45,.05,.25,1)', fill: 'forwards' }).onfinish = () => { stay.replaceChildren(...b.childNodes); stay.scrollTop = 0; stay.inert = false; f.remove(); moving = false; };
  };

  /* ---------- the book leaves the shelf, comes to you, and its cover swings open. Going back runs it the other way ---------- */
  const tome = (k) => `<div class="tablet" style="--k:${INK[k]}"></div><div class="tome ${k}" style="--bk:url(${new URL(`open-${k}.webp`, document.baseURI).href})"><section class="pg pgl"></section><section class="pg pgr"></section></div>`;
  const draw = () => { host.classList.toggle('open', !!open); if (open) { host.innerHTML = tome(open); fill(); } else { lit = ''; host.innerHTML = shelf(); A.changed(); } host.scrollTop = 0; };
  const quad = (w, h, q) => { // a flat picture mapped onto any four corners
    const [[x0, y0], [x1, y1], [x2, y2], [x3, y3]] = q, a = x1 - x2, b = x3 - x2, c = x0 - x1 + x2 - x3, d = y1 - y2, e = y3 - y2, f = y0 - y1 + y2 - y3, D = a * e - b * d, g = (c * e - b * f) / D, k = (a * f - c * d) / D;
    return `matrix3d(${[(x1 - x0 + g * x1) / w, (y1 - y0 + g * y1) / w, 0, g / w, (x3 - x0 + k * x3) / h, (y3 - y0 + k * y3) / h, 0, k / h, 0, 0, 1, 0, x0, y0, 0, 1].map((n) => +n.toFixed(9)).join(',')})`;
  };
  const ease = (u) => (u < 0.5 ? 4 * u * u * u : 1 - (2 - 2 * u) ** 3 / 2), clamp = (u) => Math.max(0, Math.min(1, u));
  const set = (k, out) => { open = out ? '' : k; if (!out) leaf = 0; draw(); };
  const lift = (k, out) => {
    if (moving) return; if (out) { at = { v: 'list' }; leaf = 0; if (!seen().includes(k)) A.home(true); } if (calm || narrow()) { set(k, out); return; }
    moving = true; const im = new Image(), O = document.createElement('div'); im.src = `open-${k}.webp`; O.className = 'opening';
    im.decode().catch(() => {}).then(() => {
      if (!on) { moving = false; set(k, out); return; }
      let scene, S, FR, size, T; const box = () => { const r = $('.tome').getBoundingClientRect(); T = [r.left, r.top, r.width, r.height]; };
      const grab = () => {
        const f = $(`.b4[data-book="${k}"] .fr4`); size = [f.offsetWidth, f.offsetHeight];
        S = [[0, 0], [100, 0], [100, 100], [0, 100]].map(([x, y]) => { const i = document.createElement('i'); i.style.cssText = `position:absolute;width:0;height:0;left:${x}%;top:${y}%`; f.append(i); const r = i.getBoundingClientRect(); i.remove(); return [r.left, r.top]; });
        scene = $('.bk3').cloneNode(true); $(`[data-book="${k}"] .vol`, scene).style.visibility = 'hidden'; FR = f.cloneNode(true); FR.style.cssText = `width:${size[0]}px;height:${size[1]}px`;
      };
      if (out) { box(); set(k, true); grab(); $('.bk3').style.visibility = 'hidden'; } else { grab(); set(k, false); box(); }
      const tm = $('.tome'), [X, Y, W, H] = T, mid = X + W / 2, hw = W / 2, [fw, fh] = size; if (tm) tm.style.visibility = 'hidden';
      O.innerHTML = '<div class="o1"></div><div class="o2"></div><div class="o3"></div>'; O.prepend(scene); document.body.append(O);
      const [base, cover, back] = ['.o1', '.o2', '.o3'].map((x) => $(x, O));
      [base, back].forEach((x, i) => { x.style.cssText = `width:${hw}px;height:${H}px;background-image:url(${im.src});background-position:${i ? 0 : 100}% 0`; }); cover.append(FR); cover.style.cssText = `width:${fw}px;height:${fh}px;--k:${INK[k]}`;
      // where the closed cover sits once it is in front of you: over the right-hand page
      const L = mid - W * 0.004, R = X + W * 0.995, t = Y + H * 0.024, b = Y + H * 0.976, C = [[L, t], [R, t], [R, b], [L, b]];
      const page = (q) => { const p = (u, v) => { const l = [q[0][0] + (q[3][0] - q[0][0]) * v, q[0][1] + (q[3][1] - q[0][1]) * v], r = [q[1][0] + (q[2][0] - q[1][0]) * v, q[1][1] + (q[2][1] - q[1][1]) * v]; return [l[0] + (r[0] - l[0]) * u, l[1] + (r[1] - l[1]) * u]; }, a = (mid - L) / (R - L), z = (mid + hw - L) / (R - L); return [p(a, -0.025), p(z, -0.025), p(z, 1.025), p(a, 1.025)]; };
      const frame = (p) => { // it keeps its own shape while closed, and widens to the page as it turns
        const a = ease(clamp(p / 0.52)), h = ease(clamp((p - 0.42) / 0.58)) * Math.PI, sh = L + (b - t) * fw / fh, x4 = sh + (R - sh) * Math.min(1, h / 1.5), q = S.map((s, i) => [s[0] + ((i === 1 || i === 2 ? x4 : C[i][0]) - s[0]) * a, s[1] + (C[i][1] - s[1]) * a]);
        scene.style.opacity = 1 - Math.min(1, p / 0.4); base.style.transform = quad(hw, H, page(q)); base.style.opacity = Math.min(1, p * 14);
        const wd = q[1][0] - q[0][0], f = 1 / (1 - Math.sin(h) * 0.3), cy = (q[0][1] + q[3][1]) / 2, x1 = q[0][0] + wd * Math.cos(h) * f, tilt = (i) => cy + (q[i][1] - cy) * f, over = h > Math.PI / 2;
        cover.style.visibility = over ? 'hidden' : ''; back.style.visibility = over ? '' : 'hidden';
        if (!over) { cover.style.transform = quad(fw, fh, h < 0.001 ? q : [q[0], [x1, tilt(1)], [x1, tilt(2)], q[3]]); cover.style.filter = `brightness(${1 - Math.sin(h) * 0.5})`; return; }
        const xl = q[0][0] + (x1 - q[0][0]) * hw / (R - L), top = tilt(1), bot = tilt(2), m = (bot - top) * 0.025, n = (q[3][1] - q[0][1]) * 0.025; back.style.transform = quad(hw, H, [[xl, top - m], [mid, q[0][1] - n], [mid, q[3][1] + n], [xl, bot + m]]); back.style.filter = `brightness(${0.55 - 0.45 * Math.cos(h)})`;
      };
      const t0 = performance.now(), dur = out ? 900 : 1250; frame(out ? 1 : 0);
      const tick = (now) => { const u = clamp((now - t0) / dur); frame(out ? 1 - u : u); if (u < 1 && on) { requestAnimationFrame(tick); return; } if (tm) { tm.style.visibility = ''; $$('.pg', tm).forEach((x) => x.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 320 })); } if (out) $('.bk3').style.visibility = ''; O.remove(); moving = false; if (out) place(); };
      requestAnimationFrame(tick);
    });
  };

  /* ---------- hands ---------- */
  host.addEventListener('click', (e) => {
    const b = e.target.closest('[data-book],[data-kind],[data-turn]'); if (!b || moving) return;
    if (b.dataset.book) { at = { v: 'list' }; lift(b.dataset.book); } else if (b.dataset.kind !== undefined) { kind = b.dataset.kind; const h = nodes(contents()); $('.pgl').replaceChildren(...h); const s = $(`[data-kind="${kind}"]`); if (s) s.focus({ preventScroll: true }); } else { const d = +b.dataset.turn; flip(d, () => { leaf += d; }); }
  });
  Swipe(() => on && open && !moving && document.body.dataset.at === 'sky' && !narrow(), (d) => { // from a topic or a paper, back is to the contents
    if (at.v !== 'list') { if (d > 0) return false; flip(-1, () => { at = { v: 'list' }; }); return true; } if (!$(`.tome .turn.${d > 0 ? 'r' : 'l'}`)) return false; flip(d, () => { leaf += d; }); return true;
  });
  host.addEventListener('pointermove', (e) => { if (e.pointerType === 'touch' || e.buttons || moving || open) return; const b = e.target.closest('.b4'); light(b ? b.dataset.book : ''); if (b && !calm) lean(b, e); });
  host.addEventListener('pointerleave', () => { if (!open && !moving && !touch) light(''); });
  host.addEventListener('focusin', (e) => { const b = e.target.closest('.b4'); if (b && b.matches(':focus-visible')) { light(b.dataset.book); if (!seen().includes(b.dataset.book)) A.home(); } });
  let rz = 0; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => { if (on && open && !moving) fill(); }, 140); place(); });
  const place = () => { clearTimeout(still); const b = $('.bk3'); if (on && b && !open && !moving) { b.style.cssText = stand(); $('.stage4').style.transform = ''; lost(); } };
  const follow = () => {
    const b = $('.stage4'); if (!on || !b || open || moving) return; const w = A.spots(), m = w.z / set0.z, [x, y] = w.at.maths, [a, c] = set0.at.maths;
    b.style.transform = `translate3d(${x - a * m}px,${y - c * m}px,0) scale(${m})`; lost(w); clearTimeout(still); still = setTimeout(place, 160);
  };
  const seen = (w = A.spots()) => KEYS.filter((k) => { const [x, y] = w.at[k]; return x > 0 && x < innerWidth && y > 60 && y < innerHeight; });
  const lost = (w) => { host.classList.toggle('away', !seen(w).length); }; // no book in sight: offer the way back

  return {
    show() { on = true; moving = false; document.querySelectorAll('.opening').forEach((o) => o.remove()); fresh = true; draw(); fresh = false; tour(); }, place, follow, hide() { on = false; clearInterval(timer); },
    // to a topic or a paper: turns to it if its book is open, otherwise opens the book there
    go(k, to) { if (!on || open !== k) { open = k; leaf = 0; at = to; if (on) draw(); return; } if (at.v === to.v && at.id === to.id) { fill(); return; } flip(1, () => { at = to; }); },
    back() { if (moving) return true; if (!open) return false; if (at.v !== 'list') flip(-1, () => { at = { v: 'list' }; }); else if (leaf) flip(-1, () => { leaf = 0; }); else lift(open, true); return true; },
    refresh() { if (on && !moving) draw(); }, get open() { return open; }, get at() { return at; }, get name() { return at.v !== 'list' || leaf ? A.subject(open).name : 'Books'; }
  };
};
