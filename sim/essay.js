/* Sends a written Economics answer to Claude for marking: the question, the scheme and pictures of the writing. */
(function () {
  const text = (h) => { const d = document.createElement('div'); d.innerHTML = h; d.querySelectorAll('p,li,tr,h1,h2,h3,h4,div,br').forEach((z) => z.append('\n')); return d.textContent.replace(/[ \t]+/g, ' ').replace(/\s*\n\s*/g, '\n').trim(); };
  // the ink as pictures: a long answer is cut into pages, top to bottom
  const pictures = async (ink, most) => {
    const low = Math.max(...ink.map((s) => Math.max(...s.map((p) => p[1])))) + 40, n = Math.min(most, Math.ceil(low / 1300)), tall = Math.ceil(low / n), out = [];
    for (let i = 0; i < n; i++) { const c = document.createElement('canvas'), top = i * tall - (i ? 40 : 0), x = c.getContext('2d'); c.width = 1000; c.height = tall + 80; x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.translate(0, -top); x.strokeStyle = '#14307c'; x.lineCap = x.lineJoin = 'round'; ink.forEach((s) => { x.lineWidth = 2.6; x.beginPath(); s.forEach((p, k) => (k ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1]))); if (s.length === 1) x.lineTo(s[0][0] + 0.1, s[0][1]); x.stroke(); }); out.push(await new Promise((r) => c.toBlob(r, 'image/png'))); }
    return out;
  };
  const prompt = (q) => `You are a strict, fair AQA A-level Economics examiner. Mark my handwritten answer in the pictures. Use the levels of response the way AQA does: find the level that fits best, then place the mark inside it. Credit only what is written or drawn.

QUESTION
${text(q.h)}

MARK SCHEME
${q.s.map((r) => (r.m ? `[up to ${r.m}] ` : '') + text(r.h)).join('\n')}

Give the mark for each question number first, then what earned it, then the one change that would gain the most marks.`;
  /* Shares the pictures and the prompt, so Claude can be picked from the share sheet. Where a page can't share files, the pictures are saved and the prompt is copied */
  const share = async (q, ink, b) => {
    const was = b.textContent, say = (t) => { b.textContent = t; setTimeout(() => { b.textContent = was; }, 5000); }, words = prompt(q), copied = navigator.clipboard ? navigator.clipboard.writeText(words).then(() => true, () => false) : Promise.resolve(false);
    const files = ink.length ? (await pictures(ink, 6)).map((p, i) => new File([p], `answer-${i + 1}.png`, { type: 'image/png' })) : [];
    try { if (navigator.canShare && navigator.canShare({ files, text: words })) { await navigator.share({ files, text: words }); return; } } catch (e) { if (e.name === 'AbortError') return; }
    files.forEach((f) => { const a = document.createElement('a'); a.href = URL.createObjectURL(f); a.download = f.name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 10000); });
    say(await copied ? (files.length ? 'Pictures saved, question copied' : 'Question copied') : 'It could not be copied');
  };
  window.ESSAY = { share };
})();
