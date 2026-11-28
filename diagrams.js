/* Draws what a question describes: maths in plain text, economics diagrams, logic circuits, code blocks.
   Claude writes a few lines of description. Areté draws it the same way every time. */
(function () {
  const A = window.A;
  const esc = A.esc;

  /* ---------- plain-text maths to readable HTML ---------- */
  A.mathHtml = (s) => {
    let t = esc(s);
    t = t.replace(/\^\(([^)]+)\)/g, '<sup>$1</sup>').replace(/\^(-?[A-Za-z0-9.]+)/g, '<sup>$1</sup>');
    t = t.replace(/_\(([^)]+)\)/g, '<sub>$1</sub>').replace(/(^|[^A-Za-z])_([A-Za-z0-9]+)/g, '$1<sub>$2</sub>').replace(/([A-Za-z])_([0-9]+)/g, '$1<sub>$2</sub>');
    t = t.replace(/\bsqrt\(/g, '√(').replace(/\\int\b/g, '∫');
    t = t.replace(/&lt;=/g, '≤').replace(/&gt;=/g, '≥').replace(/!=/g, '≠').replace(/\bpi\b/g, 'π').replace(/\btheta\b/g, 'θ').replace(/\balpha\b/g, 'α');
    return t;
  };

  /* ---------- sanitise an SVG that Claude wrote by hand ---------- */
  const cleanSvg = (s) => String(s || '').replace(/<script[\s\S]*?<\/script>/gi, '').replace(/<foreignObject[\s\S]*?<\/foreignObject>/gi, '').replace(/\son[a-z]+\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)/gi, '').replace(/javascript:/gi, '');

  const sub = (label) => esc(label).replace(/([A-Za-z])(\d)$/, '$1<tspan baseline-shift="sub" font-size="9">$2</tspan>');

  /* ---------- economics: curves, points, guides, shifts ---------- */
  const X = (x) => 56 + x * 2.9;
  const Y = (y) => 246 - y * 2.2;
  const inter = (a, b) => {
    const m1 = (a[1][1] - a[0][1]) / (a[1][0] - a[0][0] || 1e-9), m2 = (b[1][1] - b[0][1]) / (b[1][0] - b[0][0] || 1e-9);
    const c1 = a[0][1] - m1 * a[0][0], c2 = b[0][1] - m2 * b[0][0];
    if (a[1][0] === a[0][0]) return [a[0][0], m2 * a[0][0] + c2];
    if (b[1][0] === b[0][0]) return [b[0][0], m1 * b[0][0] + c1];
    const x = (c2 - c1) / (m1 - m2);
    return [x, m1 * x + c1];
  };
  const axes = (s) => {
    const F = 'font-family="Inter Tight, sans-serif"';
    let o = `<svg viewBox="0 0 380 290" role="img" aria-label="${esc(s.alt || 'Diagram')}"><defs><marker id="dah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#B9ADFF"/></marker></defs>`;
    o += '<line x1="56" y1="246" x2="56" y2="14" stroke="#8DA3AB" stroke-width="1.5"/><line x1="56" y1="246" x2="360" y2="246" stroke="#8DA3AB" stroke-width="1.5"/>';
    o += `<text x="12" y="130" fill="#8DA3AB" font-size="12" ${F} transform="rotate(-90 12 130)" text-anchor="middle">${esc(s.yLabel || '')}</text><text x="208" y="276" fill="#8DA3AB" font-size="12" ${F} text-anchor="middle">${esc(s.xLabel || '')}</text>`;
    const by = {};
    (s.curves || []).forEach((c) => {
      if (!c || !Array.isArray(c.pts) || c.pts.length < 2) return;
      by[c.id] = c.pts;
      const p = c.pts, col = c.color || '#E7EEF0';
      o += `<line x1="${X(p[0][0])}" y1="${Y(p[0][1])}" x2="${X(p[1][0])}" y2="${Y(p[1][1])}" stroke="${esc(col)}" stroke-width="2.4" stroke-linecap="round"${c.dashed ? ' stroke-dasharray="5 4"' : ''}/>`;
      o += `<text x="${X(p[1][0]) + (c.dx == null ? 6 : c.dx)}" y="${Y(p[1][1]) + (c.dy == null ? 4 : c.dy)}" fill="${esc(col)}" font-size="13" ${F}>${sub(c.label || c.id)}</text>`;
    });
    (s.shifts || []).forEach((h) => {
      const a = by[h.from], b = by[h.to]; if (!a || !b) return;
      const t = h.at == null ? 0.6 : h.at, pt = (l) => [l[0][0] + (l[1][0] - l[0][0]) * t, l[0][1] + (l[1][1] - l[0][1]) * t], f = pt(a), g = pt(b);
      o += `<line x1="${X(f[0])}" y1="${Y(f[1])}" x2="${X(g[0]) - 4}" y2="${Y(g[1])}" stroke="#B9ADFF" stroke-width="1.6" marker-end="url(#dah)"/>`;
    });
    (s.points || []).forEach((p) => {
      const at = p.intersect ? (by[p.intersect[0]] && by[p.intersect[1]] ? inter(by[p.intersect[0]], by[p.intersect[1]]) : null) : p.at;
      if (!at) return;
      const x = X(at[0]), y = Y(at[1]);
      if (p.guides) {
        o += `<line x1="56" y1="${y}" x2="${x}" y2="${y}" stroke="#8DA3AB" stroke-dasharray="3 3"/><line x1="${x}" y1="246" x2="${x}" y2="${y}" stroke="#8DA3AB" stroke-dasharray="3 3"/>`;
        if (p.yTick) o += `<text x="50" y="${y + 4}" fill="#E7EEF0" font-size="12" text-anchor="end" ${F}>${sub(p.yTick)}</text>`;
        if (p.xTick) o += `<text x="${x}" y="260" fill="#E7EEF0" font-size="12" text-anchor="middle" ${F}>${sub(p.xTick)}</text>`;
      }
      o += `<circle cx="${x}" cy="${y}" r="4.5" fill="#F0A89F"/>${p.label ? `<text x="${x + 8}" y="${y - 8}" fill="#F7D6CF" font-size="13" font-weight="600" ${F}>${sub(p.label)}</text>` : ''}`;
    });
    return o + '</svg>';
  };

  /* ---------- computer science: logic circuit ---------- */
  const logic = (s) => {
    const W = { AND: 38, OR: 38, NOT: 36 }, pos = {};
    let o = `<svg viewBox="0 0 420 220" role="img" aria-label="${esc(s.alt || 'Logic circuit')}">`;
    (s.inputs || []).forEach((n) => { pos[n.id] = { out: [40, n.y] }; o += `<text x="14" y="${n.y + 5}" fill="#E7EEF0" font-size="14" font-family="JetBrains Mono, monospace">${esc(n.id)}</text>`; });
    const gates = {};
    (s.gates || []).forEach((g) => { if (!W[g.type]) return; gates[g.id] = g; g.ins = g.type === 'NOT' ? [[g.x, g.y + 20]] : [[g.x, g.y + 12], [g.x, g.y + 28]]; g.out = [g.x + W[g.type], g.y + 20]; });
    const src = (id) => (pos[id] ? pos[id].out : gates[id] ? gates[id].out : null);
    const wire = (a, b) => { const mx = (a[0] + b[0]) / 2; return `<path d="M${a[0]} ${a[1]} H${mx} V${b[1]} H${b[0]}" fill="none" stroke="#8DA3AB" stroke-width="1.6"/>`; };
    Object.keys(gates).forEach((k) => { const g = gates[k]; (g.from || []).forEach((id, i) => { const a = src(id); if (a && g.ins[i]) o += wire(a, g.ins[i]); }); });
    Object.keys(gates).forEach((k) => {
      const g = gates[k], t = `translate(${g.x},${g.y})`, st = 'fill="rgba(247,214,207,0.08)" stroke="#F7D6CF" stroke-width="1.8"';
      if (g.type === 'AND') o += `<path transform="${t}" d="M0 0 H18 A20 20 0 0 1 18 40 H0 Z" ${st}/>`;
      else if (g.type === 'OR') o += `<path transform="${t}" d="M0 0 Q22 0 38 20 Q22 40 0 40 Q12 20 0 0 Z" ${st}/>`;
      else o += `<path transform="${t}" d="M0 0 L28 20 L0 40 Z" ${st}/><circle transform="${t}" cx="32" cy="20" r="4" ${st}/>`;
      o += `<text x="${g.x + (g.type === 'NOT' ? 3 : 12)}" y="${g.y + 24}" fill="#8DA3AB" font-size="8" font-family="JetBrains Mono, monospace" letter-spacing="0.3">${g.type}</text>`;
    });
    const og = s.output && gates[s.output.from];
    if (og) o += `<line x1="${og.out[0]}" y1="${og.out[1]}" x2="${og.out[0] + 50}" y2="${og.out[1]}" stroke="#8DA3AB" stroke-width="1.6"/><text x="${og.out[0] + 58}" y="${og.out[1] + 5}" fill="#F0A89F" font-size="15" font-weight="600" font-family="JetBrains Mono, monospace">${esc(s.output.label || 'Q')}</text>`;
    return o + '</svg>';
  };

  A.diagramHtml = (d, caption) => {
    if (!d || typeof d !== 'object') return '';
    let svg = '';
    if (d.type === 'axes') svg = axes(d); else if (d.type === 'logic') svg = logic(d); else if (d.type === 'svg' && d.svg) svg = cleanSvg(d.svg); else return '';
    return `<figure class="dia"><figcaption class="mono">${esc(caption || 'Figure 1')}</figcaption>${svg}</figure>`;
  };
  A.codeHtml = (lines) => (Array.isArray(lines) && lines.length ? `<div class="code" role="region" aria-label="Code">${lines.map((l, i) => `<div><i>${i + 1}</i>${esc(l)}</div>`).join('')}</div>` : '');
})();
