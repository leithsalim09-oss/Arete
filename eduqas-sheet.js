/* Computer Science exam sheet: an unseen paper laid out like an Eduqas A500U question paper (docs/exam-sheet.md).
   Taken from the real 2019 and 2021 Component 2: Arial, bold question numbers, italic part letters, marks in square
   brackets at the end of the last line, "Answer all questions." in the middle of the first page, no border or margin strip.
   A question carries sheet: 'eduqas' to be drawn this way (papers.js A.paperQ); the bank's own keep the plain layout. */
(function () {
  const A = window.A, esc = A.esc, E = (A.eduqas = {});
  const fmt = (s) => A.questionMath(s, 'cs');
  const marksOf = (pt) => pt.scheme.reduce((a, r) => a + (/^ALT\b/i.test(r[0] || '') ? 0 : A.qx.rowMarks(r)), 0);
  // paragraphs, bullet points and (i), (ii) parts. The marks sit at the end of the last line
  const text = (s, marks) => {
    const out = [];
    A.stripMarks(s).split(/\n\s*\n/).forEach((b) => {
      let run = [];
      const flush = () => { if (run.length) out.push(['p', run.map(fmt).join('<br>')]); run = []; };
      b.split('\n').forEach((l) => {
        const i = /^\s*\((i|ii|iii|iv|v)\)\s+(.*)$/.exec(l), d = /^\s*[-•]\s+(.*)$/.exec(l);
        if (i || d) { flush(); out.push([i ? 'i' : 'd', fmt((i || d)[i ? 2 : 1]), i ? i[1] : '']); } else if (l.trim()) run.push(l);
      });
      flush();
    });
    return out.map(([k, h, n], i) => { const m = marks && i === out.length - 1 ? `<span class="eq-m">[${marks}]</span>` : ''; return k === 'p' ? `<p>${h}${m}</p>` : `<div class="eq-${k}"><span>${k === 'i' ? `(${n})` : '•'}</span><div>${h}${m}</div></div>`; }).join('');
  };
  const figure = (q) => {
    if (!q.diagram) return '';
    const n = /Figure (\d+)/.exec([q.q].concat((q.parts || []).map((p) => p.q)).join(' '));
    return A.diagramHtml(q.diagram, '').replace(/<figcaption[^>]*>[\s\S]*?<\/figcaption>/, '').replace(/font-family="Times[^"]*"/g, 'font-family="Arial, Helvetica, sans-serif"')
      .replace('<figure class="dia">', '<figure class="aq-fig eq-fig">').replace(/<\/figure>$/, n ? `<figcaption>Figure ${n[1]}</figcaption></figure>` : '</figure>');
  };
  E.question = (q, n) => {
    const parts = q.parts || [];
    return `<article class="ed-question ppr-q eq-question"><b class="ed-number">${n}.</b>
      <div class="eq-t">${text(q.q, parts.length ? 0 : A.qMarks(q))}</div>${figure(q)}${A.codeHtml ? A.codeHtml(q.code) : ''}
      ${parts.map((pt) => `<div class="eq-part"><span>(${esc(pt.label)})</span><div>${text(pt.q, marksOf(pt))}</div></div>`).join('')}
      <div class="ed-lines" aria-hidden="true">${'<div></div>'.repeat(Math.min(36, A.qMarks(q) * 3))}</div></article>`;
  };
  const time = (ms) => { const m = Math.round(ms / 60000), h = Math.floor(m / 60); return [h ? h + (h === 1 ? ' hour' : ' hours') : '', m % 60 ? m % 60 + ' minutes' : ''].filter(Boolean).join(' '); };
  const cover = (p) => {
    const c = A.unseen.cover(p) || {};
    return `<section class="eq-cover" aria-label="Front cover">
      <div class="eqc-top"><b>GCE A LEVEL</b><span>Eduqas-style</span></div>
      <h2>COMPUTER SCIENCE – A level ${esc(c.line || '')}<br>${esc(c.sub || '')}</h2>
      <p>${esc(c.name || p.title)}</p><p>${time(p.limit)}</p>
      <div class="eqc-rest"><h3>ADDITIONAL MATERIALS</h3><p>${c.materials || 'Paper for your answers. Calculators may not be used.'}</p>
      <h3>INSTRUCTIONS TO CANDIDATES</h3><p>Answer <b>all</b> questions.</p>
      <h3>INFORMATION FOR CANDIDATES</h3><p>The number of marks is given in brackets at the end of each question or part-question; you are advised to divide your time accordingly.</p><p>The total number of marks available is ${p.marks}.</p><p>You are reminded of the need for good English and orderly, clear presentation in your answers.</p></div>
      <div class="edc-small">Areté mock. Written in the style of Eduqas A level Computer Science. Not a WJEC publication.</div>
    </section>`;
  };
  E.sheet = (p, qs) => `<div class="ed-wrap eq-wrap">
      <div class="ed-tools"><span class="ed-what"><b>${esc(A.paperLabel(p))}</b> · ${p.marks} marks · ${Math.round(p.limit / 60000)} minutes</span>
        <span class="ed-btns"><label><input type="checkbox" class="ed-toggle"> Answer space</label><button class="btn ghost sm" data-act="pPrint">Print / Save PDF</button></span></div>
      ${cover(p)}
      <section class="ppr ed-sheet eq-sheet ed-mock"><p class="eq-all">Answer <b>all</b> questions.</p>
        ${qs.map((q, i) => E.question(q, i + 1)).join('')}
        <footer class="eq-end">END OF PAPER</footer></section></div>`;
})();
