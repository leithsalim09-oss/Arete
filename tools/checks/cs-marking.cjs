// Marking on the Comp Sci cards: a full answer in different words gets full marks, and loose words, wrong answers and a copied question get
// what they are worth. Each line is [card, level, case, part, the answer, the marks it should get].
// node tools/checks/cs-marking.cjs   (needs Playwright). WORDS=1 prints every answer with the points it earned
const { open } = require('../play/page.js'), LIST = require('./cs-marking.json');
(async () => {
  const errs = [], { b, p } = await open([], errs), out = await p.evaluate((list) => list.map(([id, lv, ci, pi, text, want]) => {
    const c = CARDS.find((x) => x.id === id); if (!c || !c[lv]) return { id, lv, bad: 'no such card or level' };
    const q = PK.level(c, lv, ci).parts[pi], r = PK.KINDS[q.kind].mark(q, { [q.kind === 'compare' ? 'v' : 'val']: text });
    return { id, lv, text, want, got: r.got, total: r.total, pts: r.pts.map((x) => x.text) };
  }), LIST);
  await b.close(); const bad = out.filter((r) => r.bad || r.got !== r.want);
  (process.env.WORDS ? out : bad).forEach((r) => console.log(`${r.id} ${r.lv}: ${r.bad || `got ${r.got} of ${r.total}, should be ${r.want}\n   ${r.text}\n   earned: ${r.pts.join('; ') || 'nothing'}`}`));
  console.log(bad.length || errs.length ? `${bad.length} of ${out.length} marked wrongly ${errs.join(' ')}` : `All good: ${out.length} answers`); process.exit(bad.length || errs.length ? 1 : 0);
})();
