/* Computer Science exam sheet: a Race sim paper, mock or unseen paper laid out like an Eduqas A500U question paper (docs/exam-sheet.md).
   Taken from the real 2019 and 2021 Component 2: Arial, bold question numbers, italic part letters, marks in square
   brackets at the end of the last line, "Answer all questions." in the middle of the first page, no border or margin strip.
   A question is drawn this way in a paper, or anywhere if it carries sheet: 'eduqas' (papers.js A.paperQ). */
(function () {
  const A = window.A, esc = A.esc, E = (A.eduqas = {});
  const fmt = (s) => A.questionMath(s, 'cs');
  const marksOf = (pt) => pt.scheme.reduce((a, r) => a + (/^ALT\b/i.test(r[0] || '') ? 0 : A.qx.rowMarks(r)), 0);
  // paragraphs, bullet points and (i), (ii) parts. The marks sit at the end of the last line
  const text = (s, marks) => {
    const out = [];
    A.stripMarks(s).split(/\n\s*\n/).forEach((b) => {
      let run = [], rows = [];
      const grid = () => { // a table to copy or fill in: "| Original value | After 1 shift |", with a row to write in if only its headings are given
        if (!rows.length) return; const w = rows[0].length, all = rows.length > 1 ? rows : rows.concat([Array(w).fill('')]);
        out.push(['t', `<table class="eq-tab">${all.map((r, i) => `<tr>${Array.from({ length: w }, (_, j) => (i ? `<td>${fmt(r[j] || '')}</td>` : `<th>${fmt(r[j])}</th>`)).join('')}</tr>`).join('')}</table>`]); rows = [];
      };
      const flush = () => { if (run.length) out.push(['p', run.map(fmt).join('<br>')]); run = []; };
      b.split('\n').forEach((l) => {
        if (/^\s*\|.*\|\s*$/.test(l)) { flush(); rows.push(l.trim().slice(1, -1).split('|').map((c) => c.trim())); return; }
        grid();
        const i = /^\s*\((i|ii|iii|iv|v)\)\s+(.*)$/.exec(l), d = /^\s*[-•]\s+(.*)$/.exec(l);
        if (i || d) { flush(); out.push([i ? 'i' : 'd', fmt((i || d)[i ? 2 : 1]), i ? i[1] : '']); } else if (l.trim()) run.push(l);
      });
      flush(); grid();
    });
    return out.map(([k, h, n], i) => { const m = marks && i === out.length - 1 ? `<span class="eq-m">[${marks}]</span>` : ''; return k === 't' ? h + (m ? `<p>${m}&nbsp;</p>` : '') : k === 'p' ? `<p>${h}${m}</p>` : `<div class="eq-${k}"><span>${k === 'i' ? `(${n})` : '•'}</span><div>${h}${m}</div></div>`; }).join('');
  };
  const figure = (q) => {
    if (!q.diagram) return '';
    const n = /Figure (\d+)/.exec([q.q].concat((q.parts || []).map((p) => p.q)).join(' '));
    return A.diagramHtml(q.diagram, '').replace(/<figcaption[^>]*>[\s\S]*?<\/figcaption>/, '').replace(/font-family="Times[^"]*"/g, 'font-family="Arial, Helvetica, sans-serif"')
      .replace('<figure class="dia">', `<figure class="aq-fig eq-fig${q.diagram.type === 'svg' ? '' : ' ed-dark'}">`).replace(/<\/figure>$/, n ? `<figcaption>Figure ${n[1]}</figcaption></figure>` : '</figure>');
  };
  // a bank label such as "b) (ii" is part (b), then (ii): the letter is printed once, beside the first
  const split = (l) => { const m = /^(\w+)\)\s*\((\w+)$/.exec(l); return m ? [m[1], m[2]] : [l, '']; };
  E.question = (q, n) => {
    const parts = q.parts || [];
    return `<article class="ed-question ppr-q eq-question"><b class="ed-number">${n}.</b>
      <div class="eq-t">${text(q.q, parts.length ? 0 : A.qMarks(q))}</div>${figure(q)}${A.codeHtml ? A.codeHtml(q.code) : ''}
      ${parts.map((pt, i) => { const [l, r] = split(pt.label), again = r && i && split(parts[i - 1].label)[0] === l; return `<div class="eq-part"><span>${again ? '' : `(${esc(l)})`}</span><div>${r ? `<div class="eq-i"><span>(${esc(r)})</span><div>${text(pt.q, marksOf(pt))}</div></div>` : text(pt.q, marksOf(pt))}</div></div>`; }).join('')}
      <div class="ed-lines" aria-hidden="true">${'<div></div>'.repeat(Math.min(36, A.qMarks(q) * 3))}</div></article>`;
  };
  // one page after another: small questions share a page, as printed, up to about 10 marks with their writing space
  E.sheet = (p, qs) => {
    const pages = []; let left = 0;
    qs.forEach((q, i) => { const m = A.qMarks(q); if (m > left) { pages.push([]); left = 10; } left -= m; pages[pages.length - 1].push(E.question(q, i + 1)); });
    return `<div class="ed-wrap eq-wrap">
      <div class="ed-tools"><span class="ed-what"><b>${esc(A.paperLabel(p))}</b> · ${p.marks} marks · ${Math.round(p.limit / 60000)} minutes</span>
        <span class="ed-btns"><label><input type="checkbox" class="ed-toggle"> Answer space</label><button class="btn ghost sm" data-act="pPrint">Print / Save PDF</button></span></div>
      ${A.paperCover(p, { n: qs.length })}
      ${pages.map((l, i) => A.examPage(p, i + 2, i === pages.length - 1, 'eq', (i ? '' : '<p class="eq-all">Answer <b>all</b> questions.</p>') + l.join('') + (i === pages.length - 1 ? '<footer class="eq-end">END OF PAPER</footer>' : ''))).join('')}</div>`;
  };
})();
