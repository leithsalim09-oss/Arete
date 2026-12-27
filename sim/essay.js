/* The AI that marks Economics essays. It gets the question, the mark scheme and a picture of the writing, and gives back a mark for each part and two short comments.
   It works where the page can ask Claude (its artifact link). In the app there is no Claude to ask (here is false), so essays show their mark scheme and you mark them yourself. */
(function () {
  const text = (h) => { const d = document.createElement('div'); d.innerHTML = h; d.querySelectorAll('p,li,tr,h1,h2,h3,h4,div,br').forEach((z) => z.append('\n')); return d.textContent.replace(/[ \t]+/g, ' ').replace(/\s*\n\s*/g, '\n').trim(); };
  let ask = null; const claude = () => (ask = ask || (window.claude ? window.claude.use('sample') : Promise.resolve(null)));
  // the ink as pictures: a long answer is cut into pages, top to bottom
  const pictures = async (ink, most) => {
    const low = Math.max(...ink.map((s) => Math.max(...s.map((p) => p[1])))) + 40, n = Math.min(most, Math.ceil(low / 1300)), tall = Math.ceil(low / n), out = [];
    for (let i = 0; i < n; i++) { const c = document.createElement('canvas'), top = i * tall - (i ? 40 : 0), x = c.getContext('2d'); c.width = 1000; c.height = tall + 80; x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.translate(0, -top); x.strokeStyle = '#14307c'; x.lineCap = x.lineJoin = 'round'; ink.forEach((s) => { x.lineWidth = 2.6; x.beginPath(); s.forEach((p, k) => (k ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1]))); if (s.length === 1) x.lineTo(s[0][0] + 0.1, s[0][1]); x.stroke(); }); out.push(await new Promise((r) => c.toBlob(r, 'image/png'))); }
    return out;
  };
  /* q: the question with its scheme rows; ink: strokes; photos: pictures of an answer written on paper. Gives { marks, good, next } */
  const mark = async (q, { ink = [], photos = [] }) => {
    const sample = await claude(), can = sample && await sample.limits().catch(() => null); if (!can || !can.images) throw { code: 'not_here' };
    const images = photos.length ? [...photos].slice(0, can.images.maxCount) : await pictures(ink, can.images.maxCount), parts = q.s.filter((r) => r.m);
    const a = await sample.json(`You are a strict, fair AQA A-level Economics examiner. Mark the handwritten answer in the ${images.length === 1 ? 'picture' : images.length + ' pictures, in order'}. Use the levels of response the way AQA does: find the level that fits best, then place the mark inside it. Credit only what is written or drawn. If there is no real answer in a part, give it 0. Do not reward length.

QUESTION
${text(q.h)}

MARK SCHEME
${q.s.map((r) => (r.m ? `[AWARD HERE: 0 to ${r.m}] ` : '') + text(r.h)).join('\n')}

Reply with only a JSON object: {"marks": [${parts.map((r) => `whole number from 0 to ${r.m}`).join(', ')}], "good": "what earned the marks, naming something the student wrote, at most 30 words", "next": "the one change that would gain the most marks, at most 30 words"}. Speak to the student as "you", in plain words.`, { images });
    if (!a || !Array.isArray(a.marks) || a.marks.length !== parts.length || a.marks.some((m) => !Number.isFinite(+m))) throw { code: 'invalid_json' };
    return { marks: a.marks.map((m, i) => Math.max(0, Math.min(parts[i].m, Math.round(+m)))), good: String(a.good || ''), next: String(a.next || '') };
  };
  window.ESSAY = { here: !!window.claude, mark, why: (e) => ({ not_here: 'The AI can only mark inside Claude, so it isn’t available on this page.', not_granted: 'You haven’t let this page use Claude, so the AI can’t mark it.', rate_limited: 'Claude is busy or you have hit your limit. Try again in a while.', session_expired: 'You need to sign in to Claude again.', image_rejected: 'Those pictures couldn’t be read. Try different ones.' }[e && e.code] || 'The AI couldn’t finish marking this one.') };
})();
