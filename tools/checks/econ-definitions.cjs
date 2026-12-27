// Marks real-sounding answers to the plain Economics definition cards (ec-word-…): the right ones must get full marks and the
// wrong ones must not. The answers are in econ-definitions.txt.   node tools/checks/econ-definitions.cjs
const fs = require('fs'), path = require('path'), vm = require('vm'), at = (f) => path.join(__dirname, '../..', f), read = (f) => fs.readFileSync(at(f), 'utf8');
const box = { CARDS: [] }; ['play/cards-econ-definitions.js', 'play/cards-econ-definitions-rest.js'].forEach((f) => vm.runInNewContext(read(f), box));
const src = read('play/kinds.js'), from = src.indexOf('function lev('), to = src.indexOf('const cleanGap');
const markPoint = new Function(src.slice(from, to) + ';return markPoint')(), cards = new Map(box.CARDS.map((c) => [c.id.replace('ec-word-', ''), c]));
let card, name, n = 0; const seen = new Set(), bad = [];
for (const line of fs.readFileSync(path.join(__dirname, 'econ-definitions.txt'), 'utf8').split('\n')) {
  if (!line || line[0] === '#') continue;
  if (!/^[+-] /.test(line)) { name = line; card = cards.get(name); seen.add(name); if (!card) bad.push('no card ' + name); continue; }
  if (!card) continue;
  const full = card.Q[0].points.every((p) => markPoint(line.slice(2), p).hit); n++;
  if (full !== (line[0] === '+')) bad.push(name + (full ? ': full marks for a wrong answer: ' : ': a right answer is marked down: ') + line.slice(2));
}
cards.forEach((_, k) => { if (!seen.has(k)) bad.push('no answers for ' + k); });
console.log(`${cards.size} cards, ${n} answers`); bad.forEach((b) => console.log('  ' + b)); console.log(bad.length ? bad.length + ' to fix' : 'All good'); process.exit(bad.length ? 1 : 0);
