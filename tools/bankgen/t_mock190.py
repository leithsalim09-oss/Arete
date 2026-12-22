"""Maths mock bank: 1.9.0 Locating roots (22 Dec 2026).
Every real 1.9.0 question is already twinned in another topic (2018 P1 Q4 in 1.9.1, 2019 P1 Q2 in 1.5.6, 2019 P2 Q11,
2021 Nov P1 Q4 and 2023 P1 Q15 in 1.7.3/1.7.4, 2022 P2 Q6 and 2024 P1 Q3 in 1.9.2), so this topic is all spec 9.1
fill (docs/maths-spec-coverage.md), written in the layout of 2024 P1 Q3 and 2021 Nov P1 Q4:
- root in an interval by a change of sign, then the root to 2 or 3 dp from a narrower interval;
- where two curves meet: rearrange to f(x) = 0 and locate the root;
- checking a claimed root to a given accuracy (some claims are wrong);
- failure: an even number of roots (no sign change over a wide interval), found with the minimum point;
- failure: a sign change across a vertical asymptote that is not a root.
Every value is computed in full precision; the true roots are found by bisection and checked against the interval."""
import math
import re
from core import Q, text_key

T = '1.9.0 Locating roots'
CHG, FAIL = 'Change of sign', 'When change of sign fails'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    fx = lambda s_: re.sub(r'(?<![_\d.^])(\d+) ([x])\b', r'\1\2', s_)
    q = fx(q); expl = fx(expl)
    parts = [(fx(a), [[c, fx(d)] for c, d in b]) for a, b in parts] if parts else parts
    if scheme: scheme = [[c, fx(d)] for c, d in scheme]
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def v4(v):
    """a value as a student would write it: 3 sf, or 4 dp when small"""
    if v == 0: return '0'
    if abs(v - round(v)) < 1e-9 and abs(v) < 1e6: return str(int(round(v)))
    if abs(v) < 0.01:
        d = 2 - int(math.floor(math.log10(abs(v))))
        return '%.*f' % (d, v)
    d = max(0, 2 - int(math.floor(math.log10(abs(v)))))
    return '%.*f' % (d, v)


def sgn(v):
    return '> 0' if v > 0 else '< 0'


def roots(f, a, b, n=4000):
    out = []
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    for p, q in zip(xs, xs[1:]):
        fp, fq = f(p), f(q)
        if fp == 0: out.append(p)
        elif fp * fq < 0:
            lo, hi = p, q
            for _ in range(80):
                m = (lo + hi) / 2
                if f(lo) * f(m) <= 0: hi = m
                else: lo = m
            out.append((lo + hi) / 2)
    return out


def g(v):
    return ('%g' % v)


def sx(c, body):
    """coefficient c times body, as a term after a sign"""
    if c == 1: return body
    return '%g%s%s' % (c, ' ' if body[:1].isalpha() and body[:1] != 'x' else '', body)


def term(c, body, first=False):
    s = '-' if c < 0 else '+'
    a = abs(c)
    t_ = sx(a, body) if body else g(a)
    if first: return ('-' if c < 0 else '') + t_
    return ' %s %s' % (s, t_)


# function bank: (text, callable, domain low) -- continuous on the intervals used
def funcs():
    L = []
    for a, b in [(5, 3), (4, 2), (6, 5), (7, 4), (3, 7), (8, 3), (5, 9), (9, 4)]:
        L.append(('x^3' + term(-a, 'x') + term(-b, ''), lambda x, a=a, b=b: x ** 3 - a * x - b, None))
    for a, b in [(2, 5), (3, 4), (1, 6), (4, 3), (2, 9)]:
        L.append(('x^3' + term(a, 'x^2') + term(-b, ''), lambda x, a=a, b=b: x ** 3 + a * x * x - b, None))
    for a, b in [(1, 4), (2, 7), (3, 5), (1, 9), (2, 3)]:
        L.append(('ln x' + term(a, 'x') + term(-b, ''), lambda x, a=a, b=b: math.log(x) + a * x - b, 0.01))
    for a, b in [(3, 1), (4, 2), (5, 0), (6, 3), (2, 4)]:
        L.append(('e^x' + term(-a, 'x') + (term(-b, '') if b else ''), lambda x, a=a, b=b: math.exp(x) - a * x - b, None))
    for a, b in [(2, 1), (3, 2), (1, 3), (4, 1)]:
        L.append(('x^2' + term(-a, '') + term(-b, 'cos x'), lambda x, a=a, b=b: x * x - a - b * math.cos(x), None))
    for a, b in [(5, 2), (3, 6), (7, 3)]:
        L.append(('2^x' + term(-a, 'x') + term(-b, ''), lambda x, a=a, b=b: 2 ** x - a * x - b, None))
    for a, b in [(3, 2), (5, 4), (2, 6)]:
        L.append(('x e^(%gx)' % (1 / a) if False else 'xe^(x/%d)' % a + term(-b, ''), lambda x, a=a, b=b: x * math.exp(x / a) - b, None))
    for a in [2, 3, 5]:
        L.append(('√x' + term(-1, 'x/%d' % a) + term(-1, ''), lambda x, a=a: math.sqrt(x) - x / a - 1, 0)) if a >= 5 else None
    return L


def nice_interval(r, width):
    """the interval [p, p + width] holding r, with r not too near an end"""
    p = math.floor(r / width) * width
    p = round(p, 2)
    return p, round(p + width, 2)


# ---------------------------------------------------------------- spec 9.1: root in an interval, then to 2/3 dp
def f_interval():
    out = []
    for i, (txt, f, lo) in enumerate(funcs()):
        rs = [r for r in roots(f, -4 if lo is None else max(lo, 0.05), 8) if (lo is None or r > lo)]
        if not rs: continue
        r = max(rs)
        if abs(r) < 0.3: continue
        width = 1 if i % 2 == 0 else 0.1
        a, b = nice_interval(r, width)
        if len([s for s in rs if a <= s <= b]) != 1: continue
        if min(abs(r - a), abs(r - b)) < 0.02 * width: continue
        if lo is not None and a <= lo: continue
        dp = 2 if i % 3 else 3
        rr = round(r, dp)
        h = 0.5 * 10 ** -dp
        if abs(r - rr) > 0.8 * h: continue
        fa, fb, fl, fh = f(a), f(b), f(rr - h), f(rr + h)
        dom = ', x > 0' if lo is not None else ''
        if 'cos' in txt: dom += ', where x is in radians'
        q = 'f(x) = %s%s' % (txt, dom)
        parts = [('Show that the equation f(x) = 0 has a root α in the interval [%s, %s].' % (g(a), g(b)),
                  [['M1', 'attempts f(%s) and f(%s)' % (g(a), g(b))],
                   ['A1', 'f(%s) = %s %s and f(%s) = %s %s; sign change and f is continuous, so α lies in [%s, %s]' % (g(a), v4(fa), sgn(fa), g(b), v4(fb), sgn(fb), g(a), g(b))]]),
                 ('Show that α = %.*f correct to %d decimal places.' % (dp, rr, dp),
                  [['M1', 'chooses the interval [%.*f, %.*f] and finds f at both ends' % (dp + 1, rr - h, dp + 1, rr + h)],
                   ['A1', 'f(%.*f) = %s, f(%.*f) = %s; sign change (and f continuous) so α = %.*f to %d dp' % (dp + 1, rr - h, v4(fl), dp + 1, rr + h, v4(fh), dp, rr, dp)]])]
        out.append(item(CHG, 1600, q, parts=parts, source='Spec 9.1 (sign change to locate a root; layout of 2024 P1 Q3)', tpl='mks_root_int',
                        expl='f(%s) and f(%s) have opposite signs and f is continuous there, so the root lies between them. For %d dp the test interval is %.*f to %.*f: the root is %.6f.' % (g(a), g(b), dp, dp + 1, rr - h, dp + 1, rr + h, r)))
    return out


# ---------------------------------------------------------------- spec 9.1: two curves meet
MEET = [('y = ln x', 'y = %d - x', lambda x, k: math.log(x) - k + x, 'ln x + x - %d', [4, 5, 6, 7]),
        ('y = e^x', 'y = %d - x^2', lambda x, k: math.exp(x) - k + x * x, 'e^x + x^2 - %d', [3, 5, 6, 8]),
        ('y = √x', 'y = %d/x^2', lambda x, k: math.sqrt(x) - k / x ** 2, '√x - %d/x^2', [3, 5, 10, 20]),
        ('y = 2^x', 'y = %d - 3x', lambda x, k: 2 ** x - k + 3 * x, '2^x + 3x - %d', [7, 10, 13, 20]),
        ('y = x^3', 'y = %d + 2x', lambda x, k: x ** 3 - k - 2 * x, 'x^3 - 2x - %d', [3, 9, 15]),
        ('y = 3 cos x', 'y = x/%d', lambda x, k: 3 * math.cos(x) - x / k, '3 cos x - x/%d', [2, 3])]


def f_meet():
    out = []
    for c1, c2f, f0, htxt, ks in MEET:
        for k in ks:
            f = lambda x, k=k: f0(x, k)
            lo = 0.05 if ('ln' in c1 or '√' in c1) else 0.0
            rs = [r for r in roots(f, lo, 6)]
            if len(rs) != 1: continue
            r = rs[0]
            a = math.floor(r * 10) / 10
            b = round(a + 0.1, 1)
            a = round(a, 1)
            if min(r - a, b - r) < 0.004: continue
            fa, fb = f(a), f(b)
            dom = ' x > 0' if lo else ' x ≥ 0'
            c2 = c2f % k
            q = 'The curves with equations\n%s and %s\nwhere%s%s, meet at a single point P with x coordinate α.' % (c1, c2, dom, ' and x is in radians' if 'cos' in c1 else '')
            parts = [('Using a suitable function f(x), show that α lies between %s and %s.' % (g(a), g(b)),
                      [['M1', 'forms f(x) = %s (or its negative) and attempts f(%s) and f(%s)' % (htxt % k, g(a), g(b))],
                       ['A1', 'f(%s) = %s and f(%s) = %s; sign change and f is continuous, so %s < α < %s' % (g(a), v4(fa), g(b), v4(fb), g(a), g(b))]]),
                     ('Explain why a sign change on its own would not show a root if f were not continuous on the interval.',
                      [['B1', 'f could jump across an asymptote (a discontinuity) between the two values without ever being 0']])]
            out.append(item(CHG, 1620, q, parts=parts, source='Spec 9.1 (sign change at an intersection; layout of 2019 P1 Q2)', tpl='mks_root_meet',
                            expl='At P the two y values are equal, so α is a root of f(x) = %s = 0. f(%s) and f(%s) have opposite signs and f is continuous, so α ≈ %.4f lies between them.' % (htxt % k, g(a), g(b), r)))
    return out


# ---------------------------------------------------------------- spec 9.1: check a claimed root
def f_claim():
    out = []
    bank = funcs()
    picks = [(0, 1), (2, -1), (5, 0), (8, 1), (13, -1), (14, 0), (18, 1), (19, -1), (22, 0), (25, 1), (6, -1), (16, 0)]
    for idx, shift in picks:
        if idx >= len(bank): continue
        txt, f, lo = bank[idx]
        rs = [r for r in roots(f, -4 if lo is None else max(lo, 0.05), 8)]
        if not rs: continue
        r = max(rs)
        rr = round(r, 2)
        if abs(r - rr) > 0.004: continue
        claim = round(rr + 0.01 * shift, 2)
        h = 0.005
        fl, fh = f(claim - h), f(claim + h)
        ok = fl * fh < 0
        assert ok == (shift == 0)
        dom = ', x > 0' if lo is not None else ''
        pos = [z for z in rs if z > 1e-6]
        phrase = 'exactly one positive root' if len(pos) == 1 else 'a largest root'
        if len(rs) == 1: phrase = 'exactly one real root'
        if 'cos' in txt: dom += ', where x is in radians'
        q = 'f(x) = %s%s\nThe equation f(x) = 0 has %s α. A student claims that α = %.2f correct to 2 decimal places.' % (txt, dom, phrase, claim)
        verdict = ('sign change, so α lies in [%.3f, %.3f] and the claim is correct' % (claim - h, claim + h)) if ok else \
                  ('no sign change, so α is not in [%.3f, %.3f] and the claim is wrong' % (claim - h, claim + h))
        parts = [('Determine, with a reason, whether the student is correct.',
                  [['M1', 'chooses the interval [%.3f, %.3f] and finds f at both ends' % (claim - h, claim + h)],
                   ['A1', 'f(%.3f) = %s and f(%.3f) = %s' % (claim - h, v4(fl), claim + h, v4(fh))],
                   ['A1', verdict + (' (in fact α = %.2f)' % rr if not ok else '')]])]
        out.append(item(CHG, 1640, q, parts=parts, source='Spec 9.1 (sign change to check accuracy; layout of 2024 P1 Q3)', tpl='mks_root_claim',
                        expl='Every number that rounds to %.2f lies between %.3f and %.3f, so test f at those two ends. %s' % (claim, claim - h, claim + h,
                             'They differ in sign, so the claim holds.' if ok else 'They have the same sign, so there is no root there: α = %.4f, which rounds to %.2f.' % (r, rr))))
    return out


# ---------------------------------------------------------------- spec 9.1 failure: even number of roots
def f_even():
    out = []
    # f(x) = e^(x) - kx (two roots, minimum at ln k) and f(x) = x^2 - k ln x? keep to e^x - kx + c
    for k, c, a, b in [(4, 0, 0, 3), (5, 0, 0, 3), (6, 0, 0, 4), (8, 0, 0, 4), (5, 1, 0, 3), (7, 2, 0, 4), (9, 0, 0, 5), (10, 3, 0, 5),
                       (3, -1, 0, 2), (12, 0, 0, 5)]:
        f = lambda x, k=k, c=c: math.exp(x) - k * x + c
        rs = roots(f, a, b)
        if len(rs) != 2: continue
        fa, fb = f(a), f(b)
        if fa * fb < 0: continue
        m = math.log(k)
        fm = k - k * m + c
        if fm >= 0: continue
        ctxt = term(c, '') if c else ''
        q = 'f(x) = e^x - %dx%s' % (k, ctxt)
        parts = [('Show that f(%d) and f(%d) have the same sign.' % (a, b),
                  [['B1', 'f(%d) = %s and f(%d) = %s, both %s' % (a, v4(fa), b, v4(fb), 'positive' if fa > 0 else 'negative')]]),
                 ('Find the exact coordinates of the turning point of y = f(x) and show that it is a minimum.',
                  [['M1', "f'(x) = e^x - %d = 0" % k], ['A1', 'x = ln %d, y = %d - %d ln %d%s' % (k, k + c, k, k, '')],
                   ['B1', "f''(x) = e^x > 0, so a minimum"]]),
                 ('Hence explain why the equation f(x) = 0 has two roots in the interval [%d, %d], even though f(%d) and f(%d) have the same sign.' % (a, b, a, b),
                  [['M1', 'f(ln %d) = %s < 0, between the two positive end values' % (k, v4(fm))],
                   ['A1', 'f changes sign twice (down through 0 and back up), so two roots; a single sign test on a wide interval misses an even number of roots']])]
        out.append(item(FAIL, 1700, q, parts=parts, source='Spec 9.1 (sign change fails: an even number of roots; layout of 2021 Nov P1 Q4)', tpl='mks_root_even',
                        expl='Both ends are positive but the minimum at x = ln %d ≈ %.3f is f = %.4f < 0, so the curve dips below the x-axis and comes back: roots at x ≈ %.3f and %.3f.' % (k, m, fm, rs[0], rs[1])))
    # quadratic-shaped polynomial version: f(x) = x^3 - px + q with two roots in [a, b]
    for p, qq, a, b in [(7, 6, 0, 3), (12, 15, 1, 4), (6, 4, 0, 3), (10, 11, 1, 4), (13, 13, 1, 4), (9, 9, 1, 3), (15, 20, 1, 4), (8, 7, 0, 3)]:
        f = lambda x, p=p, qq=qq: x ** 3 - p * x + qq
        rs = roots(f, a, b)
        if len(rs) != 2: continue
        fa, fb = f(a), f(b)
        if fa * fb <= 0: continue
        mid = [round(a + (b - a) * i / 10, 1) for i in range(1, 10)]
        mids = [m_ for m_ in mid if f(m_) < 0 and float(m_).is_integer() is False]
        integer_mid = [m_ for m_ in range(a + 1, b) if f(m_) < 0]
        mm = integer_mid[0] if integer_mid else (mids[len(mids) // 2] if mids else None)
        if mm is None: continue
        fmm = f(mm)
        q = 'f(x) = x^3 - %dx + %d' % (p, qq)
        parts = [('Show that f(%d) and f(%d) have the same sign.' % (a, b),
                  [['B1', 'f(%d) = %s and f(%d) = %s' % (a, v4(fa), b, v4(fb))]]),
                 ('A student says that this shows f(x) = 0 has no roots between x = %d and x = %d. By finding f(%s), show that the student is wrong.' % (a, b, g(mm)),
                  [['M1', 'f(%s) = %s' % (g(mm), v4(fmm))], ['A1', 'sign changes from %d to %s and from %s to %d, so (f continuous) at least two roots in [%d, %d]' % (a, g(mm), g(mm), b, a, b)]]),
                 ('Explain why the student\'s method failed.',
                  [['B1', 'there are an even number of roots in the interval, so the sign at the two ends is the same']])]
        out.append(item(FAIL, 1620, q, parts=parts, source='Spec 9.1 (sign change fails: an even number of roots; layout of 2024 P1 Q3)', tpl='mks_root_evenpoly',
                        expl='f(%d) and f(%d) are both positive but f(%s) is negative, so the curve crosses the x-axis twice: x ≈ %.3f and %.3f.' % (a, b, g(mm), rs[0], rs[1])))
    return out


# ---------------------------------------------------------------- spec 9.1 failure: asymptote
def f_asym():
    out = []
    # f(x) = k/(dx - e) + m: asymptote x = e/d inside [a, b]; root at x = (e - k/m)/d outside
    for k, d, e, m, a, b in [(1, 1, 3, 1, 2, 4), (2, 1, 5, 1, 4, 6), (3, 2, 5, 2, 2, 3), (1, 2, 3, 1, 1, 2), (4, 1, 2, 2, 1, 3), (2, 3, 4, 1, 1, 2),
                             (5, 2, 7, 2, 3, 4), (3, 1, 4, 3, 3, 5), (6, 1, 3, 2, 2, 4), (1, 1, 6, 2, 5, 7),
                             (3, 1, 5, 1, 4, 6), (5, 1, 4, 1, 3, 5), (4, 3, 5, 1, 1, 2), (7, 2, 9, 1, 4, 5), (2, 1, 7, 1, 6, 8), (9, 2, 5, 3, 2, 3)]:
        f = lambda x, k=k, d=d, e=e, m=m: k / (d * x - e) + m
        asy = e / d
        if not (a < asy < b): continue
        fa, fb = f(a), f(b)
        if fa * fb >= 0: continue
        root = (e - k / m) / d
        if a <= root <= b: continue
        den = ('%dx - %d' % (d, e)) if d != 1 else ('x - %d' % e)
        q = 'f(x) = %d/(%s) + %d, x ≠ %s' % (k, den, m, g(asy) if d == 1 or e % d == 0 else '%d/%d' % (e, d))
        rtxt = ('%g' % root) if abs(root * 6 - round(root * 6)) < 1e-9 and float(root).is_integer() else '(%d - %s)/%d' % (e, '%d/%d' % (k, m) if k % m else '%d' % (k // m), d) if d != 1 else ('%g' % root if abs(root - round(root, 2)) < 1e-9 else '%d - %d/%d' % (e, k, m))
        from fractions import Fraction as Fr
        rf = (Fr(e) - Fr(k, m)) / d
        rtxt = str(rf) if rf.denominator == 1 else '%d/%d' % (rf.numerator, rf.denominator)
        parts = [('Show that f(%d) and f(%d) have opposite signs.' % (a, b),
                  [['B1', 'f(%d) = %s and f(%d) = %s' % (a, v4(fa), b, v4(fb))]]),
                 ('Explain why the equation f(x) = 0 does not have a root in the interval [%d, %d].' % (a, b),
                  [['B1', 'f is not continuous on [%d, %d]: there is a vertical asymptote at x = %s, where the sign changes' % (a, b, g(asy) if d == 1 else '%d/%d' % (e, d))]]),
                 ('Solve f(x) = 0, giving your answer as an exact value.',
                  [['M1', '%d/(%s) = -%d so %s = %s' % (k, den, m, den, str(Fr(-k, m)))],
                   ['A1', 'x = %s' % rtxt]])]
        out.append(item(FAIL, 1640, q, parts=parts, source='Spec 9.1 (sign change fails: an asymptote; layout of 2024 P1 Q3)', tpl='mks_root_asym',
                        expl='The sign changes because f jumps from -∞ to +∞ across the asymptote x = %s, not because the curve crosses the x-axis. The only root is x = %s, outside [%d, %d].' % (g(asy) if d == 1 else '%d/%d' % (e, d), rtxt, a, b)))
    return out


def fr_txt(a, b):
    return '%d/%d' % (a, b)


FAMILIES = [f_interval, f_meet, f_claim, f_even, f_asym]
TPL_RATE = {'mks_root_int': 1600, 'mks_root_meet': 1620, 'mks_root_claim': 1640, 'mks_root_even': 1700, 'mks_root_evenpoly': 1620, 'mks_root_asym': 1640}
for _k, _v in TPL_RATE.items(): RATE[_k + ':exam'] = _v


def all_items():
    out = []
    for fam in FAMILIES:
        out.extend(fam())
    return out


def register(B):
    import hashlib
    for it in all_items():
        key = text_key(it)
        if key in B.seen: continue
        B.seen.add(key)
        assert TPL_RATE[it['tpl']] == it.pop('_r')
        it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
        B.items.append(it)
