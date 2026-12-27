"""Shared helpers for the Comp Sci question pack (tools/csbank/gen.py).

Every item is an Areté import item (docs/question-format.md) with subject "cs". Mark schemes use "1" per mark point,
the way Eduqas schemes do (docs/cs-c2-replication.md section 4). Calculated answers are worked out in code, and SQL
answers are run on SQLite before they are written into the scheme, so nothing in a scheme is typed by hand when a
computer can check it."""
import hashlib, json, html

SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
def base(v, b):
    """45.75 with base 10 -> '45.75₁₀'"""
    return str(v) + str(b).translate(SUB)

def text_key(it):
    return it['q'] + json.dumps([p['q'] for p in it['parts']] if it.get('parts') else '')

class Bank:
    def __init__(self):
        self.items, self.seen = [], set()

    def add(self, topic, subtopic, q, *, scheme=None, parts=None, source='', style='exam', rating=1600, tpl='', explanation='', diagram=None, code=None, detail=''):
        it = {'type': 'exam', 'subject': 'cs', 'topic': topic, 'subtopic': subtopic, 'difficulty': int(rating), 'style': style, 'q': q.strip()}
        if parts:
            # "b(i)" is shown as "(b) (i)", the way Eduqas prints sub-parts (the app wraps a label in brackets)
            lab = lambda l: l.replace('(', ') (').rstrip(')') if '(' in l else l
            it['parts'] = [{'label': lab(p[0]), 'q': p[1].strip(), 'scheme': p[2]} for p in parts]
            for p in it['parts']: check_rows(p['scheme'], it)
        else:
            it['scheme'] = scheme
            check_rows(scheme, it)
        if explanation: it['explanation'] = explanation
        if source: it['source'] = source
        if diagram: it['diagram'] = diagram
        if code: it['code'] = code
        if detail: it['detail'] = detail
        it['tpl'] = tpl or ('cs_' + topic[:6])
        k = text_key(it)
        if k in self.seen: return None
        self.seen.add(k)
        it['id'] = 'cs' + hashlib.sha1(k.encode()).hexdigest()[:10]
        self.items.append(it)
        return it

def check_rows(rows, it):
    assert rows and all(isinstance(r, list) and len(r) == 2 for r in rows), it['q'][:60]
    for r in rows:
        assert r[0] in ('', 'ALT 1') or r[0].isdigit(), (r, it['q'][:60])

def marks(rows):
    return sum(int(r[0]) for r in rows if r[0].isdigit())

def pts(points, n=None, note=None):
    """Indicative points, one mark each. With n smaller than the number of points this is the Eduqas "award one mark
    for each of the following, up to a maximum of n": a 0 mark note row says so, the first n rows score 1 and the
    rest are coded "ALT 1", which the app shows as 1 mark rows but leaves out of the total. The app caps each part at
    its total (A.earned in quali2.js), so ticking any n of them gives full marks."""
    if n is None or n >= len(points): return ([['', note]] if note else []) + [['1', p] for p in points]
    head = [['', note or ('Award one mark for any one of the following.' if n == 1 else 'Award one mark for each of the following, up to a maximum of %d marks.' % n)]]
    return head + [['1', p] for p in points[:n]] + [['ALT 1', p] for p in points[n:]]

def art(noun):
    """'entry code' -> 'an entry code'"""
    return ('an ' if noun[0].lower() in 'aeiou' else 'a ') + noun

def named(points, n, note):
    """'Describe three ...' where the name and the description are separate marks: each "name: description" becomes two
    1 mark rows, so a learner can tick one without the other. n is the total for the part (twice the number asked for)."""
    rows = []
    for p in points:
        a, b = p.split(': ', 1)
        rows += [a, b]
    return pts(rows, n, note=note)

# ---------- figures: plain black on white, Times, like the Pearson style bank figures ----------
def esc(s): return html.escape(str(s), quote=True)

def svg_tables(tables, title_gap=22, font=13):
    """tables: list of (caption, [header...], [[cell...]...]). Stacked vertically, auto column widths."""
    cw = font * 0.56  # rough Times width per character
    blocks, y, W = [], 6, 0
    for cap, head, rows in tables:
        cols = list(zip(*([head] + [[str(c) for c in r] for r in rows])))
        widths = [max(len(str(c)) for c in col) * cw + 16 for col in cols]
        tw = sum(widths)
        W = max(W, tw + 12, len(cap) * cw * 1.05 + 12)
        o = []
        if cap:
            o.append('<text x="6" y="%.1f" font-weight="bold">%s</text>' % (y + 14, esc(cap)))
            y += title_gap
        rh = font + 10
        n = len(rows) + 1
        x0 = 6
        o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#000" stroke-width="1"/>' % (x0, y, tw, rh * n))
        o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#e8e8e8" stroke="#000" stroke-width="1"/>' % (x0, y, tw, rh))
        for i in range(1, n):
            o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="0.8"/>' % (x0, y + rh * i, x0 + tw, y + rh * i))
        xx = x0
        for j, w in enumerate(widths):
            if j: o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="0.8"/>' % (xx, y, xx, y + rh * n))
            for i, cell in enumerate([head] + rows):
                o.append('<text x="%.1f" y="%.1f"%s>%s</text>' % (xx + 8, y + rh * i + rh - 8, ' font-weight="bold"' if i == 0 else '', esc(cell[j])))
            xx += w
        y += rh * n + 16
        blocks.append(''.join(o))
    W = max(W, 200)
    return {'type': 'svg', 'alt': '; '.join(t[0] or 'Table' for t in tables), 'svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="%d"><rect width="100%%" height="100%%" fill="#fff"/>%s</svg>' % (W, y, W, font, ''.join(blocks))}

def svg_graph(nodes, edges, label_fmt=str, w=420, h=260, font=14):
    """nodes: {name: (x, y)} in a 0..100 box; edges: [(a, b, label)]"""
    X = lambda v: 30 + v * (w - 60) / 100
    Y = lambda v: 25 + v * (h - 50) / 100
    o = []
    for a, b, lab in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.4"/>' % (X(x1), Y(y1), X(x2), Y(y2)))
        mx, my = (X(x1) + X(x2)) / 2, (Y(y1) + Y(y2)) / 2
        t = esc(label_fmt(lab))
        o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="16" fill="#fff"/>' % (mx - len(t) * 3.6, my - 11, len(t) * 7.2))
        o.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="12">%s</text>' % (mx, my + 1, t))
    for name, (x, y) in nodes.items():
        o.append('<circle cx="%.1f" cy="%.1f" r="14" fill="#fff" stroke="#000" stroke-width="1.4"/>' % (X(x), Y(y)))
        o.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-weight="bold">%s</text>' % (X(x), Y(y) + 5, esc(name)))
    return {'type': 'svg', 'alt': 'A network of nodes joined by links labelled with their speeds', 'svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="%d"><rect width="100%%" height="100%%" fill="#fff"/>%s</svg>' % (w, h, w, font, ''.join(o))}
