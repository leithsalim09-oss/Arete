// node legend.js outdir: draws the printed labels as faces.png (on the keys) and labels.png (on the case).
// Every position and size was measured from straightened photos of a real fx-CG100. Units are case pixels, 417 by 888.
const { chromium } = require('playwright');
const { readFileSync } = require('fs');
const path = require('path');
const font = (name, file) => `@font-face{font-family:${name};src:url(data:font/woff2;base64,${readFileSync(path.join(__dirname, file)).toString('base64')})}`;

function draw() {
  const { SMALL, BIG } = KEYS;
  const INK = '#3f3f47', PALE = '#c3c5cb', TEAL = '#62d8c9', GOLD = '#dba03f', WHITE = '#dfe0e6';
  const LOGO = 'M20.5 6.300h-5.700c-.3-1.7-1.7-2.6-4-2.6-3 0-4.9 1.9-4.9 5.300s1.9 5.3 4.9 5.300c2.4 0 3.8-1 4.1-2.900h5.700C20.1 15.7 16.5 18 10.7 18 4 18 0 14.7 0 9s4-9 10.7-9c5.9 0 9.3 2.3 9.8 6.300zM30.3.3h6.200l8 17.400h-6l-1.3-3.200h-8l-1.3 3.200h-5.800zm3 4.200l-2.5 6.300h5zM45.5 12h5.600c.2 1.6 1.6 2.4 4.3 2.4 2.3 0 3.5-.6 3.5-1.7 0-1.2-1-1.5-5-1.9-5.7-.6-7.9-2.1-7.9-5.400C46 1.9 49.2 0 55 0c6 0 9 1.9 9.2 5.600h-5.500c-.2-1.4-1.3-2-3.7-2-2.2 0-3.3.5-3.3 1.5 0 1.1 1 1.5 4.7 1.9 6 .7 8.3 2.2 8.3 5.5 0 3.7-3.2 5.5-9.3 5.5-6.3 0-9.7-2-9.9-6zM67.3.3h5.600v17.400h-5.600zM86.6 0C93.6 0 98 3.4 98 9s-4.4 9-11.4 9c-6.9 0-11.3-3.4-11.3-9s4.4-9 11.3-9zm0 3.800c-3.4 0-5.4 1.9-5.4 5.200s2 5.2 5.4 5.200c3.5 0 5.5-1.9 5.5-5.200s-2-5.2-5.5-5.200z';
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
  const italicX = (x, y, w, h, c) => `<g transform="translate(${x} ${y}) scale(${w / 13} ${h / 12})" fill="none" stroke="${c}" stroke-linecap="round"><path d="M-2.6 -5.2C.2 -5.6 .4 5.2 2.8 5.2" stroke-width="2.3"/><path d="M-5.6 -3.4C-5 -5.2 -3.6 -5.6 -2.6 -5.2M2.8 5.200C4.300 5.300 5.300 4.300 5.900 3M5.200 -4.900C3.300 -5.600 -2.500 5.700 -5.200 4.900" stroke-width="1.150"/><circle cx="5.200" cy="-4.500" r=".9" fill="${c}" stroke="none"/><circle cx="-5.200" cy="4.500" r=".9" fill="${c}" stroke="none"/></g>`;

  // ---------- keys ----------
  const [a, b, c, d, e, f] = SMALL.x, [r1, r2, r3, r4, r5] = SMALL.y, down = SMALL.down;
  const g = (s) => faces.push(s);
  g(text('ON', a, r1, 20.5, 13.8, C, PALE));
  g(line(b, r1, 'M-9.800 -.6L0 -8.300L9.800 -.6M-7.300 -2.300V7.200H7.300V-2.300', 2.6, PALE));
  g(line(c, r1, 'M-7.400 -7.300V7.300M9 0H-3.600M2.600 -6L-3.600 0L2.600 6', 2.6, PALE));
  g(line(e, r1, 'M7.400 -7.300V7.300M-9 0H3.600M-2.600 -6L3.600 0L-2.600 6', 2.6, PALE));
  g(line(d, r1, 'M-6.400 5L0 -5L6.400 5', 3, PALE));
  g(line(d, down, 'M-6.400 -5L0 5L6.400 -5', 3, PALE));
  g(line(c, r2, 'M6 -6.200L-5.200 0L6 6.200', 3, PALE));
  g(line(e, r2, 'M-6 -6.200L5.200 0L-6 6.200', 3, PALE));
  g(text('OK', d, r2, 24, 14.2, C, PALE));
  g(line(a, r2, 'M-10.300 -6.200H10.300M-10.300 0H10.300M-10.300 6.200H10.300', 2.5, PALE) + line(a, r2, 'M4 -9V-3.400M-3.500 -2.800V2.800M4.500 3.400V9', 3.200, PALE));
  g(line(b, r2, 'M-3.400 -8L-8.600 -3.600L-3.400 .8M-8 -3.600H3.800A4.600 4.600 0 0 1 3.800 5.800H-7.200', 2.600, PALE));
  const [rx, ry] = KEYS.rocker;
  for (const [y, s] of [[-29.500, -1], [-20.500, -1], [20.500, 1], [29.500, 1]]) g(line(rx, ry + y, `M-9.300 ${-3.600 * s}L0 ${3.600 * s}L9.300 ${-3.600 * s}`, 2.700, PALE));
  g(line(a, r3, 'M0 -9.600L7.400 -1.200H3.400V9.600H-3.400V-1.200H-7.400Z', 1.100, '#2a9c90', 'opacity=".75"') + solid(a, r3, 'M0 -9.600L7.400 -1.200H3.400V9.600H-3.400V-1.200H-7.400Z', '#35b3a430'));
  g(text('ALPHA', b, r3 + 0.6, 27.400, 8.800, C, '#33200a'));
  g(line(c, r3 + 0.6, 'M-5.400 .5H-14.600M-11 -3.300L-14.600 .5L-11 4.300M-4.700 -3.600V-6.800H10.300V7H-4.700V4', 1.600, INK) + italicX(c + 3.2, r3 + 0.8, 8.600, 7.800, INK));
  g(line(e, r3 + 1, 'M0 -4.300C-2.800 -6.600 -6.500 -6.700 -10 -5.700V5C-6.500 4 -2.800 4.200 0 6.700C2.800 4.200 6.500 4 10 5V-5.700C6.500 -6.700 2.800 -6.600 0 -4.300ZM0 -4.300V6.700', 1.700, INK, 'stroke-linejoin="round"'));
  for (const q of [-9.300, 0, 9.300]) g(`<circle cx="${f + q}" cy="${r3}" r="2.700" fill="none" stroke="${INK}" stroke-width="1.500"/>`);
  g(italicX(a, r4 - 6.500, 12.600, 11.600, INK) + theta(a - 9, r4 + 7, 5, 7.400, 1.500, INK) + text(',T,Y', a + 3.400, r4 + 8, 16, 9.600, D, INK));
  g(solid(b, r4, box(-5.700, -7, 11.400, 4.700), INK) + line(b, r4, 'M-8.700 .6H8.700M-4.900 4.200H4.900V8.400H-4.900Z', 1.700, INK));
  g(line(c, r4, 'M-9.600 1.800L-7.600 .6L-5 7L-.6 -5.600H8.800', 1.900, INK) + solid(c, r4, box(1, -.3, 8.200, 7.800), INK));
  g(solid(d, r4, box(-9.600, -.6, 11.400, 10), INK) + line(d, r4, box(4.900, -5.800, 4.300, 4.700), 1.500, INK));
  g(solid(e, r4, box(-8.600, -.6, 11.400, 10), INK) + text('2', e + 7.700, r4 - 3, null, 8.600, D, INK));
  g(text('e', f - 5.600, r4 + 1.800, 10, 9.800, 'Ital', INK) + solid(f, r4, box(3, -6, 9.200, 9), INK));
  g(solid(a, r5, 'M-1.900 9.300A2.100 2.100 0 1 1 1.700 8.300C1.700 10.600 .6 12.400 -1.300 13.200L-1.900 12.300C-1 11.700 -.5 11 -.4 10.500A2.100 2.100 0 0 1 -1.900 9.300Z', INK));
  g(text('sin', b, r5 + 0.2, 17.600, 14.600, C, INK) + text('cos', c, r5 + 1, 21.200, 10.800, C, INK) + text('tan', d, r5 + 0.2, 20.800, 13.200, C, INK));
  g(line(e, r5, 'M3.200 -7.800Q-2 0 3.200 7.800', 2.200, INK) + line(f, r5, 'M-2.300 -7.800Q3 0 -2.300 7.800', 2.200, INK));

  // digits: one even stroke, straight slanted stems on 4, 6, 7 and 9
  const DIGIT = {
    0: 'M-5.350 -4.200A5.350 5.350 0 0 1 5.350 -4.200V4.200A5.350 5.350 0 0 1 -5.350 4.200Z',
    1: 'M-4.300 -8.500H-1.800L1.300 -9.400V10.800',
    2: 'M-5.800 -4.700C-5.700 -7.800 -3.300 -9.400 -.2 -9.400C3.200 -9.400 5.600 -7.500 5.600 -4.600C5.600 -2.500 4.600 -1.100 2.900 .7L-5.300 9.350H7',
    3: 'M-5.400 -5.500C-4.900 -8 -2.800 -9.400 -.2 -9.400C2.900 -9.400 5.200 -7.700 5.200 -5C5.200 -2.300 3.100 -.8 .2 -.8H-1.700M.2 -.8C3.700 -.8 6 1.300 6 4.300C6 7.500 3.500 9.400 0 9.400C-3.200 9.400 -5.600 7.800 -6 4.900',
    4: 'M2.300 -10.800L-6.600 5.500H8.200M3.700 -.8V10.800',
    5: 'M6 -9.350H-4L-4.900 -.7C-3.500 -2.100 -1.900 -2.900 .1 -2.900C3.600 -2.900 6 -.4 6 3.200C6 6.900 3.500 9.400 0 9.400C-3 9.400 -5.300 8 -6.100 5.500',
    6: 'M3.500 -10.900L-4.900 -.15M-6.050 3.350A6.050 6.050 0 1 0 6.050 3.350A6.050 6.050 0 1 0 -6.050 3.350Z',
    7: 'M-6.900 -9.350H5.700L-2.700 10.800',
    8: 'M-4.900 -5A4.900 4.400 0 1 0 4.900 -5A4.900 4.400 0 1 0 -4.900 -5ZM-6.050 4.300A6.050 5.150 0 1 0 6.050 4.300A6.050 5.150 0 1 0 -6.050 4.300Z',
  };
  const [q1, q2, q3, q4, q5] = BIG.x, [t1, t2, t3, t4] = BIG.y;
  const digit = (n, x, y) => g(n === 9 ? `<g transform="rotate(180 ${x} ${y})">${line(x, y, DIGIT[6], 2.750, INK)}</g>` : line(x, y, DIGIT[n], 2.750, INK));
  [[7, q1, t1], [8, q2, t1], [9, q3, t1], [4, q1, t2], [5, q2, t2], [6, q3, t2], [1, q1, t3], [2, q2, t3], [3, q3, t3], [0, q1, t4]].forEach((p) => digit(...p));
  g(solid(q4, t1, 'M-16.200 0L-7.400 -9.600H12.600V9.600H-7.400Z', INK) + line(q4 + 1.200, t1, 'M-5 -5L5 5M5 -5L-5 5', 3, '#dfe0e4'));
  g(text('AC', q5, t1 + 0.6, 27, 19, C, INK) + text('EXE', q5, t4 + 0.6, 30, 17, C, INK));
  g(line(q4, t2, 'M-7 -7L7 7M7 -7L-7 7', 3.500, INK) + line(q5, t2, 'M-10 0H10', 3.200, INK) + solid(q5, t2, 'M-2.500 -7.400a2.500 2.500 0 1 0 5 0a2.500 2.500 0 1 0 -5 0M-2.500 7.400a2.500 2.500 0 1 0 5 0a2.500 2.500 0 1 0 -5 0', INK));
  g(line(q4, t3, 'M-10 0H10M0 -10V10', 3.100, INK) + line(q5, t3, 'M-10 0H10', 3.200, INK));
  g(solid(q2, t4, 'M-2.600 12.800a2.600 2.600 0 1 0 5.200 0a2.600 2.600 0 1 0 -5.200 0', INK));
  g(line(q3 - 12, t4 + 6.600, 'M-4.900 -4.900L4.900 4.900M4.900 -4.900L-4.900 4.900', 2.400, INK) + text('10', q3 + 2.600, t4 + 2.900, 17, 17.600, C, INK) + solid(q3, t4, box(9.600, -13, 5.300, 5.300), INK));
  g(text('FORMAT', q4, t4 + 1.200, 37.500, 12, C, INK));
  g(line(q4, t4, 'M-11.500 -9.600Q0 -18.600 10.500 -10.400M11.500 11.600Q0 20.800 -10.500 12.400', 1.700, INK) + line(q4, t4, 'M11.600 -15.400V-9.600H5.400M-11.600 17.400V11.600H-5.400', 1.900, INK));

  // ---------- case ----------
  const p = (s) => labels.push(s);
  p(`<g transform="translate(40 49.500) scale(.837 .8)" fill="#ececef"><path d="${LOGO}"/></g>`);
  p(text('fx-CG100', 343.500, 56, 64, 11, 'Wide', '#dcdde2'));
  const wz = { C: 'M7.500 .8H2.800L.8 2.800V7.600L2.800 9.600H7.500', L: 'M.8 0V9.600H7.500', A: 'M.8 10.400V3.200L3 .8H5.800L8 3.200V10.400M.8 6.600H8', S: 'M7.500 .8H.8V4.800H6.800V9.600H0', W: 'M.8 0L3 9.800L5.400 3L7.800 9.800L10 0', I: 'M0 0V10.400', Z: 'M0 .8H7.400L.8 9.600H7.900', G: 'M7.500 .8H2.800L.8 2.800V7.600L2.800 9.600H6.800V5.200H4.300' };
  [['C', 0], ['L', 13.700], ['A', 27], ['S', 41], ['S', 54], ['W', 66.500], ['I', 81.500], ['Z', 86.500], ['C', 105.500], ['G', 117.500]].forEach(([l, x]) => p(line(252.500 + x * .98, 303, wz[l], 1.450, '#d3d4d9', 'stroke-linejoin="round"')));
  const cap = (s, x, y, w, col = WHITE) => p(text(s, x, y, w, 8.600, C, col));
  cap('HOME', b, r1 - 26, 24.500);
  cap('SETTINGS', a, r2 - 24.300, 44);
  cap('SHIFT', a, r3 - 27.200, 25.500, TEAL);
  cap('-LOCK', b + 7.200, r3 - 27.200, 27, TEAL);
  p(text('A', b - 14, r3 - 27.200, null, 8, C, TEAL) + line(b - 14, r3 - 27.200, box(-6, -5.800, 12, 11.600), 1.100, TEAL));
  cap('VARIABLE', c, r3 - 27.200, 42);
  cap('CATALOG', e, r3 - 27.200, 40);
  cap('TOOLS', f, r3 - 27.200, 28);
  const gold = (s, x, y) => p(text(s, x, y, null, s === 'Q' ? 9.200 : 7.900, D, GOLD));
  const teal = (s, x, y, w, h) => p(text(s, x, y, w, h, C, TEAL));
  const ys = r4 - 22.200, yt = r5 - 22.400;
  [...'ABCDEF'].forEach((l, i) => gold(l, SMALL.x[i] + 18.600, ys));
  [...'GHIJKL'].forEach((l, i) => gold(l, SMALL.x[i] + 18.600, yt));
  p(line(a - 19.600, ys, 'M-5.700 0H4.800M1.200 -3.700L5 0L1.200 3.700', 1.400, TEAL));
  p(solid(b - 22, ys, box(-10.200, -2.400, 5.900, 5), TEAL) + line(b - 22, ys, `M-2 0H9.800${box(.2, -4.900, 6.800, 2.700)}${box(.2, 2.400, 6.800, 2.900)}`, 1.200, TEAL));
  p(solid(c - 22, ys, box(-7.700, -5.400, 5.600, 4.600), TEAL) + line(c - 22, ys, `M-5 1.400L-3.600 .5L-1.600 5.300L1 -2.600H7.500${box(2, .3, 4.900, 4.600)}`, 1.200, TEAL));
  p(text('log', d - 25.600, ys + 0.900, 12.800, 9.800, C, TEAL) + solid(d - 20.200, ys, box(1.600, 0, 4, 4.300), TEAL) + line(d - 20.200, ys, box(7.300, -4.700, 4, 8.700), 1.200, TEAL));
  teal('log', e - 20.600, ys + 0.900, 13, 9.800);
  teal('ln', f - 18.200, ys, 8.400, 8);
  p(solid(a - 20.400, yt, 'M-1.700 -3a1.700 1.700 0 1 0 3.400 0a1.700 1.700 0 1 0 -3.400 0M-1.700 2.800a1.700 1.700 0 1 0 3.400 0a1.700 1.700 0 1 0 -3.400 0', TEAL));
  [['sin', b, 14.500], ['cos', c, 16.500], ['tan', d, 15.200]].forEach(([s, x, w]) => {
    teal(s, x - 24, yt + (s === 'cos' ? 1 : 0), w, s === 'cos' ? 7.200 : s === 'tan' ? 8.500 : 9.300);
    p(line(x - 16.600 + (w - 14.500) / 2, yt - 3, 'M.6 0H5.600', 1.300, TEAL) + line(x - 16.600 + (w - 14.500) / 2, yt - 3, 'M7 -1.700L8.900 -2.900V2.900', 1.300, TEAL));
  });
  p(line(e - 20.400, yt, 'M-4.800 -1.900H4.800M-4.800 2.100H4.800', 1.700, TEAL));
  const L = -21.800, R = 24.300, U = [t1, t2, t3, t4].map((y) => y - 25.800);
  [['MNO', U[0], [q1, q2, q3]], ['PQRST', U[1], BIG.x], ['UVWXY', U[2], BIG.x], ['Z', U[3], [q1]]].forEach(([s, y, xs]) => [...s].forEach((l, i) => gold(l, xs[i] + R, y)));
  p(line(q1 + L, U[0], 'M-4.200 -2.300C-3.600 -3.300 -2.900 -3.100 -1.500 -3.100H5M-.9 -3C-1.200 .4 -2 2.600 -3.200 3.700M2.500 -3C1.500 1.500 1.200 3.900 4 3', 1.800, TEAL));
  p(line(q2 + L, U[0], 'M3.200 -4L-4 3.300H5', 1.400, TEAL));
  p(text('i', q3 + L - 0.600, U[0], null, 9.600, 'Ital', TEAL));
  teal('INS', q4 + L, U[0], 16, 8.600);
  p(`<rect x="${q5 - 44}" y="${t1 - 38}" width="37.500" height="21" rx="6.500" fill="${TEAL}"/>` + text('OFF', q5 - 25.200, t1 - 28, 23, 10.800, D, '#1c4a45'));
  p(line(q1 + L, U[1], 'M1.500 -4.500H-1V4.500H1.500', 1.400, TEAL) + line(q2 + L, U[1], 'M-1.500 -4.500H1V4.500H-1.500', 1.400, TEAL));
  p(line(q1 + L, U[2], 'M-1.500 4.200V-2.900H2.500', 1.600, TEAL) + theta(q2 + L, U[2], 5, 8, 1.600, TEAL));
  p(line(q4 - 23.300, U[2], 'M-10.500 -1.600a2 2 0 1 0 4 0a2 2 0 1 0 -4 0', 1.500, TEAL));
  for (const x of [-2.600, 2.900, 8.400]) p(solid(q4 - 23.300 + x, U[2], 'M-1.300 -1.700A1.500 1.500 0 1 1 1.300 -1.700C1.300 .2 .4 1.500 -1.100 2.300L-1.600 1.500C-.8 .9 -.4 .4 -.4 -.1A1.500 1.500 0 0 1 -1.300 -1.700Z', TEAL));
  p(line(q5 - 25.200, U[2], 'M-6 -4.700Q-9.400 0 -6 4.700M6 -4.700Q9.400 0 6 4.700M-3.400 0H3.400', 1.500, TEAL));
  p(line(q1 - 24, U[3], 'M-7.700 -3.400V-5A2.300 2.300 0 0 1 -5.400 -7.300H-3.900M-1.800 -7.300H1.600M3.700 -7.300H5.200A2.300 2.300 0 0 1 7.500 -5V-3.400M-7.700 -1.200V1.800M7.500 -1.200V.4M-7.700 4V5.400A2.300 2.300 0 0 0 -5.400 7.700H-3.900M-1.800 7.700H.6', 1.400, TEAL) + solid(q1 - 24, U[3], 'M.2 .3L8.800 3.900L5.200 5.200L3.900 8.800Z', TEAL));
  p(line(q2 - 24.600, U[3], 'M.6 5H-6.600V-6.300H4.600V-3.600', 1.500, TEAL) + solid(q2 - 24.600, U[3], `${box(-3.200, -7.900, 4.200, 3)}${box(-1.200, -4.200, 9, 11.600)}`, TEAL));
  p(line(q2 + 25, U[3] + 1, 'M-4.700 -2.300V2.200H4.700V-2.300', 1.400, GOLD));
  p(line(q3 - 25.600, U[3], 'M-7.500 -3.800V-7.300H-4M4 -7.300H7.500V-3.800M7.500 4V7.500H4M-4 7.500H-7.500V4', 1.400, TEAL) + `<path fill-rule="evenodd" transform="translate(${q3 - 25.600} ${U[3]})" d="M-5.300 -3.300H-3L-2 -4.900H2L3 -3.300H5.300V4.700H-5.300ZM-2.100 .7a2.100 2.100 0 1 0 4.200 0a2.100 2.100 0 1 0 -4.200 0" fill="${TEAL}"/>`);
  for (const x of [-2.300, 2.700]) p(solid(q3 + 24.800 + x * .78, U[3], 'M-1.200 -1.600A1.450 1.450 0 1 1 1.200 -1.600C1.200 .2 .4 1.500 -1 2.200L-1.500 1.500C-.8 .9 -.4 .4 -.4 -.1A1.450 1.450 0 0 1 -1.200 -1.600Z', GOLD));
  p(line(q4 - 24, U[3], 'M5.200 -2.800A5.700 5.700 0 0 0 -5.500 -1M-5.200 2.800A5.700 5.700 0 0 0 5.500 1', 1.500, TEAL) + line(q4 - 24, U[3], 'M5.700 -6.500V-2.300H1.500M-5.700 6.500V2.300H-1.500', 1.500, TEAL));
  p(text('Ans', q4 + 24.800, U[3], 18, 9.300, C, GOLD));
  p(line(q5 - 25.400, U[3], 'M-4.700 -1.300C-3 -3.900 -1.300 -3.300 0 -2.200S3.200 -.9 4.700 -3.200M-4.700 3.200C-3 .6 -1.300 1.200 0 2.300S3.200 3.600 4.700 1.300', 1.600, TEAL));
  const wrap = (l) => `<svg xmlns="http://www.w3.org/2000/svg" width="417" height="888" viewBox="0 0 417 888" style="position:absolute;inset:0">${l.join('')}</svg>`;
  window.show = (n) => (document.body.innerHTML = wrap(n === 'faces' ? faces : labels));
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 417, height: 888 }, deviceScaleFactor: 6 });
  await p.setContent(`<style>body{margin:0}${font('Cond', 'barlow-condensed-latin-600-normal.woff2')}${font('Din', 'barlow-latin-600-normal.woff2')}${font('Wide', 'encode-sans-expanded-latin-600-normal.woff2')}${font('Ital', 'stix-two-text-latin-600-italic.woff2')}</style>`);
  await p.evaluate(() => Promise.all(['Cond', 'Din', 'Wide', 'Ital'].map((f) => document.fonts.load(`100px ${f}`))));
  const keys = JSON.parse(readFileSync(path.join(__dirname, 'keys.json'), 'utf8'));
  await p.evaluate((k) => (window.KEYS = k), keys);
  await p.evaluate(`(${draw})()`);
  for (const n of ['faces', 'labels']) {
    await p.evaluate((n) => show(n), n);
    await p.screenshot({ path: `${process.argv[2]}/${n}.png`, omitBackground: true });
  }
  await b.close();
})();
