/* Typeset visible Maths questions locally. The existing formatter owns the question
   syntax and supplies a readable first paint, including when KaTeX is unavailable. */
(function () {
  const A = window.A;
  const recent = new Map();
  let chars = 0, loading, observer;

  A.questionMath = (s, subjectId) => {
    // Comp Sci text is code, SQL and binary: no maths typesetting, so SELECT * keeps its star and 12-bit its hyphen
    if (subjectId === 'cs') return A.esc(String(s == null ? '' : s));
    const html = A.mathHtml(s);
    if (subjectId !== 'maths') return html;
    // Reuse recent rows synchronously when marking a paper redraws the page.
    const hit = recent.get(html);
    return hit || '<span class="q-maths pending">' + html + '</span>';
  };

  function load() {
    if (!loading) {
      const css = document.createElement('link'), js = document.createElement('script');
      css.rel = 'stylesheet';
      css.href = 'vendor/katex/katex.min.css';
      js.src = 'vendor/katex/katex.min.js';
      loading = Promise.all([css, js].map(el => new Promise(resolve => {
        el.onload = () => resolve(true);
        el.onerror = () => resolve(false);
        document.head.append(el);
      }))).then(results => results.every(Boolean));
    }
    return loading;
  }
  A.loadKatex = load; // true once window.katex is there. Lessons (v4/lessons.js) use it too

  // Only emit known symbols and fixed commands. Never interpret pasted text as TeX.
  const functions = /^(?:sin|cos|tan|sec|cot|arcsin|arccos|arctan|log|ln|exp|lim|int)$/;
  function symbol(s) {
    if (functions.test(s)) return '\\' + s + ' ';
    if (s === 'cosec') return '\\operatorname{cosec}';
    if (s === 'sd') return '\\mathrm{sd}';
    if (s === '~') return '\\sim ';
    if (s === '%') return '\\%';
    if (/^d[xtuyrvshmA-Z]$/.test(s)) return s;
    if (/^(?:kg|cm|km|mm|ms|kN)$/.test(s)) return '\\,\\mathrm{' + s + '}';
    if (/^(?:[a-zA-Z]|[A-Z]{2,3}|xy|yx|hx|ax|[ABb]x|ab|ac|np|nq|uv|vu|kt|k[A-Z]e?|[A-Z]e)$/.test(s)) return s;
    if (/^[\d.]+$/.test(s) && s !== '.') return s;
    if (/^[πθαβμσλφΦρδΔ∞±×≠≤≥→−=+*/()<>[\]|!'°]$/.test(s)) return s;
    if (/^[ \t\u00a0\u2060]+$/.test(s)) return ' ';
    return null;
  }

  // Walk the small set of elements produced by diagrams.js. Reuse its decisions
  // about e.g. x^3/2 versus x^(3/2), nested roots and the order of limits.
  function tokens(node) {
    const out = [];
    for (const n of node.childNodes) {
      if (n.nodeType === 3) {
        for (const s of n.data.match(/[A-Za-z]+|\d+(?:\.\d+)?|[ \t\u00a0\u2060]+|[\s\S]/g) || []) {
          out.push({ raw: A.esc(s), tex: symbol(s) });
        }
      } else if (n.className === 'nw' || n.className === 'bigp') {
        out.push(...tokens(n));
      } else {
        out.push({ raw: n.outerHTML, tex: structure(n) });
      }
    }
    return out;
  }

  function structure(n) {
    const a = n.firstElementChild, b = n.lastElementChild;
    const inner = el => {
      if (el.textContent === 'inf' || el.textContent === '∞') return '\\infty ';
      const parts = tokens(el);
      for (const p of parts) {
        if (p.raw === 'sum') p.tex = '\\sum ';
        if (p.raw === 'mean') p.tex = '\\mathrm{mean}';
      }
      if (parts.some(p => p.tex === null)) throw new Error('Unrecognised maths');
      return parts.map(p => p.tex).join('').trim();
    };
    const limits = el => '_{' + inner(el.lastElementChild) + '}^{' + inner(el.firstElementChild) + '}';
    if (n.tagName === 'SUP') return '^{' + inner(n) + '}';
    if (n.tagName === 'SUB') return '_{' + inner(n) + '}';
    switch (n.className) {
      case 'binom': case 'frac': return '\\' + n.className + '{' + inner(a) + '}{' + inner(b) + '}';
      case 'sqrt': return '\\sqrt{' + inner(b) + '}';
      case 'vec': return '\\overrightarrow{' + inner(n) + '}';
      case 'int': return '\\int ' + (a === b ? '' : limits(b));
      case 'sumop': return '\\sum' + limits(n);
      case 'lims ev': return limits(n);
      default: return null;
    }
  }

  function format(parts) {
    let html = '';
    for (let i = 0; i < parts.length;) {
      const first = parts[i];
      if (!first.tex || first.tex === ' ' || (/^[aAI]$/.test(first.tex) && parts[i + 1]?.tex === ' ' &&
          !/^[=<>≤≥≠+−×]$/.test(parts[i + 2]?.tex))) {
        html += first.raw;
        i++;
        continue;
      }
      let end = i + 1;
      while (end < parts.length && parts[end].tex !== null) end++;
      while (parts[end - 1].tex === ' ') end--;
      const run = parts.slice(i, end);
      let tex = run.map(p => p.tex).join('').trim();
      // Space the differential after an integrand, not inside dy/dx.
      tex = tex.replace(/ (d[xtuyrvshmθ])\b/g, ' \\,$1')
        .replace(/(\d) ([mNsgh])\b/g, '$1\\,\\mathrm{$2}')
        .replace(/(\\mathrm\{(?:m|kg)\}) ([ms])\b/g, '$1\\,\\mathrm{$2}');
      // Keep isolated numbers, punctuation and labels in the surrounding text face.
      if (/^[\d. ]+$/.test(tex) || !/[a-zA-Z0-9παβθλμσΦφρδΔ]/.test(tex)) {
        html += run.map(p => p.raw).join('');
      } else {
        const tall = /\\(?:int|sum|frac|binom)\b/.test(tex);
        if (tall) {
          // Coordinates and parenthetical prose can span separate runs.
          let depth = 0;
          for (const c of tex) {
            if (c === '(' || c === '[') depth++;
            if (c === ')' || c === ']') depth--;
            if (depth < 0) break;
          }
          if (!depth) tex = tex.replace(/[([]/g, '\\left$&').replace(/[)\]]/g, '\\right$&');
          tex = '\\displaystyle ' + tex;
        }
        const ownLine = parts[i - 1]?.raw === '\n' && (!parts[end] || parts[end].raw === '\n');
        if (ownLine) html += '<span class="q-equation">';
        html += window.katex.renderToString(tex, {
          trust: false, strict: 'error', throwOnError: true, maxExpand: 200, maxSize: 10
        });
        if (ownLine) html += '</span>';
      }
      i = end;
    }
    return html;
  }

  function typeset(el) {
    if (!el.isConnected || !el.classList.contains('pending')) return;
    el.classList.remove('pending');
    const key = el.innerHTML;
    if (key.length > 8192) return;
    let result;
    try {
      result = format(tokens(el));
    } catch {
      return; // Unusual notation or incomplete bank preview. Keep the original row intact.
    }
    el.innerHTML = result;
    if (recent.has(key)) return;
    const html = '<span class="q-maths">' + result + '</span>';
    recent.set(key, html);
    chars += html.length;
    while (recent.size > 160 || chars > 1000000) {
      const oldest = recent.keys().next().value;
      chars -= recent.get(oldest).length;
      recent.delete(oldest);
    }
  }

  // sets every row under root now, seen or not (v4/keep.js, for papers going to Space)
  A.typesetNow = async root => {
    if (root.querySelector('.q-maths.pending') && await load()) root.querySelectorAll('.q-maths.pending').forEach(typeset);
  };
  A.mountQuestionMath = root => {
    if (observer) observer.disconnect();
    const rows = root.querySelectorAll('.q-maths.pending');
    if (!rows.length || !window.IntersectionObserver) return;
    const pending = new Set();
    let running = false;
    function frame() {
      if (observer !== current) return;
      const start = performance.now();
      for (const el of pending) {
        pending.delete(el);
        current.unobserve(el);
        typeset(el);
        if (performance.now() - start >= 6) break;
      }
      if (pending.size) requestAnimationFrame(frame);
      else running = false;
    }
    const current = observer = new IntersectionObserver(entries => {
      for (const e of entries) {
        if (e.isIntersecting) pending.add(e.target);
        else pending.delete(e.target);
      }
      if (!running && pending.size) {
        running = true;
        load().then(ok => {
          if (ok) requestAnimationFrame(frame);
          else current.disconnect();
        });
      }
    }, { rootMargin: '180px' });
    rows.forEach(el => current.observe(el));
  };
})();
