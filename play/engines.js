// Two small engines so Areté can run what you write: SQL (the commands on the Eduqas list) and assembly.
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
const isNum = t => /^(INT|NUMERIC|DECIMAL|REAL|FLOAT)/i.test(t), isDate = t => /^DATE/i.test(t), isBool = t => /^BOOL/i.test(t);
class SqlError extends Error {}
function lex(s) {
  const out = []; let i = 0; s = s.replace(/[‘’]/g, "'").replace(/[“”]/g, '"');
  while (i < s.length) {
    const c = s[i]; let m;
    if (/\s/.test(c)) { i++; continue; }
    if (c === "'" || c === '"') { const j = s.indexOf(c, i + 1); if (j < 0) throw new SqlError('A quote is opened but never closed.'); out.push({t:'str', v:s.slice(i + 1, j)}); i = j + 1; continue; }
    if ((m = s.slice(i).match(/^\d+(\.\d+)?/))) { out.push({t:'num', v:+m[0]}); i += m[0].length; continue; }
    if ((m = s.slice(i).match(/^[A-Za-z_][\w]*(\.[A-Za-z_]\w*)?/))) { out.push({t:'id', v:m[0]}); i += m[0].length; continue; }
    if ((m = s.slice(i).match(/^(<>|!=|>=|<=|[=<>(),;*])/))) { out.push({t:'sym', v:m[0] === '!=' ? '<>' : m[0]}); i += m[0].length; continue; }
    throw new SqlError(`“${c}” doesn’t belong in SQL.`);
  }
  return out;
}
const KW = ['select','from','where','order','by','and','or','in','not','between','inner','join','on','asc','desc','group','as','distinct'];
function run(sql, db) {
  const T = lex(sql); let p = 0;
  const pk = () => T[p] || {t:'end', v:''};
  const isK = k => pk().t === 'id' && pk().v.toLowerCase() === k;
  const eat = k => isK(k) && (p++, true);
  const need = k => { if (!eat(k)) throw new SqlError(`Expected ${k.toUpperCase()}${pk().v !== '' ? ` before “${pk().v}”` : ' at the end'}.`); };
  const sym = v => pk().t === 'sym' && pk().v === v && (p++, true);
  const needS = v => { if (!sym(v)) throw new SqlError(`Missing “${v}”${pk().v !== '' ? ` before “${pk().v}”` : ' at the end'}.`); };
  const name = what => { const k = pk(); if (k.t !== 'id' || KW.includes(k.v.toLowerCase())) throw new SqlError(`Expected ${what}${k.v !== '' ? `, but found “${k.v}”` : ''}.`); p++; return k.v; };
  function table() { const n = name('a table name'); const t = db.find(x => x.name.toLowerCase() === n.toLowerCase()); if (!t) throw new SqlError(`There is no table called ${n}.`); return t; }
  function select() {
    need('select'); const dis = eat('distinct'); let cols = null;
    if (!sym('*')) { cols = [name('a field name')]; while (sym(',')) cols.push(name('a field name')); }
    need('from'); const ts = [table()]; const ons = [];
    while (sym(',')) ts.push(table());
    while (isK('inner') || isK('join')) { eat('inner'); need('join'); ts.push(table()); need('on'); ons.push(or(ts)); }
    let where = null; if (eat('where')) where = or(ts);
    let ord = null; if (eat('order')) { need('by'); ord = []; do { const c = col(name('a field name'), ts); ord.push([c, eat('desc') ? -1 : (eat('asc'), 1)]); } while (sym(',')); }
    const cs = cols ? cols.map(c => col(c, ts)) : ts.flatMap((t, i) => t.fields.map((f, j) => ({i, j, n:f[0], ty:f[1]})));
    let rows = [[]]; ts.forEach(t => { rows = rows.flatMap(r => t.rows.map(x => [...r, x])); });
    ons.forEach(o => { rows = rows.filter(o); });
    if (where) rows = rows.filter(where);
    if (ord) rows = rows.map((r, i) => [r, i]).sort((a, b) => { for (const [c, d] of ord) { const x = a[0][c.i][c.j], y = b[0][c.i][c.j]; if (x < y) return -d; if (x > y) return d; } return a[1] - b[1]; }).map(x => x[0]);
    let res = rows.map(r => cs.map(c => r[c.i][c.j]));
    if (dis) res = res.filter((r, i) => res.findIndex(q => q.join('\u0001') === r.join('\u0001')) === i);
    return {cols: cs.map(c => c.n), types: cs.map(c => c.ty), rows: res, ordered: !!ord, joined: ts.length > 1};
  }
  function col(n, ts) {
    let [t, f] = n.includes('.') ? n.split('.') : [null, n]; const hits = [];
    ts.forEach((x, i) => { if (t && x.name.toLowerCase() !== t.toLowerCase()) return; const j = x.fields.findIndex(y => y[0].toLowerCase() === f.toLowerCase()); if (j >= 0) hits.push({i, j, n:x.fields[j][0], ty:x.fields[j][1]}); });
    if (!hits.length) throw new SqlError(`${ts.map(x => x.name).join(' and ')} ${ts.length > 1 ? 'have' : 'has'} no field called ${f}.`);
    if (hits.length > 1) throw new SqlError(`${f} is in both tables. Say which one, like ${ts[0].name}.${f}.`);
    return hits[0];
  }
  function lit(k, c) {
    const ty = c.ty;
    if (isNum(ty)) { if (k.t === 'str') throw new SqlError(`${c.n} is a number, so no quotes round ${k.v}.`); if (k.t !== 'num') throw new SqlError(`Expected a number for ${c.n}.`); return k.v; }
    if (isBool(ty)) { if (k.t === 'str') throw new SqlError(`${c.n} is TRUE or FALSE, so no quotes.`); return String(k.v).toUpperCase(); }
    if (k.t !== 'str') throw new SqlError(`${c.n} is ${isDate(ty) ? 'a date' : 'text'}, so it needs single quotes.`);
    if (isDate(ty)) { const d = toDate(k.v); if (!d) throw new SqlError(`“${k.v}” isn’t a date I can read. Try '06/04/2027'.`); return d; }
    return k.v;
  }
  const or = ts => { let a = and(ts); while (eat('or')) { const l = a, r = and(ts); a = x => l(x) || r(x); } return a; };
  const and = ts => { let a = prim(ts); while (eat('and')) { const l = a, r = prim(ts); a = x => l(x) && r(x); } return a; };
  function prim(ts) {
    if (eat('not')) { const f = prim(ts); return x => !f(x); }
    if (sym('(')) { const f = or(ts); needS(')'); return f; }
    const c = col(name('a field name'), ts), get = r => r[c.i][c.j];
    const neg = eat('not');
    if (eat('in')) {
      needS('('); let set;
      if (isK('select')) { const s = select(); if (s.cols.length !== 1) throw new SqlError('A sub query after IN must output one field.'); set = s.rows.map(r => r[0]); }
      else { set = []; do { set.push(lit(T[p++] || {t:'end'}, c)); } while (sym(',')); }
      needS(')'); return r => set.includes(get(r)) !== neg;
    }
    if (eat('between')) { const a = lit(T[p++] || {t:'end'}, c); need('and'); const b = lit(T[p++] || {t:'end'}, c); return r => get(r) >= a && get(r) <= b; }
    const op = pk(); if (op.t !== 'sym' || !['=','<>','<','>','<=','>='].includes(op.v)) throw new SqlError(`Expected =, <, > or IN after ${c.n}.`); p++;
    let val;
    if (sym('(')) { const s = select(); needS(')'); if (s.cols.length !== 1) throw new SqlError('That sub query must output one field.'); if (s.rows.length > 1) throw new SqlError('The sub query finds more than one record, so = won’t work. Use IN.'); const v = s.rows.length ? s.rows[0][0] : null; val = () => v; }
    else if (pk().t === 'id' && !/^(true|false)$/i.test(pk().v)) { const d = col(T[p].v, ts); p++; val = r => r[d.i][d.j]; }
    else { const v = lit(T[p++] || {t:'end'}, c); val = () => v; }
    const F = {'=':(a,b)=>a===b,'<>':(a,b)=>a!==b,'<':(a,b)=>a<b,'>':(a,b)=>a>b,'<=':(a,b)=>a<=b,'>=':(a,b)=>a>=b}[op.v];
    return r => F(get(r), val(r));
  }
  const out = select(); sym(';');
  if (p < T.length) throw new SqlError(`I don’t follow “${T[p].v}” at the end.`);
  return out;
}
const key = o => { const ix = o.cols.map((c, i) => [c.toLowerCase(), i]).sort((a, b) => a[0] < b[0] ? -1 : 1); const rows = o.rows.map(r => ix.map(x => r[x[1]]).join('\u0001')); return ix.map(x => x[0]).join() + '|' + (o.ordered ? rows : rows.sort()).join('\u0002'); };
// a join repeats a record once for every match; the exam accepts it in place of a sub query, so repeats are ignored
const once = o => o.joined ? {...o, rows: o.rows.filter((r, i) => o.rows.findIndex(q => q.join('\u0001') === r.join('\u0001')) === i)} : o;
// a second, shuffled copy of the data, so a query can't be right by luck
function other(db) {
  const [a, b] = db.map(t => ({...t, rows: t.rows.map(r => r.slice())})); const fk = b.fields.findIndex(f => a.fields[0][0] === f[0]);
  if (fk >= 0) { const v = b.rows.map(r => r[fk]); b.rows.forEach((r, i) => r[fk] = v[(i + 2) % v.length]); }
  return [a, b];
}
function checkSql(sql, model, db) {
  try {
    const mine = once(run(sql, db)), want = run(model, db);
    want.ordered = want.ordered || false; const m = {...mine, ordered: want.ordered};
    const d2 = other(db); let same = key(m) === key(want);
    if (same) { const x = once(run(sql, d2)), y = run(model, d2); same = key({...x, ordered:y.ordered}) === key(y); }
    return {ok: same, out: mine, want};
  } catch (e) { if (e instanceof SqlError) return {ok: false, err: e.message}; throw e; }
}

/* assembly, the accumulator set: INP OUT STA LDA ADD SUB BRA BRZ BRP HLT DAT */
const OPS = ['INP','OUT','STA','LDA','ADD','SUB','BRA','BRZ','BRP','HLT','DAT'];
function asm(src, inputs, limit = 4000) {
  const prog = [], lab = {}, mem = {};
  src.split('\n').forEach((ln, n) => {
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
    if (pc >= prog.length) return {out, end:'ran off the end', acc, mem};
    const {op, arg} = prog[pc++];
    if (op === 'INP') { if (!inp.length) return {out, end:'wanted another input', acc, mem}; acc = inp.shift(); }
    else if (op === 'OUT') out.push(acc);
    else if (op === 'STA') mem[arg] = acc; else if (op === 'LDA') acc = mem[arg];
    else if (op === 'ADD') acc += mem[arg]; else if (op === 'SUB') acc -= mem[arg];
    else if (op === 'BRA' || (op === 'BRZ' && acc === 0) || (op === 'BRP' && acc >= 0)) pc = lab[arg];
    else if (op === 'HLT') return {out, end:'stopped', acc, mem};
    else if (op === 'DAT') return {out, end:'ran into the DAT lines, so it needs HLT', acc, mem};
  }
  return {out, end:'never stopped', acc, mem, loop:true};
}
// the register set (R, S and T) and the small set that works on numbers written in the instruction
const SETS = {
  reg: {IN: 'r', INP: 'r', OUT: 'r', LOD: 'rn', LDR: 'rn', MOV: 'rr', ADD: 'rr', SUB: 'rr', INC: 'r', DEC: 'r', JGZ: 'rl', JLZ: 'rl', JEZ: 'rl', JMP: 'l', HLT: ''},
  io: {IN: '', INP: '', OUT: 'n', ADD: 'n', SUB: 'n', JPOS: 'l', JNEG: 'l', JMP: 'l', HLT: ''}
};
function asm2(src, inputs, set, limit = 4000) {
  const ops = SETS[set], prog = [], lab = {}, reg = {r: 0, s: 0, t: 0}; let acc = 0;
  src.split('\n').forEach((ln, n) => {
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
function checkAsm(src, tests, set, forever) {
  try {
    const r = tests.map(t => { const x = set && set !== 'acc' ? asm2(src, t.in, set) : asm(src, t.in); return {t, r: x, ok: x.out.join() === t.out.join() && x.end === (forever ? 'wanted another input' : 'stopped')}; });
    return {ok: r.every(x => x.ok), r};
  } catch (e) { if (e instanceof SqlError) return {ok:false, err:e.message}; throw e; }
}
const E = {run, checkSql, asm, asm2, checkAsm, toDate, isDate};
if (typeof window !== 'undefined') window.ENG = E; else module.exports = E;
if (typeof window !== 'undefined' && typeof module !== 'undefined') module.exports = E;
})();
