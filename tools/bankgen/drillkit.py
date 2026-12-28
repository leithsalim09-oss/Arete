"""Shared by the easy drill modules t_drill2.py to t_drill4.py (28 Dec 2026, docs/mock-bank/drills.md).
Each kind is one question template, one mark scheme template and a table of rows to fill them with. The answers here are the first
working. tools/checks/maths-drills.cjs is the second: it reads the printed question alone and works it out by numbers."""
import hashlib
from fractions import Fraction as Fr
from core import Q, text_key
from fillkit import poly_tight


class Drills:
    def __init__(self): self.RATE, self.items = {}, []

    def topic(self, name): self.now = name

    def add(self, sub, tpl, rate, q, scheme, expl, rows):
        """scheme: 'M1 ...', one string for each mark. {0}, {1}... are the entries of a row"""
        tpl = 'dr_' + tpl
        assert 1100 <= rate <= 1459 and tpl + ':easy' not in self.RATE, tpl  # ratings.py nudges by up to 40 either way
        assert 1 <= len(scheme) <= 3 and len(rows) >= 8, (tpl, len(rows))
        self.RATE[tpl + ':easy'] = rate
        for r in rows:
            r = r if isinstance(r, tuple) else (r,)
            it = Q(self.now, sub, 'easy', q.format(*r), scheme=[s.format(*r).split(' ', 1) for s in scheme], expl=expl.format(*r), style='skill')
            it['tpl'] = tpl; self.items.append(it)

    def register(self, B):
        for it in self.items:
            it = dict(it, scheme=[list(r) for r in it['scheme']]); key = text_key(it)
            assert key not in B.seen, it['q']
            B.seen.add(key); it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]; B.items.append(it)


def fs(v):
    v = Fr(v); return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)
def poly(*c, v='x'):
    """poly(1, -4, 0, 6) -> 'x^3 - 4x^2 + 6'"""
    n = len(c) - 1
    return poly_tight([(a, '' if n - i == 0 else v if n - i == 1 else '%s^%d' % (v, n - i)) for i, a in enumerate(c)]) or '0'
def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): out[i + j] += a * b
    return out
def off(a, v='x'):
    """off(3) -> 'x - 3', the bracket that is 0 at 3"""
    return poly(1, -a, v=v)
def brk(v): return '(%s)' % fs(v) if v < 0 or Fr(v).denominator > 1 else fs(v)
def sq(a, v='x'): return '%s^2' % v if a == 0 else '(%s)^2' % off(a, v)
def P(*c): return '(%s)' % ', '.join(fs(x) for x in c)
def surd(n):
    n = int(n); k = max(d for d in range(1, int(n ** 0.5) + 1) if n % (d * d) == 0); r = n // (k * k)
    return str(k) if r == 1 else ('' if k == 1 else str(k)) + '√%d' % r
def vec(*c):
    """vec(2, -1, 3) -> '2i - j + 3k'"""
    return poly_tight(list(zip(c, 'ijk'))) or '0'
