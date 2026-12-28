/* A written Economics answer is marked by Claude: this copies what it needs to be told, the question and the mark scheme. The writing is copied with Copy page. */
(function () {
  const text = (h) => { const d = document.createElement('div'); d.innerHTML = h; d.querySelectorAll('p,li,tr,h1,h2,h3,h4,div,br').forEach((z) => z.append('\n')); return d.textContent.replace(/[ \t]+/g, ' ').replace(/\s*\n\s*/g, '\n').trim(); };
  const prompt = (q) => `You are a strict, fair AQA A-level Economics examiner. Mark my handwritten answer in the picture I paste with this. If the picture has several columns, read down each one, from left to right. Use the levels of response the way AQA does: find the level that fits best, then place the mark inside it. Credit only what is written or drawn.

QUESTION
${text(q.h)}

MARK SCHEME
${q.s.map((r) => (r.m ? `[up to ${r.m}] ` : '') + text(r.h)).join('\n')}

Give the mark for each question number first, then what earned it, then the one change that would gain the most marks.`;
  const copy = async (q, b) => { window.COPY.say(b, await window.COPY.words(prompt(q)) ? 'Copied' : 'It could not be copied'); };
  window.ESSAY = { copy };
})();
