// School Economics papers are complete authored options. Keep them out of
// the single-question pool, which would separate questions from extracts.
(function () {
  const A = window.A, esc = A.esc;
  const layout = { A: [2,4,9,25], B: [15,25] };
  const exam = () => A.state.exams.find(e => e.ctg === 'econ-feb');
  const runs = () => A.state.econRuns || [];
  const current = () => runs().find(r => !r.end);
  A.econInProgress = current;
  const nonempty = v => typeof v === 'string' && v.trim().length > 0;
  const topic = name => A.subject('econ').topics.find(t => t.name === name);
  const opposite = side => side === 'micro' ? 'macro' : 'micro';
  const sides = ['micro','macro'];
  const size = section => section === 'A' ? 2 : 3;

  // Claude's normal bank export keeps the stimulus in q and levels in
  // scheme rows. Blank codes are indicative guidance, worth zero marks.
  A.econOption = item => {
    if (!item?.parts) return item;
    const meta = /^Section (A context|B essay pair) \((micro|macro)\)$/i.exec(String(item.detail).replace(/^Mock /i, '').replace(/ · (micro|macro)$/i, ' ($1)'));
    if (!meta || item.subject !== 'econ' || item.type !== 'exam' || !Array.isArray(item.parts) || !nonempty(item.q)) return null;
    const section = meta[1][0].toUpperCase(), side = meta[2].toLowerCase();
    const title = item.subtopic || item.topic;
    const questions = item.parts.map(p => {
      if (!Array.isArray(p?.scheme) || !p.scheme.every(row => Array.isArray(row) && /^\d*$/.test(row[0]) && nonempty(row[1]))) return null;
      return {topic:p.topic || item.topic, q:p.q, rating:p.rating || item.difficulty,
        marks:p.scheme.reduce((sum,[code]) => sum+Number(code),0),
        scheme:p.scheme.map(([,text])=>text).join('\n')};
    });
    return {id:item.id || section+'-'+side+'-'+title,section,side,title,source:item.source,
      extracts:section==='A'?item.q:'', stimulus:section==='B'?item.q:'',questions};
  };
  A.econSets = A.econSets.map(A.econOption);
  A.checkEconSets = sets => {
    const seen = new Set(), prompts = new Set(), errors = [];
    if (!A.subject('econ')) return ['Economics unavailable'];
    const allowed = A.MOCKS.find(m => m.ctg === 'econ-feb').topics(A.subject('econ')).filter(Boolean);
    if (!Array.isArray(sets)) return ['Expected an array'];
    sets.forEach((o,i) => {
      const fail = msg => errors.push('Option ' + (i+1) + ' · ' + msg);
      if (!o || !['A','B'].includes(o.section) || !sides.includes(o.side)) return fail('Invalid section or side');
      if (![o.id,o.title,o.source].every(nonempty) || seen.has(o.id)) fail('Check ID, title and source');
      seen.add(o.id);
      const key = JSON.stringify(Array.isArray(o.questions) ? o.questions.map(q => q?.q) : []).toLowerCase().replace(/\s+/g,' ');
      if (prompts.has(key)) fail('Repeated option');
      prompts.add(key);
      if (o.section === 'A' ? !nonempty(o.extracts) : o.extracts !== '') fail('Check extracts');
      const marks = layout[o.section];
      if (!Array.isArray(o.questions) || o.questions.length !== marks.length) return fail('Wrong part count');
      o.questions.forEach((q,j) => {
        const t = q && topic(q.topic);
        if (!t || !allowed.includes(t) || t.group.toLowerCase() !== o.side+'economics') fail('Off-scope topic at part '+(j+1));
        if (!q || q.marks !== marks[j] || !nonempty(q.q) || !nonempty(q.scheme) ||
            !Number.isInteger(q.rating) || q.rating < 800 || q.rating > 2600) fail('Check prompt, scheme, marks and rating at part '+(j+1));
      });
    });
    return errors;
  };
  const pool = (section,side) => A.econSets.filter(o => o.section === section && o.side === side);
  const sections = (mode,side) => mode === 'AB' ? [['A',side],['B',opposite(side)]] : [[mode,side]];
  function ready(mode,side) {
    return sections(mode,side).every(([s,d]) => pool(s,d).length >= size(s));
  }
  A.econSprintReady = () => !A.checkEconSets(A.econSets).length &&
    sides.some(side => ready('A',side) || ready('B',side));
  function draw(section,side) {
    const last = new Map();
    for (const r of runs()) for (const block of r.blocks) for (const o of block.options) last.set(o.id,r.start);
    return pool(section,side).map(o => ({o,used:last.get(o.id)||0,tie:Math.random()}))
      .sort((a,b) => a.used-b.used || a.tie-b.tie).slice(0,size(section)).map(x => x.o);
  }
  const path = '#/papers/econ';
  A.econPanel = e => {
    const pending = runs().filter(r => r.end && !r.paperId).length;
    return `<section class="panel col"><span class="label">AQA Economics · February</span>
      <h2 class="h3">Section sprints and full mock</h2>
      <p class="note">One section · 40 marks in 75 min. Full paper · 80 marks in 150 min. Write by hand and send your work to your tutor for marking.</p>
      ${e ? '<p class="soft">'+esc(e.note)+' '+esc(e.leftOff)+'</p>' : ''}
      <div><a class="btn sm" href="${path}">${current()?'Resume paper':'Economics Race Sim'}</a> ${pending ? pending+' pending marking' : ''}</div></section>`;
  };
  function menu(sprint) {
    if (A.checkEconSets(A.econSets).length) return '<p>Bank checks failed. Practice is paused.</p>';
    const cards = (sprint ? ['A','B'] : ['A','B','AB']).map(mode => {
      const full = mode === 'AB';
      const options = sides.map(side => {
        const available = ready(mode,side);
        const label = sections(mode,side).map(([s,d]) => {
          const n = pool(s,d).length;
          return s+' · '+d+(n < size(s) ? ' ('+n+'/'+size(s)+' ready)' : '');
        }).join(' + ');
        return `<button class="btn sm ${available?'':'ghost'}" data-act="econStart" data-mode="${mode}" data-side="${side}" ${available?'':'disabled'}>${label}</button>`;
      }).join('');
      return `<article class="panel col" style="flex:1 1 280px"><span class="label">${full?'80 marks · 150 min':'40 marks · 75 min'}</span>
        <h2 class="h3">${full?'Full mock':'Section '+mode+' sprint'}</h2>
        <p class="note">${full?'One micro and one macro section. Choose the order.':mode==='A'?'Choose one of two contexts. 2, 4, 9 and 25 marks.':'Choose one of three essay pairs. 15 and 25 marks.'}</p>${options}</article>`;
    }).join('');
    return `<section><span class="label">AQA Economics · ${sprint?'Booked sprint':'Race Sim'}</span>
      <h1 class="h1">Choose your paper</h1><p class="soft">Extra time included. Have paper ready. The timer starts when you choose a side and keeps running if you leave.</p>
      <p class="note">Only complete, reviewed sets unlock practice. ${sprint?'This sprint counts towards the championship.':'Practice does not award championship points.'}</p></section>
      <section class="row" style="flex-wrap:wrap">${cards}</section>`;
  }
  A.acts.econStart = el => {
    const {mode,side} = el.dataset, id = A.parseRoute().q.sprint;
    const sprint = id && A.sprint.byId(id);
    if (current() || A.paperInProgress()) return A.toast('Finish the active paper first');
    if (id && (!sprint || sprint.examId !== exam()?.id || !A.sprint.isOpen(sprint) || mode === 'AB')) return A.toast('Sprint unavailable');
    if (!['A','B','AB'].includes(mode) || !sides.includes(side) || A.checkEconSets(A.econSets).length || !ready(mode,side)) return;
    const blocks = sections(mode,side).map(([s,d]) => ({section:s,side:d,options:draw(s,d)}));
    const run = {id:A.uid(),start:Date.now(),limit:blocks.length*75*60000,blocks,sprintId:id||''};
    A.state.econRuns = runs().concat(run);
    if (sprint) sprint.status = 'sitting';
    A.save(); A.render();
  };
  const selected = r => r.blocks.map(b => b.options.find(o => o.id === b.pick));
  const parts = r => selected(r).flatMap(o => o.questions.map((q,i) => ({...q,id:o.id+'-'+(i+1)})));
  const prose = str => '<div style="white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.65">'+esc(str)+'</div>';
  function sitting(r) {
    const blocks = r.blocks.map((b,i) => `<section class="panel col">
      <h2 class="h3">Section ${b.section} · ${b.side}economics</h2><p class="note">Choose one option and answer all its parts on paper.</p>
      ${b.options.map((o,j) => `<article class="col" style="border-top:1px solid var(--line);padding:18px 0">
        <h3>${j+1}. ${esc(o.title)}</h3>${prose(o.extracts || o.stimulus || "")}
        ${o.questions.map((q,k) => `<div><strong>${b.section}${k+1} · ${q.marks} marks</strong>${prose(q.q)}</div>`).join('')}
        <div><button class="btn sm ${b.pick===o.id?'':'ghost'}" aria-pressed="${b.pick===o.id}" data-act="econPick" data-block="${i}" data-index="${j}">${b.pick===o.id?'Selected':'Choose option '+(j+1)}</button></div></article>`).join('')}</section>`).join('');
    return `<section class="panel" style="position:sticky;top:6px;z-index:3"><strong id="econClock"></strong>
      <button class="btn sm" data-act="econFinish" ${selected(r).every(Boolean)?'':'disabled'}>Finish and send to Brain</button></section>`+blocks;
  }
  A.acts.econPick = el => {
    const b = current()?.blocks[+el.dataset.block];
    if (!b) return;
    b.pick = b.options[+el.dataset.index].id; A.save(); A.render();
  };
  const title = r => 'Economics marking · '+r.id;
  const resultTitle = r => 'Economics result · '+r.id;
  A.acts.econFinish = () => {
    const r = current();
    if (!r || !selected(r).every(Boolean) || !confirm('Finish writing and save your chosen questions for tutor marking?')) return;
    r.end = Math.min(Date.now(),r.start+r.limit);
    const s = A.sprint.byId(r.sprintId);
    if (s) s.status = 'pending';
    const body = ['#econ #pending','Mark the uploaded handwritten answers for this attempt. Ask about unreadable pages. Use the levels and schemes below. Explain marks lost and next steps.',
      'Save one Brain note titled "'+resultTitle(r)+'". Include feedback and one line of JSON in this exact question order. Replace each null with the integer mark earned.',
      JSON.stringify({attempt:r.id,marks:parts(r).map(()=>null)}),
      ...selected(r).flatMap(o => ['## '+o.section+' · '+o.title,o.source,o.extracts || o.stimulus,...o.questions.map(q => q.q+' ('+q.marks+' marks)\n'+q.scheme)])];
    A.brain.create(title(r),body.join('\n\n'));
    if (location.hash !== path) location.hash = path;
    else A.render();
  };
  function readResult(r,note) {
    if (!note) return null;
    const qs = parts(r);
    const lines = note.body.split('\n').filter(l => l.trim().startsWith('{'));
    if (lines.length !== 1) return null;
    try {
      const {attempt,marks} = JSON.parse(lines[0]);
      if (attempt !== r.id || !Array.isArray(marks) || marks.length !== qs.length ||
          !marks.every((m,i) => Number.isInteger(m) && m >= 0 && m <= qs[i].marks)) return null;
      return marks;
    } catch { return null; }
  }
  A.acts.econApply = el => {
    const r = runs().find(x => x.id === el.dataset.id);
    if (!r?.end || r.paperId) return;
    const marks = readResult(r,A.brain.byTitle(resultTitle(r)));
    if (!marks) return A.toast('Check the tutor result in Brain');
    const qs = parts(r);
    if (qs.some(q => !topic(q.topic))) return A.toast('A topic has changed. Check the result first.');
    const res = qs.map((q,i) => ({q:{id:q.id,q:q.q,topicId:topic(q.topic).id,r:q.rating},
      marks:q.marks,got:marks[i],score:marks[i]/q.marks}));
    const paper = A.scorePaper({subjectId:'econ',topicIds:[...new Set(res.map(x => x.q.topicId))],
      start:r.start,end:r.end,limit:r.limit,sprintId:r.sprintId,shape:r.blocks.length===2?'mock:'+exam()?.id:'econ-section'},res,Date.now());
    r.paperId = paper.id;
    A.save(); location.hash = '#/papers/result?id='+paper.id;
  };
  function history(r) {
    const note = A.brain.byTitle(resultTitle(r)), marks = readResult(r,note);
    const feedback = note ? `<a class="btn ghost sm" href="#/brain/${esc(note.id)}">Tutor feedback</a>` : '';
    const link = r.paperId ? `<a class="btn sm" href="#/papers/result?id=${esc(r.paperId)}">View result</a>` :
      marks ? `<button class="btn sm" data-act="econApply" data-id="${esc(r.id)}">Apply tutor result · ${marks.reduce((a,b)=>a+b,0)}/${40*r.blocks.length}</button>` :
      note ? '<p>Ask your tutor to check the attempt ID, mark order and limits in the result note.</p>' :
      `<p>Upload your handwritten pages to Claude or ChatGPT. Ask your tutor to read <strong>${esc(title(r))}</strong> in Brain after sync. Return here after the result syncs.</p>`;
    return `<section class="panel col"><span class="label">${r.paperId?'Marked':marks?'Result ready':'Pending marking'} · ${esc(new Date(r.start).toLocaleDateString('en-GB'))}</span>
      <h3>${selected(r).map(o=>esc(o.title)).join(' · ')}</h3><div>${link} ${feedback}</div></section>`;
  }
  A.routes['papers/econ'] = {
    render(q) {
      const r = current();
      if (r) return sitting(r);
      if (q.sprint && !A.sprint.isOpen(A.sprint.byId(q.sprint) || {})) return '<a href="#/papers/econ">Sprint unavailable · Return to practice</a>';
      return '<section><a href="#/papers">Race Simulator</a></section>'+menu(q.sprint)+runs().slice().reverse().map(history).join('');
    },
    mount() {
      const r = current(), clock = document.getElementById('econClock');
      if (!r || !clock) return;
      const tick = () => {
        const left = Math.ceil((r.start+r.limit-Date.now())/1000);
        clock.textContent = left > 0 ? Math.floor(left/60)+':'+String(left%60).padStart(2,'0')+' remaining' :
          'Time up. Stop writing, select the options you answered and finish.';
      };
      tick(); A.ui.intervals.push(setInterval(tick,1000));
    }
  };
})();
