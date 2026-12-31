/* Comments on cards, and the fixes ChatGPT sends back. How it works and the format: docs/card-fixes.md.
   - "Something wrong with this card?" keeps the comment, the answer and the mark in state.cardNotes. This file writes them
     up as the Brain note "Cards to fix", which ChatGPT can read.
   - ChatGPT answers with a Brain note called "Card fix for Areté: <card id>". The inbox hands it here (state.cardFixIn).
     It is tried on the card page (PLAY.tryFix) and only used if it passes every check. If not, the card stays as it was
     and "Cards to fix" says why.
   - state.cardFixes[id] = { t, at, card, base, txt, said, was, old } lies over the card in play/cards-*.js. The id stays, so progress does too.
     `was` is the version before it, for "Use the old version". `base` marks the wording it was made from: when
     the file's own card is changed later, that one is used again. */
(function () {
  const A = window.A, X = (A.cardFix = {}), esc = A.esc;
  const LIST = (X.LIST = 'Cards to fix'), HOW = (X.HOW = 'How to fix a card in Areté'), HEAD = /^\s*Card fix for Aret[ée]\s*:?\s*/i;
  X.PROMPT = `Fix my cards. In Areté, read the Brain notes “${LIST}” and “${HOW}”, then send a fix for every card on the list.`;
  const IDX = () => A.playCards.IDX, S = () => A.state;
  X.isFix = (title) => HEAD.test(String(title || ''));
  X.of = (pid) => { const f = (S().cardFixes || {})[pid]; return f && f.card ? f : null; };

  /* ---------- a fix arrives ---------- */
  X.take = (title, body, st) => { st = st || S(); (st.cardFixIn = st.cardFixIn || []).push({ title: String(title).slice(0, 160), body: String(body || ''), t: Date.now() }); };
  // a device whose app was too old to know fixes put them in the Brain as notes
  X.adopt = (st) => {
    if (!(st.notes || []).some((n) => X.isFix(n.title))) return;
    st.notes = st.notes.filter((n) => { if (!X.isFix(n.title)) return true; X.take(n.title, n.body, st); return false; });
  };
  // a backslash that was not doubled turns "\times" into a tab and "\frac" into a form feed: put those back
  const mend = (v) => (typeof v === 'string' ? v.replace(/\f/g, '\\f').replace(/\x08/g, '\\b').replace(/\t(?=[a-z])/g, '\\t').replace(/\r(?=[a-z])/g, '\\r')
    : Array.isArray(v) ? v.map(mend) : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, mend(x)])) : v);
  // one note can hold one fix, { card, changed, tests }, just the card, or { fixes: [ ... ] }
  const parse = (it) => {
    const o = mend(A.taught.read(it.body)), list = Array.isArray(o.fixes) ? o.fixes : [o], named = it.title.replace(HEAD, '').trim();
    return list.map((f) => { const card = f && f.card && typeof f.card === 'object' ? f.card : f || {}; return { pid: String(card.id || (f && f.id) || named).trim(), card, changed: String((f && f.changed) || '').trim().slice(0, 300), tests: f && f.tests }; });
  };
  const refuse = (key, name, why) => { (S().cardFixBad = S().cardFixBad || {})[key] = { t: Date.now(), name, why }; };
  const one = async (page, it, f) => {
    const d = IDX()[f.pid]; if (!d) { refuse(f.pid || it.title, f.pid || it.title, ['there is no card with the id "' + f.pid + '"']); return 0; }
    const r = await page.tryFix(d.file, f.pid, X.of(f.pid), f.card, f.tests), st = S(), old = X.of(f.pid);
    if (r.bad) { refuse(f.pid, d.name, r.bad); return 0; }
    const note = (st.cardNotes || {})[f.pid];
    (st.cardFixes = st.cardFixes || {})[f.pid] = { t: Math.max(it.t, old ? old.t + 1 : 0), at: it.t, card: r.card, base: r.base, said: f.changed, txt: (note && note.txt) || '', was: old ? { card: old.card, base: old.base } : {} };
    if (note && (note.t || 0) <= it.t) delete st.cardNotes[f.pid]; // a comment made since then is about something else
    if (st.cardFixBad) delete st.cardFixBad[f.pid];
    return d.name;
  };

  /* ---------- the note ChatGPT reads ---------- */
  const flagged = () => Object.keys(S().cardNotes || {}).filter((k) => IDX()[k]).sort((a, b) => (S().cardNotes[a].t || 0) - (S().cardNotes[b].t || 0));
  const bads = () => Object.entries(S().cardFixBad || {});
  const sig = () => JSON.stringify([flagged().map((k) => [k, S().cardNotes[k].t]), bads().map(([k, b]) => [k, b.t])]);
  const LEVEL = { J: 'J, recognise it', Q: 'Q, recall it', K: 'K, use it' }, ROOM = 60000;
  const fence = (s) => '```\n' + String(s).replace(/```/g, "'''") + '\n```';
  const write = async (page) => {
    const ids = flagged(), mark = sig(), out = []; let size = 0, left = 0;
    for (const k of ids) {
      const d = IDX()[k], n = S().cardNotes[k]; if (!n) continue;
      const { card } = await page.current(d.file, k, X.of(k)), tt = A.topic(d.topicId);
      const text = `## ${d.name}\n\n- Card id: \`${k}\`\n- Topic: ${tt ? tt.subject.name + ', ' + tt.topic.name : d.subj}\n- Level: ${LEVEL[n.lv] || n.lv || 'not known'}\n- Leith's comment: ${n.txt || 'none, only the “Something wrong with this card?” button'}\n`
        + (n.asked ? `- Mark Areté gave: ${n.got} of ${n.total}\n\nWhat the card asked:\n${fence(n.asked)}\n\nWhat Leith answered, and how it was marked:\n${fence(n.result)}\n` : '- This comment is from before Areté kept answers, so the answer is not here.\n')
        + `\nThe card as it is now:\n\`\`\`json\n${JSON.stringify({ ...card, was: undefined })}\n\`\`\`\n`;
      if (out.length && size + text.length > ROOM) { left++; continue; }
      size += text.length; out.push(text);
    }
    const bad = bads().map(([, b]) => `- **${b.name}**: ${b.why.join('; ')}`);
    const body = `#cards #core\n\nCards Leith said were wrong while playing them. Before you fix one, read the Brain note [[${HOW}]]. Areté rewrites this note itself, and a card leaves it once its fix is in.\n\n`
      + (bad.length ? `## Fixes that did not pass Areté's checks\n\nThese cards have not changed. Send the fix again without the problem.\n\n${bad.join('\n')}\n\n` : '')
      + (ids.length ? `${A.plural(ids.length, 'card')} to fix.${left ? ` The first ${out.length} are here. The other ${left} appear once these are fixed.` : ''}\n\n${out.join('\n')}` : 'No cards to fix.\n');
    const n = A.brain.byTitle(LIST);
    if (!n) { if (ids.length || bad.length) A.brain.create(LIST, body); } else if (n.body !== body) { n.body = body; n.updated = Date.now(); }
    S().cardFixSig = mark; A.save();
  };

  /* ---------- working through both, whenever something is new ---------- */
  let busy = false, again = false, timer = 0;
  X.tick = async () => {
    const st = S(); if (busy) { again = true; return; } if (!st || !st.subjects || (!(st.cardFixIn || []).length && sig() === (st.cardFixSig === undefined ? '[[],[]]' : st.cardFixSig))) return;
    busy = true;
    try {
      const page = await A.playCards.page(), done = []; let failed = 0;
      for (const it of (S().cardFixIn || []).slice()) {
        let list = []; try { list = parse(it); } catch (e) { const k = it.title.replace(HEAD, '').trim() || it.title; refuse(k, k, [e.message]); failed++; }
        for (const f of list) { const name = await one(page, it, f); if (name) done.push(name); else failed++; }
        S().cardFixIn = (S().cardFixIn || []).filter((x) => x.t !== it.t || x.title !== it.title); A.save();
      }
      await write(page);
      if (done.length) A.toast(done.length === 1 ? 'Chat fixed a card: ' + done[0] : 'Chat fixed ' + done.length + ' cards');
      else if (failed) A.toast('A card fix did not pass the checks, so the card is unchanged');
      if ((done.length || failed) && /^#\/cards\/manage/.test(location.hash)) A.render();
    } catch (e) { if (window.console) console.error(e); /* offline: what is waiting stays in the save and is tried again */ }
    finally { busy = false; if (again) { again = false; X.soon(); } }
  };
  X.soon = () => { clearTimeout(timer); timer = setTimeout(X.tick, 800); };
  X.start = () => { setTimeout(X.tick, 4000); setInterval(X.tick, 60000); };

  /* ---------- two copies of the save: the latest of each ---------- */
  X.merge = (a, b, out) => {
    const last = (k) => { const m = Object.assign({}, a[k] || {}); Object.entries(b[k] || {}).forEach(([id, v]) => { if (!m[id] || (v.t || 0) > (m[id].t || 0)) m[id] = v; }); return m; };
    out.cardFixes = last('cardFixes'); out.cardFixBad = last('cardFixBad'); out.cardFixSig = '';
    Object.entries(out.cardFixes).forEach(([id, f]) => { const n = out.cardNotes[id], w = out.cardFixBad[id]; if (n && (n.t || 0) < f.at) delete out.cardNotes[id]; if (w && w.t < f.t) delete out.cardFixBad[id]; });
    const seen = {}; out.cardFixIn = (a.cardFixIn || []).concat(b.cardFixIn || []).filter((x) => { const k = x.title + x.body; if (seen[k]) return false; seen[k] = 1; return true; });
  };

  /* ---------- Manage cards ---------- */
  // the version before the fix and the fix change places, so pressing it again goes back
  X.swap = (pid) => {
    const f = (S().cardFixes || {})[pid]; if (!f) return;
    const now = { card: f.card, base: f.base }, was = f.was || {}; delete f.card; delete f.base;
    Object.assign(f, was.card ? was : {}, { was: now.card ? now : {}, old: f.old ? 0 : 1, t: Date.now() });
  };
  A.acts.cfSwap = (el) => { const f = S().cardFixes[el.dataset.id]; X.swap(el.dataset.id); A.save(); A.render(); A.toast(f.old ? 'The old version is back. Your progress is kept' : "Chat's version is back. Your progress is kept"); };
  A.acts.cfCopy = () => { const t = document.getElementById('cf-msg'); if (t) t.select(); (navigator.clipboard ? navigator.clipboard.writeText(X.PROMPT) : Promise.reject()).then(() => A.toast('Copied. Send it to Chat'), () => A.toast('Press copy on the selected text')); };
  A.acts.cfClear = () => { if (!confirm('Clear the whole list?')) return; S().cardNotes = {}; S().cardFixBad = {}; A.save(); A.render(); X.soon(); };
  const row = (pid, name, sub, acts) => `<div class="line"><span style="flex:1;min-width:0"><b>${esc(name)}</b><br><span class="note">${sub}</span></span>${acts}</div>`;
  const play = (pid) => `<button class="btn ghost sm" data-act="fcPlayOne" data-id="play-${esc(pid)}" data-name="${esc(IDX()[pid].name)}">Play it</button>`;
  X.panel = () => {
    const st = S(), ids = flagged(), bad = bads(), fixed = Object.entries(st.cardFixes || {}).filter(([k]) => IDX()[k]).sort((a, b) => b[1].t - a[1].t);
    const todo = ids.length || bad.length ? `<section class="panel"><h2 class="label">Cards you said were wrong (${ids.length})</h2><p class="note">Send Chat this message. The fixed cards arrive here the next time Areté syncs, and you keep your progress on them.</p>
      <textarea id="cf-msg" readonly rows="3" style="width:100%">${esc(X.PROMPT)}</textarea><div style="display:flex;gap:10px;margin:8px 0 4px"><button class="btn sm" data-act="cfCopy">Copy the message</button><button class="btn ghost sm" data-act="cfClear">Clear the list</button></div>
      ${ids.map((k) => row(k, IDX()[k].name, esc(st.cardNotes[k].txt || 'No comment') + (st.cardNotes[k].total ? ` · you got ${st.cardNotes[k].got} of ${st.cardNotes[k].total}` : ''), play(k))).join('')}
      ${bad.map(([k, b]) => row(k, b.name, 'Chat sent a fix that did not pass the checks, so the card has not changed. Send the message again and Chat will see why.', '')).join('')}</section>` : '';
    const done = fixed.length ? `<section class="panel"><h2 class="label">Cards Chat has fixed (${fixed.length})</h2>${fixed.map(([k, f]) => row(k, IDX()[k].name, (f.old ? 'You went back to the old version. ' : '') + esc(f.said || f.txt || 'Changed'), play(k) + `<button class="btn ghost sm" data-act="cfSwap" data-id="${esc(k)}">${f.old ? "Use Chat's version" : 'Use the old version'}</button>`)).join('')}</section>` : '';
    return todo + done;
  };
})();
