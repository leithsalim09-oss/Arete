"""Component 1 Boolean logic: simplification (twins of 2019 Q3, 2020 Q2, 2021 Q4, 2022 Q2, 2023 Q2, 2024 Q5),
truth table proofs (2019 Q4/Q5, 2020 Q4, 2021 Q11, 2022 Q2, 2023 Q4), complete a truth table (2018 Q1), a gate
expression for every input (2017 Q7), and masking / XOR worked examples (2017 Q7(b), 2019 Q7).

Every simplification step is checked against the step before it by a full truth table, and every truth table in a
scheme is computed. June 2025 C1 is kept unseen: nothing here twins it.
Notation: . is AND, + is OR, NOT( ) is the overbar (bars do not render in the app)."""
import itertools, random, re
from core import svg_tables, pts

TOPIC = 'Boolean logic'
SIMP, TT, MASK = 'Boolean simplification', 'Truth tables', 'Masking and logical operations'

# ---------- a tiny evaluator: NOT( ), ., +, AND, OR, XOR, NAND, NOR, 0, 1 ----------
def tokens(s):
    return re.findall(r'NAND|NOR|XOR|AND|OR|NOT|[A-Z]|[01]|[.+()]', s.replace(' ', ''))

def evaluate(expr, env):
    toks = tokens(expr)
    pos = [0]
    def peek(): return toks[pos[0]] if pos[0] < len(toks) else None
    def take():
        t = toks[pos[0]]; pos[0] += 1; return t
    def atom():
        t = take()
        if t == 'NOT':
            if peek() == '(':
                take(); v = orx(); assert take() == ')'; return 1 - v
            return 1 - atom()
        if t == '(':
            v = orx(); assert take() == ')'; return v
        if t in '01': return int(t)
        return env[t]
    def andx():
        v = atom()
        while peek() in ('.', 'AND', 'NAND'):
            op = take(); w = atom()
            v = (v & w) if op != 'NAND' else 1 - (v & w)
        return v
    def orx():
        v = andx()
        while peek() in ('+', 'OR', 'XOR', 'NOR'):
            op = take(); w = andx()
            v = v | w if op in ('+', 'OR') else (v ^ w if op == 'XOR' else 1 - (v | w))
        return v
    v = orx()
    assert pos[0] == len(toks), expr
    return v

def vars_of(*exprs):
    return sorted({t for e in exprs for t in tokens(e) if len(t) == 1 and t.isalpha()})

def table(expr, vs):
    return [evaluate(expr, dict(zip(vs, bits))) for bits in itertools.product([0, 1], repeat=len(vs))]

def same(a, b, vs):
    return table(a, vs) == table(b, vs)

# ---------- simplification items: (expression, [(next line, law)...]) ----------
S = [
 ('NOT(A + B) + A', [('NOT(A).NOT(B) + A', "De Morgan's law"), ('A + NOT(A).NOT(B)', 'commutative law'), ('(A + NOT(A)).(A + NOT(B))', 'distributive law'), ('1.(A + NOT(B))', 'complement: A + NOT(A) = 1'), ('A + NOT(B)', 'identity: 1.X = X')]),
 ('A.B + A.NOT(B) + NOT(A).B', [('A.(B + NOT(B)) + NOT(A).B', 'distributive law'), ('A.1 + NOT(A).B', 'complement: B + NOT(B) = 1'), ('A + NOT(A).B', 'identity: A.1 = A'), ('(A + NOT(A)).(A + B)', 'distributive law'), ('1.(A + B)', 'complement'), ('A + B', 'identity')]),
 ('NOT(NOT(X).Y).Y', [('(NOT(NOT(X)) + NOT(Y)).Y', "De Morgan's law"), ('(X + NOT(Y)).Y', 'double negation'), ('X.Y + NOT(Y).Y', 'distributive law'), ('X.Y + 0', 'complement: Y.NOT(Y) = 0'), ('X.Y', 'identity: X + 0 = X')]),
 ('(P + Q).(P + NOT(Q))', [('P + Q.NOT(Q)', 'distributive law'), ('P + 0', 'complement: Q.NOT(Q) = 0'), ('P', 'identity: P + 0 = P')]),
 ('NOT(A.NOT(B)) + A', [('NOT(A) + NOT(NOT(B)) + A', "De Morgan's law"), ('NOT(A) + B + A', 'double negation'), ('(A + NOT(A)) + B', 'commutative and associative laws'), ('1 + B', 'complement: A + NOT(A) = 1'), ('1', 'annulment: 1 + B = 1')]),
 ('A.(A + B) + B.(B + C) + NOT(A).B', [('A + B.(B + C) + NOT(A).B', 'absorption: A.(A + B) = A'), ('A + B + NOT(A).B', 'absorption: B.(B + C) = B'), ('A + B', 'absorption: B + B.NOT(A) = B')]),
 ('X.Y.Z + X.Y.NOT(Z) + X.NOT(Y)', [('X.Y.(Z + NOT(Z)) + X.NOT(Y)', 'distributive law'), ('X.Y.1 + X.NOT(Y)', 'complement'), ('X.Y + X.NOT(Y)', 'identity'), ('X.(Y + NOT(Y))', 'distributive law'), ('X.1', 'complement'), ('X', 'identity')]),
 ('NOT(NOT(A) + NOT(B)) + A.NOT(B)', [('NOT(NOT(A)).NOT(NOT(B)) + A.NOT(B)', "De Morgan's law"), ('A.B + A.NOT(B)', 'double negation'), ('A.(B + NOT(B))', 'distributive law'), ('A.1', 'complement'), ('A', 'identity')]),
 ('(A + B).A.NOT(A) + C', [('(A + B).0 + C', 'complement: A.NOT(A) = 0'), ('0 + C', 'annulment: X.0 = 0'), ('C', 'identity: 0 + C = C')]),
 ('NOT(P + NOT(Q)) + P.Q', [('NOT(P).NOT(NOT(Q)) + P.Q', "De Morgan's law"), ('NOT(P).Q + P.Q', 'double negation'), ('Q.(NOT(P) + P)', 'distributive law'), ('Q.1', 'complement'), ('Q', 'identity')]),
 ('A.B.C + NOT(A) + NOT(B)', [('A.B.C + NOT(A.B)', "De Morgan's law"), ('NOT(A.B) + A.B.C', 'commutative law'), ('(NOT(A.B) + A.B).(NOT(A.B) + C)', 'distributive law'), ('1.(NOT(A.B) + C)', 'complement'), ('NOT(A.B) + C', 'identity'), ('NOT(A) + NOT(B) + C', "De Morgan's law")]),
 ('NOT(X + NOT(Y)).(X + Y)', [('NOT(X).NOT(NOT(Y)).(X + Y)', "De Morgan's law"), ('NOT(X).Y.(X + Y)', 'double negation'), ('NOT(X).Y.X + NOT(X).Y.Y', 'distributive law'), ('0 + NOT(X).Y', 'complement (X.NOT(X) = 0) and idempotent (Y.Y = Y)'), ('NOT(X).Y', 'identity')]),
 ('1.A + 0.B + A.NOT(A) + B.1', [('A + 0.B + A.NOT(A) + B', 'identity: 1.A = A, B.1 = B'), ('A + 0 + A.NOT(A) + B', 'annulment: 0.B = 0'), ('A + 0 + 0 + B', 'complement: A.NOT(A) = 0'), ('A + B', 'identity: X + 0 = X')]),
 ('(A + 0).(B + 1).NOT(NOT(C))', [('A.(B + 1).NOT(NOT(C))', 'identity: A + 0 = A'), ('A.1.NOT(NOT(C))', 'annulment: B + 1 = 1'), ('A.NOT(NOT(C))', 'identity: A.1 = A'), ('A.C', 'double negation')]),
 ('NOT(A + B + C) + A', [('NOT(A).NOT(B).NOT(C) + A', "De Morgan's law"), ('A + NOT(A).NOT(B).NOT(C)', 'commutative law'), ('(A + NOT(A)).(A + NOT(B).NOT(C))', 'distributive law'), ('1.(A + NOT(B).NOT(C))', 'complement'), ('A + NOT(B).NOT(C)', 'identity')]),
 ('P.Q + P.Q.R + P.NOT(Q)', [('P.Q + P.NOT(Q)', 'absorption: P.Q + P.Q.R = P.Q'), ('P.(Q + NOT(Q))', 'distributive law'), ('P.1', 'complement'), ('P', 'identity')]),
 ('NOT(NOT(A).NOT(B)).NOT(A)', [('(NOT(NOT(A)) + NOT(NOT(B))).NOT(A)', "De Morgan's law"), ('(A + B).NOT(A)', 'double negation'), ('A.NOT(A) + B.NOT(A)', 'distributive law'), ('0 + NOT(A).B', 'complement'), ('NOT(A).B', 'identity')]),
 ('(A + B).(A + NOT(B)).(NOT(A) + B)', [('(A + B.NOT(B)).(NOT(A) + B)', 'distributive law'), ('(A + 0).(NOT(A) + B)', 'complement'), ('A.(NOT(A) + B)', 'identity'), ('A.NOT(A) + A.B', 'distributive law'), ('0 + A.B', 'complement'), ('A.B', 'identity')]),
 ('X + NOT(X).Y + NOT(X + Y)', [('(X + NOT(X)).(X + Y) + NOT(X + Y)', 'distributive law'), ('1.(X + Y) + NOT(X + Y)', 'complement'), ('(X + Y) + NOT(X + Y)', 'identity'), ('1', 'complement: P + NOT(P) = 1')]),
 ('NOT(A.B + NOT(A))', [('NOT(A.B).NOT(NOT(A))', "De Morgan's law"), ('NOT(A.B).A', 'double negation'), ('(NOT(A) + NOT(B)).A', "De Morgan's law"), ('A.NOT(A) + A.NOT(B)', 'distributive law'), ('0 + A.NOT(B)', 'complement'), ('A.NOT(B)', 'identity')]),
 ('A.(NOT(A) + B) + B.(NOT(B) + C)', [('A.NOT(A) + A.B + B.NOT(B) + B.C', 'distributive law'), ('0 + A.B + 0 + B.C', 'complement'), ('A.B + B.C', 'identity'), ('B.(A + C)', 'distributive law')]),
 ('NOT(NOT(P.Q) + R)', [('NOT(NOT(P.Q)).NOT(R)', "De Morgan's law"), ('P.Q.NOT(R)', 'double negation')]),
 ('NOT(A + NOT(B)) + NOT(A + B)', [('NOT(A).B + NOT(A).NOT(B)', "De Morgan's law and double negation"), ('NOT(A).(B + NOT(B))', 'distributive law'), ('NOT(A).1', 'complement'), ('NOT(A)', 'identity')]),
 ('(X + Y).(X + Z).(X + 1)', [('(X + Y).(X + Z).1', 'annulment: X + 1 = 1'), ('(X + Y).(X + Z)', 'identity'), ('X + Y.Z', 'distributive law')]),
 ('A.B + NOT(A).C + B.C', [('A.B + NOT(A).C + B.C.(A + NOT(A))', 'complement and identity: B.C = B.C.1'), ('A.B + NOT(A).C + A.B.C + NOT(A).B.C', 'distributive law'), ('A.B.(1 + C) + NOT(A).C.(1 + B)', 'distributive law'), ('A.B.1 + NOT(A).C.1', 'annulment: 1 + C = 1'), ('A.B + NOT(A).C', 'identity')]),
 ('NOT(NOT(NOT(A))).A + B', [('NOT(A).A + B', 'double negation'), ('0 + B', 'complement'), ('B', 'identity')]),
 ('Q.(P + NOT(Q)) + NOT(P).Q', [('P.Q + Q.NOT(Q) + NOT(P).Q', 'distributive law'), ('P.Q + 0 + NOT(P).Q', 'complement'), ('Q.(P + NOT(P))', 'identity and distributive law'), ('Q.1', 'complement'), ('Q', 'identity')]),
 ('NOT(X.NOT(Y)).NOT(NOT(X).Y)', [('(NOT(X) + Y).(X + NOT(Y))', "De Morgan's law and double negation"), ('NOT(X).X + NOT(X).NOT(Y) + Y.X + Y.NOT(Y)', 'distributive law'), ('0 + NOT(X).NOT(Y) + X.Y + 0', 'complement'), ('X.Y + NOT(X).NOT(Y)', 'identity and commutative law')]),
 ('(A + A.B).(B + B.C)', [('A.(B + B.C)', 'absorption: A + A.B = A'), ('A.B', 'absorption: B + B.C = B')]),
 ('NOT(A).NOT(B) + NOT(A).B + A.NOT(B)', [('NOT(A).(NOT(B) + B) + A.NOT(B)', 'distributive law'), ('NOT(A).1 + A.NOT(B)', 'complement'), ('NOT(A) + A.NOT(B)', 'identity'), ('(NOT(A) + A).(NOT(A) + NOT(B))', 'distributive law'), ('1.(NOT(A) + NOT(B))', 'complement'), ('NOT(A) + NOT(B)', 'identity')]),
 ('NOT(A + B).C + NOT(C)', [('NOT(A).NOT(B).C + NOT(C)', "De Morgan's law"), ('NOT(C) + C.NOT(A).NOT(B)', 'commutative law'), ('(NOT(C) + C).(NOT(C) + NOT(A).NOT(B))', 'distributive law'), ('1.(NOT(C) + NOT(A).NOT(B))', 'complement'), ('NOT(C) + NOT(A).NOT(B)', 'identity')]),
 ('Y + X.Y + NOT(X + NOT(Y))', [('Y + NOT(X + NOT(Y))', 'absorption: Y + X.Y = Y'), ('Y + NOT(X).NOT(NOT(Y))', "De Morgan's law"), ('Y + NOT(X).Y', 'double negation'), ('Y', 'absorption')]),
 ('(A + B + C).NOT(A + B + C) + A.B', [('0 + A.B', 'complement: P.NOT(P) = 0'), ('A.B', 'identity')]),
 ('NOT(A.B.C).A.B', [('(NOT(A) + NOT(B) + NOT(C)).A.B', "De Morgan's law"), ('A.B.NOT(A) + A.B.NOT(B) + A.B.NOT(C)', 'distributive law'), ('0 + 0 + A.B.NOT(C)', 'complement'), ('A.B.NOT(C)', 'identity')]),
 ('A.NOT(B) + A.B + NOT(A).NOT(B)', [('A.(NOT(B) + B) + NOT(A).NOT(B)', 'distributive law'), ('A + NOT(A).NOT(B)', 'complement and identity'), ('(A + NOT(A)).(A + NOT(B))', 'distributive law'), ('A + NOT(B)', 'complement and identity')]),
 ('NOT(P + Q).NOT(P.Q)', [('NOT(P).NOT(Q).(NOT(P) + NOT(Q))', "De Morgan's law (twice)"), ('NOT(P).NOT(Q).NOT(P) + NOT(P).NOT(Q).NOT(Q)', 'distributive law'), ('NOT(P).NOT(Q) + NOT(P).NOT(Q)', 'idempotent: X.X = X'), ('NOT(P).NOT(Q)', 'idempotent: X + X = X')]),
 ('NOT(NOT(A) + B) + NOT(A + NOT(B)) + A.B', [('A.NOT(B) + NOT(A).B + A.B', "De Morgan's law and double negation"), ('A.NOT(B) + A.B + NOT(A).B + A.B', 'idempotent: A.B = A.B + A.B'), ('A.(NOT(B) + B) + B.(NOT(A) + A)', 'distributive law'), ('A.1 + B.1', 'complement'), ('A + B', 'identity')]),
 ('C.(A + NOT(C)) + NOT(A.C)', [('A.C + C.NOT(C) + NOT(A.C)', 'distributive law'), ('A.C + 0 + NOT(A.C)', 'complement'), ('A.C + NOT(A.C)', 'identity'), ('1', 'complement: P + NOT(P) = 1')]),
]

def marks_for(n):
    return {1: 2, 2: 3, 3: 4, 4: 5, 5: 5}.get(n, 6)

def simp_rows(expr, steps, m):
    rows = [['', "Correct answer by any route earns full marks (different steps, laws or identities are acceptable). With a wrong final answer, award 1 mark for each correct law applied, up to a maximum of %d." % (m - 1)]]
    k = len(steps) - 1
    for i, (line, law) in enumerate(steps[:-1]):
        rows.append(['1' if i < m - 1 else 'ALT 1', '= %s  (%s)' % (line, law)])
    fin = m - min(k, m - 1)
    rows.append([str(fin), '= %s  (%s). Answer: %s' % (steps[-1][0], steps[-1][1], steps[-1][0])])
    return rows

def check_simp():
    for expr, steps in S:
        vs = vars_of(expr)
        prev = expr
        for line, law in steps:
            assert same(prev, line, vs), (expr, prev, line)
            prev = line

STEM = 'Clearly showing each step, simplify the following Boolean expressions using Boolean algebra, identities and De Morgan\'s Law.'
SIMP_SRC = ['2019 C1 Q3', '2020 C1 Q2', '2021 C1 Q4', '2022 C1 Q2', '2023 C1 Q2', '2024 C1 Q5']
EXPL = 'Write one law per line and name it. A correct final answer earns full marks by any route; a wrong one still earns a mark for each correct law used, so never leave the working out.'

# ---------- truth table proofs ----------
# (rule left, rule right, intermediate columns, how it is written in the question)
LAWS = [
 ('A + A.B', 'A', ['A.B'], 'A OR (A AND B) = A'),
 ('A.(A + B)', 'A', ['A + B'], 'A AND (A OR B) = A'),
 ('NOT(A.B)', 'NOT(A) + NOT(B)', ['A.B', 'NOT(A)', 'NOT(B)'], None),
 ('NOT(A + B)', 'NOT(A).NOT(B)', ['A + B', 'NOT(A)', 'NOT(B)'], None),
 ('A.B', 'NOT(NOT(A) + NOT(B))', ['NOT(A)', 'NOT(B)', 'NOT(A) + NOT(B)'], None),
 ('A NOR B', 'NOT(A) AND NOT(B)', ['NOT(A)', 'NOT(B)'], 'A NOR B = NOT A AND NOT B'),
 ('NOT(A NOR B)', 'A OR B', ['A NOR B'], 'NOT (A NOR B) = A OR B'),
 ('A AND (A NAND B)', 'A AND NOT(B)', ['A NAND B', 'NOT(B)'], 'A AND (A NAND B) = A AND NOT B'),
 ('A + NOT(A).B', 'A + B', ['NOT(A)', 'NOT(A).B'], None),
 ('A.(NOT(A) + B)', 'A.B', ['NOT(A)', 'NOT(A) + B'], None),
 ('A XOR B', '(A + B).NOT(A.B)', ['A + B', 'A.B', 'NOT(A.B)'], None),
 ('NOT(A XOR B)', 'A.B + NOT(A).NOT(B)', ['A XOR B', 'A.B', 'NOT(A)', 'NOT(B)', 'NOT(A).NOT(B)'], None),
 ('A.(B + C)', 'A.B + A.C', ['B + C', 'A.B', 'A.C'], None),
 ('A + B.C', '(A + B).(A + C)', ['B.C', 'A + B', 'A + C'], None),
 ('NOT(A + B + C)', 'NOT(A).NOT(B).NOT(C)', ['A + B + C', 'NOT(A)', 'NOT(B)', 'NOT(C)'], None),
 ('NOT(A.B.C)', 'NOT(A) + NOT(B) + NOT(C)', ['A.B.C', 'NOT(A)', 'NOT(B)', 'NOT(C)'], None),
 ('A.B + NOT(A).C + B.C', 'A.B + NOT(A).C', ['A.B', 'NOT(A)', 'NOT(A).C', 'B.C'], None),
 ('(A + B).(NOT(A) + C)', 'A.C + NOT(A).B', ['A + B', 'NOT(A)', 'NOT(A) + C', 'A.C', 'NOT(A).B'], None),
 ('(A.B) + (A.C)', 'A.(B.C)', ['A.B', 'A.C', 'B.C'], None),          # false
 ('NOT(A.B)', 'NOT(A).NOT(B)', ['A.B', 'NOT(A)', 'NOT(B)'], None),     # false
 ('A + (B.C)', '(A + B).C', ['B.C', 'A + B'], None),                  # false
 ('A XOR B', 'NOT(A) XOR NOT(B)', ['NOT(A)', 'NOT(B)'], None),       # true
 ('A NAND (A NAND B)', 'A AND B', ['A NAND B'], None),                # false: equals A + ... check
 ('A NOR (A NOR B)', 'A OR B', ['A NOR B'], None),                    # check
 ('A.1 + 0', 'A + A.A', ['A.1', 'A.A'], None),
 ('A + NOT(A.B)', '1', ['A.B', 'NOT(A.B)'], None),
]

def tt_rows(left, right, inter, vs):
    cols = inter + [left, right]
    head = vs + [c.replace('NOT(A)', 'NOT A').replace('NOT(B)', 'NOT B').replace('NOT(C)', 'NOT C') for c in inter] + ['%s' % left, '%s' % right]
    rows = []
    for bits in itertools.product([0, 1], repeat=len(vs)):
        env = dict(zip(vs, bits))
        rows.append([str(b) for b in bits] + [str(evaluate(c, env)) for c in cols])
    return head, rows

def tt_question(left, right, inter, words):
    vs = vars_of(left, right) or ['A']
    head, rows = tt_rows(left, right, inter, vs)
    holds = same(left, right, vs)
    if not holds:
        bad = next(r for r in rows if r[-1] != r[-2])
        concl = 'the two final columns differ (for example when %s), so the rule is disproved' % ', '.join('%s = %s' % (v, b) for v, b in zip(vs, bad))
    else:
        concl = 'the two final columns are identical for every input, so the rule is proved'
    sch = [['1', 'all %d combinations of %s' % (2 ** len(vs), ', '.join(vs))]]
    for c in inter + [left, right]:
        sch.append(['1', 'correct column for %s' % c])
    sch.append(['', 'Conclusion: ' + concl + '. The finished table is shown in the explanation.'])
    return words or '%s = %s' % (left, right), sch, holds, head, rows

def register(B):
    check_simp()
    rng = random.Random(1201)
    items = list(S)
    # skill: each expression on its own
    for i, (expr, steps) in enumerate(items):
        m = marks_for(len(steps))
        r = {2: 1640, 3: 1700, 4: 1760, 5: 1800, 6: 1840}[m]
        B.add(TOPIC, SIMP, STEM.replace('expressions', 'expression') + '\n' + expr, scheme=simp_rows(expr, steps, m),
              source=SIMP_SRC[i % len(SIMP_SRC)], style='skill', rating=r, tpl='bool_simp', explanation=EXPL)
    # exam: pairs, 8 to 10 marks like the real (a)/(b)
    order = list(range(len(items)))
    rng.shuffle(order)
    pairs = []
    pool = order[:]
    while len(pool) >= 2:
        a = pool.pop()
        mA = marks_for(len(items[a][1]))
        best = None
        for j, b in enumerate(pool):
            t = mA + marks_for(len(items[b][1]))
            if 8 <= t <= 11: best = j; break
        if best is None: best = 0
        pairs.append((a, pool.pop(best)))
    for k, (a, b) in enumerate(pairs):
        pa = items[a]; pb = items[b]
        ma, mb = marks_for(len(pa[1])), marks_for(len(pb[1]))
        r = 1760 + 20 * (ma + mb - 8)
        B.add(TOPIC, SIMP, STEM, parts=[('a', pa[0], simp_rows(pa[0], pa[1], ma)), ('b', pb[0], simp_rows(pb[0], pb[1], mb))],
              source=SIMP_SRC[k % len(SIMP_SRC)], rating=min(r, 1880), tpl='bool_simp_pair', explanation=EXPL)
    # truth tables
    tts = []
    for left, right, inter, words in LAWS:
        tts.append(tt_question(left, right, inter, words))
    for i, (rule, sch, holds, head, rows) in enumerate(tts):
        n = len(head) - len([h for h in head if len(h) == 1])
        fig = svg_tables([('Completed truth table', head, rows)])
        prove = 'Draw a truth table to prove or disprove the following Boolean rule:' if (i % 3 == 0 or not holds) else 'Draw a truth table to prove the following Boolean rule:'
        B.add(TOPIC, TT, prove + '\n' + rule, scheme=sch, source=['2020 C1 Q4', '2023 C1 Q4', '2021 C1 Q11', '2022 C1 Q2', '2019 C1 Q5'][i % 5],
              style='skill', rating=1620 if len(head) <= 5 else 1680, tpl='bool_tt',
              explanation=('Proved.' if holds else 'Disproved.') + ' Build every intermediate column, then compare the last two columns row by row. Completed table:\n' + '\n'.join(' '.join(r) for r in [head] + rows))
    # exam pairs: one two-input rule and one three-input rule (2020 Q4 2 + 6; 2023 Q4 4 + 4)
    two = [t for t in tts if len([h for h in t[3] if len(h) == 1]) == 2]
    three = [t for t in tts if len([h for h in t[3] if len(h) == 1]) == 3]
    combos = [(two[i % len(two)], three[i], '2020 C1 Q4') for i in range(len(three))] + [(two[i], two[i + 1], '2023 C1 Q4') for i in range(0, len(two) - 1, 2)]
    for a, b, src in combos:
        stem = 'Draw a truth table to prove or disprove the following Boolean rules:' if (not a[2] or not b[2]) else 'Draw a truth table to prove the following Boolean rules:'
        B.add(TOPIC, TT, stem, parts=[('a', a[0], a[1]), ('b', b[0], b[1])], source=src,
              rating=1680, tpl='bool_tt_pair', explanation='Completed tables:\n(a) ' + ' | '.join(' '.join(r) for r in [a[3]] + a[4]) + '\n(b) ' + ' | '.join(' '.join(r) for r in [b[3]] + b[4]))
    # 2017 Q7(a): value of P for every input of a gate expression
    GATES = ['(A NOR B) NAND C', '(A XOR B) AND NOT(C)', '(A NAND B) XOR C', 'NOT(A) OR (B NOR C)', '(A OR B) NAND (B OR C)', '(A AND B) NOR (A AND C)', '(NOT(A) AND B) OR (A AND C)', '(A XOR C) NOR B']
    for g in GATES:
        vs = vars_of(g)
        col = table(g, vs)
        ones = [''.join(map(str, bits)) for bits, v in zip(itertools.product([0, 1], repeat=3), col) if v]
        B.add(TOPIC, TT, 'Draw a truth table to show the value of P for all possible values of A, B and C, where:\nP = %s' % g,
              scheme=[['1', 'all 8 combinations of A, B and C'], ['1', 'correct intermediate column(s)'], ['1', 'P column correct for at least 6 rows'], ['1', 'P column fully correct: P = %s for ABC = 000 to 111' % ', '.join(map(str, col))]],
              source='2017 C1 Q7', style='skill', rating=1660, tpl='bool_gate',
              explanation=('P is 1 only for ABC = %s.' % ', '.join(ones)) if len(ones) <= 4 else ('P is 0 only for ABC = %s.' % ', '.join(''.join(map(str, bits)) for bits, v in zip(itertools.product([0, 1], repeat=3), col) if not v)))
    # 2018 Q1: complete the truth table that builds to an identity
    COMPLETE = [['A + B', 'NOT(A + B)', 'NOT(A).NOT(B)', 'NOT(A + B) + NOT(A).NOT(B)'], ['A.B', 'A + A.B', 'A.(A + B)', 'A.B + A'], ['NOT(A)', 'A.NOT(A)', 'A + NOT(A)', 'A.NOT(A) + A'], ['A XOR B', 'A.NOT(B)', 'NOT(A).B', 'A.NOT(B) + NOT(A).B'], ['NOT(B)', 'A + NOT(B)', 'NOT(A + NOT(B))', 'NOT(A).B']]
    for cols in COMPLETE:
        head = ['A', 'B'] + cols
        rows = [[str(a), str(b)] + [str(evaluate(c, {'A': a, 'B': b})) for c in cols] for a, b in itertools.product([0, 1], repeat=2)]
        blank = [['A', 'B'] + cols] and [[r[0], r[1]] + [''] * len(cols) for r in rows]
        B.add(TOPIC, TT, 'Complete the following truth table.', scheme=[['1', '%s: %s' % (c, ', '.join(r[2 + j] for r in rows))] for j, c in enumerate(cols)],
              source='2018 C1 Q1', style='skill', rating=1580, tpl='bool_complete', diagram=svg_tables([('', head, blank)]),
              explanation='Rows in the order AB = 00, 01, 10, 11. Look for an identity: a column that copies an earlier one, or is all 0 or all 1.')
    # masking and XOR (Data representation questions on C1)
    for i in range(18):
        val = rng.randint(1, 254)
        b = format(val, '08b')
        kind = i % 6
        if kind in (0, 1):
            bits = sorted(rng.sample(range(8), 2), reverse=True)
            mask = sum(1 << k for k in bits)
            res = val & mask
            q = 'An 8-bit register holds the value %s (bit 7 on the left, bit 0 on the right).\nDesign a mask and use it to demonstrate how a logical operation can be used to extract the value of bit %d and bit %d.' % (b, bits[0], bits[1])
            sch = [['1', 'mask %s' % format(mask, '08b')], ['1', 'logical operation AND'], ['1', '%s AND %s = %s, which shows bit %d = %d and bit %d = %d' % (b, format(mask, '08b'), format(res, '08b'), bits[0], (val >> bits[0]) & 1, bits[1], (val >> bits[1]) & 1)]]
            src = '2017 C1 Q7'
        elif kind in (2, 3):
            bits = sorted(rng.sample(range(8), 3), reverse=True)
            mask = sum(1 << k for k in bits)
            op, res, verb = (('OR', val | mask, 'set to 1') if kind == 2 else ('XOR', val ^ mask, 'toggled (inverted)'))
            q = 'An 8-bit register holds %s.\nDesign a mask and state the logical operation that will make bits %s %s, leaving the other bits unchanged. Show the result.' % (b, ', '.join(map(str, bits)), verb.split(' (')[0])
            sch = [['1', 'mask %s' % format(mask, '08b')], ['1', 'logical operation %s' % op], ['1', 'result %s %s %s = %s' % (b, op, format(mask, '08b'), format(res, '08b'))]]
            src = '2017 C1 Q7'
        else:
            key = rng.randint(1, 254)
            c = val ^ key
            q = 'Include these two numbers in a worked example to demonstrate how the XOR operation can be used to encrypt and then decrypt data:\ndata %s, key %s' % (b, format(key, '08b'))
            sch = [['1', 'encrypt: %s XOR %s = %s' % (b, format(key, '08b'), format(c, '08b'))], ['1', 'decrypt: %s XOR %s = %s'  % (format(c, '08b'), format(key, '08b'), b)], ['1', 'XOR with the same key twice returns the original data, so the same key both encrypts and decrypts']]
            src = '2019 C1 Q7'
        B.add('Data representation', MASK, q, scheme=sch, source=src, style='skill' if i % 2 else 'exam', rating=1720, tpl='bool_mask',
              explanation='AND with 1 keeps a bit and with 0 clears it; OR with 1 sets a bit; XOR with 1 flips it.')
    # theory
    TH = [
        ('Explain the purpose of a mask when using logical operations on binary data, giving an example of AND, OR and XOR masks.', pts(['a mask is a binary pattern combined with data, bit by bit, to pick out or change chosen bits', 'AND with a mask clears the bits where the mask is 0 and keeps the rest, for example to extract bits', 'OR sets the bits where the mask is 1, for example to turn on a flag', 'XOR inverts the bits where the mask is 1, for example to toggle a bit or encrypt'], 4), '2017 C1 Q7', 1660),
        ("State De Morgan's laws and show how they are used to remove a bar over an expression.", pts(['NOT(A.B) = NOT(A) + NOT(B)', 'NOT(A + B) = NOT(A).NOT(B)', 'break the bar and change the operator under it (AND to OR, OR to AND)'], 3), '2024 C1 Q5', 1600),
        ('Describe the difference between the absorption law and the distributive law, giving an example of each.', pts(['absorption removes a term: A + A.B = A, or A.(A + B) = A', 'distributive law multiplies out or factorises: A.(B + C) = A.B + A.C', 'and its dual A + B.C = (A + B).(A + C)'], 3), '2019 C1 Q3', 1640),
    ]
    for q, sch, src, r in TH:
        B.add(TOPIC, 'Boolean laws', q, scheme=sch, source=src, style='skill', rating=r, tpl='bool_theory')
