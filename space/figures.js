/* The three subject symbols, each in a 100 by 100 box: the ones on the covers of the books in Mocks. Maths is an integral sign in a dial,
   Comp Sci is a processor, its pins tracked in to the core, Economics is a supply and demand diagram. Every topic is one star in its symbol.
   Figure(subject) -> { at: Map(topic id -> [x,y,z]), links: [[id,id]], wires: Map(id -> points), art: [{ p: points, a: strength, w: thickness, fill: outlines }], side: Map(id -> 1 name outside, -1 inside),
   text: [{ t, p }] letters on a diagram } */
(function () {
  const TAU = Math.PI * 2, lerp = (a, b, t) => a + (b - a) * t;
  const bez = (p, n = 16) => Array.from({ length: n + 1 }, (_, i) => { const t = i / n, u = 1 - t; return [0, 1].map((k) => u * u * u * p[k] + 3 * u * u * t * p[k + 2] + 3 * u * t * t * p[k + 4] + t * t * t * p[k + 6]); });
    const depth = { econ: () => 0 };
  // the letter shapes come from the covers of the books in Mocks (v4/img/mark-*.webp), as outlines, so they stay sharp however close you fly
  const INTEGRAL = [87.3,-226,93,-226.5,103,-226.4,116,-224.3,122,-222.5,129,-219.6,139.7,-213,144.2,-209,147.6,-205,150.1,-201,152.4,-196,154.2,-189,154.6,-185,154.4,-179,153.2,-174,151.2,-170,146,-164.8,140,-161.7,136,-160.7,129,-160.6,124,-161.6,121,-162.8,116.2,-166,111.7,-171,109.7,-176,108.9,-183,109.6,-189,111.6,-194,114.5,-198,118,-201.1,124.5,-205,121,-207.1,116,-209.3,109,-211.2,102,-212.2,96,-212.3,90,-211.2,87.1,-210,82,-207.1,77.2,-203,72.7,-198,67.8,-191,60.7,-178,56,-166,52.6,-155,46.7,-131,40.7,-103,34.8,-70,29.6,-35,22.3,23,16.3,58,11.1,81,6.2,99,0.3,117,-6.7,136,-15.8,159,-21.8,172,-25.8,179,-31.6,188,-40.7,199,-51,208.3,-58,213,-64,216.2,-71,219.2,-78,221.5,-86,223.3,-92,224.1,-108,224.4,-121,222.4,-127,220.5,-134,217.6,-140,214.2,-144.6,211,-149.1,207,-152.5,203,-154.5,200,-157.4,194,-159.3,186,-159.5,183,-159.3,177,-158.1,172,-155.3,167,-152,163.7,-147,160.6,-141,158.8,-134,158.6,-129,159.6,-126,160.8,-121.1,164,-116.7,169,-114.6,174,-113.8,181,-114.7,188,-117.7,194,-120,196.7,-123,199.2,-129.4,203,-126,205.1,-121,207.3,-114,209.3,-107,210.2,-100,210.2,-95,209.3,-90,207.2,-87,205.3,-80.8,200,-76.7,195,-72.6,189,-66.7,178,-60.8,163,-51.5,132,-45.8,109,-41.7,89,-38.7,70,-34.9,39,-29.3,-15,-26.4,-35,-23.2,-52,-18.4,-74,-11,-101,-4.4,-122,2.6,-141,11.7,-163,18.7,-177,27.9,-191,37,-201.6,43,-207.3,48,-211.2,54,-215.1,60,-218.3,67,-221.4,73,-223.3,82,-225.4];
  const round = (x, y) => [50 + x, 50 + y / 0.92], glyph = (l, x, y, k, z) => Array.from({ length: l.length / 2 }, (_, i) => [...round(x + l[i * 2] * k, y + l[i * 2 + 1] * k), z]); // the map presses everything down a little (STRETCH in sky.js); this undoes it, so circles are round
  const MAKE = {
    maths(ts) { // the dial from the Maths book, with the integral sign in it. Pure runs round the outer ring, one tick for each topic; Statistics and Mechanics share the inner ring
      const by = (re) => ts.filter((t) => re.test(t.code || '')), pure = by(/^1/), rest = [...by(/^2/), ...by(/^3/)], at = new Map(), art = [], side = new Map(), K = 0.955, on = (r, a, z) => [...round(Math.cos(a) * r * K, Math.sin(a) * r * K + 1.8), z];
      const ring = (r, z, a, w) => art.push({ p: Array.from({ length: 121 }, (_, i) => on(r, i / 120 * TAU - TAU / 4, z)), a, w });
      ring(46.5, 0, 1, 1.7); ring(35.5, 2, 0.95, 0.8);
      let step = 0; const gap = 0.8, total = pure.length + gap * new Set(pure.map((t) => t.group)).size; // a small gap between families, and a long tick to start each one
      pure.forEach((t, i) => { const first = !i || pure[i - 1].group !== t.group; if (first && i) step += gap; const a = -TAU / 4 + (step + gap / 2) / total * TAU + 0.02; step++; at.set(t.id, on(46.5, a, 0)); side.set(t.id, 1); art.push({ p: [on(45, a, 0), on(first ? 40.5 : 42.6, a, 0)], a: first ? 0.79 : 0.6, w: first ? 1.5 : 1 }); });
      rest.forEach((t, i) => { at.set(t.id, on(35.5, -TAU / 4 + (i + 0.5) / rest.length * TAU, 2)); side.set(t.id, -1); });
      art.push({ fill: [glyph(INTEGRAL, 0, 1.8, 0.1235 * K, 9)], p: [], a: 1 });
      return { at, links: [], wires: new Map(), art, side };
    },
    cs(ts) { // the processor from the Computer Science book: a topic on every pin, and the rest round the core
      const g = (n) => ts.filter((t) => t.group === n), at = new Map(), wires = new Map(), side = new Map(), art = [], sys = g('Systems'), last = sys[sys.length >> 1], pins = [...g('Programming'), ...g('Algorithms'), ...g('Data and logic'), last], core = [...g('Data structures'), ...sys.filter((t) => t !== last)];
      const box = (r, c, z) => { const p = []; [[1, -1], [1, 1], [-1, 1], [-1, -1]].forEach(([sx, sy], q) => { for (let i = 0; i <= 6; i++) { const a = -Math.PI / 2 + q * Math.PI / 2 + i * Math.PI / 12; p.push([...round(sx * (r - c) + Math.cos(a) * c, sy * (r - c) + Math.sin(a) * c), z]); } }); p.push(p[0]); return p; };
      art.push({ p: box(31, 3.4, 0), a: 1, w: 1 }, { p: box(13, 1, 5), a: 1, w: 0.9 });
      for (let i = 1; i < 5; i++) { const v = -13 + i * 5.2; art.push({ p: [[...round(v, -13), 5], [...round(v, 13), 5]], a: 0.3, w: 0.8 }, { p: [[...round(-13, v), 5], [...round(13, v), 5]], a: 0.3, w: 0.8 }); } // the cells of the core
      const turn = (x, y, s) => { for (let i = 0; i < s; i++) [x, y] = [-y, x]; return [x, y]; }; // top, right, bottom, left
      // a track runs from each pin, turns at 45 degrees and meets the core, the way they do on a real chip
      for (let k = 0; k < 16; k++) { const s = k >> 2, o = [-20, -6.8, 6.8, 20][k % 4], q = [-8.6, -2.9, 2.9, 8.6][k % 4], d = Math.abs(o - q), y = -22 - d / 2, p = [[o, -46, -3], [o, y, 1], [q, y + d, 3], [q, -13, 5]].map(([x, v, z]) => [...round(...turn(x, v, s)), z]), t = pins[k]; art.push({ p: p.slice(0, 2), a: 0.95, w: 0.9 }, { p: p.slice(1), a: 0.62, w: 1.1 }); if (t) { at.set(t.id, p[0]); side.set(t.id, 1); } }
      [[-1, -1], [0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0]].forEach(([x, y], i) => { if (core[i]) { at.set(core[i].id, [...round(x * (x && y ? 12.7 : 13), y * (x && y ? 12.7 : 13)), 5]); side.set(core[i].id, -1); } });
      return { at, links: [], wires, art, side };
    },
    econ(ts) { // supply and demand. Micro runs down the demand curve, Macro up the supply curve, and they meet at the price
      const micro = ts.filter((t) => /^Micro/.test(t.group)), macro = ts.filter((t) => /^Macro/.test(t.group)), mid = micro.find((t) => /price determination|equilibrium/i.test(t.name)) || micro[2], rest = micro.filter((t) => t !== mid), at = new Map(), art = [], O = [10, 90];
      const D = bez([18, 13, 26, 38, 47, 62, 92, 76], 60), S = bez([17, 80, 40, 74, 66, 52, 84, 10], 60); let E = [52, 60], best = 1e9; D.forEach((p) => S.forEach((q) => { const d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (d < best) { best = d; E = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]; } }));
      const twist = (l, s) => l.map(([x, y]) => [x, y, s * (x - E[0]) * 0.2]), dz = twist(D, 1), sz = twist(S, -1), on = (l, t) => l[Math.round(t * (l.length - 1))];
      const spread = (l, n) => { const out = [], ok = []; l.forEach((p, i) => { if (i && Math.hypot(p[0] - E[0], p[1] - E[1]) > 6) ok.push(p); }); for (let i = 0; i < n; i++) out.push(ok[Math.round((i + 0.15) / (n - 0.7) * (ok.length - 1))]); return out; };
      spread(dz, rest.length).forEach((p, i) => at.set(rest[i].id, p)); spread(sz, macro.length).forEach((p, i) => at.set(macro[i].id, p)); at.set(mid.id, [...E, 0]);
      const dash = (a, b) => { for (let i = 0; i < 13; i++) { const t = i / 13, u = t + 0.045; art.push({ p: [[lerp(a[0], b[0], t), lerp(a[1], b[1], t), 0], [lerp(a[0], b[0], u), lerp(a[1], b[1], u), 0]], a: 0.7 }); } };
      art.push({ p: dz, a: 1 }, { p: sz, a: 1 }, { p: [[O[0], 4, 0], [O[0], O[1], 0], [97, O[1], 0]], a: 0.95 }, { p: [[O[0] - 2.2, 7.5, 0], [O[0], 3.5, 0], [O[0] + 2.2, 7.5, 0]], a: 0.95 }, { p: [[93.500, O[1] - 2.2, 0], [97.500, O[1], 0], [93.500, O[1] + 2.2, 0]], a: 0.95 }); dash(E, [O[0], E[1]]); dash(E, [E[0], O[1]]);
      const text = [['P', 3.5, 6], ['Q', 97, 97.500], ['S', 88, 9], ['D', 96, 77.500], ['P*', 3.500, E[1] + 1.500], ['Q*', E[0], 97.500]].map(([t, x, y]) => ({ t, p: [x, y, t === 'S' ? sz[sz.length - 1][2] : t === 'D' ? dz[dz.length - 1][2] : 0] }));
      return { at, links: [], wires: new Map(), art, text };
    }
  };
  // a topic you added yourself has no place in the symbol, so it gets one in a loose ring outside it
  const place = (s, f) => { const l = s.topics.filter((t) => !f.at.has(t.id)); l.forEach((t, i) => { const a = -TAU / 4 + (i + 0.5) / l.length * TAU; f.at.set(t.id, [...round(Math.cos(a) * 56, Math.sin(a) * 56), 0]); if (f.side) f.side.set(t.id, 1); }); return f; };
  const memo = {};
  const Figure = (s) => memo[s.id] || (memo[s.id] = (() => { const f = place(s, (MAKE[s.id] || MAKE.econ)(s.topics)), z = depth[s.id] || (() => 0), lift = ([x, y, Z]) => [x, y, Z === undefined ? z(x, y) : Z]; f.at.forEach((p, k) => f.at.set(k, lift(p))); f.wires.forEach((p, k) => f.wires.set(k, p.map(lift))); f.art.forEach((l) => { l.p = l.p.map(lift); }); return f; })());
  // the same symbol as a flat picture, for card backs, covers and buttons
  Figure.svg = (s, { stars = 1, art = 1, cls = '' } = {}) => {
    const f = Figure(s), d = (p) => 'M' + p.map((q) => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L'), dots = [...f.at.values()];
    return `<svg class="fig ${cls}" viewBox="-4 -4 108 108" aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">${art ? f.art.filter((l) => l.a).map((l) => `<path d="${d(l.p)}" stroke-width=".55" opacity="${(l.a * 0.75).toFixed(2)}"/>`).join('') : ''}${[...f.wires.values()].map((p) => `<path d="${d(p)}" stroke-width=".6" opacity=".8"/>`).join('')}${f.links.map(([a, b]) => `<path d="${d([f.at.get(a), f.at.get(b)])}" stroke-width=".45" opacity=".55"/>`).join('')}${stars ? dots.map((p, i) => { const r = s.id === 'maths' ? (i % 5 ? 0.6 : 1.2) : i % 3 ? 1.1 : 1.7; return `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="${r}" fill="#fff" stroke="none"/>`; }).join('') : ''}${(f.text || []).filter((q) => !q.mono).map((q) => `<text x="${q.p[0]}" y="${q.p[1] + 1.5}" text-anchor="middle" font-size="6.5" fill="currentColor" stroke="none">${q.t}</text>`).join('')}</svg>`;
  };
  window.Figure = Figure;
})();
