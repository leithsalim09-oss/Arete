/* The Race sim as a racing simulator (sim/index.html), in a frame over the app, like Space. It sits a normal paper: sim/app.js starts,
   keeps and hands in the same paper as papers.js, so ratings, grades, history and Space all work the same. The frame is made when the
   page opens and thrown away when it closes, so the 3D drive only runs while it is on the screen. */
(function () {
  const A = window.A, V = A.v4, KEY = 'papers', KEYS = [KEY, 'papers/results']; // the simulator, and Papers and results inside it
  let frame = null;
  const here = () => KEYS.includes(A.parseRoute().key);
  // opened from a folder (file://) the browser keeps the frame and the app apart, so there is only the ordinary paper
  V.canSim = location.protocol !== 'file:';
  // where a paper in progress is carried on
  V.paperHash = (p) => (p.sim && V.canSim ? '#/papers' : p.phase === 'mark' ? '#/papers/mark' : '#/papers/sit');
  KEYS.forEach((k) => { A.routes[k] = {
    render: () => '<div class="bg"></div>',
    mount() {
      if (!V.canSim) { location.replace('#/papers/list'); return; } if (frame) { try { frame.contentWindow.RACE.show(); } catch (e) { /* still loading: it looks at the address itself */ } return; }
      frame = document.createElement('iframe'); frame.id = 'sim'; frame.title = 'Race sim'; frame.src = 'sim/index.html'; document.body.append(frame); frame.focus();
    }
  }; });
  const shell = A.shell;
  A.shell = (name, inner) => { if (frame && !here()) { try { frame.contentWindow.RACE.leave(); } catch (e) { /* it never finished loading */ } frame.remove(); frame = null; } return shell(name, inner); };
  // a sync waits while the pen is down here too (space.js)
  const pen = A.penDown;
  A.penDown = () => { try { if (frame && frame.contentWindow.WIN.writing) return true; } catch (e) { /* still loading */ } return pen(); };
  A.routes['papers/sim'] = { render: () => { setTimeout(() => location.replace('#/papers'), 0); return ''; } }; // where it was at first
})();
