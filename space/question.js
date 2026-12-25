/* Getting a question in and a page out. Reads what ChatGPT puts on the clipboard (Markdown with LaTeX, or a copied web page, or a
   picture), sets it like an exam question, guesses its topic, and draws a page to a clean picture. */
(function () {
  const Q = (window.Q = {});
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  Q.esc = esc;

  /* ---------- a copied web page back to Markdown, with its maths ---------- */
  Q.fromHtml = (html) => {
    const doc = new DOMParser().parseFromString(html, 'text/html'), kids = (n, d) => [...n.childNodes].map((c) => walk(c, d)).join('');
    const walk = (n, d) => {
      if (n.nodeType === 3) return n.nodeValue.replace(/\s+/g, ' ');
      if (n.nodeType !== 1 || /^(SCRIPT|STYLE|BUTTON|SVG|HEAD)$/i.test(n.tagName)) return '';
      const cls = n.getAttribute('class') || '', tex = /\bkatex\b|\bmath\b|MathJax/i.test(cls) || n.tagName === 'MATH' || n.tagName === 'math' ? n.querySelector('annotation[encoding="application/x-tex"]') : null;
      if (tex) return /katex-display/.test(cls) || n.closest('.katex-display') ? `\n\n\\[${tex.textContent.trim()}\\]\n\n` : `\\(${tex.textContent.trim()}\\)`;
      const t = n.tagName.toLowerCase();
      if (t === 'br') return '\n';
      if (t === 'pre') return '\n\n```\n' + n.textContent.replace(/\n$/, '') + '\n```\n\n';
      if (t === 'code') return '`' + n.textContent + '`';
      if (t === 'strong' || t === 'b') { const x = kids(n, d).trim(); return x && n.style.fontWeight !== 'normal' ? `**${x}**` : kids(n, d); }
      if (/^h[1-6]$/.test(t)) return '\n\n### ' + kids(n, d).trim() + '\n\n';
      if (t === 'li') { const o = n.parentNode && n.parentNode.tagName === 'OL'; return '\n' + (o ? [...n.parentNode.children].indexOf(n) + (n.parentNode.start || 1) + '. ' : '- ') + kids(n, d).trim(); }
      if (t === 'tr') return '\n| ' + [...n.children].map((c) => kids(c, d).trim().replace(/\n+/g, ' ')).join(' | ') + ' |' + (n.querySelector('th') ? '\n|' + ' --- |'.repeat(n.children.length) : '');
      if (/^(p|div|ul|ol|table|section|article|blockquote)$/.test(t)) return '\n\n' + kids(n, d) + '\n\n';
      return kids(n, d);
    };
    return walk(doc.body, 0).replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
  };
  // the better of the two things on the clipboard
  Q.pick = (plain, html) => {
    const tex = /\\\(|\\\[|\$[^$]+\$|\\frac|\\int/.test(plain || '');
    if (html && !tex && /x-tex|<table|<li|<pre/i.test(html)) { const t = Q.fromHtml(html); if (t) return t; }
    return (plain || (html ? Q.fromHtml(html) : '')).trim();
  };

  /* ---------- text to a set question ---------- */
  const tex = (t, display) => { try { return katex.renderToString(t.trim(), { displayMode: display, throwOnError: true, output: 'html', strict: false }); } catch (_) { return `<code>${esc(t.trim())}</code>`; } };
  const looksTex = (t) => /\\[a-zA-Z]+|[\^_=]/.test(t);
  // "x^2 + sqrt(x)" typed plainly
  const plainTex = (t) => t.replace(/sqrt\(([^()]+)\)/g, '\\sqrt{$1}').replace(/\^\(([^()]+)\)/g, '^{$1}').replace(/\^(-?\w{2,})/g, (m, a) => (/^-?\d+[a-z]?$/.test(a) ? `^{${a}}` : m)).replace(/\b(sin|cos|tan|ln|log|pi|theta)\b/g, '\\$1 ').replace(/\*/g, '\\times ');
  Q.html = (src) => {
    const kept = [], keep = (h) => `\u0001${kept.push(h) - 1}\u0001`;
    let s = String(src).replace(/\r\n?/g, '\n').replace(/[\u200b\u2060\ufeff]/g, '').replace(/\u00a0/g, ' ').replace(/\u0001/g, '');
    s = s.replace(/```[^\n]*\n([\s\S]*?)```/g, (_, c) => `\n\n${keep(`<pre>${esc(c.replace(/\n$/, ''))}</pre>`)}\n\n`).replace(/`([^`\n]+)`/g, (_, c) => keep(`<code>${esc(c)}</code>`));
    let marked = false; const disp = (t) => `\n\n${keep(`<div class="eq">${tex(t, true)}</div>`)}\n\n`;
    s = s.replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => { marked = true; return disp(t); }).replace(/\\\[([\s\S]+?)\\\]/g, (_, t) => { marked = true; return disp(t); }).replace(/\\\(([\s\S]+?)\\\)/g, (_, t) => { marked = true; return keep(tex(t)); });
    s = s.replace(/\$(?!\s)([^$\n]+?)(?<!\s)\$(?!\d)/g, (m, t) => (!looksTex(t) && /[a-z]{3,}\s+[a-z]{2,}/i.test(t) ? m : ((marked = true), keep(tex(t))))); // "$5 to $10" is money
    // the copy button on some phones drops the backslashes: [ … ] alone on its lines, or ( \frac… )
    s = s.replace(/^\s*\[\s*\n?([^\]\n]*(?:\n[^\]\n]+)*)\n?\s*\]\s*$/gm, (m, t) => (looksTex(t) ? disp(t) : m));
    if (!marked) {
      let out = '', i = 0; // balanced brackets holding a LaTeX command
      while (i < s.length) {
        if (s[i] === '(') { let d = 0, j = i; for (; j < s.length && s[j] !== '\n'; j++) { if (s[j] === '(') d++; else if (s[j] === ')' && !--d) break; } const t = s.slice(i + 1, j); if (!d && s[j] === ')' && /\\[a-zA-Z]+/.test(t)) { out += keep(tex(t)); i = j + 1; continue; } }
        out += s[i++];
      }
      s = out.replace(/(^|[\s,])((?:[\w().+\-*/=]|sqrt)*(?:\^|sqrt\()[\w^().+\-*/=]*[\w)])(?:(\s[=+\-]\s)([\w^().+\-*/=]*[\w)]))*(?=[\s,.;:?]|$)/g, (m, a) => a + keep(tex(plainTex(m.slice(a.length)))));
    }
    const inline = (t) => esc(t).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/(^|[^*\w])\*([^*\n]+)\*(?!\w)/g, '$1<em>$2</em>').replace(/\\([_*#$%&])/g, '$1');
    const line = (t) => { // "(3 marks)" goes to the margin, as it does on a paper
      const bare = t.replace(/\*\*/g, ''); if (/^\(?\s*total\b.*\d+\s*marks?\)?\.?$/i.test(bare.trim())) return `<div class="tot">${inline(bare.trim())}</div>`;
      const m = t.match(/^([\s\S]*?)\s*(?:\*\*|\*)?\s*[[(]\s*(\d{1,2})\s*(marks?)?\s*[\])]\s*(?:\*\*|\*)?\s*$/i);
      return m && (m[3] || /[\s.\u0001]$|^$/.test(m[1] + (t[m[1].length] || ''))) ? `${inline(m[1])}<b class="mk">(${m[2]})</b>` : inline(t);
    };
    const out = [], rows = s.split('\n'); let i = 0;
    const part = /^\s*(?:[-*]\s+)?(?:\*\*)?\(?((?:[a-h]|i{1,3}|iv|v)\)|\((?:[a-h]|i{1,3}|iv|v)\))(?:\*\*)?\s*(.*)$/;
    while (i < rows.length) {
      const r = rows[i]; if (!r.trim()) { i++; continue; }
      if (/^\s*\|.*\|\s*$/.test(r)) {
        const t = []; while (i < rows.length && /^\s*\|.*\|\s*$/.test(rows[i])) t.push(rows[i++].trim().slice(1, -1).split('|').map((c) => c.trim()));
        const head = t[1] && t[1].every((c) => /^:?-+:?$/.test(c)); if (head) t.splice(1, 1);
        out.push('<table>' + t.map((c, n) => '<tr>' + c.map((v) => (head && !n ? `<th>${inline(v)}</th>` : `<td>${inline(v)}</td>`)).join('') + '</tr>').join('') + '</table>'); continue;
      }
      if (/^\s*([-*_])\1{2,}\s*$/.test(r)) { i++; continue; }
      const h = r.match(/^\s*#{1,6}\s+(.*)$/); if (h) { out.push(`<h4>${inline(h[1].replace(/\*\*/g, ''))}</h4>`); i++; continue; }
      const p = r.match(part), li = !p && r.match(/^\s*(?:([-*•])|(\d+)[.)])\s+(.*)$/);
      const take = (first) => { const b = [first]; i++; while (i < rows.length && rows[i].trim() && !part.test(rows[i]) && !/^\s*([-*•]|\d+[.)]|#{1,6}|\|)\s/.test(rows[i]) && !/^\s*\(?\*{0,2}total/i.test(rows[i])) b.push(rows[i++]); return b.join('\n').split('\n').map(line).join('<br>'); };
      if (p) out.push(`<div class="part"><b>${esc(p[1].replace(/^\(?/, '('))}</b><div>${take(p[2])}</div></div>`);
      else if (li) out.push(`<div class="part li"><span>${li[1] ? '•' : esc(li[2]) + '.'}</span><div>${take(li[3])}</div></div>`);
      else out.push(`<p>${take(r)}</p>`);
    }
    return out.join('').replace(/\u0001(\d+)\u0001/g, (_, n) => kept[n]).replace(/<p>(<(?:div class="eq"|pre)>?[\s\S]*?(?:<\/div>|<\/pre>))<\/p>/g, '$1');
  };
  Q.marks = (src) => { let n = 0; const s = String(src), tot = s.match(/total[^\n]*?(\d+)\s*marks/i); if (tot) return +tot[1]; s.replace(/[[(]\s*(\d{1,2})\s*marks?\s*[\])]/gi, (_, a) => { n += +a; }); if (!n) s.split('\n').forEach((l) => { const m = l.match(/\s\(?\*{0,2}\((\d{1,2})\)\*{0,2}\s*$/); if (m) n += +m[1]; }); return n; };
  // "4/5" or "4 out of 5" in a reply that marks the page
  Q.score = (src) => {
    const s = String(src).replace(/\*|\\\(|\\\)/g, ''), hit = [...s.matchAll(/(\d{1,2})\s*(?:\/|out of)\s*(\d{1,2})(?:\s*(marks?))?/gi)].filter((m) => +m[1] <= +m[2] && +m[2] > 1), word = /mark|score|total|grade|full marks/i;
    const best = hit.find((m) => m[3] || word.test(s.slice(Math.max(0, m.index - 24), m.index))) || null; return best ? { got: +best[1], of: +best[2] } : null;
  };

  /* ---------- which topic is this? ---------- */
  const KEYS = {
    'm|1.1.0': 'proof by|prove by|contradiction|counter.?example|exhaustion', 'm|1.2.1': 'surds?|rationalis', 'm|1.2.2': 'quadratic|discriminant|complet\\w+ the square', 'm|1.2.3': 'simultaneous', 'm|1.2.4': 'inequalit|set of values', 'm|1.2.5': 'factor theorem|polynomial|remainder', 'm|1.2.7': 'inverse function|f\\^?\\{?-1|fg\\(|gf\\(|composite', 'm|1.2.8': 'transformation|stretch|translat', 'm|1.2.9': 'partial fractions?',
    'm|1.3.0': 'perpendicular|gradient of the line|straight line', 'm|1.3.1': 'circle|radius|tangent to the circle', 'm|1.3.2': 'parametric', 'm|1.4.0': 'binomial expansion|ascending powers', 'm|1.4.2': '\\\\sum', 'm|1.4.3': 'arithmetic (series|sequence|progression)|common difference', 'm|1.4.4': 'geometric (series|sequence|progression)|common ratio|sum to infinity',
    'm|1.5.0': 'sector|sine rule|cosine rule|radians|arc length', 'm|1.5.1': 'small.?angle|is small', 'm|1.5.3': '\\\\sec|cosec|\\\\cot|arcsin|arccos|arctan', 'm|1.5.5': 'r\\s*\\\\?(sin|cos)\\s*\\(|double angle|\\\\alpha', 'm|1.5.6': 'solve[^.]*(\\\\|\\b)(sin|cos|tan)\\b', 'm|1.6.1': 'exponential model|initial (value|population|mass|temperature)', 'm|1.6.3': 'laws of log|\\\\log', 'm|1.6.6': 'half.?life|decay',
    'm|1.7.0': 'first principles', 'm|1.7.2': 'stationary|turning point|maximum|minimum|normal to the curve|tangent to the curve|point of inflection', 'm|1.7.3': 'chain rule|product rule|quotient rule|differentiate|\\\\frac\\{dy\\}\\{dx\\}|\\\\frac\\{\\\\mathrm', 'm|1.7.4': 'implicit', 'm|1.8.2': '\\\\int_|area (of|under|bounded)|finite region', 'm|1.8.4': 'substitution|u\\s*=', 'm|1.8.7': 'by parts|integration by parts|\\\\int[^\\n]{0,24}x[^\\n]{0,14}(e\\^|\\\\ln|\\\\sin|\\\\cos)', 'm|1.8.6': 'differential equation', 'm|1.9.1': 'iterat|x_\\{?n\\+1', 'm|1.9.2': 'newton.?raphson', 'm|1.9.3': 'trapezium', 'm|1.10.0': '\\\\overrightarrow|\\\\vec|\\\\mathbf\\{[ijk]\\}|vectors?',
    'm|2.4.0': 'binomial distribution|b\\(\\d+', 'm|2.4.1': 'normal(ly)? distribut|n\\(\\\\mu', 'm|2.3.1': 'conditional probability|given that .* probability', 'm|2.5.1': 'hypothes|significance level', 'm|3.7.2': 'constant acceleration|suvat|decelerat', 'm|3.7.4': 'projectile|projected', 'm|3.8.5': 'friction|rough', 'm|3.8.3': 'pulley|connected particles', 'm|3.9.0': 'moments?|uniform rod',
    'c|Boolean logic': 'boolean|karnaugh|logic gate|truth table|de morgan|xor|\\\\overline|\\\\lnot', 'c|Recursion': 'recurs', 'c|Object-oriented programming': 'class diagram|inheritance|polymorphism|encapsulation|object.oriented', 'c|Sorting algorithms': 'bubble sort|quick ?sort|merge sort|insertion sort', 'c|Searching algorithms': 'binary search|linear search', 'c|Graph and path algorithms': "dijkstra|shortest path|a\\* algorithm|breadth.first|depth.first", 'c|Complexity and Big O': 'big.?o|time complexity|o\\(n', 'c|Stacks and queues': 'stack|queue|\\blifo\\b|\\bfifo\\b', 'c|Linked lists': 'linked list', 'c|Trees': 'binary tree|traversal', 'c|Hash tables': 'hash', 'c|Databases and SQL': '\\bsql\\b|select \\S+ from|normalis|3nf|foreign key', 'c|Data representation': "two's complement|floating.point|hexadecimal|mantissa|denary", 'c|Networks': 'tcp|packet|protocol|router|topology', 'c|Computer architecture': 'fetch|register|cpu|pipelin|cache', 'c|Operating systems': 'operating system|paging|scheduling|interrupt', 'c|Cyber security': 'encrypt|malware|phishing|firewall',
    'e|Elasticity': 'elasticit|\\bped\\b|\\byed\\b|\\bpes\\b|\\bxed\\b', 'e|Perfect competition and monopoly': 'monopol(y|ist)|perfect(ly)? competit', 'e|Market structures': 'oligopol|cartel|kinked|game theory|contestab', 'e|Market failure': 'externalit|market failure|public good|merit good|demerit', 'e|Government intervention': 'subsid|minimum price|price ceiling|indirect tax|regulation', 'e|The labour market': 'wage|trade union|monopsony|labour market', 'e|Production, costs and revenue': 'economies of scale|marginal cost|average cost|marginal revenue', 'e|Aggregate demand and supply': 'aggregate demand|aggregate supply|multiplier|\\bad/as\\b|\\bsras\\b|\\blras\\b', 'e|Fiscal policy': 'fiscal|government spending|budget deficit|national debt', 'e|Financial markets and monetary policy': 'interest rate|monetary|quantitative easing|bank of england|money supply', 'e|Supply-side policies': 'supply.side', 'e|The international economy': 'exchange rate|balance of payments|tariff|globalis|current account|comparative advantage', 'e|Economic growth': 'economic growth|output gap|recession|economic cycle', 'e|Macroeconomic objectives and policy': 'inflation|unemployment|phillips', 'e|Income and wealth distribution': 'gini|lorenz|inequality|poverty', 'e|Price determination in a competitive market': 'equilibrium price|demand curve|supply curve|consumer surplus|producer surplus', 'e|Individual economic decision making': 'utility|nudge|behavioural|bounded rationality'
  };
  const topics = SUBJECTS.flatMap((s) => s.topics.map((t) => ({ ...t, sid: s.id, sname: s.name, color: s.color })));
  Q.topics = topics; Q.topic = (id) => topics.find((t) => t.id === id);
  const rules = Object.entries(KEYS).map(([k, v]) => { const [a, b] = k.split('|'), t = topics.find((x) => x.id[0] === a && (x.code === b || x.name === b)); return t && { id: t.id, re: new RegExp(v, 'gi') }; }).filter(Boolean);
  Q.rules = (src) => rules.map((r) => ({ id: r.id, n: [...String(src).matchAll(r.re)].reduce((a, m) => a + (m[0].length > 7 ? 1.6 : 1), 0) })).filter((r) => r.n).sort((a, b) => b.n - a.n); // guess.js uses these

  /* ---------- pictures ---------- */
  // trims the empty edge and turns a dark-mode screenshot black on white, so it sits on the paper
  Q.picture = async (blob) => {
    const url = URL.createObjectURL(blob), im = new Image(); im.src = url; await im.decode(); URL.revokeObjectURL(url);
    const k = Math.min(1, 1600 / im.naturalWidth), w = Math.round(im.naturalWidth * k), h = Math.round(im.naturalHeight * k), c = document.createElement('canvas'); c.width = w; c.height = h;
    const x = c.getContext('2d', { willReadFrequently: true }); x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); x.drawImage(im, 0, 0, w, h);
    const d = x.getImageData(0, 0, w, h), p = d.data; let sum = 0, n = 0; for (let i = 0; i < p.length; i += 404) { sum += p[i] * 0.3 + p[i + 1] * 0.59 + p[i + 2] * 0.11; n++; }
    if (sum / n < 80) {
      for (let i = 0; i < p.length; i += 4) { const m = 255 - Math.max(p[i], p[i + 1], p[i + 2]) - Math.min(p[i], p[i + 1], p[i + 2]); for (let j = 0; j < 3; j++) p[i + j] = Math.min(255, (p[i + j] + m) * 1.16); }
      x.putImageData(d, 0, 0);
    }
    const e = [p[0], p[1], p[2]]; let a = w, b = h, r = 0, u = 0;
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const o = (j * w + i) * 4; if (Math.abs(p[o] - e[0]) + Math.abs(p[o + 1] - e[1]) + Math.abs(p[o + 2] - e[2]) > 60) { if (i < a) a = i; if (i > r) r = i; if (j < b) b = j; if (j > u) u = j; } }
    if (r <= a || u <= b) { a = b = 0; r = w - 1; u = h - 1; }
    a = Math.max(0, a - 6); b = Math.max(0, b - 6); r = Math.min(w, r + 7); u = Math.min(h, u + 7);
    const o = document.createElement('canvas'); o.width = r - a; o.height = u - b; o.getContext('2d').drawImage(c, a, b, o.width, o.height, 0, 0, o.width, o.height);
    const wide = Math.min(616, Math.max(200, o.width / (devicePixelRatio > 1 || im.naturalWidth > 1500 ? 2 : 1.15)));
    return { k: 'i', v: o.toDataURL('image/png'), w: Math.round(wide), h: Math.round(wide * o.height / o.width) };
  };
  Q.blocks = (q) => (q || []).map((b) => (b.k === 'i' ? `<img src="${esc(b.v)}" width="${+b.w}" height="${+b.h}" alt="Pasted question">` : b.k === 'h' ? b.v : Q.html(b.v))).join('');

  /* ---------- set text drawn onto a canvas, glyph by glyph ---------- */
  // Browsers won't reliably turn HTML into a picture (Safari least of all), so this copies each piece of text, line and root sign across.
  Q.draw = (x, root, z = 1) => {
    const o = root.getBoundingClientRect(), X = (v) => (v - o.left) / z, Y = (v) => (v - o.top) / z, range = document.createRange(), num = parseFloat;
    const walk = (n) => {
      if (n.nodeType === 3) {
        if (!n.nodeValue.trim() && n.nodeValue !== '\u00a0') return;
        const cs = getComputedStyle(n.parentNode); if (cs.visibility === 'hidden' || +cs.opacity === 0) return;
        x.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; x.fillStyle = '#111'; x.textBaseline = 'alphabetic';
        const m = x.measureText('x'), up = m.fontBoundingBoxAscent, tall = up + m.fontBoundingBoxDescent;
        const put = (a, b) => { range.setStart(n, a); range.setEnd(n, b); const r = range.getClientRects()[0]; if (r) x.fillText(n.nodeValue.slice(a, b), X(r.left), Y(r.top) + ((r.height / z) - tall) / 2 + up); };
        range.selectNodeContents(n); const rects = range.getClientRects();
        if (cs.whiteSpace.startsWith('pre')) { let a = 0; n.nodeValue.split('\n').forEach((l) => { if (l.trim()) put(a, a + l.length); a += l.length + 1; }); }
        else if (rects.length === 1 && !/^\s|\s$|\s\s/.test(n.nodeValue)) put(0, n.length);
        else for (const w of n.nodeValue.matchAll(/\S+/g)) put(w.index, w.index + w[0].length);
        return;
      }
      if (n.nodeType !== 1) return; const cs = getComputedStyle(n); if (cs.display === 'none') return; const r = n.getBoundingClientRect(), t = n.tagName.toLowerCase();
      if (t === 'img') { x.drawImage(n, X(r.left), Y(r.top), r.width / z, r.height / z); return; }
      if (t === 'svg') {
        const vb = (n.getAttribute('viewBox') || '0 0 1 1').split(/\s+/).map(num), pa = n.getAttribute('preserveAspectRatio') || '', w = r.width / z, h = r.height / z, sl = /slice/.test(pa), kx = w / vb[2], ky = h / vb[3], k = sl ? Math.max(kx, ky) : Math.min(kx, ky), none = pa === 'none';
        const dx = /xMax/.test(pa) ? w - vb[2] * k : /xMid/.test(pa) || !pa ? (w - vb[2] * k) / 2 : 0, clip = n.closest('.hide-tail') || n, c = clip.getBoundingClientRect();
        x.save(); x.beginPath(); x.rect(X(c.left), Y(c.top), c.width / z, c.height / z); x.clip(); x.beginPath(); x.rect(X(r.left), Y(r.top), w, h); x.clip();
        x.translate(X(r.left) + (none ? 0 : dx), Y(r.top)); x.scale(none ? kx : k, none ? ky : k); x.translate(-vb[0], -vb[1]); x.fillStyle = '#111'; n.querySelectorAll('path').forEach((p) => x.fill(new Path2D(p.getAttribute('d')))); x.restore(); return;
      }
      x.fillStyle = '#111';
      const L = X(r.left), T = Y(r.top), w = r.width / z, h = r.height / z, bt = num(cs.borderTopWidth), bb = num(cs.borderBottomWidth), bl = num(cs.borderLeftWidth), br = num(cs.borderRightWidth);
      if (bt) x.fillRect(L, T, w, bt); if (bb) x.fillRect(L, T + h - bb, w, bb); if (bl) x.fillRect(L, T, bl, h); if (br) x.fillRect(L + w - br, T, br, h);
      n.childNodes.forEach(walk);
    };
    walk(root);
  };
  // the question and the ink on white, cropped to what is there. area: only this part of the sheet.
  Q.snap = (page, qEl, z, area, width = 1500) => {
    const W = Ink.W, list = page.s.filter((k) => k.k !== 't'), low = list.length ? Ink.all(list)[3] : 0, b = area || [0, 0, W, Math.max(low, page.q ? page.qh : 0, 120) + 26];
    let k = Math.min(width / W * (area ? Math.min(2, W / (b[2] - b[0])) : 1), 14000 / (b[3] - b[1])); k = Math.min(k, Math.sqrt(15e6 / ((b[2] - b[0]) * (b[3] - b[1]))));
    const c = document.createElement('canvas'); c.width = Math.round((b[2] - b[0]) * k); c.height = Math.round((b[3] - b[1]) * k);
    const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.setTransform(k, 0, 0, k, -b[0] * k, -b[1] * k);
    if (qEl && page.q) Q.draw(x, qEl, z);
    const lay = (kind) => list.filter((s) => (s.k === 'h') === kind).forEach((s) => Ink.paint(x, s, false));
    if (list.some((s) => s.k === 'h')) { const h = document.createElement('canvas'); h.width = c.width; h.height = c.height; const y = h.getContext('2d'); y.setTransform(x.getTransform()); list.filter((s) => s.k === 'h').forEach((s) => Ink.paint(y, s, false)); x.save(); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = Ink.HL; x.drawImage(h, 0, 0); x.restore(); }
    lay(false); return c;
  };
})();
