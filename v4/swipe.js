/* Turning the page of an open book by hand: a finger, a mouse drag or a sideways swipe on a trackpad. Shared by Mocks and the books in Space.
   Swipe(ready, turn): ready() says whether a book is open and still; turn(d) goes on (1) or back (-1) and gives false if there is nothing that way. */
window.Swipe = function (ready, turn) {
  let from = null, done = 0, slid = 0, last = 0, spent = false;
  const over = (e) => e.target.closest && e.target.closest('.tome');
  document.addEventListener('pointerdown', (e) => { if (from && e.pointerId !== from.id) { from = null; return; } done = 0; from = e.button || !over(e) || !ready() ? null : { id: e.pointerId, x: e.clientX, y: e.clientY }; });
  document.addEventListener('pointermove', (e) => {
    if (!from || e.pointerId !== from.id) return; const dx = e.clientX - from.x, dy = e.clientY - from.y; if (e.pointerType === 'mouse' && !e.buttons) { from = null; return; }
    if (Math.abs(dy) > 14 && Math.abs(dy) > Math.abs(dx)) { from = null; return; } // that is a scroll
    if (Math.abs(dx) > 10) done = Date.now(); if (Math.abs(dx) > 48) { from = null; if (ready()) turn(dx < 0 ? 1 : -1); }
  });
  ['pointerup', 'pointercancel'].forEach((n) => document.addEventListener(n, () => { from = null; if (done) done = Date.now(); }));
  // a swipe that began on a button doesn't press it
  document.addEventListener('click', (e) => { if (e.detail && Date.now() - done < 400 && over(e)) { e.preventDefault(); e.stopImmediatePropagation(); } done = 0; }, true);
  document.addEventListener('dragstart', (e) => { if (over(e)) e.preventDefault(); });
  document.addEventListener('wheel', (e) => {
    if (e.ctrlKey || !over(e) || Math.abs(e.deltaX) <= Math.abs(e.deltaY) * 1.2) return; e.preventDefault(); // or the browser goes back a page
    if (e.timeStamp - last > 160) { slid = 0; spent = false; } last = e.timeStamp; slid += e.deltaX * (e.deltaMode === 1 ? 33 : 1); if (!spent && Math.abs(slid) > 50 && ready()) { spent = true; turn(slid > 0 ? 1 : -1); } // one swipe, one page, however long it coasts
  }, { passive: false });
  document.addEventListener('keydown', (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d && !e.metaKey && !e.ctrlKey && !e.altKey && !/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) && ready() && turn(d) !== false) e.preventDefault(); });
};
