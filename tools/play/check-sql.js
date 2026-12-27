// Marks every SQL card with many right answers and many wrong ones.
//   node tools/play/check-sql.js                every card with an sql part
//   node tools/play/check-sql.js cs-sql-sub     only these cards
// Right: capitals, spacing, line breaks, ; at the end, conditions the other way round, >= and <= for BETWEEN, a join for a sub query, and so on.
// Wrong: > for >=, OR for AND, no WHERE, the sort the wrong way, a field or a record missing, no quotes, and so on.
const {open} = require('./page.js');

/* All of this runs in the page. A command is cut into words, so a change never lands inside quotes */
function variants(sql) {
  const lex = s => s.match(/'[^']*'|"[^"]*"|<>|<=|>=|[\w.]+|[^\s\w]/g), W = lex(sql), up = i => (W[i] || '').toUpperCase(), join = a => a.join(' '), right = [], wrong = [];
  const at = (i, n, ...put) => join([...W.slice(0, i), ...put, ...W.slice(i + n)]);
  const text = w => /^'/.test(w), iso = w => w.replace(/^'(\d\d)\/(\d\d)\/(\d{4})'$/, "'$3-$2-$1'");
  right.push(['capitals', join(W.map(w => text(w) ? w : w.toLowerCase()))], ['text in capitals', join(W.map(w => text(w) ? w.toUpperCase() : w.toUpperCase()))], ['a word on each line', W.join('\n')], ['; at the end', sql + ' ;'], ['no spaces', sql.replace(/\s*([(),=<>]+)\s*/g, '$1').replace(/\s+/g, ' ')], ['double quotes', join(W.map(w => text(w) ? `"${w.slice(1, -1)}"` : w))]);
  if (W.some(w => iso(w) !== w)) right.push(['dates as 2027-01-31', join(W.map(iso))]);
  if (W.some(text)) wrong.push(['no quotes', join(W.map(w => text(w) ? w.slice(1, -1) : w))]);
  if (up(0) === 'CREATE') {
    const name = W[2], body = sql.slice(sql.indexOf('(') + 1, sql.lastIndexOf(')')).split(/,(?![^(]*\))/).map(x => x.trim()), key = body.filter(x => /PRIMARY KEY$/.test(x)), rows = body.filter(x => !/^PRIMARY/.test(x)), make = r => `CREATE TABLE ${name} (\n${r.join(',\n')}\n);`;
    right.push(['fields in another order', make([...rows].reverse().concat(body.filter(x => /^PRIMARY/.test(x))))], ['DECIMAL and INTEGER', make(body).replace(/NUMERIC/g, 'DECIMAL').replace(/\bINT\b/g, 'INTEGER')], ['CHAR for VARCHAR', make(body).replace(/VARCHAR/g, 'CHAR')]);
    if (key.length) right.push(['the key on its own line', make([...body.map(x => x.replace(/ PRIMARY KEY$/, '')), `PRIMARY KEY (${key[0].split(' ')[0]})`])], ['PRIMARY KEY NOT NULL', make(body.map(x => x.replace('NOT NULL PRIMARY KEY', 'PRIMARY KEY NOT NULL')))]);
    wrong.push(['no primary key', make(body.filter(x => !/^PRIMARY/.test(x)).map(x => x.replace(/ PRIMARY KEY$/, '')))], ['a field missing', make(body.filter(x => x !== rows[rows.length - 1]))], ['no NOT NULL', make(body.map(x => x.replace(/ NOT NULL/, '')))], ['the wrong table name', make(body).replace(name, 'THING')], ['every field is INT', make(body.map(x => /^PRIMARY/.test(x) ? x : x.replace(/ [A-Z]+(\(.*?\))?/, ' INT')))], ['money as INT', make(body.map(x => x.replace(/NUMERIC\(.*?\)/, 'INT')))]);
    if (rows.length !== body.length) wrong.push(['half of the key', make(body.map(x => /^PRIMARY/.test(x) ? x.replace(/,[^)]*/, '') : x))]);
    return {right, wrong: wrong.filter(x => x[1].replace(/\s/g, '') !== make(body).replace(/\s/g, ''))};
  }
  W.forEach((w, i) => {
    const u = up(i), set = up(0) === 'UPDATE' && W.slice(0, i).every((_, k) => up(k) !== 'WHERE');
    if (!set && ['>', '>=', '<', '<='].includes(w)) { wrong.push([`${w} with the = the wrong way`, at(i, 1, w.length === 2 ? w[0] : w + '=')], [`${w} turned round`, at(i, 1, (w[0] === '<' ? '>' : '<') + w.slice(1))]); right.push([`${W[i + 1]} on the left`, at(i - 1, 3, W[i + 1], (w[0] === '<' ? '>' : '<') + w.slice(1), W[i - 1])]); }
    if (!set && w === '=' && !/\./.test(W[i + 1])) wrong.push(['<> for =', at(i, 1, '<>')]);
    if (!set && w === '=' ) right.push(['= turned round', at(i - 1, 3, W[i + 1], '=', W[i - 1])]);
    if (w === '<>') wrong.push(['= for <>', at(i, 1, '=')]);
    if (u === 'AND' && up(i - 2) !== 'BETWEEN') wrong.push(['OR for AND', at(i, 1, 'OR')]);
    if (u === 'OR') wrong.push(['AND for OR', at(i, 1, 'AND')]);
    if (u === 'BETWEEN') { right.push(['>= and <= for BETWEEN', at(i, 4, '>=', W[i + 1], 'AND', W[i - 1], '<=', W[i + 3])]); wrong.push(['> and < for BETWEEN', at(i, 4, '>', W[i + 1], 'AND', W[i - 1], '<', W[i + 3])], ['BETWEEN the wrong way round', at(i, 4, 'BETWEEN', W[i + 3], 'AND', W[i + 1])]); }
    if (u === 'DESC') wrong.push(['no DESC', at(i, 1)]);
    if (u === 'ASC') { right.push(['no ASC', at(i, 1)]); wrong.push(['DESC for ASC', at(i, 1, 'DESC')]); }
    if (u === 'IN' && W[i + 1] === '(' && up(i + 2) !== 'SELECT') wrong.push(['a value missing from IN', at(i + 2, 2)]);
    if (u === 'NOT') wrong.push(['NOT left out', at(i, 1)]);
    if (/^(SUM|AVG|MAX|MIN|COUNT)$/.test(u)) wrong.push(['the wrong function', at(i, 1, u === 'SUM' ? 'AVG' : u === 'COUNT' ? 'SUM' : 'SUM')]);
  });
  const where = W.findIndex((_, i) => up(i) === 'WHERE'), end = W.findIndex((_, i) => i > where && /^(ORDER|GROUP)$/.test(up(i))), stop = end < 0 ? W.length : end;
  if (where >= 0) wrong.push(['no WHERE', at(where, stop - where)], ['the word WHERE left out', at(where, 1)]);
  const order = W.findIndex((_, i) => up(i) === 'ORDER'), group = W.findIndex((_, i) => up(i) === 'GROUP');
  if (order >= 0) { wrong.push(['no ORDER BY', at(order, W.length - order)]); if (where >= 0) wrong.push(['ORDER BY before WHERE', join([...W.slice(0, where), ...W.slice(order), ...W.slice(where, order)])]); }
  if (group >= 0) wrong.push(['no GROUP BY', at(group, (order > group ? order : W.length) - group)]);
  // the conditions next to each AND, the other way round, at one level of brackets
  const swap = (from, to) => { const parts = []; let depth = 0, cur = []; for (let i = from; i < to; i++) { if (W[i] === '(') depth++; if (W[i] === ')') depth--; if (depth < 0) break; if (!depth && up(i) === 'AND' && up(i - 2) !== 'BETWEEN') { parts.push(cur); cur = []; } else if (!depth && up(i) === 'OR') return; else cur.push(W[i]); } if (cur.length) parts.push(cur); const n = parts.flat().length + parts.length - 1; if (parts.length > 1) { right.push(['conditions the other way round', at(from, n, ...[...parts].reverse().flatMap((p, k) => k ? ['AND', ...p] : p))], ['brackets round the conditions', at(from, n, ...parts.flatMap((p, k) => [...(k ? ['AND'] : []), '(', ...p, ')']))]); parts.forEach((p, k) => wrong.push([`without ${join(p)}`, at(from, n, ...parts.filter((_, z) => z !== k).flatMap((q, z) => z ? ['AND', ...q] : q))])); } };
  W.forEach((_, i) => { if (up(i) === 'WHERE') swap(i + 1, i === where ? stop : W.length); });
  if (up(0) === 'SELECT') {
    const from = W.findIndex((_, i) => up(i) === 'FROM'), cols = join(W.slice(1, from)).split(/ , /), tab = W[from + 1];
    if (cols.length > 1) { wrong.push(['a field missing', at(1, from - 1, cols.slice(1).join(' , '))], ['no comma', at(1, from - 1, cols.join(' '))]); right.push(['the fields in another order', at(1, from - 1, [...cols].reverse().join(' , '))]); }
    if (cols[0] !== '*') wrong.push(['every field', at(1, from - 1, '*')].concat()); else wrong.pop();
    // a sub query as a join, four ways
    const m = join(W).match(/^SELECT (.+?) FROM (\w+) WHERE (?:(.+?) AND )?(\w+) IN \( SELECT (\w+) FROM (\w+) WHERE (.+?) \)( ORDER BY .+)?$/);
    if (m && !/SELECT/.test(m[7])) {
      const [, f, A, own, k, k2, B, w, ord] = m, q = x => x.replace(/^(\w+)(?= |$)/, `${A}.$1`), F = f.split(' , ').map(x => `${A}.${x}`).join(', '), o = ord ? ord.replace(/BY /, `BY ${A}.`) : '', on = `${A}.${k} = ${B}.${k2}`, on2 = `${B}.${k2} = ${A}.${k}`, all = [own && own, w].filter(Boolean).join(' AND ');
      right.push(['two tables, commas', `SELECT ${F} FROM ${A}, ${B} WHERE ${on} AND ${all}${o}`], ['two tables, the link last', `SELECT ${F} FROM ${B}, ${A} WHERE ${all} AND ${on2}${o}`], ['INNER JOIN', `SELECT ${F} FROM ${A} INNER JOIN ${B} ON ${on} WHERE ${all}${o}`], ['JOIN, the tables the other way round', `SELECT ${F} FROM ${B} JOIN ${A} ON ${on2} WHERE ${all}${o}`], ['short names', `SELECT ${F.replace(new RegExp(A + '\\.', 'g'), 'a.')} FROM ${A} a, ${B} b WHERE a.${k} = b.${k2} AND ${all}${o.replace(A + '.', 'a.')}`]);
      wrong.push(['two tables with no link', `SELECT ${F} FROM ${A}, ${B} WHERE ${all}${o}`], ['the sub query with no brackets', join(W).replace('IN (', 'IN').replace(/ \)/, '')], ['no sub query', `SELECT ${f} FROM ${A} WHERE ${all}${ord || ''}`]);
    }
    const j = join(W).match(/^SELECT (.+?) FROM (\w+) , (\w+) WHERE (\S+) = (\S+)(?: AND (.+?))?( ORDER BY .+)?$/);
    if (j) { const [, f, A, B, l, r, w, ord] = j, rest = (w ? ' WHERE ' + w : '') + (ord || ''); right.push(['INNER JOIN', `SELECT ${f} FROM ${A} INNER JOIN ${B} ON ${l} = ${r}${rest}`], ['JOIN, the tables the other way round', `SELECT ${f} FROM ${B} JOIN ${A} ON ${r} = ${l}${rest}`]); wrong.push(['two tables with no link', `SELECT ${f} FROM ${A}, ${B}${rest}`]); }
  }
  if (up(0) === 'INSERT') {
    const m = sql.replace(/\s+/g, ' ').match(/^INSERT INTO (\w+)(?: \((.+?)\))? VALUES \((.+)\)$/), v = m[3].match(/'[^']*'|[^,\s]+/g), f = m[2] && m[2].split(', '), make = (f, v) => `INSERT INTO ${m[1]}${f ? ` (${f.join(', ')})` : ''} VALUES (${v.join(', ')})`;
    if (f) { right.push(['fields and values both turned round', make([...f].reverse(), [...v].reverse())]); wrong.push(['a field name missing', make(f.slice(1), v)]); }
    wrong.push(['the first two values swapped', make(f, [v[1], v[0], ...v.slice(2)])], ['a value missing', make(f, v.slice(0, -1))], ['no INTO', sql.replace(/INTO /, '')], ['VALUE for the brackets', sql.replace(/VALUES \(/, 'VALUES ')]);
  }
  if (up(0) === 'UPDATE') { wrong.push(['SET left out', join(W.filter((_, i) => up(i) !== 'SET'))]); const m = sql.match(/SET (.+)\n/); if (m && m[1].includes(', ')) { right.push(['the changes in another order', sql.replace(m[1], m[1].split(', ').reverse().join(', '))]); wrong.push(['only one change', sql.replace(m[1], m[1].split(', ')[0])], ['AND between the changes', sql.replace(m[1], m[1].replace(', ', ' AND '))]); } }
  return {right, wrong};
}
function runAll(only) {
  const bad = []; let parts = 0, right = 0, wrong = 0;
  CARDS.filter(c => !only.length || only.includes(c.id)).forEach(c => ['J', 'Q', 'K'].forEach(lv => { if (!c[lv]) return; (CARDTEST.casesOf(c[lv]) || [null]).forEach((_, ci) => CARDTEST.level(c, lv, ci).parts.forEach(p => {
    if (p.kind !== 'sql') return; parts++; const V = variants(p.model), w = `${c.id} ${lv} case ${ci + 1}`, mark = s => CARDTEST.KINDS.sql.mark(p, {val: s});
    V.right.forEach(([name, s]) => { right++; const m = mark(s); if (m.got !== m.total) bad.push(`${w}: right answer got ${m.got} of ${m.total} (${name})\n      ${s.replace(/\s+/g, ' ')}\n      ${(m.html.match(/would not run.<\/b>([^<]*)/) || ['', ''])[1]}`); });
    V.wrong.forEach(([name, s]) => { wrong++; const m = mark(s); if (m.got === m.total) bad.push(`${w}: wrong answer got full marks (${name})\n      ${s.replace(/\s+/g, ' ')}`); });
  })); }));
  return {bad, parts, right, wrong};
}
(async () => {
  const errs = [], {b, p} = await open(null, errs); await p.addScriptTag({content: `${variants}\n${runAll}`});
  const o = await p.evaluate(only => runAll(only), process.argv.slice(2)); await b.close();
  console.log(`${o.parts} SQL questions, ${o.right} right answers, ${o.wrong} wrong answers`); [...o.bad, ...errs].forEach(x => console.log('  ' + x));
  const n = o.bad.length + errs.length; console.log(n ? `${n} to fix` : 'All good'); process.exit(n ? 1 : 0);
})();
