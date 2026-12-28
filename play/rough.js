/* Rough notes beside a card: a sheet to type or write on while you work it out. Nothing on it is marked or saved.
   Each card gets a clean sheet, so a card that comes back does not show its old working. Undo brings the last card's sheet back.
   The pen is the app's own (../v4/pen.js on ../v4/big.js), which index.html loads for this page. How it works: docs/play-cards.md */
(() => {
'use strict';
const V = A.v4, ink = k => A.acts.v4ink({dataset: {ink: k}}), book = V.book('rough'), coarse = matchMedia('(pointer:coarse)').matches;
const X = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>';
let ask = () => '', key = '', tool = coarse || V.hasPen() ? 'pen' : 'type', cleared = null; // a laptop starts on typing, an iPad on the pen
book.text = {};

const box = document.createElement('aside');
box.className = 'rough'; box.hidden = true; box.setAttribute('aria-label', 'Rough notes');
box.innerHTML = `<header><div class="seg" role="group" aria-label="Write with"><button data-t="type">Type</button><button data-t="pen">Pen</button><button data-t="rub">Rubber</button></div>
  <button data-k="finger">Finger</button><button data-k="undo" aria-label="Undo the last line">Undo</button><button data-k="clear">Clear</button><button data-k="copy" aria-label="Copy page">Copy<span> page</span></button><button data-k="close" aria-label="Close rough notes">${X}</button></header><div class="sheetbox"></div>`;
document.body.append(box);
const $ = q => box.querySelector(q), text = () => $('textarea'), button = () => document.getElementById('rough');

const empty = () => !(book.pads[key] || []).length && !book.text[key];
function look() {
  box.querySelectorAll('[data-t]').forEach(b => b.setAttribute('aria-pressed', b.dataset.t === tool));
  box.dataset.tool = tool; if (text()) text().tabIndex = tool === 'type' ? 0 : -1;
  $('[data-k=undo]').disabled = tool === 'type' || !(book.pads[key] || []).length;
  const c = $('[data-k=clear]'); c.textContent = cleared ? 'Put back' : 'Clear'; c.disabled = !cleared && empty();
  $('[data-k=finger]').hidden = !coarse || V.hasPen() || tool === 'type'; $('[data-k=finger]').setAttribute('aria-pressed', V.fingerOn());
  if ($('.pad p')) $('.pad p').hidden = !empty();
  const b = button(); if (b) b.setAttribute('aria-expanded', !box.hidden);
}
function pick(t) { tool = t; ink(t === 'rub' ? 'rub' : 'pen'); look(); if (t === 'type') text().focus({preventScroll: true}); }
function lay() { // the sheet for the card on the table. It is measured as it is made, so only while it is open
  $('.sheetbox').innerHTML = '<div class="pad"><textarea aria-label="Rough notes" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea><p>Work it out here. Nothing on this page is marked.</p></div>';
  text().value = book.text[key] || ''; text().oninput = () => { book.text[key] = text().value; cleared = null; look(); };
  V.pad($('.pad'), book, key); look();
}
function toggle(on) {
  box.hidden = !on; document.body.classList.toggle('jotting', on);
  if (on) { if (coarse && !V.hasPen() && !V.fingerOn()) ink('finger'); lay(); pick(tool); } else look();
}
box.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return; const k = b.dataset.k;
  if (b.dataset.t) return pick(b.dataset.t);
  if (k === 'close') { toggle(false); if (button()) button().focus(); return; }
  if (k === 'clear') {
    if (cleared) { book.pads[key] = cleared.ink; book.text[key] = cleared.text; cleared = null; }
    else { cleared = {ink: book.pads[key] || [], text: book.text[key] || ''}; book.pads[key] = []; book.text[key] = ''; }
    return lay();
  }
  if (k === 'copy') { const typed = book.text[key] || ''; COPY.go(b, COPY.picture([{html: ask() + (typed ? '<hr><pre class="typed"></pre>' : ''), typed, pad: book.pads[key], over: window.ROUGH.over && window.ROUGH.over()}])); return; }
  if (k === 'undo') $('.pad').undo(); else ink(k);
  look();
});
// a Pencil turns Finger off, so the hand holding it leaves no marks
box.addEventListener('pointerdown', e => { if (e.pointerType === 'pen' && V.fingerOn()) ink('finger'); if (e.target.tagName === 'CANVAS' && e.pointerType !== 'touch') cleared = null; }, true);
box.addEventListener('pointerup', () => setTimeout(look), true); // first, because the pen keeps these to itself
box.addEventListener('pointercancel', () => setTimeout(look), true);
// Enter and the number keys belong to the card, unless you are typing here
box.addEventListener('keydown', e => { e.stopPropagation(); if (e.key === 'Escape') $('[data-k=close]').click(); });

window.ROUGH = {
  button: '<button class="pill" id="rough" aria-expanded="false"><span>Rough notes</span><span>Notes</span></button>',
  // a card is dealt: k is the card and its place in the session, q gives its question for Copy page
  page(k, q) { ask = q; button().onclick = () => toggle(box.hidden); if (k !== key) { key = k; cleared = null; if (!box.hidden) lay(); } look(); },
  text: () => (book.text[key] || '').trim(),
  forget() { toggle(false); key = ''; cleared = null; book.pads = {}; book.text = {}; }
};
})();
