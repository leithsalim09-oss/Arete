// Draws the keys in the positions measured from a picture of the real front, then starts the calculator.
(function () {
  const { press, render } = window.CGU;
  const box = document.getElementById('keys');
  const svg = (d, w = 20, extra = '') => `<svg viewBox="0 0 24 24" width="${w}" height="${w}"><path d="${d}" ${extra}/></svg>`;
  const sq = 'fill="currentColor" stroke="none"';
  const face = {
    ON: '<span style="font-size:22px">ON</span>',
    HOME: svg('M3.5 12L12 4l8.5 8M5 10.500V20h14v-9.5', 25),
    Prev: svg('M4 4v16M22 12H9M14.5 6L8.5 12l6 6', 24),
    Next: svg('M20 4v16M2 12h13M9.5 6l6 6-6 6', 24),
    '↑': svg('M6 17l6-10 6 10', 23, 'stroke-width="3"'), '↓': svg('M6 7l6 10 6-10', 23, 'stroke-width="3"'),
    '←': svg('M18 5.500L6 12l12 6.5', 23, 'stroke-width="3"'), '→k': svg('M6 5.500L18 12 6 18.5', 23, 'stroke-width="3"'),
    SETTINGS: svg('M1 5h22M1 12h22M1 19h22M16 2v6M7 9v6M16 16v6', 25, 'stroke-width="2.7"'),
    Back: svg('M9 4L3.5 9.5 9 15M4 9.500h11a5 5 0 0 1 0 10H6', 25, 'stroke-width="2.8"'),
    OK: '<span style="font-size:22px;font-weight:600">OK</span>',
    SHIFT: '<svg viewBox="0 0 24 24" width="24" height="24"><path d="M12 2l8 9h-5v11H9V11H4z" fill="currentColor" stroke="none"/></svg>',
    ALPHA: '<span style="font-size:15px;font-weight:700">ALPHA</span>',
    VARIABLE: '<svg viewBox="0 0 30 20" width="31" height="20"><path d="M12 10H1.500M5.5 6l-4 4 4 4M12.5 2H28v16H12.5" stroke-width="1.5"/><text x="20" y="15" font-family="Georgia,serif" font-style="italic" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">x</text></svg>',
    CATALOG: svg('M12 6.500L2 4v14l10 2.500L22 18V4zM12 6.500v14', 27, 'stroke-width="1.8"'),
    TOOLS: '<svg viewBox="0 0 30 10" width="28" height="10"><g stroke-width="2"><circle cx="5" cy="5" r="3"/><circle cx="15" cy="5" r="3"/><circle cx="25" cy="5" r="3"/></g></svg>',
    x: '<span style="line-height:15px;font-size:13px;font-weight:700;text-align:center;font-weight:600"><i style="font:italic 700 24px/13px Georgia,serif">x</i><br>θ,T,Y</span>',
    frac: `<svg viewBox="0 0 24 24" width="24" height="24"><path d="M6.5 3h11v6h-11z" ${sq}/><path d="M2.5 12h19M7 15.500h10V21H7z" stroke-width="1.9"/></svg>`,
    '√': `<svg viewBox="0 0 24 24" width="25" height="25"><path d="M1.5 13l3-1.500L8.5 20l4-15.500H22" stroke-width="2"/><path d="M12.5 9.500h8V19h-8z" ${sq}/></svg>`,
    '^': `<svg viewBox="0 0 24 24" width="25" height="25"><path d="M2 9h12v12H2z" ${sq}/><path d="M16.5 2.500h5v5.500h-5z" stroke-width="1.5"/></svg>`,
    'x²': `<svg viewBox="0 0 24 24" width="25" height="25"><path d="M1 9h12v12H1z" ${sq}/><text x="19" y="12" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">2</text></svg>`,
    exp: `<svg viewBox="0 0 26 24" width="27" height="25"><text x="7" y="20" font-family="Georgia,serif" font-style="italic" font-size="20" text-anchor="middle" fill="currentColor" stroke="none">e</text><path d="M15 4h9v10h-9z" ${sq}/></svg>`,
    DEL: `<svg viewBox="0 0 32 22" width="31" height="22"><path d="M1 11L10 1h21v20H10z" ${sq}/><path d="M14.5 6.500l9 9M23.5 6.500l-9 9" stroke="#cbcbca" stroke-width="2.8"/></svg>`,
    AC: '<span style="font-size:28px">AC</span>', EXE: '<span style="font-size:23px">EXE</span>',
    '×10': `<span style="font-size:24px;display:flex;letter-spacing:-.8px">×10<svg viewBox="0 0 8 8" width="7" height="7"><path d="M0 0h8v8H0z" ${sq}/></svg></span>`,
    FORMAT: '<svg viewBox="0 0 48 44" width="47" height="43"><text x="24" y="27.5" font-size="14.5" font-weight="700" text-anchor="middle" fill="currentColor" stroke="none">FORMAT</text><path d="M12 11Q23 2 35 10M36 4.500V11h-6.500M36 33Q25 42 13 34M12 39.500V33h6.5" stroke-width="1.5"/></svg>',
    '+': svg('M12 2v20M2 12h20', 24, 'stroke-width="3.5"'), '−': svg('M2 12h20', 24, 'stroke-width="3.5"'),
    '×': svg('M4.5 4.500l15 15M19.5 4.500l-15 15', 24, 'stroke-width="3.6"'), '÷': `<svg viewBox="0 0 24 24" width="24" height="24"><path d="M1 12h22" stroke-width="3.4"/><circle cx="12" cy="4" r="2.6" ${sq}/><circle cx="12" cy="20" r="2.6" ${sq}/></svg>`,
  };
  const SAY = { '→k': 'Right', '←': 'Left', '↑': 'Up', '↓': 'Down', Prev: 'Previous tab', Next: 'Next tab', frac: 'Fraction', exp: 'e to the power', '√': 'Square root', '^': 'Power', 'x²': 'Squared', DEL: 'Delete', Back: 'Back', PageUp: 'Page up', PageDown: 'Page down' };
  // Centres and radii on a case 417 wide and 888 tall: 88 mm by 187.5 mm, measured from photos of a real one.
  const TOP = [53.5, 115.5, 177.5, 239.5, 301.5, 363.5],
    BIG = [53.5, 131, 208.5, 286, 363.5];
  const mini = {
    mixed: `<svg viewBox="0 0 22 16" width="17" height="12"><path d="M1 6h5v5H1zM10 1h8v4h-8z" ${sq}/><path d="M7.5 8h13M10.5 10.500h7v4h-7z"/></svg>`,
    root: `<svg viewBox="0 0 18 16" width="14" height="12"><path d="M1 1h4v4H1z" ${sq}/><path d="M3 9l2-1 3 6L11 3h7M12 6.500h4.500V13H12z"/></svg>`,
    logb: `<span style="display:flex;align-items:flex-end">log<svg viewBox="0 0 12 12" width="10" height="10"><path d="M0 6h4v5H0z" ${sq}/><path d="M6.5 1h4v8h-4z"/></svg></span>`,
    clip: '<svg viewBox="0 0 18 18" width="17" height="17"><path d="M2 5V2h3M8 2h3M14 2h2v3M2 8v3M2 14v2h3" /><path d="M7 7l9 4-4 1.500L10.5 16z" fill="currentColor"/></svg>',
    paste: '<svg viewBox="0 0 18 18" width="16" height="16"><path d="M2 1h9v12H2z"/><path d="M6 5h10v12H6z" fill="currentColor"/></svg>',
    cam: '<svg viewBox="0 0 18 18" width="17" height="17"><path d="M1 5V1h4M13 1h4v4M17 13v4h-4M5 17H1v-4M4 6h2l1-1.500h4L12 6h2v7H4z"/><circle cx="9" cy="9.5" r="2"/></svg>',
    turn: '<svg viewBox="0 0 18 18" width="15" height="15"><path d="M15.5 7A7 7 0 0 0 3 5M3 1v4.500h4.500M2.5 11A7 7 0 0 0 15 13M15 17v-4.500h-4.5"/></svg>',
  };
  const rows = [
    [361, TOP, 'dk', 18, ['ON', 'HOME', 'Prev', '↑', 'Next']],
    [409, TOP, 'dk', 18, ['SETTINGS', 'Back', '←', 'OK', '→k']],
    [468, TOP, 'lt', 19.5, ['SHIFT', 'ALPHA', 'VARIABLE', '↓', 'CATALOG', 'TOOLS']],
    [522, TOP, 'lt', 19.5, [['x', '<span style="font-size:16px">→</span>', 'A'], ['frac', mini.mixed, 'B'], ['√', mini.root, 'C'], ['^', mini.logb, 'D'], ['x²', 'log', 'E'], ['exp', 'ln', 'F']]],
    [574, TOP, 'lt', 19.5, [[',', ':', 'G'], ['sin', 'sin⁻¹', 'H'], ['cos', 'cos⁻¹', 'I'], ['tan', 'tan⁻¹', 'J'], ['(', '=', 'K'], [')', '', 'L']]],
    [629, BIG, 'lt', 25.5, [['7', '<i style="font-family:Georgia">π</i>', 'M'], ['8', '∠', 'N'], ['9', '<i style="font-family:Georgia">i</i>', 'O'], ['DEL', 'INS', ''], ['AC', 'OFF', '']]],
    [692, BIG, 'lt', 25.5, [['4', '[', 'P'], ['5', ']', 'Q'], ['6', '', 'R'], ['×', '', 'S'], ['÷', '', 'T']]],
    [754, BIG, 'lt', 25.5, [['1', 'r', 'U'], ['2', 'θ', 'V'], ['3', '', 'W'], ['+', '°′″', 'X'], ['−', '(−)', 'Y']]],
    [816, BIG, 'lt', 25.5, [['0', mini.clip, 'Z'], ['.', mini.paste, '␣'], ['×10', mini.cam, '”'], ['FORMAT', mini.turn, 'Ans'], ['EXE', '≈', '']]],
  ];
  const tops = { HOME: 'HOME', SETTINGS: 'SETTINGS', SHIFT: 'SHIFT', ALPHA: '<span style="border:1px solid;padding:0 2px;border-radius:1px">A</span>-LOCK', VARIABLE: 'VARIABLE', CATALOG: 'CATALOG', TOOLS: 'TOOLS' };
  let html = '';
  const [cx, cy] = [239.5, 409];
  html += `<div class="cross" style="left:${cx - 9}px;top:${cy - 60}px;width:18px;height:120px"></div><div class="cross" style="left:${cx - 70}px;top:${cy - 9}px;width:140px;height:18px"></div>`;
  for (const [y, xs, look, r, keys] of rows)
    keys.forEach((spec, i) => {
      const [k, green, orange] = Array.isArray(spec) ? spec : [spec];
      const pad = ['↑', '↓', '←', '→k', 'OK'].includes(k);
      const [px, py] = [xs[i], k === '↓' ? 458 : y];
      const rad = pad ? 18.5 : r;
      const cls = pad ? 'pad' : k === 'SHIFT' ? 'sf' : k === 'ALPHA' ? 'af' : look;
      const size = /^\d$/.test(k) ? 34 : k === '.' ? 38 : k === ',' ? 30 : k.length === 3 ? 19 : 23;
      html += `<button data-k="${k}" class="${cls}" data-r="${rad}" aria-label="${SAY[k] || k}" style="left:${px - rad}px;top:${py - rad}px;width:${rad * 2}px;height:${rad * 2}px;font-size:${size}px"><span style="display:grid;place-items:center;zoom:${r > 20 ? 0.93 : pad || cls === 'dk' ? 0.86 : 0.88}">${face[k] || k}</span></button>`;
      if (tops[k]) html += `<span class="lab ${['SHIFT', 'ALPHA'].includes(k) ? 'g cap' : ''}" style="left:${px}px;top:${py - rad - 13}px;transform:translateX(-50%)">${tops[k]}</span>`;
      if (green === 'OFF') html += `<span class="lab off" style="right:${417 - px + 20}px;top:${py - rad - 6}px">OFF</span>`;
      else if (green) html += `<span class="lab g" style="right:${417 - px + (r > 20 ? 21 : /^(cos|sin|tan|√|frac|x²|\^)$/.test(k) ? 1 : 12)}px;top:${py - rad - (r > 20 ? 7 : y === 574 ? 13.5 : 15.5)}px;${r > 20 && i === 0 ? `right:auto;left:${px - 34}px` : ''}">${green}</span>`;
      if (orange) html += `<span class="lab a" style="left:${px + (r > 20 ? 22 : 15)}px;top:${py - rad - (r > 20 ? 7 : 14)}px">${orange}</span>`;
    });
  // the page up and down rocker is one tall key
  const [rx, ry] = [363.5, 386];
  html += `<button data-k="PageUp" class="dk" aria-label="Page up" style="left:${rx - 19.5}px;top:${ry - 46}px;width:39px;height:46px;border-radius:19.5px 19.5px 0 0">${svg('M4 12l8-7 8 7M4 20l8-7 8 7', 27, 'stroke-width="2.7"')}</button>
    <button data-k="PageDown" class="dk" aria-label="Page down" style="left:${rx - 19.5}px;top:${ry}px;width:39px;height:46px;border-radius:0 0 19.5px 19.5px;box-shadow:0 1.6px 0 .8px #1b1c1d,1.6px 0 0 #1b1c1d,-1.6px 0 0 #1b1c1d">${svg('M4 4l8 7 8-7M4 12l8 7 8-7', 27, 'stroke-width="2.7"')}</button>`;
  box.innerHTML = html;
  // The body is a picture of a 3D model. A second picture, with every key pushed in, shows through the key being pressed.
  // The drawn keys above stay as its labels' source, and as a fallback if the pictures do not load.
  if (!location.hash.includes('plain')) {
    for (const b of box.querySelectorAll('button')) {
      b.style.setProperty('--px', -(parseFloat(b.style.left) + 36) + 'px');
      b.style.setProperty('--py', -(parseFloat(b.style.top) + 36) + 'px');
    }
    const pics = ['up', 'down'].map((n) => Object.assign(new Image(), { src: `body-${n}.webp` }));
    Promise.all(pics.map((i) => i.decode())).then(() => document.getElementById('case').classList.add('photo'), () => {});
  }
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
