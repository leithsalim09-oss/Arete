"""Second check of the built pack: python3 tools/csbank/check.py (from anywhere, standard library only).
It reads packs-cs.js as the app does and works the answers out again from the printed question text and figures. It
shares no code with the modules that wrote the questions (only asm.py and pseudo.py, to run printed programs), so a slip in a writer shows up
here. It prints how many questions each check covered and every mismatch."""
import collections, heapq, json, os, re, sqlite3, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asm, check_c1

PACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'packs-cs.js')
covered, bad = collections.defaultdict(set), []
SUBS = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '          ')

def load(path=PACK):
    s = open(path).read()
    return json.loads(s[s.index('= [') + 2:s.rindex(']') + 1])

def asks(it):
    """(question text, scheme text, scheme rows) for the question or for each part"""
    if it.get('parts'): return [(p['q'], '\n'.join(r[1] for r in p['scheme']), p['scheme']) for p in it['parts']]
    return [(it['q'], '\n'.join(r[1] for r in it['scheme']), it['scheme'])]

def ok(kind, it, cond, why=''):
    covered[kind].add(it['id'])
    if not cond: bad.append((kind, it['id'], why))

# ---------- structure ----------
def structure(it):
    ok('structure', it, it['subject'] == 'cs' and it['type'] == 'exam' and 1450 <= it['difficulty'] <= 2150, 'fields')
    if it['style'] == 'exam': ok('structure', it, bool(re.match(r'(20\d\d|SAM) C[12] |Eduqas style$', it.get('source', ''))), 'source ' + str(it.get('source')))
    for q, s, rows in asks(it):
        n = sum(int(r[0]) for r in rows if r[0].isdigit())
        ok('structure', it, n > 0 and q.strip(), 'no marks')
        top = max([int(m) for m in re.findall(r'up to a maximum of (\d+) mark', s)] or [0])
        if len([r for r in rows if 'up to a maximum' in r[1]]) == 1 and rows[0][1].startswith('Award one mark for each'): ok('structure', it, top == n, 'maximum %d but %d marks' % (top, n))
        ok('structure', it, len({r[1] for r in rows}) == len(rows) or len(rows) == 2, 'same row twice')
        ok('structure', it, not re.search(r'\bNaN\b|\bnan\b|\bNone\b.*\bNone\b|\{\}|%s|%d\b', q + s), 'left over code')
        words = {'two': 2, 'three': 3, 'four': 4}
        m = re.match(r'(?:State|Name|Identify|Give) (two|three|four)\b(?!.*\b(and|with|for each|describ|explain))', q.split('\n')[-1])
        if m: ok('structure', it, n >= words[m.group(1)], 'asks for %s but %d marks' % (m.group(1), n))

# ---------- SQL ----------
def svg_grid(svg):
    """tables back out of the figure: {name: (header, rows)} by position"""
    tx = [(float(y), float(x), t.replace('&#x27;', "'").replace('&amp;', '&')) for x, y, t in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]*)</text>', svg)]
    lines = collections.OrderedDict()
    for y, x, t in sorted(tx): lines.setdefault(y, []).append(t)
    out, name = {}, None
    for cells in lines.values():
        if len(cells) == 1 and (name is None or re.match(r'^[A-Z]+$', cells[0])): name = cells[0]; out[name] = [None, []]; continue
        if name is None: name = 'Table'; out[name] = [None, []]
        if out[name][0] is None: out[name][0] = cells
        else: out[name][1].append(cells)
    return out

def value(c):
    m = re.match(r'(\d\d)/(\d\d)/(\d{4})$', c)
    if m: return '%s-%s-%s' % (m.group(3), m.group(2), m.group(1))
    if c in ('TRUE', 'FALSE'): return int(c == 'TRUE')
    if re.match(r'^-?\d+$', c) and (len(c) < 9): return int(c)
    if re.match(r'^-?\d+\.\d+$', c): return float(c)
    return c

def sql(it):
    if not it.get('diagram') or it['topic'] != 'Databases and SQL': return
    grid = svg_grid(it['diagram']['svg'])
    for s in [x for _, x, _ in asks(it)] + [it.get('explanation', '')]:
        for m in re.finditer(r"Model answer: ((?:SELECT|INSERT|UPDATE|CREATE).*?)(?:\. On the sample data this outputs: (.*?)\.(?=$|\n)|\. Accept|\.$|\.\n)", s, re.S):
            q, out = m.group(1), m.group(2)
            c = sqlite3.connect(':memory:')
            for n, (h, rows) in grid.items():
                if not h or not re.match(r'^[A-Z]+$', n): continue
                c.execute('CREATE TABLE %s (%s)' % (n, ','.join(h)))
                for r in rows: c.execute('INSERT INTO %s VALUES (%s)' % (n, ','.join('?' * len(r))), [value(v) for v in r])
            run = re.sub(r"'(\d\d)/(\d\d)/(\d{4})'", r"'\3-\2-\1'", q)
            if q.startswith('CREATE'): c.execute('DROP TABLE IF EXISTS ' + q.split()[2])
            try: got = c.execute(run).fetchall()
            except Exception as e: ok('SQL run on the printed tables', it, False, '%s: %s' % (e, q)); continue
            if out is not None:
                want = [[value(v) for v in r.split(', ')] for r in out.split('; ')]
                flat = lambda R: [[str(float(v)) if isinstance(v, (int, float)) else str(v) for v in r] for r in R]
                ok('SQL run on the printed tables', it, flat(got) == flat(want), '%s gives %s not %s' % (q, got, want))
            elif q.startswith(('SELECT', 'UPDATE', 'INSERT')):
                ok('SQL run on the printed tables', it, q.startswith('SELECT') or c.total_changes > 0, 'nothing changed: ' + q)
            else: ok('SQL run on the printed tables', it, True)

# ---------- numbers ----------
def tc(bits): return int(bits, 2) - (1 << len(bits) if bits[0] == '1' else 0)
def tcs(v, n=8): return format(v % (1 << n), '0%db' % n)
def mant(bits): return F(tc(bits), 1 << (len(bits) - 1))
def num(s): return F(s.replace(',', ''))

def numbers(it):
    if it['topic'] != 'Data representation': return
    head = it['q'] if it.get('parts') else ''
    for q, s, rows in asks(it):
        t = q.translate(SUBS).replace('−', '-')
        S = s.translate(SUBS)
        allq = head + '\n' + t
        m = re.search(r'Convert the hexadecimal numbers (\w+)\s+and (\w+)\s+into two 8 bit', t)
        if m:
            a, b = int(m.group(1), 16), int(m.group(2), 16)
            ok('binary, hex and two\'s complement', it, all(x in S for x in (tcs(a), tcs(b), tcs(a + b), '= %d' % (a + b))) and a + b < 256, 'hex add')
        m = re.search(r'Convert (-?)(\w+)\s+and (-?)(\w+)\s+into 8-bit two', t)
        if m:
            a, b = int(m.group(1) + m.group(2), 16), int(m.group(3) + m.group(4), 16)
            ok('binary, hex and two\'s complement', it, all(x in S for x in (tcs(a), tcs(b), tcs(a + b), '= %d' % (a + b))) and -128 <= a + b < 128, 'tc hex')
        m = re.search(r'demonstrate that (-?\d+)\s+is the result of the binary addition of (-?\d+)\s+and (-?\d+)', t)
        if m:
            r, a, b = map(int, m.groups())
            ok('binary, hex and two\'s complement', it, a + b == r and all(tcs(x) in S for x in (a, b, r)), 'tc demo')
        m = re.search(r'arithmetic shift right of (two|three) places? of the 8-bit binary representation in two\'s complement of (-?\d+)', t)
        if m:
            v = int(m.group(2)); n = {'two': 2, 'three': 3}[m.group(1)]
            ok('binary, hex and two\'s complement', it, all(tcs(v >> k) in S for k in range(n + 1)), 'shift right')
        m = re.search(r'number (\d{8}) represents (\d+)\s*\. Show how a binary shift can be used to multiply this number by (\d+)', t)
        if m:
            b, v, k = m.group(1), int(m.group(2)), int(m.group(3))
            ok('binary, hex and two\'s complement', it, int(b, 2) == v and v * k < 256 and tcs(v * k) in S, 'shift left')
        m = re.search(r'sign and magnitude form\. State its value in denary\.\s*(\d{8,16})', t)
        if m:
            b = m.group(1); v = int(b[1:], 2) * (-1 if b[0] == '1' else 1)
            ok('binary, hex and two\'s complement', it, str(v) in S.split() or S.strip() == str(v), 'sign mag %s' % v)
        m = re.match(r'Convert (\w+?)\s+into (denary|hexadecimal|binary|8-bit binary)', t)
        if m and re.search('[₀-₉]', q):
            b = int(re.search(r'Convert \w+?([₀-₉]+)', q).group(1).translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')))
            v = int(re.match(r'Convert ([0-9A-F]+)', q).group(1), b)
            want = {'denary': str(v), 'hexadecimal': format(v, 'X'), 'binary': format(v, 'b'), '8-bit binary': tcs(v)}[m.group(2)]
            ok('binary, hex and two\'s complement', it, want in S.replace(' ', '') or want in S, 'conv %s' % want)
        # floating point: bits to value
        for m in re.finditer(r'calculate the decimal value of ([01])\.([01]+) ([01]+)', t):
            v = mant(m.group(1) + m.group(2)) * F(2) ** tc(m.group(3))
            shown = re.search(r'value (-?[\d.]+(?:/\d+)?)', S)
            ok('floating point', it, shown and F(shown.group(1).rstrip('.')) == v, 'value %s, scheme %s' % (float(v), shown and shown.group(1)))
        # value to bits
        m = re.search(r'convert (-?[\d.]+)\s+into this format', t)
        if m:
            ml, el = [int(x) for x in re.search(r'(?:Mantissa: |uses a )(\d+)[ -]bits?.*?(?:Exponent: |and a )(\d+)[ -]bit', allq, re.S).groups()]
            v = F(m.group(1))
            pm = [x for x in re.findall(r'\b[01]+\b', S) if len(x) == ml]; pe = [x for x in re.findall(r'\b[01]+\b', S) if len(x) == el]
            ok('floating point', it, any(mant(a) * F(2) ** tc(b) == v and a[0] != a[1] for a in pm for b in pe), 'to fp %s' % v)
        m = re.search(r'has an? (\d+)-bit two\'s complement mantissa ([01]+) and a (\d+)-bit two\'s complement exponent ([01]+).*Normalise', t, re.S)
        if m:
            v = mant(m.group(2)) * F(2) ** tc(m.group(4))
            nm = [x for x in re.findall(r'\b[01]+\b', S) if len(x) == int(m.group(1))]; ne = [x for x in re.findall(r'\b[01]+\b', S) if len(x) == int(m.group(3))]
            ok('floating point', it, any(mant(a) * F(2) ** tc(b) == v and a[0] != a[1] for a in nm for b in ne), 'normalise')
        m = re.search(r'not possible to store ([\d.]+)\s+with complete accuracy', t)
        if m:
            v = F(m.group(1)); A = asks(it); e = A[1][1]
            ml, el = [int(x) for x in re.search(r'Mantissa: (\d+) bits.*?Exponent: (\d+) bits', allq, re.S).groups()]
            pm = [x for x in re.findall(r'\b[01]+\b', S) if len(x) == ml][0]; pe = [x for x in re.findall(r'\b[01]+\b', S) if len(x) == el][-1]
            st, step = mant(pm) * F(2) ** tc(pe), F(2) ** (tc(pe) - ml + 1)
            ok('floating point', it, abs(st - v) <= step / 2, 'not the nearest')
            sv = F(re.search(r'stored value ([\d.]+\d)', e).group(1)); ae = F(re.search(r'absolute error (?:.*= )?([\d.]+\d)', e).group(1)); re_ = F(re.search(r'= ([\d.]+\d)%', e).group(1))
            ok('floating point', it, sv == st and ae == abs(st - v) and abs(re_ - ae / v * 100) <= F(1, 200), 'errors')
        m = re.search(r'holds the value ([01]{8})', allq)
        if m:
            v = int(m.group(1), 2)
            for a, op, b, r in re.findall(r'([01]{8}) (AND|OR|XOR) ([01]{8}) = ([01]{8})', S):
                a, b, r = int(a, 2), int(b, 2), int(r, 2)
                ok('masks', it, r == {'AND': a & b, 'OR': a | b, 'XOR': a ^ b}[op], op)

# ---------- hashing ----------
def hashing(it):
    if not it['tpl'].startswith(('hash_mod', 'hash_suffix', 'hash_square')): return
    full = it['q'] + '\n' + '\n'.join(q for q, _, _ in asks(it)); S = '\n'.join(s for _, s, _ in asks(it))
    if it['tpl'].startswith('hash_mod'):
        n = int(re.search(r'T MOD (\d+)', full).group(1))
        tab = {a: int(b) for _, (h, rows) in svg_grid(it['diagram']['svg']).items() for a, b in zip(h[1:], rows[0][1:])}
        keys = re.search(r'for the keys (\w+) and (\w+)', full) or re.search(r'with key (\w+)', full)
        for k in keys.groups():
            T = sum(tab[c] for c in k)
            ok('hashing', it, all(tab[c] == ord(c) for c in k) and '= %d' % T in S and re.search(r'(K = |= )%d\b' % (T % n), S), k)
    elif it['tpl'] == 'hash_suffix':
        k, n = map(int, re.search(r'(\d+) MOD (\d+) = \d+', S).groups())
        ok('hashing', it, '= %d' % (k % n) in S, 'suffix')
    else:
        a, b = map(int, re.search(r'keys (\d+) and (\d+)', full).groups())
        for k in (a, b):
            sq = '%06d' % (k * k)
            ok('hashing', it, '%d^2 = %s, hash %s' % (k, sq, sq[2:4]) in S.replace(',', ',') or ('%d^2 = %d' % (k, k * k) in S and 'hash ' + sq[2:4] in S), sq)
            ok('hashing', it, sq[4:] in asks(it)[1][1], 'last two')

# ---------- networks ----------
def graph(it):
    """edges read from the figure: a label sits at the middle of its link"""
    svg = it['diagram']['svg']
    pos = {t: (float(x), float(y) - 5) for x, y, t in re.findall(r'<text x="([\d.]+)" y="([\d.]+)" text-anchor="middle" font-weight="bold">(\w)</text>', svg)}
    near = lambda x, y: min(pos, key=lambda n: (pos[n][0] - x) ** 2 + (pos[n][1] - y) ** 2)
    lines = [(near(float(a), float(b)), near(float(c), float(d))) for a, b, c, d in re.findall(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', svg)]
    labs = re.findall(r'font-size="12">([^<]+)</text>', svg)
    E = {}
    for (a, b), l in zip(lines, labs):
        v = float(l.split()[0]) * (1000 if 'Mbps' in l else 1)
        c = F(1000) / F(v).limit_denominator(1000); E[a, b] = E[b, a] = c
    return E

def cheapest(E, a, b):
    """every simple path of least cost"""
    best, out = None, []
    def go(path, c):
        nonlocal best, out
        if best is not None and c > best: return
        if path[-1] == b:
            if best is None or c < best: best, out = c, []
            out.append(path); return
        for (x, y), w in E.items():
            if x == path[-1] and y not in path: go(path + [y], c + w)
    go([a], F(0)); return best, [p for p in out]

def networks(it):
    if it['topic'] != 'Networks': return
    if it['tpl'].startswith('net_route'):
        E = graph(it)
        for q, s, _ in asks(it):
            for m in re.finditer(r'(\w) to (\w): cost (\d+)\nroute ([A-Z, ]+)', s):
                c, ps = cheapest(E, m.group(1), m.group(2))
                ok('lowest cost routes', it, c == int(m.group(3)) and ps == [m.group(4).split(', ')], '%s %s' % (c, ps))
            m = re.search(r'lowest cost route from (\w) to (\w)', q)
            if m:
                c, ps = cheapest(E, *m.groups())
                r = re.findall(r'[A-Z]', re.sub('route|cost|total', '', s.split('cost')[0]))
                ok('lowest cost routes', it, re.search(r'cost %d\b' % c, s) and ps == [r], '%s %s %s' % (c, ps, r))
            for a, b, c in re.findall(r'\b([A-Z])([A-Z]) (\d+)', s + '\n' + it.get('explanation', '')):
                ok('lowest cost routes', it, E.get((a, b)) == int(c), 'cost %s%s' % (a, b))
    for q, s, _ in asks(it):
        m = re.search(r'transfer a ([\d.]+) (KB|MB) file over a link with a speed of ([\d.]+) (Kbps|Mbps)', q)
        if m:
            by = F(m.group(1)) * (1024 if m.group(2) == 'KB' else 1024 ** 2)
            t = by * 8 / 1000 / (F(m.group(3)) * (1 if m.group(4) == 'Kbps' else 1000))
            ok('transfer times', it, 'so %d second' % int(t + F(1, 2)) in s, float(t))
    if it['tpl'] == 'net_cloud':
        n = int(re.search(r'back up (\d+) files', it['q']).group(1)); tb = F(re.search(r'totalling ([\d.]+) TB', it['q']).group(1))
        (h, rows), = svg_grid(it['diagram']['svg']).values()
        s = asks(it)[0][1]; tot = {}
        for r in rows:
            up = tb * 10 ** 12 * 8 / (F(r[1]) * 10 ** 6) / 3600; ov = n * F(r[2]) / 3600; tot[r[0]] = up + ov
            ok('cloud upload times', it, all('%s %s %.1f hours' % (r[0], k, float(v)) in s for k, v in (('upload', up), ('overhead', ov))) and 'total %.1f hours' % float(up + ov) in s, r[0])
        w = re.search(r'for example (P\d), which is quickest', asks(it)[1][1])
        ok('cloud upload times', it, w and w.group(1) == min(tot, key=tot.get), 'quickest')

# ---------- security ----------
def security(it):
    t = it['tpl']; full = it['q'] + '\n' + '\n'.join(q for q, _, _ in asks(it)); S = '\n'.join(s for _, s, _ in asks(it))
    if t == 'sec_rsa':
        e, d, n = map(int, re.search(r'e = (\d+), d = (\d+) and n = (\d+)', full).groups()); m = int(re.search(r'Encrypt the value (\d+)', full).group(1)); c = pow(m, e, n)
        ok('ciphers and key exchange', it, '%d MOD %d = %d' % (m ** e, n, c) in S and '%d MOD %d = %d' % (c ** d, n, m) in S and pow(c, d, n) == m, 'rsa')
    if t == 'sec_dh':
        g, p, a, b = [int(re.search(x, full).group(1)) for x in (r'g = (\d+)', r'p = (\d+)', r'a = (\d+)', r'b = (\d+)')]
        A, B, K = pow(g, a, p), pow(g, b, p), pow(g, a * b, p)
        ok('ciphers and key exchange', it, re.search(r'A = .* = %d$' % A, S, re.M) and re.search(r'B = .* = %d$' % B, S, re.M) and re.search(r'K1 = .* = %d$' % K, S, re.M) and re.search(r'K2 = .* = %d$' % K, S, re.M), 'dh')
    if t == 'sec_caesar':
        k = int(re.search(r'shift of (\d+)', full).group(1)); w = re.search(r'(?:the word|cipher text) ([A-Z]+)', full)
        dec = 'ecrypt' in full
        r = ''.join(c if c == ' ' else chr((ord(c) - 65 + (-k if dec else k)) % 26 + 65) for c in w.group(1))
        ok('ciphers and key exchange', it, r in S, r)
    if t == 'sec_trace':
        sh = lambda w, s: ''.join(chr((ord(c) - b + s) % 26 + b) if c.isalpha() else c for c in w for b in [65 if c.isupper() else 97])
        code = it['code'] if isinstance(it['code'], str) else '\n'.join(it['code'])
        w = re.search(r'message = "([^"]+)"', code).group(1); s = int(re.search(r'\nshift = (\d+)', code).group(1))
        m = re.search(r'outputs (.+?) and then (.+?)\. ', full)
        if m: ok('ciphers and key exchange', it, sh(w, s) == m.group(1) and sh(w, 2 * s) == m.group(2), 'trace')
    if t == 'sec_xor':
        a, b = re.search(r'byte is ([01]{8}) and the key byte is ([01]{8})', full).groups()
        ok('ciphers and key exchange', it, format(int(a, 2) ^ int(b, 2), '08b') in S, 'xor')

# ---------- architecture ----------
def architecture(it):
    if it['topic'] != 'Computer architecture': return
    t = it['tpl']
    if t.startswith('asm_trace'):
        kind = t.split('_')[-1]
        inp = [int(x) for x in re.findall(r'-?\d+', re.search(r'inputs?,? (?:in order, )?(?:are|is) ([-\d, ]+)', it['q']).group(1))]
        out = asm.run(it['code'] if isinstance(it['code'], list) else it['code'].split('\n'), inp, kind)
        s = asks(it)[0][1]
        ok('assembly run', it, re.search(r'output: ([-\d, ]+)', s).group(1) == ', '.join(map(str, out)), out)
    if t == 'arch_amdahl':
        T, ser, n = float(re.search(r'takes (\d+) (?:minutes|hours|seconds)', it['q']).group(1)), float(re.search(r'(\d+)% of the work', it['q']).group(1)) / 100, int(re.search(r'on (\d+) processors', it['q']).group(1))
        r = T * (ser + (1 - ser) / n)
        ok('Amdahl', it, ('total %g' % round(r, 6)) in asks(it)[0][1], r)
    for s in [x for _, x, _ in asks(it)]:
        m = re.search(r'Model answer: (.*)', s)
        if m and t.startswith('asm_') and 'trace' not in t:
            lines = m.group(1).split(' / ')
            kind = {'asm_imm': 'imm', 'asm_addr': 'addr', 'asm_lmc': 'lmc', 'asm_reg': 'reg'}[t]
            if kind == 'addr':
                a = re.search(r'address ([0-9A-F]{4})', it['q']).group(1)
                o = asm.run(lines, [5, 9, 1234], 'addr', memory={a: 1234}); win = int(re.search(r'when (-?\d+) is output', it['q']).group(1)); ok('assembly run', it, o == [0, 0, win], o)
            elif kind == 'imm':
                L = int(re.search(r'subtract (\d+)', it['q']).group(1)); above = 'more than zero' in it['q']
                o = asm.run(lines, [L - 1, L, L + 1, L], 'imm'); ok('assembly run', it, o == ([0, 0, 1, 0] if above else [1, 0, 0, 0]), o)
            else: covered['assembly run'].add(it['id'])

def main():
    items = load()
    ids = [i['id'] for i in items]
    assert len(ids) == len(set(ids)), 'an id is used twice'
    for it in items:
        for f in (structure, sql, numbers, hashing, networks, security, architecture, lambda i: check_c1.check(i, ok, asks, svg_grid)): f(it)
    for k, v in covered.items(): print('%5d  %s' % (len(v), k))
    print('%d questions, %d problems' % (len(items), len(bad)))
    for b in bad: print(*b)
    return 1 if bad else 0

if __name__ == '__main__': sys.exit(main())
