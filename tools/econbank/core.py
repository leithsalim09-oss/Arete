"""Shared helpers for the built-in Economics pack packs-econ.js (python3 tools/econbank/gen.py).

Every item is an Areté import item (docs/question-format.md) with subject "econ". Level-marked parts use the grids in
econ-bank/lib.py (one exact mark from the descriptors, then 0-mark rows), the standard Leith approved in
docs/econ-mock-sample.md. Multiple choice items are Paper 3 Section A twins: one mark, options A to D in AQA order
(ascending for numbers, alphabetical for words). Every number in a stem, an option or a scheme is computed here and
asserted, so nothing that a computer can check is typed by hand."""
import hashlib, json, html, os, sys
from fractions import Fraction as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'econ-bank'))
import lib  # noqa: E402  (level grids, numbered extracts, line lookup)

def text_key(it):
    return it['q'] + json.dumps([p['q'] for p in it['parts']] if it.get('parts') else '') + json.dumps(it.get('options', ''))

def rank_ok(r):
    assert 1550 <= r <= 2040, r
    return r

class Bank:
    def __init__(self):
        self.items, self.seen = [], set()

    def _add(self, it):
        it['q'] = it['q'].strip()
        rank_ok(it['difficulty'])
        assert len(it.get('source', '')) <= 40, it.get('source')  # the app keeps 40 characters of source
        k = text_key(it)
        assert k not in self.seen, it['q'][:80]
        self.seen.add(k)
        it['id'] = 'ec' + hashlib.sha1(k.encode()).hexdigest()[:10]
        self.items.append(it)
        return it

    def mcq(self, topic, subtopic, q, options, answer, *, source, rating, explanation, tpl, diagram=None):
        it = {'type': 'mcq', 'subject': 'econ', 'topic': topic, 'subtopic': subtopic, 'difficulty': int(rating), 'style': 'exam',
              'q': q, 'options': options, 'answer': answer, 'marks': 1, 'source': source, 'explanation': explanation, 'tpl': tpl}
        if diagram: it['diagram'] = diagram
        return self._add(it)

    def exam(self, topic, subtopic, q, *, scheme=None, parts=None, source, rating, explanation, tpl, detail='', diagram=None):
        it = {'type': 'exam', 'subject': 'econ', 'topic': topic, 'subtopic': subtopic, 'difficulty': int(rating), 'style': 'exam', 'q': q,
              'source': source, 'explanation': explanation, 'tpl': tpl}
        if parts:
            it['parts'] = [{'label': l, 'q': pq.strip(), 'scheme': s} for l, pq, s in parts]
            for p in it['parts']: check_rows(p['scheme'])
        else:
            check_rows(scheme); it['scheme'] = scheme
        if detail: it['detail'] = detail
        if diagram: it['diagram'] = diagram
        return self._add(it)

def check_rows(rows):
    assert rows and all(isinstance(r, list) and len(r) == 2 and isinstance(r[1], str) and r[1].strip() for r in rows), rows
    for r in rows: assert r[0] == '' or r[0].isdigit(), r
    assert sum(int(r[0]) for r in rows if r[0]) > 0

def marks(rows):
    return sum(int(r[0]) for r in rows if r[0])

# ---------- numbers ----------
def pct(a, b):
    """exact percentage change from a to b"""
    return F(b - a) * 100 / F(a)

def r(x, dp):
    """round half up, the way a mark scheme rounds (not banker's rounding)"""
    q = F(x) * 10 ** dp
    n = int(q) if q >= 0 else -int(-q)
    if abs(q - n) >= F(1, 2): n += 1 if q > 0 else -1
    v = F(n, 10 ** dp)
    return float(v)

def fmt(x, dp, sign=False):
    v = r(x, dp)
    s = ('%.' + str(dp) + 'f') % abs(v)
    if v < 0: return '−' + s
    return ('+' + s) if sign and v > 0 else s

def money(x, dp=2):
    v = r(x, dp)
    s = '{:,.{}f}'.format(abs(v), dp).replace(',', ' ')
    return ('−£' if v < 0 else '£') + s

def big(x, dp):
    """1 234.5 style: thousands spaced, as AQA prints them"""
    v = r(x, dp)
    s = '{:,.{}f}'.format(abs(v), dp).replace(',', ' ')
    return ('−' if v < 0 else '') + s

def num(n):
    """12 900 style thousands, as AQA prints them"""
    n = F(n)
    if n.denominator == 1: return '{:,}'.format(int(n)).replace(',', ' ')
    return str(float(n))

# ---------- multiple choice in AQA order ----------
def order_numeric(correct, wrong, show):
    """correct and wrong are values; show(value) -> option text. Options ascending, as AQA prints numbers."""
    vals = [correct] + list(wrong)
    texts = [show(v) for v in vals]
    assert len(set(texts)) == 4, texts
    order = sorted(range(4), key=lambda i: float(vals[i]))
    return [texts[i] for i in order], order.index(0)

def order_text(correct, wrong):
    """word options alphabetical by first word, as AQA prints them"""
    opts = [correct] + list(wrong)
    assert len(set(opts)) == 4 and len(opts) == 4, opts
    s = sorted(opts, key=lambda t: t.lower())
    return s, s.index(correct)

def order_fixed(correct, wrong, key):
    opts = [correct] + list(wrong)
    assert len(set(opts)) == 4, opts
    s = sorted(opts, key=key)
    return s, s.index(correct)

# ---------- figures: black on white, Times, like the AQA printed figures ----------
def esc(s): return html.escape(str(s), quote=True)

def svg_plot(*, xmax, ymax, xticks, yticks, lines, guides=(), marks_=(), xlabel, ylabel, alt, w=440, h=320, ytick_fmt=str, xtick_fmt=str, notes=()):
    """lines: [(points, label, (dx, dy) label offset from the last point, dashed?)] in data units.
    guides: [(x, y)] dashed lines to both axes; marks_: [(x, y, text)] labelled points."""
    L, B, R, T = 62, 46, 24, 18
    X = lambda v: L + float(v) * (w - L - R) / float(xmax)
    Y = lambda v: h - B - float(v) * (h - B - T) / float(ymax)
    o = ['<rect width="100%" height="100%" fill="#fff"/>']
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.2"/>' % (L, Y(0), X(xmax), Y(0)))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.2"/>' % (L, Y(0), L, Y(ymax)))
    for t in xticks:
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000"/>' % (X(t), Y(0), X(t), Y(0) + 4))
        o.append('<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (X(t), Y(0) + 17, esc(xtick_fmt(t))))
    for t in yticks:
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000"/>' % (L - 4, Y(t), L, Y(t)))
        o.append('<text x="%.1f" y="%.1f" text-anchor="end">%s</text>' % (L - 7, Y(t) + 4, esc(ytick_fmt(t))))
    for gx, gy in guides:
        o.append('<path d="M%.1f %.1f H%.1f V%.1f" fill="none" stroke="#000" stroke-width="0.8" stroke-dasharray="4 3"/>' % (L, Y(gy), X(gx), Y(0)))
    for pts, lab, (dx, dy), dashed in lines:
        d = 'M' + ' L'.join('%.1f %.1f' % (X(a), Y(b)) for a, b in pts)
        o.append('<path d="%s" fill="none" stroke="#000" stroke-width="1.8"%s/>' % (d, ' stroke-dasharray="6 4"' if dashed else ''))
        o.append('<text x="%.1f" y="%.1f" font-style="italic">%s</text>' % (X(pts[-1][0]) + dx, Y(pts[-1][1]) + dy, esc(lab)))
    for mx, my, t in marks_:
        o.append('<circle cx="%.1f" cy="%.1f" r="3" fill="#000"/>' % (X(mx), Y(my)))
        if t: o.append('<text x="%.1f" y="%.1f">%s</text>' % (X(mx) + 6, Y(my) - 6, esc(t)))
    for nx, ny, t in notes:
        o.append('<text x="%.1f" y="%.1f">%s</text>' % (X(nx), Y(ny), esc(t)))
    o.append('<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % ((L + w - R) / 2, h - 8, esc(xlabel)))
    o.append('<text x="14" y="%.1f" text-anchor="middle" transform="rotate(-90 14 %.1f)">%s</text>' % ((T + h - B) / 2, (T + h - B) / 2, esc(ylabel)))
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="13">%s</svg>' % (w, h, w, ''.join(o))
    return {'type': 'svg', 'alt': alt, 'svg': svg}
