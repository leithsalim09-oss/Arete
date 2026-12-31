// The answer kinds of the cards you play: each draws itself and marks itself. No app state in here.
// How a card is written: docs/play-cards.md. Checked by tools/play/check.js.
(() => {
'use strict';
const $ = (s, el = document) => el.querySelector(s);
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const SUITS = {
  cs: '<path d="M0-160a72 72 0 0 0-58 114.500A72 72 0 1 0-9 60c-1 40-13 70-45 98H54C22 130 10 100 9 60A72 72 0 1 0 58-45.500 72 72 0 0 0 0-160Z"/>',
  maths: '<path d="M0-172C-30-112-132-70-132 14c0 46 34 78 74 78 22 0 40-10 50-26 0 38-14 66-46 92h108C22 132 8 104 8 66c10 16 28 26 50 26 40 0 74-32 74-78C132-70 30-112 0-172Z"/>',
  econ: '<path d="M0-172C30-112 78-50 128 0 78 50 30 112 0 172-30 112-78 50-128 0-78-50-30-112 0-172Z"/>'
};
const suit = s => `<svg viewBox="-180 -180 360 360" aria-hidden="true">${SUITS[s]}</svg>`;
const SUBJ = {maths:'Maths', cs:'Comp Sci', econ:'Economics'};
const LEVELS = ['J','Q','K'];
const LNAME = {J:'Recognise it', Q:'Recall it', K:'Use it'};
const TARGET = {pick:8, multi:18, order:20, type:35, gaps:22, num:30, tiles:14, spot:14, shift:16};

// maths: render $...$ with KaTeX
function tex(s) {
  if (!s || !window.katex) return s || '';
  return String(s).replace(/\$([^$]+)\$/g, (m, t) => {
    try { return katex.renderToString(t, {throwOnError:false}); } catch (e) { return t; }
  });
}
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

/* ---------- fair text matching ---------- */
function lev(a, b) {
  if (a === b) return 0;
  const m = a.length, n = b.length; if (!m || !n) return m || n;
  let p = Array.from({length:n + 1}, (_, j) => j);
  for (let i = 1; i <= m; i++) {
    const c = [i];
    for (let j = 1; j <= n; j++) c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    p = c;
  }
  return p[n];
}
const tol = n => n >= 9 ? 2 : n >= 5 ? 1 : 0;   // spelling slack grows with word length
const stem = w => w.length > 5 ? w.replace(/(ing|ed|es|s)$/, '') : w.replace(/s$/, '');
function wordHit(w, alt) {
  if (alt.endsWith('*')) {
    const p = alt.slice(0, -1);
    if (w.startsWith(p)) return true;
    if (p.length < 5) return false;
    return [-1, 0, 1].some(k => lev(w.slice(0, p.length + k), p) <= tol(p.length));
  }
  if (w === alt) return true;
  if (/^(and|the|are|for|but|not)$/.test(w)) return false; // never a misspelling: “and” used to count as “adding”
  const a = stem(w), b = stem(alt);
  return a === b || lev(a, b) <= tol(Math.max(alt.length, 4));
}
function tokens(text) {
  const out = [];
  text.split(/(\s+|[\/=])/).forEach(raw => {
    const n = raw.toLowerCase().replace(/[’`]/g, "'").replace(/[^a-z0-9'+>]/g, '');
    out.push({raw, n});
  });
  return out;
}
// find a phrase (one or more words, in order, close together); returns the token indexes it used
function findPhrase(toks, phrase, taken) {
  const ws = phrase.toLowerCase().split(' ');
  const idx = toks.map((t, i) => t.n && !(taken && taken.has(i)) ? i : -1).filter(i => i >= 0);
  for (let s = 0; s < idx.length; s++) {
    if (!wordHit(toks[idx[s]].n, ws[0])) continue;
    const used = [idx[s]]; let k = s;
    for (let w = 1; w < ws.length; w++) {
      let found = -1;
      for (let j = k + 1; j < Math.min(idx.length, k + 4); j++) if (wordHit(toks[idx[j]].n, ws[w])) { found = j; break; }
      if (found < 0) { used.length = 0; break; }
      used.push(idx[found]); k = found;
    }
    if (used.length) return used;
  }
  return null;
}
function markPoint(text, pt) {
  if (pt.re) return {hit: (pt.line ? text.split(/\n|;/) : [text]).some(t => pt.re.some(r => new RegExp(r, 'i').test(t.replace(/\s+/g, ' ').trim()))), used: []};
  const toks = tokens(text);
  // `not` holds the phrases that turn a right answer into a wrong one, such as 'do not reject'
  if (pt.not && pt.not.some(x => findPhrase(toks, x))) return {hit: false, used: []};
  for (const way of pt.ways) {
    const used = [];
    const ok = way.every(group => {
      // each word of the answer can only count once, so 'rises ... rises' needs two rises
      for (const alt of group) { const u = findPhrase(toks, alt, new Set(used)); if (u) { used.push(...u); return true; } }
      return false;
    });
    if (ok) return {hit: true, used};
  }
  return {hit: false, used: []};
}
const cleanGap = s => s.toLowerCase().replace(/[−–—]/g, '-').replace(/[’`]/g, "'").replace(/\s+/g, ' ').replace(/[.]+$/, '').trim();
function gapHit(v, alts, code) {
  v = cleanGap(v); if (!v) return false;
  return alts.some(a => code ? v === a.toLowerCase() : (v === a || lev(v, a) <= tol(a.length)));
}
const parseNum = s => { let t = String(s ?? '').replace(/[−–—]/g, '-').replace(/[£$%°,\s]/g, ''); const f = t.match(/^(-?[\d.]+)\/(-?[\d.]+)$/); if (f && +f[2]) t = String(f[1] / f[2]); return t === '' || isNaN(+t) ? null : +t; };

/* ---------- the answer kinds: each draws itself and marks itself ---------- */
const KINDS = {};

const optHTML = (p, i) => p.plots ? plotHTML(p.plots[i], true) : p.code ? esc(p.options[i]) : tex(p.options[i]);
KINDS.pick = {
  draw(p, el, st) {
    const list = p.plots || p.options; st.order = st.order || (p.fixed ? list.map((_, i) => i) : shuffle(list.map((_, i) => i)));
    el.innerHTML = `<div class="opts${p.plots ? ' plots' : ''}">${st.order.map((oi, k) => `<button class="opt${p.code ? ' code' : ''}" data-i="${oi}" aria-pressed="false"><kbd>${k + 1}</kbd><span>${optHTML(p, oi)}</span></button>`).join('')}</div>`;
    el.querySelectorAll('.opt').forEach(b => b.onclick = () => { el.querySelectorAll('.opt').forEach(x => x.setAttribute('aria-pressed', x === b)); st.val = +b.dataset.i; st.changed(); });
  },
  ready: st => st.val != null,
  mark(p, st) {
    const ok = st.val === p.answer;
    return {got: ok ? 1 : 0, total: 1, html:
      `<ul class="marks"><li class="${ok ? 'y' : 'n'}"><span class="t">${ok ? '✓' : '✗'}</span><span>${ok ? '' : p.plots ? `You picked ${optHTML(p, st.val)}It is ` : `You picked <s>${optHTML(p, st.val)}</s><br>`}<b>${p.code ? `<span class="code">${optHTML(p, p.answer)}</span>` : optHTML(p, p.answer)}</b></span><span></span></li></ul>${p.why ? `<p class="why">${tex(p.why)}</p>` : ''}`};
  }
};

KINDS.multi = {
  draw(p, el, st) {
    st.order = st.order || (p.fixed ? p.options.map((_, i) => i) : shuffle(p.options.map((_, i) => i))); st.set = st.set || new Set();
    el.innerHTML = `<div class="opts multi">${st.order.map((oi, k) => `<button class="opt" data-i="${oi}" aria-pressed="${st.set.has(oi)}"><kbd>${k + 1}</kbd><span>${tex(p.options[oi])}</span></button>`).join('')}</div>`;
    el.querySelectorAll('.opt').forEach(b => b.onclick = () => { const i = +b.dataset.i; st.set.has(i) ? st.set.delete(i) : st.set.add(i); b.setAttribute('aria-pressed', st.set.has(i)); st.changed(); });
  },
  ready: st => st.set && st.set.size > 0,
  mark(p, st) {
    const right = p.answers.filter(i => st.set.has(i)).length, wrong = [...st.set].filter(i => !p.answers.includes(i));
    const got = Math.max(0, Math.min(p.need, right - wrong.length));
    return {got, total: p.need, html: `<ul class="marks">${p.answers.map(i => `<li class="${st.set.has(i) ? 'y' : 'n'}"><span class="t">${st.set.has(i) ? '✓' : '✗'}</span><span>${tex(p.options[i])}</span><span></span></li>`).join('')}${wrong.map(i => `<li class="n"><span class="t">−1</span><span><s>${tex(p.options[i])}</s> ${p.why ? 'fails' : 'is not one of them'}</span><span></span></li>`).join('')}</ul>${p.why ? `<p class="why">${tex(p.why)}</p>` : ''}`};
  }
};

KINDS.type = {
  target: p => p.plan ? (p.need || p.points.length) * 14 : 35,
  draw(p, el, st) {
    el.innerHTML = `<textarea class="${p.code ? 'code' : ''}${p.plan ? ' plan' : ''}" placeholder="${p.code ? (p.kind === 'type' ? 'One on each line' : 'Write your SQL here') : p.plan ? 'One point on each line' : 'Write or type your answer'}" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Your answer"></textarea>`;
    const ta = $('textarea', el); ta.value = st.val || '';
    ta.oninput = () => { st.val = ta.value; st.changed(); };
    st.focus = () => ta.focus();
  },
  ready: st => (st.val || '').trim().length > 1,
  mark(p, st) {
    const text = st.val || '';
    st.appeals = st.appeals || new Set(); const off = st.off || new Set(); // off: marks you took off yourself
    const res = p.points.map((pt, i) => off.has(i) ? {hit: false, used: []} : markPoint(text, pt));
    const used = new Set(res.flatMap(r => r.used));
    const toks = tokens(text);
    const yours = p.code ? esc(text) : toks.map((t, i) => used.has(i) ? `<mark>${esc(t.raw)}</mark>` : esc(t.raw)).join('');
    const hits = res.filter((r, i) => r.hit || st.appeals.has(i)).length, total = p.need || p.points.length, got = Math.min(total, hits);
    return {got, total, appealed: st.appeals.size > 0, pts: p.points.map((pt, i) => ({id: i, text: pt.text})).filter((_, i) => res[i].hit || st.appeals.has(i)), html:
      `<p class="lab">Your answer</p><div class="yours${p.code ? ' code' : ''}">${yours}</div>
       <p class="lab">${p.need ? `Any ${p.need} of these` : 'Mark points'}</p><ul class="marks">${p.points.map((pt, i) => {
         const ok = res[i].hit, ap = st.appeals.has(i);
         const spare = p.need && !ok && !ap && got === total; return `<li class="${ok || ap ? 'y' : spare ? '' : 'n'}"><span class="t">${ok || ap ? '✓' : spare ? '·' : '✗'}</span><span>${tex(esc(pt.text))}</span>${ok || spare ? '<span></span>' : ap ? '<span class="said">you said it</span>' : off.has(i) ? '<span class="said">you took this off</span>' : `<button class="appeal" data-ap="${i}">I said this</button>`}</li>`;
       }).join('')}</ul>
       ${p.model ? `<p class="lab">Full marks answer</p><div class="model${p.code ? ' code' : ''}">${p.code ? esc(p.model) : tex(p.model)}</div>` : ''}`};
  }
};

KINDS.gaps = {
  draw(p, el, st) {
    st.vals = st.vals || p.gaps.map(() => '');
    const html = p.prompt.replace(/\[\[(\d+)\]\]/g, (m, i) => `<input class="gap" data-g="${i}" style="--w:${Math.max(4.5, Math.max(...p.gaps[i].map(a => a.length)) * (p.code ? .75 : .62) + 1.5)}em" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Gap ${+i + 1}">`);
    el.innerHTML = `<div class="gapsq">${tex(html)}</div>`;
    const ins = [...el.querySelectorAll('input.gap')];
    ins.forEach((inp, k) => {
      inp.value = st.vals[inp.dataset.g];
      inp.oninput = () => { st.vals[inp.dataset.g] = inp.value; st.changed(); };
      inp.onkeydown = e => { if (e.key === 'Enter' && k < ins.length - 1 && !e.metaKey && !e.ctrlKey) { e.preventDefault(); e.stopPropagation(); ins[k + 1].focus(); } };
    });
    st.focus = () => ins[0] && ins[0].focus();
  },
  ready: st => st.vals && st.vals.some(v => v.trim()),
  mark(p, st) {
    const hits = p.gaps.map((alts, i) => gapHit(st.vals[i], alts, p.code || p.exact));
    let k = 0;
    const shown = p.prompt.replace(/\[\[(\d+)\]\]/g, (m, i) => {
      const ok = hits[i], v = st.vals[i].trim();
      return ok ? `<b style="color:var(--ok)">${esc(v)}</b>` : `<b style="color:var(--bad)">${v ? `<s>${esc(v)}</s> ` : ''}${esc((p.show && p.show[i]) || p.gaps[i][0])}</b>`;
    });
    return {got: hits.filter(Boolean).length, total: p.gaps.length, html: `<div class="gapsq" style="line-height:1.8">${tex(shown)}</div>`};
  }
};

KINDS.num = {
  draw(p, el, st) {
    el.innerHTML = `<div class="numrow"><span>${tex(p.label)}</span><input class="num" inputmode="text" autocomplete="off" aria-label="${esc(p.label.replace(/\$/g, ''))}">${p.unit ? `<span class="u">${p.unit}</span>` : ''}</div>`;
    const inp = $('input', el); inp.value = st.val || '';
    inp.oninput = () => { st.val = inp.value; st.changed(); };
    st.focus = () => inp.focus();
  },
  ready: st => parseNum(st.val) != null,
  mark(p, st) {
    const v = parseNum(st.val), ok = v != null && Math.abs(v - p.answer) <= p.tol + 1e-9;
    const near = !ok && v != null && (p.near || []).find(n => Math.abs(n.v - v) <= Math.max(p.tol, 1e-9));
    return {got: ok ? 1 : 0, total: 1, html:
      `<ul class="marks"><li class="${ok ? 'y' : 'n'}"><span class="t">${ok ? '✓' : '✗'}</span><span>${tex(p.label)} ${ok ? '' : `<s>${esc(st.val || '')}</s> `}<b>${p.answerText || p.answer}</b>${p.unit ? ' ' + p.unit.replace(/ \(.*\)/, '') : ''}</span><span></span></li></ul>
       ${near ? `<p class="note">${tex(near.note)}</p>` : ''}${p.model ? `<p class="lab">Working</p><div class="model">${tex(p.model)}</div>` : ''}`};
  }
};

KINDS.order = {
  draw(p, el, st) {
    st.order = st.order || shuffle(p.steps.map((_, i) => i)); st.seq = st.seq || [];
    const paint = () => {
      el.innerHTML = `<div class="ord">${st.order.map(i => { const k = st.seq.indexOf(i); return `<button class="step${k >= 0 ? ' on' : ''}" data-i="${i}"><b>${k >= 0 ? k + 1 : ''}</b><span>${tex(p.steps[i])}</span></button>`; }).join('')}</div><p class="hint" style="margin-top:10px">Tap them in order. Tap again to take one back.</p>`;
      el.querySelectorAll('.step').forEach(b => b.onclick = () => { const i = +b.dataset.i, k = st.seq.indexOf(i); k >= 0 ? st.seq.splice(k) : st.seq.push(i); paint(); st.changed(); });
    };
    paint();
  },
  ready: (st, p) => st.seq && st.seq.length === p.steps.length,
  mark(p, st) {
    // one mark per link in the chain that is in the right order, so one slip early on costs one mark, not all of them
    let got = 0; for (let k = 0; k < st.seq.length - 1; k++) if (st.seq[k + 1] === st.seq[k] + 1) got++;
    return {got, total: p.steps.length - 1, html: `<ul class="marks">${p.steps.map((s, i) => { const k = st.seq.indexOf(i); const ok = k === i; return `<li class="${ok ? 'y' : 'n'}"><span class="t">${i + 1}</span><span>${tex(s)}</span><span class="said">${ok ? '' : `you put it ${k + 1}${['th','st','nd','rd'][k + 1] || 'th'}`}</span></li>`; }).join('')}</ul>`};
  }
};

KINDS.tiles = {
  draw(p, el, st) {
    st.fill = st.fill || p.slots.map(() => null); st.order = st.order || shuffle(p.tiles.map((_, i) => i));
    const paint = () => {
      el.innerHTML = `${p.lead ? `<div class="lead">${tex(p.lead)}</div>` : ''}<div class="slots">${p.slots.map((lab, s) => `<div class="slotrow">${lab ? `<span style="min-width:${p.slots.some(l => l.length > 12) ? 110 : 70}px">${tex(lab)}</span>` : ''}<button class="slot${st.fill[s] != null ? ' full' : ''}" data-s="${s}" aria-label="Slot ${s + 1}">${st.fill[s] != null ? tex(p.tiles[st.fill[s]]) : ''}</button></div>`).join('')}</div>
        <div class="tray">${st.order.map(i => [p.tiles[i], i]).map(([t, i]) => `<button class="tile${st.fill.includes(i) ? ' used' : ''}" data-t="${i}">${tex(t)}</button>`).join('')}</div>`;
      el.querySelectorAll('.tile').forEach(b => b.onclick = () => { const s = st.fill.indexOf(null); if (s >= 0) { st.fill[s] = +b.dataset.t; paint(); st.changed(); } });
      el.querySelectorAll('.slot').forEach(b => b.onclick = () => { st.fill[+b.dataset.s] = null; paint(); st.changed(); });
    };
    paint();
  },
  ready: st => st.fill && st.fill.every(v => v != null),
  mark(p, st) {
    const hits = p.slots.map((_, s) => p.tiles[st.fill[s]] === p.tiles[p.answer[s]]);
    return {got: hits.filter(Boolean).length, total: p.slots.length, html: `<ul class="marks">${p.slots.map((lab, s) => `<li class="${hits[s] ? 'y' : 'n'}"><span class="t">${hits[s] ? '✓' : '✗'}</span><span>${lab ? tex(lab) + ' ' : ''}${hits[s] ? '' : `<s>${tex(p.tiles[st.fill[s]])}</s> `}<b>${tex(p.tiles[p.answer[s]])}</b></span><span></span></li>`).join('')}</ul>`};
  }
};

// program lines keep the code font and their indents; anything else can hold maths
const isCode = p => p.code || p.lines.some(l => /^\s+\S|::=|^SELECT /.test(l));
KINDS.spot = {
  draw(p, el, st) {
    el.innerHTML = `<div>${p.lines.map((l, i) => `<button class="line${isCode(p) ? ' code' : ''}" data-i="${i}" aria-pressed="${st.val === i}">${isCode(p) ? esc(l) : tex(l)}</button>`).join('')}</div>`;
    el.querySelectorAll('.line').forEach(b => b.onclick = () => { el.querySelectorAll('.line').forEach(x => x.setAttribute('aria-pressed', x === b)); st.val = +b.dataset.i; st.changed(); });
  },
  ready: st => st.val != null,
  mark(p, st) {
    const ok = st.val === p.wrong;
    return {got: ok ? 1 : 0, total: 1, html: `<ul class="marks"><li class="${ok ? 'y' : 'n'}"><span class="t">${ok ? '✓' : '✗'}</span><span>${ok ? '' : `You picked ${isCode(p) ? `<span class="code">${esc(p.lines[st.val].trim())}</span>` : `“${tex(p.lines[st.val])}”`}, which is right.<br>`}The wrong line: <b${isCode(p) ? ' class="code"' : ''}>${isCode(p) ? esc(p.lines[p.wrong].trim()) : `“${tex(p.lines[p.wrong])}”`}</b></span><span></span></li></ul><p class="why">${tex(p.fix)}</p>`};
  }
};

// a simple supply and demand diagram: drag the curve, then say what happens to price and quantity
const D0 = 55;
function dia(p, dS, dD, opt = {}) {
  const X0 = 46, Y0 = 214, W = 300;
  const dy = (x, d) => 40 + (x - 70 - d) * .8, sy = (x, d) => 200 - (x - 70 - d) * .8;
  const eq = (a, b) => { const x = 170 + .5 * (a + b); return [x, dy(x, a)]; };
  const curve = (f, d, cls, lab) => `<line class="c ${cls}" x1="${70 + d}" y1="${f(70 + d, d)}" x2="${270 + d}" y2="${f(270 + d, d)}"/><text class="lbl${cls.includes('live') ? ' lw' : ''}" x="${274 + d}" y="${f(270 + d, d) + (f === dy ? 4 : 10)}">${lab}</text>`;
  const moved = p.curve === 'S' ? dS : dD, nm = p.curve;
  let g = `<g class="dg"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6d1a1c"/></marker></defs>
    <path class="ax" d="M${X0} 18V${Y0}H${X0 + W}"/><text x="${X0 - 6}" y="12" text-anchor="start">${p.yLabel}</text><text x="${X0 + W}" y="${Y0 + 36}" text-anchor="end">${p.xLabel}</text>`;
  const [ex, ey] = eq(0, 0);
  if (moved) {
    // the old curve stays as a faint ghost, the new one is labelled 2
    g += nm === 'S' ? curve(sy, 0, 'ghost', 'S1') + curve(dy, 0, '', 'D') : curve(dy, 0, 'ghost', 'D1') + curve(sy, 0, '', 'S');
    g += nm === 'S' ? curve(sy, dS, 'live', 'S2') : curve(dy, dD, 'live', 'D2');
    if (opt.lines) {
      const [nx, ny] = eq(dD, dS);
      g += `<path class="dash" d="M${X0} ${ey}H${ex}V${Y0}M${X0} ${ny}H${nx}V${Y0}"/><text x="${X0 - 8}" y="${ey + 5}" text-anchor="end">P1</text><text x="${X0 - 8}" y="${ny + 5}" text-anchor="end" class="lw">P2</text><text x="${ex}" y="${Y0 + 16}" text-anchor="middle">Q1</text><text x="${nx}" y="${Y0 + 16}" text-anchor="middle" class="lw">Q2</text>`;
      g += `<path class="arr" d="M${(nm === 'S' ? 150 : 110) + (moved > 0 ? 6 : -6)} ${nm === 'S' ? 118 : 80}h${moved > 0 ? 36 : -36}"/>`;
    }
  } else {
    g += curve(sy, 0, '', 'S') + curve(dy, 0, '', 'D');
  }
  g += '</g>';
  if (opt.grab) g += `<line class="grab" data-grab x1="${70 + moved}" y1="${(nm === 'S' ? sy : dy)(70 + moved, moved)}" x2="${270 + moved}" y2="${(nm === 'S' ? sy : dy)(270 + moved, moved)}"/>`;
  return `<svg class="dia${opt.mini ? ' mini' : ''}" viewBox="0 0 360 256" role="img" aria-label="Supply and demand diagram">${g}</svg>`;
}
KINDS.shift = {
  draw(p, el, st) {
    st.d = st.d || 0; st.pr = st.pr || 0; st.qt = st.qt || 0;
    const paint = () => {
      el.innerHTML = `${dia(p, p.curve === 'S' ? st.d : 0, p.curve === 'D' ? st.d : 0, {grab: true})}
        <div class="nudge"><button data-n="-1">◀ ${p.curve} left</button><button data-n="0">Reset</button><button data-n="1">${p.curve} right ▶</button></div>
        <div class="ud"><div>Price <span class="seg">${[1, -1].map(v => `<button data-p="${v}" aria-pressed="${st.pr === v}">${v > 0 ? 'rises' : 'falls'}</button>`).join('')}</span></div>
        <div>Quantity <span class="seg">${[1, -1].map(v => `<button data-q="${v}" aria-pressed="${st.qt === v}">${v > 0 ? 'rises' : 'falls'}</button>`).join('')}</span></div></div>
        <p class="hint" style="text-align:center;margin-top:10px">Drag the ${p.curve === 'S' ? 'supply' : 'demand'} curve, or use the buttons.</p>`;
      el.querySelectorAll('[data-n]').forEach(b => b.onclick = () => { st.d = +b.dataset.n * D0; paint(); st.changed(); });
      el.querySelectorAll('[data-p]').forEach(b => b.onclick = () => { st.pr = +b.dataset.p; paint(); st.changed(); });
      el.querySelectorAll('[data-q]').forEach(b => b.onclick = () => { st.qt = +b.dataset.q; paint(); st.changed(); });
      const svg = $('svg', el), grab = $('[data-grab]', el);
      grab.onpointerdown = e => {
        e.preventDefault(); grab.setPointerCapture(e.pointerId);
        const r = svg.getBoundingClientRect(), k = 360 / r.width, x0 = e.clientX, d0 = st.d;
        grab.onpointermove = ev => {
          const d = Math.max(-D0 * 1.2, Math.min(D0 * 1.2, d0 + (ev.clientX - x0) * k));
          const tmp = document.createElement('div'); tmp.innerHTML = dia(p, p.curve === 'S' ? d : 0, p.curve === 'D' ? d : 0, {grab: true});
          $('.dg', svg).innerHTML = $('.dg', tmp).innerHTML;
          const ng = $('[data-grab]', tmp); ['x1', 'y1', 'x2', 'y2'].forEach(a => grab.setAttribute(a, ng.getAttribute(a)));
          st.dragD = d;
        };
        grab.onpointerup = () => { grab.onpointermove = null; const d = st.dragD || 0; st.d = Math.abs(d) < 14 ? 0 : Math.sign(d) * D0; st.dragD = 0; paint(); st.changed(); };
      };
    };
    paint();
  },
  ready: st => st.d !== 0 && st.pr !== 0 && st.qt !== 0,
  mark(p, st) {
    const a = Math.sign(st.d) === p.dir, b = st.pr === p.price, c = st.qt === p.qty;
    const dir = v => v > 0 ? 'right' : 'left', ud = v => v > 0 ? 'rises' : 'falls';
    return {got: a + b + c, total: 3, html:
      `${dia(p, p.curve === 'S' ? p.dir * D0 : 0, p.curve === 'D' ? p.dir * D0 : 0, {lines: true, mini: true})}
       <ul class="marks">
        <li class="${a ? 'y' : 'n'}"><span class="t">${a ? '✓' : '✗'}</span><span>${p.curve === 'S' ? 'Supply' : 'Demand'} shifts ${dir(p.dir)}, ${p.curve}1 to ${p.curve}2</span><span></span></li>
        <li class="${b ? 'y' : 'n'}"><span class="t">${b ? '✓' : '✗'}</span><span>Price ${ud(p.price)}, P1 to P2</span><span></span></li>
        <li class="${c ? 'y' : 'n'}"><span class="t">${c ? '✓' : '✗'}</span><span>Quantity ${ud(p.qty)}, Q1 to Q2</span><span></span></li>
       </ul>`};
  }
};

/* ---------- draw: a diagram you work on step by step. Units are 0 to 100 on both axes. ---------- */
// one diagram fills the card; two sit side by side, so each is narrower
const BIG = {x0: 50, kx: 3.2, y0: 252, ky: 2.24, w: 430, h: 298}, HALF = {x0: 38, kx: 1.72, y0: 252, ky: 2.24, w: 250, h: 298};
let G = BIG;
const VX = x => G.x0 + x * G.kx, VY = y => G.y0 - y * G.ky;   // units to picture
const UX = x => (x - G.x0) / G.kx, UY = y => (G.y0 - y) / G.ky;
const yAt = (c, x) => c.a[1] + (c.b[1] - c.a[1]) * (x - c.a[0]) / (c.b[0] - c.a[0]);
const xAt = (c, y) => c.a[0] + (c.b[0] - c.a[0]) * (y - c.a[1]) / (c.b[1] - c.a[1]);
const mix = (a, b, t) => a + (b - a) * t;
// where a bent curve crosses a value of x (k = 0) or y (k = 1); a straight one runs on past its ends
function crosses(c, k, v) {
  const out = [], p = c.pts;
  for (let i = 1; i < p.length; i++) { const a = p[i - 1], b = p[i]; if ((a[k] - v) * (b[k] - v) <= 0 && a[k] !== b[k]) out.push([0, 1].map(j => mix(a[j], b[j], (v - a[k]) / (b[k] - a[k])))); }
  return out;
}
// a bent curve can cross more than once: `near` says which one, otherwise it is the one furthest right
const choose = (list, near) => list.length ? list.reduce((m, q) => near ? (Math.hypot(q[0] - near[0], q[1] - near[1]) < Math.hypot(m[0] - near[0], m[1] - near[1]) ? q : m) : q[0] > m[0] ? q : m) : [NaN, NaN];
const onX = (c, x, near) => c.pts ? [x, choose(crosses(c, 0, x), near)[1]] : [x, yAt(c, x)];
const onY = (c, y, near) => c.pts ? [choose(crosses(c, 1, y), near)[0], y] : [xAt(c, y), y];
function meet(c, d, near) {
  if (c.pts || d.pts) {
    const p = c.pts || [c.a, c.b], q = d.pts || [d.a, d.b], out = [];
    for (let i = 1; i < p.length; i++) for (let j = 1; j < q.length; j++) {
      const a = p[i - 1], b = p[i], e = q[j - 1], f = q[j], r = [b[0] - a[0], b[1] - a[1]], u = [f[0] - e[0], f[1] - e[1]], z = r[0] * u[1] - r[1] * u[0];
      if (Math.abs(z) < 1e-9) continue;
      const t = ((e[0] - a[0]) * u[1] - (e[1] - a[1]) * u[0]) / z, w = ((e[0] - a[0]) * r[1] - (e[1] - a[1]) * r[0]) / z;
      if (t > -1e-9 && t < 1 + 1e-9 && w > -1e-9 && w < 1 + 1e-9) out.push([a[0] + t * r[0], a[1] + t * r[1]]);
    }
    return choose(out, near);
  }
  const vert = k => k.a[0] === k.b[0];
  if (vert(c)) return [c.a[0], yAt(d, c.a[0])];
  if (vert(d)) return [d.a[0], yAt(c, d.a[0])];
  const m = k => (k.b[1] - k.a[1]) / (k.b[0] - k.a[0]);
  const x = (yAt(d, 0) - yAt(c, 0)) / (m(c) - m(d)); return [x, yAt(c, x)];
}
// a smooth line through a few points, without wobbling past them
function smooth(v) {
  const n = v.length, out = [v[0]]; if (n < 3) return v.slice();
  const up = v.every((p, i) => !i || p[0] > v[i - 1][0]), N = 14;
  if (up) {
    const d = [], m = []; for (let i = 0; i < n - 1; i++) d.push((v[i + 1][1] - v[i][1]) / (v[i + 1][0] - v[i][0]));
    const end = (h0, h1, d0, d1) => { let t = ((2 * h0 + h1) * d0 - h0 * d1) / (h0 + h1); if (t * d0 <= 0) t = 0; else if (d0 * d1 <= 0 && Math.abs(t) > 3 * Math.abs(d0)) t = 3 * d0; return t; };
    const h = d.map((_, i) => v[i + 1][0] - v[i][0]);
    for (let i = 1; i < n - 1; i++) { const w1 = 2 * h[i] + h[i - 1], w2 = h[i] + 2 * h[i - 1]; m[i] = d[i - 1] * d[i] <= 0 ? 0 : (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]); }
    m[0] = end(h[0], h[1], d[0], d[1]); m[n - 1] = end(h[n - 2], h[n - 3], d[n - 2], d[n - 3]);
    for (let i = 0; i < n - 1; i++) for (let k = 1; k <= N; k++) { const t = k / N, a = t * t * t, b = t * t; out.push([v[i][0] + h[i] * t, (2 * a - 3 * b + 1) * v[i][1] + (a - 2 * b + t) * h[i] * m[i] + (3 * b - 2 * a) * v[i + 1][1] + (a - b) * h[i] * m[i + 1]]); }
    return out;
  }
  for (let i = 0; i < n - 1; i++) {
    const p = [v[i - 1] || v[i], v[i], v[i + 1], v[i + 2] || v[i + 1]];
    for (let k = 1; k <= N; k++) { const t = k / N; out.push([0, 1].map(j => .5 * (2 * p[1][j] + (p[2][j] - p[0][j]) * t + (2 * p[0][j] - 5 * p[1][j] + 4 * p[2][j] - p[3][j]) * t * t + (3 * p[1][j] - p[0][j] - 3 * p[2][j] + p[3][j]) * t * t * t))); }
  }
  return out;
}
// MC, ATC and AVC from one cost function, so MC always cuts both at their lowest points
const COSTS = {F: 730, a: 44, b: .9, c: .01125};
const COST = {MC: (q, k) => k.a - 2 * k.b * q + 3 * k.c * q * q, AVC: (q, k) => k.a - k.b * q + k.c * q * q, ATC: (q, k) => k.F / q + k.a - k.b * q + k.c * q * q, AFC: (q, k) => k.F / q};
function shape(sc, c, p) {   // turn a curve's description into a line {a, b} or points {pts}
  if (c.line) return {a: c.line[0], b: c.line[1]};
  if (c.via) return {pts: smooth(c.via)};
  if (c.pts) return {pts: c.pts};
  if (c.flat != null) { const y = typeof c.flat === 'number' ? c.flat : place(sc, c.flat)[1]; return {a: [c.from || 0, y], b: [c.to || 94, y]}; }
  if (c.upright != null) { const x = typeof c.upright === 'number' ? c.upright : place(sc, c.upright)[0]; return {a: [x, c.from || 0], b: [x, c.to || 92]}; }
  if (c.mr) { const d = sc.cur[c.mr], m = (d.b[1] - d.a[1]) / (d.b[0] - d.a[0]), y0 = d.a[1] - m * d.a[0], x1 = Math.min(98, (y0 - (c.down ?? 6)) / (-2 * m)); return {a: [d.a[0] / 2, y0 + m * d.a[0]], b: [x1, y0 + 2 * m * x1]}; }
  if (c.tr) { const d = sc.cur[c.tr], m = (d.b[1] - d.a[1]) / (d.b[0] - d.a[0]), y0 = d.a[1] - m * d.a[0], top = y0 * y0 / (-4 * m), out = []; for (let i = 0; i <= 80; i++) { const x = Math.min(97, -y0 / m) * i / 80; out.push([x, (y0 + m * x) * x / top * (c.height || 80)]); } return {pts: out}; }
  if (c.cost) {
    const k = {...COSTS, ...p.costs, ...c.costs};
    // just touching demand: the fixed cost that leaves ATC level with AR at one output and above it everywhere else
    if (c.tangent || k.tangent) { const d = sc.cur[c.tangent || k.tangent]; k.F = 0; for (let q = 4; q < 98; q += .1) k.F = Math.max(k.F, q * (yAt(d, q) - COST.AVC(q, k))); }
    const out = []; for (let q = c.from || 4; q <= (c.to || 94); q += .5) { const y = COST[c.cost](q, k); if (y >= 0 && y <= (c.top || 94)) out.push([q, y]); else if (out.length && y > 94) break; }
    return {pts: out};
  }
}
// a place is written as data: {meet:['S2','D']}, {on:'ACL', under:<place>}, {on:'S', level:<place>}, {low:'ATC'}, {high:'TR'}, {yaxis:<place>}, {xaxis:<place>}, {x:<place>, y:<place>}, or [x, y]
function place(sc, s) {
  if (typeof s === 'string') return place(sc, sc.places[s]);
  if (Array.isArray(s)) return s;
  if (s.meet) return meet(sc.cur[s.meet[0]], sc.cur[s.meet[1]], s.near);
  if (s.low || s.high) return sc.cur[s.low || s.high].pts.reduce((m, q) => (s.low ? q[1] < m[1] : q[1] > m[1]) ? q : m);
  if (s.under != null) return onX(sc.cur[s.on], typeof s.under === 'number' ? s.under : place(sc, s.under)[0], s.near);
  if (s.level != null) return onY(sc.cur[s.on], typeof s.level === 'number' ? s.level : place(sc, s.level)[1], s.near);
  if (s.yaxis) return [0, place(sc, s.yaxis)[1]];
  if (s.xaxis) return [place(sc, s.xaxis)[0], 0];
  return [typeof s.x === 'number' ? s.x : place(sc, s.x)[0], typeof s.y === 'number' ? s.y : place(sc, s.y)[1]];
}
// corners of an area; {along:'MC', from:<place>, to:<place>} follows a bent edge
function outline(sc, corners) {
  return corners.flatMap(k => {
    if (!k.along) return [place(sc, k)];
    const a = place(sc, k.from), b = place(sc, k.to), c = sc.cur[k.along], lo = Math.min(a[0], b[0]), hi = Math.max(a[0], b[0]);
    const m = (c.pts || []).filter(q => q[0] > lo && q[0] < hi).sort((x, y) => (x[0] - y[0]) * (a[0] < b[0] ? 1 : -1)); return [a, ...m, b];
  });
}
const gapEnds = (sc, s) => s.between.map(on => place(sc, s.under != null ? {on, under: s.under} : {on, level: s.at}));
const SHIFT = 20;
function scene(p, upto) {   // the correct diagram after the first `upto` steps
  const sc = {cur: {}, order: [], places: p.places || {}, dots: [], gaps: [], areas: []};
  const add = c => { sc.cur[c.id] = {...c, ...shape(sc, c, p), lab: c.label ?? c.id, panel: c.panel || 0}; sc.order.push(c.id); };
  const show = (m, live) => sc.dots.push({at: place(sc, m.at), px: m.price, qx: m.quantity, lab: m.label, live, panel: m.panel || 0});
  p.curves.forEach(add);
  (p.show || []).forEach(m => show(m));
  p.steps.slice(0, upto).forEach(s => {
    const panel = s.panel || 0;
    if (s.do === 'shift') move(sc, s.curve, s.dir * reach(sc, s), s);
    if (s.do === 'point') show(s, true);
    if (s.do === 'level') add({id: s.as, label: s.asLabel, flat: s.y, panel, live: true, to: s.to});
    if (s.do === 'gap') { const [from, to] = gapEnds(sc, s); sc.gaps.push({from, to, lab: s.label, up: s.under != null, panel}); }
    if (s.do === 'area') sc.areas.push({pts: outline(sc, s.corners), lab: s.label, panel});
    (s.add || []).forEach(add); (s.fade || []).forEach(id => { sc.cur[id].ghost = true; }); (s.show || []).forEach(m => show(m, true));
  });
  // a curve you are about to be asked to find keeps its name to itself
  p.steps.slice(upto).forEach(s => { if (s.do === 'curve' && sc.cur[s.curve]) sc.cur[s.curve].lab = ''; });
  return sc;
}
// how far a shift goes: `by`, or as far as it takes to pass through a place
function reach(sc, s) {
  if (!s.through) return s.by || SHIFT;
  const t = place(sc, s.through), c = sc.cur[s.curve]; return Math.abs(s.axis === 'y' ? t[1] - onX(c, t[0])[1] : t[0] - onY(c, t[1])[0]);
}
const nextId = id => /\d$/.test(id) ? id.replace(/\d+$/, n => +n + 1) : id + '2';
function move(sc, id, d, s) {
  const c = sc.cur[id], nid = s.as || nextId(id), up = s.axis === 'y', go = q => up ? [q[0], q[1] + d] : [q[0] + d, q[1]];
  const n = {...c, id: nid, lab: s.asLabel ?? nid, moved: true, back: d < 0 && !up};
  if (c.pts) n.pts = c.pts.map(go).filter(q => q[0] >= 1 && q[0] <= 99 && q[1] >= 0 && q[1] <= 101);
  else {
    n.a = go(c.a); n.b = go(c.b);
    // keep the new curve inside the axes
    const l0 = {a: n.a, b: n.b};
    if (n.a[0] !== n.b[0]) ['a', 'b'].forEach(k => { const x = Math.max(c.flat != null ? 0 : 2, Math.min(98, n[k][0])); if (x !== n[k][0]) n[k] = [x, yAt(l0, x)]; });
    if (n.a[1] !== n.b[1]) { const l = {a: n.a, b: n.b}; ['a', 'b'].forEach(k => { const y = Math.max(0, Math.min(101, n[k][1])); if (y !== n[k][1]) n[k] = [xAt(l, y), y]; }); }
  }
  delete n.labelAt;
  sc.cur[nid] = n; sc.order.push(nid);
  if (!s.keep) c.ghost = true;
  if (!s.keep && c.lab && !/\d$/.test(c.lab)) c.lab += '1';
}
const polyOf = c => c.pts || [c.a, c.b];
const poly = q => q.map((z, i) => `${i ? 'L' : 'M'}${VX(z[0]).toFixed(1)} ${VY(z[1]).toFixed(1)}`).join('');
function paintScene(p, sc, o = {}, k = 0) {
  let g = ''; const here = x => (x.panel || 0) === k, ax = p.panels ? p.panels[k] : p, base = G.y0;
  sc.areas.filter(here).forEach((a, i) => {
    const q = a.pts.map(z => `${VX(z[0]).toFixed(1)},${VY(z[1]).toFixed(1)}`).join(' '); let cx = a.pts.reduce((s, z) => s + z[0], 0) / a.pts.length; const cy = a.pts.reduce((s, z) => s + z[1], 0) / a.pts.length;
    if (a.pts.length === 4 && a.pts.some(z => z[0] < 1) && a.pts.every(z => z[0] < 1 || Math.abs(z[0] - Math.max(...a.pts.map(z => z[0]))) > 1 )) cx *= 1.2;
    g += `<polygon class="ar n${i % 4}" points="${q}"/>`; if (a.lab && a.lab.length < 3) g += `<text class="lbl lw" x="${VX(cx)}" y="${VY(cy) + 5}" text-anchor="middle">${a.lab}</text>`;
  });
  g += `<path class="ax" d="M${G.x0} 22V${base}H${G.w - 46 + (G === HALF ? 20 : 0)}"/><text x="${G.x0 - 6}" y="14"${ax.y.length > 20 && G === HALF ? ' class="sm"' : ''}>${esc(ax.y)}</text><text x="${G.w - 46 + (G === HALF ? 20 : 0)}" y="290" text-anchor="end">${esc(ax.x)}</text>`;
  const seenY = [], seenX = [], names = [];
  sc.dots.filter(here).forEach(d => {
    const [x, y] = d.at, X = VX(x), Y = VY(y), c = d.live ? ' lw' : '';
    if (d.px) g += `<path class="dash" d="M${G.x0} ${Y}H${X}"/>`;
    if (d.qx) g += `<path class="dash" d="M${X} ${Y}V${base}"/>`;
    if (d.px && !seenY.some(k => Math.abs(k - Y) < 3)) { let yy = Y; while (seenY.some(k => Math.abs(k - yy) < 15)) yy += yy > seenY[0] ? 4 : -4; seenY.push(yy); g += `<text class="${c}" x="${G.x0 - 6}" y="${yy + 5}" text-anchor="end">${d.px}</text>`; }
    if (d.qx && !seenX.some(k => Math.abs(k - X) < 3)) { let xx = X; while (seenX.some(k => Math.abs(k - xx) < 24)) xx += xx > seenX[0] ? 4 : -4; seenX.push(xx); g += `<text class="${c}" x="${xx}" y="270" text-anchor="middle">${d.qx}</text>`; }
  });
  sc.order.map(id => sc.cur[id]).filter(here).forEach(c => {
    const q = polyOf(c); if (!q.length) return; const a = q[0], b = q[q.length - 1], v = a[0] === b[0] && !c.pts, e = b[0] >= a[0] ? b : a, near = q[b[0] >= a[0] ? Math.max(0, q.length - 4) : Math.min(q.length - 1, 3)], up = c.pts ? e[1] >= near[1] : b[1] >= a[1], hot = c.moved || c.live || o.hot === c.id;
    g += `<path class="c${c.ghost ? ' ghost' : ''}${hot ? ' live' : ''}${c.dash ? ' dsh' : ''}" d="${poly(q)}"/>`;
    if (!c.lab) return;
    const W = c.lab.length * 8.4;
    // two curves that end together would print their names on top of each other, so the second moves away
    let lx = v ? VX(a[0]) + 6 : c.back && up ? VX(e[0]) - 6 - W : Math.min(VX(e[0]) + 5, G.w - 3 - W), ly = v ? VY(Math.max(a[1], b[1])) + 10 : c.back && up ? VY(e[1]) + 1 : VY(e[1]) + (VX(e[0]) + 5 > G.w - 3 - W ? -7 : up ? -3 : 5);
    if (!c.labelAt) { const hits = y => names.some(n => lx < n[0] + n[2] && n[0] < lx + W && Math.abs(y - n[1]) < 15); for (const d of [0, 15, -15, 30, -30, 45]) if (!hits(ly + d)) { ly += d; break; } names.push([lx, ly, W]); }
    g += c.labelAt ? `<text class="lbl${hot ? ' lw' : ''}" x="${VX(c.labelAt[0])}" y="${VY(c.labelAt[1])}">${c.lab}</text>`
      : `<text class="lbl${hot ? ' lw' : ''}" x="${lx}" y="${ly}">${c.lab}</text>`;
  });
  sc.gaps.filter(here).forEach(k => {
    if (k.up) { const x = VX(k.from[0]), a = Math.min(VY(k.from[1]), VY(k.to[1])), b = Math.max(VY(k.from[1]), VY(k.to[1])); g += `<path class="gp" d="M${x - 5} ${a}h10M${x} ${a}V${b}M${x - 5} ${b}h10"/><text class="lbl lw" x="${x + 9}" y="${(a + b) / 2 + 5}">${k.lab || ''}</text>`; return; }
    const a = VX(Math.min(k.from[0], k.to[0])), b = VX(Math.max(k.from[0], k.to[0])), y = VY(k.from[1]); g += `<path class="gp" d="M${a} ${y - 5}v10M${a} ${y}H${b}M${b} ${y - 5}v10"/><text class="lbl lw" x="${(a + b) / 2}" y="${y + 19}" text-anchor="middle">${k.lab || ''}</text>`;
  });
  sc.dots.filter(here).forEach(d => { g += `<circle class="dt${d.live ? ' l' : ''}" cx="${VX(d.at[0])}" cy="${VY(d.at[1])}" r="4.2"/>`; if (d.lab) g += `<text class="lbl${d.live ? ' lw' : ''}" x="${VX(d.at[0]) + 8}" y="${VY(d.at[1]) - 8}">${d.lab}</text>`; });
  if (o.mark && (o.panel || 0) === k) { if (o.across) g += `<path class="gp" d="M${G.x0} ${VY(o.mark[1])}H${VX(94)}"/>`; else g += `<circle class="tapm" cx="${VX(o.mark[0])}" cy="${VY(o.mark[1])}" r="9"/><circle class="tapd" cx="${VX(o.mark[0])}" cy="${VY(o.mark[1])}" r="2.6"/>`; }
  if (o.grab) o.grab.filter(id => here(sc.cur[id])).forEach(id => { g += `<path class="grab" data-grab="${id}" d="${poly(polyOf(sc.cur[id]))}"/>`; });
  return g;
}
const svgOf = (p, sc, o = {}) => {
  const one = (ax, k) => { G = p.panels ? HALF : BIG; const t = `<svg class="dia big${o.mini ? ' mini' : ''}" data-panel="${k}" viewBox="0 0 ${G.w} ${G.h}" role="img" aria-label="${esc((ax.title ? ax.title + ', ' : '') + ax.y)} against ${esc(ax.x)}">${paintScene(p, sc, o, k)}</svg>`; return p.panels ? `<div>${ax.title ? `<b>${esc(ax.title)}</b>` : ''}${t}</div>` : t; };
  return p.panels ? `<div class="pans${o.mini ? ' mini' : ''}">${p.panels.map(one).join('')}</div>` : one(p, 0);
};
const curveD = (q, c) => { const p = polyOf(c); let m = 99; for (let i = 1; i < p.length; i++) m = Math.min(m, segD(q, p[i - 1], p[i])); return m; };
const segD = (q, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / (dx * dx + dy * dy || 1))); return Math.hypot(q[0] - a[0] - t * dx, q[1] - a[1] - t * dy); };
function inside(q, pts) { let r = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const a = pts[i], b = pts[j]; if ((a[1] > q[1]) !== (b[1] > q[1]) && q[0] < (b[0] - a[0]) * (q[1] - a[1]) / (b[1] - a[1]) + a[0]) r = !r; } return r; }
const nearest = (sc, q, ids) => ids.reduce((m, id) => { const d = curveD(q, sc.cur[id]); return d < m[1] ? [id, d] : m; }, [null, 9])[0];
function judge(p, k, a) {   // is the answer to step k right?
  const s = p.steps[k], sc = scene(p, k);
  if (s.do === 'shift') return a.curve === s.curve && a.dir === s.dir;
  if (s.do === 'choose') return a.i === s.answer;
  if (s.do === 'curve') return a.curve === s.curve;
  if ((a.panel || 0) !== (s.panel || 0)) return false;
  if (s.do === 'level') { const y = place(sc, s.of)[1]; return s.side === 'below' ? a.at[1] < y - 2 && a.at[1] > 0 : a.at[1] > y + 2; }
  if (s.do === 'point') { const t = place(sc, s.at); return Math.hypot(a.at[0] - t[0], (a.at[1] - t[1]) * .75) < (s.within || (p.panels ? 8 : 6)); }
  if (s.do === 'gap') { const [u, v] = gapEnds(sc, s); return segD(a.at, u, v) < (p.panels ? 7 : 5); }
  if (s.do === 'area') { const q = outline(sc, s.corners); return inside(a.at, q) || q.some((z, i) => segD(a.at, z, q[(i + 1) % q.length]) < 1.5); }
}
// which curves can be picked up in a shift step
const movable = (p, sc, s) => sc.order.filter(id => { const c = sc.cur[id]; return id === s.curve || (!c.ghost && c.moves !== false && (c.line || c.via || c.moves) && c.panel === (s.panel || 0)); });
KINDS.draw = {
  target: p => p.steps.length * 9,
  draw(p, el, st) {
    st.k = st.k || 0; st.res = st.res || []; st.a = null;
    st.orders = st.orders || p.steps.map(s => s.options ? shuffle(s.options.map((_, i) => i)) : null);
    const paint = () => {
      const fin = st.k >= p.steps.length, s = p.steps[st.k], sc = scene(p, st.k), mov = !fin && s.do === 'shift' ? movable(p, sc, s) : [], up = !fin && s.axis === 'y';
      const names = Object.fromEntries(mov.map(id => [id, sc.cur[id].lab || id]));
      if (st.a && s.do === 'shift' && st.a.curve) move(sc, st.a.curve, st.a.dir * (st.a.curve === s.curve ? reach(sc, s) : SHIFT), {as: 'new', asLabel: s.free ? '' : 'new', keep: s.keep, axis: s.axis});
      const last = st.res[st.k - 1], ls = p.steps[st.k - 1];
      el.innerHTML = `${last != null ? `<p class="fb ${last ? 'y' : 'n'}"><b>${last ? '✓' : '✗'}</b><span>${tex(ls.say)}</span></p>` : ''}
        ${fin ? '' : `<p class="stepq"><em>${st.k + 1}/${p.steps.length}</em> ${tex(s.ask)}</p>`}
        ${svgOf(p, sc, {mark: st.a && !st.a.curve && st.a.at, panel: st.a && st.a.panel, across: !fin && s.do === 'level', hot: st.a && !fin && s.do === 'curve' && st.a.curve, grab: mov.length ? mov : null})}
        ${fin ? '' : s.do === 'shift' ? `<div class="nudge">${mov.map(id => `<span><button data-c="${id}" data-d="-1" aria-label="${id} ${up ? 'down' : 'left'}" aria-pressed="${!!st.a && st.a.curve === id && st.a.dir < 0}">${up ? '▼' : '◀'}</button><b>${esc(names[id])}</b><button data-c="${id}" data-d="1" aria-label="${id} ${up ? 'up' : 'right'}" aria-pressed="${!!st.a && st.a.curve === id && st.a.dir > 0}">${up ? '▲' : '▶'}</button></span>`).join('')}</div>`
          : s.do === 'choose' ? `<div class="opts tight">${st.orders[st.k].map((i, n) => `<button class="opt" data-i="${i}" aria-pressed="${!!st.a && st.a.i === i}"><kbd>${n + 1}</kbd><span>${tex(s.options[i])}</span></button>`).join('')}</div>` : ''}
        ${fin ? '' : `<div class="lockrow"><span class="hint">${s.do === 'shift' ? 'Drag a curve or use the arrows' : s.do === 'choose' ? '' : s.do === 'curve' ? 'Tap a curve' : s.do === 'level' ? 'Tap where the line goes' : 'Tap the diagram'}</span><button class="lock" ${st.a ? '' : 'disabled'}>Lock it in</button></div>`}`;
      if (fin) return;
      el.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { st.a = {curve: b.dataset.c, dir: +b.dataset.d}; paint(); });
      el.querySelectorAll('.opt').forEach(b => b.onclick = () => { st.a = {i: +b.dataset.i}; paint(); });
      $('.lock', el).onclick = () => { if (!st.a) return; st.res[st.k] = judge(p, st.k, st.a); st.k++; st.a = null; paint(); st.changed(); };
      el.querySelectorAll('svg.dia').forEach(svg => {
        const panel = +svg.dataset.panel, at = e => { G = p.panels ? HALF : BIG; const r = svg.getBoundingClientRect(), k = G.w / r.width; return [UX((e.clientX - r.left) * k), UY((e.clientY - r.top) * k)]; };
        if (['point', 'gap', 'area', 'level'].includes(s.do)) { svg.classList.add('aim'); svg.onpointerdown = e => { e.preventDefault(); st.a = {at: at(e), panel}; paint(); }; }
        if (s.do === 'curve') { svg.classList.add('aim'); svg.onpointerdown = e => { e.preventDefault(); const q = at(e), id = nearest(sc, q, sc.order.filter(i => sc.cur[i].panel === panel)); if (id) { st.a = {at: q, curve: id, panel}; paint(); } }; }
        if (s.do === 'shift') svg.onpointerdown = e => {
          // grab whichever curve is nearest the finger
          const q = at(e), base = scene(p, st.k), id = nearest(base, q, mov.filter(i => base.cur[i].panel === panel)); if (!id) return;
          e.preventDefault(); svg.setPointerCapture(e.pointerId); let d = 0;
          svg.onpointermove = ev => {
            const z = at(ev), c = base.cur[id], w = polyOf(c), a = w[0], b = w[w.length - 1], sl = (b[1] - a[1]) / (b[0] - a[0] || 1e-9);
            d = up ? z[1] - q[1] : (z[0] - q[0]) - (Math.abs(sl) > 50 || c.pts ? 0 : (z[1] - q[1]) / (Math.abs(sl) < .05 ? 1e9 : sl));
            d = Math.max(-26, Math.min(26, d));
            const t = scene(p, st.k); move(t, id, d, {as: 'new', asLabel: '', keep: s.keep, axis: s.axis}); svg.innerHTML = paintScene(p, t, {}, panel);
          };
          svg.onpointerup = svg.onpointercancel = () => { svg.onpointermove = null; st.a = Math.abs(d) < 5 ? null : {curve: id, dir: Math.sign(d)}; paint(); };
        };
      });
    };
    paint();
  },
  ready: (st, p) => st.k >= p.steps.length,
  mark(p, st) {
    return {got: st.res.filter(Boolean).length, total: p.steps.length, html: `${svgOf(p, scene(p, p.steps.length), {mini: true})}
      <ul class="marks">${p.steps.map((s, i) => `<li class="${st.res[i] ? 'y' : 'n'}"><span class="t">${st.res[i] ? '✓' : '✗'}</span><span>${tex(s.say)}</span><span></span></li>`).join('')}</ul>`};
  }
};

/* ---------- sort: one thing at a time, tap where it goes ---------- */
KINDS.sort = {
  target: p => p.show * 5,
  draw(p, el, st) {
    st.pool = st.pool || shuffle(p.items.map((_, i) => i)).slice(0, p.show); st.put = st.put || [];
    const paint = () => {
      const k = st.put.length, fin = k >= st.pool.length;
      el.innerHTML = `<div class="sortq">${fin ? '<span class="hint">All sorted. Tap one to change it.</span>' : `<em>${k + 1}/${st.pool.length}</em><b>${tex(p.items[st.pool[k]].text)}</b>`}</div>
        <div class="bins" style="--n:${p.bins.length > 4 ? 2 : p.bins.length === 4 ? 2 : p.bins.length}">${p.bins.map((b, i) => `<button class="bin" data-b="${i}" ${fin ? 'disabled' : ''}><kbd>${i + 1}</kbd>${tex(b)}</button>`).join('')}</div>
        ${k ? `<ul class="putl">${st.put.map((b, i) => `<li><button data-u="${i}" title="Change this one"><span>${tex(p.items[st.pool[i]].text)}</span><b>${tex(p.bins[b])}</b></button></li>`).join('')}</ul>` : ''}`;
      el.querySelectorAll('.bin').forEach(b => b.onclick = () => { st.put.push(+b.dataset.b); paint(); st.changed(); });
      // taking one back moves it to the end so the others stay put
      el.querySelectorAll('[data-u]').forEach(b => b.onclick = () => { const i = +b.dataset.u; st.pool.push(...st.pool.splice(i, 1)); st.put.splice(i, 1); const rest = st.pool.splice(st.put.length); st.pool.push(rest[rest.length - 1], ...rest.slice(0, -1)); paint(); st.changed(); });
    };
    paint();
  },
  ready: st => st.put && st.put.length === st.pool.length,
  mark(p, st) {
    const h = st.pool.map((i, k) => p.items[i].bin === st.put[k]);
    return {got: h.filter(Boolean).length, total: h.length, html: `<ul class="marks">${st.pool.map((i, k) => { const t = p.items[i]; return `<li class="${h[k] ? 'y' : 'n'}"><span class="t">${h[k] ? '✓' : '✗'}</span><span>${tex(t.text)}: ${h[k] ? '' : `<s>${tex(p.bins[st.put[k]])}</s> `}<b>${tex(p.bins[t.bin])}</b>${t.why && !h[k] ? `<br><small>${tex(t.why)}</small>` : ''}</span><span></span></li>`; }).join('')}</ul>`};
  }
};

/* ---------- compare: fill both sides of the table, one mark a box ---------- */
KINDS.compare = {
  target: p => p.rows.length * 22,
  draw(p, el, st) {
    st.v = st.v || p.rows.map(() => ['', '']);
    el.innerHTML = `<div class="cmp"><span></span><b>${p.cols[0]}</b><b>${p.cols[1]}</b>${p.rows.map((r, i) => `<em>${r.label}</em>${[0, 1].map(j => `<textarea data-r="${i}" data-j="${j}" aria-label="${esc(r.label)}, ${esc(p.cols[j])}" autocomplete="off" spellcheck="false"></textarea>`).join('')}`).join('')}</div>`;
    const ts = [...el.querySelectorAll('textarea')];
    ts.forEach((t, k) => { t.value = st.v[t.dataset.r][t.dataset.j]; t.oninput = () => { st.v[t.dataset.r][t.dataset.j] = t.value; st.changed(); };
      t.onkeydown = e => { if (e.key === 'Enter' && k < ts.length - 1 && !e.metaKey && !e.ctrlKey) { e.preventDefault(); e.stopPropagation(); ts[k + 1].focus(); } }; });
    st.focus = () => ts[0].focus();
  },
  ready: st => st.v && st.v.flat().filter(x => x.trim()).length >= 2,
  mark(p, st) {
    st.appeals = st.appeals || new Set(); const off = st.off || new Set(), pts = []; let got = 0, n = 0;
    const cell = (i, j) => { const c = p.rows[i].cells[j], v = st.v[i][j].trim(), id = i * 2 + j, h = !off.has(id) && markPoint(v, c).hit, ok = h || st.appeals.has(id); n++; if (ok) { got++; pts.push({id, text: p.cols[j] + ': ' + c.text}); }
      return `<li class="${ok ? 'y' : 'n'}"><span class="t">${ok ? '✓' : '✗'}</span><span><small>${p.cols[j]} · ${p.rows[i].label}</small><br>${v ? (ok ? esc(v) : `<s>${esc(v)}</s>`) + '<br>' : ''}<b>${c.text}</b></span>${ok || !v ? '<span></span>' : off.has(id) ? '<span class="said">you took this off</span>' : `<button class="appeal" data-ap="${id}">I said this</button>`}</li>`; };
    const html = `<ul class="marks">${p.rows.map((r, i) => cell(i, 0) + cell(i, 1)).join('')}</ul>`;
    return {got, total: n, appealed: st.appeals.size > 0, pts, html};
  }
};

/* ---------- tables, SQL and assembly ---------- */
const show = (v, ty) => v == null ? '' : /^DATE/i.test(ty || '') ? String(v).split('-').reverse().join('/') : /,\s*[12]\)/.test(ty || '') && typeof v === 'number' ? v.toFixed(+ty.match(/,\s*(\d)/)[1]) : v;
const tableHTML = (name, cols, types, rows, note) => `<div class="tbl">${name ? `<b>${name}</b>` : ''}<div><table><tr>${cols.map(c => `<th>${esc(c)}</th>`).join('')}</tr>${rows.map(r => `<tr>${r.map((v, i) => `<td>${esc(show(v, types && types[i]))}</td>`).join('')}</tr>`).join('')}</table></div>${note || ''}</div>`;
const dbHTML = id => { const d = TABLES[id]; return `<p class="ctx">${d.intro}</p>` + d.tables.map(t => tableHTML(t.name, t.fields.map(f => f[0]), t.fields.map(f => f[1]), t.rows)).join(''); };
KINDS.sql = {
  target: () => 70,
  draw(p, el, st) { KINDS.type.draw({code: true}, el, st); },
  ready: st => (st.val || '').trim().length > 5,
  mark(p, st) {
    const r = ENG.checkSql(st.val, p.model, p.db ? TABLES[p.db].tables : []), flat = st.val.replace(/\s+/g, ' ').trim(), made = r.what === 'create' && !r.err;
    // CREATE TABLE is marked point by point. Anything else that gives the right result on every set of data has full marks
    const pts = p.points.map(x => made && x.chk ? ENG.checkCreate(x.chk, r.def, r.want) : /^fields/.test(x.chk) ? false : r.ok || new RegExp(x.re, 'i').test(flat)); let got = pts.filter(Boolean).length;
    if (!made && !r.ok && got === pts.length) { got--; pts[pts.length - 1] = false; }
    const out = o => o.rows.length ? tableHTML(o.name || '', o.cols, o.types, o.rows) : '<p class="why">No records.</p>', w = r.what === 'write';
    return {got, total: pts.length, html: `<p class="lab">Your command</p><div class="yours code">${esc(st.val)}</div>
      ${r.err ? `<p class="note"><b>It would not run.</b> ${esc(r.err)}</p>` : made ? '' : `<p class="lab">${w ? 'The table afterwards' : 'What it outputs'}</p>${out(r.out)}${r.ok ? '' : KEYSAME(r) ? '<p class="note">Same result on this data, but it breaks when the data changes.</p>' : `<p class="lab">${w ? 'What it should be' : 'What was asked for'}</p>${out(r.want)}`}`}
      <ul class="marks">${p.points.map((x, i) => `<li class="${pts[i] ? 'y' : 'n'}"><span class="t">${pts[i] ? '✓' : '✗'}</span><span${x.chk ? '' : ' class="code"'}>${esc(x.text)}</span><span></span></li>`).join('')}</ul>
      <p class="lab">Full marks answer</p><div class="model code">${esc(p.model)}</div>`};
  }
};
const KEYSAME = r => JSON.stringify(r.out.rows.slice().sort()) === JSON.stringify(r.want.rows.slice().sort());
const ISAS = {
  acc: [['INP', 'input a value into the accumulator'], ['OUT', 'output the value in the accumulator'], ['STA X', 'store the accumulator at location X'], ['LDA X', 'load the value at location X'], ['ADD X', 'add the value at location X'], ['SUB X', 'subtract the value at location X'], ['BRA L', 'branch to label L'], ['BRZ L', 'branch to L if the accumulator is zero'], ['BRP L', 'branch to L if it is zero or positive'], ['HLT', 'stop'], ['X DAT n', 'reserve a location X, holding n']],
  reg: [['IN R', 'input a value into register R'], ['OUT R', 'output the value in R'], ['LOD R,n', 'load the number n into R'], ['MOV R,S', 'copy R into S'], ['ADD R,S', 'add S to R, result in R'], ['SUB R,S', 'subtract S from R, result in R'], ['INC R', 'add 1 to R'], ['DEC R', 'take 1 from R'], ['JGZ R,L', 'jump to L if R is greater than zero'], ['JLZ R,L', 'jump to L if R is less than zero'], ['JMP L', 'always jump to L'], ['HLT', 'stop']],
  io: [['IN', 'input a value into the accumulator'], ['OUT n', 'output the number n'], ['ADD n', 'add the number n to the accumulator'], ['SUB n', 'subtract the number n from the accumulator'], ['JPOS L', 'jump to L if the accumulator is greater than zero'], ['JNEG L', 'jump to L if it is less than zero'], ['JMP L', 'always jump to L'], ['HLT', 'stop']]
};
// `only` cuts the set down to the instructions a question gives
const isaHTML = (keep, set, only) => `<details class="isa" ${keep ? 'open' : ''}><summary>Instruction set${set === 'reg' ? ', registers R, S and T' : ''}</summary><div>${ISAS[set in ISAS ? set : 'acc'].filter(r => !only || only.includes(r[0].match(/[A-Z]{2,}/)[0])).map(r => `<span><code>${r[0]}</code> ${r[1]}</span>`).join('')}</div></details>`;
KINDS.asm = {
  target: () => 150,
  draw(p, el, st) {
    el.innerHTML = `${isaHTML(true, p.set, p.only)}${p.algorithm ? `<div class="algo">${p.algorithm.map(l => esc(l)).join('\n')}</div>` : ''}<div data-t></div>`;
    KINDS.type.draw({code: true}, $('[data-t]', el), st); const t = $('textarea', el); t.placeholder = 'One instruction on each line, labels at the front'; t.style.minHeight = '210px';
  },
  ready: st => (st.val || '').trim().length > 8,
  mark(p, st) {
    const r = ENG.checkAsm(st.val, p.tests, p.set, p.forever, p), pts = p.points.map(x => r.ok || new RegExp(x.re, 'im').test(st.val)); let got = pts.filter(Boolean).length;
    if (!r.ok && got === pts.length) { got--; pts[pts.length - 1] = false; }
    const l = a => a.length ? a.join(', ') : 'nothing';
    return {got, total: pts.length, html: `<p class="lab">Your program</p><div class="yours code">${esc(st.val)}</div>
      ${r.err ? `<p class="note"><b>It would not run.</b> ${esc(r.err)}</p>` : `<p class="lab">Areté ran it</p><div class="tbl"><div><table><tr><th>Input</th><th>Should output</th><th>Yours</th></tr>${r.r.map(x => { const ok = x.ok; return `<tr><td>${l(x.t.in)}</td><td>${l(x.t.out)}</td><td class="${ok ? 'ok' : 'no'}">${ok ? '✓ ' : '✗ '}${l(x.r.out.slice(0, 6))}${x.r.out.length > 6 ? '…' : ''}${x.r.end !== 'stopped' && !x.ok ? `, ${x.r.end}` : ''}</td></tr>`; }).join('')}</table></div></div>`}
      <ul class="marks">${p.points.map((x, i) => `<li class="${pts[i] ? 'y' : 'n'}"><span class="t">${pts[i] ? '✓' : '✗'}</span><span>${esc(x.text)}</span><span></span></li>`).join('')}</ul>
      <p class="lab">One full marks answer</p><div class="model code">${esc(p.model)}</div>`};
  }
};

/* ---------- algo: an algorithm in pseudocode, run on test data. bool: a simplification, checked line by line ---------- */
KINDS.algo = {
  target: p => 40 + p.points.length * 22,
  draw(p, el, st) { KINDS.type.draw({code: true}, el, st); const t = $('textarea', el); t.placeholder = 'Write your algorithm here, one step on each line'; t.style.minHeight = '230px'; },
  ready: st => (st.val || '').trim().length > 8,
  mark(p, st) {
    st.appeals = st.appeals || new Set(); const r = ENG.checkCode(st.val, p.tests), other = r.ok && p.must && !new RegExp(p.must, 'i').test(st.val); if (other) r.ok = false; const pts = p.points.map((x, i) => r.ok || st.appeals.has(i) || new RegExp(x.re, 'im').test(st.val)); let got = pts.filter(Boolean).length;
    // it runs and does the wrong thing, so one mark at least has gone
    if (!r.ok && !r.err && got === pts.length && !st.appeals.size) { got--; pts[pts.length - 1] = false; }
    const l = v => Array.isArray(v) ? v.map(q => q && typeof q === 'object' ? (Array.isArray(q) ? '[' + l(q) + ']' : '(' + Object.values(q).join(', ') + ')') : q).join(', ') || 'empty' : String(v), had = t => Object.entries(t.vars || {}).map(([k, v]) => `${k} = ${typeof v === 'object' && !Array.isArray(v) ? '…' : l(v)}`).concat(t.in ? ['typed in: ' + l(t.in)] : []).join('<br>');
    const did = x => x.err ? esc(x.err) : [...Object.keys(x.t.then || {}).map(k => `${k} = ${esc(l(x.left[k] ?? 'nothing'))}`), ...(x.out.length || !x.t.then ? [x.out.length ? esc(x.out.slice(0, 6).join(', ')) : 'No output'] : [])].join('<br>');
    return {got, total: pts.length, appealed: st.appeals.size > 0, html: `<p class="lab">Your algorithm</p><div class="yours code">${esc(st.val)}</div>
      ${r.err ? `<p class="note"><b>Areté could not run it, so it looked for each step.</b> ${esc(r.err)}</p>` : `${other ? '<p class="note">It gives the right answers, but not in the way the question asks for.</p>' : ''}<p class="lab">Areté ran it</p><div class="tbl"><div><table><tr><th>Given</th><th>Should give</th><th>Yours</th></tr>${r.r.map(x => `<tr><td>${had(x.t)}</td><td>${esc(x.t.show || Object.entries(x.t.then || {}).map(([k, v]) => k + ' = ' + l(v)).concat((x.t.nums || []).join(', ') || []).join(', ') || (x.t.says ? 'a message' : ''))}</td><td class="${x.ok ? 'ok' : 'no'}">${x.ok ? '✓ ' : '✗ '}${did(x)}</td></tr>`).join('')}</table></div></div>`}
      <ul class="marks">${p.points.map((x, i) => `<li class="${pts[i] ? 'y' : 'n'}"><span class="t">${pts[i] ? '✓' : '✗'}</span><span>${esc(x.text)}</span>${st.appeals.has(i) ? '<span class="said">you said it</span>' : pts[i] ? '<span></span>' : `<button class="appeal" data-ap="${i}">I said this</button>`}</li>`).join('')}</ul>
      <p class="lab">One full marks answer</p><div class="model code">${esc(p.model)}</div>`};
  }
};
KINDS.bool = {
  target: p => 25 + p.marks * 18,
  draw(p, el, st) { KINDS.type.draw({code: true}, el, st); $('textarea', el).placeholder = 'One step on each line. For a bar type NOT, as in NOT(A + B) or NOT A'; },
  ready: st => (st.val || '').trim().length > 0,
  mark(p, st) {
    const r = ENG.checkBool(st.val, p.from, p.answer, p.marks);
    const note = r.done && !r.bad && r.steps < 2 && p.marks > 2 ? 'Right. In the exam, show each step as well: they are what earns marks if the answer is wrong.' : r.done ? '' : r.bad ? '' : r.steps ? 'Every line is right, but it can be made simpler.' : r.unread.length ? 'I could not read that. Use A.B for AND, A + B for OR and NOT A for a bar.' : 'It has not been simplified yet.';
    return {got: r.got, total: p.marks, html: `<p class="lab">Your working</p><ul class="marks">${r.lines.map(l => `<li class="${!l.e ? '' : l.ok ? 'y' : 'n'}"><span class="t">${!l.e ? '·' : l.ok ? '✓' : '✗'}</span><span class="code">${esc(l.s)}</span><span></span></li>`).join('')}</ul>
      ${r.bad ? '<p class="note">The line marked ✗ is not equal to the expression you were given.</p>' : ''}${note ? `<p class="note">${note}</p>` : ''}
      <p class="lab">One full marks answer</p><div class="model">${p.model.map(l => tex(l)).join('<br>')}</div>`};
  }
};

/* ---------- trace: a table with blanks. A cell that is a list is a blank with its accepted answers ---------- */
const tidyCell = v => String(v ?? '').toLowerCase().replace(/[−–—]/g, '-').replace(/[’`‘]/g, "'").replace(/\s*([,;:=+*\/()<>])\s*/g, '$1').replace(/\s+/g, ' ').trim();
const cellHit = (v, alts) => { const t = tidyCell(v); return t !== '' && alts.some(a => { const b = tidyCell(a); return t === b || (/^-?[\d.]+$/.test(t) && /^-?[\d.]+$/.test(b) && +t === +b && !/^0\d/.test(b)) || (/^[a-z][a-z ]{4,}$/.test(b) && lev(t, b) <= tol(b.length)); }); };
KINDS.trace = {
  target: p => p.rows.flat().filter(Array.isArray).length * 7 + 10,
  draw(p, el, st) {
    st.v = st.v || p.rows.map(r => r.map(() => ''));
    el.innerHTML = `<div class="tbl trc"><div><table><tr>${p.cols.map(c => `<th>${tex(c)}</th>`).join('')}</tr>${p.rows.map((r, i) => `<tr>${r.map((c, j) => Array.isArray(c) ? `<td><input data-r="${i}" data-c="${j}" style="--w:${Math.max(3.4, Math.max(...c.map(x => String(x).length)) * .72 + 1.8)}em" aria-label="${esc(stripTags(p.cols[j]))}, row ${i + 1}" autocomplete="off" autocapitalize="off" spellcheck="false"></td>` : `<td>${tex(String(c))}</td>`).join('')}</tr>`).join('')}</table></div></div>`;
    const ins = [...el.querySelectorAll('input')];
    ins.forEach((t, k) => { t.value = st.v[t.dataset.r][t.dataset.c]; t.oninput = () => { st.v[t.dataset.r][t.dataset.c] = t.value; st.changed(); };
      t.onkeydown = e => { if (e.key === 'Enter' && k < ins.length - 1 && !e.metaKey && !e.ctrlKey) { e.preventDefault(); e.stopPropagation(); ins[k + 1].focus(); } }; });
    st.focus = () => ins[0] && ins[0].focus();
  },
  ready: st => st.v && st.v.flat().some(x => x.trim()),
  mark(p, st) {
    const hit = p.rows.map((r, i) => r.map((c, j) => Array.isArray(c) ? cellHit(st.v[i][j], c) : null)), all = hit.flat().filter(x => x != null), rows = hit.map(r => r.filter(x => x != null)).filter(r => r.length);
    const got = p.per === 'row' ? rows.filter(r => r.every(Boolean)).length : all.filter(Boolean).length, total = p.per === 'row' ? rows.length : all.length;
    return {got, total, html: `<div class="tbl trc"><div><table><tr>${p.cols.map(c => `<th>${tex(c)}</th>`).join('')}</tr>${p.rows.map((r, i) => `<tr>${r.map((c, j) => !Array.isArray(c) ? `<td>${tex(String(c))}</td>` : hit[i][j] ? `<td class="ok">✓ ${tex(String(c[0]))}</td>` : `<td class="no">${st.v[i][j].trim() ? `<s>${esc(st.v[i][j])}</s> ` : ''}<b>${tex(String(c[0]))}</b></td>`).join('')}</tr>`).join('')}</table></div></div>${p.why ? `<p class="why">${tex(p.why)}</p>` : ''}`};
  }
};

/* ---------- label: a diagram of boxes and links with the names missing ---------- */
const ENDS = {one: 'one', many: 'many'};
const boxOf = (p, r) => Array.isArray(r) ? {at: r, w: 0, h: 0} : p.boxes.find(b => b.id === r);
function edge(b, to) {   // where a line from the middle of a box to `to` leaves the box
  const w = (b.w || 0) / 2, h = (b.h || 0) / 2, dx = to[0] - b.at[0], dy = to[1] - b.at[1]; if (!w || (!dx && !dy)) return b.at;
  if (b.round) { const l = Math.hypot(dx, dy); return [b.at[0] + dx / l * w, b.at[1] + dy / l * w]; }
  const t = Math.min(dx ? w / Math.abs(dx) : 1e9, dy ? h / Math.abs(dy) : 1e9); return [b.at[0] + dx * t, b.at[1] + dy * t];
}
function linkPath(p, l) {
  const a = boxOf(p, l.from), b = boxOf(p, l.to), via = l.via || []; let s, e;
  if (!via.length) {   // boxes that overlap in one direction are joined by a straight line, not a slanted one
    let ca = a.at, cb = b.at; const lap = k => { const z = k ? 'h' : 'w', lo = Math.max(a.at[k] - (a[z] || 0) / 2, b.at[k] - (b[z] || 0) / 2), hi = Math.min(a.at[k] + (a[z] || 0) / 2, b.at[k] + (b[z] || 0) / 2); return hi - lo > 2 && !a.round && !b.round ? (lo + hi) / 2 : null; };
    const ly = lap(1), lx = lap(0), off = l.off || 0;
    if (ly != null && lx == null) { const r = a.at[0] < b.at[0] ? 1 : -1; return [[a.at[0] + r * (a.w || 0) / 2, ly + off], [b.at[0] - r * (b.w || 0) / 2, ly + off]]; }
    if (lx != null && ly == null) { const r = a.at[1] < b.at[1] ? 1 : -1; return [[lx + off, a.at[1] + r * (a.h || 0) / 2], [lx + off, b.at[1] - r * (b.h || 0) / 2]]; }
    s = edge(a, cb); e = edge(b, ca); return [s, e];
  }
  return [edge(a, via[0]), ...via, edge(b, via[via.length - 1])];
}
const midOf = q => { let L = 0; const d = []; for (let i = 1; i < q.length; i++) { d.push(Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1])); L += d[i - 1]; } let r = L / 2; for (let i = 0; i < d.length; i++) { if (r <= d[i]) { const t = r / (d[i] || 1); return [0, 1].map(k => mix(q[i][k], q[i + 1][k], t)); } r -= d[i]; } return q[0]; };
const slotsOf = p => [...p.boxes, ...(p.links || [])].filter(x => x.slot != null);
const endsOf = p => (p.links || []).filter(l => l.endsSlot);
function labelHTML(p, o) {   // o.fill[i] text in slot i, o.ends[i] [from, to], o.res marks
  const W = p.w || 100, H = p.h || 60, S = 4.6, f = p.font || 14, slots = slotsOf(p), es = endsOf(p); let g = '';
  const txt = (t, x, y, w, cls = '') => { const ls = []; String(t).split('\n').forEach(par => { let ln = ''; par.split(' ').forEach(wd => { if (ln && (ln + ' ' + wd).length * f * .56 > w * S - 6) { ls.push(ln); ln = wd; } else ln = ln ? ln + ' ' + wd : wd; }); ls.push(ln); }); return `<text class="${cls}" style="font-size:${f}px" text-anchor="middle">${ls.map((l, i) => `<tspan x="${x * S}" y="${y * S + f * .35 + (i - (ls.length - 1) / 2) * f * 1.15}">${esc(l)}</tspan>`).join('')}</text>`; };
  (p.boxes || []).filter(b => b.frame).forEach(b => { g += `<rect class="fm" x="${(b.at[0] - b.w / 2) * S}" y="${(b.at[1] - b.h / 2) * S}" width="${b.w * S}" height="${b.h * S}" rx="10"/><text style="font-size:${f - 1}px" x="${(b.at[0] - b.w / 2) * S + 10}" y="${(b.at[1] - b.h / 2) * S + f + 5}">${esc(b.text || '')}</text>`; });
  (p.links || []).forEach(l => {
    const q = linkPath(p, l), n = q.length, k = es.indexOf(l), sh = k >= 0 && o.ends ? o.ends[k] : l.ends || [];
    g += `<path class="lk${l.dash ? ' dsh' : ''}" d="${q.map((z, i) => `${i ? 'L' : 'M'}${z[0] * S} ${z[1] * S}`).join('')}"${l.arrow ? ' marker-end="url(#lh)"' : ''}${l.arrow === 'both' ? ' marker-start="url(#ls)"' : ''}/>`;
    [[q[0], q[1], sh[0]], [q[n - 1], q[n - 2], sh[1]]].forEach(([at, nx, v], w) => {
      if (!sh.length && k < 0) return; const L = Math.hypot(nx[0] - at[0], nx[1] - at[1]) || 1, u = [(nx[0] - at[0]) / L, (nx[1] - at[1]) / L], P = (d, s) => [(at[0] + u[0] * d - u[1] * s) * S, (at[1] + u[1] * d + u[0] * s) * S];
      if (v === 'many') g += `<path class="lk" d="M${P(0, 2.2)}L${P(4, 0)}L${P(0, -2.2)}"/>`; else if (v === 'one') g += `<path class="lk" d="M${P(2.4, 2)}L${P(2.4, -2)}"/>`;
      if (k >= 0) { const c = P(Math.min(4.5, L * .24), 0), ok = o.res && l.ends[w] === v; g += `<circle class="hit${o.res ? (ok ? ' y' : ' n') : ''}" data-e="${k}" data-w="${w}" cx="${c[0]}" cy="${c[1]}" r="${o.res ? 0 : Math.min(22, L * S * .26)}" ${o.res ? '' : 'tabindex="0" role="button"'} aria-label="End ${w + 1} of link ${k + 1}: ${v || 'not set'}"/>`; if (!v && !o.res) g += `<text class="qm" x="${c[0] + Math.abs(u[1]) * 13}" y="${c[1] + 5 - Math.abs(u[0]) * 12}" text-anchor="middle">?</text>`; }
    });
    if (l.text) { const m = midOf(q), w = l.text.length * (f - 1) * .56 + 8; g += `<rect class="bgk" x="${m[0] * S - w / 2}" y="${m[1] * S - f * .75}" width="${w}" height="${f * 1.4}"/>` + txt(l.text, m[0], m[1], 999, 'sm2'); }
  });
  const slot = (x, at, w, h, round) => { const i = slots.indexOf(x), v = o.fill[i], r = o.res && o.res[i]; return `<g class="sl${v != null ? ' full' : ''}${o.sel === i ? ' sel' : ''}${o.res ? (r ? ' y' : ' n') : ''}" data-s="${i}" ${o.res ? '' : 'tabindex="0" role="button"'} aria-label="${v != null ? esc(v) : 'Empty label ' + (i + 1)}">${round ? `<circle cx="${at[0] * S}" cy="${at[1] * S}" r="${w * S / 2}"/>` : `<rect x="${(at[0] - w / 2) * S}" y="${(at[1] - h / 2) * S}" width="${w * S}" height="${h * S}" rx="7"/>`}${v != null ? txt(v, at[0], at[1], w) : `<text class="qm" x="${at[0] * S}" y="${at[1] * S + 5}" text-anchor="middle">?</text>`}</g>`; };
  (p.boxes || []).filter(b => !b.frame).forEach(b => {
    if (b.slot != null) { g += slot(b, b.at, b.w, b.h, b.round); return; }
    g += (b.plain ? '' : b.round ? `<circle class="bx" cx="${b.at[0] * S}" cy="${b.at[1] * S}" r="${b.w * S / 2}"/>` : `<rect class="bx${b.hot ? ' hot' : ''}" x="${(b.at[0] - b.w / 2) * S}" y="${(b.at[1] - b.h / 2) * S}" width="${b.w * S}" height="${b.h * S}" rx="6"/>`) + txt(b.text ?? '', b.at[0], b.at[1], b.w);
  });
  (p.links || []).filter(l => l.slot != null).forEach(l => { g += slot(l, l.slotAt || midOf(linkPath(p, l)), l.sw || 22, l.sh || 7); });
  return `<svg class="lbd" viewBox="0 0 ${W * S} ${H * S}" role="group" aria-label="Diagram"><defs><marker id="lh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z"/></marker><marker id="ls" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10 0L0 5L10 10z"/></marker></defs>${g}</svg>`;
}
KINDS.label = {
  target: p => slotsOf(p).length * 5 + endsOf(p).length * 6 + 6,
  draw(p, el, st) {
    const S = slotsOf(p), es = endsOf(p); st.fill = st.fill || S.map(() => null); st.ends = st.ends || es.map(() => [null, null]);
    const all = [...S.map(x => String(x.slot)), ...(p.extra || []).map(String)];
    st.tiles = st.tiles || shuffle(p.reuse ? [...new Set(all)] : all).map(t => ({t}));
    st.pick = st.pick ?? null;
    const paint = () => {
      const left = p.reuse ? st.tiles.map(() => true) : (() => { const used = st.fill.filter(x => x != null); return st.tiles.map(x => { const k = used.indexOf(x.t); if (k >= 0) { used.splice(k, 1); return false; } return true; }); })();
      const sel = st.pick != null && st.fill[st.pick] == null ? st.pick : st.fill.indexOf(null);
      el.innerHTML = `${labelHTML(p, {fill: st.fill, ends: st.ends, sel})}${all.length ? `<div class="tray sml">${st.tiles.map((x, i) => `<button class="tile${left[i] ? '' : ' used'}" data-t="${i}">${esc(x.t)}</button>`).join('')}</div>` : ''}<p class="hint" style="margin-top:10px">${S.length ? 'Tap a gap, then a label. Tap a label on the diagram to take it off.' : ''}${es.length ? ' Tap each end of a link to set one or many.' : ''}</p>`;
      el.querySelectorAll('.tile').forEach(b => b.onclick = () => { if (sel < 0) return; st.fill[sel] = st.tiles[+b.dataset.t].t; st.pick = null; paint(); st.changed(); });
      const tap = (n, f) => { n.onclick = f; n.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); e.stopPropagation(); f(); } }; };
      el.querySelectorAll('[data-s]').forEach(b => tap(b, () => { const i = +b.dataset.s; st.fill[i] = null; st.pick = i; paint(); st.changed(); }));
      el.querySelectorAll('[data-e]').forEach(b => tap(b, () => { const e = st.ends[+b.dataset.e], w = +b.dataset.w; e[w] = e[w] === 'one' ? 'many' : 'one'; paint(); st.changed(); }));
    };
    paint();
  },
  ready: st => st.fill && st.fill.every(v => v != null) && st.ends.every(e => e[0] && e[1]),
  mark(p, st) {
    const S = slotsOf(p), es = endsOf(p), res = S.map((x, i) => !x.g && String(x.slot) === st.fill[i]);
    // slots in the same group can hold their labels in any order
    [...new Set(S.map(x => x.g).filter(Boolean))].forEach(g => { const ix = S.map((x, i) => x.g === g ? i : -1).filter(i => i >= 0), want = ix.map(i => String(S[i].slot)); ix.forEach(i => { const k = want.indexOf(st.fill[i]); if (k >= 0) { want.splice(k, 1); res[i] = true; } }); });
    const er = es.map((l, i) => l.ends[0] === st.ends[i][0] && l.ends[1] === st.ends[i][1]), got = [...res, ...er].filter(Boolean).length, bad = got < res.length + er.length;
    const right = S.map((x, i) => String(x.slot));
    const nm = r => { const b = p.boxes.find(b => b.id === r); return b.text ?? b.slot ?? r; };
    return {got, total: res.length + er.length, html: `${bad ? '<p class="lab">Yours</p>' : ''}${labelHTML(p, {fill: st.fill, ends: st.ends, res})}${bad ? `<p class="lab">Full marks</p>${labelHTML(p, {fill: right, ends: es.map(l => l.ends), res: S.map(() => true)})}` : ''}${es.length ? `<ul class="marks">${es.map((l, i) => `<li class="${er[i] ? 'y' : 'n'}"><span class="t">${er[i] ? '✓' : '✗'}</span><span>${esc(nm(l.from))} to ${esc(nm(l.to))}: <b>${l.ends.join(' to ')}</b>${l.say ? `<br><small>${esc(l.say)}</small>` : ''}</span><span></span></li>`).join('')}</ul>` : ''}${p.why ? `<p class="why">${tex(p.why)}</p>` : ''}`};
  }
};

/* ---------- tree: build a binary tree one value at a time ---------- */
const less = (a, b) => typeof a === 'number' && typeof b === 'number' ? a < b : String(a).toLowerCase() < String(b).toLowerCase();
function grow(vals) { let root = null; vals.forEach(v => { const n = {v, l: null, r: null}; if (!root) { root = n; return; } let c = root; for (;;) { const s = less(v, c.v) ? 'l' : 'r'; if (!c[s]) { c[s] = n; break; } c = c[s]; } }); return root; }
const goes = (root, v) => { let k = ''; for (let c = root; c;) { const s = less(v, c.v) ? 'l' : 'r'; k += s; c = c[s]; } return k; };
function treeSVG(root, o = {}) {
  const at = []; let col = 0, deep = 0; const walk = (n, d, path, par) => { if (!n && (!o.open || d === 0 && !path && root)) return null; const me = {d, path, v: n && n.v}; deep = Math.max(deep, d); const L = n && walk(n.l, d + 1, path + 'l'); me.x = col++; const R = n && walk(n.r, d + 1, path + 'r'); me.kids = [L, R].filter(Boolean); at.push(me); return me; };
  walk(root, 0, ''); const W = Math.max(300, Math.min(480, col * 34)), dx = W / col, X = m => (m.x + .5) * dx, Y = m => 26 + m.d * 58; let g = '';
  at.forEach(m => m.kids.forEach(k => { g += `<path class="lk${k.v == null ? ' op' : ''}" d="M${X(m)} ${Y(m)}L${X(k)} ${Y(k)}"/>`; }));
  at.forEach(m => { g += m.v == null ? `<g class="open" data-p="${m.path}" tabindex="0" role="button" aria-label="Empty place ${m.path.replace(/l/g, 'left ').replace(/r/g, 'right ')}"><circle cx="${X(m)}" cy="${Y(m)}" r="22" class="hit"/><circle cx="${X(m)}" cy="${Y(m)}" r="11"/></g>` : `<circle class="bx${o.last === m.v ? ' new' : ''}" cx="${X(m)}" cy="${Y(m)}" r="${String(m.v).length > 3 ? 24 : 19}"/><text x="${X(m)}" y="${Y(m) + 5}" text-anchor="middle">${esc(m.v)}</text>`; });
  return `<svg class="lbd tree" viewBox="0 0 ${W} ${deep * 58 + 52}" style="max-width:${W}px" role="group" aria-label="Binary tree">${g}</svg>`;
}
KINDS.tree = {
  target: p => p.add.length * 5,
  draw(p, el, st) {
    st.res = st.res || []; const base = p.start || [];
    const paint = () => {
      const k = st.res.length, fin = k >= p.add.length, root = grow([...base, ...p.add.slice(0, k)]), last = st.res[k - 1];
      el.innerHTML = `${k && !last ? `<p class="fb n"><b>✗</b><span>${esc(p.add[k - 1])} goes there: start at the root, left if it is smaller, right if it is larger.</span></p>` : ''}<p class="stepq">${fin ? 'The finished tree' : `<em>${k + 1}/${p.add.length}</em> Tap where <b>${esc(p.add[k])}</b> goes.`}</p>${treeSVG(root, {open: !fin, last: p.add[k - 1]})}`;
      if (!fin) el.querySelectorAll('.open').forEach(b => { const f = () => { st.res[k] = b.dataset.p === goes(root, p.add[k]); paint(); st.changed(); }; b.onclick = f; b.onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); f(); } }; });
    };
    paint();
  },
  ready: (st, p) => st.res && st.res.length >= p.add.length,
  mark(p, st) { return {got: st.res.filter(Boolean).length, total: p.add.length, html: `${treeSVG(grow([...(p.start || []), ...p.add]))}<ul class="marks">${p.add.map((v, i) => st.res[i] ? '' : `<li class="n"><span class="t">✗</span><span><b>${esc(v)}</b> went in the wrong place</span><span></span></li>`).join('')}</ul>${p.why ? `<p class="why">${tex(p.why)}</p>` : ''}`}; }
};

/* ---------- plot: a graph on real axes, in a question or as the options ---------- */
const FN = {sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan, exp: Math.exp, ln: Math.log, sqrt: Math.sqrt, abs: Math.abs, sec: x => 1 / Math.cos(x), cosec: x => 1 / Math.sin(x), cot: x => 1 / Math.tan(x)};
function formula(src) {
  const T = String(src).match(/\d+\.?\d*|[a-z]+|[-+*/^()]/gi) || []; let i = 0; if (T.join('') !== String(src).replace(/\s/g, '')) throw Error('cannot read ' + src);
  const sum = () => { let a = prod(); while (T[i] === '+' || T[i] === '-') { const o = T[i++], l = a, r = prod(); a = o === '+' ? x => l(x) + r(x) : x => l(x) - r(x); } return a; };
  const prod = () => { let a = neg(); while (i < T.length && !/^[-+)^]$/.test(T[i])) { const o = /^[*/]$/.test(T[i]) ? T[i++] : '*', l = a, r = neg(); a = o === '*' ? x => l(x) * r(x) : x => l(x) / r(x); } return a; };
  const neg = () => { if (T[i] === '-') { i++; const a = neg(); return x => -a(x); } return pow(); };
  const pow = () => { const a = atom(); if (T[i] === '^') { i++; const b = neg(); return x => Math.pow(a(x), b(x)); } return a; };
  const atom = () => { const t = T[i++]; if (t === '(') { const a = sum(); if (T[i++] !== ')') throw Error('missing ) in ' + src); return a; } if (/^\d/.test(t)) return () => +t; if (t === 'x') return x => x; if (t === 'pi') return () => Math.PI; if (t === 'e') return () => Math.E; if (FN[t]) { const a = atom(); return x => FN[t](a(x)); } throw Error('cannot read ' + src); };
  const f = sum(); if (i < T.length) throw Error('cannot read ' + src); return f;
}
function plotHTML(d, small) {
  const W = 320, H = d.tall || 230, [x0, x1] = d.x, [y0, y1] = d.y, X = x => 14 + (x - x0) / (x1 - x0) * (W - 28), Y = y => H - 14 - (y - y0) / (y1 - y0) * (H - 28), ax = Math.max(14, Math.min(W - 14, X(0))), ay = Math.max(14, Math.min(H - 14, Y(0))); let g = '';
  if (d.grid) { for (let i = Math.ceil(x0); i <= x1; i++) g += `<path class="gd" d="M${X(i)} 14V${H - 14}"/>`; for (let i = Math.ceil(y0); i <= y1; i++) g += `<path class="gd" d="M14 ${Y(i)}H${W - 14}"/>`; }
  g += `<path class="ax" d="M10 ${ay}H${W - 10}M${ax} ${H - 10}V10"/><text class="an" x="${W - 10}" y="${ay - 7}" text-anchor="end">${esc(d.xname || 'x')}</text><text class="an" x="${ax + 7}" y="20">${esc(d.yname || 'y')}</text>${d.noO ? '' : `<text x="${ax - 6}" y="${ay + 15}" text-anchor="end">O</text>`}`;
  (d.xticks || []).forEach(([v, t]) => { g += `<path class="ax" d="M${X(v)} ${ay - 4}v8"/><text x="${X(v)}" y="${ay + 18}" text-anchor="middle">${esc(t ?? v)}</text>`; });
  (d.yticks || []).forEach(([v, t]) => { g += `<path class="ax" d="M${ax - 4} ${Y(v)}h8"/><text x="${ax - 8}" y="${Y(v) + 5}" text-anchor="end">${esc(t ?? v)}</text>`; });
  (d.lines || []).forEach(l => { g += `<path class="c dsh" d="${l.x != null ? `M${X(l.x)} 10V${H - 10}` : `M10 ${Y(l.y)}H${W - 10}`}"/>`; if (l.label) g += l.x != null ? `<text x="${X(l.x) + 5}" y="${H - 14}">${esc(l.label)}</text>` : `<text x="${W - 12}" y="${Y(l.y) - 5}" text-anchor="end">${esc(l.label)}</text>`; });
  if (d.shade) { const f = formula(d.shade.f), h = d.shade.to ? formula(d.shade.under || '0') : formula(d.shade.under || '0'), a = d.shade.from, b = d.shade.to, q = [], r = []; for (let i = 0; i <= 80; i++) { const x = a + (b - a) * i / 80; q.push(`${X(x)},${Y(f(x))}`); r.unshift(`${X(x)},${Y(h(x))}`); } g += `<polygon class="ar" points="${[...q, ...r].join(' ')}"/>`; }
  (d.curves || []).forEach((c, n) => {
    c = typeof c === 'string' ? {f: c} : c; let s = '';
    if (c.pts) s = c.pts.map((z, i) => `${i ? 'L' : 'M'}${X(z[0])} ${Y(z[1])}`).join('');
    else { const f = formula(c.f), a = c.from ?? x0, b = c.to ?? x1; let last = null; for (let i = 0; i <= 480; i++) { const x = a + (b - a) * i / 480, y = f(x), pad = (y1 - y0) * .04, ok = isFinite(y) && y > y0 - pad && y < y1 + pad; if (!ok || (last != null && Math.abs(y - last) > (y1 - y0) * .6)) { last = ok ? y : null; if (ok) s += `M${X(x).toFixed(1)} ${Y(y).toFixed(1)}`; continue; } s += `${last == null ? 'M' : 'L'}${X(x).toFixed(1)} ${Y(y).toFixed(1)}`; last = y; } }
    g += `<path class="c${n ? ' live' : ''}${c.dash ? ' dsh' : ''}" d="${s}"/>`; if (c.label) g += `<text class="lbl${n ? ' lw' : ''}" x="${X(c.at[0])}" y="${Y(c.at[1])}">${esc(c.label)}</text>`;
  });
  (d.points || []).forEach(([x, y, t, dx = 8, dy = -8]) => { g += `<circle class="dt" cx="${X(x)}" cy="${Y(y)}" r="4"/>`; if (t) g += `<text class="lbl" x="${X(x) + dx}" y="${Y(y) + dy}"${dx < 0 ? ' text-anchor="end"' : ''}>${esc(t)}</text>`; });
  return `<svg class="dia plt${small ? ' small' : ''}" viewBox="0 0 ${W} ${H}" role="img" aria-label="Graph">${g}</svg>`;
}

/* ---------- fields: tap the columns of a table ---------- */
KINDS.fields = {
  target: () => 14,
  draw(p, el, st) {
    st.set = st.set || new Set();
    const paint = () => {
      el.innerHTML = `<div class="tbl pickc"><b>${p.table}</b><div><table><tr>${p.cols.map((c, i) => `<th><button data-i="${i}" aria-pressed="${st.set.has(i)}">${p.key.includes(i) ? `<u>${c}</u>` : c}</button></th>`).join('')}</tr>${p.rows.map(r => `<tr>${r.map((v, i) => `<td class="${st.set.has(i) ? 'on' : ''}">${esc(v)}</td>`).join('')}</tr>`).join('')}</table></div></div><p class="hint">The primary key is underlined.</p>`;
      el.querySelectorAll('[data-i]').forEach(b => b.onclick = () => { const i = +b.dataset.i; st.set.has(i) ? st.set.delete(i) : st.set.add(i); paint(); st.changed(); });
    };
    paint();
  },
  ready: st => st.set && st.set.size > 0,
  mark(p, st) {
    const bad = [...st.set].filter(i => !p.answers.includes(i)), hit = p.answers.filter(i => st.set.has(i));
    return {got: Math.max(0, hit.length - bad.length), total: p.answers.length, html: `<ul class="marks">${p.answers.map(i => `<li class="${st.set.has(i) ? 'y' : 'n'}"><span class="t">${st.set.has(i) ? '✓' : '✗'}</span><span><b>${p.cols[i]}</b></span><span></span></li>`).join('')}${bad.map(i => `<li class="n"><span class="t">−1</span><span><s>${p.cols[i]}</s> does depend on the key</span><span></span></li>`).join('')}</ul><p class="why">${p.why}</p>`};
  }
};

/* ---------- grading: Areté decides, from marks and time ---------- */
function grade(got, total, secs, target, appealed) {
  const r = got / total;
  if (r === 1) return (secs <= target && !appealed) ? 'Easy' : 'Good';
  if (r >= .5) return 'Hard';
  return 'Again';
}

/* ---------- fresh cases: a level is a list of parts, or {cases, parts} with {name} slots filled in ---------- */
function fill(v, c) {
  if (typeof v === 'string') { const w = v.match(/^\{(\w+)\}$/); if (w && w[1] in c) return c[w[1]]; return v.replace(/\{(\w+)\}/g, (m, k) => k in c ? c[k] : m); }
  if (Array.isArray(v)) return v.map(x => fill(x, c));
  if (v && typeof v === 'object') return Object.fromEntries(Object.entries(v).map(([k, x]) => [k, fill(x, c)]));
  return v;
}
// a case can have its own tip in `why`, shown instead of the card's
const casesOf = l => Array.isArray(l) ? null : typeof l.cases === 'string' ? SQLCASES[l.cases] : l.cases;
// seen: the cases of this level you have had, so a fresh one comes each time (kept with the card's progress)
function level(card, lv, force, seen = {}) {
  const l = card[lv]; if (Array.isArray(l)) return {ctx: card.ctx, parts: l, why: card.why};
  const cs = casesOf(l); let used = (seen[lv] || []).filter(i => i < cs.length);
  let left = cs.map((_, i) => i).filter(i => !used.includes(i)); if (!left.length) { left = cs.map((_, i) => i).filter(i => cs.length < 2 || i !== used[used.length - 1]); used = used.slice(-1); }
  const i = force ?? left[Math.floor(Math.random() * left.length)]; seen[lv] = [...used, i];
  return {ctx: fill(l.ctx || card.ctx || '', cs[i]), parts: fill(l.parts, cs[i]), why: cs[i].why || card.why};
}
const has = c => LEVELS.filter(l => c[l]);
const lvUp = (l, c) => LEVELS.slice(LEVELS.indexOf(l) + 1).find(x => c[x]) || l, lvDown = (l, c) => LEVELS.slice(0, LEVELS.indexOf(l)).reverse().find(x => c[x]) || l;

const short = s => { s = String(s).split(/<br>|<pre>/)[0].replace(/\[\[\d+\]\]/g, '…').replace(/<[^>]+>/g, ''); return s.length > 90 && !s.includes('$') ? s.slice(0, s.lastIndexOf(' ', 88)) + '…' : s; };
const stripTags = s => String(s).replace(/<[^>]+>/g, ' ').replace(/\$[^$]*\$/g, '…').replace(/\s+/g, ' ').trim();

window.PK = {labelHTML, $, esc, suit, tex, shuffle, LEVELS, LNAME, TARGET, grade, has, lvUp, lvDown, short, dbHTML, isaHTML, svgOf, plotHTML, formula, outline, gapEnds, onX, onY, polyOf, slotsOf, endsOf, goes, grow, reach, KINDS, level, scene, judge, place, fill, casesOf, markPoint, gapHit};
})();
