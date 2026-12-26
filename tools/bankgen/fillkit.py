"""Shared helpers for the grade fill modules (t_fill*.py, 26 Dec 2026, docs/mock-bank/grade-fill.md)."""
import hashlib
import math
import re
from sympy import Rational as R_, sqrt, nsimplify, simplify, S
from core import text_key, half_up
from t_mock184 import fr, pfr, poly_txt
from t_mockspec2 import item, E, pline, sgnum

NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'
NG = '(Solutions based entirely on graphical or numerical methods are not acceptable.)'


def quad(f, a, b, n=4000):
    """Simpson's rule on a python function: the second check on every exact integral"""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def near(a, b, tol=1e-6):
    assert abs(float(a) - float(b)) < tol * max(1, abs(float(b))), (float(a), float(b))


def dp(v, d):
    """d decimal places, refusing a value too close to a rounding boundary to be fair"""
    f = abs(float(v)) * 10 ** d
    assert abs(f - math.floor(f) - 0.5) > 0.008, ("boundary", float(v), d)
    return half_up(v, d)


def sf(v, n=3):
    v = float(v)
    return dp(v, max(0, n - 1 - math.floor(math.log10(abs(v)))))


def wk(v, n=3):
    """n significant figures for a line of working, where a rounding boundary does no harm"""
    v = float(v)
    return half_up(v, max(0, n - 1 - math.floor(math.log10(abs(v)))))


def br(v):
    """a coefficient in front of brackets or a letter: 1 -> '', -1 -> '-', 3/4 -> '(3/4)'"""
    v = nsimplify(v); s = fr(v)
    return '' if v == 1 else '-' if v == -1 else ('-(%s)' % s[1:] if v < 0 else '(%s)' % s) if '/' in s else s


def sd(e):
    """exact surd as exam text with the integer first: 4*sqrt(3) -> 4√3, sqrt(3)/2 -> √3/2"""
    return E(simplify(e))


def P(v):
    """a multiple of pi as text: 1/2 -> 'π/2', 3 -> '3π', 2/3 -> '2π/3'"""
    v = nsimplify(v)
    if v == 0: return '0'
    n = '' if abs(v.p) == 1 else str(abs(v.p))
    return ('-' if v < 0 else '') + n + 'π' + ('' if v.q == 1 else '/%d' % v.q)


def degs(vals, d=1):
    """angles as a list: exact ones without decimals, the rest to d dp"""
    out = []
    for v in sorted(float(a) for a in vals):
        out.append('%d°' % round(v) if abs(v - round(v)) < 1e-7 else dp(v, d) + '°')
    return ', '.join(out)


def rads(vals, d=2):
    return ', '.join(dp(v, d) for v in sorted(float(a) for a in vals))


def roots_of(f, a, b, n=20000, skip=()):
    """every simple sign-change root of f in the open interval (a, b), by scan and bisection; poles are ignored"""
    out = []; h = (b - a) / n; e = 1e-9 * (b - a)
    xs = [a + e + (b - a - 2 * e) * i / n for i in range(n + 1)]
    def g(v):
        try: return f(v)
        except (ZeroDivisionError, ValueError, OverflowError): return None
    for p, q in zip(xs, xs[1:]):
        u, w = g(p), g(q)
        if u is None or w is None or u * w > 0: continue
        for _ in range(80):
            m = (p + q) / 2; v = g(m)
            if v is None: break
            if u * v <= 0: q = m
            else: p, u = m, v
        v = g((p + q) / 2)
        if v is not None and abs(v) < 1e-6 and not (out and abs(out[-1] - p) < h / 10): out.append((p + q) / 2)
    return out


def same(a, b, tol=1e-5):
    a, b = sorted(float(v) for v in a), sorted(float(v) for v in b)
    assert len(a) == len(b) and all(abs(p - q) < tol for p, q in zip(a, b)), (a, b)


def trig(s):
    """cos^2x -> cos^2 x (item() closes that gap up)"""
    return re.sub(r'\b(sin|cos|tan|sec|cosec|cot)\^(\d)(?=\d*[a-zθ(])', r'\1^\2 ', s).replace('  (', ' (')


class Fill:
    """one module's families: T fixes topic, sub-topic, name, rating and source for a kind, then it is called once per question"""
    def __init__(self):
        self.fams, self.RATE = [], {}

    def kind(self, topic, sub, tpl, rate, source):
        self.RATE[tpl + ':exam'] = rate
        def mk(q, parts, expl, diagram=None, src=None):
            if parts and isinstance(parts[0], list): parts = [('', parts)]
            it = item(topic, sub, rate, q, parts=parts, source=src or source, tpl=tpl, expl=expl, diagram=diagram)
            it['q'], it['explanation'] = trig(it['q']), trig(it['explanation'])
            for p_ in it['parts']:
                p_['q'] = trig(p_['q'])
                for r_ in p_['scheme']: r_[1] = trig(r_[1])
            return it
        return mk

    def fam(self, f):
        self.fams.append(f); return f

    def register(self, B):
        for f in self.fams:
            its = f()
            assert its, f.__name__
            for it in its:
                key = text_key(it)
                if key in B.seen: continue
                B.seen.add(key); it.pop('_r', None)
                it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
                B.items.append(it)


def poly_tight(terms):
    """'3n^2 + 5n', with no gap between a number and its letter"""
    import re
    return re.sub(r'(?<=\d) (?=[a-zA-Zα-ω])', '', poly_txt(terms))
