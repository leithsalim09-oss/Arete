"""Cost and revenue curves of a firm on the 0 to 100 plane, for the market structure topics.

AC = c + k(q - m)^2, so total cost is q times that and marginal cost follows by differentiating. MC therefore cuts AC exactly at
its minimum (q = m, height c). AR = a - bq and MR = a - 2bq."""
from topic import sketch

XL, YL = 'Output', 'Price, costs, revenue'

class Firm:
    def __init__(self, c, k, m, a=None, b=0.0): self.c, self.k, self.m, self.a, self.b = c, k, m, a, b
    def ac(self, q): return self.c + self.k * (q - self.m) ** 2
    def mc(self, q): return self.ac(q) + 2 * self.k * q * (q - self.m)
    def ar(self, q): return self.a - self.b * q
    def mr(self, q): return self.a - 2 * self.b * q
    def best(self):
        """output at which MC (rising) = MR"""
        lo, hi = 2 * self.m / 3, 99.0
        f = lambda q: self.mc(q) - self.mr(q)
        assert f(lo) < 0 < f(hi), (f(lo), f(hi))
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
        return lo
    def tangent(self, q):
        """sets AR to touch AC at output q: normal profit in the long run of monopolistic competition"""
        s = 2 * self.k * (q - self.m); self.a, self.b = self.ac(q) - s * q, -s
        return self

def clip(f, x0, x1, top=94, low=2, n=120):
    """the longest unbroken piece of the curve that stays on the page"""
    best, run = [], []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; y = f(x)
        if low <= y <= top: run.append((x, y))
        else: best, run = max(best, run, key=len), []
    return max(best, run, key=len)

def draw(f, alt, guides=(), pts=(), curves=('AC', 'MC', 'AR', 'MR'), x0=8, x1=92, areas=(), arlab='AR', mr_at=None, notes=(), **o):
    """mr_at = (x, y): writes MR there and not at the end of its line, when a guide would run through it"""
    ls = []
    if 'AC' in curves: ls.append((clip(f.ac, x0, x1), 'AC'))
    if 'MC' in curves: ls.append((clip(f.mc, max(x0, 2 * f.m / 3 - 14), x1), 'MC'))
    if 'AR' in curves: ls.append((clip(f.ar, 0, x1), arlab))
    if 'MR' in curves: ls.append((clip(f.mr, 0, x1), '' if mr_at else 'MR'))
    if mr_at: notes = list(notes) + [(*mr_at, 'MR')]
    return sketch(ls, XL, YL, alt, guides=guides, pts=pts, areas=areas, notes=notes, **o)
