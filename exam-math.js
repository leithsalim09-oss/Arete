/* Maths on the exam sheet, set the way a printed Edexcel 9MA0 paper sets it (see docs/exam-sheet.md).
   Questions are stored as plain text (docs/question-format.md). A.mathHtml turns them into fractions, roots,
   powers and integral signs. This file then sets the type the way the real paper does:
   - letters that stand for numbers are italic (x, k, f(x), AB), words and functions (sin, ln) stay upright
   - units stay upright and apart from the letter they follow: "H m", "A m²", "v m s⁻¹", "40 m"
   - an equation on a line of its own is centred, and its domain sits after a wide gap with no comma:
     "f(x) = x² − 4x + 5      x ∈ ℝ"
   - "- " lists become the paper's bullet points
   - i and j in vectors are bold
   It works on plain HTML in Times, with no KaTeX, so a paper prints the same however far it has been scrolled. */
(function () {
  const A = window.A;

  const FUNCS = new Set('sin cos tan sec cosec cot arcsin arccos arctan sinh cosh tanh ln log exp lim max min mod'.split(' '));
  // units: always upright. Single letters only count as a unit after a number or after a letter for a quantity.
  const UNITS = new Set('cm km mm kg ml kV MW GW kW kPa hPa Pa mph kmh ms kN cl litres lux'.split(' '));
  const UNIT1 = new Set(['m', 's', 'g', 'N', 'J', 'W', 'h']);
  // short English words found in the bank. A run of letters of 4 or more is always a word.
  const WORDS = new Set(('tr kwh the of is and to in are at for on by has be not an all you its use it as one why day car two can set was or run ' +
    'out so box toy any no how up act may per if bar arc non new due sea end air bag tow hit age top van who bed but ten am pm hot nor odd ' +
    'do wet red ice bob bus way rod job aid he him lie bit app gas buy mug pie oil cup tea vat sam we my me get got let say see had his her ' +
    'she our yes off own too via etc old man men boy try put cut lot low big far few let ago lid pen tin jar fan sun ' +
    'fit now pay paid map gym lap tap nth rth go ore fee lit pet mat net hut kit van jam ham egg pan pot pit age ages arm leg ear eye dog cat cow pig hen fox bee ant bat bid bin bow bun cab cap cup cue dam den dig dip dry due dye end era fat fly fog fun fur gap gel gum gun hat hay hen hip hub hug ink inn jet job jog joy jug key kid lab law lay lap led map mid mix mud nap nut oak oar oat odd owe own pad paw pen pin pip pub pup rag ram ran rat raw rib rim rip rob row rub rug rum sad sat saw sew sip sit six ski sky son soy spy tab tax ten tie tip top two war was wax web wet win won zoo ' +
    'vet aim ace tub die dye icy ice hub bus gate jug pea peg ii iii iv vi vii viii ix xi iqr th st nd rd sum').split(' '));
  // after "a" these words mean "a" is a letter ("where a is", "a and b"), otherwise "a" is the article ("a positive constant")
  const AFTER_VAR = new Set('respectively makes is and or are to be has have was were must will can cannot so as in at on by of if for such that where when then than should satisfies satisfy lies represents equals'.split(' '));

  const LETTERS = /^[A-Za-z]+$/;
  const tokenise = (s) => s.match(/[A-Za-zé]*é[A-Za-zé]*|[A-Z]\u0304|[A-Za-z]+|\d+(?:\.\d+)?|\s+|[\s\S]/g) || [];

  // A line is display maths when it has maths in it and no words: "H = |A sin(bt + α)°|", "f(x) > x − 2k"
  const isWord = (w) => w.length >= 3 && !FUNCS.has(w.toLowerCase()) && !/^(?:sqrt|int|sum|pi|theta|alpha|beta|lambda|mu|sigma|phi|Phi|rho|delta|Delta|inf|infinity|choose|from|to|of)$/.test(w);
  const isDisplay = (line) => {
    const t = line.trim();
    if (!t || t.length > 140 || /^\(?[a-h]\)|^\((?:i|ii|iii|iv)\)/.test(t)) return false;
    if (!/[A-Za-z0-9]/.test(t)) return false;
    const words = t.match(/[A-Za-z]+/g) || [];
    if (words.some((w) => isWord(w) || (w.length === 2 && WORDS.has(w) && !/^(?:dx|dy|dt|du)$/.test(w)))) {
      // the integral in words ("the integral from 0 to 2 of ...") is still a display line
      if (!/^(?:the )?integral from /i.test(t) || /\b(?!integral\b|from\b|to\b|of\b|the\b)[a-z]{4,}\b/i.test(t.replace(/^(?:the )?integral from \S+ to \S+ of /i, ''))) return false;
    }
    return /[=<>≤≥≠≡∈]|<=|>=|\^|\/|sqrt|√|int|∫|sum|Σ|\(/.test(t) || /^[A-Za-z0-9 ()+\-−]+$/.test(t);
  };

  // ", x ∈ ℝ" and ", t ≥ 0" after an equation on its own line: the paper leaves a wide gap and no comma
  const GAP = '\uE000';
  // A run of spaces in such a line is the same gap: "f(x) = 16 − x^2   0 ≤ x ≤ 4"
  const domainGap = (line) => line.trim().replace(/\s{2,}/g, GAP)
    .replace(/,\s*(?=(?:[A-Za-zθ]|[A-Za-z]\(x\)|−?-?\d+(?:\.\d+)?)\s*(?:∈|>=|<=|!=|>|<|≥|≤|≠|=)\s*\S)/g, GAP);

  // vector questions write i and j as bold letters
  const isVectorText = (s) => /(?:^|[\s(+−-])(?:\d+(?:\.\d+)?|[a-z]|\d*t(?:\^(?:\d+|\([^()\n]*\)))?|\([^()\n]*\))?i\s*[+−-]\s*(?:\(?(?:\d+(?:\.\d+)?|[a-z]|\d*t(?:\^(?:\d+|\([^()\n]*\)))?)?\)?|\([^()\n]*\))j\b/.test(s);

  function classify(toks, display, vectors, names) {
    const prev = (i) => { for (let j = i - 1; j >= 0; j--) if (!/^\s+$/.test(toks[j].s)) return j; return -1; };
    const next = (i) => { for (let j = i + 1; j < toks.length; j++) if (!/^\s+$/.test(toks[j].s)) return j; return -1; };
    const spaced = (a, b) => b - a > 1; // a space between tokens a and b
    for (let i = 0; i < toks.length; i++) {
      const t = toks[i], w = t.s;
      if (/^[A-Z]\u0304$/.test(w)) { t.k = 'i'; continue; } // X̄, the sample mean
      if (!LETTERS.test(w)) continue;
      t.k = 'u';
      if (w === 's' && i > 1 && /^['’]$/.test(toks[i - 1].s) && /^[A-Za-zé]{2,}$/.test(toks[i - 2].s)) continue; // Priya's
      if (/^[A-Z][a-z]{2}$/.test(w) && !(toks[i + 1] && toks[i + 1].sup)) continue; // names: Ben, Mia
      const lw = w.toLowerCase(), p = prev(i), n = next(i);
      const ps = p >= 0 ? toks[p].s : '', ns = n >= 0 ? toks[n].s : '';
      if (t.sup) { t.k = UNITS.has(w) || FUNCS.has(w) ? 'u' : 'i'; continue; } // powers and subscripts: e^(2x), u_n
      if (FUNCS.has(w) || (w.length > 1 && UNITS.has(w))) continue;
      if (w === 'mg' && /^\d/.test(ps) && spaced(p, i)) continue; // 200 mg is milligrams, but 2mg and mg are mass times g
      // nth, rth: the letter is italic, the ending upright
      if (/^[a-z](?:th)$/.test(w) && w !== 'th') { t.k = 'ord'; continue; }
      if (names && w.length === 2 && names.has(w[1]) && /^[k-z]$/.test(w[0]) && !WORDS.has(w)) { t.k = 'cv'; continue; } // kb: a number times the vector b
      if (names && names.has(w) && !(ps === '(' && ns === ')') && !(n >= 0 && spaced(i, n) && LETTERS.test(ns) && ns.length >= 2 && !AFTER_VAR.has(ns.toLowerCase()))) { t.k = 'v'; continue; }
      // the vector AB is written with an arrow over it
      if (/^[A-Z]{2}$/.test(w) && /^vectors?$/i.test(ps)) { t.k = 'arrow'; continue; }
      if (vectors && (vectors === 'ij' ? /^t?[ij]$/ : /^(?:[a-hl-z])?[ijk]$/).test(w) && !(ps === '(' && ns === ')')) { t.k = w.length === 1 ? 'v' : 'cv'; continue; }
      if (w === 'C' && ps === '°' && !spaced(p, i)) continue; // 13 °C
      if (w.length === 1) {
        // units: 40 m, 50 m², H m, radius r cm, v m s⁻¹
        if (UNIT1.has(w) && p >= 0 && spaced(p, i)) {
          const pt = toks[p];
          const pp = prev(p), pps = pp >= 0 ? toks[pp].s : ',';
          if (/^\d/.test(pt.s) || pt.k === 'unit' || (vectors && pt.s === ')') || ((pt.k === 'i' || pt.k === 'v') && pt.s.length === 1 && (pps === ',' || (LETTERS.test(pps) && pps.length >= 2 && !FUNCS.has(pps))))) {
            if (!(n >= 0 && !toks[n].sup && /^[=<>≤≥+−×(]$/.test(ns))) { t.k = 'unit'; continue; }
          }
        }
        // units with no number before them: "in m²", "to m s⁻¹", "in kg m⁻³", "in N m", "kg, m and s"
        if (/^[msN]$/.test(w) && p >= 0) {
          const pp = prev(p), ppt = toks[pp] || {}, sup = (k) => k >= 0 && toks[k] && toks[k].sup, end = (k) => k >= 0 && toks[k].s === 's' && spaced(k - 1, k) && sup(next(k));
          if (spaced(p, i) && ps === 'kg' && w !== 'N') { t.k = 'unit'; continue; }
          if (spaced(p, i) && /^(?:in|to)$/.test(ps) && w === 'm' && (sup(n) || end(n))) { t.k = 'unit'; continue; }
          if (w === 'N' && ns === 'm' && spaced(i, n)) { t.k = 'unit'; continue; }
          if (w === 'm' && ps === ',' && ppt.s === 'kg') { t.k = 'unit'; continue; }
          if (w === 's' && ps === 'and' && ppt.k === 'unit') { t.k = 'unit'; continue; }
        }
        // (i) as a label stays upright
        if (w === 'i' && ps === '(' && ns === ')') continue;
        // so does the letter in "part (a)"
        if (/^[a-h]$/.test(w) && ps === '(' && ns === ')' && prev(p) >= 0 && /^parts?$/i.test(toks[prev(p)].s)) continue;
        // a / A as words: "a positive constant", "A particle". In "before A moves" the A is a point
        if (!display && w === 'a' && n >= 0 && spaced(i, n) && /^\d/.test(ns) && /^%$/.test((toks[next(n)] || {}).s || '')) continue; // a 5% level
        if (!display && /^[aA]$/.test(w) && !(w === 'A' && p >= 0 && toks[p].ni === t.ni && /^(?!(?:company|coach|machine|method|group|class|choir|forest|tree|town|farm|team|site|feed|squad|model|type|brand|factory|school|shop|plan|region|supplier)$)[a-z]+$/.test(ps)) && n >= 0 && spaced(i, n) && LETTERS.test(ns) && ns.length >= 2 && !AFTER_VAR.has(ns.toLowerCase()) && !FUNCS.has(ns) && !UNITS.has(ns)) continue;
        t.k = 'i'; continue;
      }
      if (display) { t.k = 'i'; continue; }
      if (/^(?:[A-D]{4}|O[A-D]{3}|PQRS|XMBC)$/.test(w)) { t.k = 'i'; continue; } // the parallelogram ABCD
      if (w.length >= 4) continue;
      // AB, OAB, BE: points and lines, except a few abbreviations
      if (/^[A-Z]{2,3}$/.test(w)) { if (!/^(?:IQR|GDP|UK|USA|ID|TV|PIN|CO|OK|DNA)$/.test(w)) t.k = 'i'; continue; }
      // two letters between signs are a product, not the word: ax + by + c, a + be^-2
      if (w.length === 2 && /^[+−=-]$/.test(ps) && n >= 0 && (toks[n].sup || /^[+−=-]$/.test(ns))) { t.k = 'i'; continue; }
      // a capital short word is a word only at the start of a sentence: "Be" in A + Be^-4 is B times e
      if (WORDS.has(lw) && (w === lw || w.length > 2 || p < 0 || /^[.:?!“"(‘]$/.test(ps))) continue;
      // AB, OAB, kx, bt, dy: letters for numbers or points
      t.k = 'i';
    }
  }

  function setType(html, display, vectors, names) {
    const tpl = document.createElement('template');
    tpl.innerHTML = html;
    const nodes = [], walk = document.createTreeWalker(tpl.content, NodeFilter.SHOW_TEXT);
    for (let n = walk.nextNode(); n; n = walk.nextNode()) nodes.push(n);
    const toks = [];
    nodes.forEach((node, ni) => {
      const sup = !!(node.parentElement && node.parentElement.closest('sup, sub'));
      tokenise(node.data).forEach((s) => toks.push({ s, ni, sup, k: '' }));
    });
    classify(toks, display, vectors, names);
    const esc = A.esc;
    nodes.forEach((node, ni) => {
      const mine = toks.filter((t) => t.ni === ni);
      if (!mine.some((t) => t.k && t.k !== 'u')) return;
      let h = '';
      mine.forEach((t) => {
        const s = esc(t.s);
        if (t.k === 'i') h += '<i>' + s + '</i>';
        else if (t.k === 'ord') h += '<i>' + s[0] + '</i>' + s.slice(1);
        else if (t.k === 'v') h += '<b class="ed-vec">' + s + '</b>';
        else if (t.k === 'cv') h += '<i>' + s[0] + '</i><b class="ed-vec">' + s.slice(1) + '</b>';
        else if (t.k === 'arrow') h += '<span class="ed-arrow"><i>' + s + '</i></span>';
        else if (t.k === 'unit') h += '<span class="ed-unit">' + s + '</span>';
        else h += s;
      });
      const span = document.createElement('span');
      span.innerHTML = h;
      node.replaceWith(...span.childNodes);
    });
    // the space before a unit is a thin, unbreakable one, as on the paper: "50 m", "H m"
    tpl.content.querySelectorAll('.ed-unit').forEach((u) => {
      const b = u.previousSibling;
      if (b && b.nodeType === 3 && /\s$/.test(b.data)) b.data = b.data.replace(/\s+$/, '\u202F');
    });
    const out = document.createElement('div');
    out.append(tpl.content);
    return out.innerHTML.replace(/\uE001/g, '');
  }

  // one line of text, in the paper's type
  const lineHtml = (line, display, vectors, names) => setType(A.mathHtml(line).split(A.esc(GAP)).join('<span class="ed-gap"></span>').split(GAP).join('<span class="ed-gap"></span>'), display, vectors, names);

  /* The whole text of a question or part. Blank lines and line breaks start new paragraphs, as on the paper. */
  // stem: the question's own text when s is one of its parts, so a vector named in the stem is bold in the part too
  A.examText = (s, stem) => {
    const text = A.stripMarks(String(s == null ? '' : s)).replace(/\r/g, '');
    // 'ij': the question says that i and j are unit vectors, though this part only names one of them
    const vectors = isVectorText(text) || (/\bi and j are\b/.test(text + ' ' + String(stem || '')) ? 'ij' : false);
    // "pi + qj" in a vector is p times i, not π
    const src = vectors === true ? text.replace(/\bpi(?=\s*[+−-]|\s*$|\s*[,.)])/g, 'p\uE001i') : text;
    const lines = src.split('\n');
    // a = i − 3j + 4k: a and b name vectors, which the paper prints in bold
    const names = new Set();
    for (const src2 of [text, String(stem || '')]) if (isVectorText(src2)) for (const m of src2.matchAll(/(?:^|[\s,(])([a-hl-su-z]) = (?=[^=\n]*?(?:^|[\s()+−-])(?:\d*(?:\.\d+)?|[a-hl-z]|\d*t(?:\^(?:\d+|\([^()\n]*\)))?)[ijk]\b)/g)) names.add(m[1]);
    // geometry with vectors: vec(OA) = 2a, vec(AB) = b - a, so a, b and c are bold as well, and r in r = a + λb
    for (const src2 of [text, String(stem || '')]) if (!isVectorText(src2)) for (const m of src2.matchAll(/vec\([A-Z]{2}\) = ([^,\n]*?)(?= and |[,.;\n]|$)/g)) for (const l of m[1].matchAll(/(?<![a-z])[k-zλμ]?([abc])(?![a-z])/g)) names.add(l[1]);
    for (const src2 of [text, String(stem || '')]) { const m = /\bvectors ([abc]) and ([abc])\b/.exec(src2); if (m) { names.add(m[1]); names.add(m[2]); } }
    if (names.has('a') && names.has('b')) for (const src2 of [text, String(stem || '')]) for (const m of src2.matchAll(/(?:^|[\s,])([d-hl-z]) = a [+−-] [λμ\d]*b\b/g)) names.add(m[1]);
    let html = '', list = [], rows = [];
    const flushRows = () => {
      if (!rows.length) return;
      html += '<table class="qtab">' + rows.map((r) => '<tr>' + r.split('|').map((c, j) => (j ? '<td>' : '<th>') + lineHtml(c.trim(), false, vectors, names) + (j ? '</td>' : '</th>')).join('') + '</tr>').join('') + '</table>';
      rows = [];
    };
    const flush = () => { flushRows(); if (list.length) { html += '<ul class="ed-bul">' + list.map((l) => '<li>' + lineHtml(l, false, vectors, names) + '</li>').join('') + '</ul>'; list = []; } };
    lines.forEach((raw) => {
      const line = raw.trim();
      // a value table written as rows "x | 1 | 1.5 | 2" then "y | 0.5 | 0.8 | 1.1"
      if (/^(?![^|]*\([^)|]*\|)[^|]{1,14} \| .*\|/.test(line)) { rows.push(line); return; }
      flushRows();
      const bullet = /^(?:[-•*–]|\u2022)\s+(.*)$/.exec(line);
      if (bullet) { list.push(bullet[1]); return; }
      flush();
      if (!line) return;
      if (isDisplay(line)) html += '<div class="ed-disp">' + lineHtml(domainGap(line), true, vectors, names) + '</div>';
      else html += '<div class="ed-p">' + lineHtml(line, false, vectors, names) + '</div>';
    });
    flush();
    return html;
  };
  A.examTextIsDisplay = isDisplay; // for the checks in tools/
})();
