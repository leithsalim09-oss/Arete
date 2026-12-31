// Makes play-index.js: the short list the app keeps in memory of every card in play/cards-*.js (the cards themselves
// load only when you play them), plus the fronts of the old deck cards they replace. Run it after changing a card file:
//   node tools/play/build.js
// A subject goes live when it is in LIVE. Then bump sw.js (FILES and VERSION).
const fs = require('fs'), path = require('path'), vm = require('vm');
const LIVE = ['cs', 'econ', 'maths'];
const root = path.join(__dirname, '../..'), at = (f) => path.join(root, f), read = (f) => fs.readFileSync(at(f), 'utf8');
const key = (s) => String(s || '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim().toLowerCase(); // as F.noteKey
const stop = (m) => { console.error(m); process.exit(1); };

/* the app's topics */
const app = vm.createContext({}); app.window = app; app.A = {}; vm.runInContext(read('data.js'), app);
const subs = {}; app.A.defaultSubjects().forEach((s) => { subs[s.id] = s; });
// Maths cards name their spec point; these are the ones that need saying
const MATHS = { 'Harmonic form and trig models': '1.5.5', 'Double angle formulae': '1.5.5', 'The modulus function': '1.2.6', 'Integration by substitution': '1.8.4', 'The trapezium rule': '1.9.3', 'Solving trig equations': '1.5.6', 'Composite and inverse functions': '1.2.7', 'Locating roots': '1.9.0', 'Integrating trig functions': '1.8.1',
  'Sampling': '2.1.0', 'The large data set': '2.1.0', 'Histograms': '2.2.0', 'Regression and correlation': '2.2.1', 'Mean and standard deviation': '2.2.2', 'Probability': '2.3.1', 'Binomial distribution': '2.4.0', 'Normal distribution': '2.4.1', 'Hypothesis testing': '2.5.1',
  'Quantities and units': '3.6.0', 'Kinematics': '3.7.2', 'Projectiles': '3.7.4', 'Forces and Newton’s laws': '3.8.1', 'Connected particles': '3.8.3', 'Friction': '3.8.5', 'Moments': '3.9.0' };
const topicOf = (c) => {
  const T = subs[c.subj].topics;
  if (c.subj !== 'maths') return T.findIndex((t) => t.name === c.topic);
  const code = /^\d+\.\d+\.\d+$/.test(c.spec || '') ? c.spec : MATHS[c.topic];
  return T.findIndex((t) => t.name.split(' ')[0] === code);
};

/* the cards */
const files = fs.readdirSync(at('play')).filter((f) => /^cards-.*\.js$/.test(f)).sort(), box = vm.createContext({ console }); box.window = box;
vm.runInContext(read('play/tables.js'), box); box.CARDS = [];
files.forEach((f, i) => { const n = box.CARDS.length; vm.runInContext(read('play/' + f), box, { filename: f }); box.CARDS.slice(n).forEach((c) => { c.file = i; }); });
const AFTER = ['cards-econ-rest.js', 'cards-econ-definitions-rest.js']; // files where a card with no tier waits until after the mock
const cards = box.CARDS.filter((c) => LIVE.includes(c.subj)), ids = new Set(), names = new Set(), bad = [];
cards.forEach((c, i) => {
  c.i = i; c.t = topicOf(c); c.tier = c.tier || (AFTER.includes(files[c.file]) ? 3 : 1);
  if (c.t < 0) bad.push(c.id + ': no topic for ' + c.topic + ' ' + (c.spec || ''));
  if (ids.has(c.id)) bad.push(c.id + ': id used twice'); ids.add(c.id);
  const n = c.subj + c.t + key(c.name); if (names.has(n)) bad.push(c.id + ': another card in this topic has the same name'); names.add(n);
});
if (bad.length) stop(bad.join('\n'));
const ORDER = ['cs', 'econ', 'maths'], live = ORDER.filter((s) => LIVE.includes(s));
// spec order inside a subject, the mock's cards first, the core of a topic before the rest of it
cards.sort((a, b) => ORDER.indexOf(a.subj) - ORDER.indexOf(b.subj) || (a.tier > 2) - (b.tier > 2) || a.tier - b.tier || a.t - b.t || a.i - b.i);

/* the old decks: cards/<subject>/ */
const csv = (t) => { const rows = []; let r = [], f = '', q = false; t = t.replace(/^(#.*\r?\n)+/, ''); for (let i = 0; i < t.length; i++) { const c = t[i]; if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; } else if (c === '"' && f === '') q = true; else if (c === ',') { r.push(f); f = ''; } else if (c === '\n') { r.push(f); rows.push(r); r = []; f = ''; } else if (c !== '\r') f += c; } if (f || r.length) { r.push(f); rows.push(r); } return rows.slice(1).map((x) => x[0]); };
// waiting.json: old cards whose new version is not written yet. They stay in the decks as they are until it is.
const waiting = new Set(JSON.parse(read('tools/play/waiting.json')));
const old = {}; let dropped = 0;
live.forEach((s) => {
  const fronts = new Set(); fs.readdirSync(at('cards/' + s)).forEach((f) => { const t = read('cards/' + s + '/' + f); if (/\.csv$/.test(f)) csv(t).forEach((x) => x && fronts.add(key(x))); else if (s === 'econ') JSON.parse(t).forEach((x) => fronts.add(key(x.front))); });
  const used = new Set();
  cards.filter((c) => c.subj === s).forEach((c) => (c.replaces || []).forEach((x) => { const k = key(x); if (!fronts.has(k)) stop(c.id + ' replaces a card that is not in cards/' + s + ': ' + x); used.add(k); }));
  old[s] = [...fronts].filter((k) => !used.has(k) && !waiting.has(k)); dropped += old[s].length;
});
// Learn screens: play/learn-<topic id>.js, one for a topic. Every id in one has to be a card of that topic
box.LEARN = {}; const learn = fs.readdirSync(at('play')).filter((f) => /^learn-.*\.js$/.test(f)).sort().map((f) => {
  const t = f.slice(6, -3), n = new Set(Object.keys(box.LEARN)); vm.runInContext(read('play/' + f), box, { filename: f });
  Object.keys(box.LEARN).forEach((id) => { if (!n.has(id) && !cards.some((c) => c.id === id && subs[c.subj].topics[c.t].id === t)) stop(f + ': ' + id + ' is not a card in this topic'); });
  return t;
});
const esc = (o) => JSON.stringify(o);
const out = `/* Made by tools/play/build.js from play/cards-*.js. Do not edit by hand. Each card: id, subject, topic id, tier (1 and 2
   are for the February mock, 3 and 4 wait until after it), file, name, and the fronts of the old cards it replaces. */
(function () {
  const A = window.A;
  A.PLAY = { files: ${esc(files)}, live: ${esc(live)}, learn: ${esc(learn)},
    cards: [
${cards.map((c) => '      ' + esc([c.id, c.subj, subs[c.subj].topics[c.t].id, c.tier, c.file, c.name].concat((c.replaces || []).length ? [c.replaces.map(key)] : []))).join(',\n')}
    ],
    // old deck cards with no new version: set aside, and Leith can bring any of them back
    old: ${esc(old)}
  };
})();
`;
fs.writeFileSync(at('play-index.js'), out);
console.log(`${cards.length} cards in ${files.length} files, live: ${live.join(', ')}. ${dropped} old cards have no new version. ${Math.round(out.length / 1024)} KB`);
