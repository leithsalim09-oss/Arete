/* Lessons: what your teacher taught, sent in by ChatGPT, with its questions to work through. #/lessons is the list,
   #/lesson one lesson, #/lesson/done the end of it. Reading and saving a lesson: taught.js. The whiteboard: board.js. */
(function () {
  const A = window.A, V = A.v4, T = A.taught, $ = V.$, $$ = V.$$, esc = A.esc;
  Object.assign(V.pages, { lessons: 'lessons', lesson: 'lesson', 'lesson/done': 'done' });

  /* ---------- maths and words ---------- */
  const tex = (s, big) => (window.katex ? window.katex.renderToString(s, { displayMode: !!big, throwOnError: false, trust: false, strict: 'ignore', maxExpand: 300, maxSize: 20 }) : `<span class="${big ? 'katex-display' : ''}">${esc(s)}</span>`);
  // words with $maths$ and **bold** in them. A full stop or comma stays on the same line as the maths before it
  const text = (s, big) => {
    let out = '', at = 0; s = String(s).replace(/\\\$/g, '\uE003');
    const words = (t) => esc(t).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\n/g, '<br>').replace(/\uE003/g, '$');
    s.replace(T.MATH, (m, x, i) => {
      out += words(s.slice(at, i)); at = i + m.length;
      const e = (s.slice(at).match(/^[.,;:?]+/) || [''])[0], h = tex((big ? '\\displaystyle ' : '') + x.replace(/\uE003/g, '\\$')); at += e.length;
      out += e ? `<span class="nb">${h}${e}</span>` : h; return m;
    });
    return out + words(s.slice(at));
  };
  const line = (s) => (!/\$/.test(s) && /\\[a-zA-Z]/.test(s) ? tex('\\displaystyle ' + s) : text(s, true));
  const chalk = (s) => `<span class="chalk">${tex(s, true)}</span>`;
  const day = (d) => V.date(d, { weekday: 'short', day: 'numeric', month: 'short' });
  const drawn = (b) => (b.diagram ? `<div class="dg8">${A.diagramHtml(b.diagram, ' ')}</div>` : '') + (b.code ? A.codeHtml(b.code) : '') + (b.table ? `<div class="tb8"><table>${b.table.map((r, i) => `<tr>${r.map((c) => (i ? `<td>${text(c)}</td>` : `<th>${text(c)}</th>`)).join('')}</tr>`).join('')}</table></div>` : '');

  /* ---------- how it looks: three choices, kept on this device ---------- */
  const LOOKS = {
    board: ['Lesson style', [['white', 'Whiteboard'], ['black', 'Blackboard'], ['book', 'Notebook'], ['plain', 'Plain']]],
    lay: ['Layout', [['split', 'Side by side'], ['page', 'One long page'], ['turn', 'One at a time']]],
    room: ['Background', [['dark', 'Dark'], ['light', 'Light']]]
  };
  const LOOK = (V.look = { board: 'white', lay: 'split', room: 'dark', pen: 'blue' });
  try { Object.assign(LOOK, JSON.parse(localStorage.getItem('arete-lesson-look') || '{}')); } catch (_) { /* private window */ }
  V.keepLook = () => { try { localStorage.setItem('arete-lesson-look', JSON.stringify(LOOK)); } catch (_) { /* full */ } };
  const dress = () => { const d = document.body.dataset; if (V.key() && /^(lessons|lesson|done)$/.test(V.key())) Object.assign(d, LOOK); else ['board', 'lay', 'room', 'pen'].forEach((k) => delete d[k]); };
  // the lesson stylesheet is only on for these pages (index.html does the same before the first paint)
  const oldShell = A.shell;
  A.shell = (name, inner) => { const html = oldShell(name, inner); dress(); V.$$('link[data-lessons]').forEach((l) => { const m = document.body.dataset.lay ? 'all' : 'not all'; if (l.media !== m) l.media = m; }); return html; };
  V.lookButton = '<button class="lookb" data-act="v8look" aria-haspopup="dialog" aria-label="Look"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="4.5" width="17" height="12" rx="1.5"/><path d="M8 20h8M12 16.5V20"/></svg>Look</button>';

  /* ---------- which lesson, part and question ---------- */
  let subject = '', face = 'teach';
  const cur = () => T.byId(A.parseRoute().q.id) || null;
  const at = (l) => { const p = T.me(l).part; return A.clamp(p == null ? T.nextPart(l) : p, 0, l.parts.length - 1); };
  const spot = (l) => { const i = at(l), n = l.parts[i].ask.length; return [i, Math.min(T.me(l).q[i] || 0, Math.max(0, n - 1))]; };
  const unit = (l) => (l.page ? 'Page ' : 'Slide ');
  const slipName = (x) => x.p.name + (x.p.ask.length > 1 ? ', question ' + (x.j + 1) : '');
  // draws the page again without losing your place on it
  const KEEP = ['.slate', '.sheet .paper', '.wbs'];
  const redraw = () => { const tops = KEEP.map((s) => $(s) && $(s).scrollTop); A.render(); KEEP.forEach((s, i) => { if ($(s) && tops[i]) $(s).scrollTop = tops[i]; }); };
  const move = (l) => { A.save(); A.render(); if (LOOK.lay !== 'page') scrollTo(0, 0); };
  V.rail = () => { const l = cur(); return l ? `<nav class="rail" aria-label="Parts of the lesson">${l.parts.map((p, i) => `<button data-act="v8part" data-n="${i}" class="${T.partDone(l, i) ? 'ok' : ''}" ${i === at(l) ? 'aria-current="step"' : ''}><span>${esc(p.name)}</span><i></i></button>`).join('')}</nav>` : ''; };

  /* ---------- every lesson ---------- */
  const steps = '<ol class="how8"><li>Give ChatGPT the PDF, or the OneNote page saved as a PDF.</li><li>Copy the message from “Add a lesson” and send it with the PDF.</li><li>It turns up here, with its questions.</li></ol>';
  A.routes.lessons = {
    render() {
      const every = T.all().slice().sort((a, b) => (a.date === b.date ? b.added - a.added : a.date < b.date ? 1 : -1));
      if (!A.subject(subject)) subject = every.length ? every[0].subject : 'maths';
      const L = every.filter((l) => l.subject === subject), l = L.find((x) => T.doneParts(x) < x.parts.length) || L[0], sl = L.flatMap(T.slips), s = A.subject(subject);
      const n = l && T.doneParts(l), of = l && l.parts.length;
      const big = l ? `<div class="formulae">${(l.board || []).length ? l.board.map(chalk).join('') : `<span class="chalk words">${esc(l.title)}</span>`}</div>
        <div class="foot"><div><p>${n ? `${n} of ${of} parts done` : `New. ${V.plural(of, 'part')}, ${V.plural(T.asks(l), 'question')}`}</p><h1>${esc(l.title)}</h1></div>
        <a class="go" href="#/lesson?id=${esc(l.id)}">${n === of ? 'Look through it again' : n ? 'Carry on: ' + esc(l.parts[T.nextPart(l)].name) : 'Start the lesson'}</a></div>`
        : `<div class="formulae empty8"><h1>No ${esc(s.name)} lessons yet</h1>${steps}<button class="go" data-act="v8add">Add a lesson</button></div>`;
      return `<section class="big">${big}</section>
      <aside class="side"><div class="phead"><h1>Lessons</h1>${l ? '<button class="ghost" data-act="v8add">Add a lesson</button>' : ''}</div>
        <div class="seg" role="group" aria-label="Subject">${V.subjects().map((x) => `<button data-act="v8subject" data-k="${esc(x.id)}" aria-pressed="${x.id === subject}">${esc(x.name.replace('Computer Science', 'Comp Sci'))}</button>`).join('')}</div>
        ${A.state.lessonBad ? `<p class="bad8" role="status"><b>A lesson arrived but couldn’t be read</b>${esc(A.state.lessonBad.title)}: ${esc(A.state.lessonBad.why)}. Ask ChatGPT to send it again.<button class="plain" data-act="v8bad">Dismiss</button></p>` : ''}
        ${L.length ? `<ul class="llist">${L.map((x) => { const k = T.doneParts(x), m = x.parts.length; return `<li><a href="#/lesson?id=${esc(x.id)}"><span class="mini">${(x.board || []).length ? `<span class="chalk">${tex(x.board[0])}</span>` : ''}</span><span class="tt"><b>${esc(x.title)}</b><small>${day(x.date)}. ${k} of ${m} parts done</small><i class="bar"><u style="width:${k / m * 100}%"></u></i></span></a><button class="rm8" data-act="v8remove" data-id="${esc(x.id)}" aria-label="Remove ${esc(x.title)}" title="Remove"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button></li>`; }).join('')}</ul>` : '<p class="soft none">Each lesson keeps your teacher’s order and words. Miss a question and it comes back in Qualifying.</p>'}
        ${sl.length ? `<h2>To redo</h2><ul class="shaky">${sl.slice(0, 4).map((x) => `<li><button data-act="v8back" data-id="${esc(x.l.id)}" data-i="${x.i}" data-j="${x.j}"><b>${esc(slipName(x))}</b><span>${x.m === 'slip' ? 'Slipped up' : 'Couldn’t start'}</span></button></li>`).join('')}</ul>` : ''}
      </aside>`;
    },
    mount: () => needMaths()
  };

  /* ---------- the board: what is on the slides, and nothing else ---------- */
  const block = (b) => (b.heading ? `<h2>${text(b.heading)}</h2>` : '') + (b.text || []).map((t) => `<p>${text(t)}</p>`).join('') + (b.list ? `<ul>${b.list.map((t) => `<li>${text(t)}</li>`).join('')}</ul>` : '')
    + (b.formula ? `<div class="key1">${chalk(b.formula)}</div>` : '') + (b.steps ? `<div class="ex"><ol>${b.steps.map((t) => `<li>${line(t)}</li>`).join('')}</ol></div>` : '') + drawn(b) + (b.link ? `<p><a class="lk" href="${esc(b.link)}" target="_blank" rel="noopener noreferrer">${esc(b.label || b.link)}</a></p>` : '');
  const top = (l, p, n) => `<header><h1>${esc(p.title || p.name)}</h1>${n ? `<span>${unit(l)}${n}</span>` : ''}</header>`;
  const slateHtml = (l, i) => { const p = l.parts[i]; return `<section class="slate">${top(l, p, p.slide)}${p.teach.map(block).join('')}</section>`; };
  const ask = (l, i, j) => {
    const a = l.parts[i].ask[j], m = (n) => (n ? `<b class="mk">(${n})</b>` : ''), tot = a.parts ? a.parts.reduce((t, x) => t + (x.marks || 0), 0) : a.marks;
    return `<div class="q" data-q="${i}.${j}">${(a.q || []).map((t) => `<p>${text(t)}</p>`).join('')}${a.eq ? tex(a.eq, true) : ''}${drawn(a)}${a.parts ? a.parts.map((x, n) => `${x.before ? `<p>${text(x.before)}</p>` : ''}${x.eq ? tex(x.eq, true) : ''}<div class="pt"><span>(${'abcdefgh'[n]})</span><p>${text(x.q)}</p>${m(x.marks)}</div>`).join('') : ''}${tot ? `<p class="tot">(Total: ${V.plural(tot, 'mark')})</p>` : ''}</div>`;
  };
  const after = (l, i, j) => { const p = l.parts[i]; return p.after && j === p.ask.length - 1 ? `<p class="after">${text(p.after)}</p>` : ''; };
  // side by side with nothing to teach: the question goes on the board, as it did in class, and the page is all writing space
  const asked = (l, i, j) => `<section class="slate">${top(l, l.parts[i], l.parts[i].ask[j].slide || l.parts[i].slide)}${ask(l, i, j)}${after(l, i, j)}</section>`;

  /* ---------- a question, and the place to work it out ---------- */
  const MARKS = [['got', 'Got it'], ['slip', 'Slipped up'], ['lost', 'Couldn’t start']];
  const list = (ls) => ls.map((x) => `<li>${line(x)}</li>`).join('');
  const inkKey = (i, j) => (LOOK.board === 'white' ? V.boardKey(i, j) : i + '.' + j);
  const workHtml = (l, i, j) => {
    const a = l.parts[i].ask[j], whose = a.workingSlide ? `Your teacher’s working, ${unit(l).toLowerCase()}${a.workingSlide}` : a.onlyAnswer ? `The ${l.page ? 'page' : 'slide'} only gives ${text(a.onlyAnswer)}. This working isn’t your teacher’s.` : `There’s no answer on the ${l.page ? 'pages' : 'slides'}. This working isn’t your teacher’s.`;
    return `<h2>${whose}</h2>${a.parts ? a.parts.map((x, n) => `<div class="pt"><span>(${'abcdefgh'[n]})</span><ol>${list(x.working)}</ol></div>`).join('') : `<ol>${list(a.working)}</ol>`}${a.correction ? `<p class="flag"><b>Correction, not from your teacher</b> ${text(a.correction)}</p>` : ''}`;
  };
  V.lessonBits = { block, ask, after, work: workHtml, MARKS }; // Space draws a lesson from the same pieces (keep.js)
  const paperHtml = (l, i, j, bare) => {
    const p = l.parts[i], a = p.ask[j], k = i + '.' + j, m = T.me(l), pens = LOOK.board === 'white' ? '' : V.TOOLS;
    if (!a) return `<div class="paper"><header><b>Your notes</b>${pens}</header><div class="pad" data-ink-key="${inkKey(i, 'n')}"><p>Write anything you want to keep</p></div></div>`;
    const tabs = LOOK.lay !== 'page' && p.ask.length > 1;
    return `<div class="paper" data-k="${k}"><header>${tabs ? `<div class="qs" role="group" aria-label="Questions">${p.ask.map((_, x) => `<button data-act="v8q" data-n="${x}" aria-pressed="${x === j}" class="${m.marks[i + '.' + x] || ''}">${x + 1}</button>`).join('')}</div>` : `<b>${p.ask.length > 1 ? 'Question ' + (j + 1) : 'Your turn'}</b>`}${pens}</header>
      ${bare ? '' : ask(l, i, j) + after(l, i, j)}
      <div class="pad" data-ink-key="${inkKey(i, j)}"><p>Work it out here</p></div>
      ${m.open[k] ? `<div class="work">${workHtml(l, i, j)}</div>` : ''}</div>`;
  };
  const answer = (l, i, j) => {
    const k = i + '.' + j, m = T.me(l); if (!l.parts[i].ask[j]) return '';
    return m.open[k] ? `<div class="seg" role="group" aria-label="How did it go?">${MARKS.map(([v, t]) => `<button data-act="v8mark" data-i="${i}" data-j="${j}" data-m="${v}" aria-pressed="${m.marks[k] === v}">${t}</button>`).join('')}</div>` : `<button class="ghost" data-act="v8check" data-k="${k}">Check my answer</button>`;
  };

  /* ---------- a lesson, in three layouts ---------- */
  const nextName = (l, i, j) => (j < l.parts[i].ask.length - 1 ? 'Next question' : i < l.parts.length - 1 ? 'Next: ' + esc(l.parts[i + 1].name) : 'Finish the lesson');
  const on = (i, j, inner) => (LOOK.board === 'white' ? V.whiteboard(i, j, inner) : inner);
  A.routes.lesson = {
    render() {
      const l = cur(); if (!l) { setTimeout(() => location.replace('#/lessons'), 0); return ''; }
      const [i, j] = spot(l), p = l.parts[i], a = p.ask[j], ok = !a || T.me(l).marks[i + '.' + j], white = LOOK.board === 'white';
      const slate = (x) => on(x, 't', slateHtml(l, x)), paper = (x, y) => on(x, y, paperHtml(l, x, y));
      if (LOOK.lay === 'page') return `<header class="top1"><h1>${esc(l.title)}</h1></header>${l.parts.map((z, x) => `<article id="part-${x}">${z.teach.length || !z.ask.length ? slate(x) : `<div class="bare">${top(l, z, z.slide)}</div>`}${z.ask.map((_, y) => `${paper(x, y)}<footer class="under">${answer(l, x, y)}</footer>`).join('')}</article>`).join('')}<button class="go" data-act="v8finish">Finish the lesson</button>`;
      const go = `<button class="go" data-act="v8next" ${ok ? '' : 'disabled'}>${nextName(l, i, j)}</button>`, back = i ? '<button class="ghost" data-act="v8prev">Back</button>' : '';
      if (LOOK.lay === 'turn') return (face === 'teach' && p.teach.length) || !a ? `${slate(i)}<footer class="under">${back}${a ? `<button class="go" data-act="v8turn">Try the question${p.ask.length > 1 ? 's' : ''}</button>` : go}</footer>`
        : `<section class="sheet">${paper(i, j)}<footer class="under">${p.teach.length ? '<button class="ghost" data-act="v8turn">Back to the board</button>' : back}${answer(l, i, j)}${go}</footer></section>`;
      const left = p.teach.length || !a ? slateHtml(l, i) : asked(l, i, j), right = paperHtml(l, i, j, !p.teach.length);
      return white ? `${on(i, a ? j : 'n', left + right)}<footer class="under">${answer(l, i, j)}${go}</footer>` : `${left}<section class="sheet">${right}<footer class="under">${answer(l, i, j)}${go}</footer></section>`;
    },
    mount() {
      const l = cur(); if (!l) return;
      needMaths(); V.tools();
      const r = $('.rail [aria-current]'); if (r) { const w = r.parentNode; w.scrollLeft += r.getBoundingClientRect().left - w.getBoundingClientRect().left - Math.max(0, Math.min(60, (w.clientWidth - r.offsetWidth) / 2)); }
      V.loadBook('lesson:' + l.id).then((book) => {
        if (cur() !== l) return;
        if (LOOK.board === 'white') V.boards(book); else { $$('.pad').forEach((h) => { if (h.isConnected) V.pad(h, book, h.dataset.inkKey); }); $$('.q[data-q]').forEach((h) => V.over(h, book, h.dataset.q)); }
      });
    }
  };
  // formulas need KaTeX, which the app loads the first time it is wanted
  function needMaths() { if (!window.katex) A.loadKatex().then((ok) => { if (ok && /^(lessons|lesson|done)$/.test(V.key())) redraw(); }); }
  // on the long page the top bar follows the part being read
  const toPart = (l) => { const e = LOOK.lay === 'page' && $('#part-' + at(l)); if (e) scrollTo({ top: at(l) ? e.getBoundingClientRect().top + scrollY - (innerWidth > 760 ? 84 : 124) : 0 }); };
  addEventListener('scroll', () => {
    if (V.key() !== 'lesson' || LOOK.lay !== 'page') return; const l = cur(); if (!l) return;
    let i = 0; $$('[id^=part-]').forEach((e, n) => { if (e.getBoundingClientRect().top < innerHeight * 0.4) i = n; });
    if (i !== at(l)) { T.me(l).part = i; $$('.rail button').forEach((b, n) => (n === i ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'))); }
  }, { passive: true });

  /* ---------- finished ---------- */
  A.routes['lesson/done'] = {
    render() {
      const l = cur(); if (!l) { setTimeout(() => location.replace('#/lessons'), 0); return ''; }
      const sl = T.slips(l), n = T.asks(l), got = Object.values(T.me(l).marks).filter((m) => m === 'got').length, topics = T.topicsOf(l), back = sl.filter((x) => T.inBank(l, x.i, x.j)).length;
      const decks = topics.map((t) => ({ t, n: A.fc.topicCards(t.id).length, on: A.playCards.topicOn(l.subject, t.id) })).filter((x) => x.n);
      return `<section class="big"><div class="formulae">${(l.board || []).slice(0, 1).map(chalk).join('')}</div><div class="foot"><div><p>${esc(l.title)}</p><h1>${n ? `${got} of ${n} <i>right.</i>` : 'Lesson <i>done.</i>'}</h1></div></div></section>
      <aside class="side went"><h1>Where it goes</h1>
        ${n ? `<article><h2>Qualifying</h2><p>${!sl.length ? 'Nothing to redo.' : back ? `${back === 1 ? 'The question you missed is' : `The ${back} you missed are`} in your question bank now, and come${back === 1 ? 's' : ''} back in Qualifying on ${back === 1 ? 'that topic' : 'those topics'} after a couple of laps.` : 'The ones you missed stay under To redo on the Lessons page.'}</p>${sl.length ? `<ul>${sl.map((x) => `<li><button data-act="v8back" data-id="${esc(l.id)}" data-i="${x.i}" data-j="${x.j}">${esc(slipName(x))}</button></li>`).join('')}</ul>` : ''}</article>` : ''}
        ${decks.length ? `<article><h2>Cards</h2>${decks.map((d) => `<label class="sw"><input type="checkbox" data-act="v8cards" data-id="${esc(d.t.id)}" ${d.on ? 'checked' : ''}><span></span>${esc(V.bare(d.t.name))}, ${V.plural(d.n, 'card')} in Today</label>`).join('')}</article>` : ''}
        ${V.inSpaceKind(l.subject) ? `<article><h2>Space</h2><p>Kept with your pages${topics.length ? ' on ' + esc(V.bare(topics[0].name)) : ''}: the board, your writing and how each question went.</p><ul><li><a href="#/space?paper=l${esc(l.id)}">Open in Space</a></li></ul></article>` : ''}
        ${topics.length ? `<article><h2>Topics</h2><ul>${topics.map((t) => `<li><a href="#/wheel?t=${encodeURIComponent(t.id)}">${esc(V.bare(t.name))}</a></li>`).join('')}</ul></article>` : ''}
        <article><h2>Brain</h2><p>What you got and what you missed is written up, so ChatGPT can start from there.</p></article>
        <a class="go" href="#/lessons">Back to Lessons</a></aside>`;
    },
    mount: () => needMaths()
  };

  /* ---------- windows ---------- */
  const PROMPT = `Add this lesson to Areté. First read the Brain note “${T.NOTE}” and follow it exactly. Use only what’s on the slides, in my teacher’s order and words, and look at every page because the maths is often in pictures. Don’t add explanations of your own. If you had to work out an answer yourself, or one on the slides looks wrong, label it.`;
  const box = (id, label, html) => { if ($('#' + id)) return; const d = document.createElement('dialog'); d.id = id; d.setAttribute('aria-label', label); d.innerHTML = html; document.body.append(d); d.addEventListener('close', () => d.remove()); d.addEventListener('click', (e) => { if (e.target === d) d.close(); }); d.showModal(); };
  addEventListener('hashchange', () => $$('dialog#look, dialog#add').forEach((d) => d.close()));
  const acts = {
    look: () => box('look', 'How it looks', `<h1>Look</h1>${Object.entries(LOOKS).map(([k, [name, opts]]) => `<fieldset><legend>${name}</legend><div class="opts ${k}">${opts.map(([v, t]) => `<button data-act="v8set" data-k="${k}" data-v="${v}" aria-pressed="${LOOK[k] === v}"><i class="${k}-${v}"><u></u><u></u></i>${t}</button>`).join('')}</div></fieldset>`).join('')}<button class="plain" data-act="v8shut">Done</button>`),
    set: (el) => { const { k, v } = el.dataset; LOOK[k] = v; V.keepLook(); A.render(); const l = cur(); if (l) toPart(l); $$(`#look [data-k=${k}]`).forEach((b) => b.setAttribute('aria-pressed', b.dataset.v === v)); },
    add: () => box('add', 'Add a lesson', `<h1>Add a lesson</h1><p>Give ChatGPT the PDF, or the OneNote page saved as a PDF, and send this with it.</p><blockquote>${esc(PROMPT)}</blockquote><div class="acts"><button class="go" data-act="v8copy">Copy the message</button><button class="plain" data-act="v8shut">Close</button></div>
      <details><summary>ChatGPT gave you the lesson as text instead?</summary><textarea id="paste8" rows="5" aria-label="Paste the lesson" placeholder="Paste everything it wrote"></textarea><p id="paste8msg" role="status"></p><button class="ghost" data-act="v8paste">Add it</button></details>`),
    shut: (el) => el.closest('dialog').close(),
    copy: () => navigator.clipboard.writeText(PROMPT).then(() => A.toast('Copied'), () => A.toast('Select the message and copy it')),
    paste: () => { const r = T.take($('#paste8').value); if (r.error) { $('#paste8msg').textContent = 'That didn’t work: ' + r.error + '.'; return; } A.save(); subject = r.lesson.subject; $('#add').close(); A.render(); A.toast('Lesson added'); },
    subject: (el) => { subject = el.dataset.k; A.render(); },
    bad: () => { delete A.state.lessonBad; A.save(); A.render(); },
    remove: (el) => { const l = T.byId(el.dataset.id); if (!l || !confirm(`Remove “${l.title}”? Your writing and marks on it go too.`)) return; T.remove(l.id); V.dropBook('lesson:' + l.id); A.render(); A.toast('Lesson removed'); },
    part: (el) => { const l = cur(); T.me(l).part = +el.dataset.n; face = 'teach'; if (LOOK.lay === 'page') { redraw(); toPart(l); } else move(l); },
    q: (el) => { const l = cur(); T.me(l).q[at(l)] = +el.dataset.n; move(l); },
    back: (el) => { const l = T.byId(el.dataset.id), m = T.me(l), i = +el.dataset.i; m.part = i; m.q[i] = +el.dataset.j; face = 'ask'; A.save(); location.hash = '#/lesson?id=' + l.id; },
    check: (el) => { const l = cur(), k = el.dataset.k; T.me(l).open[k] = 1; A.save(); redraw(); const w = $(`.paper[data-k="${k}"] .work`); if (w) w.scrollIntoView({ block: LOOK.lay === 'page' ? 'center' : 'start' }); },
    mark: (el) => { T.mark(cur(), +el.dataset.i, +el.dataset.j, el.dataset.m); redraw(); },
    turn: () => { face = face === 'teach' ? 'ask' : 'teach'; A.render(); },
    prev: () => { const l = cur(); T.me(l).part = at(l) - 1; face = 'teach'; move(l); },
    next: () => { const l = cur(), [i, j] = spot(l), m = T.me(l); m.seen[i] = 1; if (j < l.parts[i].ask.length - 1) m.q[i] = j + 1; else if (i < l.parts.length - 1) { m.part = i + 1; face = 'teach'; } else return acts.finish(); move(l); },
    finish: () => { const l = cur(); T.finish(l); delete T.me(l).part; A.save(); location.hash = '#/lesson/done?id=' + l.id; },
    cards: (el) => { A.playCards.setTopic(el.dataset.id, el.checked); A.save(); A.toast(el.checked ? 'Its cards are in Today now' : 'Its cards are out of Today. Progress is kept'); }
  };
  Object.keys(acts).forEach((k) => { A.acts['v8' + k] = acts[k]; });

  /* ---------- the tile on Home ---------- */
  V.lessonTile = () => { const L = T.all().slice().sort((a, b) => b.added - a.added), l = L.find((x) => T.doneParts(x) < x.parts.length); return !L.length ? '' : !l ? 'All ' + V.plural(L.length, 'lesson') + ' done' : (T.doneParts(l) ? 'Carry on: ' : 'New: ') + l.title; };
})();
