"""Component 1 half of check.py: works the Component 1 answers out again from the printed question. Boolean expressions,
BNF, trees, stacks, queues, linked lists, routes, sorts, searches, traces and recursion each have their own short
version here, written separately from the t_*.py modules. pseudo.py is used only to run printed model algorithms."""
import itertools, random, re
import pseudo

def nums(s): return [int(x) for x in re.findall(r'-?\d+', s)]
def text(rows): return '\n'.join(r[1] for r in rows)

# ---------- Boolean: turn the printed expression into Python ----------
def boolean(expr):
    """precedence: NOT, then AND/NAND/dot, then OR/XOR/NOR/plus, left to right"""
    toks = re.findall(r'NAND|NOR|XOR|NOT|AND|OR|[A-Z]|[01.+()]', expr)
    assert ''.join(toks) == re.sub(r'\s', '', expr), expr
    AND = {'.': lambda a, b: a & b, 'AND': lambda a, b: a & b, 'NAND': lambda a, b: 1 - (a & b)}
    OR = {'+': lambda a, b: a | b, 'OR': lambda a, b: a | b, 'XOR': lambda a, b: a ^ b, 'NOR': lambda a, b: 1 - (a | b)}
    def level(i, env, ops, below):
        v, i = below(i, env)
        while i < len(toks) and toks[i] in ops:
            f = ops[toks[i]]; w, i = below(i + 1, env); v = f(v, w)
        return v, i
    def unit(i, env):
        if toks[i] == 'NOT': v, i = unit(i + 1, env); return 1 - v, i
        if toks[i] == '(': v, i = whole(i + 1, env); assert toks[i] == ')'; return v, i + 1
        return (int(toks[i]) if toks[i] in '01' else env[toks[i]]), i + 1
    product = lambda i, env: level(i, env, AND, unit)
    whole = lambda i, env: level(i, env, OR, product)
    def f(env):
        v, i = whole(0, env); assert i == len(toks), expr
        return v
    return f

def letters(s): return sorted(set(re.findall(r'(?<![A-Z])[A-Z](?![A-Z])', s)))
def column(expr, vs): return [boolean(expr)(dict(zip(vs, b))) for b in itertools.product((0, 1), repeat=len(vs))]

def simplify(it, ok, asks):
    for q, s, rows in asks(it):
        first = q.split('\n')[-1].strip()
        vs = letters(first)
        lines = [r[1] for r in rows if r[0]]
        want = column(first, vs)
        for l in lines:
            e = re.match(r'= (.*?)  \(', l)
            ok('Boolean simplification', it, bool(e) and column(e.group(1), vs) == want, 'line ' + l)
        a = re.search(r'Answer: (.*)$', lines[-1])
        ok('Boolean simplification', it, bool(a) and column(a.group(1).strip().rstrip('.'), vs) == want, 'answer ' + lines[-1])

def rule_tables(it, ok, asks):
    tables = re.findall(r'\n\((\w)\) (.*)', it['explanation']) if it.get('parts') else [('', it['explanation'].split('table:\n')[1].replace('\n', ' | '))]
    for (q, s, rows), (_, t) in zip(asks(it), tables):
        rule = q.split('\n')[-1]
        l, r = rule.split(' = ')
        vs = letters(rule)
        L, R = column(l, vs), column(r, vs)
        same = L == R
        ok('truth tables', it, ('is proved' in s) == same and ('is disproved' in s) == (not same), rule)
        body = [nums(x) for x in t.split(' | ')[1:]]
        combos = [list(b) for b in itertools.product((0, 1), repeat=len(vs))]
        ok('truth tables', it, [b[:len(vs)] for b in body] == combos and [b[-2] for b in body] == L and [b[-1] for b in body] == R, 'finished table: ' + rule)
        cols = [re.sub('correct column for ', '', x[1]) for x in rows if x[1].startswith('correct column')]
        for k, c in enumerate(cols):
            ok('truth tables', it, [b[len(vs) + k] for b in body] == column(c, vs), 'column ' + c)
        if not same and 'for example when' in s:
            env = {k: int(v) for k, v in re.findall(r'([A-Z]) = ([01])', s)}
            ok('truth tables', it, boolean(l)(env) != boolean(r)(env), 'counter-example')
        if 'to prove the' in it['q']: ok('truth tables', it, same, 'asks to prove a false rule')

def gate(it, ok, asks):
    q, s, _ = asks(it)[0]
    e = re.search(r'P = (.*)$', q).group(1)
    p = column(e, ['A', 'B', 'C'])
    ok('truth tables', it, 'P = ' + ', '.join(map(str, p)) in s, e)
    m = re.search(r'P is ([01]) only for ABC = ([\d, ]+)', it['explanation'])
    ok('truth tables', it, [format(k, '03b') for k in range(8) if p[k] == int(m.group(1))] == re.findall(r'\d{3}', m.group(2)), 'explanation')

def complete(it, ok, asks):
    for r in it['scheme']:
        e, v = r[1].rsplit(': ', 1)
        ok('truth tables', it, column(e, ['A', 'B']) == nums(v), r[1])

# ---------- BNF: every string a rule can match from a position, by its definition ----------
def grammar(rules):
    g = {}
    for r in rules:
        name, body = r.split(' ::= ')
        g[name] = [re.findall(r'<[\w-]+>|[^<]', a) if a != '<' else ['<'] for a in body.split(' | ')]
    first = rules[0].split(' ::= ')[0]
    def ends(sym, s, i):
        if sym == '<space>' and sym not in g: return {i + 1} if s[i:i + 1] == ' ' else set()
        if sym not in g: return {i + len(sym)} if s.startswith(sym, i) else set()
        out = set()
        for alt in g[sym]:
            at = {i}
            for part in alt: at = {e for a in at for e in ends(part, s, a) if a <= len(s)}
            out |= at
        return out
    return lambda s: len(s) in ends(first, s, 0)

def bnf(it, ok, asks):
    rules = [l for l in ((it['q'] if it['tpl'] == 'bnf_check' else it['explanation']).split('\n')) if ' ::= ' in l and l.startswith('<')]
    valid = grammar(rules)
    if it['tpl'] == 'bnf_check':
        tests = it['q'].split('valid or invalid:\n')[1].split('\n')
        ok('BNF', it, [r[1] for r in it['scheme']] == ['%s is %s' % (t, 'valid' if valid(t) else 'invalid') for t in tests], tests)
        ok('BNF', it, {valid(t) for t in tests} == {True, False}, 'all the same')
        return
    ex = re.search(r'Examples?: (.*)', it['q']).group(1).split(', ')
    ok('BNF', it, all(valid(e) for e in ex), ex)
    ok('BNF', it, [r[1] for r in asks(it)[0][2] if r[0]] == rules, 'scheme and model differ')
    used = {n for r in rules for n in re.findall(r'<[\w-]+>', r.split(' ::= ')[1])}
    ok('BNF', it, used - {'<space>'} <= {r.split(' ::= ')[0] for r in rules}, 'a rule is missing')

# ---------- trees, held as {key: [left, right]} ----------
def grow(keys):
    t, root = {keys[0]: [None, None]}, keys[0]
    for k in keys[1:]:
        at = root
        while True:
            side = int(k > at)
            if t[at][side] is None: t[at][side] = k; t[k] = [None, None]; break
            at = t[at][side]
    return t, root

def walk(t, n, when):
    if n is None: return []
    l, r = walk(t, t[n][0], when), walk(t, t[n][1], when)
    return {'pre-order': [n] + l + r, 'in-order': l + [n] + r, 'post-order': l + r + [n]}[when]

def described(s):
    """'root K; K: left F, right T; F: ...' back to a dictionary"""
    t, root = {}, re.search(r'root ([^;.]+)', s).group(1)
    t[root] = [None, None]
    for k, l, r in re.findall(r'(?:; )([^;:]+): (?:left ([^;,.]+))?(?:, )?(?:right ([^;,.]+))?', s):
        t[k] = [l or None, r or None]
        for c in (l, r):
            if c: t.setdefault(c, [None, None])
    return t, root

def valid_order(t, root): return walk(t, root, 'in-order') == sorted(t)

def trees(it, ok, asks):
    A = asks(it)
    if it['tpl'] == 'tree_build':
        keys = A[0][0].split('\n')[1].split(', ')
        new = re.search(r'Add (.+) to', A[1][0]).group(1)
        t, root = grow(keys)
        for side in (0, 1):
            m = re.search(r'%s sub-tree correct: (root.*)' % ('left', 'right')[side], A[0][1]).group(1)
            t2, r2 = described(m)
            ok('trees', it, r2 == t[root][side] and walk(t2, r2, 'pre-order') == walk(t, r2, 'pre-order') and walk(t2, r2, 'post-order') == walk(t, r2, 'post-order'), 'sub-tree ' + m)
        t, root = grow(keys + [new])
        parent, side = next((k, i) for k, c in t.items() for i in (0, 1) if c[i] == new)
        ok('trees', it, '%s added as the %s child of %s' % (new, ('left', 'right')[side], parent) in A[1][1], 'added')
        when = re.search(r'(pre|in|post)-order', A[2][0]).group(0)
        w = walk(t, root, when)
        ok('trees', it, 'whole list correct: ' + ', '.join(w) in A[2][1] + '' and ', '.join(w[:len(w) // 2]) in A[2][1], when)
    elif it['tpl'] == 'tree_array':
        keys = it['q'].split('in this order: ')[1].split(', ')
        t, root = grow(keys)
        rows = [r.split(' ') for r in it['explanation'].split('\n')[1:-1]]
        name = {r[0]: r[2] for r in rows}
        ok('trees', it, name['0'] == root and {r[2]: [name.get(r[1]), name.get(r[3])] for r in rows} == t, 'array')
        gone = re.search(r'with (.+) deleted', A[2][0]).group(1)
        t2, r2 = described(A[2][2][0][1])
        ok('trees', it, set(t2) == set(keys) - {gone} and valid_order(t2, r2), 'after deleting')
        ok('trees', it, (None not in t[gone]) == ('Also accept' in A[2][1]), 'second answer')
    elif it['tpl'].startswith('tree_trav'):
        shape = re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]*)<', it['diagram']['svg'])
        levels = sorted((float(y), float(x), k) for x, y, k in shape)
        t, root = grow([k for _, _, k in levels])  # level by level rebuilds the same tree
        when = re.search(r'(pre|in|post)-order', it['q']).group(0)
        w = walk(t, root, when)
        ok('trees', it, 'whole list correct: ' + ', '.join(w) in A[0][1], when)

# ---------- stacks, queues, linked lists ----------
def stack_queue(it, ok, asks):
    held, out = [], []
    for name, v in re.findall(r'(Push|Pop|Enqueue|Dequeue)\((\d*)\)', it['q']):
        if v: held.append(v)
        else: out.append(held.pop() if name == 'Pop' else held.pop(0))
    s = asks(it)[0][1]
    ok('stacks and queues', it, 'values output, in order: ' + ', '.join(out) in s and re.search(r'final contents [\w ]+: (.*)', s).group(1) == (', '.join(held) or 'empty'), (out, held))

def linked(it, ok, asks):
    xs = nums(it['diagram']['alt'])
    A = asks(it)
    new, gone = nums(A[1][0])[0], nums(A[2][0])[0]
    order = xs == sorted(xs)
    ok('linked lists', it, ('a sorted' in it['q']) == order, 'sorted')
    b = sorted(xs + [new]) if order else xs + [new]
    c = [x for x in b if x != gone]
    lists = [nums(l.split('(or')[0].split('start')[1]) for l in it['explanation'].split('\n')]
    ok('linked lists', it, lists == [b, c] and len(c) == 5, lists)
    i = b.index(gone)
    ok('linked lists', it, '%d now points to %s' % (b[i - 1], b[i + 1] if i + 1 < len(b) else 'null') in A[2][1], 'after deleting')

# ---------- routes ----------
def routes(it, ok, asks, grid):
    head, rows = list(grid.values())[0]
    W = {(r[0], h): int(v) for r in rows for h, v in zip([x for x in head if len(x) == 1 and x.isalpha()], r[1:])}
    N = [r[0] for r in rows]
    ok('lowest cost routes', it, all(W[a, b] == W[b, a] for a in N for b in N), 'not symmetric')
    edges = sum(1 for a in N for b in N if a < b and W[a, b])
    A = asks(it)
    ok('lowest cost routes', it, 'all %d edges' % edges in A[1][1] and 'all %d nodes' % len(N) in A[1][1], 'edges %d' % edges)
    a, b = re.search(r'from node (\w) to node (\w)', A[2][0]).groups()
    best = sorted((sum(W[x, y] for x, y in zip(p, p[1:])), p) for k in range(len(N) - 1) for m in itertools.permutations([n for n in N if n not in (a, b)], k) for p in [(a,) + m + (b,)] if all(W[x, y] for x, y in zip(p, p[1:])))
    ok('lowest cost routes', it, best[0][0] < best[1][0] and 'path ' + ' → '.join(best[0][1]) in A[2][1] and 'cost %d' % best[0][0] in A[2][1], best[:3])
    ok('lowest cost routes', it, all(int(c) == sum(W[x, y] for x, y in zip(p.split('-'), p.split('-')[1:])) for p, c in re.findall(r'((?:[A-G]-)+[A-G]) costs (\d+)', it['explanation'])), 'alternatives')

# ---------- sort and search traces ----------
def sorts(it, ok, asks):
    q, s, _ = asks(it)[0]
    a = nums(next(l for l in q.split('\n') if re.match(r'^[\d, ]+$', l)))
    e = it['explanation']
    if it['tpl'] == 'trace_bubble':
        passes = []
        while True:
            before = a[:]
            for i in range(len(a) - 1): a[i:i + 2] = sorted(a[i:i + 2])
            passes.append(a[:])
            if a == before: break
        ok('sort traces', it, [nums(l.split(': ')[1]) for l in e.split('\n')[1:]] == passes and '%d passes' % len(passes) in s, passes)
        ok('sort traces', it, all('after pass %d: %s' % (k + 1, ', '.join(map(str, p))) in s for k, p in enumerate(passes[:2])) and a == sorted(a), 'scheme')
    elif it['tpl'] == 'trace_insertion':
        steps = [sorted(a[:k + 1]) + a[k + 1:] for k in range(1, len(a))]
        ok('sort traces', it, [nums(l) for l in e.split('\n')] == steps, steps)
        ok('sort traces', it, all('after inserting %d: %s' % (a[k + 1], ', '.join(map(str, p))) in s for k, p in enumerate(steps[:3])) and 'ending ' + ', '.join(map(str, sorted(a))) in s, 'scheme')
    else:
        merged = []
        def split(x):
            if len(x) > 1: split(x[:len(x) // 2]); split(x[len(x) // 2:]); merged.append(sorted(x))
        split(a)
        ok('sort traces', it, [nums(p) for p in e.split(': ')[1].split(';')] == merged, merged)
        ok('sort traces', it, 'sorted pairs: ' + ' | '.join(', '.join(map(str, m)) for m in merged if len(m) == 2) in s and 'final list ' + ', '.join(map(str, sorted(a))) in s, 'scheme')

def search(it, ok, asks):
    q, s, _ = asks(it)[0]
    a = nums(q.split('\n')[1]); key = int(re.search(r'look for (\d+)', q).group(1))
    lo, hi, seen = 0, len(a) - 1, []
    while lo <= hi and key not in seen:
        mid = (lo + hi) // 2; seen.append(a[mid])
        if a[mid] < key: lo = mid + 1
        else: hi = mid - 1
    end = ('found after %d comparisons' if key in seen else 'after %d comparisons') % len(seen)
    ok('search traces', it, a == sorted(a) and len(a) == int(re.search(r'following (\d+) integers', q).group(1)), 'data')
    ok('search traces', it, 'in order: ' + ', '.join(map(str, seen)) in s and end in s and ('not found' in s) == (key not in seen), seen)
    ok('search traces', it, 'need %d comparisons' % (a.index(key) + 1 if key in a else len(a)) in it['explanation'], 'linear')

# ---------- trace tables: each algorithm again in Python, recording the changes ----------
def t_mystery(n):
    T, C = [0], [0]
    for i in range(3, n + 1, 3): T.append(T[-1] + i); C.append(C[-1] + 1)
    return {'total': T, 'count': C}, (T[-1], C[-1])
def t_halve(x):
    X = [x]
    while X[-1] > 1: X.append(X[-1] // 2 if X[-1] % 2 == 0 else 3 * X[-1] + 1)
    return {'steps': list(range(len(X))), 'x': X}, (len(X) - 1,)
def t_biggest(a):
    at = [k for k in range(len(a)) if all(a[j] < a[k] for j in range(k))]
    return {'big': [a[k] for k in at], 'pos': at}, (max(a), a.index(max(a)))
def t_binary(n):
    b = format(n, 'b')
    return {'result': [b[len(b) - k:] for k in range(len(b) + 1)], 'num': [n >> k for k in range(len(b) + 1)]}, (b,)
def t_fib(n):
    f = [0, 1]
    while len(f) < n + 2: f.append(f[-1] + f[-2])
    return {'a': f[:n + 1], 'b': f[1:n + 2], 'c': f[2:n + 2]}, (f[n],)
def t_power(b, e): return {'result': [b ** k for k in range(e + 1)], 'count': list(range(e + 1))}, (b ** e,)
def t_countdown(n):
    N = [n]
    while len(N) == 1 or N[-1] > 0: N.append(N[-1] - 2)
    return {'total': [sum(N[:k]) for k in range(len(N))], 'n': N}, (sum(N[:-1]),)
def t_vowels(w): c = sum(x in 'aeiou' for x in w); return {'count': list(range(c + 1))}, (c,)
TRACED = {'Mystery': t_mystery, 'Halve': t_halve, 'Biggest': t_biggest, 'Binary': t_binary, 'Fib': t_fib, 'Power': t_power, 'Countdown': t_countdown, 'Vowels': t_vowels}

def tracing(it, ok, asks):
    q, s, rows = asks(it)[0]
    given = re.search(r'algorithm when (.*), and state', q).group(1)
    args = [eval(v, {}) for v in re.findall(r'= (\[.*?\]|"\w*"|-?\d+)', given)]
    want, out = TRACED[it['code'][0].split()[1]](*args)
    show = lambda x: '"%s"' % x if isinstance(x, str) else str(x)
    for v, xs in want.items():
        line = ('%s takes the values %s' if len(xs) > 1 else '%s stays at %s') % (v, ', '.join(map(show, xs)))
        ok('trace tables', it, line in [r[1] for r in rows], line)
    ok('trace tables', it, 'output: ' + ' '.join(map(str, out)) in [r[1] for r in rows] and len(rows) == len(want) + 1, out)

# ---------- recursion: value, number of calls and depth from a second version ----------
ARR = [4, 9, 15, 22, 31, 40, 52, 67]
def next_calls(fn, a):
    """the calls that one call makes"""
    n = a[0]
    return {'fact': lambda: [(n - 1,)] if n > 1 else [], 'power': lambda: [(n, a[1] - 1)] if a[1] else [], 'sumTo': lambda: [(n - 1,)] if n else [], 'digits': lambda: [(n // 10,)] if n > 9 else [],
            'gcd': lambda: [(a[1], n % a[1])] if a[1] else [], 'fib': lambda: [(n - 1,), (n - 2,)] if n > 1 else [], 'digitSum': lambda: [(n // 10,)] if n else [], 'multiply': lambda: [(n, a[1] - 1)] if a[1] else [],
            'reverse': lambda: [(n[1:],)] if len(n) > 1 else [], 'moves': lambda: [(n - 1,)] if n > 1 else [], 'countDown': lambda: [(n - 2,)] if n >= 0 else [], 'toBinary': lambda: [(n // 2,)] if n > 1 else [],
            'countDivs': lambda: [(n // a[1], a[1])] if n % a[1] == 0 else [], 'search': lambda: half(*a)}[fn]()
def half(lo, hi, key):
    if lo > hi: return []
    m = (lo + hi) // 2
    return [] if ARR[m] == key else [(m + 1, hi, key)] if ARR[m] < key else [(lo, m - 1, key)]
def direct(fn, a):
    """the value, worked out without recursion"""
    n = a[0]
    import math
    def fib(n):
        x, y = 0, 1
        for _ in range(n): x, y = y, x + y
        return x
    return {'fact': lambda: math.factorial(n), 'power': lambda: n ** a[1], 'sumTo': lambda: n * (n + 1) // 2, 'digits': lambda: len(str(n)), 'gcd': lambda: math.gcd(*a), 'fib': lambda: fib(n),
            'digitSum': lambda: sum(map(int, str(n))), 'multiply': lambda: n * a[1], 'reverse': lambda: '"%s"' % n[::-1], 'moves': lambda: 2 ** n - 1, 'countDown': lambda: ', '.join(map(str, range(n, -1, -2))),
            'toBinary': lambda: '"%s"' % format(n, 'b'), 'countDivs': lambda: next(k for k in range(99) if n % a[1] ** (k + 1)), 'search': lambda: ARR.index(a[2]) if a[2] in ARR else -1}[fn]()

def recursion(it, ok, asks):
    A = asks(it)
    q, s, rows = A[0]
    m = re.search(r'(\w+)\(([^()]*)\)(?: is called|, showing)', q)
    fn, a = m.group(1), eval('(%s,)' % m.group(2), {})
    show = lambda c: '%s(%s)' % (fn, ', '.join('"%s"' % x if isinstance(x, str) else str(x) for x in c))
    seen, deep = [], [0]
    def go(c, d):
        seen.append(c); deep[0] = max(deep[0], d)
        for x in next_calls(fn, c): go(x, d + 1)
    go(a, 1)
    if fn == 'fib': ok('recursion', it, all('fib(%d) = fib(%d) + fib(%d)' % (k, k - 1, k - 2) in s for k in range(2, a[0] + 1)), 'expansion')
    else: ok('recursion', it, '; '.join(map(show, seen)) in s, 'calls')
    if it['tpl'] != 'prog_rec': ok('recursion', it, rows[1][1].replace('returns ', '').replace('output: ', '') == str(direct(fn, a)), direct(fn, a))
    e = it['explanation']
    if it['tpl'] == 'rec_block': ok('recursion', it, A[1][2][0][1] == str(deep[0]) and '%d calls in total, deepest stack %d' % (len(seen), deep[0]) in e, deep)
    else: ok('recursion', it, re.search(r'%d calls? w' % len(seen), e), len(seen))

def simple_recursion(it, ok, asks):
    """the five blocks from t_prog.py and the four rewrites from t_trace.py: compare with a direct calculation"""
    q, s, rows = asks(it)[0]
    m = re.search(r'(?:returned by|result of) (\w+)\(([\d, ]+)\)', q)
    fn, a = m.group(1), nums(m.group(2))
    arr = nums(re.search(r'myArray holds ([\d, ]+)', it['q']).group(1)) if 'myArray holds' in it['q'] else []
    want = {'sumList': lambda: sum(arr[:a[0]]), 'countdown': lambda: ', '.join(str(k) for k in range(a[0], 0, -1)), 'triangle': lambda: a[0] * (a[0] + 1) // 2, 'largest': lambda: max(arr[:a[0]])}.get(fn, lambda: direct(fn, a))()
    ok('recursion', it, rows[-1][1].replace('returns ', '') == str(want), want)

# ---------- model algorithms, run on random data ----------
def sort_search_models(it, ok, asks):
    lines = it['explanation'].split('\n')
    code = lines[1:next(k for k, l in enumerate(lines) if l.startswith('Alternative'))]
    rng, name = random.Random(it['id']), re.search(r'procedure (\w+)', code[0]).group(1)
    words = 'string array' in it['q']
    for _ in range(40):
        n = rng.randint(1, 12)
        a = [''.join(rng.choice('abc') for _ in range(rng.randint(1, 4))) if words else rng.randint(-20, 20) for _ in range(n)]
        if 'Sort' in name:
            g = pseudo.run(code, {'myArray': a[:]}, call='%s(%s)' % (name, '0, %d' % (n - 1) if '(low' in code[0] else ''))
            ok('model algorithms run', it, g['myArray'] == sorted(a, reverse='descending' in it['q']), a)
        else:
            if name == 'binarySearch': a = sorted(set(a))
            key = rng.choice(a + [a[0]] + (['zz'] if words else [99]))
            out = pseudo.run(code, {'myArray': a}, call='%s(%r)' % (name, key))['OUT']
            ok('model algorithms run', it, (out == [('Not found',)]) == (key not in a) and (key not in a or out[0][1] == (key if name == 'binarySearch' else a.index(key))), (a, key, out))

# ---------- Big O: count the lines that run as n doubles ----------
def growth(it, ok, asks):
    code = [l for l in it['code']]
    src = pseudo.translate(code)
    big = next(r[1] for r in asks(it)[0][2] if 'growth rate O(' in r[1])
    def work(n):
        import sys
        kind = it['tpl'].split('_t_')[1]
        up = list(range(n))
        env = {'OUT': [], 'INP': [-1], 'n': n, 'myArray': up, 'queue': up, 'front': 0, 'rear': n - 1, 'grid': [up] * n, 'len': len}
        if kind == 'flag' or kind == 'bubble': env['myArray'] = up if '<' in ''.join(l for l in code if 'if (' in l) else up[::-1]
        count = [0]
        def tick(frame, what, arg):
            if what == 'line' and frame.f_code.co_filename == '<bigo>': count[0] += 1
            return tick
        c = compile(src, '<bigo>', 'exec')
        sys.settrace(tick)
        try: exec(c, env)
        finally: sys.settrace(None)
        return count[0]
    small = 8 if 'triple' in it['tpl'] else 64
    r = work(2 * small) / work(small)
    want = 'O(log n)' if r < 1.4 else 'O(n)' if r < 2.3 else 'O(n²)' if r < 5 else 'O(n³)'
    ok('Big O by counting', it, want in big, 'ratio %.2f says %s, scheme %s' % (r, want, big))
    alltext = ' '.join(s for _, s, _ in asks(it))
    ok('Big O by counting', it, len(asks(it)) == 1 or re.search(r'(?:linear|quadratic\)|cubic\)|logarithmic), ' + re.escape(want), alltext), 'graph part')

# ---------- small calculations ----------
def divmod_(it, ok, asks):
    for a, op, b in re.findall(r'(\d+) (DIV|MOD) (\d+)', it['q']):
        ok('DIV and MOD', it, '%s %s %s = %d' % (a, op, b, int(a) // int(b) if op == 'DIV' else int(a) % int(b)) in asks(it)[0][1], (a, op, b))

def tokens(it, ok, asks):
    A = asks(it)
    table = {k: v for part in it['explanation'].split('\n')[1:] for k, v in re.findall(r'(\S+) ([0-9A-F]{2})(?=;|$)', part.split(': ', 1)[1])}
    line = A[1][0].split('\n')[1]
    parts = re.findall(r'[A-Za-z]\w*|\d+|\S', line)
    ok('token streams', it, 'token stream: ' + ' '.join(table.get(p, p) for p in parts) in A[1][1], line)
    whole = {p for l in it['code'] for p in re.findall(r'[A-Za-z]\w*|\d+|\S', l)}
    ok('token streams', it, {p for p in whole if not p.isdigit()} == set(table) and len(set(table.values())) == len(table), 'tables')

def variables(it, ok, asks):
    code = '\n'.join(it.get('code') or [])
    if not code: return
    fn, params = re.search(r'function (\w+)\(([^)]*)\)', code).groups()
    local = re.search(r'function[^\n]*\n\s*declare (\w+)', code).group(1)
    main = re.search(r'MainProg\n\s*declare ([\w, ]+) as', code).group(1).split(', ')
    s = '\n'.join(q + '\n' + t for q, t, _ in asks(it))
    ok('scope and lifetime', it, 'lifetime of variable %s.' % local in s and '%s is created (memory allocated) when %s is called' % (local, fn) in s, local)
    v = re.search(r'scope of variable (\w+)', s).group(1)
    call = re.search(r'= %s\(([^)]*)\)' % fn, code).group(1).split(', ')
    ok('scope and lifetime', it, v in main and 'passed in as the parameter %s' % params.split(',')[call.index(v)] in s, v)

BY = {'bool_simp': simplify, 'bool_simp_pair': simplify, 'bool_tt': rule_tables, 'bool_tt_pair': rule_tables, 'bool_gate': gate, 'bool_complete': complete, 'bnf': bnf, 'bnf_syntax': bnf, 'bnf_check': bnf,
      'tree_build': trees, 'tree_array': trees, 'tree_trav_pre': trees, 'tree_trav_in': trees, 'tree_trav_post': trees, 'sq_trace': stack_queue, 'll_block': linked, 'trace_bubble': sorts, 'trace_insertion': sorts,
      'trace_merge': sorts, 'trace_binary': search, 'trace_table': tracing, 'rec_block': recursion, 'rec_trace': recursion, 'prog_rec': simple_recursion, 'rec_rewrite': simple_recursion, 'prog_divmod': divmod_,
      'prog_tokens': tokens, 'prog_scope': variables, 'alg_bubble': sort_search_models, 'alg_insertion': sort_search_models, 'alg_merge': sort_search_models, 'alg_quicksort': sort_search_models,
      'alg_binary': sort_search_models, 'alg_linear': sort_search_models}

def check(it, ok, asks, svg_grid):
    t = it['tpl']
    if t == 'path_matrix': routes(it, ok, asks, svg_grid(it['diagram']['svg']))
    elif t.startswith(('bigo_t_', 'bigo_time_t_')): growth(it, ok, asks)
    elif t in BY: BY[t](it, ok, asks)
