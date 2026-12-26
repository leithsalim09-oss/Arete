// Runs the pseudocode you write on test data, and checks a Boolean simplification line by line.
(() => {
'use strict';
const E = typeof window !== 'undefined' ? window.ENG : require('./engines.js');
class CodeError extends Error {}
class Stop extends Error {}

/* ---------- pseudocode: the style Eduqas prints, and the ways students really write it ---------- */
const WORDS = {and: 'and', or: 'or', not: 'not', xor: 'xor', mod: 'mod', div: 'div', true: 'true', false: 'false'};
function lex(s, ln) {
  const out = []; let i = 0;
  while (i < s.length) {
    const c = s[i]; let m; const r = s.slice(i);
    if (/\s/.test(c)) { i++; continue; }
    if (c === '"' || c === "'") { const j = s.indexOf(c, i + 1); if (j < 0) throw new CodeError(`Line ${ln}: a quote is opened but never closed.`); out.push({t: 'str', v: s.slice(i + 1, j)}); i = j + 1; continue; }
    if ((m = r.match(/^(\d+(\.\d+)?|\.\d+)/))) { out.push({t: 'num', v: +m[0]}); i += m[0].length; continue; }
    if ((m = r.match(/^[A-Za-z_]\w*/))) { const w = m[0].toLowerCase(); out.push(w in WORDS ? {t: 'op', v: w} : {t: 'id', v: w, raw: m[0]}); i += m[0].length; continue; }
    if ((m = r.match(/^(<>|!=|==|>=|<=|&&|\|\||[=<>()[\],+\-*\/%^.!&])/))) { const v = {'!=': '<>', '==': '=', '&&': 'and', '||': 'or', '!': 'not', '%': 'mod'}[m[0]] || m[0]; out.push({t: 'op', v}); i += m[0].length; continue; }
    throw new CodeError(`Line ${ln}: I can’t read “${c}”.`);
  }
  return out;
}
const BP = {or: 1, xor: 1, and: 2, '=': 4, '<>': 4, '<': 4, '>': 4, '<=': 4, '>=': 4, '&': 5, '+': 5, '-': 5, '*': 6, '/': 6, div: 6, mod: 6, '^': 8};
function parser(toks, ln) {
  let p = 0; const pk = () => toks[p] || {t: 'end', v: ''}, is = v => pk().t === 'op' && pk().v === v, sym = v => is(v) && (p++, true);
  const need = v => { if (!sym(v)) throw new CodeError(`Line ${ln}: missing “${v}”${pk().t === 'end' ? ' at the end' : ` before “${pk().raw || pk().v}”`}.`); };
  const args = end => { const a = []; if (sym(end)) return a; do a.push(expr(0)); while (sym(',')); need(end); return a; };
  function atom() {
    const k = pk(); p++;
    if (k.t === 'num' || k.t === 'str') return {k: 'lit', v: k.v};
    if (k.t === 'id') {
      let e = {k: 'var', n: k.v, raw: k.raw};
      for (;;) {
        if (sym('[')) e = {k: 'at', a: e, i: args(']')}; else if (is('(') && e.k === 'var') { p++; e = {k: 'call', n: e.n, raw: e.raw, args: args(')')}; }
        else if (is('.') && (toks[p + 1] || {}).t === 'id') { const f = toks[p + 1]; p += 2; if (sym('(')) e = {k: 'method', a: e, n: f.v, args: args(')')}; else e = {k: 'dot', a: e, n: f.v}; }
        else return e;
      }
    }
    if (k.v === '(') { const e = expr(0); need(')'); return e; }
    if (k.v === '[') return {k: 'list', items: args(']')};
    if (k.v === '-') return {k: 'neg', a: expr(7)};
    if (k.v === 'not') return {k: 'not', a: expr(3)};
    if (k.v === 'true' || k.v === 'false') return {k: 'lit', v: k.v === 'true'};
    if ((k.v === 'div' || k.v === 'mod') && sym('(')) { const a = args(')'); if (a.length === 2) return {k: 'bin', o: k.v, a: a[0], b: a[1]}; }
    throw new CodeError(`Line ${ln}: ${k.t === 'end' ? 'something is missing at the end' : `I don’t follow “${k.raw || k.v}”`}.`);
  }
  function expr(min) { let a = atom(); while (pk().t === 'op' && BP[pk().v] > min) { const o = pk().v; p++; a = {k: 'bin', o, a, b: expr(BP[o])}; } return a; }
  return {expr, pk, sym, need, done: () => p >= toks.length, rest: () => { if (p < toks.length) throw new CodeError(`Line ${ln}: I don’t follow “${pk().raw || pk().v}”.`); }, more: () => p};
}
const tidy = s => s.replace(/[“”]/g, '"').replace(/[‘’]/g, "'").replace(/≤/g, '<=').replace(/≥/g, '>=').replace(/≠/g, '<>').replace(/←|:=|<-(?=\s*\S)/g, m => m === '<-' ? '=' : '=').replace(/[−–]/g, '-').replace(/×/g, '*').replace(/÷/g, '/').replace(/²/g, '^2');
const PARAM = p => { const by = /\bby\s*ref|\bbyref|\bref\b|\breference\b/i.test(p); const n = p.replace(/\b(by\s*ref(erence)?|by\s*val(ue)?|byref|byval|ref|reference|value)\b/gi, '').replace(/\bas\b.*$|\bis\b.*$|:.*$|\[.*?\]/gi, '').trim().split(/\s+/).pop() || ''; return {n: n.toLowerCase(), by}; };
const T0 = '(?:integer|int|real|float|double|string|str|boolean|bool|char|character|array|number|date|record)';
// one line to one instruction
function read(line, n) {
  let s = line.trim().replace(/;$/, '').trim(), m; const L = s.toLowerCase(), ex = t => { const q = parser(lex(t, n), n), e = q.expr(0); q.rest(); return e; };
  if ((m = s.match(/^(?:declare\s+|define\s+)?(procedure|function|sub\s*procedure|subprocedure|subroutine|sub|def|module)\s+(\w+)\s*(?:\((.*)\))?/i))) return {k: 'def', n: m[2].toLowerCase(), ps: (m[3] || '').split(',').map(x => x.trim()).filter(Boolean).map(PARAM)};
  if (/^end\s*(procedure|function|sub|subroutine|subprocedure|proc|prog|module)\b/.test(L)) return {k: 'end', of: 'def'};
  if (/^end\s*if\b|^fi$/.test(L)) return {k: 'end', of: 'if'};
  if (/^(end\s*while|wend)\b/.test(L)) return {k: 'end', of: 'while'};
  if (/^(next|end\s*for)\b/.test(L)) return {k: 'end', of: 'for'};
  if (/^(end|stop|}|loop|end\s*loop|end\s*do)$/.test(L)) return {k: 'end', of: '?'};
  if ((m = s.match(/^(?:until|loop\s+until)\s+(.+)$/i))) return {k: 'until', c: ex(m[1])};
  if (/^(repeat|do)\s*:?$/.test(L)) return {k: 'repeat', o: L.slice(0, 2)};
  if (/^(begin|start|algorithm\b.*|start\s*(function|proc|prog|sub)\w*|{)$/.test(L) || /^algorithm\b/.test(L)) return null;
  if (/^(else|otherwise)\s*:?$/.test(L)) return {k: 'else'};
  if ((m = s.match(/^(?:else\s*if|elif|elsif)\s*(.+)$/i))) { const [c, t] = then(m[1], n); return {k: 'elif', c, t}; }
  if ((m = s.match(/^else\s+(.+)$/i))) return {k: 'else', t: read(m[1], n)};
  if ((m = s.match(/^if\b\s*(.+)$/i))) { const [c, t, e] = then(m[1], n); return {k: 'if', c, t, e}; }
  if ((m = s.match(/^(?:loop\s+)?while\b\s*(.+?)\s*(?:\bdo\b)?\s*:?$/i))) return {k: 'while', c: ex(m[1])};
  if ((m = s.match(/^for\s+each\s+(\w+)\s+in\s+(.+?)\s*(?:\bdo\b)?\s*:?$/i))) return {k: 'each', v: m[1].toLowerCase(), a: ex(m[2])};
  if ((m = s.match(/^for\s+(\w+)\s*(?:=|from|in)?\s*(.+?)\s+(down\s*to|to)\s+(.+?)(?:\s+step\s+(.+?))?\s*(?:\bdo\b)?\s*:?$/i))) return {k: 'for', v: m[1].toLowerCase(), a: ex(m[2].replace(/^from\s+/i, '')), b: ex(m[4]), s: m[5] ? ex(m[5]) : {k: 'lit', v: /^down/i.test(m[3]) ? -1 : 1}};
  if ((m = s.match(/^for\s+(\w+)\s+in\s+range\s*\((.+)\)\s*:?$/i))) { const q = parser(lex('[' + m[2] + ']', n), n).expr(0).items; return {k: 'for', v: m[1].toLowerCase(), a: q[1] ? q[0] : {k: 'lit', v: 0}, b: {k: 'bin', o: '-', a: q[1] || q[0], b: {k: 'lit', v: 1}}, s: q[2] || {k: 'lit', v: 1}}; }
  if ((m = s.match(/^return\b\s*(.*)$/i))) return {k: 'return', e: m[1] ? ex(m[1]) : null};
  if (/^(break|exit(\s+(for|while|loop|do))?)$/.test(L)) return {k: 'break'};
  if ((m = s.match(/^(?:output|print|display|write|show|cout)\b\s*(.*)$/i))) { let t = m[1].trim(); const q = parser(lex(t, n), n), a = []; if (!q.done()) do a.push(q.expr(0)); while (q.sym(',')); q.rest(); return {k: 'out', a}; }
  if ((m = s.match(/^(?:input|read|get|enter)\b\s*(.+)$/i)) && !/^\(?\s*$/.test(m[1])) { let t = m[1].trim().replace(/^("[^"]*"|'[^']*')\s*,?\s*/, ''); if (!t) return null; const q = parser(lex(t, n), n), a = []; do a.push(q.expr(0)); while (q.sym(',')); q.rest(); return {k: 'in', a}; }
  if ((m = s.match(/^swap\b\s*\(?\s*(.+?)\s*(?:,|\band\b|\bwith\b)\s*([^,]+?)\s*$/i)) && !/^swap\s*\([^)]*,[^)]*,/i.test(s)) { let a = m[1], b = m[2]; if (/^swap\s*\(/i.test(s)) b = b.replace(/\)$/, ''); return {k: 'swap', a: ex(a), b: ex(b)}; }
  if ((m = s.match(/^(?:declare|dim|var|const|constant|set)\s+(\w+)\s*(\[[^\]]*\]|\([^)]*\))?\s*(?:as\b|is\b|:)\s*(.+)$/i)) && !/=/.test(m[3])) return {k: 'dec', n: m[1].toLowerCase(), arr: !!m[2] || /\[|array/i.test(m[3])};
  if (new RegExp(`^\\w+(\\s*\\[[^\\]]*\\])?(\\s*,\\s*\\w+(\\s*\\[[^\\]]*\\])?)*\\s*(is|as|:)\\s*(an?\\s+)?${T0}`, 'i').test(s)) return {k: 'dec', n: s.match(/^\w+/)[0].toLowerCase(), arr: /\[|array/i.test(s)};
  if ((m = s.match(/^(?:declare|dim|var)\s+([\w\s,\[\]()-]+)$/i))) return {k: 'dec', n: m[1].match(/\w+/)[0].toLowerCase(), arr: /[\[(]/.test(m[1])};
  s = s.replace(/^(?:set|let|declare|dim|var|const|constant|assign)\s+/i, '').replace(/^(\w+)\s+(?:as|is)\s+\w+\s*=/i, '$1 =');
  if ((m = s.match(/^call\s+(.+)$/i))) s = m[1];
  if ((m = s.match(/^(increment|decrement)\s+(.+?)(?:\s+by\s+(.+))?$/i))) { const l = ex(m[2]); return {k: 'set', l, e: {k: 'bin', o: /^i/i.test(m[1]) ? '+' : '-', a: l, b: m[3] ? ex(m[3]) : {k: 'lit', v: 1}}}; }
  if ((m = s.match(/^(.+?)\s*(\+\+|--)$/))) { const l = ex(m[1]); return {k: 'set', l, e: {k: 'bin', o: m[2][0], a: l, b: {k: 'lit', v: 1}}}; }
  if ((m = s.match(/^([^=<>]+?)\s*([+\-*\/])=\s*(.+)$/))) { const l = ex(m[1]); return {k: 'set', l, e: {k: 'bin', o: m[2], a: l, b: ex(m[3])}}; }
  if ((m = s.match(/^([^=<>"']+?)\s*(?:=|\bto\b)\s*(?!=)(.+)$/))) { const l = ex(m[1]); if (l.k === 'call' && l.args.length) { l.k = 'at'; l.a = {k: 'var', n: l.n}; l.i = l.args; } if (!['var', 'at', 'dot'].includes(l.k)) throw new CodeError(`Line ${n}: a value can’t be stored there.`); if (/^(user\s*)?input\s*(\(.*\))?$/i.test(m[2].trim())) return {k: 'in', a: [l]}; return {k: 'set', l, e: ex(m[2])}; }
  const e = ex(s); if (e.k === 'call' || e.k === 'method') return {k: 'do', e}; if (e.k === 'var' && !/\s/.test(s)) return {k: 'do', e: {k: 'call', n: e.n, raw: e.raw, args: []}};
  throw new CodeError(`Line ${n}: I don’t follow “${line.trim().slice(0, 40)}”.`);
}
function then(t, n) { // the condition, and anything after THEN on the same line
  let d = 0, q = null, at = -1; for (let i = 0; i < t.length; i++) { const c = t[i]; if (q) { if (c === q) q = null; continue; } if (c === '"' || c === "'") q = c; else if (/^\bthen\b/i.test(t.slice(i)) && !/\w/.test(t[i - 1] || ' ')) { at = i; break; } }
  const c = (at < 0 ? t : t.slice(0, at)).replace(/:\s*$/, ''), p = parser(lex(c, n), n), e = p.expr(0); p.rest();
  let r = at < 0 ? '' : t.slice(at + 4).trim(), el = null; const m = r.match(/^(.*?)\s+else\s+(?!if\b)(.+)$/i); if (m) { r = m[1]; el = m[2]; }
  return [e, r ? read(r, n) : null, el ? read(el, n) : null];
}
const OPEN = {if: 1, while: 1, for: 1, each: 1, repeat: 1, def: 1};
function build(lines) {
  const root = {body: []}, st = [root], top = () => st[st.length - 1];
  const push = x => (top().into || top().body).push(x);
  lines.forEach(({x, n}) => {
    x.line = n; const t = top();
    if (x.k === 'end' || x.k === 'until') {
      const w = x.k === 'until' ? 'repeat' : x.of;
      if (x.k === 'end' && w === '?') { if (st.length > 1) st.pop(); return; }
      const fits = b => b.k === w || (w === 'for' && b.k === 'each'); // a missing end inside is closed with it
      if (!st.some(fits)) { if (w === 'def') return; throw new CodeError(`Line ${n}: this ends ${w === 'repeat' ? 'a repeat' : w === 'if' ? 'an if' : `a ${w}`} that was never started.`); }
      if (!fits(t)) throw new CodeError(`Line ${n}: the ${t.k === 'each' ? 'for' : t.k} inside this has no end.`);
      if (x.k === 'until') t.c = x.c; st.pop(); return;
    }
    if (x.k === 'while' && t.k === 'repeat' && t.o === 'do' && !lines.some(y => y.n > n && y.x.k === 'end' && y.x.of === 'while' && !y.used && (y.used = true))) { t.c = {k: 'not', a: x.c}; st.pop(); return; }
    if (x.k === 'else' || x.k === 'elif') {
      if (t.k !== 'if') throw new CodeError(`Line ${n}: this else has no if.`);
      const b = {c: x.c || null, body: x.t ? [x.t] : []}; t.arms.push(b); t.into = b.body; return;
    }
    if (x.k === 'if') { const one = !!x.t, y = {...x, arms: [{c: x.c, body: x.t ? [x.t] : []}]}; if (x.e) y.arms.push({c: null, body: [x.e]}); y.into = y.arms[0].body; push(y); if (!one) st.push(y); else y.one = true; return; }
    if (OPEN[x.k]) { x.body = []; push(x); st.push(x); return; }
    push(x);
  });
  if (st.length > 1) { const t = top(); throw new CodeError(`The ${t.k === 'def' ? 'procedure' : t.k === 'each' ? 'for' : t.k} on line ${t.line} is never ended.`); }
  return root.body;
}
function parse(src) {
  const raw = tidy(src).replace(/\t/g, '  ').split('\n').map((s, i) => ({s: s.replace(/\{[^}]*\}|\/\/.*$/g, '').replace(/^(\s*)\d+[.:)]?\s+(?=\S)/, '$1'), n: i + 1})).filter(x => x.s.trim());
  if (!raw.length) throw new CodeError('There is no algorithm yet.');
  const lines = raw.map(({s, n}) => ({x: read(s, n), n, d: s.match(/^ */)[0].length})).filter(l => l.x);
  try { return build(lines.map(l => ({...l, x: {...l.x}}))); } catch (e) {
    // no end lines, but indented: use the indents
    if (!(e instanceof CodeError)) throw e;
    try { const out = [], st = []; lines.forEach(l => { if (l.x.k === 'end') return; while (st.length && l.d <= st[st.length - 1].d && !(l.d === st[st.length - 1].d && (l.x.k === 'else' || l.x.k === 'elif') && st[st.length - 1].k === 'if') && !(l.x.k === 'until' && l.d === st[st.length - 1].d)) { const b = st.pop(); out.push({x: {k: 'end', of: b.k === 'each' ? 'for' : b.k}, n: l.n}); } out.push({x: {...l.x}, n: l.n}); if (l.x.k === 'until') st.pop(); if (OPEN[l.x.k] && !(l.x.k === 'if' && l.x.t)) st.push({d: l.d, k: l.x.k}); }); while (st.length) out.push({x: {k: 'end', of: (k => k === 'each' ? 'for' : k)(st.pop().k)}, n: lines[lines.length - 1].n}); return build(out); } catch (e2) { throw e; }
  }
}
const same = (a, b) => typeof a === 'string' && typeof b === 'string' ? a.toLowerCase() === b.toLowerCase() : typeof a === 'boolean' || typeof b === 'boolean' ? String(a) === String(b).toLowerCase() : a === b || (typeof a === 'number' && typeof b === 'number' && Math.abs(a - b) < 1e-9);
// vars: what the question gives you. input: the values typed in
function runCode(body, vars, input, limit = 60000) {
  const G = new Map(Object.entries(JSON.parse(JSON.stringify(vars || {}))).map(([k, v]) => [k.toLowerCase(), v])), given = new Set(G.keys()), inp = (input || []).slice(), out = [], F = {}; let steps = 0, called = false, depth = 0;
  const hoist = b => b.forEach(x => { if (x.k === 'def') F[x.n] = x; }); hoist(body);
  const fail = m => { throw new CodeError((now ? `Line ${now}: ` : '') + m); }; let now = 0;
  const get = (n, S, raw) => { if (S && S.has(n)) return S.get(n); if (G.has(n)) return G.get(n); if (n in F) return call(n, [], S); fail(`${raw || n} has no value yet.`); };
  const put = (n, v, S) => { if (S && (S.has(n) || !G.has(n))) S.set(n, v); else G.set(n, v); };
  const num = (v, w) => { if (typeof v !== 'number') { if (typeof v === 'string' && v.trim() !== '' && !isNaN(+v)) return +v; fail(`${w || 'this'} needs a number, but it has ${v === undefined || v === null ? 'no value' : `“${v}”`}.`); } return v; };
  const cell = (e, S) => { let a = ev(e.a, S); const ix = e.i.map(x => ev(x, S)); for (let q = 0; q < ix.length - 1; q++) a = a && a[ix[q]]; return [a, ix[ix.length - 1]]; };
  function ev(e, S) {
    if (++steps > limit) throw new Stop('It never stopped.');
    switch (e.k) {
      case 'lit': return e.v;
      case 'var': return get(e.n, S, e.raw);
      case 'list': return e.items.map(x => ev(x, S));
      case 'neg': return -num(ev(e.a, S));
      case 'not': return !truth(ev(e.a, S));
      case 'dot': { const a = ev(e.a, S); if (/^(length|size|count)$/.test(e.n) && a && a.length != null) return a.length; if (a && typeof a === 'object') { const k = Object.keys(a).find(q => q.toLowerCase() === e.n); if (k) return a[k]; } return fail(`there is no ${e.n} here.`); }
      case 'method': { const a = ev(e.a, S); if (/^(length|size|len)$/.test(e.n)) return a.length; if (e.n === 'append' || e.n === 'push') { a.push(ev(e.args[0], S)); return null; } return fail(`I can’t run ${e.n}.`); }
      case 'at': { const [a, i] = cell(e, S); if (a == null || typeof a !== 'object' && typeof a !== 'string') fail('that is not an array.'); if (Array.isArray(a) || typeof a === 'string') { if (typeof i !== 'number' || i < 0 || i >= a.length || i % 1) fail(`index ${i} is outside the array.`); return a[i]; } const k = Object.keys(a).find(q => same(q, i)); return k == null ? fail(`there is no key ${i}.`) : a[k]; }
      case 'call': return call(e.n, e.args, S, e.raw);
      case 'bin': {
        const o = e.o; if (o === 'and') return truth(ev(e.a, S)) && truth(ev(e.b, S)); if (o === 'or') return truth(ev(e.a, S)) || truth(ev(e.b, S));
        const a = ev(e.a, S), b = ev(e.b, S);
        if (o === 'xor') return truth(a) !== truth(b); if (o === '=') return same(a, b); if (o === '<>') return !same(a, b);
        if (o === '&' || (o === '+' && (typeof a === 'string' || typeof b === 'string'))) return String(a) + String(b);
        if ('<><=>='.includes(o)) { let x = a, y = b; if (typeof x === 'string' && typeof y === 'string') { x = x.toLowerCase(); y = y.toLowerCase(); } else { x = num(x, 'the comparison'); y = num(y, 'the comparison'); } return o === '<' ? x < y : o === '>' ? x > y : o === '<=' ? x <= y : x >= y; }
        const x = num(a, 'the sum'), y = num(b, 'the sum'); if ((o === '/' || o === 'div' || o === 'mod') && y === 0) fail('it divides by zero.');
        return o === '+' ? x + y : o === '-' ? x - y : o === '*' ? x * y : o === '/' ? x / y : o === 'div' ? Math.floor(x / y) : o === 'mod' ? ((x % y) + y) % y : Math.pow(x, y);
      }
    }
  }
  const truth = v => { if (typeof v === 'boolean') return v; if (typeof v === 'string' && /^(true|false)$/i.test(v)) return /^t/i.test(v); return fail('a condition has to be true or false.'); };
  const LIB = {len: a => a.length, length: a => a.length, size: a => a.length, int: a => Math.trunc(+a), integer: a => Math.trunc(+a), floor: a => Math.floor(a), round: (a, d) => +(+a).toFixed(d || 0), sqrt: Math.sqrt, abs: Math.abs, str: String, string: String, real: Number, float: Number, max: Math.max, min: Math.min, upper: a => a.toUpperCase(), lower: a => a.toLowerCase(), ucase: a => a.toUpperCase(), lcase: a => a.toLowerCase(), asc: a => String(a).charCodeAt(0), ord: a => String(a).charCodeAt(0), chr: a => String.fromCharCode(a), char: a => String.fromCharCode(a), left: (s, n) => s.slice(0, n), right: (s, n) => s.slice(-n), mid: (s, a, n) => s.substr(a, n), substring: (s, a, b) => s.substr(a, b)};
  function call(n, args, S, raw) {
    const f = F[n];
    if (!f) { const a = S && S.has(n) ? S.get(n) : G.get(n); if (a != null && typeof a === 'object') return ev({k: 'at', a: {k: 'var', n}, i: args}, S); if (n in LIB) return LIB[n](...args.map(x => ev(x, S))); return fail(`there is no procedure or variable called ${raw || n}.`); }
    if (args.length !== f.ps.length) fail(`${raw || n} has ${f.ps.length} parameter${f.ps.length === 1 ? '' : 's'} but is given ${args.length}.`);
    if (++depth > 400) throw new Stop('The recursion never stopped.');
    const L = new Map(); f.ps.forEach((p, i) => L.set(p.n, ev(args[i], S))); called = true; let r = null;
    const back = now; try { block(f.body, L); } catch (e) { if (!e.ret) throw e; r = e.v; } now = back; depth--;
    f.ps.forEach((p, i) => { if (p.by && ['var', 'at', 'dot'].includes(args[i].k)) store(args[i], L.get(p.n), S); }); return r;
  }
  function store(l, v, S) {
    if (l.k === 'var') return put(l.n, v, S);
    if (l.k === 'dot') { const a = ev(l.a, S), k = Object.keys(a).find(q => q.toLowerCase() === l.n) || l.n; a[k] = v; return; }
    const [a, i] = cell(l, S); if (a == null || typeof a !== 'object') fail('that is not an array.');
    if (Array.isArray(a)) { if (typeof i !== 'number' || i < 0 || i % 1 || (i >= a.length && !a.open)) fail(`index ${i} is outside the array.`); a[i] = v; } else a[Object.keys(a).find(q => same(q, i)) || i] = v;
  }
  function block(b, S) { for (const x of b) one(x, S); }
  function one(x, S) {
    now = x.line || now; if (++steps > limit) throw new Stop('It never stopped.');
    const loop = f => { try { f(); } catch (e) { if (!e.brk) throw e; } };
    switch (x.k) {
      case 'def': return;
      case 'dec': if (x.arr && !(S && S.has(x.n)) && !G.has(x.n)) { const a = []; a.open = true; put(x.n, a, S); } else if (S && !S.has(x.n) && !given.has(x.n)) S.set(x.n, undefined); return;
      case 'set': return store(x.l, ev(x.e, S), S);
      case 'swap': { const a = ev(x.a, S), b = ev(x.b, S); store(x.a, b, S); store(x.b, a, S); return; }
      case 'in': return x.a.forEach(l => { if (inp.length) return store(l, inp.shift(), S); if (l.k === 'var' && given.has(l.n)) return; throw new Stop('It wanted another input.'); });
      case 'out': return void out.push(x.a.map(e => { const v = ev(e, S); return typeof v === 'number' ? String(+v.toFixed(6)) : Array.isArray(v) ? v.join(', ') : String(v); }).join(' '));
      case 'do': return void ev(x.e, S);
      case 'return': throw {ret: true, v: x.e ? ev(x.e, S) : null};
      case 'break': throw {brk: true};
      case 'if': for (const a of x.arms) if (!a.c || truth(ev(a.c, S))) return block(a.body, S); return;
      case 'while': return loop(() => { while (truth(ev(x.c, S))) block(x.body, S); });
      case 'repeat': return loop(() => { do block(x.body, S); while (!x.c || !truth(ev(x.c, S))); });
      case 'each': return loop(() => { for (const v of ev(x.a, S)) { put(x.v, v, S); block(x.body, S); } });
      case 'for': return loop(() => { const b = num(ev(x.b, S), 'the end of the loop'), s = num(ev(x.s, S)); if (!s) fail('the step is 0.'); let i = num(ev(x.a, S), 'the start of the loop'); put(x.v, i, S); while (s > 0 ? i <= b : i >= b) { block(x.body, S); i = num(get(x.v, S)) + s; put(x.v, i, S); } });
    }
  }
  try { block(body, null); } catch (e) { if (!e.ret) throw e; if (e.v != null) out.push(String(e.v)); }
  // only a procedure was written, so call it with what the question gives
  const names = Object.keys(F);
  if (names.length && !called && body.every(x => ['def', 'dec', 'set'].includes(x.k))) {
    const f = F[names[names.length - 1]], arr = [...G.entries()].filter(([, v]) => Array.isArray(v)), a0 = arr[0], N = G.has('n') ? G.get('n') : a0 ? a0[1].length : 0;
    const val = p => { const q = p.n; if (G.has(q)) return {k: 'var', n: q}; if (/arr|list|data|items/.test(q) && a0) return {k: 'var', n: a0[0]}; if (/^(lo|low\w*|start\w*|left\w*|first\w*|begin\w*|l|min\w*|lb|bottom)$/.test(q)) return {k: 'lit', v: 0}; if (/^(hi|high\w*|end\w*|right\w*|last\w*|r|h|max\w*|ub|top)$/.test(q)) return {k: 'lit', v: N - 1}; if (/^(n|size|len\w*|count)$/.test(q)) return {k: 'lit', v: N}; const w = [...G.entries()].find(([k, v]) => !Array.isArray(v) && k !== 'n'); return w ? {k: 'var', n: w[0]} : {k: 'lit', v: 0}; };
    now = 0; const r = call(f.n, f.ps.map(val), null); if (r != null) out.push(Array.isArray(r) ? r.join(', ') : String(r)); if (Array.isArray(r) && a0) G.set(a0[0], r);
  }
  return {out, vars: G};
}
const numsIn = o => (o.join('\n').match(/-?\d+(\.\d+)?/g) || []).map(Number);
// tests: [{vars, in, then: {name: value after}, nums: [numbers output, in order], says: 'pattern', quiet: true for no output, show: what to put in the table}]
function checkCode(src, tests) {
  let body; try { body = parse(src); } catch (e) { if (e instanceof CodeError) return {ok: false, err: e.message}; throw e; }
  const r = tests.map(t => {
    try {
      const x = runCode(body, t.vars, t.in), left = {}; let ok = true;
      Object.entries(t.then || {}).forEach(([k, v]) => { left[k] = x.vars.get(k.toLowerCase()); const w = left[k]; ok = ok && (Array.isArray(v) ? Array.isArray(w) && v.every((q, i) => q === null || same(q, w[i])) : same(v, w)); });
      if (t.nums) { const got = numsIn(x.out); let i = 0; got.forEach(g => { if (i < t.nums.length && Math.abs(g - t.nums[i]) < .006) i++; }); ok = ok && i === t.nums.length && (!t.only || got.length === t.nums.length); }
      if (t.says) ok = ok && new RegExp(t.says, 'i').test(x.out.join('\n'));
      if (t.never) ok = ok && !new RegExp(t.never, 'i').test(x.out.join('\n'));
      if (t.quiet) ok = ok && !x.out.length;
      return {t, ok, out: x.out, left};
    } catch (e) { if (e instanceof CodeError || e instanceof Stop || e.brk) return {t, ok: false, out: [], left: {}, err: e.message || 'It left a loop that it was not in.'}; throw e; }
  });
  return {ok: r.every(x => x.ok), r};
}

/* ---------- Boolean algebra ---------- */
function boolLex(s) {
  const out = []; let i = 0; s = s.replace(/\u0305|\u0304/g, "'").normalize('NFC').replace(/[ĀĒĪŌŪ]/g, m => m.normalize('NFD')[0] + "'").replace(/[·•∙⋅×*∧^&]/g, '.').replace(/[∨|]/g, '+').replace(/[¬!~]/g, ' not ').replace(/⊕/g, ' xor ').replace(/[’`]/g, "'").replace(/[\[{]/g, '(').replace(/[\]}]/g, ')');
  while (i < s.length) {
    const r = s.slice(i); let m;
    if ((m = r.match(/^\s+/))) { i += m[0].length; continue; }
    if ((m = r.match(/^(not|and|or|xor)(?![a-z])/i)) || (m = r.match(/^(not)(?=[a-z]\b)/i))) { out.push({not: '!', and: '.', or: '+', xor: 'x'}[m[1].toLowerCase()]); i += m[0].length; continue; }
    if ((m = r.match(/^[A-Za-z]{3,}/))) { if (/^[A-Z]+$/.test(m[0]) && !/^(LAW|THE|USE|USING|RULE|DEMORGAN)/.test(m[0])) { [...m[0]].forEach(c => out.push(c)); i += m[0].length; continue; } break; } // the name of a law
    if ((m = r.match(/^[A-Za-z01().+']/))) { out.push(m[0].toUpperCase()); i++; continue; }
    break;
  }
  return out;
}
// the tree of an expression, or null when it can't be read
function boolParse(s) {
  let t = boolLex(s); while (t.length) { const r = tryBool(t); if (r) return r; if (t.length && /[.+x!(]/.test(t[t.length - 1])) t = t.slice(0, -1); else return null; } return null;
}
function tryBool(t) {
  let p = 0; const is = v => t[p] === v, starts = () => t[p] && /^[A-Z01(!]$/.test(t[p]) && t[p] !== 'x';
  const or = () => { let a = xor(); while (a && is('+')) { p++; const b = xor(); a = b && {o: '+', a, b}; } return a; };
  const xor = () => { let a = and(); while (a && is('x')) { p++; const b = and(); a = b && {o: 'x', a, b}; } return a; };
  const and = () => { let a = not(); while (a && (is('.') || starts())) { if (is('.')) p++; const b = not(); a = b && {o: '.', a, b}; } return a; };
  const not = () => { if (is('!')) { p++; const a = not(); return a && {o: '!', a}; } let a; if (is('(')) { p++; a = or(); if (!a || !is(')')) return null; p++; } else if (t[p] && /^[A-Z01]$/.test(t[p])) { a = {v: t[p]}; p++; } else return null; while (is("'")) { p++; a = {o: '!', a}; } return a; };
  const e = or(); return e && p === t.length ? e : null;
}
const val = (e, m) => e.v ? (e.v === '0' ? false : e.v === '1' ? true : m[e.v]) : e.o === '!' ? !val(e.a, m) : e.o === '.' ? val(e.a, m) && val(e.b, m) : e.o === '+' ? val(e.a, m) || val(e.b, m) : val(e.a, m) !== val(e.b, m);
const names = e => e.v ? (/[A-Z]/.test(e.v) ? [e.v] : []) : [...names(e.a), ...(e.b ? names(e.b) : [])];
const size = e => e.v ? 1 : size(e.a) + (e.b ? size(e.b) : 0);
const text = e => e.v || (e.o === '!' ? `!${text(e.a)}` : `(${[text(e.a), text(e.b)].sort().join(e.o)})`);
function boolSame(a, b) { const v = [...new Set([...names(a), ...names(b)])]; for (let i = 0; i < 1 << v.length; i++) { const m = {}; v.forEach((n, k) => { m[n] = !!(i >> k & 1); }); if (val(a, m) !== val(b, m)) return false; } return true; }
// Every line has to equal the expression you were given. The last one has to be as short as the answer.
function checkBool(src, from, answer, total) {
  const F = boolParse(from), A = boolParse(answer), lines = src.split(/\n|=/).map(s => s.trim()).filter(Boolean).map(s => ({s, e: boolParse(s)}));
  const read = lines.filter(l => l.e); read.forEach(l => { l.ok = boolSame(l.e, F); });
  const bad = read.find(l => !l.ok), last = read[read.length - 1], done = !!last && last.ok && size(last.e) <= size(A);
  const good = []; let prev = text(F); for (const l of read) { if (!l.ok) break; const t = text(l.e); if (t !== prev) good.push(l); prev = t; }
  const got = done ? (bad ? total - 1 : total) : Math.min(total - 1, good.length);
  return {got, done, bad, lines, steps: good.length, unread: lines.filter(l => !l.e)};
}
Object.assign(E, {parseCode: parse, runCode, checkCode, CodeError, boolParse, boolSame, checkBool, boolSize: size});
if (typeof module !== 'undefined') module.exports = E;
})();
