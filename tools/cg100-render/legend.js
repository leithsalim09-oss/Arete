// node legend.js outdir: draws the printed labels as faces.png (on the keys) and labels.png (on the case).
// Every position and size was measured from straightened photos of a real fx-CG100. The layout of the photos (FRAME in keys.json)
// is a little larger than the case, 417 by 888 pixels, and is scaled down to it at the end.
const { chromium } = require('playwright');
const { readFileSync } = require('fs');
const path = require('path');
const font = (name, file) => `@font-face{font-family:${name};src:url(data:font/woff2;base64,${readFileSync(path.join(__dirname, file)).toString('base64')})}`;

function draw() {
  const { SMALL, BIG } = KEYS;
  const INK = '#3f3f47', PALE = '#c3c5cb', TEAL = '#62d8c9', GOLD = '#dba03f', WHITE = '#dfe0e6';
  const LOGO = 'M18.5 5.9h-5.1c0-1.6-.9-2.3-2.9-2.3h-2c-2.4 0-3.3.9-3.3 3.2v2.4c0 2.3.9 3.2 3.3 3.2h2c2 0 2.9-.7 2.9-2.3h5.1c0 4-2.3 5.9-7 5.9h-4.4C2.2 16 0 13.9 0 9.4V6.6C0 2.1 2.2 0 7.1 0h4.4c4.7 0 7 1.9 7 5.9z' +
    'M27.1 0h6.3L41 16h-5.6l-1.3-2.9h-8.1L24.8 16H19.4zM30.1 4l-2.5 5.7h5.1z' +
    'M57.2 5.1h-4.9c-.1-1.3-.8-1.7-2.6-1.7h-1.4c-1.7 0-2.3.3-2.3 1.2s.5 1.1 2.3 1.2l3.6.3c4.5.4 6.3 1.7 6.3 4.8c0 3.7-2 5.1-6.8 5.1h-3.6c-4.8 0-6.7-1.4-6.9-5.3h5c.1 1.4.8 1.9 2.6 1.9h1.9c1.9 0 2.6-.4 2.6-1.4s-.6-1.3-2.4-1.4l-3.5-.3c-4.6-.4-6.4-1.7-6.4-4.8C40.7 1.3 42.7 0 47.3 0h3.5c4.5 0 6.3 1.3 6.4 5.1z' +
    'M59.9 0h5.1v16h-5.1zM74.5 0h4.2c4.9 0 7.1 2.1 7.1 6.6v2.8c0 4.5-2.2 6.6-7.1 6.6h-4.2c-4.9 0-7.1-2.1-7.1-6.6V6.6C67.4 2.1 69.6 0 74.5 0zM75.8 3.6c-2.3 0-3.2.9-3.2 3.2v2.4c0 2.3.9 3.2 3.2 3.2h1.6c2.3 0 3.2-.9 3.2-3.2V6.8c0-2.3-.9-3.2-3.2-3.2z';
  const faces = [], labels = [];
  const cv = document.createElement('canvas').getContext('2d');
  // text squeezed so that its ink fills a box w by h (either may be left out) with its centre at x, y
  const text = (s, x, y, w, h, fam, fill, slant = 0) => {
    cv.font = `100px ${fam}`;
    const m = cv.measureText(s),
      iw = m.actualBoundingBoxRight + m.actualBoundingBoxLeft,
      ih = m.actualBoundingBoxAscent + m.actualBoundingBoxDescent;
    const sx = w ? w / iw : h / ih,
      sy = h ? h / ih : sx;
    const cx = (m.actualBoundingBoxRight - m.actualBoundingBoxLeft) / 2,
      cy = (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2;
    return `<text transform="translate(${x} ${y}) scale(${sx} ${sy}) skewX(${-slant}) translate(${-cx} ${cy})" font-size="100" style="font-family:${fam}" fill="${fill}">${s}</text>`;
  };
  const C = 'Cond', D = 'Din';
  // drawn shapes: d is a path round 0,0
  const line = (x, y, d, w, c, more = '') => `<path transform="translate(${x} ${y})" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-miterlimit="6" ${more}/>`;
  const solid = (x, y, d, c) => `<path transform="translate(${x} ${y})" d="${d}" fill="${c}"/>`;
  const box = (x, y, w, h) => `M${x} ${y}h${w}v${h}h${-w}z`;
  const theta = (x, y, w, h, t, c) => line(x, y, `M${-w / 2} 0A${w / 2} ${h / 2} 0 1 0 ${w / 2} 0A${w / 2} ${h / 2} 0 1 0 ${-w / 2} 0ZM${-w / 2} 0H${w / 2}`, t, c);
  const italicX = (x, y, w, h, c) => `<g transform="translate(${x} ${y}) scale(${w / 13} ${h / 12})" fill="none" stroke="${c}" stroke-linecap="round"><path d="M-2.6 -5.2C.2 -5.6 .4 5.2 2.8 5.2" stroke-width="2.3"/><path d="M-5.6 -3.4C-5 -5.2 -3.6 -5.6 -2.6 -5.2M2.8 5.2C4.3 5.3 5.3 4.3 5.9 3M5.2 -4.9C3.3 -5.6 -2.5 5.7 -5.2 4.9" stroke-width="1.15"/><circle cx="5.2" cy="-4.5" r=".9" fill="${c}" stroke="none"/><circle cx="-5.2" cy="4.5" r=".9" fill="${c}" stroke="none"/></g>`;

  // ---------- keys ----------
  const [a, b, c, d, e, f] = SMALL.x, [r1, r2, r3, r4, r5] = SMALL.y, down = SMALL.down;
  const g = (s) => faces.push(s);
  g(text('ON', a, r1, 20.5, 13.8, C, PALE));
  g(line(b, r1, 'M-9.8 -.6L0 -8.3L9.8 -.6M-7.3 -2.3V7.2H7.3V-2.3', 2.6, PALE));
  g(line(c, r1, 'M-7.4 -7.3V7.3M9 0H-3.6M2.6 -6L-3.6 0L2.6 6', 2.6, PALE));
  g(line(e, r1, 'M7.4 -7.3V7.3M-9 0H3.6M-2.6 -6L3.6 0L-2.6 6', 2.6, PALE));
  g(line(d, r1, 'M-6.4 5L0 -5L6.4 5', 3, PALE));
  g(line(d, down, 'M-6.4 -5L0 5L6.4 -5', 3, PALE));
  g(line(c, r2, 'M6 -6.2L-5.2 0L6 6.2', 3, PALE));
  g(line(e, r2, 'M-6 -6.2L5.2 0L-6 6.2', 3, PALE));
  g(text('OK', d, r2, 24, 14.2, C, PALE));
  g(line(a, r2, 'M-10.3 -6.2H10.3M-10.3 0H10.3M-10.3 6.2H10.3', 2.5, PALE) + line(a, r2, 'M4 -9V-3.4M-3.5 -2.8V2.8M4.5 3.4V9', 3.2, PALE));
  g(line(b, r2, 'M-3.4 -8L-8.6 -3.6L-3.4 .8M-8 -3.6H3.8A4.6 4.6 0 0 1 3.8 5.8H-7.2', 2.6, PALE));
  const [rx, ry] = KEYS.rocker;
  for (const [y, s] of [[-29.5, -1], [-20.5, -1], [20.5, 1], [29.5, 1]]) g(line(rx, ry + y, `M-9.3 ${-3.6 * s}L0 ${3.6 * s}L9.3 ${-3.6 * s}`, 2.7, PALE));
  g(line(a, r3, 'M0 -9.6L7.4 -1.2H3.4V9.6H-3.4V-1.2H-7.4Z', 1.1, '#2a9c90', 'opacity=".75"') + solid(a, r3, 'M0 -9.6L7.4 -1.2H3.4V9.6H-3.4V-1.2H-7.4Z', '#35b3a430'));
  g(text('ALPHA', b, r3 + 0.6, 27.4, 8.8, C, '#33200a'));
  g(line(c, r3 + 0.6, 'M-5.4 .5H-14.6M-11 -3.3L-14.6 .5L-11 4.3M-4.7 -3.6V-6.8H10.3V7H-4.7V4', 1.6, INK) + italicX(c + 3.2, r3 + 0.8, 8.6, 7.8, INK));
  g(line(e, r3 + 1, 'M0 -4.3C-2.8 -6.6 -6.5 -6.7 -10 -5.7V5C-6.5 4 -2.8 4.2 0 6.7C2.8 4.2 6.5 4 10 5V-5.7C6.5 -6.7 2.8 -6.6 0 -4.3ZM0 -4.3V6.7', 1.7, INK, 'stroke-linejoin="round"'));
  for (const q of [-9.3, 0, 9.3]) g(`<circle cx="${f + q}" cy="${r3}" r="2.7" fill="none" stroke="${INK}" stroke-width="1.5"/>`);
  g(italicX(a, r4 - 6.5, 12.6, 11.6, INK) + theta(a - 9, r4 + 7, 5, 7.4, 1.5, INK) + text(',T,Y', a + 3.4, r4 + 8, 16, 9.6, D, INK));
  g(solid(b, r4, box(-5.7, -7, 11.4, 4.7), INK) + line(b, r4, 'M-8.7 .6H8.7M-4.9 4.2H4.9V8.4H-4.9Z', 1.7, INK));
  g(line(c, r4, 'M-9.6 1.8L-7.6 .6L-5 7L-.6 -5.6H8.8', 1.9, INK) + solid(c, r4, box(1, -.3, 8.2, 7.8), INK));
  g(solid(d, r4, box(-9.6, -.6, 11.4, 10), INK) + line(d, r4, box(4.9, -5.8, 4.3, 4.7), 1.5, INK));
  g(solid(e, r4, box(-8.6, -.6, 11.4, 10), INK) + text('2', e + 7.7, r4 - 3, null, 8.6, D, INK));
  g(text('e', f - 5.6, r4 + 1.8, 10, 9.8, 'Ital', INK) + solid(f, r4, box(3, -6, 9.2, 9), INK));
  g(solid(a, r5, 'M-1.9 9.3A2.1 2.1 0 1 1 1.7 8.3C1.7 10.6 .6 12.4 -1.3 13.2L-1.9 12.3C-1 11.7 -.5 11 -.4 10.5A2.1 2.1 0 0 1 -1.9 9.3Z', INK));
  g(text('sin', b, r5 + 0.2, 17.6, 14.6, C, INK) + text('cos', c, r5 + 1, 21.2, 10.8, C, INK) + text('tan', d, r5 + 0.2, 20.8, 13.2, C, INK));
  g(line(e, r5, 'M3.2 -7.8Q-2 0 3.2 7.8', 2.2, INK) + line(f, r5, 'M-2.3 -7.8Q3 0 -2.3 7.8', 2.2, INK));

  // digits: one even stroke, straight slanted stems on 4, 6, 7 and 9
  const DIGIT = {
    0: 'M-5.35 -4.2A5.35 5.35 0 0 1 5.35 -4.2V4.2A5.35 5.35 0 0 1 -5.35 4.2Z',
    1: 'M-4.3 -8.5H-1.8L1.3 -9.4V10.8',
    2: 'M-5.8 -4.7C-5.7 -7.8 -3.3 -9.4 -.2 -9.4C3.2 -9.4 5.6 -7.5 5.6 -4.6C5.6 -2.5 4.6 -1.1 2.9 .7L-5.3 9.35H7',
    3: 'M-5.4 -5.5C-4.9 -8 -2.8 -9.4 -.2 -9.4C2.9 -9.4 5.2 -7.7 5.2 -5C5.2 -2.3 3.1 -.8 .2 -.8H-1.7M.2 -.8C3.7 -.8 6 1.3 6 4.3C6 7.5 3.5 9.4 0 9.4C-3.2 9.4 -5.6 7.8 -6 4.9',
    4: 'M2.3 -10.8L-6.6 5.5H8.2M3.7 -.8V10.8',
    5: 'M6 -9.35H-4L-4.9 -.7C-3.5 -2.1 -1.9 -2.9 .1 -2.9C3.6 -2.9 6 -.4 6 3.2C6 6.9 3.5 9.4 0 9.4C-3 9.4 -5.3 8 -6.1 5.5',
    6: 'M3.5 -10.9L-4.9 -.15M-6.05 3.35A6.05 6.05 0 1 0 6.05 3.35A6.05 6.05 0 1 0 -6.05 3.35Z',
    7: 'M-6.9 -9.35H5.7L-2.7 10.8',
    8: 'M-4.9 -5A4.9 4.4 0 1 0 4.9 -5A4.9 4.4 0 1 0 -4.9 -5ZM-6.05 4.3A6.05 5.15 0 1 0 6.05 4.3A6.05 5.15 0 1 0 -6.05 4.3Z',
  };
  const [q1, q2, q3, q4, q5] = BIG.x, [t1, t2, t3, t4] = BIG.y;
  const digit = (n, x, y) => g(n === 9 ? `<g transform="rotate(180 ${x} ${y})">${line(x, y, DIGIT[6], 2.75, INK)}</g>` : line(x, y, DIGIT[n], 2.75, INK));
  [[7, q1, t1], [8, q2, t1], [9, q3, t1], [4, q1, t2], [5, q2, t2], [6, q3, t2], [1, q1, t3], [2, q2, t3], [3, q3, t3], [0, q1, t4]].forEach((p) => digit(...p));
  g(solid(q4, t1, 'M-16.2 0L-7.4 -9.6H12.6V9.6H-7.4Z', INK) + line(q4 + 1.2, t1, 'M-5 -5L5 5M5 -5L-5 5', 3, '#dfe0e4'));
  g(text('AC', q5, t1 + 0.6, 27, 19, C, INK) + text('EXE', q5, t4 + 0.6, 30, 17, C, INK));
  g(line(q4, t2, 'M-7 -7L7 7M7 -7L-7 7', 3.5, INK) + line(q5, t2, 'M-10 0H10', 3.2, INK) + solid(q5, t2, 'M-2.5 -7.4a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0 -5 0M-2.5 7.4a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0 -5 0', INK));
  g(line(q4, t3, 'M-10 0H10M0 -10V10', 3.1, INK) + line(q5, t3, 'M-10 0H10', 3.2, INK));
  g(solid(q2, t4, 'M-2.6 12.8a2.6 2.6 0 1 0 5.2 0a2.6 2.6 0 1 0 -5.2 0', INK));
  g(line(q3 - 12, t4 + 6.6, 'M-4.9 -4.9L4.9 4.9M4.9 -4.9L-4.9 4.9', 2.4, INK) + text('10', q3 + 2.6, t4 + 2.9, 17, 17.6, C, INK) + solid(q3, t4, box(9.6, -13, 5.3, 5.3), INK));
  g(text('FORMAT', q4, t4 + 1.2, 37.5, 12, C, INK));
  g(line(q4, t4, 'M-11.5 -9.6Q0 -18.6 10.5 -10.4M11.5 11.6Q0 20.8 -10.5 12.4', 1.7, INK) + line(q4, t4, 'M11.6 -15.4V-9.6H5.4M-11.6 17.4V11.6H-5.4', 1.9, INK));

  // ---------- case ----------
  const p = (s) => labels.push(s);
  p(`<g transform="translate(37 9.3)" fill="#ececef"><path fill-rule="evenodd" d="${LOGO}"/></g>`);
  for (const [t, x, w] of [['fx-', 324, 17.8], ['CG', 344, 19.6], ['100', 369.8, 21]]) p(text(t, x, t === 'fx-' ? 16.6 : 16.8, w, t === 'fx-' ? 10.6 : 10.8, 'Sans', '#dcdde2'));
  // thin chamfered letters 12.4 tall; the A is a roof over a dot and the W has a dot between its peaks
  const wz = {
    C: 'M7 .7H3L.7 3V9.4L3 11.7H7', L: 'M.7 0V11.7H6.2', A: 'M.7 12.4V9.5L4.6 1L8.5 9.5V12.4', S: 'M6.7 .7H.7V5.8L6.3 6.7V11.7H.2',
    W: 'M.5 0L2.9 11.3L5.45 5.5L8 11.3L10.4 0', I: 'M.9 0V12.4', Z: 'M.2 .7H6.3V2.3L.7 10V11.7H6.9', G: 'M7.3 .7H3L.7 3V9.4L3 11.7H7.3V6.4H4.3',
  };
  const X0 = 252.9;
  [['C', 0], ['L', 11.5], ['A', 23], ['S', 37.6], ['S', 49.6], ['W', 61.5], ['I', 78.5], ['Z', 86.5], ['C', 105.2], ['G', 117.2]].forEach(([l, x]) => p(line(X0 + x, 286.8, wz[l], 1.45, '#d3d4d9', 'stroke-linejoin="round"')));
  for (const [x, y] of [[27.6, 9.2], [66.95, 1.6]]) p(`<circle cx="${X0 + x}" cy="${286.8 + y}" r=".95" fill="#d3d4d9"/>`);
  const cap = (s, x, y, w, col = WHITE) => p(text(s, x, y, w, 8.6, C, col));
  cap('HOME', b, r1 - 28.8, 24.5);
  cap('SETTINGS', a, r2 - 24.8, 44);
  cap('SHIFT', a, r3 - 25.1, 25.5, TEAL);
  cap('-LOCK', b + 7.2, r3 - 25.1, 27, TEAL);
  p(text('A', b - 14, r3 - 25.1, null, 8, C, TEAL) + line(b - 14, r3 - 25.1, box(-6, -5.8, 12, 11.6), 1.1, TEAL));
  cap('VARIABLE', c, r3 - 25.1, 42);
  cap('CATALOG', e, r3 - 25.1, 40);
  cap('TOOLS', f, r3 - 25.1, 28);
  const gold = (s, x, y) => p(text(s, x, y, null, s === 'Q' ? 9.2 : 7.9, D, GOLD));
  const teal = (s, x, y, w, h) => p(text(s, x, y, w, h, C, TEAL));
  const ys = r4 - 23.4, yt = r5 - 23;
  [...'ABCDEF'].forEach((l, i) => gold(l, SMALL.x[i] + 19.3, ys));
  [...'GHIJKL'].forEach((l, i) => gold(l, SMALL.x[i] + 19.3, yt));
  p(line(a - 19.6, ys, 'M-5.7 0H4.8M1.2 -3.7L5 0L1.2 3.7', 1.4, TEAL));
  p(solid(b - 22, ys, box(-10.2, -2.4, 5.9, 5), TEAL) + line(b - 22, ys, `M-2 0H9.8${box(.2, -4.9, 6.8, 2.7)}${box(.2, 2.4, 6.8, 2.9)}`, 1.2, TEAL));
  p(solid(c - 22, ys, box(-7.7, -5.4, 5.6, 4.6), TEAL) + line(c - 22, ys, `M-5 1.4L-3.6 .5L-1.6 5.3L1 -2.6H7.5${box(2, .3, 4.9, 4.6)}`, 1.2, TEAL));
  p(text('log', d - 25.6, ys + 0.9, 12.8, 9.8, C, TEAL) + solid(d - 20.2, ys, box(1.6, 0, 4, 4.3), TEAL) + line(d - 20.2, ys, box(7.3, -4.7, 4, 8.7), 1.2, TEAL));
  teal('log', e - 20.6, ys + 0.9, 13, 9.8);
  teal('ln', f - 18.2, ys, 8.4, 8);
  p(solid(a - 20.4, yt, 'M-1.7 -3a1.7 1.7 0 1 0 3.4 0a1.7 1.7 0 1 0 -3.4 0M-1.7 2.8a1.7 1.7 0 1 0 3.4 0a1.7 1.7 0 1 0 -3.4 0', TEAL));
  [['sin', b, 14.5], ['cos', c, 16.5], ['tan', d, 15.2]].forEach(([s, x, w]) => {
    teal(s, x - 22.2, yt + (s === 'cos' ? 1 : 0), w, s === 'cos' ? 7.2 : s === 'tan' ? 8.5 : 9.3);
    p(line(x - 14.8 + (w - 14.5) / 2, yt - 3, 'M.6 0H5.6', 1.3, TEAL) + line(x - 14.8 + (w - 14.5) / 2, yt - 3, 'M7 -1.7L8.9 -2.9V2.9', 1.3, TEAL));
  });
  p(line(e - 20.4, yt, 'M-4.8 -1.9H4.8M-4.8 2.1H4.8', 1.7, TEAL));
  const L = -22.5, R = 23.8, U = [t1 - 26, t2 - 26, t3 - 26.2, t4 - 27.4];
  [['MNO', U[0], [q1, q2, q3]], ['PQRST', U[1], BIG.x], ['UVWXY', U[2], BIG.x], ['Z', U[3], [q1]]].forEach(([s, y, xs]) => [...s].forEach((l, i) => gold(l, xs[i] + R, y)));
  p(line(q1 + L, U[0], 'M-4.2 -2.3C-3.6 -3.3 -2.9 -3.1 -1.5 -3.1H5M-.9 -3C-1.2 .4 -2 2.6 -3.2 3.7M2.5 -3C1.5 1.5 1.2 3.9 4 3', 1.8, TEAL));
  p(line(q2 + L, U[0], 'M3.2 -4L-4 3.3H5', 1.4, TEAL));
  p(text('i', q3 + L - 0.6, U[0], null, 9.6, 'Ital', TEAL));
  teal('INS', q4 + L, U[0], 16, 8.6);
  p(`<rect x="${q5 - 44}" y="${t1 - 38}" width="37.5" height="21" rx="6.5" fill="${TEAL}"/>` + text('OFF', q5 - 25.2, t1 - 28, 23, 10.8, D, '#1c4a45'));
  p(line(q1 + L, U[1], 'M1.5 -4.5H-1V4.5H1.5', 1.4, TEAL) + line(q2 + L, U[1], 'M-1.5 -4.5H1V4.5H-1.5', 1.4, TEAL));
  p(line(q1 + L, U[2], 'M-1.5 4.2V-2.9H2.5', 1.6, TEAL) + theta(q2 + L, U[2], 5, 8, 1.6, TEAL));
  p(line(q4 - 22, U[2], 'M-10.5 -1.6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0', 1.5, TEAL));
  for (const x of [-2.6, 2.9, 8.4]) p(solid(q4 - 22 + x, U[2], 'M-1.3 -1.7A1.5 1.5 0 1 1 1.3 -1.7C1.3 .2 .4 1.5 -1.1 2.3L-1.6 1.5C-.8 .9 -.4 .4 -.4 -.1A1.5 1.5 0 0 1 -1.3 -1.7Z', TEAL));
  p(line(q5 - 24.7, U[2], 'M-6 -4.7Q-9.4 0 -6 4.7M6 -4.7Q9.4 0 6 4.7M-3.4 0H3.4', 1.5, TEAL));
  p(line(q1 - 24, U[3], 'M-7.7 -3.4V-5A2.3 2.3 0 0 1 -5.4 -7.3H-3.9M-1.8 -7.3H1.6M3.7 -7.3H5.2A2.3 2.3 0 0 1 7.5 -5V-3.4M-7.7 -1.2V1.8M7.5 -1.2V.4M-7.7 4V5.4A2.3 2.3 0 0 0 -5.4 7.7H-3.9M-1.8 7.7H.6', 1.4, TEAL) + solid(q1 - 24, U[3], 'M.2 .3L8.8 3.9L5.2 5.2L3.9 8.8Z', TEAL));
  p(line(q2 - 24.6, U[3], 'M.6 5H-6.6V-6.3H4.6V-3.6', 1.5, TEAL) + solid(q2 - 24.6, U[3], `${box(-3.2, -7.9, 4.2, 3)}${box(-1.2, -4.2, 9, 11.6)}`, TEAL));
  p(line(q2 + 25, U[3] + 1, 'M-4.7 -2.3V2.2H4.7V-2.3', 1.4, GOLD));
  p(line(q3 - 23.4, U[3], 'M-7.5 -3.8V-7.3H-4M4 -7.3H7.5V-3.8M7.5 4V7.5H4M-4 7.5H-7.5V4', 1.4, TEAL) + `<path fill-rule="evenodd" transform="translate(${q3 - 23.4} ${U[3]})" d="M-5.3 -3.3H-3L-2 -4.9H2L3 -3.3H5.3V4.7H-5.3ZM-2.1 .7a2.1 2.1 0 1 0 4.2 0a2.1 2.1 0 1 0 -4.2 0" fill="${TEAL}"/>`);
  for (const x of [-2.3, 2.7]) p(solid(q3 + 24.8 + x * .78, U[3], 'M-1.2 -1.6A1.45 1.45 0 1 1 1.2 -1.6C1.2 .2 .4 1.5 -1 2.2L-1.5 1.5C-.8 .9 -.4 .4 -.4 -.1A1.45 1.45 0 0 1 -1.2 -1.6Z', GOLD));
  p(line(q4 - 24, U[3], 'M5.2 -2.8A5.7 5.7 0 0 0 -5.5 -1M-5.2 2.8A5.7 5.7 0 0 0 5.5 1', 1.5, TEAL) + line(q4 - 24, U[3], 'M5.7 -6.5V-2.3H1.5M-5.7 6.5V2.3H-1.5', 1.5, TEAL));
  p(text('Ans', q4 + 24.8, U[3], 18, 9.3, C, GOLD));
  p(line(q5 - 24.3, U[3], 'M-4.7 -1.3C-3 -3.9 -1.3 -3.3 0 -2.2S3.2 -.9 4.7 -3.2M-4.7 3.2C-3 .6 -1.3 1.2 0 2.3S3.2 3.6 4.7 1.3', 1.6, TEAL));
  const wrap = (l) => `<svg xmlns="http://www.w3.org/2000/svg" width="417" height="888" viewBox="${KEYS.FRAME.x} ${KEYS.FRAME.y} ${KEYS.FRAME.w} ${KEYS.FRAME.h}" style="position:absolute;inset:0">${l.join('')}</svg>`;
  window.show = (n) => (document.body.innerHTML = wrap(n === 'faces' ? faces : labels));
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 417, height: 888 }, deviceScaleFactor: 6 });
  await p.setContent(`<style>body{margin:0}${font('Cond', 'barlow-condensed-latin-600-normal.woff2')}${font('Din', 'barlow-latin-600-normal.woff2')}${font('Sans', 'arimo-latin-600-normal.woff2')}${font('Ital', 'stix-two-text-latin-600-italic.woff2')}</style>`);
  await p.evaluate(() => Promise.all(['Cond', 'Din', 'Sans', 'Ital'].map((f) => document.fonts.load(`100px ${f}`))));
  const keys = JSON.parse(readFileSync(path.join(__dirname, 'keys.json'), 'utf8'));
  await p.evaluate((k) => (window.KEYS = k), keys);
  await p.evaluate(`(${draw})()`);
  for (const n of ['faces', 'labels']) {
    await p.evaluate((n) => show(n), n);
    await p.screenshot({ path: `${process.argv[2]}/${n}.png`, omitBackground: true });
  }
  await b.close();
})();
