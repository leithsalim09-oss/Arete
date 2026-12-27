// Small engines so Areté can run what you write: SQL (the commands on the Eduqas list) and assembly here, pseudocode and Boolean algebra in engines2.js.
(() => {
'use strict';
const MON = ['january','february','march','april','may','june','july','august','september','october','november','december'];
function toDate(v) {
  const s = String(v).trim(); let m;
  if ((m = s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})$/))) return `${m[1]}-${m[2].padStart(2,0)}-${m[3].padStart(2,0)}`;
  if ((m = s.match(/^(\d{1,2})[\/.-](\d{1,2})[\/.-](\d{4})$/))) return `${m[3]}-${m[2].padStart(2,0)}-${m[1].padStart(2,0)}`;
  if ((m = s.match(/^(\d{1,2}) (\w+) (\d{4})$/)) && MON.some(x => x.startsWith(m[2].toLowerCase()))) return `${m[3]}-${String(MON.findIndex(x => x.startsWith(m[2].toLowerCase())) + 1).padStart(2,0)}-${m[1].padStart(2,0)}`;
  return null;
}
const TEXT = /^(CHAR|VARCHAR|VARCHAR2|NVARCHAR|NCHAR|CHARACTER|TEXT|STRING)$/i, INTS = /^(INT|INTEGER|SMALLINT|BIGINT|TINYINT|MEDIUMINT)$/i, NUMS = /^(NUMERIC|DECIMAL|REAL|FLOAT|DOUBLE|MONEY|CURRENCY|NUMBER)$/i, DATES = /^(DATE|DATETIME|TIMESTAMP|TIME)$/i, BOOLS = /^(BOOLEAN|BOOL|BIT|LOGICAL)$/i;
const isNum = t => /^(INT|NUMERIC|DECIMAL|REAL|FLOAT)/i.test(t), isDate = t => /^DATE/i.test(t), isBool = t => /^BOOL/i.test(t);
class SqlError extends Error {}
function lex(s) {
  const out = []; let i = 0; s = s.replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/≥/g, '>=').replace(/≤/g, '<=').replace(/≠/g, '<>').replace(/[−–]/g, '-');
  while (i < s.length) {
    const c = s[i]; let m;
    if (/\s/.test(c)) { i++; continue; }
    if (c === "'" || c === '"' || c === '#') { const j = s.indexOf(c, i + 1); if (j < 0) throw new SqlError(c === '#' ? '“#” doesn’t belong in SQL.' : 'A quote is opened but never closed.'); out.push({t:'str', v:s.slice(i + 1, j)}); i = j + 1; continue; }
    if ((m = s.slice(i).match(/^\[([A-Za-z_]\w*)\]/))) { out.push({t:'id', v:m[1]}); i += m[0].length; continue; }
    if ((m = s.slice(i).match(/^(\d+(\.\d+)?|\.\d+)/))) { out.push({t:'num', v:+m[0]}); i += m[0].length; continue; }
    if ((m = s.slice(i).match(/^[A-Za-z_]\w*(\s*\.\s*[A-Za-z_]\w*)?/))) { out.push({t:'id', v:m[0].replace(/\s/g, '')}); i += m[0].length; continue; }
    if ((m = s.slice(i).match(/^(<>|!=|>=|<=|[=<>(),;*+\/-])/))) { out.push({t:'sym', v:m[0] === '!=' ? '<>' : m[0]}); i += m[0].length; continue; }
    if (c === '.' && out.length && out[out.length - 1].t === 'sym') { i++; continue; }
    throw new SqlError(`“${c}” doesn’t belong in SQL.`);
  }
  return out;
}
const KW = ['select','from','where','order','by','and','or','in','not','between','inner','left','outer','join','on','using','asc','desc','group','having','as','distinct','like','is','null','set','values','insert','update','delete','into','create','table'];
const AGG = ['count','sum','avg','min','max'];
const low = v => typeof v === 'string' ? v.toLowerCase().replace(/\s+/g, ' ').trim() : typeof v === 'number' ? +v.toFixed(6) : v; // capitals in the data never cost a mark
const CMP = {'=':(a,b)=>a===b,'<>':(a,b)=>a!==b,'<':(a,b)=>a<b,'>':(a,b)=>a>b,'<=':(a,b)=>a<=b,'>=':(a,b)=>a>=b}, FLIP = {'<':'>','>':'<','<=':'>=','>=':'<='};
// Runs SELECT, INSERT, UPDATE, DELETE and CREATE TABLE. soft: an = sub query that finds several records acts as IN
function run(sql, db, soft) {
  const T = lex(sql); let p = 0;
  const pk = () => T[p] || {t:'end', v:''};
  const isK = k => pk().t === 'id' && pk().v.toLowerCase() === k;
  const isS = v => pk().t === 'sym' && pk().v === v;
  const eat = k => isK(k) && (p++, true);
  const near = () => pk().t !== 'end' ? ` before “${pk().v}”` : ' at the end';
  const need = k => { if (!eat(k)) throw new SqlError(`Expected ${k.toUpperCase()}${near()}.`); };
  const sym = v => isS(v) && (p++, true);
  const needS = v => { if (!sym(v)) throw new SqlError(`Missing “${v}”${near()}.`); };
  const name = what => { const k = pk(); if (k.t !== 'id' || KW.includes(k.v.toLowerCase())) throw new SqlError(k.t === 'str' ? `“${k.v}” is ${what}, so it has no quotes.` : `Expected ${what}${k.t !== 'end' ? `, but found “${k.v}”` : ' at the end'}.`); p++; return k.v; };
  const find = n => { const t = db.find(x => x.name.toLowerCase() === n.toLowerCase()); if (!t) throw new SqlError(`There is no table called ${n}.`); return t; };
  function table() { const t = find(name('a table name')); let as = null; if (eat('as')) as = name('a short name'); else if (pk().t === 'id' && !KW.includes(pk().v.toLowerCase())) as = name('a short name'); return {...t, as}; }
  function select() {
    need('select'); const dis = eat('distinct'), at = p; let cols = null;
    // the tables come after the fields, so skip on to FROM and come back
    let d = 0; while (p < T.length && !(d === 0 && isK('from'))) { if (isS('(')) d++; if (isS(')')) { if (!d) break; d--; } p++; }
    if (!isK('from')) { p = at; throw new SqlError('Expected FROM and a table name.'); }
    need('from'); const ts = [table()], steps = [], same = []; ts.same = same;
    for (;;) {
      if (sym(',')) { ts.push(table()); steps.push({}); continue; }
      const left = isK('left'); if (left) { p++; eat('outer'); } else eat('inner');
      if (!eat('join')) { if (left) need('join'); break; }
      ts.push(table());
      if (eat('using')) { needS('('); const f = name('a field name'); needS(')'); same.push(f.toLowerCase()); const n = ts.length, a = col(f, ts.slice(0, n - 1)), b = {...col(f, [ts[n - 1]]), i: n - 1}; steps.push({left, on: r => r[b.i] && low(r[a.i][a.j]) === low(r[b.i][b.j])}); }
      else { need('on'); steps.push({left, on: or(ts)}); }
    }
    const end = p; p = at;
    if (!sym('*')) { cols = []; do { const c = expr(ts, true), t0 = pk(); if (eat('as') || (t0.t === 'id' && !KW.includes(t0.v.toLowerCase()))) c.as = name('a name for the column').toLowerCase(); cols.push(c); } while (sym(',')); }
    if (!isK('from')) throw new SqlError(pk().t === 'id' || pk().t === 'str' ? `Expected a comma or FROM${near()}.` : `Expected FROM${near()}.`);
    p = end;
    const cs = cols || ts.flatMap((t, i) => t.fields.map((f, j) => colNode({i, j, n:f[0], ty:f[1]})));
    let where = null; if (eat('where')) { where = or(ts); if (where.agg) throw new SqlError('WHERE tests one record at a time, so it can’t hold a total or a count.'); }
    let grp = null; if (eat('group')) { need('by'); grp = []; do { grp.push(col(name('a field name'), ts)); } while (sym(',')); }
    let hav = null; if (eat('having')) hav = or(ts);
    let ord = null; if (eat('order')) { need('by'); ord = []; do { const k = pk(), al = k.t === 'id' && cs.find(c => c.as === k.v.toLowerCase()); if (al) p++; const c = al || expr(ts, true); ord.push([c, eat('desc') ? -1 : (eat('asc'), 1)]); } while (sym(',')); }
    if (isK('where') || isK('group')) throw new SqlError(`${pk().v.toUpperCase()} is in the wrong place. The order is SELECT, FROM, WHERE, GROUP BY, ORDER BY.`);
    const grouped = !!grp || cs.some(c => c.agg);
    if (grouped) cs.concat((ord || []).map(o => o[0])).forEach(c => { if (!c.agg && !(grp || []).some(g => g.i === c.i && g.j === c.j)) throw new SqlError(`${c.n} is output next to a total, so it needs GROUP BY ${c.n}.`); });
    let rows = ts[0].rows.map(x => [x]);
    steps.forEach((s, k) => { rows = rows.flatMap(r => { const m = ts[k + 1].rows.map(x => [...r, x]).filter(x => !s.on || s.on(x)); return m.length || !s.left ? m : [[...r, null]]; }); });
    if (where) rows = rows.filter(r => where(r));
    let units = rows.map(r => [r, null]);
    if (grouped) {
      const m = new Map(); if (!grp) m.set('', rows);
      else rows.forEach(r => { const k = grp.map(g => low(r[g.i] && r[g.i][g.j])).join('\u0001'); m.has(k) ? m.get(k).push(r) : m.set(k, [r]); });
      units = [...m.values()].map(g => [g[0], g]);
    }
    if (hav) units = units.filter(u => hav(u[0], u[1]));
    let res = units.map(u => ({r: cs.map(c => c.f(u[0], u[1])), k: ord ? ord.map(([c]) => low(c.f(u[0], u[1]))) : []}));
    if (ord) res = res.map((x, i) => [x, i]).sort((a, b) => { for (let q = 0; q < ord.length; q++) { const x = a[0].k[q], y = b[0].k[q]; if (x < y) return -ord[q][1]; if (x > y) return ord[q][1]; } return a[1] - b[1]; }).map(x => x[0]);
    if (dis) { const seen = new Set(); res = res.filter(x => { const k = x.r.map(low).join('\u0001'); return !seen.has(k) && seen.add(k); }); }
    return {what: 'select', cols: cs.map(c => c.n), keys: cs.map(c => c.key), types: cs.map(c => c.ty), rows: res.map(x => x.r), tie: res.map(x => x.k.join('\u0001')), ordered: !!ord, distinct: dis, grouped, joined: ts.length > 1};
  }
  function col(n, ts) {
    let [t, f] = n.includes('.') ? n.split('.') : [null, n]; const hits = [], is = (x, n) => x.name.toLowerCase() === n.toLowerCase() || (x.as && x.as.toLowerCase() === n.toLowerCase());
    if (t && !ts.some(x => is(x, t))) throw new SqlError(`${t} is not one of the tables after FROM.`);
    ts.forEach((x, i) => { if (t && !is(x, t)) return; const j = x.fields.findIndex(y => y[0].toLowerCase() === f.toLowerCase()); if (j >= 0) hits.push({i, j, n:x.fields[j][0], ty:x.fields[j][1]}); });
    if (!hits.length) throw new SqlError(`${ts.map(x => x.name).join(' and ')} ${ts.length > 1 ? 'have' : 'has'} no field called ${f}.`);
    if (hits.length > 1 && !(ts.same || []).includes(f.toLowerCase())) throw new SqlError(`${f} is in both tables. Say which one, like ${ts[0].name}.${f}.`);
    return hits[0];
  }
  const colNode = c => ({...c, col: true, key: c.n.toLowerCase(), f: r => r && r[c.i] ? r[c.i][c.j] : null});
  function lit(k, c) {
    const ty = c.ty;
    if (k.t === 'id' && k.v.toLowerCase() === 'null') return null;
    if (isNum(ty)) { if (k.t === 'str') throw new SqlError(`${c.n} is a number, so no quotes round ${k.v}.`); if (k.t !== 'num') throw new SqlError(`Expected a number for ${c.n}.`); return k.v; }
    if (isBool(ty)) { if (k.t === 'str') throw new SqlError(`${c.n} is TRUE or FALSE, so no quotes.`); if (!/^(true|false)$/i.test(k.v)) throw new SqlError(`${c.n} has to be TRUE or FALSE.`); return String(k.v).toUpperCase(); }
    if (k.t !== 'str') throw new SqlError(`${c.n} is ${isDate(ty) ? 'a date' : 'text'}, so it needs single quotes.`);
    if (isDate(ty)) { const d = toDate(k.v); if (!d) throw new SqlError(`“${k.v}” isn’t a date I can read. Try '06/04/2027'.`); return d; }
    return k.v;
  }
  // a value: a field, a number, a total such as SUM(Fee), or a sum such as Price * 2. c is the field it is compared with
  function expr(ts, aggs, c) {
    let a = term(ts, aggs, c);
    while (isS('+') || isS('-')) { const o = T[p++].v; a = math(a, o, term(ts, aggs, c)); } return a;
  }
  function term(ts, aggs, c) { let a = atom(ts, aggs, c); while (isS('*') || isS('/')) { const o = T[p++].v; a = math(a, o, atom(ts, aggs, c)); } return a; }
  function math(a, o, b) {
    [a, b].forEach(x => { if (x.ty && !isNum(x.ty)) throw new SqlError(`${x.n} is not a number, so it can’t be used in a sum.`); });
    const F = {'+':(x,y)=>x+y,'-':(x,y)=>x-y,'*':(x,y)=>x*y,'/':(x,y)=>x/y}[o]; const n = a.n + ' ' + o + ' ' + b.n;
    return {n, key: n.toLowerCase(), ty: 'NUMERIC(9,2)', agg: a.agg || b.agg, f: (r, g) => { const x = a.f(r, g), y = b.f(r, g); return x == null || y == null ? null : F(x, y); }};
  }
  function atom(ts, aggs, c) {
    const k = pk();
    if (sym('-')) { const a = atom(ts, aggs, c); return {...a, n: '-' + a.n, key: '-' + a.key, col: false, f: (r, g) => -a.f(r, g)}; }
    if (sym('(')) {
      if (isK('select')) { const s = select(); needS(')'); if (s.cols.length !== 1) throw new SqlError('That sub query must output one field.'); return {n: 'sub query', key: 'sub', set: s.rows.map(r => r[0]), f: () => s.rows.length ? s.rows[0][0] : null}; }
      const a = expr(ts, aggs, c); needS(')'); return a;
    }
    if (k.t === 'id' && AGG.includes(k.v.toLowerCase()) && T[p + 1] && T[p + 1].v === '(') {
      const fn = k.v.toLowerCase(); p += 2; if (!aggs) throw new SqlError(`${fn.toUpperCase()} can’t go in WHERE, which tests one record at a time.`);
      const one = eat('distinct'); let x = null; if (isS('*')) { if (fn !== 'count') throw new SqlError(`${fn.toUpperCase()} needs a field name in the brackets.`); p++; } else x = expr(ts, false); needS(')');
      if (x && x.ty && !isNum(x.ty) && (fn === 'sum' || fn === 'avg')) throw new SqlError(`${x.n} is not a number, so it has no ${fn === 'sum' ? 'total' : 'average'}.`);
      const val = g => { let v = x ? g.map(r => x.f(r)).filter(q => q != null) : g; if (one) v = [...new Map(v.map(q => [low(q), q])).values()]; if (fn === 'count') return v.length; if (!v.length) return null; if (fn === 'sum' || fn === 'avg') { const s = v.reduce((a, b) => a + b, 0); return +(fn === 'avg' ? s / v.length : s).toFixed(6); } return v.reduce((a, b) => (fn === 'min' ? low(b) < low(a) : low(b) > low(a)) ? b : a); };
      const n = `${fn.toUpperCase()}(${one ? 'DISTINCT ' : ''}${x ? x.n : '*'})`; return {n, key: fn === 'count' && !one ? 'count' : n.toLowerCase(), ty: fn === 'count' ? 'INT' : x && /^(min|max|sum)$/.test(fn) ? x.ty : 'NUMERIC(9,2)', agg: true, f: (r, g) => val(g || [])};
    }
    if (k.t === 'id' && !/^(true|false|null)$/i.test(k.v)) { const d = col(name('a field name'), ts); return colNode(d); }
    p++;
    if (c) { const v = lit(k, c); return {n: String(k.v), key: String(k.v), lit: true, f: () => v}; }
    if (k.t === 'num') return {n: String(k.v), key: String(k.v), ty: 'NUMERIC(9,2)', lit: true, f: () => k.v};
    if (k.t === 'end') throw new SqlError('Expected a field name at the end.');
    throw new SqlError(k.t === 'str' ? `Expected a field name, but “${k.v}” is in quotes.` : `Expected a field name, but found “${k.v}”.`);
  }
  const both = (f, a, b) => { f.agg = a.agg || b.agg; return f; };
  const or = ts => { let a = and(ts); while (eat('or')) { const l = a, r = and(ts); a = both((x, g) => l(x, g) || r(x, g), l, r); } return a; };
  const and = ts => { let a = prim(ts); while (eat('and')) { const l = a, r = prim(ts); a = both((x, g) => l(x, g) && r(x, g), l, r); } return a; };
  function prim(ts) {
    if (eat('not')) { const f = prim(ts); return both((x, g) => !f(x, g), f, f); }
    if (isS('(')) { // a bracket round conditions, or round a sum
      const at = p; p++;
      if (!isK('select')) { let f = null, e1; try { f = or(ts); needS(')'); } catch (e) { if (!(e instanceof SqlError)) throw e; e1 = e; f = null; }
        if (f && !(pk().t === 'sym' && /^(<>|[<>]=?|=|[*\/+-])$/.test(pk().v))) return f; p = at; try { return test(ts); } catch (e) { throw e1 || e; } }
      p = at;
    }
    return test(ts);
  }
  function test(ts) {
    const k0 = pk(), k1 = T[p + 1];
    // the value first, as in 5 < Price
    if ((k0.t === 'num' || k0.t === 'str' || (k0.t === 'id' && /^(true|false)$/i.test(k0.v))) && k1 && CMP[k1.v] && k1.t === 'sym') { const k = T[p], op = T[p + 1].v; p += 2; const c = expr(ts, true), v = lit(k, c); return both((r, g) => { const x = c.f(r, g); return x != null && CMP[op](low(v), low(x)); }, c, c); }
    const c = expr(ts, true), get = (r, g) => low(c.f(r, g)), wrap = f => both(f, c, c);
    const neg = eat('not');
    if (eat('in')) {
      needS('('); let set;
      if (isK('select')) { const s = select(); if (s.cols.length !== 1) throw new SqlError('A sub query after IN must output one field.'); set = s.rows.map(r => low(r[0])); }
      else { set = []; do { set.push(low(lit(T[p++] || {t:'end'}, c))); } while (sym(',')); }
      needS(')'); const S = new Set(set); return wrap((r, g) => S.has(get(r, g)) !== neg);
    }
    if (eat('between')) { const a = expr(ts, true, c); need('and'); const b = expr(ts, true, c); return wrap((r, g) => { const x = get(r, g); return x != null && (x >= low(a.f(r, g)) && x <= low(b.f(r, g))) !== neg; }); }
    if (eat('like')) { const k = T[p++] || {t:'end'}; if (k.t !== 'str') throw new SqlError('LIKE needs a pattern in quotes.'); const re = new RegExp('^' + low(k.v).replace(/[.+^${}()|[\]\\]/g, '\\$&').replace(/[%*]/g, '.*').replace(/[_?]/g, '.') + '$'); return wrap((r, g) => re.test(String(get(r, g))) !== neg); }
    if (neg) throw new SqlError('NOT goes before IN, BETWEEN or a whole condition.');
    if (eat('is')) { const n = eat('not'); need('null'); return wrap((r, g) => (c.f(r, g) == null) !== n); }
    const op = pk();
    if ((op.t !== 'sym' || !CMP[op.v]) && c.ty && isBool(c.ty)) return wrap((r, g) => get(r, g) === 'true');
    if (op.t !== 'sym' || !CMP[op.v]) throw new SqlError(`Expected =, <, > or IN after ${c.n}.`); p++;
    const v = expr(ts, true, c);
    if (v.set) { if (v.set.length > 1) { if (op.v === '=' && soft) { const S = new Set(v.set.map(low)); return wrap((r, g) => S.has(get(r, g))); } throw new SqlError('The sub query finds more than one record, so ' + op.v + ' won’t work. Use IN.'); } }
    return both((r, g) => { const x = c.f(r, g), y = v.f(r, g); return x != null && y != null && CMP[op.v](low(x), low(y)); }, c, v);
  }
  const copy = () => db.map(t => ({...t, rows: t.rows.map(r => r.slice())}));
  const wrote = (d, t) => ({what: 'write', db: d, name: t.name, cols: t.fields.map(f => f[0]), types: t.fields.map(f => f[1]), rows: t.rows});
  const field = t => { const c = col(name('a field name'), [t]); return c; };
  function insert() {
    need('insert'); need('into'); const t0 = find(name('a table name')), d = copy(), t = d[db.indexOf(t0)]; let cs = null;
    if (sym('(')) { cs = []; do { cs.push(field(t)); } while (sym(',')); needS(')'); }
    if (isK('value')) throw new SqlError('The keyword is VALUES.');
    need('values'); const all = cs || t.fields.map((f, j) => ({i: 0, j, n: f[0], ty: f[1]}));
    do {
      needS('('); const row = t.fields.map(() => null); let n = 0;
      do { if (n >= all.length) throw new SqlError(`There are more values than fields. ${t.name} is being given ${all.length}.`); const minus = sym('-'), v = lit(T[p++] || {t:'end'}, all[n]); row[all[n].j] = minus ? -v : v; n++; } while (sym(','));
      needS(')'); if (n < all.length) throw new SqlError(`There are ${all.length} fields but only ${n} value${n === 1 ? '' : 's'}.`);
      t.rows.push(row);
    } while (sym(','));
    return wrote(d, t);
  }
  function update() {
    need('update'); const t0 = find(name('a table name')), d = copy(), t = d[db.indexOf(t0)], set = [];
    need('set'); do { const c = field(t); needS('='); set.push([c, expr([t], false, c)]); if (isK('and')) throw new SqlError('Two changes after SET are separated by a comma, not AND.'); } while (sym(','));
    const w = eat('where') ? or([t]) : () => true;
    t.rows.filter(r => w([r])).map(r => [r, set.map(([, v]) => v.f([r]))]).forEach(([r, v]) => set.forEach(([c], i) => { r[c.j] = v[i]; }));
    return wrote(d, t);
  }
  function remove() {
    need('delete'); sym('*'); need('from'); const t0 = find(name('a table name')), d = copy(), t = d[db.indexOf(t0)];
    const w = eat('where') ? or([t]) : () => true; t.rows = t.rows.filter(r => !w([r])); return wrote(d, t);
  }
  function create() {
    need('create'); need('table'); const def = {name: name('a table name'), fields: [], pk: []}; needS('(');
    const list = () => { needS('('); const l = []; do { l.push(name('a field name')); } while (sym(',')); needS(')'); return l; };
    do {
      if (eat('primary')) { need('key'); def.pk = list(); continue; }
      if (eat('foreign')) { need('key'); list(); need('references'); name('a table name'); if (isS('(')) list(); continue; }
      const f = {n: name('a field name'), ty: null, a: null, b: null, nn: false}, k = pk();
      if (k.t !== 'id' || ![TEXT, INTS, NUMS, DATES, BOOLS].some(r => r.test(k.v))) throw new SqlError(`${f.n} needs a data type${k.t !== 'end' ? `, but found “${k.v}”` : ''}.`);
      f.ty = k.v.toUpperCase(); p++;
      if (sym('(')) { const n = () => { const x = T[p++] || {}; if (x.t !== 'num') throw new SqlError(`The size of ${f.n} has to be a number.`); return x.v; }; f.a = n(); if (sym(',')) f.b = n(); needS(')'); }
      for (;;) {
        if (eat('not')) { need('null'); f.nn = true; } else if (eat('null') || eat('unique') || eat('auto_increment') || eat('autoincrement')) { /* allowed */ }
        else if (eat('primary')) { need('key'); def.pk.push(f.n); } else if (eat('default')) p++; else if (eat('references')) { name('a table name'); if (isS('(')) list(); }
        else break;
      }
      def.fields.push(f);
      if (!isS(',') && !isS(')')) throw new SqlError(`Expected a comma after ${f.n}${near()}.`);
    } while (sym(','));
    needS(')'); return {what: 'create', def};
  }
  if (!T.length) throw new SqlError('There is no command yet.');
  const out = isK('insert') ? insert() : isK('update') ? update() : isK('delete') ? remove() : isK('create') ? create() : select(); sym(';');
  if (p < T.length) throw new SqlError(`I don’t follow “${T[p].v}”${p < T.length - 1 ? '' : ' at the end'}.`);
  return out;
}
const rowsOf = o => { const ix = o.keys.map((c, i) => [c, i]).sort((a, b) => a[0] < b[0] ? -1 : 1); return o.rows.map(r => ix.map(x => low(r[x[1]])).join('\u0001')); };
const firsts = a => a.map((x, i) => a.indexOf(x) === i);
// Same records? A join repeats a record once for every match, and the exam accepts it in place of a sub query, so those repeats are ignored
function sameOut(mine, want) {
  if (mine.keys.slice().sort().join() !== want.keys.slice().sort().join()) return false;
  let a = rowsOf(mine), b = rowsOf(want), tie = want.tie;
  if (want.distinct && new Set(a).size !== a.length) return false;
  if ((mine.joined || mine.distinct || want.joined) && !mine.grouped && !want.grouped) { a = a.filter((_, i, l) => l.indexOf(a[i]) === i); const k = firsts(b); tie = tie.filter((_, i) => k[i]); b = b.filter((_, i) => k[i]); }
  if (a.length !== b.length) return false;
  // records that tie in the sort can come in any order
  for (let i = 0; i < b.length;) { let j = i + 1; while (j < b.length && (!want.ordered || tie[j] === tie[i])) j++; if (a.slice(i, j).sort().join('\u0002') !== b.slice(i, j).sort().join('\u0002')) return false; i = j; }
  return true;
}
const sameDb = (a, b) => a.every((t, i) => t.rows.map(r => r.map(low).join('\u0001')).sort().join('\u0002') === b[i].rows.map(r => r.map(low).join('\u0001')).sort().join('\u0002'));
// Hidden data: new records built round the values in both commands and either side of them, so > for >= or a record picked by its ID can't pass by luck
function hidden(db, sqls, seed) {
  let s = seed; const rnd = n => { s = (s * 16807) % 2147483647; return s % n; }, pick = a => a[rnd(a.length)];
  const L = sqls.flatMap(q => { try { return lex(q); } catch (e) { return []; } }), nums = [...new Set(L.filter(k => k.t === 'num').map(k => k.v))], strs = [...new Set(L.filter(k => k.t === 'str').map(k => k.v))], dates = strs.map(toDate).filter(Boolean);
  const day = (d, n) => { const x = new Date(d + 'T12:00:00Z'); x.setUTCDate(x.getUTCDate() + n); return x.toISOString().slice(0, 10); }, year = (d, n) => (+d.slice(0, 4) + n) + d.slice(4);
  const near = (ty, had) => {
    if (isBool(ty)) return ['TRUE', 'FALSE'];
    if (isDate(ty)) return [...dates.flatMap(d => [d, d, day(d, -1), day(d, 1), day(d, 9), year(d, 1)]), ...had];
    if (isNum(ty)) { const e = /^INT/i.test(ty) ? 1 : .01; return [...nums.flatMap(n => [n, n, +(n - e).toFixed(2), +(n + e).toFixed(2)]), ...had]; }
    return [...strs, ...strs, ...had];
  };
  const out = [];
  db.forEach((t, ti) => {
    const pools = t.fields.map((f, j) => near(f[1], t.rows.map(r => r[j])));
    const link = t.fields.map((f, j) => j ? out.find(o => o.fields[0][0] === f[0]) : null), size = db.length < 3 ? (ti ? 70 : 34) : 16, used = new Set(), rows = [];
    const ids = [...new Set(pools[0].filter(v => typeof v !== 'number' || Number.isInteger(v)))];
    for (let i = 0; rows.length < size; i++) {
      const id = i < ids.length ? ids[i] : isNum(t.fields[0][1]) ? 60000 + i : 'Z' + i; if (used.has(low(id))) continue; used.add(low(id));
      rows.push(t.fields.map((f, j) => !j ? id : link[j] ? pick(link[j].rows.slice(0, Math.ceil(link[j].rows.length * .7)))[0] : pick(pools[j])));
    }
    for (let i = rows.length - 1; i > 0; i--) { const j = rnd(i + 1); [rows[i], rows[j]] = [rows[j], rows[i]]; }
    out.push({...t, rows});
  });
  return out;
}
const kindOf = t => TEXT.test(t) ? 'text' : INTS.test(t) ? 'int' : NUMS.test(t) ? 'num' : DATES.test(t) ? 'date' : 'bool';
// One mark of a CREATE TABLE: 'fields', 'pk', 'notnull', 'optional', 'notnull:Field+Field' (written out, key or not), 'text:Field' or 'money:Field:digits before the point'
function checkCreate(chk, me, model) {
  const [what, f, n] = chk.split(':'), get = (d, x) => d.fields.find(y => y.n.toLowerCase() === x.toLowerCase()), pk = d => d.pk.map(x => x.toLowerCase()).sort().join(), F = f && get(me, f); // 'fields:open' means the question doesn't show what an ID looks like, so it can be a number or text
  if (what === 'pk') return pk(me) === pk(model);
  if (what === 'fields') return me.name.toLowerCase() === model.name.toLowerCase() && me.fields.length === model.fields.length && model.fields.every(m => {
    const x = get(me, m.n); if (!x) return false; const a = kindOf(x.ty), b = kindOf(m.ty), key = model.pk.some(k => k.toLowerCase() === m.n.toLowerCase()) || /(ID|No|Code)$/.test(m.n);
    if (a === 'text' && x.a == null && !/^(TEXT|STRING)$/.test(x.ty)) return false; // CHAR and VARCHAR need a size
    return a === b || (f === 'open' && key && a === 'int') || (b === 'int' && (key ? a !== 'date' && a !== 'bool' : a === 'num' && !x.b)) || (b === 'bool' && a === 'text' && x.a === 1);
  });
  if (what === 'notnull') return f ? f.split('+').every(x => (get(me, x) || {}).nn) : model.fields.filter(m => m.nn).every(m => { const x = get(me, m.n); return x && (x.nn || me.pk.some(k => k.toLowerCase() === m.n.toLowerCase())); });
  if (what === 'optional') return model.fields.filter(m => !m.nn).every(m => { const x = get(me, m.n); return x && !x.nn; });
  if (what === 'text') return !!F && kindOf(F.ty) === 'text';
  if (what === 'money') return !!F && /^(NUMERIC|DECIMAL|NUMBER)$/.test(F.ty) && F.b === 2 && F.a - F.b >= +n;
  throw new Error('no check called ' + chk);
}
function checkSql(sql, model, db) {
  const want = run(model, db);
  try {
    const mine = run(sql, db); if (mine.what !== want.what) throw new SqlError(`This needs ${want.what === 'select' ? 'a SELECT' : want.what === 'create' ? 'a CREATE TABLE' : 'an ' + model.trim().split(/\s/)[0].toUpperCase()} command.`.replace('an DELETE', 'a DELETE'));
    if (want.what === 'create') return {ok: null, what: 'create', def: mine.def, want: want.def};
    const eq = (a, b) => want.what === 'write' ? sameDb(a.db, b.db) : sameOut(a, b);
    let ok = eq(mine, want), soft = true;
    if (ok) ok = [11, 12345, 987654].every(seed => { const d = hidden(db, [model, sql], seed); try { return eq(run(sql, d, soft), run(model, d, soft)); } catch (e) { if (e instanceof SqlError) return false; throw e; } });
    return {ok, what: want.what, out: mine, want};
  } catch (e) { if (e instanceof SqlError) return {ok: false, err: e.message, what: want.what}; throw e; }
}

/* assembly, the accumulator set: INP OUT STA LDA ADD SUB BRA BRZ BRP HLT DAT */
const OPS = ['INP','OUT','STA','LDA','ADD','SUB','BRA','BRZ','BRP','HLT','DAT'];
function asm(src, inputs, off = 0, limit = 4000) { // off: lines the card put in front of yours
  const prog = [], lab = {}, mem = {};
  src.split('\n').forEach((ln, n) => {
    n -= off;
    ln = ln.replace(/(;|\/\/).*$/, '').replace(/:/g, ' ').trim(); if (!ln) return;
    let w = ln.split(/\s+/); let l = null;
    if (!OPS.includes(w[0].toUpperCase())) l = w.shift().toLowerCase();
    if (!w.length) { lab[l] = prog.length; return; }
    const op = w[0].toUpperCase(); if (!OPS.includes(op)) throw new SqlError(`Line ${n + 1}: ${w[0]} isn’t in the instruction set.`);
    if (l) lab[l] = prog.length;
    const arg = (w[1] || '').toLowerCase();
    if (['STA','LDA','ADD','SUB','BRA','BRZ','BRP'].includes(op) && !arg) throw new SqlError(`Line ${n + 1}: ${op} needs something after it.`);
    if (op === 'DAT') { if (!l) throw new SqlError(`Line ${n + 1}: DAT needs a name in front of it.`); mem[l] = arg === '' ? 0 : +arg; if (isNaN(mem[l])) throw new SqlError(`Line ${n + 1}: DAT needs a number.`); }
    prog.push({op, arg, n: n + 1});
  });
  if (!prog.length) throw new SqlError('There is no program yet.');
  prog.forEach(i => {
    if (['STA','LDA','ADD','SUB'].includes(i.op) && !(i.arg in mem)) throw new SqlError(/^\d+$/.test(i.arg) ? `Line ${i.n}: ${i.op} works on a memory location, so store ${i.arg} with DAT first.` : `Line ${i.n}: ${i.arg} has no DAT line.`);
    if (/^BR/.test(i.op) && !(i.arg in lab)) throw new SqlError(`Line ${i.n}: there is no label called ${i.arg}.`);
  });
  let acc = 0, pc = 0, out = [], inp = inputs.slice(), k = 0;
  while (k++ < limit) {
    if (pc >= prog.length) return {out, left: inp.length, end:'ran off the end', acc, mem};
    const {op, arg} = prog[pc++];
    if (op === 'INP') { if (!inp.length) return {out, left: inp.length, end:'wanted another input', acc, mem}; acc = inp.shift(); }
    else if (op === 'OUT') out.push(acc);
    else if (op === 'STA') mem[arg] = acc; else if (op === 'LDA') acc = mem[arg];
    else if (op === 'ADD') acc += mem[arg]; else if (op === 'SUB') acc -= mem[arg];
    else if (op === 'BRA' || (op === 'BRZ' && acc === 0) || (op === 'BRP' && acc >= 0)) pc = lab[arg];
    else if (op === 'HLT') return {out, left: inp.length, end:'stopped', acc, mem};
    else if (op === 'DAT') return {out, left: inp.length, end:'ran into the DAT lines, so it needs HLT', acc, mem};
  }
  return {out, left: inp.length, end:'never stopped', acc, mem, loop:true};
}
// the register set (R, S and T) and the small set that works on numbers written in the instruction
const SETS = {
  reg: {IN: 'r', INP: 'r', OUT: 'r', LOD: 'rn', LDR: 'rn', MOV: 'rr', ADD: 'rr', SUB: 'rr', INC: 'r', DEC: 'r', JGZ: 'rl', JLZ: 'rl', JEZ: 'rl', JMP: 'l', HLT: ''},
  io: {IN: '', INP: '', OUT: 'n', ADD: 'n', SUB: 'n', JPOS: 'l', JNEG: 'l', JMP: 'l', HLT: ''}
};
function asm2(src, inputs, set, off = 0, limit = 4000) {
  const ops = SETS[set], prog = [], lab = {}, reg = {r: 0, s: 0, t: 0}; let acc = 0;
  src.split('\n').forEach((ln, n) => {
    n -= off;
    ln = ln.replace(/(;|\/\/).*$/, '').replace(/:/g, ' ').replace(/,/g, ' ').trim(); if (!ln) return;
    const w = ln.split(/\s+/); let l = null; if (!(w[0].toUpperCase() in ops)) l = w.shift().toLowerCase();
    if (l) lab[l] = prog.length; if (!w.length) return;
    const op = w[0].toUpperCase(), bad = m => { throw new SqlError(`Line ${n + 1}: ${m}`); }; if (!(op in ops)) bad(`${w[0]} isn’t in the instruction set.`);
    const arg = w.slice(1).map(x => x.toLowerCase()); if (arg.length !== ops[op].length) bad(`${op} needs ${ops[op].length || 'nothing'}${ops[op].length === 1 ? ' thing' : ops[op].length ? ' things' : ''} after it.`);
    [...ops[op]].forEach((k, i) => { if (k === 'r' && !(arg[i] in reg)) bad(`${arg[i].toUpperCase()} isn’t a register. Use R, S or T.`); if (k === 'n') { if (isNaN(+arg[i])) bad(`${op} needs a number.`); arg[i] = +arg[i]; } });
    prog.push({op, arg, n: n + 1});
  });
  if (!prog.length) throw new SqlError('There is no program yet.');
  prog.forEach(i => { const k = ops[i.op].indexOf('l'); if (k >= 0 && !(i.arg[k] in lab)) throw new SqlError(`Line ${i.n}: there is no label called ${i.arg[k]}.`); });
  let pc = 0, k = 0; const out = [], inp = inputs.slice(), end = e => ({out, end: e, acc, reg});
  while (k++ < limit) {
    if (pc >= prog.length) return end('ran off the end');
    const {op, arg: [a, b]} = prog[pc++], go = l => { pc = lab[l]; };
    if (op === 'IN' || op === 'INP') { if (!inp.length) return end('wanted another input'); const v = inp.shift(); if (set === 'reg') reg[a] = v; else acc = v; }
    else if (op === 'OUT') out.push(set === 'reg' ? reg[a] : a);
    else if (op === 'LOD' || op === 'LDR') reg[a] = b; else if (op === 'MOV') reg[b] = reg[a];
    else if (op === 'ADD') { if (set === 'reg') reg[a] += reg[b]; else acc += a; } else if (op === 'SUB') { if (set === 'reg') reg[a] -= reg[b]; else acc -= a; }
    else if (op === 'INC') reg[a]++; else if (op === 'DEC') reg[a]--;
    else if (op === 'JGZ') { if (reg[a] > 0) go(b); } else if (op === 'JLZ') { if (reg[a] < 0) go(b); } else if (op === 'JEZ') { if (reg[a] === 0) go(b); }
    else if (op === 'JPOS') { if (acc > 0) go(a); } else if (op === 'JNEG') { if (acc < 0) go(a); } else if (op === 'JMP') go(a);
    else if (op === 'HLT') return end('stopped');
  }
  return {...end('never stopped'), loop: true};
}
// `forever` is for a program that has to keep asking for input: it passes when it has used up the test inputs
// wrap: lines run before and after yours, for a question that only wants a few lines
function checkAsm(src, tests, set, forever, wrap = {}) {
  const off = wrap.before ? wrap.before.split('\n').length : 0; src = [wrap.before, src, wrap.after].filter(x => x).join('\n');
  try {
    const r = tests.map(t => { const x = set && set !== 'acc' ? asm2(src, t.in, set, off) : asm(src, t.in, off); return {t, r: x, ok: x.out.join() === t.out.join() && !x.left && x.end === (forever ? 'wanted another input' : 'stopped')}; });
    return {ok: r.every(x => x.ok), r};
  } catch (e) { if (e instanceof SqlError) return {ok:false, err:e.message}; throw e; }
}
const E = {run, checkSql, checkCreate, SqlError, asm, asm2, checkAsm, toDate, isDate};
if (typeof window !== 'undefined') window.ENG = E; else module.exports = E;
if (typeof window !== 'undefined' && typeof module !== 'undefined') module.exports = E;
})();
