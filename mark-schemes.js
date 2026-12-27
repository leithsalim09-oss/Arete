/* The mark scheme you tick, laid out as each board prints its own (docs/mark-schemes.md): Pearson's Question, Scheme and Marks table,
   AQA's level tables and Eduqas's Q, Answer, Mark and Total table. A.schemeSheet returns null for a question no board has a page for,
   and A.qSchemeRows (quali2.js) then draws its plain rows.
   Every row that earns marks is one .msr holding data-i, its place in A.qRows. The assessment objective columns are left out,
   because the questions do not carry them. */
(function () {
  const A = window.A, esc = A.esc, plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  const isAlt = (r) => /^ALT\b/i.test(r[0] || ''), code = (r) => (/^ALT\s+\d+$/i.test(r[0]) ? r[0].replace(/^ALT\s+/i, '') : r[0]);
  const worth = (rows) => rows.reduce((a, r) => a + (isAlt(r) ? 0 : A.qx.rowMarks(r)), 0);
  const TICK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 11l5 5L17 3"/></svg>';

  // a row of the table: a button while you are marking, otherwise the same row standing still
  const row = (x, cells, cls) => {
    if (x.typed && x.mark) return `<label class="point msr lvl ${cls || ''}${x.on ? ' on' : ''}">${cells}</label>`;
    const tag = x.live && !x.typed ? 'button' : 'div';
    return `<${tag} class="point msr ${cls || ''}${x.on ? ' on' : ''}"${tag === 'button' ? ` type="button" data-act="${x.live}" data-i="${x.i}"${x.attrs} aria-pressed="${x.on}"` : ''}>${cells}</${tag}>`;
  };
  const box = '<i class="ms-box">' + TICK + '</i>';
  // a mark that is typed in, because one row is worth several
  const input = (x) => `<input type="number" inputmode="numeric" min="0" max="${x.m}" step="1" data-act="${x.mark}" data-i="${x.i}"${x.attrs} value="${x.t == null || x.t === false ? '' : x.t === true ? x.m : +x.t}" placeholder="–" aria-label="Your mark out of ${x.m}">`;
  const mark = (x) => esc(code(x.r)) + (x.typed && x.mark ? input(x) : box);
  // the rows of each part together, each with its place in the whole list
  const byPart = (rows) => rows.reduce((l, r) => { const last = l[l.length - 1]; if (last && last.label === r.label) last.rows.push(r); else l.push({ label: r.label, rows: [r] }); return l; }, []);

  /* ---------- Pearson Edexcel ---------- */
  // cao, oe and the like are words in a mark scheme, not letters that stand for numbers
  const maths = (s) => A.examText(s).replace(/<i>(d{0,2}[MAB])<\/i>\s?(?=[0-3]\b)/g, '$1').replace(/(?:<i>H<\/i>|\bH)\s?(?:<sub>)?([01])(?:<\/sub>)?(?=\s*[:,.;)<]|\s|$)/g, 'H<sub>$1</sub>').replace(/<i>H([01])<\/i>/g, 'H<sub>$1</sub>').replace(/<i>(cao|oe|cso|ft|isw|awrt)<\/i>/g, '$1').replace(/<i>e\.g\.<\/i>/g, 'e.g.').replace(/<i>e<\/i>\.<i>g<\/i>\./g, 'e.g.').replace(/(\d)[ \u00a0\u202f]<i>([msgNJW])<\/i>(?= \(|[,.;]|$)/g, '$1\u202f$2').replace(/°<i>C<\/i>/g, '°C').replace(/((?:in|from|part) \()<i>([a-e])<\/i>\)/g, '$1$2)');
  const pearson = (parts, q, n) => {
    const all = A.qMarks(q), notes = parts.flatMap((p) => p.rows.filter((x) => !x.m));
    return `<div class="mst ms-ed"><div class="ms-hd"><b>Question</b><b>Scheme</b><b>Marks</b></div>
      ${parts.map((p) => { const l = p.rows.filter((x) => x.m), of = worth(p.rows.map((x) => x.r)); return l.map((x, k) => row(x, `<span class="ms-q">${k ? '' : esc((n || '') + (p.label ? `(${p.label})` : ''))}</span><span class="ms-s ed-text">${maths(x.r[1])}</span><span class="ms-m">${mark(x)}</span>`, k ? '' : 'first')).join('') + (l.length ? `<div class="ms-sum"><span></span><span></span><b>(${of})</b></div>` : ''); }).join('')}
      <div class="ms-all">(${plural(all, 'mark')})</div>
      ${notes.length ? `<div class="ms-nh">Notes</div><div class="ms-notes">${notes.map((x) => `<div class="ed-text">${x.label && parts.length > 1 ? `<b>(${esc(x.label)})</b> ` : ''}${maths(x.r[1])}</div>`).join('')}</div>` : ''}</div>`;
  };

  /* ---------- AQA ---------- */
  const LEVEL = /^Level (\d) \((\d+(?:\s*[–-]\s*\d+)?) marks?\):\s*/, MARK = /^(\d) marks?:\s*/, ONLY = /^Award (\d) marks? only for:?\s*/, ASK = /^(Levels of response\b|Award ONE exact mark\b)/;
  const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
  const aqa = (parts, q, fix) => {
    const text = (s) => A.questionMath(fix.text(s), 'econ'), bul = (s) => `<ul>${s.split(/;\s+/).map((t) => `<li>${text(cap(t.replace(/[.;]\s*$/, '')))}.</li>`).join('')}</ul>`;
    const head = (three, m) => `<div class="ms-hd">${three ? '<b>Level of response</b>' : ''}<b>Response</b><b>Max ${plural(m, 'mark')}</b></div>`;
    return `<div class="mst ms-aq">${parts.map((p) => {
      const of = worth(p.rows.map((x) => x.r)), lab = fix.label(p.label) || fix.first, no = /^\d+$/.test(lab) ? String(lab).padStart(2, '0') : '';
      const typed = p.rows.filter((x) => x.typed), levels = p.rows.filter((x) => !x.m && LEVEL.test(x.r[1])), steps = p.rows.filter((x) => !x.m && !LEVEL.test(x.r[1]) && (MARK.test(x.r[1]) || ONLY.test(x.r[1])));
      const answers = p.rows.filter((x) => x.m && !ASK.test(x.r[1])), rest = p.rows.filter((x) => !x.m && !levels.includes(x) && !steps.includes(x)), three = levels.length > 0;
      const line = (x) => { const t = x.typed ? { ...x, live: '', mark: '' } : x; return row(t, `<span class="ms-s">${text(x.r[1])}</span><span class="ms-m">${plural(x.m, 'mark')}${x.typed ? '' : box}</span>`); };
      const table = three || steps.length || answers.length ? `<div class="ms-t${three ? ' three' : ''}">${head(three, of)}${answers.map(line).join('')}
        ${levels.map((x) => { const m = LEVEL.exec(x.r[1]); return `<div class="ms-lv"><b>${m[1]}</b><div>${bul(x.r[1].slice(m[0].length))}</div><b>${esc(m[2])} marks</b></div>`; }).join('')}
        ${steps.map((x) => { const m = MARK.exec(x.r[1]) || ONLY.exec(x.r[1]); return `<div class="ms-lv">${three ? '<b></b>' : ''}<div>${bul(x.r[1].slice(m[0].length))}</div><b>${plural(+m[1], 'mark')}</b></div>`; }).join('')}</div>` : '';
      const ask = typed.map((x) => (x.mark ? `<label class="point msr lvl${x.on ? ' on' : ''}"><span>Your mark</span>${input(x)}<span>out of ${x.m}</span></label>` : '')).join('');
      return `<section>${no ? `<div class="ms-no"><span class="aq-num" aria-label="Question ${no}"><b>${no[0]}</b><b>${no[1]}</b></span><i>[${plural(of, 'mark')}]</i></div>` : ''}${table}${ask}
        ${rest.length ? `${three || steps.length ? '<h4>Relevant issues include:</h4>' : ''}<ul class="ms-rel">${rest.map((x) => `<li>${text(x.r[1].replace(/^o (?=\S)/, ''))}</li>`).join('')}</ul>` : ''}
        <p class="ms-max">MAXIMUM FOR QUESTION${no ? ' ' + no : ''}: ${plural(of, 'MARK').toUpperCase()}</p></section>`;
    }).join('')}</div>`;
  };

  /* ---------- Eduqas ---------- */
  const eduqas = (parts, q, n) => {
    let was = '';
    return `<div class="mst ms-eq"><div class="ms-hd"><b>Q</b><b>Answer</b><b>Mark</b><b>Total</b></div>${parts.map((p, i) => {
      const [, a, b] = /^(\w+)\)\s*\((\w+)$/.exec(p.label) || [0, p.label, ''], of = worth(p.rows.map((x) => x.r)), alt = p.rows.some((x) => isAlt(x.r));
      const no = `${i || !n ? '' : n + '. '}${a && a !== was ? `(${a})` : ''}`, sub = b ? `(${b}) ` : ''; was = a;
      // "any N of these points": said once, unless the scheme's own first row says it
      const say = alt && !/^(award )?(one|1) mark\b/i.test(p.rows[0].r[1]) ? `<b>1 mark</b> for each point, up to a <b>maximum of ${plural(of, 'mark')}</b>:<br>` : '';
      return `<section>${p.rows.map((x, k) => { const c = `<span class="ms-q">${k ? '' : esc(no)}</span><span class="ms-s">${k ? '' : esc(sub) + say}${A.questionMath(x.r[1], 'cs')}</span><span class="ms-m">${x.m ? mark(x) : ''}</span><span class="ms-of">${k ? '' : of}</span>`; return x.m ? row(x, c) : `<div class="ms-say">${c}</div>`; }).join('')}</section>`;
    }).join('')}</div>`;
  };

  // live: the action a tick runs, or '' to show it only. mark: the action for a mark that is typed in. n: the question's number
  A.schemeSheet = (q, ticks, { live, mark, attrs, fix, n }) => {
    const draw = { maths: pearson, econ: aqa, cs: eduqas }[q.subjectId]; if (!draw || !/^(exam|mcq)$/.test(q.type)) return null;
    const rows = A.qRows(q).map((r, i) => { const m = A.qx.rowMarks(r), typed = A.levelRow(r); return { r, i, m, typed, label: r[2] || '', t: ticks[i], on: !!ticks[i], live, mark, attrs: attrs || '' }; });
    if (!rows.length) return null;
    const f = draw === aqa ? fix || { ...A.aqa.schemeFix(A.aqa.solo(q)), first: '01' } : null; // on its own it is printed as question 01
    return draw(byPart(rows), q, f || n);
  };
})();
