// Checks every card, level and case.
//   node tools/play/check.js                    every file in this folder
//   node tools/play/check.js cards-econ.js      one file, or several
//   node tools/play/check.js ec-xed cs-fetch    only these cards
// It can be run by several people at once: it writes nothing here.
// Learn screens (play/learn-*.js) are checked too when their cards are.
// The checks are in play/test-card.js. It lints the wording, marks each model answer (must be full marks) and marks a wrong answer (must not be).
const {open} = require('./page.js');
(async () => {
  const args = process.argv.slice(2), files = args.filter(a => /\.js$/.test(a)), ids = args.filter(a => !/\.js$/.test(a));
  const errs = [], {b, p} = await open(files, errs);
  await p.addScriptTag({path: require('path').join(__dirname, '../../play/test-card.js')});
  const out = await p.evaluate(only => CHECKCARDS(CARDS.filter(c => !only.length || only.includes(c.id))), ids);
  // Learn: short, and its easy question must not answer the card
  const L = require('fs').readdirSync(require('path').join(__dirname, '../../play')).filter(f => /^learn-.*\.js$/.test(f)); await p.evaluate(async l => { for (const f of l) await PLAY.load(f); }, L);
  const learn = await p.evaluate(only => {
    const bad = [], plain = h => { const d = document.createElement('div'); d.innerHTML = h; return d.textContent.replace(/\s+/g, ' ').trim(); }, low = s => plain(s).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); let n = 0;
    for (const id in LEARN) {
      const c = CARDS.find(x => x.id === id); if (!c || (only.length && !only.includes(id))) continue; n++;
      const s = LEARN[id], say = m => bad.push('Learn ' + id + ': ' + m), ask = s.ask, words = s.lines.map(plain).join(' ').split(' ').length;
      if (c.subj !== 'cs') say('only Comp Sci has Learn screens'); if (s.lines.length < 2 || s.lines.length > 3) say('needs 2 or 3 lines'); if (words > 72) say(words + ' words'); if (!s.eg === !s.pic) say('needs one example or one picture');
      if (ask.options.length < 3 || ask.options.length > 4 || new Set(ask.options.map(plain)).size !== ask.options.length) say('needs 3 or 4 different options'); if (!ask.why) say('no why');
      if (ask.options[0].length > 30 && ask.options[0].length > 1.6 * Math.max(...ask.options.slice(1).map(o => o.length))) say('the right option is much longer than the others');
      const right = low(ask.options[0]), all = [ask.q, ask.options[0], ask.why].map(plain).join('. ');
      for (const lv of ['J', 'Q', 'K']) if (c[lv]) (PK.casesOf(c[lv]) || [0]).forEach((_, i) => PK.level(c, lv, i).parts.forEach(q => {
        if (low(ask.q) === low(q.prompt || '')) say('asks the same as ' + lv);
        if (q.kind === 'pick' && q.options && right.split(' ').length > 2 && low(q.options[q.answer]) === right) say('its answer is the answer to ' + lv);
        if (q.kind === 'type') q.points.forEach(x => { if (PK.markPoint(all, x).hit) say(`its question earns “${x.text}” on ${lv}`); });
      }));
    }
    return {n, bad: [...new Set(bad)]};
  }, ids);
  out.bad.push(...learn.bad); if (learn.n) console.log(learn.n + ' Learn screens');
  console.log(`${out.cards} cards, ${out.n.levels} levels, ${out.n.cases} cases, ${out.n.parts} parts`);
  [...out.bad, ...errs].forEach(x => console.log('  ' + x)); console.log(out.bad.length + errs.length ? `${out.bad.length + errs.length} to fix` : 'All good');
  await b.close(); process.exit(out.bad.length + errs.length ? 1 : 0);
})();
