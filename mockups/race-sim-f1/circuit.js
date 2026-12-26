/* The circuit in the page: turns the exported centre line (track.js) into sectors, a pace car and turn numbers.
   A lap is the whole paper, so half way round is half the marks. */
(function () {
  const T = window.TRACK, NS = 'http://www.w3.org/2000/svg';
  const pt = (L, f) => { const x = (((f % 1) + 1) % 1) * L.length, i = Math.floor(x), k = x - i, a = L[i], b = L[(i + 1) % L.length]; return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]; };
  const path = (L, a, b) => { if (b - a < 1e-4) return ''; const out = [pt(L, a)], n = L.length; for (let i = Math.ceil(a * n + 0.01); i < b * n; i++) out.push(L[i % n]); out.push(pt(L, b === 1 ? 0.99999 : b)); return 'M' + out.map((p) => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L'); };
  // a short line across the track where one sector ends and the next begins
  const cut = (L, f, r) => { const a = pt(L, f - 0.002), b = pt(L, f + 0.002), l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, p = pt(L, f), nx = -(b[1] - a[1]) / l * r, ny = (b[0] - a[0]) / l * r; return `M${p[0] - nx} ${p[1] - ny}L${p[0] + nx} ${p[1] + ny}`; };
  const turns = (V, cls) => V.turns.map((p, i) => `<text class="${cls}" x="${p[0]}" y="${p[1]}">${i + 1}</text>`).join('');

  /* a map from straight above. sectors: [{a, b, name}] as parts of the lap */
  const map = (host, sectors, o = {}) => {
    const V = T.top, w = o.line || 9; host.classList.add('map'); if (o.big) host.classList.add('big');
    host.innerHTML = `<svg viewBox="${o.box || '0 0 2600 1100'}" role="img" aria-label="Track map"><image href="img/top.webp" width="2600" height="1100"/>
      <path class="edge" d="${path(V.line, 0, 1)}" stroke-width="${w * 2.1}"/>
      ${sectors.map((s, i) => `<path class="sec" data-s="${i}" d="${path(V.line, s.a, s.b)}" stroke-width="${w}"/>`).join('')}
      ${sectors.map((s) => `<path class="cut" d="${cut(V.line, s.a, w * 2.4)}" stroke-width="${w * 0.5}"/>`).join('')}
      <path class="run" stroke-width="${w}"/>${o.turns ? turns(V, 'tn') + `<text class="tn pl" x="${V.line[0][0]}" y="${V.line[0][1] + 66}">Start</text><text class="tn pl" x="610" y="862">Pit lane</text>` : ''}
      ${o.cars === false ? '' : `<g class="car pacecar"><circle r="${w * 4.6}" class="halo"/><circle r="${w * 1.9}"/></g><g class="car you"><circle r="${w * 4.6}" class="halo"/><circle r="${w * 2.1}"/></g>`}</svg>`;
    const run = host.querySelector('.run'), you = host.querySelector('.you'), pace = host.querySelector('.pacecar'), put = (g, f) => { const p = pt(V.line, Math.min(0.9995, f)); g.setAttribute('transform', `translate(${p[0].toFixed(1)} ${p[1].toFixed(1)})`); };
    return {
      host, move(y, p) { if (you) { put(you, y); put(pace, p); run.setAttribute('d', path(V.line, 0, Math.min(1, y))); } },
      paint(c) { host.querySelectorAll('.sec').forEach((s, i) => { s.dataset.c = c[i] || ''; }); }
    };
  };

  /* the aerial: the picture, the sectors laid on the track, and a light doing laps */
  const air = (host) => {
    const V = T.air; host.innerHTML = `<img src="img/air.webp" alt=""><svg viewBox="0 0 ${V.size[0]} ${V.size[1]}"><g id="lay"></g><g id="trail"></g></svg>`;
    const lay = host.querySelector('#lay'), trail = host.querySelector('#trail'), N = 26;
    for (let i = 0; i < N; i++) { const p = document.createElementNS(NS, 'path'); p.setAttribute('class', 'tr'); p.style.opacity = ((i + 1) / N) ** 2.2; p.style.strokeWidth = 2 + 5 * (i + 1) / N; trail.append(p); }
    trail.insertAdjacentHTML('beforeend', '<circle r="26" class="halo"/><circle r="6.5" class="core"/>'); const seg = [...trail.querySelectorAll('path')], cs = trail.querySelectorAll('circle');
    let f = 0.02; const mid = V.line.reduce((a, p) => [a[0] + p[0] / V.line.length, a[1] + p[1] / V.line.length], [0, 0]);
    return {
      lap(dt) { f = (f + dt / 58000) % 1; const len = 0.045; seg.forEach((p, i) => { const a = f - len * (1 - i / N), b = a + len / N * 1.15; p.setAttribute('d', path(V.line, a < 0 ? a + 1 : a, a < 0 ? b + 1 : b)); }); const p = pt(V.line, f); cs.forEach((c) => { c.setAttribute('cx', p[0]); c.setAttribute('cy', p[1]); }); },
      sectors(s) {
        lay.innerHTML = s.map((z, i) => { const m = (z.a + z.b) / 2, a = pt(V.line, m - 0.004), b = pt(V.line, m + 0.004), p = pt(V.line, m), l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; let nx = -(b[1] - a[1]) / l, ny = (b[0] - a[0]) / l; if ((nx * (p[0] - mid[0]) + ny * (p[1] - mid[1]) < 0) !== (p[0] > 1500 && p[1] > 760 && m > 0.6)) // outside the lap, but clear of the list of races
           { nx = -nx; ny = -ny; } const R = 92, x = p[0] + nx * R, y = p[1] + ny * R, w = 34 + z.name.length * 17;
          return `<path class="sl" style="--i:${i}" pathLength="1" d="${path(V.line, z.a + 0.002, z.b - 0.002)}"/><path class="cut" d="${cut(V.line, z.a, 26)}"/><path class="stem" d="M${p[0] + nx * 22} ${p[1] + ny * 22}L${x} ${y}"/><g class="chip" style="--i:${i}"><rect x="${x - w / 2}" y="${y - 23}" width="${w}" height="46" rx="8"/><text x="${x}" y="${y + 10}">${z.name}</text></g>`; }).join('');
      }
    };
  };
  window.CIRCUIT = { map, air, startLine: T.air.line[0] };
})();
