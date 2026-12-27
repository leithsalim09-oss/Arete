/* The circuit in the page: draws the exported centre line (track.js) with turn numbers.
   While you sit, it shows every car in its team colour. When you mark, the lap is the whole paper, so half way round is half the marks. */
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
    host.innerHTML = `<svg viewBox="${o.box || '0 0 2600 1100'}" role="img" aria-label="Track map"><image href="sim/img/top.webp" width="2600" height="1100"/>
      <path class="edge" d="${path(V.line, 0, 1)}" stroke-width="${w * 2.1}"/>
      ${o.live ? `<path class="sec" d="${path(V.line, 0, 1)}" stroke-width="${w * 0.55}"/>` : ''}${sectors.map((s, i) => `<path class="sec" data-s="${i}" d="${path(V.line, s.a, s.b)}" stroke-width="${w}"/>`).join('')}
      ${o.live ? `<path class="mine" pathLength="1" stroke-dasharray="0 2" d="${path(V.line, 0, 1)}" stroke-width="${w}"/>` : ''}
      ${sectors.map((s) => `<path class="cut" d="${cut(V.line, s.a, w * 2.4)}" stroke-width="${w * 0.5}"/>`).join('')}
      ${o.turns ? turns(V, 'tn') + `<text class="tn pl" x="${V.line[0][0]}" y="${V.line[0][1] + 66}">Start</text><text class="tn pl" x="610" y="862">Pit lane</text>` : ''}
      ${o.live ? o.live.map((c) => `<g class="car rival" style="--c:${c}"><circle r="${w * 1.7}"/></g>`).join('') + `<g class="car you"><circle r="${w * 4.6}" class="halo"/><circle r="${w * 2.3}"/></g>` : ''}</svg>`;
    const you = host.querySelector('.you'), mine = host.querySelector('.mine'), rivals = host.querySelectorAll('.rival'), put = (g, f) => { const p = pt(V.line, f); g.setAttribute('transform', `translate(${p[0].toFixed(1)} ${p[1].toFixed(1)})`); };
    return {
      host, move(me, them) { if (you) { put(you, me); mine.setAttribute('stroke-dasharray', `${(((me % 1) + 1) % 1).toFixed(4)} 2`); rivals.forEach((g, i) => { g.style.display = them[i] < 0 ? 'none' : ''; put(g, Math.max(0, them[i])); }); } },
      paint(c) { host.querySelectorAll('.sec').forEach((s, i) => { s.dataset.c = c[i] || ''; }); }
    };
  };
  window.CIRCUIT = { map };
})();
