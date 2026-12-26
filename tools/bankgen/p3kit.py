"""Shared helpers for the Paper 3 modules (t_p3*.py, 26 Dec 2026, docs/paper3-guide.md): distributions, tests, tables and figures.
Probabilities come from scipy. A test whose probability is too close to its level to be fair is refused."""
import math
from scipy.stats import norm, binom, t as _t
from core import half_up, num
import svgfig

G = 9.8
g_ = lambda v: '%g' % v
d4 = lambda v: half_up(v, 4)
n3 = lambda v: num(v, 3)
n2 = lambda v: num(v, 2)
bp = lambda k, n, p: float(binom.pmf(k, n, p))
bc = lambda k, n, p: float(binom.cdf(k, n, p))
N_lt = lambda x, m, s: float(norm.cdf(x, m, s))
N_gt = lambda x, m, s: float(norm.sf(x, m, s))
N_inv = lambda p, m=0, s=1: float(norm.ppf(p, m, s))
STEPS = ('You should\n- state your hypotheses clearly\n- use a %s%% level of significance')


def fair(tail, a):
    """is it significant? refuses a close call"""
    assert abs(tail - a) > .0015, ('close', tail, a)
    return tail < a


def rcrit(n, a=.05):
    """critical value of the product moment correlation coefficient for one tail a, as in the booklet's table"""
    t = _t.ppf(1 - a, n - 2)
    return half_up(t / math.sqrt(n - 2 + t * t), 4)


assert rcrit(10) == '0.5494' and rcrit(24) == '0.3438' and rcrit(30, .025) == '0.3610'


def evid(rej): return 'sufficient evidence' if rej else 'insufficient evidence'
def cmpr(p, a, rej): return '%s %s %s, so the result is %ssignificant' % (p, '<' if rej else '>', a, '' if rej else 'not ')


# ---------------------------------------------------------------- figures
def _svg(W, H, body, w=None):
    return '\n'.join([svgfig.HEAD.format(W=W, H=H, w=w or int(W * 1.4))] + body + ['</svg>'])


def T(x, y, s, it=False, a='middle', size=None):
    return '<text x="%.1f" y="%.1f" text-anchor="%s"%s%s>%s</text>' % (x, y, a, ' font-style="italic"' if it else '', ' font-size="%s"' % size if size else '', s)


def L(x1, y1, x2, y2, w=1.4, dash=False, ar=False, col='#000'):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s%s/>' % (x1, y1, x2, y2, col, w, ' stroke-dasharray="5,4"' if dash else '', ' marker-end="url(#ar)"' if ar else '')


def C(x, y, r, fill='none', w=1.4): return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#000" stroke-width="%s"/>' % (x, y, r, fill, w)
def Pg(pts, fill='none', w=1.4): return '<path d="M%s Z" fill="%s" stroke="#000" stroke-width="%s"/>' % (' L'.join('%.1f,%.1f' % p for p in pts), fill, w)



def lab(x, y, s):
    """a region label: letters in italics, numbers upright"""
    return T(x, y, s, str(s)[:1].isalpha())


def venn3(names, r):
    """three overlapping sets. r: only1, only2, only3, 12, 13, 23, 123, out"""
    b = ['<rect x="8" y="8" width="344" height="254" fill="none" stroke="#000" stroke-width="1.4"/>', C(140, 105, 72), C(220, 105, 72), C(180, 172, 72)]
    b += [T(78, 45, names[0], True), T(282, 45, names[1], True), T(262, 236, names[2], True)]
    for (x, y), s in zip([(108, 98), (252, 98), (180, 212), (180, 78), (134, 148), (226, 148), (180, 132), (322, 248)], r): b.append(lab(x, y, s))
    return _svg(360, 270, b)


def venn_chain(names, r):
    """A and B overlap, B and C overlap, A and C do not. r: A only, AB, B only, BC, C only, outside"""
    b = ['<rect x="8" y="8" width="394" height="184" fill="none" stroke="#000" stroke-width="1.4"/>', C(110, 105, 66), C(205, 105, 66), C(300, 105, 66)]
    b += [T(62, 40, names[0], True), T(205, 32, names[1], True), T(348, 40, names[2], True)]
    for (x, y), s in zip([(82, 110), (157, 110), (205, 110), (253, 110), (328, 110), (378, 180)], r): b.append(lab(x, y, s))
    return _svg(410, 200, b)


def boxplot(lo, q1, q2, q3, hi, a, b_, step, title, outs=(), box_only=False):
    W, H = 420, 130; X = lambda v: 24 + (v - a) / (b_ - a) * (W - 48); b = []
    n = int(round((b_ - a) / step))
    for i in range(n * 5 + 1):
        x = X(a + step * i / 5); b.append(L(x, 12, x, 82, .5 if i % 5 else .9, col='#bbb'))
    b.append(L(24, 82, W - 24, 82))
    for i in range(n + 1): b += [L(X(a + i * step), 82, X(a + i * step), 88), T(X(a + i * step), 102, g_(a + i * step), size=12)]
    b.append(Pg([(X(q1), 28), (X(q3), 28), (X(q3), 62), (X(q1), 62)])); b.append(L(X(q2), 28, X(q2), 62))
    if not box_only: b += [L(X(lo), 45, X(q1), 45), L(X(q3), 45, X(hi), 45), L(X(lo), 37, X(lo), 53), L(X(hi), 37, X(hi), 53)]
    for o in outs: b += [L(X(o) - 4, 41, X(o) + 4, 49), L(X(o) - 4, 49, X(o) + 4, 41)]
    b.append(T(W / 2, 122, title, size=13))
    return _svg(W, H, b)


def histogram(edges, freqs, xlab, xstep, ymax=None, ystep=None):
    """bars of frequency density; the y-axis carries a scale only when ystep is given"""
    W, H = 420, 270; fd = [f / (q - p) for f, p, q in zip(freqs, edges, edges[1:])]; top = ymax or max(fd) * 1.12
    X = lambda v: 52 + (v - edges[0]) / (edges[-1] - edges[0]) * (W - 80); Y = lambda v: 220 - v / top * 195; b = []
    nx = int(round((edges[-1] - edges[0]) / xstep))
    for i in range(nx * 5 + 1): x = X(edges[0] + xstep * i / 5); b.append(L(x, 25, x, 220, .5, col='#ccc'))
    for i in range(21): b.append(L(52, 25 + i * 9.75, W - 28, 25 + i * 9.75, .5, col='#ccc'))
    for p, q, d in zip(edges, edges[1:], fd): b.append(Pg([(X(p), 220), (X(p), Y(d)), (X(q), Y(d)), (X(q), 220)], 'rgba(0,0,0,.08)'))
    b += [L(52, 220, W - 18, 220, ar=True), L(52, 220, 52, 14, ar=True)]
    for i in range(nx + 1): b.append(T(X(edges[0] + i * xstep), 237, g_(edges[0] + i * xstep), size=12))
    if ystep:
        v = ystep
        while v < top: b.append(T(46, Y(v) + 4, g_(v), a='end', size=12)); v += ystep
    b += [T(W / 2 + 10, 260, xlab, size=13), '<text x="16" y="125" text-anchor="middle" font-size="13" transform="rotate(-90 16 125)">Frequency density</text>']
    return _svg(W, H, b)


def scatter(pts, xl, yl, xmax, ymax, xs, ys, xmin=0, ymin=0):
    W, H = 400, 280; X = lambda v: 50 + (v - xmin) / (xmax - xmin) * (W - 85); Y = lambda v: 235 - (v - ymin) / (ymax - ymin) * 210
    b = [L(50, 235, W - 18, 235, ar=True), L(50, 235, 50, 12, ar=True), T(W - 14, 252, xl, True), T(40, 18, yl, True)]
    v = xmin
    while v <= xmax + 1e-9: b += [L(X(v), 235, X(v), 240), T(X(v), 254, g_(v), size=12)]; v += xs
    v = ymin + (0 if ymin else ys)
    while v <= ymax + 1e-9: b += [L(45, Y(v), 50, Y(v)), T(41, Y(v) + 4, g_(v), a='end', size=12)]; v += ys
    for x, y in pts: b += [L(X(x) - 4, Y(y) - 4, X(x) + 4, Y(y) + 4, 1.3), L(X(x) - 4, Y(y) + 4, X(x) + 4, Y(y) - 4, 1.3)]
    return _svg(W, H, b)


# ---- mechanics
def _rot(x, y, a): return x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)


def slope(tan_, name, mass='', pulley=None, force=None, ang='α'):
    """a block on a rough plane. pulley: (name, mass) hanging at the top. force: ('up' | 'push', label): a pull up the plane or a horizontal push"""
    a = math.atan(tan_); W = 420; base = 235; x0 = 45; Lp = min(300, 170 / math.sin(a)); ux, uy = math.cos(a), -math.sin(a); nx, ny = -math.sin(a), -math.cos(a)
    tx, ty = x0 + Lp * ux, base + Lp * uy; b = [L(x0, base, tx if pulley else tx, base), L(x0, base, tx, ty), L(tx, ty, tx, base)]
    b += ['<path d="M%.1f,%.1f A34,34 0 0 0 %.1f,%.1f" fill="none" stroke="#000"/>' % (x0 + 34, base, x0 + 34 * ux, base + 34 * uy), T(x0 + 48 * math.cos(a / 2), base - 48 * math.sin(a / 2) + 5, ang, True)]
    s = Lp * .45; cx, cy = x0 + s * ux, base + s * uy; hw, hh = 17, 24; q = lambda u, v: (cx + u * ux + v * nx, cy + u * uy + v * ny)
    b.append(Pg([q(-hw, 0), q(hw, 0), q(hw, hh), q(-hw, hh)], '#fff')); m = q(0, hh / 2); lb = q(-hw - 4, hh + 16)
    b.append(T(m[0], m[1] + 5, name, True)); 
    rb = q(hw + 4, hh + 2)
    if mass: b.append(T(rb[0] + 4, rb[1], '(%s)' % mass, a='start') if force and force[0] == 'push' else T(lb[0] - 4, lb[1], '(%s)' % mass))
    if pulley:
        px, py = tx + 9 * ux + 10 * nx, ty + 9 * uy + 10 * ny; b.append(C(px, py, 11, '#fff')); b.append(L(tx, ty, px, py)); e = q(hw, hh / 2); st = (px + 11 * nx, py + 11 * ny)
        b.append(L(*e, *st)); b.append(L(px + 11, py, px + 11, py + 75)); b.append(Pg([(px - 2, py + 75), (px + 24, py + 75), (px + 24, py + 101), (px - 2, py + 101)], '#fff'))
        b += [T(px + 11, py + 93, pulley[0], True), T(px + 30, py + 93, '(%s)' % pulley[1], a='start'), T(px + 4, py - 17, 'P', True)]
    if force:
        if force[0] == 'up': e = q(hw, hh / 2); f = q(hw + 55, hh / 2); b += [L(*e, *f, ar=True), T(f[0] + 4, f[1] - 8, force[1])]
        else: e = q(-hw, hh / 2); b += [L(e[0] - 62, e[1], e[0] - 2, e[1], ar=True), T(e[0] - 42, e[1] - 8, force[1])]
    return _svg(W, 262, b)


def floor_block(name, mass, force=None, ang=None, left=None, a=.45, push=False):
    W = 400; b = [L(30, 150, 370, 150)]; b += [L(x, 150, x - 8, 158, .8) for x in range(45, 372, 13)]
    b += [Pg([(170, 112), (222, 112), (222, 150), (170, 150)], '#fff'), T(196, 136, name, True), T(196, 178, '(%s)' % mass if mass else '')]
    if left: b += [L(170, 131, 95, 131, ar=True), T(92, 122, left)]
    if force and ang:
        ex, ey = 222 + 95 * math.cos(a), 131 - 95 * math.sin(a)
        b += [L(ex, ey, 224, 130, ar=True) if push else L(222, 131, ex, ey, ar=True), L(222, 131, 300, 131, .9, True), T(ex + 6, ey - 4, force, a='start'), T(268, 125, ang, True)]
    elif force: b += [L(222, 131, 305, 131, ar=True), T(310, 122, force)]
    return _svg(W, 190, b)


def ladder(tan_, foot='A', top='B', ang='θ', at_top=False, mark=None):
    """a rod AB on the ground against a wall. mark: (fraction from A, name, label). at_top: the angle is with the wall"""
    a = math.atan(tan_); R = min(200, 185 / math.sin(a)); gx, gy = 330 - R * math.cos(a), 225; wx, wy = 330, 225 - R * math.sin(a)
    b = [L(gx - 60, 225, 330, 225), L(330, 225, 330, 14)] + [L(330, y, 338, y - 8, .8) for y in range(30, 226, 13)] + [L(x, 225, x - 8, 233, .8) for x in range(int(gx) - 45, 331, 13)]
    b += [L(gx, gy, wx, wy, 3), T(gx - 6, gy - 8, foot, True, 'end'), T(wx - 10, wy - 6, top, True)]
    if at_top: b += ['<path d="M%.1f,%.1f A36,36 0 0 1 %.1f,%.1f" fill="none" stroke="#000"/>' % (wx, wy + 36, wx - 36 * math.cos(a), wy + 36 * math.sin(a)), T(wx - 48 * math.sin((math.pi / 2 - a) / 2), wy + 50 * math.cos((math.pi / 2 - a) / 2) + 5, ang, True)]
    else: b += ['<path d="M%.1f,%.1f A36,36 0 0 0 %.1f,%.1f" fill="none" stroke="#000"/>' % (gx + 36, gy, gx + 36 * math.cos(a), gy - 36 * math.sin(a)), T(gx + 50 * math.cos(a / 2), gy - 50 * math.sin(a / 2) + 5, ang, True)]
    if mark:
        f, nm, lb_ = mark; x, y = gx + f * R * math.cos(a), gy - f * R * math.sin(a); b += [C(x, y, 4.5, '#000'), T(x - 12, y - 8, '%s <tspan font-style="normal">%s</tspan>' % (nm, lb_), True, 'end')]
    return _svg(400, 245, b)


def rod_peg(tan_, frac, peg='P', label=None, ang='θ', mark=None, string=False):
    """a rod AB with A on the ground, resting on a peg (or held by a string at right angles at B)"""
    a = math.atan(tan_); R = min(270, 165 / math.sin(a)); gx, gy = 60, 215; P = lambda f, d=0: (gx + f * R * math.cos(a) + d * math.sin(a), gy - f * R * math.sin(a) + d * math.cos(a))
    b = [L(25, 215, 380, 215)] + [L(x, 215, x - 8, 223, .8) for x in range(38, 381, 13)] + [L(gx, gy, *P(1), 3), T(gx - 8, gy - 6, 'A', True, 'end'), T(P(1)[0] + 8, P(1)[1] - 6, 'B', True)]
    b += ['<path d="M%.1f,%.1f A40,40 0 0 0 %.1f,%.1f" fill="none" stroke="#000"/>' % (gx + 40, gy, gx + 40 * math.cos(a), gy - 40 * math.sin(a)), T(gx + 54 * math.cos(a / 2), gy - 54 * math.sin(a / 2) + 5, ang, True)]
    if string: e = P(1, -75); b += [L(*P(1), *e)]; s = 9; c1, c2, c3 = P(1 - s / R), P(1 - s / R, -s), P(1, -s); b += [L(*c1, *c2, 1), L(*c2, *c3, 1)]
    else: x, y = P(frac, 7); b += [C(x, y, 5, '#000'), T(x + 14, y + 14, peg, True)]; cx, cy = P(frac, -10); b += [T(cx - 4, cy, label or 'C', True)]
    if mark: x, y = P(mark[0]); b += [C(x, y, 4.5, '#000'), T(x - 8, y - 10, mark[1], True, 'end'), T(x + 10, y + 16, mark[2], a='start')]
    return _svg(410, 240, b)


def flight(U, tan_, h=0, X=None, start='O', end='A', foot='N', hl=None, xl=None, ul='', ang='α', through=None, g=G):
    """the path of a projectile, h above the ground at the start. through: (x, y, name) a point it passes"""
    a = math.atan(tan_); vx, vy = U * math.cos(a), U * math.sin(a); tl = (vy + math.sqrt(vy * vy + 2 * g * h)) / g; xe = vx * tl; top = h + vy * vy / (2 * g); W, H = 430, 260
    k = min((W - 110) / xe, 185 / top); gy = max(top * k + 30, h * k + 62 * math.sin(a) + 32); X_ = lambda x: 62 + x * k; Y_ = lambda y: gy - y * k; te = tl if not through else through[0] / vx
    pts = [(vx * te * i / 60, h + vy * te * i / 60 - g / 2 * (te * i / 60) ** 2) for i in range(61)]
    b = [L(35, gy, W - 20, gy)] + ([L(X_(0), gy, X_(0), Y_(h)), T(X_(0) - 10, gy + 17, foot, True)] if h else [])
    b.append('<path d="M%s" fill="none" stroke="#000" stroke-width="1.3" stroke-dasharray="6,4"/>' % ' L'.join('%.1f,%.1f' % (X_(x), Y_(y)) for x, y in pts))
    ox, oy = X_(0), Y_(h); b += [L(ox, oy, ox + 62 * math.cos(a), oy - 62 * math.sin(a), 1.8, ar=True), T(ox + 62 * math.cos(a) - 4, oy - 62 * math.sin(a) - 7, ul, a='end' if a > .4 else 'middle'), T(ox - 10, oy + (5 if h else 17), start, True, 'end')]
    if h: b.append(L(ox, oy, ox + 60, oy, .9, True))
    b.append(T(ox + 36 * math.cos(a / 2), oy - 36 * math.sin(a / 2) + 5, ang, not ang[:1].isdigit(), 'start'))
    if through: x, y = X_(through[0]), Y_(through[1]); b += [C(x, y, 3, '#000'), T(x + 8, y - 8, through[2], True), L(x, y, x, gy, .9, True)]; ex = x
    else: ex = X_(xe); b.append(T(ex + 4, gy + 17, end, True))
    if through and hl: b.append(T(ex + 6, (y + gy) / 2 + 5, hl, a='start'))
    elif hl: b.append(T(ox - 8, (oy + gy) / 2 + 5, hl, a='end'))
    if xl: b += [L(ox + 2, gy + 25, ex, gy + 25, .9, ar=True), L(ex, gy + 25, ox + 2, gy + 25, .9, ar=True), T((ox + ex) / 2, gy + 41, xl)]
    return _svg(W, gy + 47, b)


def vt(pts, xt, yt, xl='t (s)', yl='speed (m s<tspan baseline-shift="super" font-size="10">-1</tspan>)', drop=()):
    """a speed-time graph through pts; xt, yt: {value: text} on the axes; drop: points with dashed guides"""
    W, H = 420, 240; mx = max(p[0] for p in pts) * 1.08; my = max(p[1] for p in pts) * 1.2; X = lambda v: 60 + v / mx * (W - 95); Y = lambda v: 200 - v / my * 172
    b = [L(60, 200, W - 14, 200, ar=True), L(60, 200, 60, 12, ar=True), T(W - 22, 220, xl), T(66, 16, yl, a='start'), T(50, 216, 'O', True)]
    b.append('<path d="M%s" fill="none" stroke="#000" stroke-width="1.8"/>' % ' L'.join('%.1f,%.1f' % (X(x), Y(y)) for x, y in pts))
    for v, s in xt.items(): b.append(T(X(v), 217, s, s[:1].isalpha()))
    for v, s in yt.items(): b.append(T(54, Y(v) + 5, s, s[:1].isalpha(), 'end'))
    for x, y in drop: b += [L(X(x), 200, X(x), Y(y), .9, True), L(60, Y(y), X(x), Y(y), .9, True)]
    return _svg(W, H, b)


TRI = {'3/4': (3, 4, 5), '4/3': (4, 3, 5), '5/12': (5, 12, 13), '12/5': (12, 5, 13), '7/24': (7, 24, 25), '24/7': (24, 7, 25), '8/15': (8, 15, 17), '15/8': (15, 8, 17)}


def m23(v, unit=''):
    """an answer that uses g = 9.8: 3 or 2 significant figures, as the real schemes allow"""
    return ('%s %s' % (n3(v) if n3(v) == n2(v) else '%s or %s' % (n3(v), n2(v)), unit)).strip()


def beam(Lh, sup=(), ropes=(), loads=(), dist=(), names=True):
    """a horizontal rod AB of length Lh. sup: (x, name); ropes: (x, name) going up; loads: (x, label); dist: (x1, x2, label) under the rod"""
    W = 420; X = lambda v: 40 + v / Lh * (W - 80); y = 95 if ropes else 65; b = [L(X(0), y, X(Lh), y, 4)]
    used = [s[0] for s in list(sup) + list(ropes)]
    for v, s in ((0, 'A'), (Lh, 'B')):
        b.append(T(X(v) + (-14 if v == 0 else 20 if any(q[0] == Lh for q in loads) else 14), y + 5, s, True))
    for v, s in sup: b += [Pg([(X(v), y + 3), (X(v) - 10, y + 22), (X(v) + 10, y + 22)], '#fff')] + ([T(X(v) + 17, y + 20, s, True)] if s not in ('A', 'B') else [])
    for v, s in ropes: b += [L(X(v), y, X(v), 22)] + ([T(X(v) + 11, y - 8, s, True)] if s not in ('A', 'B') else [])
    for v, s in loads: b += [Pg([(X(v) - 9, y - 20), (X(v) + 9, y - 20), (X(v) + 9, y - 2), (X(v) - 9, y - 2)], '#ddd'), T(X(v), y - 27, s)]
    for i, (p, q, s) in enumerate(dist):
        yy = y + 42; b += [L(X(p), yy, X(q), yy, .9, ar=True), L(X(q), yy, X(p), yy, .9, ar=True), T((X(p) + X(q)) / 2, yy + 17, s)]
    return _svg(W, y + 66, b)


def wall_rod(tan_, frac=1, cname='C', dname='D', ang='α', load=None):
    """a horizontal rod AB fixed at a wall at A, held by a string from C (frac of AB) up to D on the wall. load: (frac, label)"""
    R = 270; x0, y0 = 60, 205; cx = x0 + frac * R; up = min(175, frac * R * tan_); a = math.atan2(up, frac * R); dy = y0 - up
    b = [L(x0, 14, x0, 235)] + [L(x0, y, x0 - 8, y + 8, .8) for y in range(18, 230, 13)] + [L(x0, y0, x0 + R, y0, 4), L(cx, y0, x0, dy), T(x0 + 10, y0 + 20, 'A', True), T(x0 + R + (20 if load and load[0] == 1 else 12), y0 + 5, 'B', True), T(x0 - 18, dy + 5, dname, True)]
    if frac < 1: b.append(T(cx + 4, y0 + 20, cname, True))
    b += ['<path d="M%.1f,%.1f A36,36 0 0 1 %.1f,%.1f" fill="none" stroke="#000"/>' % (cx - 36, y0, cx - 36 * math.cos(a), y0 - 36 * math.sin(a)), T(cx - 52 * math.cos(a / 2), y0 - 52 * math.sin(a / 2) + 5, ang, True)]
    if load: lx = x0 + load[0] * R; b += [Pg([(lx - 9, y0 - 20), (lx + 9, y0 - 20), (lx + 9, y0 - 2), (lx - 9, y0 - 2)], '#ddd'), T(lx, y0 - 27, load[1])]
    return _svg(400, 245, b)
