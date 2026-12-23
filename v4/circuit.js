/* The season as a circuit seen from above. One lap = 30 Nov 2026 to 7 June 2027. */
(function () {
  const PTS = [[0,114],[90,112],[150,100],[174,68],[152,38],[110,30],[88,8],[108,-22],[152,-38],[176,-74],[142,-110],[88,-104],[56,-74],[28,-50],[-6,-60],[-26,-96],[-64,-118],[-114,-106],[-130,-66],[-100,-38],[-60,-28],[-46,0],[-78,22],[-128,22],[-172,44],[-180,84],[-146,108],[-80,114]];
  const N = 900, VIEW = { x: -270, y: -150, w: 540, h: 300 };

  /* closed centripetal curve through the points, resampled to equal steps */
  const P = (() => {
    const raw = [], n = PTS.length, mix = (a, b, ta, tb, t) => [0, 1].map((k) => ((tb - t) * a[k] + (t - ta) * b[k]) / (tb - ta));
    for (let i = 0; i < n; i++) {
      const [a, b, c, d] = [-1, 0, 1, 2].map((k) => PTS[(i + k + n) % n]), gap = (p, q) => Math.sqrt(Math.hypot(p[0] - q[0], p[1] - q[1])), t1 = gap(a, b), t2 = t1 + gap(b, c), t3 = t2 + gap(c, d);
      for (let k = 0; k < 60; k++) { const t = t1 + (t2 - t1) * k / 60, A = mix(a, b, 0, t1, t), B = mix(b, c, t1, t2, t), C = mix(c, d, t2, t3, t), D = mix(A, B, 0, t2, t), E = mix(B, C, t1, t3, t); raw.push(mix(D, E, t1, t2, t)); }
    }
    raw.push(raw[0]); const len = [0]; for (let i = 1; i < raw.length; i++) len.push(len[i - 1] + Math.hypot(raw[i][0] - raw[i - 1][0], raw[i][1] - raw[i - 1][1]));
    const out = []; let j = 0; for (let i = 0; i <= N; i++) { const s = len[len.length - 1] * i / N; while (j < len.length - 2 && len[j + 1] < s) j++; const k = (s - len[j]) / (len[j + 1] - len[j] || 1); out.push([raw[j][0] + (raw[j + 1][0] - raw[j][0]) * k, raw[j][1] + (raw[j + 1][1] - raw[j][1]) * k]); }
    return out;
  })();
  const at = (i) => P[((i % N) + N) % N];
  const nor = (i) => { const a = at(i - 2), b = at(i + 2), l = Math.hypot(b[0] - a[0], b[1] - a[1]); return [-(b[1] - a[1]) / l, (b[0] - a[0]) / l]; };
  const bend = (i) => { const a = at(i - 7), b = at(i), c = at(i + 7); return Math.atan2((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]), (b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1])); };
  const K = Array.from({ length: N }, (_, i) => bend(i));
  const off = (i, d) => { const p = at(i), n = nor(i); return [p[0] + n[0] * d, p[1] + n[1] * d]; };
  /* the middle of each corner, numbered in driving order */
  const TURNS = (() => { const t = []; for (let i = 0; i < N; i++) { const k = Math.abs(K[i]); if (k < .2) continue; let top = true; for (let j = -16; j <= 16; j++) if (Math.abs(K[(i + j + N) % N]) > k || (j < 0 && Math.abs(K[(i + j + N) % N]) === k)) top = false; if (top) t.push(i); } return t; })();

  window.Circuit = { VIEW, TURNS, at, off, side: (i) => (K[((i % N) + N) % N] > 0 ? -1 : 1) };
})();
