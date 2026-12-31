/* One card at a time: the question, the marking, then on to the next. The app (../play-cards.js) opens this page over the
   study screen and calls PLAY.show with the card and what to do when it is marked. Nothing is saved from here. */
(() => {
'use strict';
const {$, esc, suit, tex, shuffle, LNAME, TARGET, grade, has, lvUp, lvDown, short, dbHTML, isaHTML, KINDS, level, plotHTML, labelHTML} = PK;
const stage = $('#stage'), top = $('#top'), GRADES = ['Again', 'Hard', 'Good', 'Easy'];
const fmt = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
let tick = 0;

/* ---------- the card files load when a card in them is first played ---------- */
const files = {};
const load = f => files[f] || (files[f] = new Promise((ok, no) => {
  const s = document.createElement('script'); s.src = f; s.onload = ok;
  s.onerror = () => { delete files[f]; s.remove(); no(new Error(f + ' did not load')); };
  document.head.append(s);
}));
/* ---------- a card ChatGPT has fixed lies over the one in the file (card-fixes.js) ---------- */
const sum = s => { let h = 5381; for (let i = 0; i < s.length; i++) h = (h * 33 ^ s.charCodeAt(i)) >>> 0; return h.toString(36) + s.length; };
// the card as it is played now. A fix belongs to the wording it was made from: once the file's own card changes, that wins
async function current(file, pid, fix) {
  await load(file);
  const own = CARDS.find(c => c.id === pid); if (!own) throw new Error('No card called ' + pid + ' in ' + file);
  // own.was: earlier wordings of this card whose fixes still count, so a change made to it here does not undo Leith's fix
  const base = sum(JSON.stringify({...own, was: undefined})), use = !!(fix && fix.card && (fix.base === base || (own.was || []).includes(fix.base)));
  return {card: use ? fix.card : own, own, base, fixed: use};
}
// what may change in a fix. The id, subject, topic and name are the app's, so progress stays on the card
const PARTS = ['why', 'start', 'ctx', 'steps', 'code', 'J', 'Q', 'K'];
const BANNED = /<\/?(script|iframe|frame|object|embed|link|style|meta|base|form|input|button|textarea|img|image|video|audio|source|a|use|animate|set|foreignobject)\b|<[^>]*[\s"'\/]on\w+\s*=|javascript:|srcdoc|url\(/i;
// tries a fix on the card it is for: {card, base} when it is safe to play, else {bad: [what is wrong]}
async function tryFix(file, pid, fix, sent, tests) {
  const now = await current(file, pid, fix), card = JSON.parse(JSON.stringify(now.card)), bad = [];
  PARTS.forEach(k => { if (sent[k] === undefined) return; if (sent[k] === null) delete card[k]; else card[k] = sent[k]; });
  if (!PARTS.some(k => sent[k] !== undefined)) return {bad: ['it changes nothing. Send at least one of ' + PARTS.join(', ')]};
  if (JSON.stringify(card) === JSON.stringify(now.card)) return {bad: ['it is the same as the card already there']};
  const m = JSON.stringify(card).replace(/\\"/g, '"').match(BANNED); if (m) return {bad: ['this is not allowed on a card: ' + m[0].slice(0, 60)]};
  try {
    await load('test-card.js'); bad.push(...CHECKCARDS([card]).bad);
    // an unknown kind is reported above, and drawing it would throw
    if (!bad.length) (Array.isArray(tests) ? tests : []).forEach(t => {
      const lv = card[t.level] ? t.level : card.start, L = level(card, lv, Array.isArray(card[lv]) ? undefined : +t.case || 0), p = L.parts.find(x => x.kind === 'type');
      if (!p) return bad.push(`a test needs a typed answer, and ${lv} has none`);
      const got = KINDS.type.mark(p, {val: String(t.answer || '')}).got;
      if (got !== +t.marks) bad.push(`your test answer “${String(t.answer).slice(0, 120)}” got ${got}, not ${t.marks}`);
    });
  } catch (e) { bad.push('it breaks: ' + e.message); }
  return bad.length ? {bad: bad.slice(0, 12)} : {card, base: now.base};
}
async function show(o) {
  const c = await current(o.file, o.pid, o.fix);
  if (o.learnFile) await load(o.learnFile).catch(e => console.error(e)); // no Learn screen is no reason to hold the card back
  const deal = card => draw(card, card[o.lv] ? o.lv : o.lv === 'Q' && card.K ? 'K' : card.start, o);
  const go = card => { if (o.first && LEARN[o.pid]) { const t = Date.now(); learn(card, o, () => { o.learnt(Date.now() - t); deal(card); }); } else deal(card); };
  if (!c.fixed) return go(c.card);
  try { go(c.card); } catch (e) { console.error(e); go(c.own); } // a fix can never stop a card from being played
}
function clear() { clearInterval(tick); inkbar.hidden = true; stage.innerHTML = ''; top.innerHTML = ''; ROUGH.forget(); }

/* ---------- writing on the card itself, with a pencil or a mouse. It goes when the next card is dealt ---------- */
const inkbar = document.createElement('div'); inkbar.className = 'inkbar'; inkbar.hidden = true; inkbar.setAttribute('role', 'group'); inkbar.setAttribute('aria-label', 'Your writing on the card');
inkbar.innerHTML = '<button data-w="rub" aria-pressed="false">Rubber</button><button data-w="undo">Undo line</button><button data-w="clear">Clear writing</button>'; document.body.append(inkbar);
function writeOn(face) {
  const S = []; let rub = false;
  const look = () => { if (!S.length) rub = false; inkbar.hidden = !S.length || !!face.closest('.turned'); inkbar.firstChild.setAttribute('aria-pressed', rub); face.classList.toggle('rubs', rub); };
  // what you drag, draw on or type in keeps the pen to itself
  const I = INKOVER(face, S, {not: '.ans svg, .foot, .cnr', rub: () => rub, changed: look});
  inkbar.onclick = e => { const w = e.target.dataset.w; if (w === 'rub') rub = !rub; else if (w === 'undo') I.undo(); else if (w === 'clear') I.clear(); look(); };
  look(); return {S, look};
}

function bar(o) {
  clearInterval(tick);
  top.innerHTML = `<button class="pill" id="x">Close</button><div class="bar"><b style="width:${o.done + o.left ? o.done / (o.done + o.left) * 100 : 0}%"></b></div>${o.clock ? '<span class="clock"></span>' : ''}<span class="left">${o.left} left</span>${ROUGH.button}<button class="pill" id="undo"${o.canUndo ? '' : ' disabled'}>Undo</button>`;
  $('#x').onclick = o.close; $('#undo').onclick = o.undo;
  if (o.clock) { const t = () => { $('.clock', top).textContent = fmt((Date.now() - o.clock) / 1000); }; t(); tick = setInterval(t, 500); }
}

/* ---------- a marked card can be copied, to paste into Claude and be taught ---------- */
const COURSE = {cs: 'Eduqas A level Computer Science', econ: 'AQA A level Economics', maths: 'Edexcel A level Maths'};
// what is on screen as plain text. full: keeps the spaces in code, the labels in pictures, and what was crossed out or wrong
const plain = (el, full) => {
  const c = el.cloneNode(true);
  if (full) { c.querySelectorAll('svg .sl.n text, .gapsq b[style*="--bad"], td.no').forEach(x => { if (!x.textContent.startsWith('✗')) x.prepend('✗ '); }); c.querySelectorAll('svg').forEach(x => { const t = [...x.querySelectorAll('text')].map(y => y.textContent.trim()).filter(Boolean); if (t.length) x.after(`\n[picture with the labels: ${t.join(', ')}]\n`); }); c.querySelectorAll('pre').forEach(x => x.before('\n')); }
  c.querySelectorAll('svg, button').forEach(x => x.remove());
  c.querySelectorAll('.katex').forEach(k => { const t = k.querySelector('annotation'); k.textContent = t ? '$' + t.textContent + '$' : k.textContent; });
  if (full) { c.querySelectorAll('pre, .code').forEach(x => { x.textContent = x.textContent.replace(/ /g, '\u0001'); }); c.querySelectorAll('s').forEach(x => { x.textContent = `[crossed out: ${x.textContent}]`; }); c.querySelectorAll('.said').forEach(x => x.before(' ')); }
  c.querySelectorAll(full ? 'p, li, div, br, tr, pre, small' : 'p, li, div, br, tr').forEach(x => x.after('\n')); c.querySelectorAll('td, th').forEach(x => x.after(full ? ' | ' : ' ')); c.querySelectorAll('.t').forEach(x => x.after(' '));
  return c.textContent.replace(/[ \t]+/g, ' ').replace(/\s*\n\s*/g, '\n').trim().replace(/\u0001/g, ' ');
};
const bare = h => { const d = document.createElement('div'); d.innerHTML = h; return plain(d, true); };
// the question as words. Claude can't see the drawings, so they go as the numbers they are drawn from
const asked = (L, parts) => [L.ctx && bare(L.ctx)].concat(parts.map((p, i) => {
  const list = p.options || (p.kind === 'spot' && p.lines), out = [parts.length > 1 && p.prompt ? `Part ${i + 1}` : ''];
  if (p.db) out.push(bare(dbHTML(p.db)));
  if (p.isa) out.push(bare(isaHTML(false, p.isa, p.only)));
  if (p.prompt) out.push(bare(p.prompt.replace(/\[\[\d+\]\]/g, '____')));
  if (list) out.push(list.map((x, k) => `${k + 1}. ${p.kind === 'spot' ? x : bare(x)}`).join('\n'));
  const pic = p.plot || p.plots || (p.kind === 'draw' && {curves: p.curves, places: p.places, steps: p.steps}) || (p.kind === 'label' && {boxes: p.boxes, links: p.links}) || (p.kind === 'tree' && {start: p.start, add: p.add});
  if (pic) out.push('The picture on the card, as data: ' + JSON.stringify(pic));
  return out.filter(Boolean).join('\n');
})).filter(Boolean).join('\n\n');
const lesson = (card, L, parts, marking, got, total) => `Teach me this flashcard. I do ${COURSE[card.subj]} and the topic is ${card.topic}. I got ${got} out of ${total}.

Explain the idea from the start in plain words${got < total ? ', then show me where my answer lost marks' : ''}. Then ask me one new question like it, wait for my answer and mark it. Keep to what the exam needs.

THE QUESTION
${asked(L, parts)}

MY ANSWER AND HOW IT WAS MARKED
${marking}${ROUGH.text() ? '\n\nMY ROUGH NOTES\n' + ROUGH.text() : ''}${L.why ? '\n\nWHY IT MATTERS\n' + bare(L.why) : ''}`;
/* ---------- Learn: the idea, one example and one easy question, before the card asks anything. Nothing on it is kept, marked or timed.
   It comes the first time a card is met, and again from "Learn it again" on a card you don't know (then `back` is true) ---------- */
function learnHTML(L) {
  return `<ul class="idea">${L.lines.map(x => `<li>${x}</li>`).join('')}</ul>
    <div class="eg"><p class="lab">${L.pic ? 'Picture it' : 'For example'}</p>${L.pic ? labelHTML(L.pic, {fill: [], ends: []}) : L.eg}</div>`;
}
function learn(card, o, done, back) {
  const L = LEARN[card.id], el = document.createElement('div'), p = {kind: 'pick', options: L.ask.options, answer: 0, why: L.ask.why}, st = {};
  if (!back) { bar({...o, clock: 0}); stage.innerHTML = ''; ROUGH.page(card.id + ':' + o.done, () => learnHTML(L)); ROUGH.over = () => []; inkbar.hidden = true; }
  el.className = 'card learn' + (back ? ' fadein' : ' deal'); stage.append(el); window.scrollTo(0, 0);
  const end = () => { el.remove(); done(); };
  const face = (body, hint, left, right) => {
    el.innerHTML = `<section class="face"><div class="cnr">L${suit(card.subj)}</div><div class="cnr br">L${suit(card.subj)}</div>
      <p class="dn">${esc(card.topic)}<b>LEARN IT · NOT MARKED</b></p><h2 class="what">${esc(card.name)}</h2>${body}<div class="grow"></div>
      <div class="foot"><span class="hint">${hint}</span>${left}${right}</div></section>`;
    window.scrollTo(0, 0); const b = $('[data-on]', el); if (b && !b.disabled) b.focus({preventScroll: true});
  };
  const on = (q, f) => { const b = $(q, el); if (b) b.onclick = f; };
  const read = () => {
    face(learnHTML(L), 'Enter to go on', back ? '<button class="line2" data-skip>Back to the answer</button>' : '<button class="line2" data-skip>I know this already</button>', '<button class="ink" data-on>Try one</button>');
    on('[data-skip]', end); on('[data-on]', ask);
  };
  const ask = () => {
    st.val = null; st.changed = () => { $('[data-on]', el).disabled = false; };
    face(`<div class="q">${L.ask.q}</div><div class="ans"></div>`, 'Enter to check', '<button class="line2" data-again>Read it again</button>', '<button class="ink" data-on disabled>Check</button>');
    KINDS.pick.draw(p, $('.ans', el), st); on('[data-again]', read);
    on('[data-on]', () => { if (st.val != null) told(); });
  };
  const told = () => {
    face(`<div class="q">${L.ask.q}</div><p class="lab">${st.val === 0 ? 'That’s it' : 'Not quite'}</p>${KINDS.pick.mark(p, st).html}`, 'Enter to go on', '<button class="line2" data-again>Read it again</button>', `<button class="ink" data-on>${back ? 'Back to the answer' : 'Start the card'}</button>`);
    on('[data-again]', read); on('[data-on]', end);
  };
  read();
}

function draw(card, lv, o) {
  bar(o);
  const L = level(card, lv, o.force, o.seen), parts = L.parts, states = parts.map(() => ({changed: () => upd()})), t0 = performance.now();
  ROUGH.page(card.id + ':' + o.done, () => (L.ctx ? `<div>${tex(L.ctx)}</div>` : '') + parts.map((p, i) => (p.after && els[i].hidden ? '' : (p.db ? dbHTML(p.db) : '') + (p.prompt ? `<p>${tex(p.prompt.replace(/\[\[\d+\]\]/g, '____'))}</p>` : ''))).join(''));
  window.scrollTo(0, 0);
  const leftN = Math.min(4, Math.max(0, o.left - 1)), doneN = Math.min(4, o.done);
  stage.innerHTML = `
    <div class="heap l" aria-hidden="true">${'<i></i>'.repeat(leftN)}${leftN ? `<small>${o.left - 1} to go</small>` : ''}</div>
    <div class="card deal"><div class="flip">
      <section class="face fr">
        <div class="cnr">${lv}${suit(card.subj)}</div><div class="cnr br">${lv}${suit(card.subj)}</div>
        <p class="dn">${esc(card.topic)}<b>${lv} · ${LNAME[lv].toUpperCase()}${o.again ? ' · ANOTHER GO' : ''}</b></p>
        ${L.ctx ? `<div class="ctx">${tex(L.ctx)}</div>` : ''}
        ${parts.map((p, i) => `<div class="part"${p.after ? ' data-after hidden' : ''}>${p.db ? dbHTML(p.db) : ''}${p.isa ? isaHTML(false, p.isa, p.only) : ''}${p.prompt && p.kind !== 'gaps' ? `<div class="q">${p.code && p.kind !== 'gaps' ? p.prompt : tex(p.prompt)}</div>` : ''}${p.plot ? plotHTML(p.plot) : ''}<div class="ans" data-p="${i}"></div></div>`).join('')}
        <div class="grow"></div>
        <div class="foot"><span class="hint">${parts.some(p => ['sql', 'asm', 'algo', 'bool'].includes(p.kind) || (p.kind === 'type' && p.code)) ? 'Ctrl or Cmd + Enter to check' : 'Enter to check'}</span><button class="line2" data-idk>I don’t know this</button><button class="line2" data-copy hidden>Copy card</button><button class="ink" id="check" disabled>Check</button></div>
        <p class="sent" role="status"></p>
      </section>
      <section class="face bk"></section>
    </div></div>
    <div class="heap r" aria-hidden="true">${'<i></i>'.repeat(doneN)}${doneN ? `<small>${o.done} done</small>` : ''}</div>`;
  const wrote = writeOn($('.face.fr')); ROUGH.over = () => wrote.S;
  parts.forEach((p, i) => KINDS[p.kind].draw(p, stage.querySelector(`.ans[data-p="${i}"]`), states[i]));
  const btn = $('#check');
  const els = [...stage.querySelectorAll('.fr .part')];
  function upd() {
    // card.steps: one part at a time. "Next part" keeps what you chose, marks it and shows the next part
    if (card.steps) {
      const more = els.some(e => e.hidden);
      btn.textContent = more ? 'Next part' : 'Check'; $('.fr .hint').textContent = more ? 'Enter for the next part' : 'Enter to check';
      btn.disabled = !parts.every((p, i) => els[i].hidden || KINDS[p.kind].ready(states[i], p)); return;
    }
    // a part marked `after` stays hidden until everything before it is done, so it can't give the answer away
    stage.querySelectorAll('.fr .part').forEach((el, i) => { if (parts[i].after && el.hidden && parts.slice(0, i).every((p, j) => KINDS[p.kind].ready(states[j], p))) { el.hidden = false; el.scrollIntoView({block: 'nearest', behavior: 'smooth'}); if (states[i].focus) states[i].focus(); } });
    btn.disabled = !parts.every((p, i) => KINDS[p.kind].ready(states[i], p));
  }
  upd();
  const first = parts.some(p => p.after) ? null : states.find(s => s.focus); window.focus();
  if (first && matchMedia('(hover:hover)').matches) setTimeout(() => first.focus({preventScroll: true}), 520);
  let marked = false, moved = false, choosing = false, mine = false;
  function nextPart() {
    const n = els.findIndex(e => e.hidden); if (!card.steps || n < 0) return false;
    els.slice(0, n).forEach((e, i) => {
      if (e.inert) return; e.inert = true; e.classList.add('locked');
      if (parts[i].kind === 'pick') $('.ans', e).innerHTML = KINDS.pick.mark(parts[i], states[i]).html; // a wrong line stays on show, because the next part is about it
    });
    let i = n; do els[i++].hidden = false; while (i < parts.length && !parts[i].prompt); // a box with no words of its own goes with the one above
    upd(); els[i - 1].scrollIntoView({block: 'nearest', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth'});
    if (states[n].focus && matchMedia('(hover:hover)').matches) states[n].focus({preventScroll: true});
    return true;
  }
  let toMarks = null;
  btn.onclick = () => { if (toMarks) toMarks(); else if (!btn.disabled && !marked && !nextPart()) { marked = true; reveal(); } };

  // no clue yet: the answer straight away, so it can be learnt. It scores 0 and comes back after a few cards
  let blank = false, helped = false; // helped: Claude or somebody else helped, so the marks show but the card is not known yet
  $('[data-idk]').onclick = () => { if (marked) return; blank = true; marked = true; els.forEach(e => { e.hidden = false; }); reveal(); };
  const markOf = (p, s) => {
    if (!blank) return KINDS[p.kind].mark(p, s);
    // nothing was answered, so show what is right and leave out "yours", the crosses and "I said this"
    if (p.kind === 'pick') s.val = p.answer; else if (p.kind === 'spot') s.val = p.wrong; else if (['sql', 'asm', 'algo', 'bool'].includes(p.kind)) s.val = '';
    const m = KINDS[p.kind].mark(p, s), d = document.createElement('div'); d.innerHTML = m.html;
    d.querySelectorAll('[data-ap], s').forEach(x => x.remove());
    const model = d.querySelector('.model'), marks = d.querySelector('.marks');
    if (model) [...d.children].forEach(x => { if (x !== marks && x.compareDocumentPosition(model) & 4 && x !== model.previousElementSibling) x.remove(); });
    d.querySelectorAll('.marks li').forEach(li => { if (p.kind === 'bool') return li.remove(); li.className = ''; const t = li.querySelector('.t'); if (t) t.textContent = '•'; });
    return {...m, got: 0, pts: null, html: d.innerHTML};
  };

  function reveal() {
    const secs = (performance.now() - t0) / 1000, target = parts.reduce((s, p) => s + (KINDS[p.kind].target ? KINDS[p.kind].target(p) : TARGET[p.kind]), 0), back = $('.face.bk');
    let note = o.note || {};
    // what you were asked, wrote and got, kept with a comment so whoever fixes the card can see it
    const seenNow = (got, total) => { const d = document.createElement('div'); d.innerHTML = (L.ctx ? `<p>${L.ctx}</p>` : '') + parts.map(p => p.prompt ? `<p>${p.prompt}</p>` : '').join(''); return {asked: plain(d).slice(0, 1500), result: [...back.querySelectorAll(':scope > .part')].map(plain).join('\n').slice(0, 2500), got, total}; };
    // the marked card turns back to the question, with your answer still on it
    const turn = q => { $('.flip').classList.toggle('turned', !q); wrote.look(); window.scrollTo({top: 0}); setTimeout(() => { const b = q ? btn : $('#nx'); if (b) b.focus({preventScroll: true}); }, 450); };
    toMarks = () => turn(false);
    const paint = () => {
      const ms = parts.map((p, i) => { const m = markOf(p, states[i]); return states[i].none ? {...m, got: 0, html: '<p class="note">You said you got this one wrong, so it scores 0.</p>' + m.html} : m; }), got = ms.reduce((s, m) => s + m.got, 0), total = ms.reduce((s, m) => s + m.total, 0);
      const g = helped ? 'Again' : grade(got, total, secs, target, ms.some(m => m.appealed)), gi = GRADES.indexOf(g);
      const nl = helped ? lv : g === 'Again' ? lvDown(lv, card) : gi > 1 ? lvUp(lv, card) : lv;
      const top = lvUp(lv, card) === lv; // the hardest question this card has
      const head = blank ? 'Learn <i>this</i>' : got === total ? 'Full <i>marks</i>' : got === 0 ? 'Not <i>yet</i>' : `${got} of <i>${total}</i>`;
      const step = helped ? ' Do it on your own then, and it counts.' : nl === lv ? (lv === 'K' && got === total && has(card).length > 1 ? ` Top of the ladder, so it stays a <span class="lvl">K</span> with new cases.` : '') : gi ? ` Next time it is a <span class="lvl">${nl}</span>: ${LNAME[nl].toLowerCase()}.` : ` It will be one step easier, as a <span class="lvl">${nl}</span>.`;
      // the marks you can take off: each typed point on its own, any other part as a whole
      const can = ms.flatMap((m, i) => m.pts ? m.pts.map(x => ({i, id: x.id, text: x.text})) : m.got ? [{i, text: parts[i].prompt ? short(parts[i].prompt) : `Part ${i + 1}`}] : []);
      back.innerHTML = `
        <div class="cnr">${lv}${suit(card.subj)}</div><div class="cnr br">${lv}${suit(card.subj)}</div>
        <p class="dn">${esc(card.topic)}<b>MARKED BY ARETÉ</b></p>
        <div class="verdict"><h2>${head}</h2><div class="chips"><span class="chip">${secs < 100 ? secs.toFixed(1) + ' s' : fmt(secs)}</span><span class="chip g" data-g="${g}">${helped ? 'With help' : g}</span></div></div>
        ${ms.map((m, i) => `<div class="part">${parts.length > 1 && parts[i].prompt ? `<p class="lab">${i + 1} · ${tex(short(parts[i].prompt))}</p>` : ''}${m.html}</div>`).join('')}
        ${L.why ? `<p class="why ex">${tex(L.why)}</p>` : ''}
        <div class="next">${o.backIn(gi)}${o.graded ? o.graded(gi, top) : ''}${step}</div>
        <div class="teach">${(blank || g === 'Again') && LEARN[card.id] ? '<button data-learn>Learn it again</button>' : ''}<button data-turn>Turn it over</button><button data-copy>Copy card</button></div><p class="sent" role="status"></p>
        <div class="say">${got ? `<button data-help aria-pressed="${helped}">Claude helped me</button>` : ''}${got && !helped ? `<button data-off aria-expanded="${choosing}">I got this wrong</button>` : ''}${states.some(s => s.none || (s.off && s.off.size)) ? '<button data-on>Put my marks back</button>' : ''}
          ${choosing ? `<div class="which"><p>Which mark should you not have?</p>${can.map((c, i) => `<button data-w="${i}">${tex(c.text)}</button>`).join('')}<button data-w="all">All of them</button></div>` : ''}
          <button data-v="bad" aria-pressed="${note.v === 'bad'}">Something wrong with this card?</button><input placeholder="What would you change?" aria-label="What would you change?" value="${esc(note.txt || '')}"${note.v ? '' : ' hidden'}><p class="told"${note.v ? '' : ' hidden'}>It is on the list for Chat. Tell Chat “fix my cards” when you are done.</p></div>
        <div class="grow"></div>
        <div class="foot"><span class="hint">${ms.some(m => /appeal/.test(m.html)) ? 'Missed one you did say? Tap I said this.' : 'Enter for the next card'}</span><button class="ink" id="nx">Next card</button></div>`;
      back.querySelectorAll('[data-ap]').forEach(b => b.onclick = () => { states[[...back.querySelectorAll('.part')].indexOf(b.closest('.part'))].appeals.add(+b.dataset.ap); paint(); });
      $('[data-turn]', back).onclick = () => turn(true);
      // the card waits behind the Learn screen as it is: its mark is already kept
      const re = $('[data-learn]', back), mine0 = $('.card', stage);
      if (re) re.onclick = () => { inkbar.hidden = true; mine0.hidden = true; learn(card, o, () => { mine0.hidden = false; wrote.look(); $('[data-learn]', back).focus({preventScroll: true}); }, true); };
      const words = () => lesson(card, L, parts, [...back.querySelectorAll(':scope > .part')].map(x => plain(x, true)).join('\n\n'), got, total);
      stage.querySelectorAll('[data-copy]').forEach(b => { b.onclick = async () => { const ok = await COPY.words(words()); COPY.say(b, ok ? 'Copied' : 'Not copied'); b.closest('.face').querySelector('.sent').textContent = ok ? 'Paste it into Claude to be taught this card.' : 'This card could not be copied. Turn it over and take a screenshot.'; }; });
      const drop = c => { const s = states[c.i]; if (c.id == null) s.none = true; else { (s.off = s.off || new Set()).add(c.id); s.appeals.delete(c.id); } };
      const on = (q, f) => back.querySelectorAll(q).forEach(b => b.onclick = () => f(b));
      on('[data-help]', () => { helped = !helped; choosing = false; paint(); $('[data-help]', back).focus({preventScroll: true}); });
      on('[data-off]', () => { if (can.length === 1) drop(can[0]); else choosing = !choosing; paint(); });
      on('[data-w]', b => { (b.dataset.w === 'all' ? can : [can[+b.dataset.w]]).forEach(drop); choosing = false; paint(); });
      on('[data-on]', () => { states.forEach(s => { s.none = false; s.off = null; }); paint(); });
      const say = $('.say', back), inp = $('input', say);
      const tell = () => { mine = true; o.say(note.v ? {...note, ...seenNow(got, total)} : note); };
      $('[data-v]', say).onclick = e => { note = note.v ? {} : {v: 'bad', txt: inp.value, lv}; inp.hidden = $('.told', say).hidden = !note.v; e.target.setAttribute('aria-pressed', !!note.v); tell(); if (note.v) inp.focus(); };
      inp.oninput = () => { note.txt = inp.value; };
      inp.onchange = () => { note = {v: 'bad', txt: inp.value, lv}; tell(); };
      if (mine && note.v) tell(); // the mark changed after you commented
      $('#nx').onclick = () => { if (moved) return; moved = true; if (document.activeElement) document.activeElement.blur(); $('.card').classList.add('away'); setTimeout(o.next, matchMedia('(prefers-reduced-motion:reduce)').matches ? 0 : 260); };
      o.marked({g: gi, lv: nl, top, got, total, ms: Math.round(secs * 1000)});
      $('#undo').disabled = false; // undo now asks this card again
    };
    paint();
    turn(false);
    const front = $('.fr'); front.querySelectorAll('.ans').forEach(e => { e.inert = true; }); // it can be read now but not changed
    setTimeout(() => { btn.textContent = 'See the marks'; $('.hint', front).hidden = true; $('[data-idk]', front).hidden = true; btn.disabled = false; $('[data-copy]', front).hidden = false; }, 300); // once it is out of sight
  }
}

/* keyboard: Enter checks and moves on, number keys pick */
document.addEventListener('keydown', e => {
  if (!$('.card') || (e.target.closest && e.target.closest('.say, .top, .teach, [data-copy]'))) return;
  const inText = /TEXTAREA|INPUT/.test(e.target.tagName), L = $('.card.learn');
  if (L) { // the Learn screen has the keys while it is up
    if (e.key === 'Enter') { if (e.target.closest && e.target.closest('.line2')) return; e.preventDefault(); const b = $('[data-on]', L); if (!b.disabled) b.click(); }
    else if (/^[1-9]$/.test(e.key)) { const b = L.querySelectorAll('.opt')[+e.key - 1]; if (b) b.click(); }
    return;
  }
  if (e.key === 'Enter') {
    // in a written answer Enter checks it and Shift+Enter starts a new line; SQL needs Ctrl or Cmd+Enter
    if (e.target.tagName === 'TEXTAREA' && !(e.metaKey || e.ctrlKey) && (e.shiftKey || e.target.classList.contains('code'))) return;
    const nx = $('#nx'), ck = $('#check');
    if ($('.flip.turned') && nx) { e.preventDefault(); nx.click(); }
    else if ($('.lock:not([disabled])')) { e.preventDefault(); $('.lock:not([disabled])').click(); }
    else if (ck && !ck.disabled) { e.preventDefault(); ck.click(); }
    return;
  }
  if (!inText && /^[1-9]$/.test(e.key) && !$('.flip.turned') && !$('.fr .ans[inert]')) {
    for (const el of stage.querySelectorAll('.ans')) {
      if (el.closest('[hidden]')) continue;
      const bs = el.querySelectorAll('.opt,.line,.bin:not([disabled])');
      if (bs.length && (el.querySelector('.multi,.bin,.lock') || !el.querySelector('[aria-pressed=true]'))) { if (bs[+e.key - 1]) bs[+e.key - 1].click(); break; }
    }
  }
});

window.PLAY = {show, clear, load, draw, learn, current, tryFix};
})();
