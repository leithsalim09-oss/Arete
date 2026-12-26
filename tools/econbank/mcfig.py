"""Diagrams and number formats shared by the multiple choice files m_*.py. Curves are straight lines at 45 degrees on a
0 to 100 grid, so every crossing point is exact: demand y = 100 + d - x, supply y = x + s."""
from topic import *

PC0 = lambda v: fmt(v, 0) + '%'
PC1 = lambda v: fmt(v, 1) + '%'
SP0 = lambda v: fmt(v, 0, True) + '%'
SP1 = lambda v: fmt(v, 1, True) + '%'
E1 = lambda v: fmt(v, 1, True)
E2 = lambda v: fmt(v, 2, True)
P0 = lambda v: money(v, 0)
P2 = lambda v: money(v, 2)
TH = lambda v: num(v)
N1 = lambda v: fmt(v, 1)
N2 = lambda v: fmt(v, 2)
BN = lambda v: ('−' if v < 0 else '') + '£%s billion' % num(abs(F(v)))
MN = lambda v: ('−' if v < 0 else '') + '£%s million' % num(abs(F(v)))
UP = lambda v: ('No change' if v == 0 else 'A %s of %s' % ('rise' if v > 0 else 'fall', fmt(abs(F(v)), 1) + '%'))

def dem(d=0):
    a, b = max(6, 6 + d), min(94, 94 + d)
    return [(a, 100 + d - a), (b, 100 + d - b)]
def sup(s=0):
    a, b = max(6, 6 - s), min(94, 94 - s)
    return [(a, a + s), (b, b + s)]
def cross(d, s): x = (100 + d - s) / 2; return x, x + s

def _marks(eq):
    """guides for equilibria (x, y, x label, y label): points that share a coordinate share one label, such as 'Q1, Q2'"""
    out = []
    for i, (x, y, q, p) in enumerate(eq):
        ql = None if any(e[0] == x for e in eq[:i]) else ', '.join(e[2] for e in eq if e[0] == x)
        pl = None if any(e[1] == y for e in eq[:i]) else ', '.join(e[3] for e in eq if e[1] == y)
        out.append((x, y, ql if ql else '', pl if pl else ''))
    return out

def ds(xl, yl, alt, d=(0,), s=(0,), dn=None, sn=None, eq=(), names=None, extra=(), areas=(), pts=(), guides=()):
    """d, s: shifts of the demand and supply curves drawn; eq: pairs (index of d, index of s) marked with guides P1 Q1, P2 Q2 ..."""
    dn = dn or (['D'] if len(d) == 1 else ['D%d' % (i + 1) for i in range(len(d))])
    sn = sn or (['S'] if len(s) == 1 else ['S%d' % (i + 1) for i in range(len(s))])
    ls = [(dem(v), n) for v, n in zip(d, dn)] + [(sup(v), n) for v, n in zip(s, sn)] + list(extra)
    g, w = list(guides), 'W' if 'age' in yl else 'P'
    g += _marks([cross(d[i], s[j]) + (names[k] if names else ('Q%d' % (k + 1), w + '%d' % (k + 1))) for k, (i, j) in enumerate(eq)])
    return sketch(ls, xl, yl, alt, guides=g, areas=areas, pts=pts)

def adas(alt, ad=(0,), sras=(), lras=(), eq=(), pts=()):
    """aggregate demand and supply; lras: x positions of vertical curves"""
    ls = [(dem(v), 'AD' if len(ad) == 1 else 'AD%d' % (i + 1)) for i, v in enumerate(ad)]
    ls += [(sup(v), 'SRAS' if len(sras) == 1 else 'SRAS%d' % (i + 1)) for i, v in enumerate(sras)]
    ls += [([(x, 0), (x, 95)], 'LRAS' if len(lras) == 1 else 'LRAS%d' % (i + 1), -14, -5) for i, x in enumerate(lras)]
    g = _marks([(x, y, 'Y%d' % (k + 1), 'P%d' % (k + 1)) for k, (x, y) in enumerate(eq)])
    return sketch(ls, 'Real GDP', 'Price level', alt, guides=g, pts=pts)

def smooth(pts, n=8):
    """points along a smooth curve through pts (Catmull-Rom), so that a drawn curve has no corners"""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for k in range(n):
            t = k / n
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return out + [tuple(pts[-1])]

def cycle(trend, actual, pts, alt):
    """actual and trend real GDP over time, in units 0 to 100"""
    return sketch([(trend, 'Trend', -14, 20, True), (smooth(actual), 'Actual', -44, -2)], 'Time', 'Real GDP', alt, pts=pts, origin=False)

_tab = tab
def tab(head, *rows):
    """a value table with real minus signs"""
    return _tab(head, *[[('−' + str(c)[1:]) if str(c)[:1] == '-' and str(c)[1:2].isdigit() else c for c in r] for r in rows])
