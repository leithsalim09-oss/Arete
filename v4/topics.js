/* Topics: a quilt where every topic is a tile. Big means more marks in the exam, the colour is your grade. It says what to do next, and
   a tile grows into that topic's own page. The sums and the paper buttons are shared with Mocks (v4/wheel.js). */
(function () {
  const A = window.A, V = A.v4, esc = A.esc, L = A.TOPIC_LADDER, HUE = V.HUE, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const keep = { get(k, d) { try { return localStorage.getItem('arete-topics-' + k) || d; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem('arete-topics-' + k, v); } catch (e) { /* blocked */ } } };
  const PARTS = { 1: 'Pure', 2: 'Statistics', 3: 'Mechanics' }, part = (t) => (A.topic(t.id).topic.name.match(/^[123]/) || ['1'])[0];
  const gain = (t) => t.w * (1 - Math.min(1, t.at / 5)), marks = (n) => (n < 0.95 ? 'under a mark' : `about ${n < 3 ? String(Math.round(n * 2) / 2) : Math.round(n)} mark${Math.round(n * 2) / 2 === 1 ? '' : 's'}`);
  const grade = (t) => (t.g ? t.g.g : ''), names = (t) => t.n, best = (l) => l.slice().sort((a, b) => gain(b) - gain(a));
  const lead = (l) => { const id = A.revise.next(sid), b = best(l), t = b.find((x) => x.id === id); return t ? [t].concat(b.filter((x) => x !== t)) : b; }; // today's topic to revise first (revise.js)
  let sid = 'maths', bit = keep.get('part', '1'), by = keep.get('size', 'marks');
  const listOf = (s, p) => V.topicsOf(s).filter((t) => s !== 'maths' || !p || part(t) === p);

  /* ---------- tiles that fill a box, each as near square as it can be ---------- */
  const fill = (items, x, y, w, h) => {
    const out = [], sum = items.reduce((a, i) => a + i.v, 0) || 1, k = w * h / sum, rest = items.slice().sort((a, b) => b.v - a.v);
    while (rest.length) {
      const side = Math.min(w, h), row = []; let area = 0, worst = 1e9;
      while (rest.length) { const a = rest[0].v * k, all = area + a, big = Math.max(...row.map((r) => r.v * k), a), small = Math.min(...row.map((r) => r.v * k), a), bad = Math.max(side * side * big / (all * all), all * all / (side * side * small)); if (row.length && bad > worst) break; worst = bad; area = all; row.push(rest.shift()); }
      const deep = area / side; let at = 0; row.forEach((r) => { const l = r.v * k / deep; out.push(w >= h ? { r, x, y: y + at, w: deep, h: l } : { r, x: x + at, y, w: l, h: deep }); at += l; });
      if (w >= h) { x += deep; w -= deep; } else { y += deep; h -= deep; }
    } return out;
  };
  const size = (t) => (by === 'gain' ? 0.12 + gain(t) : 0.95 + t.w), chapters = (l) => { const m = new Map(); l.forEach((t) => { if (!m.has(t.group)) m.set(t.group, []); m.get(t.group).push(t); }); return [...m].map(([n, ts]) => ({ n, ts, v: ts.reduce((a, t) => a + size(t), 0) })); };
  // names read better in wide tiles, so the box is squeezed, filled with squares and let out again
  const wide = (items, x, y, w, h, k = 1.5) => fill(items, x / k, y, w / k, h).map((r) => ({ ...r, x: r.x * k, w: r.w * k }));
  const quilt = (l, W, H, head = 25) => { const cs = chapters(l), G = 5, T = cs.length > 1 ? head : 0; return wide(cs, 0, 0, W + G * 2, H + G, 1.15).map((c) => ({ n: c.r.n, x: c.x, y: c.y, w: c.w - G * 2, tiles: wide(c.r.ts.map((t) => ({ t, v: size(t) })), c.x, c.y + T, c.w - G * 2, c.h - T - G) })); };
  V.quiltSvg = (s) => { const was = by; by = 'marks'; const l = listOf(s, '1'), q = quilt(l, 520, 300, 0); by = was; return `<svg viewBox="0 0 520 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${q.flatMap((c) => c.tiles).map((r, i) => `<rect class="qt" style="--i:${i}" x="${(r.x + 1).toFixed(1)}" y="${(r.y + 1).toFixed(1)}" width="${Math.max(1, r.w - 2).toFixed(1)}" height="${Math.max(1, r.h - 2).toFixed(1)}" rx="4" fill="${HUE[grade(r.r.t)]}" fill-opacity="${grade(r.r.t) ? 0.78 : 0.5}"/>`).join('')}</svg>`; };
  V.nextTopic = (s) => best(listOf(s))[0];

  // where a long word may break in a narrow tile
  const BREAKS = new Map('expo-nen-tial con-struct-ing fun-da-men-tal fun-da-men-tals log-a-rithms para-met-ric se-quen-ces trans-form-a-tions approx-i-ma-tions re-cip-ro-cal posi-tion sub-sti-tu-tion nu-mer-i-cal si-mul-ta-ne-ous in-equal-i-ties iden-ti-ties lo-cat-ing it-er-a-tion ex-pan-sion no-ta-tion arith-met-ic stand-ard frac-tions vec-tors mag-ni-tude oper-a-tions equa-tions dif-fer-en-tial dif-fer-en-ti-a-tion in-te-gra-tion in-te-grals mod-el-ling har-mon-ic hy-poth-e-sis dis-tri-bu-tion dis-tri-bu-tions prob-a-bil-i-ty cor-re-la-tion re-gres-sion kin-e-mat-ics pro-jec-tiles ac-cel-er-a-tion con-nect-ed pro-gram-ming pro-ce-dur-al rep-re-sen-ta-tion ar-chi-tec-ture op-er-at-ing de-vel-op-ment com-plex-i-ty al-go-rithms gov-ern-ment in-ter-ven-tion de-ter-mi-na-tion com-pet-i-tive com-pe-ti-tion pro-duc-tion eco-nom-ic eco-nom-ics meth-od-ol-o-gy mac-ro-eco-nom-ic per-for-mance in-di-vid-u-al de-ci-sion in-ter-na-tion-al ag-gre-gate struc-tures elas-tic-i-ty mon-e-tar-y ap-pli-ca-tions de-riv-a-tive tra-pe-zi-um raph-son func-tions di-rec-tion meth-ods con-text prob-lems the-o-rem mod-u-lus kin-e-mat-ics sam-pling pop-u-la-tions de-riv-a-tives ge-om-e-try para-met-ric se-quences ser-ies prob-lem solv-ing'.split(' ').map((w) => [w.replace(/-/g, ''), w.split('-').map((x) => x.length)]));
  const soft = (n) => esc(n).replace(/[a-z]{6,}/gi, (w) => { const b = BREAKS.get(w.toLowerCase()); if (!b) return w; let at = 0; return b.map((l) => w.slice(at, at += l)).join('\u00ad'); });

  // how a name goes in its tile, by measuring it: smaller letters if a word is too long, then a hyphen, then on its side
  const pen = document.createElement('canvas').getContext('2d'), span = (w, fs) => { pen.font = `480 ${fs}px Bricolage, sans-serif`; return pen.measureText(w).width * 1.03 - w.length * fs * 0.025; };
  const label = (name, w, h) => {
    const room = w - 19, most = (l, fs) => Math.max(...l.map((x) => span(x, fs))), whole = name.split(/ |(?<=-)/), bits = whole.flatMap((x) => { const b = BREAKS.get(x.toLowerCase().replace(/[^a-z]/g, '')); if (!b) return [x]; let at = 0; return b.map((l) => x.slice(at, at += l) + '-'); });
    let fs = clamp(Math.sqrt(w * h) / 8.4, 11.5, 21); if (w < 38 || h < 30) return { fs, tiny: true };
    for (; fs >= 11; fs -= 0.5) if (most(whole, fs) <= room) return { fs };
    if (most(bits, 11.5) <= room) return { fs: 11.5, cut: true };
    const deep = h - 20, gl = clamp(h * 0.3, 20, 58); for (fs = 12.5; fs >= 11; fs -= 0.5) if (most(whole, fs) <= deep - gl) return { fs, tall: true };
    return most(whole, 10.5) <= deep + 2 ? { fs: 10.5, tall: true, bare: true } : { fs: 11, cut: true }; // bare: no room for the grade letter, the colour still says it
  };

  /* ---------- the wall of topics ---------- */
  const why = (t) => { const g = grade(t), w = V.worth(t.say); return `${g ? 'Grade ' + g : 'No grade yet'}${w ? `, worth ${marks(w)} a paper.` : g && t.g.next ? `. ${V.plural(Math.max(1, Math.round(A.GRADE_FLOOR[t.g.next] - t.g.r)), 'point')} to ${t.g.next}.` : '.'}`; };
  const drawWall = () => {
    const box = V.$('#quilt'); if (!box) return; const l = listOf(sid, bit), W = box.clientWidth; box.style.minHeight = innerWidth <= 760 ? '' : Math.round(Math.max(420, l.length * 8000 / W)) + 'px'; const H = box.clientHeight, top = lead(l)[0], first = new Set(lead(l).slice(0, 3).map((t) => t.id));
    const tag = (t) => `data-t4="${esc(t.id)}" href="#/wheel?t=${encodeURIComponent(t.id)}" data-g="${grade(t)}" aria-label="${esc(t.n)}, ${grade(t) ? 'grade ' + grade(t) : 'no grade yet'}" title="${esc(t.n)}"`;
    if (innerWidth <= 760) { const m = Math.max(...l.map(size)); box.className = 'rows'; box.innerHTML = chapters(l).map((c) => `<h3>${esc(c.n)}</h3>${c.ts.map((t) => `<a class="trow" ${tag(t)}><i class="gl">${grade(t) || '–'}</i><b>${esc(t.n)}</b><u style="width:${clamp(size(t) / m * 100, 4, 100).toFixed(0)}%"></u></a>`).join('')}`).join(''); return; }
    box.className = ''; let n = 0;
    box.innerHTML = quilt(l, W, H).map((c) => `<h3 style="left:${c.x.toFixed(1)}px;top:${c.y.toFixed(1)}px;width:${c.w.toFixed(1)}px" title="${esc(c.n)}">${esc(c.n)}</h3>${c.tiles.map((r) => { const t = r.r.t, w = r.w - 3, h = r.h - 3, { fs, cut, tall, bare, tiny } = label(t.n, w, h), lines = Math.max(1, Math.floor((h - 16 - (h > 74 ? clamp(h * 0.3, 20, 58) : 0)) / (fs * 1.16))); n++;
      return `<a class="tq${first.has(t.id) ? ' first' : ''}${h <= 74 && !tall || bare ? ' flat' : ''}${tall ? ' tall' : ''}" ${tag(t)} style="left:${r.x.toFixed(1)}px;top:${r.y.toFixed(1)}px;width:${w.toFixed(1)}px;height:${h.toFixed(1)}px;--f:${fs.toFixed(1)}px;--l:${lines};--gs:${clamp(h * 0.3, 20, 58).toFixed(0)}px;--i:${n}">${tiny ? '' : `<b>${cut ? soft(t.n) : esc(t.n)}</b>`}<i class="gl">${grade(t) || '–'}</i>${t.g ? `<u style="width:${Math.round(t.g.prog * 100)}%"></u>` : ''}</a>`; }).join('')}`).join('');
    void top;
  };
  const wall = () => {
    const l = listOf(sid, bit), b = lead(l).slice(0, 4), t = b[0], total = l.reduce((a, x) => a + gain(x), 0), known = !!(V.examFor(sid) || {}).stats && (sid !== 'maths' || bit === '1');
    return `<div class="bg"></div><div class="tw"><aside class="tside"><h1>Your <i>topics.</i></h1>
      <div class="seg" role="group" aria-label="Subject">${V.subjects().map((s) => `<button data-act="v4subj" data-s="${s.id}" aria-pressed="${s.id === sid}">${esc(s.name)}</button>`).join('')}</div>
      <a class="tnext" data-t4="${esc(t.id)}" data-g="${grade(t)}" href="#/wheel?t=${encodeURIComponent(t.id)}"><small>Do this next</small><b>${esc(t.n)}</b><span>${esc(why(t))}</span><em class="go">Practise</em></a>
      <div class="tthen"><h2>Then</h2>${b.slice(1).map((x) => `<a data-g="${grade(x)}" href="#/wheel?t=${encodeURIComponent(x.id)}"><i class="gl">${grade(x) || '–'}</i><b>${esc(x.n)}</b></a>`).join('')}</div>
      ${known ? `<p class="soft tsum">${Math.round(total)} marks a paper still to win here.</p>` : ''}</aside>
      <section class="tmain"><div class="tctl">${sid === 'maths' ? `<div class="seg small" role="group" aria-label="Part of Maths">${Object.keys(PARTS).map((p) => `<button data-act="v4part" data-p="${p}" aria-pressed="${p === bit}">${PARTS[p]}</button>`).join('')}</div>` : '<span></span>'}
        <div class="seg small" role="group" aria-label="Tile size"><button data-act="v4size" data-b="marks" aria-pressed="${by === 'marks'}">${known ? 'Marks in the exam' : 'Exam importance'}</button><button data-act="v4size" data-b="gain" aria-pressed="${by === 'gain'}">${known ? 'Marks to gain' : 'Biggest gaps'}</button></div></div>
        <div id="quilt"></div><ol class="gkey2" aria-label="Grade colours">${L.map((g) => `<li data-g="${g}"><i class="gl">${g}</i></li>`).join('')}<li data-g=""><i class="gl">–</i> no grade yet</li></ol></section></div>`;
  };

  /* ---------- one topic ---------- */
  // Bicen Maths and EconplusDal, the same links as everywhere else (lessons.js). Nothing is asked of YouTube until one is tapped
  const vidLink = (v) => 'https://www.youtube.com/watch?v=' + v.video, mins = (v) => (v.mins ? v.mins + ' min' : '');
  const vidList = (vids, show) => `<div id="tvids" class="tvids"${show ? '' : ' hidden'}>${vids.some((v) => !v.start) ? '<p class="soft">Short on time? Do the ones marked Watch first.</p>' : ''}<ul>${vids.map((v, i) => `${v.part && v.part !== (vids[i - 1] || {}).part ? `<li class="vpart"><h3>${esc(v.part)}</h3></li>` : ''}<li><a href="${vidLink(v)}" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.500v15l12-7.500z"/></svg><b>${esc(v.title)}${v.start && vids.some((x) => !x.start) ? '<em>Watch first</em>' : ''}</b><small>${mins(v)}</small></a></li>`).join('')}</ul></div>`;
  A.acts.v4vids = (el) => { const l = V.$('#tvids'), on = l.hidden; l.hidden = !on; el.setAttribute('aria-expanded', on); if (on) l.scrollIntoView({ block: 'nearest', behavior: V.calm ? 'auto' : 'smooth' }); };
  const one = (id, showVids) => {
    const l = V.topicsOf(sid), t = l.find((x) => x.id === id), g = t.g, at = A.topic(id), st = A.tstate(id), has = A.paperPool({ subjectId: sid, topicIds: [id] }).length, cards = A.fc.topicCards(id).length, pages = V.pagesOn(id), done = V.topicHistory(id).length, vids = A.lessons.filter((x) => x.topic === id), e = encodeURIComponent(id), b = best(listOf(sid, sid === 'maths' ? part(t) : '')).filter((x) => x.id !== id)[0], w = V.worth(t.say);
    const facts = [w ? `Worth ${marks(w)} a paper.` : '', g ? (g.next ? `${V.plural(Math.max(1, Math.round(A.GRADE_FLOOR[g.next] - g.r)), 'point')} to ${g.next}.` : 'Top grade for this topic.') : 'No grade yet. Your first paper sets it, or 3 of its cards.', g && g.src === 'cards' ? 'From your cards so far, no questions yet.' : '', st.last ? `Practised ${A.ago(st.last)}.` : ''].filter(Boolean).join(' ');
    const cap = L.indexOf(A.topicCap(id)), rungs = L.slice(0, cap + 1), i = g ? L.indexOf(g.g) : -1;
    const row = (tagname, attrs, title, sub) => `<${tagname} class="tgo" ${attrs}><b>${title}</b><small>${sub}</small></${tagname}>`, qual = A.state.questions.some((q) => q.topicId === id), stretch = V.stretchLink(id), half = A.parts.partly(id);
    return `<div class="bg" data-g="${grade(t)}"></div><div class="tone" data-g="${grade(t)}"><section class="tbig"><p class="crumb">${esc(at.subject.name)}<span>${esc(t.group)}</span></p><i class="mega">${grade(t) || '–'}</i><h1>${esc(t.n)}</h1><p class="facts">${esc(facts)}</p>
      <ol class="rungs" aria-label="Grades">${rungs.map((x, k) => `<li data-g="${x}" class="${k < i ? 'done' : k === i ? 'now' : ''}"${k === i ? ' aria-current="true"' : ''}><u><s style="width:${k < i ? 100 : k === i ? Math.max(6, Math.round(g.prog * 100)) : 0}%"></s></u>${x}</li>`).join('')}</ol></section>
      <aside class="tdo">${V.parts(id)}${has ? `<h2>Practise</h2>${half ? '<p class="soft">Only on the parts you’ve done. An S paper is the whole topic.</p>' : ''}<p class="soft">How hard</p>${V.gseg()}<p class="soft">How long</p><div class="mks">${V.marksFor(sid).map((m) => `<button data-act="v4drill" data-t="${esc(id)}" data-m="${m}"${V.mkHas(sid, id, m, half) ? '' : ' disabled'}>${V.mkLabel(m)}<small>${m === 'mcq' ? V.MCQ_SET + ' questions' : 'marks'}</small></button>`).join('')}</div>` : '<h2>Practise</h2><p class="soft">No paper questions on this yet.</p>'}
        <div class="tgos">${qual ? row('button', `data-act="qtStart" data-t="${esc(id)}" data-z="standard"`, 'Qualify', 'A fast lap') : ''}${cards ? row('a', `href="#/cards/topic?id=${e}"`, 'Cards', V.plural(cards, 'card')) : ''}${row('a', `href="#/space?t=${e}${pages ? '' : '&new=1'}"`, 'Space', pages ? V.plural(pages, 'page') : 'Start a page')}${stretch ? stretch.replace('<a ', '<a class="tgo" ').replace('>Stretch<', '><b>Stretch</b><small>Harder than A*</small><') : ''}${row('a', `href="#/history?t=${e}"`, 'History', done ? `Done ${done === 1 ? 'once' : done + ' times'}` : 'Nothing yet')}${vids.length ? row(vids.length > 1 ? 'button' : 'a', vids.length > 1 ? `data-act="v4vids" aria-expanded="${!!showVids}" aria-controls="tvids"` : `href="${vidLink(vids[0])}" target="_blank" rel="noopener noreferrer"`, vids.length > 1 ? 'Videos' : 'Video', vids.length > 1 ? `${vids.length} by ${esc(vids[0].teacher)}` : [esc(vids[0].teacher), mins(vids[0])].filter(Boolean).join(', ')) : ''}</div>
        ${vids.length > 1 ? vidList(vids, showVids) : ''}
        ${b ? `<a class="tafter" data-g="${grade(b)}" href="#/wheel?t=${encodeURIComponent(b.id)}"><i class="gl">${grade(b) || '–'}</i><span><small>Next gap</small><b>${esc(b.n)}</b></span></a>` : ''}</aside></div>`;
  };

  A.acts.v4subj = (el) => { sid = el.dataset.s; if (location.hash !== '#/wheel') location.hash = '#/wheel'; else A.render(); };
  A.acts.v4part = (el) => { bit = el.dataset.p; keep.set('part', bit); A.render(); };
  A.acts.v4size = (el) => { by = el.dataset.b; keep.set('size', by); V.$$('[data-act=v4size]').forEach((b) => b.setAttribute('aria-pressed', b === el)); const was = new Map(V.$$('.tq').map((x) => [x.dataset.t4, x.getBoundingClientRect()])); drawWall(); if (!V.calm) V.$$('.tq').forEach((x) => { const a = was.get(x.dataset.t4), b = x.getBoundingClientRect(); if (a) x.animate([{ transform: `translate(${a.left - b.left}px,${a.top - b.top}px)`, width: a.width + 'px', height: a.height + 'px' }, { transform: 'none', width: b.width + 'px', height: b.height + 'px' }], { duration: 520, easing: 'cubic-bezier(.3,.8,.2,1)' }); }); };
  let ro = null, open = '';
  A.routes.wheel = {
    render(q) { const at = q.t && A.topic(q.t); open = at ? q.t : ''; if (at) sid = at.subject.id; else if (q.s && A.subject(q.s)) sid = q.s; if (!A.subject(sid)) sid = A.state.subjects[0].id; if (at && sid === 'maths') bit = part({ id: q.t }); return at ? one(q.t, q.videos) : wall(); },
    mount() {
      if (ro) ro.disconnect(); const back = V.$('.mast .back'); if (open && back) { back.href = '#/wheel'; back.lastChild.textContent = 'Topics'; }
      const box = V.$('#quilt'); if (box) { drawWall(); let w = box.clientWidth, h = box.clientHeight; ro = new ResizeObserver(() => { if (box.clientWidth !== w || (innerWidth > 760 && box.clientHeight !== h)) { w = box.clientWidth; h = box.clientHeight; drawWall(); } }); ro.observe(box); if (document.fonts && !document.fonts.check('480 14px Bricolage')) document.fonts.load('480 14px Bricolage').then(() => { if (box.isConnected) drawWall(); }).catch(() => {}); }
    }
  };
  // a tile grows into its topic, and shrinks back
  const go = V.go; let at = '';
  V.go = (render) => {
    const r = A.parseRoute(), to = r.key === 'wheel' && r.q.t ? r.q.t : '', from = document.body.dataset.v === 'topics' ? at : null; at = to;
    if (r.key !== 'wheel' || from === null || !!from === !!to || V.calm || !document.startViewTransition) return go(render);
    const tile = (id) => V.$$('#quilt [data-t4]').find((x) => x.dataset.t4 === id), room = () => V.$('main.page .bg'), name = (el) => { if (el) el.style.viewTransitionName = 'stage'; }; name(to ? tile(to) : room());
    const t = document.startViewTransition(() => { render(); name(to ? room() : tile(from)); }); t.ready.catch(() => {}); t.finished.catch(() => {}).then(() => V.$$('main .bg, #quilt a').forEach((el) => { el.style.viewTransitionName = ''; }));
  };
})();
