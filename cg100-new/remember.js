// Graph&Table keeps its functions, View Window and table range when the calculator is put away, as the real one does.
// Every calculator in Areté (home, papers, Space, Race sim) shares the one saved copy on this device.
(function () {
  const U = window.CGU,
    gt = window.CGA['Graph&Table'],
    practice = window.CGP.s,
    KEY = 'cg100-new-graph';
  const shot = () => JSON.stringify({
    open: U.app === gt, tab: gt.tab, type: gt.type, dom: gt.dom, w: gt.v.gr.w,
    lines: gt.lines.map((l) => ({ type: l.type, on: l.on, color: l.color, e: l.e.root, e2: l.e2.root })),
  });
  const blank = shot();
  let last = blank,
    practising = false;

  function load(start) {
    try {
      const o = JSON.parse(localStorage.getItem(KEY) || blank);
      gt.lines.forEach((l, i) => {
        const { type, on, color, e, e2 } = o.lines[i];
        Object.assign(l, { type, on, color });
        l.e.set(e);
        l.e2.set(e2);
      });
      Object.assign(gt, { type: o.type, dom: o.dom, sel: 0, edit: false, made: null });
      Object.assign(gt.v.gr.w, o.w);
      gt.publish();
      if (start && o.open) U.app = gt;
      if (U.app === gt) {
        U.stack = [];
        gt.tab = 0;
        if (o.tab) U.shield(() => U.tab(o.tab));
      } else gt.tab = o.tab;
    } catch (err) {
      /* nothing usable was saved */
    }
    last = shot();
  }

  function save() {
    // guided practice clears the graphs for its exercise, so Leith's own come back afterwards
    if (practice.skill !== null && practice.open) return (practising = true);
    if (practising) {
      practising = false;
      load();
      return U.render();
    }
    const now = shot();
    if (now === last) return;
    last = now;
    try {
      localStorage.setItem(KEY, now);
    } catch (err) {
      /* private window: graphs last until it closes */
    }
  }

  load(true);
  U.after = save;
  // dragging and zooming a graph repaint it without a full render
  addEventListener('pointerup', save);
  addEventListener('wheel', save, { passive: true });
  document.getElementById('practice').addEventListener('click', () => setTimeout(save));
  // another calculator on the page changed the graphs
  addEventListener('storage', (ev) => {
    if (ev.key !== KEY && ev.key !== null) return;
    if (practising) return;
    load();
    U.render();
  });
  U.render();
})();
