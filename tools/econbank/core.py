"""Shared helpers for the built-in Economics pack packs-econ.js (python3 tools/econbank/gen.py).

Every item is an Areté import item (docs/question-format.md) with subject "econ". Level-marked parts use the grids in
econ-bank/lib.py (one exact mark from the descriptors, then 0-mark rows), the standard Leith approved in
docs/econ-mock-sample.md. Multiple choice items are Paper 3 Section A twins: one mark, options A to D in AQA order
(ascending for numbers, alphabetical for words). Every number in a stem, an option or a scheme is computed here and
asserted, so nothing that a computer can check is typed by hand."""
import hashlib, json, html, os, re, sys, itertools, collections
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
        self.items, self.seen, self.pending, self.rated = [], set(), [], {}   # rated: (topic, question) -> ratings with evidence (topic.py)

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

    def mcqv(self, topic, subtopic, q, variants, *, source, rating, explanation, tpl, diagram=None):
        """variants: {position: (options, answer)}, every one a valid AQA-ordered version of the same question.
        finalise() picks one per question so the keys spread evenly over A to D within each topic."""
        assert variants and all(v[1] == k for k, v in variants.items()), variants
        self.pending.append(dict(topic=topic, subtopic=subtopic, q=q, variants=variants, source=source, rating=rating,
                                 explanation=explanation, tpl=tpl, diagram=diagram, order=len(self.pending)))

    def finalise(self, printed=None):
        """greedy: most constrained question first, each to its least-used letter (ties: A, B, C, D in turn).
        `printed` ({(topic, q): options} of the pack as it stands) holds every question already in the bank to the options it
        has, so that adding questions to a topic never changes the options, and with them the ids, of the old ones."""
        by_topic = collections.defaultdict(list)
        for p in self.pending:
            keep = {k: v for k, v in p['variants'].items() if v[0] == (printed or {}).get((p['topic'], p['q'].strip()))}
            if keep: p['variants'] = keep
        for p in self.pending: by_topic[p['topic']].append(p)
        for topic, ps in by_topic.items():
            used = collections.Counter()
            for p in sorted(ps, key=lambda p: (len(p['variants']), p['order'])):
                pos = min(p['variants'], key=lambda k: (used[k], (k - p['order']) % 4))
                used[pos] += 1
                p['pick'] = pos
            _even(ps, used)
            assert max(used.values()) - min(used[k] for k in range(4)) <= 1, (topic, dict(used))
        for p in sorted(self.pending, key=lambda p: p['order']):
            opts, ans = p['variants'][p['pick']]
            self.mcq(p['topic'], p['subtopic'], p['q'], opts, ans, source=p['source'], rating=p['rating'],
                     explanation=p['explanation'], tpl=p['tpl'], diagram=p['diagram'])
        self.pending = []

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

def _even(ps, used):
    """if the greedy pass leaves the letters uneven, move questions along a chain of allowed letters from the most used to
    the least used (topics that already come out even are untouched, so their options and ids never change)"""
    while max(used[k] for k in range(4)) - min(used[k] for k in range(4)) > 1:
        moved = False
        for lo in sorted(range(4), key=lambda k: used[k]):
            prev, queue = {lo: None}, [lo]        # breadth-first back from the least-used letter
            while queue and not moved:
                k = queue.pop(0)
                if used[k] - used[lo] > 1:
                    while prev[k]: p, nxt = prev[k]; p['pick'] = nxt; used[k] -= 1; used[nxt] += 1; k = nxt
                    moved = True; break
                for p in ps:
                    if k in p['variants'] and p['pick'] not in prev: prev[p['pick']] = (p, k); queue.append(p['pick'])
            if moved: break
        assert moved, ('keys cannot be spread evenly: give some questions more wrong options', dict(used))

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

# ---------- multiple choice variants: AQA order kept, key position chosen ----------
def natural(t):
    """sort key: words alphabetically, numbers (with £, spaces as thousands separators, minus signs) by value"""
    t = t.replace('−', '-')
    parts = re.split(r'(-?£?\d[\d ]*(?:\.\d+)?)', t)
    key = []
    for i, x in enumerate(parts):
        if i % 2: key.append((1, float(x.replace('£', '').replace(' ', ''))))
        elif x.strip(): key.append((0, x.strip().lower()))
    return key

def cite(t, ref, pat=r'\[\[(.+?)\]\]'):
    """replace [[phrase]] by its line reference. Inside brackets only the reference is printed; in the run of a sentence the
    phrase itself stays, followed by the reference, so the mark scheme line still reads as a sentence."""
    def f(m):
        before = t[:m.start()]
        inside = before.count('(') > before.count(')')
        where = ref(*m.groups())
        if inside: return where
        p = m.groups()[-1].strip()
        if before.strip(): p = p[0].lower() + p[1:]   # the phrase now sits inside our sentence
        return '%s (%s)' % (p, where)
    out = re.sub(pat, f, t)
    # two phrases from one line, or from lines that follow each other, need one reference and not "(line 3, line 3)"
    out = re.sub(r'(?<![\w–])line (\d+)([;,]) line \1(?![\d–])', r'line \1', out)
    return re.sub(r'(?<![\w–])line (\d+)([;,]) line (\d+)(?![\d–])', lambda m: 'lines %s–%s' % (m[1], m[3]) if int(m[3]) == int(m[1]) + 1 else m[0], out)

def said(option, why, shown):
    """how many of an option's own words (not in the question or the right answer) the explanation uses"""
    words = lambda t: set(re.findall(r'[a-z]{4,}|\d[\d .]*\d|\d', t.lower()))
    return len((words(option) - words(shown)) & words(why))

def variants_text(correct, wrongs, key=natural, why=None, q=''):
    """every 3-subset of the wrong options (earlier ones preferred) -> AQA-ordered options; one variant per key position.
    With `why` (the explanation), the wrong options it talks about come first, so it never explains an option that is not printed."""
    out = {}
    combos = list(itertools.combinations(wrongs, 3))
    if why: combos.sort(key=lambda c: -sum(1 for w in c if said(w, why, q + ' ' + correct)))   # stable: earlier ones still preferred
    for combo in combos:
        opts = [correct] + list(combo)
        if len(set(opts)) < 4: continue
        s_ = sorted(opts, key=key)
        k = s_.index(correct)
        if k not in out: out[k] = (s_, k)
    assert out, correct
    return out

def variants_num(correct, wrong_vals, show):
    """numbers: options ascending by value"""
    texts = {show(v): v for v in wrong_vals if show(v) != show(correct)}
    vals = {show(correct): correct}
    vals.update(texts)
    return variants_text(show(correct), list(dict.fromkeys(texts)), key=lambda t: float(vals[t]))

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

def _wrap(t, n):
    out, line = [], ''
    for w in re.sub(r'(?<=\d) (?=\d{3}\b)', '\u00a0', t).replace('\n', ' ').split(' '):   # '3 200' never breaks over two lines
        if not w: continue
        w = w.replace('\u00a0', ' ')
        if len(line) + len(w) + 1 > n and line: out.append(line); line = w
        else: line = (line + ' ' + w).strip()
    return out + [line]

def nice_ticks(lo, hi, n=5):
    span = hi - lo
    raw = span / n
    mag = 10 ** int(__import__('math').floor(__import__('math').log10(raw)))
    step = min((m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw))
    a = __import__('math').floor(lo / step) * step
    b = __import__('math').ceil(hi / step) * step
    ticks, t = [], a
    while t <= b + 1e-9: ticks.append(round(t, 6)); t += step
    return ticks

def svg_chart(title, cats, series, *, kind='line', ylabel, source, ymin=None, label_fmt=None, w=560, h=360, fig='Figure 1', xlabel=None, show=(), fs=12):
    """A real chart for an AQA-style 'Figure': black on white, title, gridlines and source inside. series: [(name, values)]
    (one or two). kind: 'line' or 'bar'. Like AQA's figures, values are NOT all labelled (Leith, 23 Dec 2026): only the
    first and last value of each series, plus show = [(series index, category index)] for any value a calculation needs.
    The rest are read against the gridlines."""
    vals = [float(v) for _, vs in series for v in vs]
    lo = 0 if ymin is None else ymin
    ticks = nice_ticks(lo, max(vals) * 1.08)
    if ticks[0] > lo: ticks = [lo] + ticks
    top, bot = ticks[0], ticks[-1]
    tl = _wrap('%s: %s' % (fig, title), min(78, int((w - 16) / (fs * 0.49))))
    L, R, T, B = 64, 18, 22 + (fs + 4) * len(tl) + (20 if len(series) > 1 else 0), 66 + (18 if xlabel else 0)
    X0, X1, Y0, Y1 = L, w - R, h - B, T
    Y = lambda v: Y0 - (float(v) - top) * (Y0 - Y1) / (bot - top)
    n = len(cats); slot = (X1 - X0) / n
    Xc = lambda i: X0 + slot * (i + 0.5)
    lf = label_fmt or (lambda v: str(v))
    lab = {(si, i) for si, (_, vs) in enumerate(series) for i in (0, len(vs) - 1)} | set(show)
    o = ['<rect width="100%" height="100%" fill="#fff"/>']
    for i, t in enumerate(tl): o.append('<text x="%d" y="%d" font-weight="bold">%s</text>' % (8, 18 + (fs + 4) * i, esc(t)))
    for t in ticks:
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#bbb" stroke-width="0.6"/>' % (X0, Y(t), X1, Y(t)))
        o.append('<text x="%.1f" y="%.1f" text-anchor="end">%s</text>' % (X0 - 6, Y(t) + 4, esc(('%g' % t) if t < 1000 else '{:,}'.format(int(t)).replace(',', ' '))))
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#000"/>' % (X0, Y0, X1, Y0))
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#000"/>' % (X0, Y0, X0, Y1))
    if top < 0 < bot: o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#000"/>' % (X0, Y(0), X1, Y(0)))
    for i, c in enumerate(cats): o.append('<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (Xc(i), Y0 + 16, esc(c)))
    if xlabel: o.append('<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % ((X0 + X1) / 2, Y0 + 34, esc(xlabel)))
    o.append('<text x="12" y="%.1f" text-anchor="middle" transform="rotate(-90 12 %.1f)">%s</text>' % ((Y0 + Y1) / 2, (Y0 + Y1) / 2, esc(ylabel)))
    styles = [('#000', '', '#555'), ('#000', ' stroke-dasharray="6 4"', '#fff')]
    for si, (name, vs) in enumerate(series):
        stroke, dash, fill = styles[si]
        if kind == 'bar':
            bw = slot * (0.6 if len(series) == 1 else 0.36)
            off = 0 if len(series) == 1 else (-bw / 2 if si == 0 else bw / 2)
            for i, v in enumerate(vs):
                x = Xc(i) + off - bw / 2
                base = Y(max(top, min(0, bot)))   # bars stand on zero, so a negative value hangs below it
                o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="#000"/>' % (x, min(Y(v), base), bw, abs(base - Y(v)), fill))
                if (si, i) in lab: o.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="11">%s</text>' % (x + bw / 2, Y(v) + (13 if v < 0 else -4), esc(lf(v))))
        else:
            d = 'M' + ' L'.join('%.1f %.1f' % (Xc(i), Y(v)) for i, v in enumerate(vs))
            o.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.8"%s/>' % (d, stroke, dash))
            for i, v in enumerate(vs):
                o.append(('<circle cx="%.1f" cy="%.1f" r="3.2" fill="#000"/>' if si == 0 else '<rect x="%.1f" y="%.1f" width="6" height="6" fill="#fff" stroke="#000" transform="translate(-3 -3)"/>') % (Xc(i), Y(v)))
                dy = -8 if si == 0 or len(series) == 1 else 15
                dx, anchor = 0, 'middle'
                if len(series) == 1 and 0 < i < len(vs) - 1:   # keep the label off the line on either side of the point
                    prev, nxt = float(vs[i - 1]), float(vs[i + 1])
                    if float(v) < prev and float(v) <= nxt: dy = 15                 # a dip: under it
                    elif prev < float(v) < nxt: dx, anchor, dy = -6, 'end', -6     # rising through: above left
                    elif prev > float(v) > nxt: dx, anchor, dy = 6, 'start', -6    # falling through: above right
                if len(series) > 1 and si == 0 and float(v) < float(series[1][1][i]): dy = 15
                if len(series) > 1 and si == 1 and float(v) > float(series[0][1][i]): dy = -8
                if dy == 15 and Y(v) + dy > Y0 - 2:   # no room above the axis: beside the first point, over any other
                    dx, anchor, dy = (-7, 'end', 4) if i == 0 and Y(v) < Y0 - 6 else (0, 'middle', -8)
                if (si, i) in lab: o.append('<text x="%.1f" y="%.1f" text-anchor="%s" font-size="11">%s</text>' % (Xc(i) + dx, Y(v) + dy, anchor, esc(lf(v))))
    if len(series) > 1:
        ly = 18 + 16 * len(tl) + 2
        for si, (name, _) in enumerate(series):
            x = 12 + si * 250
            if kind == 'bar': o.append('<rect x="%d" y="%d" width="14" height="10" fill="%s" stroke="#000"/>' % (x, ly - 9, styles[si][2]))
            else: o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="1.8"%s/>' % (x, ly - 4, x + 26, ly - 4, styles[si][1]))
            o.append('<text x="%d" y="%d">%s</text>' % (x + (20 if kind == 'bar' else 32), ly, esc(name)))
    for i, t in enumerate(_wrap(source, min(90, int((w - 16) / 5.3)))): o.append('<text x="8" y="%.1f" font-size="11" font-style="italic">%s</text>' % (h - 26 + 13 * i, esc(t)))
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="%d">%s</svg>' % (w, h, w, fs, ''.join(o))
    alt = '%s: %s. ' % (fig, title) + '; '.join('%s: %s' % (name, ', '.join('%s %s' % (c, lf(v)) for c, v in zip(cats, vs))) for name, vs in series)
    return {'type': 'svg', 'alt': alt, 'svg': svg}

def svg_extract(figs, heading='Extract A', fs=13):
    """All of a context's Extract A drawn as one figure: its two figures side by side under the heading, as AQA prints
    them. Side by side also keeps it readable in the app, which caps a figure's height at 340px (sheet.css .dia svg)."""
    inner, x, h = [], 0, 0
    for f in figs:
        fw, fh = map(int, re.search(r'viewBox="0 0 (\d+) (\d+)"', f['svg']).groups())
        body = f['svg'][f['svg'].index('>') + 1:f['svg'].rindex('</svg>')]
        inner.append('<svg x="%d" y="30" width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>' % (x, fw, fh, fw, fh, body))
        x += fw + 14; h = max(h, fh)
    w = x - 14
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="%d">'
           '<rect width="100%%" height="100%%" fill="#fff"/><text x="8" y="20" font-weight="bold" font-size="16">%s</text>%s</svg>') % (w, h + 30, w, fs, esc(heading), ''.join(inner))
    return {'type': 'svg', 'alt': heading + '. ' + ' '.join(f['alt'] for f in figs), 'svg': svg}
