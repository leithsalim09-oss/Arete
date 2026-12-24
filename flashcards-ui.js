/* The Cards pages: deck list, study screen, add, import, images, options and the card browser. Logic is in flashcards.js. */
(function () {
  const A = window.A, F = A.fc, esc = A.esc;
  const QC = { new: 'var(--blue)', learn: 'var(--down)', review: 'var(--up)' };
  const num = (n, k) => `<span class="mono fc-n" style="color:${n ? QC[k] : 'var(--muted)'}">${n}</span>`;
  const deckOpts = (sel) => F.deckNames().map((d) => `<option value="${esc(d)}" ${d === sel ? 'selected' : ''}>${esc(d.replace(/::/g, ' / '))}</option>`).join('');
  const plain = (s) => String(s || '').replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\{\{c\d+::([\s\S]*?)(::[^}]*)?\}\}/g, '[$1]').replace(/\s+/g, ' ').trim();
  const msg = (id, t) => { const m = document.getElementById(id); if (m) m.textContent = t; };

  // cards you marked as wrong while playing, ready to paste to Claude
  const cardNotes = () => {
    const n = A.state.cardNotes || {}, ids = Object.keys(n).filter((k) => A.playCards.IDX[k]); if (!ids.length) return '';
    const text = ids.map((k) => `${A.playCards.IDX[k].name} (${k}${n[k].lv ? ', ' + n[k].lv : ''}): ${n[k].txt || 'something is wrong'}`).join('\n');
    return `<section class="panel"><h2 class="label">Cards you said were wrong (${ids.length})</h2><textarea id="fc-notes" readonly rows="${Math.min(10, ids.length + 1)}" style="width:100%">${esc(text)}</textarea><div style="display:flex;gap:10px"><button class="btn sm" data-act="fcCopyNotes">Copy for Claude</button><button class="btn ghost sm" data-act="fcClearNotes">Clear the list</button></div></section>`;
  };
  A.acts.fcCopyNotes = () => { const t = document.getElementById('fc-notes'); t.select(); (navigator.clipboard ? navigator.clipboard.writeText(t.value) : Promise.reject()).then(() => A.toast('Copied'), () => A.toast('Press copy on the selected text')); };
  A.acts.fcClearNotes = () => { if (!confirm('Clear the whole list?')) return; A.state.cardNotes = {}; A.save(); A.render(); };

  /* ---------- the Cards page ---------- */
  A.routes.cards = {
    render(q) {
      const cards = F.all(), all = F.counts(''), p = F.prefs();
      const names = F.deckNames();
      const deckRows = names.map((d) => {
        const c = F.counts(d), depth = d.split('::').length - 1, short = d.split('::').pop();
        return `<div class="line fc-deck" style="padding-left:${depth * 22}px"><button class="fc-deckname" data-act="fcStudy" data-deck="${esc(d)}">${esc(short)}</button><span class="fc-nums">${num(c.new, 'new')}${num(c.learn, 'learn')}${num(c.review, 'review')}</span><button class="btn ghost sm fc-deckdel" data-act="fcDelDeck" data-deck="${esc(d)}" aria-label="Delete deck ${esc(d.replace(/::/g, ' / '))}" title="Delete this deck and its cards">Delete</button></div>`;
      }).join('');
      const ret = F.retention(30), fc = F.forecast(7), mx = Math.max(1, ...fc);
      const sid = A.state.subjects[0].id;
      const search = (q.find || '').toLowerCase(), fdeck = q.deck || '';
      const shown = cards.filter((c) => F.inDeck(c, fdeck) && (!search || (c.front + ' ' + c.back + ' ' + c.tags.join(' ') + ' ' + c.deck).toLowerCase().indexOf(search) >= 0)).slice().sort((a, b) => (a.deck < b.deck ? -1 : a.deck > b.deck ? 1 : a.pos - b.pos));
      const list = shown.slice(0, 150).map((c) => `<div class="line"><span class="tag" style="background:${c.queue === 'suspended' ? 'var(--muted)' : A.color(c.subjectId) === 'var(--muted)' ? 'var(--lilac)' : A.color(c.subjectId)}">${{ basic: 'BASIC', reverse: 'REVERSE', cloze: 'CLOZE ' + (c.cloze || ''), scheme: 'SCHEME', play: 'PLAY' }[c.type] || 'BASIC'}</span><div style="flex:1 1 260px;min-width:0"><div style="font-size:15px;font-weight:600;overflow-wrap:anywhere">${esc(plain(c.type === 'reverse' ? c.back : c.front).slice(0, 160))}</div><div class="mono muted" style="font-size:11px;margin-top:2px">${esc(c.deck.replace(/::/g, ' / '))}. ${F.dueText(c)}${c.lapses ? '. ' + c.lapses + ' LAPSES' : ''}${c.tags.length ? '. #' + esc(c.tags.join(' #')) : ''}</div></div>${c.type === 'play' ? `<button class="btn ghost sm" data-act="fcPlayOne" data-id="${c.id}" data-name="${esc(c.front)}">Play</button>` : `<a class="btn ghost sm" href="#/cards/edit?id=${c.id}">Edit</a>`}<button class="btn ghost sm" data-act="fcSuspend" data-id="${c.id}">${c.queue === 'suspended' ? 'Unsuspend' : 'Suspend'}</button><button class="btn ghost sm" data-act="fcDel" data-id="${c.id}" aria-label="Delete card">Delete</button></div>`).join('');
      const missing = F.missingImages();
      const mb = (F.mediaBytes() / 1e6).toFixed(2);
      const opt = (k, label, v, hint) => `<label class="f">${label}<input name="${k}" value="${esc(v)}" inputmode="decimal">${hint ? `<span class="mono muted" style="font-size:11px">${hint}</span>` : ''}</label>`;
      return `<section style="display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px"><div><div class="label" style="letter-spacing:0.2em"><a href="#/cards" style="color:inherit">Cards</a></div><h1 class="h1" style="margin-top:6px">Manage cards</h1><p class="note">${all.new + all.learn + all.review} to study today.</p><div class="fc-nums" style="margin-top:8px">${num(all.new, 'new')}<span class="mono muted">NEW</span>${num(all.learn, 'learn')}<span class="mono muted">LEARNING</span>${num(all.review, 'review')}<span class="mono muted">TO REVIEW</span></div></div>
        <div style="display:flex;flex-wrap:wrap;gap:10px"><button class="btn" data-act="fcStudy" data-deck="" ${all.new + all.learn + all.review ? '' : 'disabled'}>Study all decks</button><button class="btn ghost" data-act="sprint" ${F.sprintIds('').length ? '' : 'disabled'}>Card sprint</button>${cards.length ? '<a class="btn ghost" href="#/cards/reset" style="color:var(--down)">Reset all cards</a>' : ''}</div></section>
        <section class="row" style="align-items:flex-start">
          <div class="panel col" style="flex:3 1 380px"><div style="display:flex;justify-content:space-between;gap:10px;align-items:center"><h2 class="label">Decks</h2><span class="fc-nums mono muted" style="font-size:11px"><span style="color:${QC.new}">NEW</span><span style="color:${QC.learn}">LEARN</span><span style="color:${QC.review}">DUE</span></span></div>${deckRows || '<p class="note">No decks yet. Add a card or import a CSV below.</p>'}<p class="note">${cards.length} cards. Tap a deck to study it. Delete removes a deck, its subdecks, their progress and images only they use. New cards a day: ${F.subjects().map((x) => esc(x.name) + ' ' + (p.newBy[x.id] != null ? p.newBy[x.id] : p.newPerDay)).join(', ')}. Up to ${p.revPerDay} reviews a day per subject. Days start at 4am.</p>${cards.length ? '<div><a class="btn ghost sm" href="#/cards/reset" style="color:var(--down)">Reset all cards</a></div>' : ''}</div>
          <div class="panel col" style="flex:2 1 280px"><h2 class="label">Today</h2><div class="fc-nums"><span><span class="mono" style="font-size:30px;font-weight:700">${all.studied}</span> <span class="mono muted">STUDIED</span></span><span><span class="mono" style="font-size:30px;font-weight:700">${ret ? ret.pct + '%' : '--'}</span> <span class="mono muted">RETENTION, 30 DAYS</span></span></div>
            <div class="label" style="font-size:11px">Reviews due, next 7 days</div><div class="fc-fore" role="img" aria-label="Reviews due over the next 7 days: ${fc.join(', ')}">${fc.map((n, i) => `<div><i style="height:${Math.round((n / mx) * 60)}px"></i><span class="mono">${n}</span><span class="mono muted">${i ? '+' + i : 'TODAY'}</span></div>`).join('')}</div></div>
        </section>
        <form class="panel" data-form="fcAdd" style="gap:16px"><h2 class="label">Add a card</h2>
          <div class="fr"><label class="f">Deck (only if no topic is picked. With a topic, the card goes in that topic's deck)<input name="deck" list="fc-decks" value="${esc(A.ui.fcDeck || names[0] || 'Default')}" required maxlength="120"><datalist id="fc-decks">${names.map((d) => `<option value="${esc(d)}">`).join('')}</datalist><span class="mono muted" style="font-size:11px">Use :: for subdecks, e.g. Economics::Supply side</span></label>
            <label class="f">Type<select name="type"><option value="basic">Basic</option><option value="reversed">Basic and reversed</option><option value="cloze">Cloze</option><option value="scheme">Mark scheme. Tick the points</option></select></label></div>
          <div class="fr"><label class="f">Subject (optional, nudges your rating)<select name="subjectId" data-topics="#fct"><option value="">None</option>${A.subjectOptions('')}</select></label><label class="f" style="flex:2 1 220px">Topic<select name="topicId" id="fct">${A.topicOptions(sid, '')}</select></label></div>
          <label class="f">Front. For cloze, wrap answers like {{c1::answer}} or {{c1::answer::hint}}<textarea name="front" required rows="3" maxlength="4000"></textarea></label>
          <label class="f">Back (cloze: extra info; mark scheme: one point per line)<textarea name="back" rows="4" maxlength="6000"></textarea></label>
          <div class="fr"><label class="f">Image on the front<input type="file" name="fimg" accept="image/*"></label><label class="f">Image on the back<input type="file" name="bimg" accept="image/*"></label></div>
          <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap"><button class="btn sm" type="submit">Add card</button><span class="note" id="fc-addmsg"></span></div></form>
        <section class="row" style="align-items:flex-start">
          <form class="panel col" data-form="fcImport" style="flex:3 1 380px;gap:14px"><h2 class="label">Import from Anki or a CSV</h2>
            <p class="note">Choose the .csv or .txt (an Anki "Notes in plain text" export works) and its images together. Columns: front, back, then tags. A header row (Front, Back, Tags, Deck, Type) or Anki's #separator, #deck, #tags lines are understood. Cards whose front already exists in the deck are updated and keep their progress, like Anki.</p>
            <label class="f">File and images<input type="file" name="files" multiple accept=".csv,.txt,.tsv,text/csv,text/plain,image/*"></label>
            <label class="f">Or paste lines here<textarea name="paste" rows="3" placeholder="Front,Back,Tags&#10;Define privatisation,The transfer of a firm from the public to the private sector,econ"></textarea></label>
            <div class="fr"><label class="f">Deck (if the file does not say)<input name="deck" list="fc-decks" placeholder="From the file name"></label><label class="f">Subject (optional)<select name="subjectId" data-topics="#fcit"><option value="">None</option>${A.subjectOptions('')}</select></label><label class="f">Topic<select name="topicId" id="fcit">${A.topicOptions(sid, '')}</select></label></div>
            <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap"><button class="btn sm" type="submit">Import</button><span class="note" id="fc-impmsg" style="white-space:pre-wrap"></span></div></form>
          <form class="panel col" data-form="fcImages" style="flex:2 1 280px;gap:14px"><h2 class="label">Images</h2><p class="note">${Object.keys(A.state.media || {}).length} images, ${mb} MB of 2.5 MB. Images are shrunk to 900 px so they sync with the rest of Areté. A card that names an image by file name, like &lt;img src="laffer.png"&gt;, shows it once an image with that name is added here.</p>${missing.length ? `<p class="note" style="color:var(--yellow)">Missing: ${missing.slice(0, 12).map(esc).join(', ')}${missing.length > 12 ? ' and ' + (missing.length - 12) + ' more' : ''}</p>` : ''}
            <label class="f">Add images<input type="file" name="files" multiple accept="image/*"></label><div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap"><button class="btn sm ghost" type="submit">Add images</button><span class="note" id="fc-imgmsg"></span></div></form>
        </section>
        <details class="panel"><summary class="label" style="cursor:pointer">Deck options (Anki defaults)</summary>
          <form data-form="fcPrefs" style="display:flex;flex-direction:column;gap:14px;margin-top:14px"><div class="fr">${F.subjects().map((x) => opt('new_' + x.id, 'New ' + x.name + ' cards a day', p.newBy[x.id] != null ? p.newBy[x.id] : p.newPerDay)).join('')}${opt('newPerDay', 'New cards a day, other decks', p.newPerDay)}${opt('revPerDay', 'Maximum reviews a day', p.revPerDay)}${opt('steps', 'Learning steps (minutes)', p.steps.join(' '), 'e.g. 1 10')}${opt('gradIvl', 'Graduating interval (days)', p.gradIvl)}${opt('easyIvl', 'Easy interval (days)', p.easyIvl)}</div>
            <div class="fr">${opt('relearn', 'Relearning steps (minutes)', p.relearn.join(' '))}${opt('leech', 'Leech threshold (lapses)', p.leech)}${opt('maxIvl', 'Maximum interval (days)', p.maxIvl)}${opt('startEase', 'Starting ease', p.startEase)}${opt('easyBonus', 'Easy bonus', p.easyBonus)}${opt('hardIvl', 'Hard interval', p.hardIvl)}${opt('ivlMod', 'Interval modifier', p.ivlMod)}</div>
            <div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn sm" type="submit">Save options</button><button class="btn ghost sm" type="button" data-act="fcPrefsReset">Back to defaults</button></div></form></details>
        <section class="panel" id="fc-browse"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;align-items:flex-end"><h2 class="label">Browse</h2>
          <form data-form="fcFind" class="fr" style="flex:1 1 400px;justify-content:flex-end"><label class="f">Search<input name="find" value="${esc(q.find || '')}" placeholder="Text or tag"></label><label class="f">Deck<select name="deck"><option value="">All decks</option>${deckOpts(fdeck)}</select></label><button class="btn ghost sm" type="submit" style="align-self:flex-end">Find</button></form></div>
          <p class="note">${shown.length} ${shown.length === 1 ? 'card' : 'cards'}${shown.length > 150 ? ', first 150 shown' : ''}.${fdeck ? ` <button class="btn ghost sm" data-act="fcDelDeck" data-deck="${esc(fdeck)}" style="color:var(--down)">Delete this deck</button>` : ''}</p>${list || '<p class="note">No cards found.</p>'}</section>${(A.state.cardsOld || []).length ? `<section class="panel"><h2 class="label">Old cards</h2><p class="note">${A.plural(A.state.cardsOld.length, 'old card')} set aside when the cards you play took over. <a href="#/cards/old">See them or bring any back</a></p></section>` : ''}${cardNotes()}`;
    }
  };
  A.routes['cards/review'] = { render: () => A.routes['cards/study'].render(), mount: () => A.routes['cards/study'].mount() };

  F.missingImages = () => {
    const set = new Set(), m = A.state.media || {};
    F.all().forEach((c) => (c.front + ' ' + c.back).replace(/<img[^>]+src=["']?([^"'>\s]+)/gi, (x, src) => { const k = String(src).split(/[\\/]/).pop().trim().toLowerCase(); if (!/^(data:|https?:)/i.test(src) && !m[k]) set.add(src); return x; }));
    return Array.from(set);
  };

  /* ---------- actions on the Cards page ---------- */
  A.acts.fcStudy = (el) => F.start(el.dataset.deck || '', false);
  A.acts.fcSuspend = (el) => { const c = F.all().find((x) => x.id === el.dataset.id); if (!c) return; if (c.queue === 'suspended') { c.queue = c._was || (c.reps ? 'review' : 'new'); } else { c._was = c.queue; c.queue = 'suspended'; } c.mod = c.sched = Date.now(); A.save(); A.render(); };
  A.acts.fcDel = (el) => { if (!confirm('Delete this card and its progress?')) return; F.remove((c) => c.id === el.dataset.id); A.save(); if (/^#\/cards\/edit/.test(location.hash)) location.hash = '#/cards'; else A.render(); };
  A.acts.delCard = A.acts.fcDel;
  A.acts.fcDelDeck = (el) => {
    const d = el.dataset.deck, n = F.all().filter((c) => F.inDeck(c, d)).length;
    if (!n || !confirm('Delete the deck "' + d.replace(/::/g, ' / ') + '" and all ' + n + (n === 1 ? ' card' : ' cards') + ' in it, with their progress? This cannot be undone.')) return;
    const r = F.remove((c) => F.inDeck(c, d)); A.save();
    if (location.hash !== '#/cards') location.hash = '#/cards'; else A.render();
    A.toast(r.cards + (r.cards === 1 ? ' card' : ' cards') + ' deleted' + (r.images ? ', ' + r.images + (r.images === 1 ? ' image' : ' images') : ''));
  };
  /* ---------- Reset all cards: its own page, so it is easy to find and needs no pop up prompt ---------- */
  A.routes['cards/reset'] = {
    render() {
      const cards = F.all(), n = cards.length, seen = cards.filter((c) => c.reps || c.queue !== 'new').length;
      const imgs = Object.keys(A.state.media || {}).length, logs = (A.state.revlog || []).length;
      if (!n) return `<section class="panel"><h1 class="h1">No cards to reset</h1><p class="note">Your deck is already empty.</p><div><a class="btn" href="#/cards">Back to cards</a></div></section>`;
      return `<section><div class="label" style="letter-spacing:0.2em"><a href="#/cards" style="color:inherit">Cards</a></div><h1 class="h1" style="margin-top:6px">Reset all cards</h1><p class="note">You have ${n} ${n === 1 ? 'card' : 'cards'} in ${F.deckNames().length} ${F.deckNames().length === 1 ? 'deck' : 'decks'}, ${seen} studied at least once, ${logs} saved ${logs === 1 ? 'review' : 'reviews'} and ${imgs} ${imgs === 1 ? 'image' : 'images'}. Pick one.</p></section>
        <section class="row" style="align-items:flex-start">
          <div class="panel col" style="flex:1 1 300px;gap:14px"><h2 class="label">Start again with the same cards</h2><div><button class="btn" data-act="fcResetAll">Make every card new</button></div></div>
          <form class="panel col" data-form="fcDelAll" style="flex:1 1 300px;gap:14px"><h2 class="label" style="color:var(--down)">Delete every card</h2><p class="note">Removes all ${n} cards in every deck, their review history and their images. This cannot be undone. If you use sync, your other devices empty too the next time they sync.</p><label class="f">Type DELETE to confirm<input name="confirm" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="DELETE"></label><div><button class="btn ghost" type="submit" style="color:var(--down)">Delete all cards</button></div></form>
        </section>`;
    },
  };
  A.acts.fcResetAll = () => {
    const r = F.resetAll(); A.save();
    location.hash = '#/cards';
    A.toast(r + (r === 1 ? ' card is' : ' cards are') + ' new again');
  };
  A.forms.fcDelAll = (f) => {
    if (f.confirm.value.trim().toUpperCase() !== 'DELETE') { A.toast('Type DELETE in the box first. Nothing was deleted.'); return; }
    const r = F.remove(() => true); A.save();
    location.hash = '#/cards';
    A.toast(r.cards + (r.cards === 1 ? ' card' : ' cards') + ' deleted' + (r.images ? ', ' + r.images + (r.images === 1 ? ' image' : ' images') : ''));
  };
  A.acts.fcDelAll = () => { location.hash = '#/cards/reset'; };
  A.forms.fcFind = (f) => { const p = []; if (f.find.value.trim()) p.push('find=' + encodeURIComponent(f.find.value.trim())); if (f.deck.value) p.push('deck=' + encodeURIComponent(f.deck.value)); location.hash = '#/cards/manage' + (p.length ? '?' + p.join('&') : ''); };
  A.forms.fcPrefs = (f) => {
    const n = (k, lo, hi) => { const v = Number(f[k].value); return isFinite(v) ? A.clamp(v, lo, hi) : F.DEF[k]; };
    const st = (k) => f[k].value.split(/[\s,]+/).map(Number).filter((x) => isFinite(x) && x > 0);
    const newBy = {}; F.subjects().forEach((x) => { if (f['new_' + x.id]) { const v = Number(f['new_' + x.id].value); newBy[x.id] = isFinite(v) ? Math.round(A.clamp(v, 0, 9999)) : F.DEF.newBy[x.id]; } });
    A.state.cardPrefs = { newBy, newPerDay: Math.round(n('newPerDay', 0, 9999)), revPerDay: Math.round(n('revPerDay', 0, 99999)), steps: st('steps'), relearn: st('relearn'), gradIvl: Math.round(n('gradIvl', 1, 365)), easyIvl: Math.round(n('easyIvl', 1, 365)), leech: Math.round(n('leech', 1, 99)), maxIvl: Math.round(n('maxIvl', 1, 36500)), startEase: n('startEase', 1.3, 5), easyBonus: n('easyBonus', 1, 5), hardIvl: n('hardIvl', 1, 3), ivlMod: n('ivlMod', 0.1, 5), minIvl: 1, learnAhead: 20 };
    A.save(); A.render(); A.toast('Deck options saved');
  };
  A.acts.fcPrefsReset = () => { A.state.cardPrefs = null; A.save(); A.render(); A.toast('Back to Anki defaults'); };

  const imgTag = async (input) => {
    const f = input && input.files && input.files[0];
    if (!f) return '';
    const r = await F.addImages([f]);
    if (!r.n) { A.toast(r.skipped[0] || 'That image could not be read'); return ''; }
    return '<img src="' + esc(f.name) + '">';
  };
  A.forms.fcAdd = async (f) => {
    const type = f.type.value, deck = f.subjectId.value && f.topicId.value ? F.deckFor(f.subjectId.value, f.topicId.value) : f.deck.value.trim().replace(/\s*::\s*/g, '::') || 'Default';
    let front = f.front.value.trim(), back = f.back.value.trim();
    if (!front) return;
    if (type === 'cloze' && !F.clozeNums(front).length) { msg('fc-addmsg', 'A cloze card needs at least one {{c1::answer}} in the front.'); return; }
    if (type === 'scheme' && !back) { msg('fc-addmsg', 'Put each mark point on its own line in the back.'); return; }
    const fi = await imgTag(f.fimg), bi = await imgTag(f.bimg);
    let html = false;
    if (fi || bi) { html = true; const h = (s) => esc(s).replace(/\n/g, '<br>'); front = h(front) + (fi ? '<br>' + fi : ''); back = h(back) + (bi ? '<br>' + bi : ''); }
    const r = F.upsert({ deck, type, front, back, html, subjectId: f.subjectId.value, topicId: f.subjectId.value ? f.topicId.value : '', points: type === 'scheme' ? f.back.value.split('\n').map((x) => x.trim()).filter(Boolean) : undefined });
    A.ui.fcDeck = deck;
    A.save(); A.render();
    A.toast(r.added ? (r.added === 1 ? 'Card added' : r.added + ' cards added') : r.updated ? 'That front was already in the deck, so it was updated' : r.error || 'Nothing added');
  };
  A.forms.fcImages = async (f) => {
    const files = Array.from((f.files && f.files.files) || []);
    if (!files.length) { msg('fc-imgmsg', 'Choose some images first.'); return; }
    msg('fc-imgmsg', 'Adding...');
    const r = await F.addImages(files);
    A.save(); A.render(); A.toast(r.n + (r.n === 1 ? ' image' : ' images') + ' added' + (r.skipped.length ? '. ' + r.skipped[0] : ''));
  };
  A.forms.fcImport = async (f) => {
    const files = Array.from((f.files && f.files.files) || []);
    const txtFile = files.find((x) => /\.(csv|txt|tsv)$/i.test(x.name) || /^text\//.test(x.type));
    const imgs = files.filter((x) => x !== txtFile && (/^image\//.test(x.type) || /\.(png|jpe?g|gif|webp|svg)$/i.test(x.name)));
    let txt = f.paste.value;
    if (txtFile) txt = await txtFile.text();
    if (!txt.trim()) { msg('fc-impmsg', 'Choose a CSV or text file, or paste some lines.'); return; }
    msg('fc-impmsg', 'Importing...');
    let deck = f.deck.value.trim();
    if (!deck && txtFile) deck = txtFile.name.replace(/\.[^.]+$/, '').replace(/[-_]+/g, ' ').replace(/\banki\b/i, '').trim().replace(/^./, (c) => c.toUpperCase()) || 'Imported';
    const img = imgs.length ? await F.addImages(imgs) : { n: 0, skipped: [] };
    const have = {}; Object.keys(A.state.media || {}).forEach((k) => { have[k] = 1; });
    if (f.subjectId.value && f.topicId.value) deck = F.deckFor(f.subjectId.value, f.topicId.value);
    const r = F.parseImport(txt, { deck: deck || 'Imported', forceDeck: !!(f.subjectId.value && f.topicId.value), subjectId: f.subjectId.value, topicId: f.subjectId.value ? f.topicId.value : '', images: have });
    if (r.error) { msg('fc-impmsg', r.error); return; }
    let added = 0, updated = 0; const bad = [];
    r.notes.forEach((n, i) => { const x = F.upsert(n); added += x.added; updated += x.updated; if (x.error) bad.push('Row ' + (i + 1) + ': ' + x.error); });
    A.save();
    const lines = [added + ' new cards, ' + updated + ' updated' + (img.n ? ', ' + img.n + ' images' : '') + '.'];
    if (r.missing.length) lines.push('Images not chosen yet: ' + r.missing.slice(0, 8).join(', ') + (r.missing.length > 8 ? '...' : '') + '. Add them under Images.');
    bad.slice(0, 4).forEach((b) => lines.push(b)); img.skipped.slice(0, 3).forEach((b) => lines.push(b));
    A.render();
    msg('fc-impmsg', lines.join('\n'));
    A.toast(added + ' cards imported' + (updated ? ', ' + updated + ' updated' : ''));
  };

  /* ---------- edit one card ---------- */
  A.routes['cards/edit'] = {
    render(q) {
      const c = F.all().find((x) => x.id === q.id);
      if (!c || c.type === 'play') return `<section class="panel"><h1 class="h1">${c ? 'This card is played, not edited' : 'Card not found'}</h1><div><a class="btn" href="#/cards">Back to cards</a></div></section>`;
      const sibs = c.nid ? F.all().filter((x) => x.nid === c.nid).length : 1;
      const f = F.faces(c);
      return `<section><a class="mono muted" href="#/cards" style="font-size:12px">BACK TO CARDS</a><div class="label" style="margin-top:12px">Edit card</div><h1 class="h1" style="margin-top:6px;font-size:clamp(26px,4vw,40px)">${esc(c.deck.replace(/::/g, ' / '))}</h1></section>
        <form class="panel" data-form="fcEdit" style="gap:16px"><input type="hidden" name="id" value="${c.id}">
          <div class="fr"><label class="f">Deck<input name="deck" list="fc-decks2" value="${esc(c.deck)}" required><datalist id="fc-decks2">${F.deckNames().map((d) => `<option value="${esc(d)}">`).join('')}</datalist></label><label class="f">Tags (space separated)<input name="tags" value="${esc(c.tags.join(' '))}"></label></div>
          <div class="fr"><label class="f">Subject<select name="subjectId" data-topics="#fcet"><option value="">None</option>${A.subjectOptions(c.subjectId)}</select></label><label class="f" style="flex:2 1 220px">Topic<select name="topicId" id="fcet">${c.topicId ? '' : '<option value="">(no topic)</option>'}${A.topicOptions(c.subjectId || A.state.subjects[0].id, c.topicId)}</select></label></div>
          <label class="f">Front${c.html ? ' (HTML)' : ''}<textarea name="front" rows="4">${esc(c.front)}</textarea></label>
          <label class="f">${c.type === 'scheme' ? 'Mark points, one per line' : 'Back'}${c.html ? ' (HTML)' : ''}<textarea name="back" rows="5">${esc(c.type === 'scheme' ? c.points.join('\n') : c.back)}</textarea></label>
          ${sibs > 1 ? `<p class="note">This card shares its text with ${sibs - 1} other ${sibs === 2 ? 'card' : 'cards'} (reversed or cloze). Edits change them all.</p>` : ''}
          <p class="mono muted" style="font-size:12px">${F.dueText(c)}. ${c.reps} REVIEWS, ${c.lapses} LAPSES${c.ease ? ', EASE ' + Math.round(c.ease * 100) + '%' : ''}</p>
          <div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn sm" type="submit">Save</button><button class="btn ghost sm" type="button" data-act="fcForget" data-id="${c.id}">Reset progress (make it new)</button><button class="btn ghost sm" type="button" data-act="fcDel" data-id="${c.id}" style="color:var(--down)">Delete</button></div></form>
        <section class="panel revcard"><div class="label" style="font-size:11px">Preview</div><div class="fc-face">${f.front}</div><hr class="fc-hr"><div class="fc-face">${f.back}</div></section>`;
    }
  };
  A.forms.fcEdit = (f) => {
    const c = F.all().find((x) => x.id === f.id.value);
    if (!c) return;
    const group = c.nid ? F.all().filter((x) => x.nid === c.nid) : [c];
    const sid = f.subjectId && f.subjectId.value && f.topicId && f.topicId.value ? f.subjectId.value : '', tid = sid ? f.topicId.value : '';
    const front = f.front.value, back = f.back.value, tags = f.tags.value.split(/\s+/).filter(Boolean);
    // picking a topic files the card in that topic's deck (keeping any sub-deck that was typed after the topic)
    let deck = f.deck.value.trim().replace(/\s*::\s*/g, '::') || 'Default';
    if (sid) deck = F.deckFor(sid, tid, deck.split('::').slice(2).join(' '));
    if (c.type === 'cloze') {
      const nums = F.clozeNums(front);
      if (!nums.length) { A.toast('A cloze card needs at least one {{c1::...}}'); return; }
      const have = group.map((x) => x.cloze);
      nums.filter((k) => have.indexOf(k) < 0).forEach((k) => { const add = F.makeCards({ deck, type: 'cloze', front: '{{c' + k + '::x}}', back, html: c.html, tags, subjectId: c.subjectId, topicId: c.topicId })[0]; add.nid = c.nid; add.cloze = k; add.front = front; A.state.cards.push(add); group.push(add); });
    }
    group.forEach((x) => { x.mod = Date.now(); x.front = front; x.deck = deck; x.tags = tags; if (sid) { x.subjectId = sid; x.topicId = tid; } if (x.type === 'scheme') x.points = back.split('\n').map((s) => s.trim()).filter(Boolean); else x.back = back; });
    A.save(); A.toast('Saved'); A.render();
  };
  A.acts.fcForget = (el) => {
    const c = F.all().find((x) => x.id === el.dataset.id);
    if (!c || !confirm('Reset this card to new? Its review history stays, its interval is lost.')) return;
    F.fresh(c);
    A.save(); A.render(); A.toast('Card reset to new');
  };

  /* ---------- study ---------- */
  A.routes['cards/study'] = {
    render() {
      const s = A.ui.review || F.restore();
      if (!s) return `<section class="panel"><h1 class="h1">Nothing to study</h1><div><a class="btn" href="#/cards">Back to cards</a></div></section>`;
      if (s.done) {
        const tot = s.again + s.hard + s.good + s.easy;
        let extra = '';
        if (s.cram) extra = ``;
        if (s.sprint) {
          const raw = s.end - s.start, total = raw + s.again * 5000 + s.hard * 2000, last = A.state.qualis.find((x) => x.id === s.qid), grid = last ? A.qualiGrid(A.qualiKey(last)) : [], pole = grid[0];
          extra = `<div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:16px"><span class="timer" style="font-size:clamp(44px,8vw,80px)">${A.time(total)}</span><div class="mono ${last && pole && last.id === pole.id ? 'up' : 'warn'}" style="font-size:20px;font-weight:700">${last && pole && last.id === pole.id ? 'NEW POLE' : pole ? '+' + ((total - pole.total) / 1000).toFixed(3) : ''}</div></div><div class="note">${A.time(raw)} on the clock, plus ${s.again * 5 + s.hard * 2} seconds in penalties.</div>`;
        }
        const lrn = F.all().filter((c) => F.inDeck(c, s.deck) && (c.queue === 'learn' || c.queue === 'relearn')).sort((a, b) => a.due - b.due)[0];
        const wait = lrn && !s.sprint && !s.cram ? Math.max(1, Math.round((lrn.due - Date.now()) / 60000)) : 0;
        return `<section><div class="label">${s.sprint ? 'Card sprint complete' : s.cram ? esc(s.cram) : esc(s.deck ? s.deck.replace(/::/g, ' / ') : 'All decks')}</div><h1 class="h1" style="margin-top:6px">${s.sprint || s.cram ? tot + ' cards done' : 'Congratulations! You have finished this deck for now.'}</h1></section>
          <section class="panel" style="gap:12px">${extra}${wait ? `<p class="note">A learning card is due again in ${wait} ${wait === 1 ? 'minute' : 'minutes'}. Anki would wait for it too. <button class="btn ghost sm" data-act="fcStudy" data-deck="${esc(s.deck)}">Check again</button></p>` : ''}
          <div class="fr" style="gap:12px">${[['AGAIN', s.again, 'var(--down)'], ['HARD', s.hard, 'var(--yellow)'], ['GOOD', s.good, 'var(--up)'], ['EASY', s.easy, 'var(--blue)']].map((x) => `<div class="stat" style="flex:1 1 120px"><div class="label" style="font-size:11px">${x[0]}</div><div class="mono" style="font-size:36px;font-weight:700;color:${x[2]}">${x[1]}</div></div>`).join('')}</div>
          <div style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn" href="#/cards">Back to cards</a>${s.undo.length ? '<button class="btn ghost" data-act="fcUndo">Undo last answer</button>' : ''}<a class="btn ghost" href="#/">Home</a></div></section>`;
      }
      const c = F.all().find((x) => x.id === s.cur);
      if (!c) { F.advance(); return A.routes['cards/study'].render(); }
      const t = A.topic(c.topicId), faces = F.faces(c);
      const cn = s.sprint || s.cram ? null : F.counts(s.deck);
      const curQ = c.queue === 'new' ? 'new' : c.queue === 'review' ? 'review' : 'learn';
      const cnt = cn ? `<span class="fc-nums">${['new', 'learn', 'review'].map((k) => `<span class="mono fc-n ${k === curQ ? 'cur' : ''}" style="color:${QC[k]}">${cn[k]}</span>`).join('')}</span>` : `<span class="mono muted" style="font-size:12px;font-weight:700">${s.n + 1}/${s.n + s.list.length}</span>${s.sprint ? '<span class="timer" id="rv-time" style="font-size:18px">0:00</span>' : ''}`;
      let body = '';
      if (s.flipped) {
        body = '<hr class="fc-hr" id="answer">';
        if (c.type === 'scheme') body += `<div style="display:flex;flex-direction:column;gap:10px"><div class="label" style="font-size:11px">Mark scheme. Tap the points you had</div>${c.points.map((p, i) => `<button class="point ${s.got[i] ? 'on' : ''}" data-act="tick" data-i="${i}" aria-pressed="${!!s.got[i]}"><span class="box">${s.got[i] ? '1' : ''}</span><span>${esc(p)}</span></button>`).join('')}</div>`;
        body += `<div class="fc-face">${faces.back}</div>`;
      }
      let sug = -1;
      if (s.flipped && c.type === 'scheme') { const k = s.got.filter(Boolean).length; sug = k === c.points.length ? 2 : k === 0 ? 0 : 1; }
      const now = Date.now();
      const grades = s.flipped ? `<div class="grades fc-grades">${[['Again', 'var(--down)'], ['Hard', 'var(--yellow)'], ['Good', 'var(--up)'], ['Easy', 'var(--blue)']].map((g, i) => `<button data-act="grade" data-g="${i}" style="border-color:${g[1]};color:${g[1]};${i === sug ? 'box-shadow:0 0 0 3px ' + g[1] + '55' : ''}"><span>${F.label(c, i, now)}</span>${g[0]}</button>`).join('')}</div>` : `<button class="btn" style="min-height:56px;font-size:17px" data-act="flip">Show answer</button>`;
      // the card animates in when it is new and turns over when the answer shows, but not on other re-renders (ticking a point)
      const seen = A.ui.fcShown || {}, anim = seen.id !== c.id ? 'fcx-in' : s.flipped && !seen.flipped ? 'fcx-turn' : '';
      A.ui.fcShown = { id: c.id, flipped: !!s.flipped };
      const leftN = cn ? cn.new + cn.learn + cn.review : s.list.length, doneShare = s.n + leftN ? s.n / (s.n + leftN) : 0;
      return `<div class="fcx-run" style="--c:${A.color(c.subjectId)}"><i style="width:${Math.round(doneShare * 100)}%"></i></div>
        <section style="display:flex;align-items:center;gap:14px;flex-wrap:wrap"><button class="icon-btn" data-act="fcClose" aria-label="End this session">&times;</button><span class="label" style="flex:1;color:${A.color(c.subjectId)}">${s.cram ? esc(s.cram) + '. ' : ''}${esc(c.deck.replace(/::/g, ' / '))}${t && c.deck.indexOf(t.topic.name) < 0 ? '. ' + esc(t.topic.name) : ''}</span>${cnt}<button class="btn ghost sm" data-act="fcUndo" ${s.undo.length ? '' : 'disabled'} title="Undo (Z)">Undo</button></section>
        <section class="panel revcard fcx-card ${anim}" style="--c:${A.color(c.subjectId)}"><div class="fc-face fc-front">${faces.front}</div>${body}</section>${grades}
        <p class="mono muted" style="font-size:11px;text-align:center">SPACE shows the answer, then 1 AGAIN, 2 HARD, 3 GOOD, 4 EASY. Z undoes.</p>`;
    },
    mount() {
      const s = A.ui.review;
      if (!s || s.done || !s.sprint) return;
      const el = document.getElementById('rv-time');
      if (!el) return;
      const t = () => { el.textContent = A.clock(Date.now() - s.start); };
      t(); A.ui.intervals.push(setInterval(t, 500));
    }
  };
  A.acts.flip = () => { const s = A.ui.review; if (!s || s.done) return; s.flipped = true; A.render(); };
  A.acts.tick = (el) => { const s = A.ui.review; s.got[+el.dataset.i] = !s.got[+el.dataset.i]; A.render(); };
  A.acts.grade = (el) => F.answer(+el.dataset.g);
  A.acts.fcUndo = () => F.undo();
  A.acts.fcClose = () => { F.drop(); location.hash = '#/cards'; };
  A.acts.review = () => F.start('', false);

  document.addEventListener('keydown', (e) => {
    if (!/^#\/cards\/(study|review)/.test(location.hash) || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.target.closest && e.target.closest('input, textarea, select')) return;
    const s = A.ui.review;
    if (!s || s.done || document.getElementById('playhost')) return; // a card you play has its own keys (play/card.js)
    if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); if (!s.flipped) A.acts.flip(); else F.answer(2); }
    else if (s.flipped && /^[1-4]$/.test(e.key)) { e.preventDefault(); F.answer(+e.key - 1); }
    else if (e.key === 'z' || e.key === 'Z') { e.preventDefault(); F.undo(); }
  });
})();
