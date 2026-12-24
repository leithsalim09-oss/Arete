/* One card at a time: the question, the marking, then on to the next. The app (../play-cards.js) opens this page over the
   study screen and calls PLAY.show with the card and what to do when it is marked. Nothing is saved from here. */
(() => {
'use strict';
const {$, esc, suit, tex, shuffle, LNAME, TARGET, grade, has, lvUp, lvDown, short, dbHTML, isaHTML, KINDS, level, plotHTML} = PK;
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
async function show(o) {
  await load(o.file);
  const card = CARDS.find(c => c.id === o.pid); if (!card) throw new Error('No card called ' + o.pid + ' in ' + o.file);
  draw(card, card[o.lv] ? o.lv : card.start, o);
}
function clear() { clearInterval(tick); stage.innerHTML = ''; top.innerHTML = ''; }

function bar(o) {
  clearInterval(tick);
  top.innerHTML = `<button class="pill" id="x">Close</button><div class="bar"><b style="width:${o.done + o.left ? o.done / (o.done + o.left) * 100 : 0}%"></b></div>${o.clock ? '<span class="clock"></span>' : ''}<span class="left">${o.left} left</span><button class="pill" id="undo"${o.canUndo ? '' : ' disabled'}>Undo</button>`;
  $('#x').onclick = o.close; $('#undo').onclick = o.undo;
  if (o.clock) { const t = () => { $('.clock', top).textContent = fmt((Date.now() - o.clock) / 1000); }; t(); tick = setInterval(t, 500); }
}

function draw(card, lv, o) {
  bar(o);
  const L = level(card, lv, o.force, o.seen), parts = L.parts, states = parts.map(() => ({changed: () => upd()})), t0 = performance.now();
  window.scrollTo(0, 0);
  const leftN = Math.min(4, Math.max(0, o.left - 1)), doneN = Math.min(4, o.done);
  stage.innerHTML = `
    <div class="heap l" aria-hidden="true">${'<i></i>'.repeat(leftN)}${leftN ? `<small>${o.left - 1} to go</small>` : ''}</div>
    <div class="card deal"><div class="flip">
      <section class="face fr">
        <div class="cnr">${lv}${suit(card.subj)}</div><div class="cnr br">${lv}${suit(card.subj)}</div>
        <p class="dn">${esc(card.topic)}<b>${lv} · ${LNAME[lv].toUpperCase()}${o.again ? ' · SECOND GO' : ''}</b></p>
        ${L.ctx ? `<div class="ctx">${tex(L.ctx)}</div>` : ''}
        ${parts.map((p, i) => `<div class="part"${p.after ? ' data-after hidden' : ''}>${p.db ? dbHTML(p.db) : ''}${p.isa ? isaHTML(false, p.isa, p.only) : ''}${p.prompt && p.kind !== 'gaps' ? `<div class="q">${p.code && p.kind !== 'gaps' ? p.prompt : tex(p.prompt)}</div>` : ''}${p.plot ? plotHTML(p.plot) : ''}<div class="ans" data-p="${i}"></div></div>`).join('')}
        <div class="grow"></div>
        <div class="foot"><span class="hint">${parts.some(p => p.kind === 'sql' || p.kind === 'asm' || (p.kind === 'type' && p.code)) ? 'Ctrl or Cmd + Enter to check' : 'Enter to check'}</span><button class="ink" id="check" disabled>Check</button></div>
      </section>
      <section class="face bk"></section>
    </div></div>
    <div class="heap r" aria-hidden="true">${'<i></i>'.repeat(doneN)}${doneN ? `<small>${o.done} done</small>` : ''}</div>`;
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
  let marked = false, moved = false;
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
  btn.onclick = () => { if (!btn.disabled && !marked && !nextPart()) { marked = true; reveal(); } };

  function reveal() {
    const secs = (performance.now() - t0) / 1000, target = parts.reduce((s, p) => s + (KINDS[p.kind].target ? KINDS[p.kind].target(p) : TARGET[p.kind]), 0), back = $('.face.bk');
    let note = o.note || {};
    const paint = () => {
      const ms = parts.map((p, i) => KINDS[p.kind].mark(p, states[i])), got = ms.reduce((s, m) => s + m.got, 0), total = ms.reduce((s, m) => s + m.total, 0);
      const g = grade(got, total, secs, target, ms.some(m => m.appealed)), gi = GRADES.indexOf(g);
      const nl = g === 'Again' ? lvDown(lv, card) : gi > 1 ? lvUp(lv, card) : lv;
      const head = got === total ? 'Full <i>marks</i>' : got === 0 ? 'Not <i>yet</i>' : `${got} of <i>${total}</i>`;
      const step = nl === lv ? (lv === 'K' && got === total && has(card).length > 1 ? ` Top of the ladder, so it stays a <span class="lvl">K</span> with new cases.` : '') : gi ? ` Next time it is a <span class="lvl">${nl}</span>: ${LNAME[nl].toLowerCase()}.` : ` It will be one step easier, as a <span class="lvl">${nl}</span>.`;
      back.innerHTML = `
        <div class="cnr">${lv}${suit(card.subj)}</div><div class="cnr br">${lv}${suit(card.subj)}</div>
        <p class="dn">${esc(card.topic)}<b>MARKED BY ARETÉ</b></p>
        <div class="verdict"><h2>${head}</h2><div class="chips"><span class="chip">${secs < 100 ? secs.toFixed(1) + ' s' : fmt(secs)}</span><span class="chip g" data-g="${g}">${g}</span></div></div>
        ${ms.map((m, i) => `<div class="part">${parts.length > 1 && parts[i].prompt ? `<p class="lab">${i + 1} · ${tex(short(parts[i].prompt))}</p>` : ''}${m.html}</div>`).join('')}
        ${card.why ? `<p class="why ex">${tex(card.why)}</p>` : ''}
        <div class="next">${o.backIn(gi)}${step}</div>
        <div class="say"><button data-v="bad" aria-pressed="${note.v === 'bad'}">Something wrong with this card?</button><input placeholder="What would you change?" aria-label="What would you change?" value="${esc(note.txt || '')}"${note.v ? '' : ' hidden'}></div>
        <div class="grow"></div>
        <div class="foot"><span class="hint">${ms.some(m => /appeal/.test(m.html)) ? 'Missed one you did say? Tap I said this.' : 'Enter for the next card'}</span><button class="ink" id="nx">Next card</button></div>`;
      back.querySelectorAll('[data-ap]').forEach(b => b.onclick = () => { states[[...back.querySelectorAll('.part')].indexOf(b.closest('.part'))].appeals.add(+b.dataset.ap); paint(); });
      const say = $('.say', back), inp = $('input', say);
      $('button', say).onclick = e => { note = note.v ? {} : {v: 'bad', txt: inp.value, lv}; inp.hidden = !note.v; e.target.setAttribute('aria-pressed', !!note.v); o.say(note); if (note.v) inp.focus(); };
      inp.onchange = () => { note = {v: 'bad', txt: inp.value, lv}; o.say(note); };
      $('#nx').onclick = () => { if (moved) return; moved = true; if (document.activeElement) document.activeElement.blur(); $('.card').classList.add('away'); setTimeout(o.next, matchMedia('(prefers-reduced-motion:reduce)').matches ? 0 : 260); };
      o.marked({g: gi, lv: nl, got, total, ms: Math.round(secs * 1000)});
      $('#undo').disabled = false; // undo now asks this card again
    };
    paint();
    $('.flip').classList.add('turned');
    window.scrollTo({top: 0});
    setTimeout(() => $('#nx') && $('#nx').focus({preventScroll: true}), 450);
  }
}

/* keyboard: Enter checks and moves on, number keys pick */
document.addEventListener('keydown', e => {
  if (!$('.card') || (e.target.closest && e.target.closest('.say, .top'))) return;
  const inText = /TEXTAREA|INPUT/.test(e.target.tagName);
  if (e.key === 'Enter') {
    // in a written answer Enter checks it and Shift+Enter starts a new line; SQL needs Ctrl or Cmd+Enter
    if (e.target.tagName === 'TEXTAREA' && !(e.metaKey || e.ctrlKey) && (e.shiftKey || e.target.classList.contains('code'))) return;
    const nx = $('#nx'), ck = $('#check');
    if ($('.flip.turned') && nx) { e.preventDefault(); nx.click(); }
    else if ($('.lock:not([disabled])')) { e.preventDefault(); $('.lock:not([disabled])').click(); }
    else if (ck && !ck.disabled) { e.preventDefault(); ck.click(); }
    return;
  }
  if (!inText && /^[1-9]$/.test(e.key) && !$('.flip.turned')) {
    for (const el of stage.querySelectorAll('.ans')) {
      if (el.closest('[hidden]')) continue;
      const bs = el.querySelectorAll('.opt,.line,.bin:not([disabled])');
      if (bs.length && (el.querySelector('.multi,.bin,.lock') || !el.querySelector('[aria-pressed=true]'))) { if (bs[+e.key - 1]) bs[+e.key - 1].click(); break; }
    }
  }
});

window.PLAY = {show, clear, load, draw};
})();
