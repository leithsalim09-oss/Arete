// Checks every card, level and case.
//   node tools/play/check.js                    every file in this folder
//   node tools/play/check.js cards-econ.js      one file, or several
//   node tools/play/check.js ec-xed cs-fetch    only these cards
// It can be run by several people at once: it writes nothing here.
// The checks are in play/test-card.js. It lints the wording, marks each model answer (must be full marks) and marks a wrong answer (must not be).
const {open} = require('./page.js');
(async () => {
  const args = process.argv.slice(2), files = args.filter(a => /\.js$/.test(a)), ids = args.filter(a => !/\.js$/.test(a));
  const errs = [], {b, p} = await open(files, errs);
  await p.addScriptTag({path: require('path').join(__dirname, '../../play/test-card.js')});
  const out = await p.evaluate(only => CHECKCARDS(CARDS.filter(c => !only.length || only.includes(c.id))), ids);
  console.log(`${out.cards} cards, ${out.n.levels} levels, ${out.n.cases} cases, ${out.n.parts} parts`);
  [...out.bad, ...errs].forEach(x => console.log('  ' + x)); console.log(out.bad.length + errs.length ? `${out.bad.length + errs.length} to fix` : 'All good');
  await b.close(); process.exit(out.bad.length + errs.length ? 1 : 0);
})();
