/* Economics exam sheet: papers laid out like an AQA 7136 question paper (docs/exam-sheet.md, "Economics").
   Taken from the real June 2024 Paper 1 and June 2025 Paper 3 (project files, resources/econ):
   - every part has its own question number in two boxes ("0 1", "0 2" ...), counted on through the whole paper
   - marks in bold square brackets on their own line at the right: [2 marks], [1 mark]
   - no question totals; a data context opens with "Context 1" and "Total for this context: 40 marks"
   - extracts, figures and tables are lettered and numbered on through the paper (Extracts A, B, C, then D, E, F)
   - extract text keeps its lines, with the line numbers at the right
   - multiple choice is Section A, with A to D and a circle to fill; the written questions are Section B
   - the cover (actual mocks only), "Do not write outside the box", answer lines after each part, END OF QUESTIONS
   papers.js and v4/race.js call this for subjectId 'econ'. Maths keeps its Edexcel sheet, Computer Science its own. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const AQ = (A.aqa = {});
  const two = (n) => String(n).padStart(2, '0');
  const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');

  /* ---------- what kind of question, and the order a paper puts them in ---------- */
  const hasExtract = (q) => /\bExtracts? [A-H]\b/.test(q.q || '');
  AQ.kind = (q) => (q.type === 'mcq' ? 'mcq' : hasExtract(q) ? 'context' : (q.parts && q.parts.length > 1) || /^Essay\b/.test(q.q || '') ? 'essay' : 'written'); // one part of an essay pair is still an essay
  const RANK = { mcq: 0, context: 1, written: 1, essay: 2 };
  // multiple choice first (Paper 3 Section A), then the data contexts, then the essays (Paper 1 and 2), each kind keeping its order
  AQ.order = (qs) => qs.map((q, i) => [q, i]).sort((a, b) => RANK[AQ.kind(a[0])] - RANK[AQ.kind(b[0])] || a[1] - b[1]).map((z) => z[0]);

  /* ---------- numbering through the paper ---------- */
  const EXT = /\b(Extracts? )([A-H](?:(?:, | and | or )[A-H])*)\b/g;
  const FIGTAB = /\b(Figure|Table) (\d+)\b/g;
  const LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  // a multiple choice question with "the table" in it names it as AQA does: "Table 1 shows ...", with "Table 1" in bold above the table
  const asked = (q) => {
    const s = String(q.q || '');
    if (q.type !== 'mcq' || /\bTable \d/.test(s) || !/\bthe table\b/i.test(s) || !/^[^\n|]+\|/m.test(s)) return s;
    return s.replace(/\bthe table\b/gi, 'Table 1').replace(/\n\s*\n(?=[^\n|]+\|)/, '\n\nTable 1:\n\n');
  };
  const textOf = (q) => [asked(q)].concat((q.parts || []).map((p) => p.q)).concat(q.options || []).join('\n') + '\n' + ((q.diagram && q.diagram.svg) || '');
  // one entry per question: its question numbers, the kind, its section, and how its own Extract, Figure and Table names map to the paper's
  AQ.plan = (qs) => {
    const kinds = qs.map(AQ.kind), mc = kinds.includes('mcq'), ctx = kinds.some((k) => k === 'context' || k === 'written'), ess = kinds.includes('essay');
    const secOf = (k) => (mc ? (k === 'mcq' ? 'A' : 'B') : ctx && ess ? (k === 'essay' ? 'B' : 'A') : '');
    let n = 1, ex = 0, fg = 0, tb = 0, nc = 0, ne = 0;
    return qs.map((q) => {
      const k = AQ.kind(q), labels = {}, first = n, info = { kind: k, sec: secOf(k), ext: {}, fig: {}, tab: {}, labels, first, paper: true };
      if (q.parts && q.parts.length) q.parts.forEach((pt) => { labels[pt.label] = n++; }); else n++;
      info.last = n - 1;
      const t = textOf(q);
      t.replace(EXT, (m, w, l) => { (l.match(/[A-H]/g) || []).forEach((c) => { if (!info.ext[c]) info.ext[c] = LETTERS[ex++] || c; }); return m; });
      t.replace(FIGTAB, (m, w, d) => { const map = w === 'Figure' ? info.fig : info.tab; if (!map[d]) map[d] = String(w === 'Figure' ? ++fg : ++tb); return m; });
      if (k === 'context' || k === 'written') info.ctx = ++nc;
      if (k === 'essay') info.essay = ++ne;
      return info;
    });
  };
  // a question on its own (Ranked, Qualifying, the stewards): its own labels and names, no context heading
  AQ.solo = (q) => {
    const labels = {}; let first = 1;
    (q.parts || []).forEach((pt, i) => { const v = parseInt(pt.label, 10); labels[pt.label] = v > 0 ? v : i + 1; if (!i) first = labels[pt.label]; });
    return { kind: AQ.kind(q), sec: '', ext: {}, fig: {}, tab: {}, labels, first, last: first + Math.max(0, (q.parts || []).length - 1), paper: false };
  };
  // the paper's names in place of the question's own
  AQ.fix = (info) => (s) => {
    s = String(s == null ? '' : s);
    if (!info) return s;
    return s.replace(EXT, (m, w, l) => w + l.replace(/[A-H]/g, (c) => info.ext[c] || c))
      .replace(FIGTAB, (m, w, d) => w + ' ' + ((w === 'Figure' ? info.fig : info.tab)[d] || d));
  };
  // "05" or "05–06": the label a mark scheme or a pace strip shows for a question
  AQ.numLabel = (info) => (info.last > info.first ? two(info.first) + '–' + two(info.last) : two(info.first));
  // mark scheme rows (quali2.js A.qSchemeRows): the part labels and names as they are on this paper
  AQ.schemeFix = (info) => ({ label: (l) => (info.labels[l] != null ? two(info.labels[l]) : l), text: AQ.fix(info) });

  /* ---------- the type ---------- */
  const fmt = (s) => A.questionMath(s, 'econ');
  // bold, as AQA sets it in a question: the extract, figure and table named, and the accuracy asked for
  const bolden = (h) => h.replace(/\b(Extracts? [A-H](?:(?:, | and | or )[A-H])*)\b/g, '<b>$1</b>').replace(/\b((?:Figure|Table) \d+)\b/g, '<b>$1</b>')
    .replace(/\b(one|two|three|four) (decimal places?|significant figures?)/g, '<b>$1</b> $2');
  const box = (n) => `<span class="aq-num" aria-label="Question ${n}"><b>${two(n)[0]}</b><b>${two(n)[1]}</b></span>`;
  const marks = (m) => `<div class="aq-marks">[${plural(m, 'mark')}]</div>`;
  const partMarks = (p) => p.scheme.reduce((a, r) => a + (/^ALT\b/i.test(r[0] || '') ? 0 : A.qx.rowMarks(r)), 0);
  const linesFor = (m) => (m <= 1 ? 0 : m <= 2 ? 4 : m <= 4 ? 8 : m <= 10 ? 18 : m <= 15 ? 28 : 44);
  const lines = (m) => (linesFor(m) ? `<div class="ed-lines aq-lines" aria-hidden="true">${'<div></div>'.repeat(linesFor(m))}</div>` : '');

  // a pipe table, "Year | Price (£) | Sold" one row a line, as AQA sets it: ruled, headings bold, numbers to the right
  const table = (rows) => {
    const cells = rows.map((l) => l.split('|').map((c) => c.trim()));
    const across = cells.length <= 3 && cells[0].length > cells.length; // a row table: "Workers | 1 | 2 | 3"
    const num = (c) => /^[−\-+]?[£$€]?[\d\s.,]+%?$/.test(c) && /\d/.test(c);
    return `<table class="aq-tab${across ? ' across' : ''}">${cells.map((r, i) => `<tr>${r.map((c, j) => {
      const head = across ? j === 0 : i === 0;
      return `<${head ? 'th' : 'td'}${!head && num(c) ? ' class="n"' : ''}>${fmt(c)}</${head ? 'th' : 'td'}>`;
    }).join('')}</tr>`).join('')}</table>`;
  };
  // extract text as the generator writes it: " 1  text", "    text", " 5  text": the lines kept, numbers at the right
  const XLINE = /^(\s?\d{1,2}|\s{2})\s{2}(\S.*)$/;
  const extract = (rows) => `<div class="aq-x">${rows.map((l) => { const m = XLINE.exec(l); return `<div><span>${fmt(m[2])}</span><i>${m[1].trim()}</i></div>`; }).join('')}</div>`;
  // the stem: title, Study ... line, extract headings, tables, extract text, sources, and where the figure goes
  const stem = (q, info, fix, figHtml, part) => {
    const blocks = asked(q).split(/\n\s*\n/).map((b) => b.replace(/^\n+|\s+$/g, '')).filter((b) => b.trim());
    const out = []; let figAt = -1;
    blocks.forEach((b, i) => {
      const ls = b.split('\n'), one = ls.length === 1, t = fix(b.trim());
      if (one && /^Figure \d+ is shown below\.?$/i.test(b.trim())) { figAt = out.length; return; }
      if (ls.length >= 2 && ls.filter((l) => /\|/.test(l)).length === ls.length) { out.push(table(ls.map(fix))); return; }
      if (ls.every((l) => XLINE.test(l))) { out.push(extract(ls.map(fix))); return; }
      if (one && /^Extracts? [A-H]\b/.test(t) && t.length < 120) { out.push(`<h4 class="aq-xh">${fmt(t)}</h4>`); return; }
      if (one && /^(Table|Figure) \d+:/.test(t)) { out.push(`<p class="aq-cap">${fmt(t.replace(/:$/, ''))}</p>`); return; }
      if (one && /^Source:/.test(t)) { out.push(`<p class="aq-src">${fmt(t)}</p>`); return; }
      if (i === 0 && one && (info.kind === 'context' || info.kind === 'written') && t.length < 80 && !(info.kind === 'context' ? /[.:]$/ : /[.?:]$/).test(t)) { out.push(`<p class="aq-title">${fmt(t)}</p>`); return; }
      const h = ls.map((l) => fmt(fix(l))).join('<br>');
      out.push(`<p>${part ? bolden(h) : h}</p>`);
      // a figure named in a question goes straight after the sentence that names it (Paper 3 multiple choice)
      if (figAt < 0 && info.kind === 'mcq' && /\bFigure \d+\b/.test(t)) figAt = out.length;
    });
    if (figHtml) { if (figAt < 0) out.push(figHtml); else out.splice(figAt, 0, figHtml); }
    return out.join('');
  };
  // the figure: black on white in Arial like the paper's, "Figure n" in bold above it unless the chart names itself
  const figure = (q, info, fix) => {
    const d = q.diagram; if (!d) return '';
    let h = A.diagramHtml(d, ''); if (!h) return '';
    h = h.replace(/<figcaption[^>]*>[\s\S]*?<\/figcaption>/, '').replace(/font-family="[^"]*"/g, 'font-family="Arial, Helvetica, sans-serif"');
    h = h.replace(/\bFigure (\d+)\b/g, (m, n) => 'Figure ' + (info.fig[n] || n));
    const own = d.type === 'svg' && />\s*Figure\s+\d/.test(d.svg || '');
    const m = /\bFigure (\d+)\b/.exec(textOf(q)), n = m ? info.fig[m[1]] || m[1] : '1';
    return h.replace('<figure class="dia">', `<figure class="aq-fig${d.type === 'svg' ? '' : ' ed-dark'}">${own ? '' : `<figcaption>Figure ${esc(n)}</figcaption>`}`);
  };

  /* ---------- a question ---------- */
  // info from AQ.plan (in a paper) or AQ.solo; o.pick is the option chosen, o.live lets the circles be filled in
  AQ.question = (q, info, o) => {
    info = info || AQ.solo(q); o = o || {};
    const fix = AQ.fix(info), fig = figure(q, info, fix), m = A.qMarks(q);
    const head = info.paper && info.ctx ? `<div class="aq-ctx"><b>${q.heading || 'Context ' + info.ctx}</b><span>Total for this ${q.heading ? q.heading.toLowerCase() : 'context'}: ${plural(m, 'mark')}</span></div>`
      : info.paper && info.essay ? `<div class="aq-ctx"><b>Essay ${info.essay}</b></div>` : '';
    if (q.type === 'mcq') {
      const opts = (q.options || []).map((t, i) => {
        const on = o.pick === i, L = LETTERS[i];
        return `<button type="button" class="aq-opt${on ? ' on' : ''}"${o.live ? ` data-act="aqPick" data-q="${esc(q.id)}" data-i="${i}"` : ' disabled'} aria-pressed="${on}" aria-label="${L}"><b>${L}</b><span>${bolden(fmt(fix(t)))}</span><i class="aq-circ" aria-hidden="true"></i></button>`;
      }).join('');
      return `<article class="ed-question ppr-q aq-question aq-mcq">
        <div class="aq-part">${box(info.first)}<div class="aq-pt">${stem(q, info, fix, fig, true)}${marks(m)}<div class="aq-opts">${opts}</div></div></div>
      </article>`;
    }
    const parts = q.parts && q.parts.length ? q.parts : null;
    const body = parts ? parts.map((pt) => `<div class="aq-part">${box(info.labels[pt.label] != null ? info.labels[pt.label] : info.first)}<div class="aq-pt">${pt.q.split(/\n\s*\n/).map((b) => `<p>${bolden(b.split('\n').map((l) => fmt(fix(A.stripMarks(l)))).join('<br>'))}</p>`).join('')}${marks(partMarks(pt))}</div></div>${lines(partMarks(pt))}`).join('')
      : `<div class="aq-part">${box(info.first)}<div class="aq-pt">${stem(q, info, fix, fig, true)}${marks(m)}</div></div>${lines(m)}`;
    return `<article class="ed-question ppr-q aq-question aq-${info.kind}">${head}
      ${parts ? `<div class="aq-stem">${stem(q, info, fix, fig, false)}</div>${A.codeHtml ? A.codeHtml(q.code) : ''}` : ''}${body}
    </article>`;
  };

  /* ---------- the paper ---------- */
  const SEC = {
    A: (mc) => `<div class="aq-sec"><h2>Section A</h2><p>Answer <b>all</b> questions in this section.</p>${mc ? MCQ_NOTE : ''}</div>`,
    B: () => `<div class="aq-sec b"><h2>Section B</h2><p>Answer <b>all</b> questions in this section.</p></div>`
  };
  const MCQ_NOTE = '<p class="aq-mcqi">Only one answer per question is allowed.<br>For each question completely fill in the circle alongside the appropriate answer.</p>';
  // a section where one context or one essay is chosen, in the words of the real Paper 1 and Paper 2
  const choice = (sec, n, info) => `<div class="aq-sec${sec === 'B' ? ' b' : ''}"><h2>Section ${sec}</h2><p>${info.kind === 'essay' ? 'Answer <b>one</b> essay from this section.</p><p>Each essay carries 40 marks.' : 'Answer <b>EITHER</b> Context 1 <b>OR</b> Context 2.'}</p></div><p class="aq-or">EITHER</p>`;
  const cover = (p, qs, plan) => {
    const own = (A.unseen && A.unseen.cover(p)) || {}, name = own.name || (A.paperMockName ? A.paperMockName(p) : 'Mock'), secs = plan.map((x) => x.sec).filter((s, i, a) => s && a.indexOf(s) === i);
    const exam = /^mock:(.+)$/.exec(p.shape || ''), e = exam && (A.state.exams || []).find((x) => x.id === exam[1]);
    const day = e && e.date ? new Date(e.date + 'T12:00:00').toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }) : 'Areté mock';
    const mins = Math.round(p.limit / 60000), mc = plan.some((x) => x.kind === 'mcq');
    return `<section class="aq-cover" aria-label="Front cover">
      <div class="aqc-board">AQA-style</div>
      <div class="aqc-cand"><p>Please write clearly in block capitals.</p>
        <div class="aqc-nums"><span>Centre number</span><span class="aqc-boxes">${'<i></i>'.repeat(5)}</span><span>Candidate number</span><span class="aqc-boxes">${'<i></i>'.repeat(4)}</span></div>
        <div class="aqc-line"><span>Surname</span><i></i></div><div class="aqc-line"><span>Forename(s)</span><i></i></div><div class="aqc-line"><span>Candidate signature</span><i></i></div><div class="aqc-decl">I declare this is my own work.</div></div>
      <div class="aqc-level">A-level</div><div class="aqc-subj">ECONOMICS</div><div class="aqc-paper">${esc(name)}</div>
      <div class="aqc-when"><span>${esc(day)}</span><span>Time allowed: ${mins >= 60 && mins % 60 === 0 ? plural(mins / 60, 'hour') : plural(mins, 'minute')}</span></div>
      <div class="aqc-body"><div class="aqc-inst">
        <h3>Materials</h3><p>For this paper you must have:</p><ul><li>a calculator.</li></ul>
        <h3>Instructions</h3><ul>${own.rules || '<li>Answer <b>all</b> questions.</li>'}<li>Use black ink or black ball-point pen. Pencil should only be used for drawing.</li><li>Fill in the boxes at the top of this page.</li><li>You must answer the questions in the spaces provided. Do not write outside the box around each page or on blank pages.</li><li>Do all rough work in this answer book. Cross through any work that you do not want to be marked.</li></ul>
        <h3>Information</h3><ul><li>The maximum mark for this paper is ${p.marks}.</li><li>The marks for questions are shown in brackets.</li>${mc ? '<li>No deductions will be made for wrong answers.</li>' : ''}</ul>${own.advice ? `<h3>Advice</h3><ul><li>${own.advice}</li></ul>` : ''}
      </div><table class="aqc-exam"><tr><th colspan="2">For Examiner’s Use</th></tr><tr><td>${secs.length ? 'Section' : 'Question'}</td><td>Mark</td></tr>${(secs.length ? secs : plan.map((x) => AQ.numLabel(x))).map((s) => `<tr><td>${esc(s)}</td><td></td></tr>`).join('')}<tr><td><b>TOTAL</b></td><td></td></tr></table></div>
      <div class="aqc-foot"><span class="aqc-small">Areté mock. Written in the style of AQA A-level Economics 7136. Not an AQA publication.</span><b>MOCK</b></div>
    </section>`;
  };
  AQ.sheet = (p, qs) => {
    const plan = A.paperPlanInfo(p, qs), choose = A.unseen && A.unseen.choose(p), picks = p.picks || {}, live = p.phase === 'sit', mock = A.paperIsMock ? A.paperIsMock(p) : false;
    const mc = plan.some((x) => x.kind === 'mcq');
    let sec = '';
    const body = qs.map((q, i) => {
      const info = plan[i]; let h = '';
      if (info.sec && info.sec !== sec) { sec = info.sec; h += choose && choose[sec] ? choice(sec, choose[sec], info) : SEC[sec](sec === 'A' && mc); }
      else if (choose && choose[sec]) h += '<p class="aq-or">OR</p>';
      else if (!info.sec && i === 0 && mc) h += `<div class="aq-sec">${MCQ_NOTE}</div>`;
      return h + AQ.question(q, info, { pick: picks[q.id], live });
    }).join('');
    return `<div class="ed-wrap aq-wrap">
      <div class="ed-tools"><span class="ed-what"><b>${esc(A.paperLabel(p))}${p.sub ? ' · ' + esc(p.sub) : ''}</b> · ${plural(p.marks, 'mark')} · ${Math.round(p.limit / 60000)} minutes</span>
        <span class="ed-btns"><label><input type="checkbox" class="ed-toggle"${mock ? ' checked' : ''}> Answer space</label><button class="btn ghost sm" data-act="pPrint">Print / Save PDF</button></span></div>
      ${mock ? cover(p, qs, plan) : ''}
      <section class="ppr ed-sheet aq-sheet${mock ? ' ed-mock' : ''}">
        <aside aria-hidden="true"><span>Do not write outside the box</span></aside>
        ${body}
        <footer class="aq-end">END OF QUESTIONS</footer>
      </section></div>`;
  };

  // filling in a circle while sitting the paper; tapping it again takes the answer back. Marked when the paper is finished (papers.js pFinish).
  A.acts.aqPick = (el) => {
    const p = A.paperInProgress && A.paperInProgress(); if (!p || p.phase !== 'sit') return;
    const id = el.dataset.q, i = +el.dataset.i; p.picks = p.picks || {};
    p.picks[id] = p.picks[id] === i ? null : i; A.paperKeep();
    el.parentNode.querySelectorAll('.aq-opt').forEach((b, j) => { const on = p.picks[id] === j; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); });
  };
})();
