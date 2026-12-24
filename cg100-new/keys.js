// Draws the keys in the positions measured from photos of a real one, then starts the calculator.
(function () {
  const { press, render } = window.CGU;
  const box = document.getElementById('keys');
  const SAY = { '→k': 'Right', '←': 'Left', '↑': 'Up', '↓': 'Down', Prev: 'Previous tab', Next: 'Next tab', x: 'x, theta, T, Y', frac: 'Fraction', exp: 'e to the power', '√': 'Square root', '^': 'Power', 'x²': 'Squared', DEL: 'Delete', Back: 'Back', PageUp: 'Page up', PageDown: 'Page down' };
  // Measured from photos in a frame 432 wide, scaled to the case (417 by 888), the same numbers as tools/cg100-render/keys.json.
  const K = 417 / 432,
    X = (x) => (x + 7.5) * K,
    Y = (y) => (y + 45) * K;
  const SMALL = [53, 115.2, 177.5, 239.7, 302, 364.2].map(X),
    BIG = [58, 133.3, 208.5, 283.7, 358.9].map(X);
  const rows = [
    [353.4, SMALL, 18.4, ['ON', 'HOME', 'Prev', '↑', 'Next']],
    [405.6, SMALL, 18.4, ['SETTINGS', 'Back', '←', 'OK', '→k']],
    [467.9, SMALL, 18.9, ['SHIFT', 'ALPHA', 'VARIABLE', '↓', 'CATALOG', 'TOOLS']],
    [520, SMALL, 18.9, ['x', 'frac', '√', '^', 'x²', 'exp']],
    [572.2, SMALL, 18.9, [',', 'sin', 'cos', 'tan', '(', ')']],
    [629.5, BIG, 24, ['7', '8', '9', 'DEL', 'AC']],
    [691.9, BIG, 24, ['4', '5', '6', '×', '÷']],
    [754.2, BIG, 24, ['1', '2', '3', '+', '−']],
    [816.6, BIG, 24, ['0', '.', '×10', 'FORMAT', 'EXE']],
  ];
  const button = (k, x, y, w, h, round, name) => `<button data-k="${k}" aria-label="${SAY[k] || k}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:${round}">${name}</button>`;
  let html = '';
  for (const [y, xs, r, keys] of rows)
    keys.forEach((k, i) => {
      const rad = K * (k === 'OK' ? 21.3 : k === '↓' ? 18.4 : r);
      html += button(k, xs[i] - rad, Y(k === '↓' ? 457.9 : y) - rad, rad * 2, rad * 2, '50%', k.replace('→k', '→'));
    });
  // the page up and down rocker is one tall key
  html += button('PageUp', X(364.5) - 19.2, Y(379.5) - 44.1, 38.4, 44.1, '19.2px 19.2px 0 0', '︽') + button('PageDown', X(364.5) - 19.2, Y(379.5), 38.4, 44.1, '0 0 19.2px 19.2px', '︾');
  box.innerHTML = html;
  // The body and its labels are a picture of a 3D model. A second picture, with every key pushed in, shows through the key being pressed.
  // The plain buttons only show if the pictures do not load.
  for (const b of box.querySelectorAll('button')) {
    b.style.setProperty('--px', -(parseFloat(b.style.left) + 36) + 'px');
    b.style.setProperty('--py', -(parseFloat(b.style.top) + 36) + 'px');
  }
  const pics = ['up', 'down'].map((n) => Object.assign(new Image(), { src: `body-${n}.webp` }));
  Promise.all(pics.map((i) => i.decode())).then(() => document.getElementById('case').classList.add('photo'), () => {});
  // hold an arrow or delete to repeat it
  let timer;
  const stop = () => clearTimeout(timer);
  box.addEventListener('pointerdown', (ev) => {
    const k = ev.target.closest('button')?.dataset.k;
    if (!k || ev.button) return;
    ev.preventDefault();
    press(k);
    stop();
    if (['↑', '↓', '←', '→k', 'DEL'].includes(k)) {
      const again = () => (press(k), (timer = setTimeout(again, 70)));
      timer = setTimeout(again, 420);
    }
  });
  for (const e of ['pointerup', 'pointercancel', 'pointerleave']) window.addEventListener(e, stop);
  box.addEventListener('click', (ev) => {
    // pointer presses are handled above. This is for a screen reader or the space bar.
    const k = ev.detail === 0 && ev.target.closest('button')?.dataset.k;
    if (k) press(k);
  });
  const fit = document.getElementById('fit'),
    body = document.getElementById('case');
  function size() {
    const on = (c) => document.body.classList.contains(c),
      wide = innerWidth > 860;
    // the practice panel sits beside the calculator, or above it on a phone
    const side = on('with') && wide ? 420 : 0,
      above = on('task') && !wide ? document.getElementById('practice').offsetHeight : !wide && location.hash !== '#paper' ? 44 : 0,
      edge = wide ? 40 : 20;
    const across = (innerWidth - edge - side) / 417;
    const s = on('big') ? Math.min(across, 2) : Math.min(across, (innerHeight - edge - above) / 888, 1.6);
    body.style.transform = `scale(${s})`;
    fit.style.width = 417 * s + 'px';
    fit.style.height = 888 * s + 'px';
  }
  addEventListener('resize', size);
  size();
  render();
  document.fonts?.ready.then(render);
})();
