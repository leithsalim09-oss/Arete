"""One topic of the Economics pack, written compactly: T = Topic(B, topic name, tpl prefix), then T.mc / T.num / T.pair /
T.nine / T.essay / T.context. The question shapes, level grids and house rules are the ones Elasticity and Production,
costs and revenue were approved with (docs/econ-bank.md); only the typing is shorter.

Every call gives the question's rating AND the evidence for it (`rate = (number, why)`), so each question is still judged
one by one; ranks.apply reads them from B.rated and gen.py refuses to build a question without one. Line references are
computed: [[phrase]] becomes the phrase's line numbers in the extract (in a context, [[B:phrase]] and [[C:phrase]])."""
import re, sys
from core import F, pct, fmt, money, num, big, r, lib, _wrap, svg_plot, svg_chart, svg_extract, variants_num, variants_text, esc, cite
import ctx as _ctx
from t_el_data import safe

note = lib.note
ILL = 'Source: Areté illustrative data'
def xs(text, facts=''):
    """facts: who published the figures, when an extract reports a real market or country (they are then checked, and dated in real)"""
    if facts: return 'Source: Areté extract, using figures from ' + facts
    return lib.ILLUS_X + (', 2026' if re.search(r'\b202[67]\b', text) else ', 2025')   # an extract is never older than what it reports
READ = 'Values read from a figure, where it does not label them, may be approximate: credit any reasonable reading'
E_PAIR = ('Leith writes the answer by hand; Claude or Codex marks it. 01 is point-marked (2 for the right answer to the accuracy asked; 1 for a slip). '
          '02 gets one exact mark from the level descriptors (no ticking rows). The 0-mark rows are AQA-style indicative content. ')
E_NINE = ('Leith writes the answer by hand; Claude or Codex marks it with one exact mark from the level descriptors (no ticking rows). '
          'The 0-mark rows are AQA-style indicative content. ')
E_ONE = ('Leith writes the answer by hand; Claude or Codex marks it with one exact mark from the level descriptors (no ticking rows). '
         'The 0-mark rows are indicative content, not a checklist. ')
TOP = 'A relevant, accurate diagram that is used in the explanation is needed for the top of Level 3'
calc2 = lib.calc2

def chg(a, b, dp=1): return fmt(pct(F(a), F(b)), dp, True) + '%'

def tab(head, *rows):
    """rows of a value table; the app draws it only when the first cell is at most 14 characters and there are 3+ columns"""
    rows = [[str(c) for c in x] for x in (head,) + rows]
    assert len(rows[0]) >= 3 and all(len(x) == len(rows[0]) and len(x[0]) <= 14 for x in rows), rows
    w = [max(len(x[i]) for x in rows) for i in range(len(rows[0]))]
    return '\n'.join(' | '.join(c.ljust(w[i]) if i == 0 else c.rjust(w[i]) for i, c in enumerate(x)) for x in rows)

def table(title, head, rows, source=ILL): return title + '\n\n' + tab(head, *rows) + '\n\n' + source

def sketch(lines, xlabel, ylabel, alt, guides=(), pts=(), notes=(), areas=(), w=440, h=320, origin=True):
    """a labelled diagram without scales, as AQA prints them, in units 0 to 100 on both axes.
    lines: (points, label[, dx, dy, dashed]); guides: (x, y, x label or None, y label or None); areas: (points, letter, x, y)."""
    L, B, R, T = 58, 44, 44, 18
    X = lambda v: L + float(v) * (w - L - R) / 100
    Y = lambda v: h - B - float(v) * (h - B - T) / 100
    o = ['<rect width="100%" height="100%" fill="#fff"/>']
    for a in areas:
        if a[0]: o.append('<path d="M%s Z" fill="%s" stroke="none"/>' % (' L'.join('%.1f %.1f' % (X(p), Y(q)) for p, q in a[0]), a[4] if len(a) > 4 else '#ddd'))
    o.append('<path d="M%.1f %.1f V%.1f H%.1f" fill="none" stroke="#000" stroke-width="1.3"/>' % (X(0), Y(100), Y(0), X(100)))
    if origin: o.append('<text x="%.1f" y="%.1f" text-anchor="end">O</text>' % (X(0) - 4, Y(0) + 14))
    for gx, gy, xl, yl in guides:
        d = ('M%.1f %.1f H%.1f ' % (X(0), Y(gy), X(gx)) if yl is not None else '') + ('M%.1f %.1f V%.1f' % (X(gx), Y(gy), Y(0)) if xl is not None else '')
        o.append('<path d="%s" fill="none" stroke="#000" stroke-width="0.8" stroke-dasharray="4 3"/>' % d)
        if xl: o.append('<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (X(gx), Y(0) + 15, esc(xl)))
        if yl: o.append('<text x="%.1f" y="%.1f" text-anchor="end">%s</text>' % (X(0) - 6, Y(gy) + 4, esc(yl)))
    for ln in lines:
        pts_, lab = ln[0], ln[1]
        dx, dy = (ln[2], ln[3]) if len(ln) > 3 else (5, 4)
        o.append('<path d="M%s" fill="none" stroke="#000" stroke-width="1.7"%s/>' % (' L'.join('%.1f %.1f' % (X(a), Y(b)) for a, b in pts_), ' stroke-dasharray="6 4"' if len(ln) > 4 and ln[4] else ''))
        o.append('<text x="%.1f" y="%.1f">%s</text>' % (X(pts_[-1][0]) + dx, Y(pts_[-1][1]) + dy, esc(lab)))
    for a in areas:
        if a[1]: o.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-weight="bold">%s</text>' % (X(a[2]), Y(a[3]) + 4, esc(a[1])))
    for p in pts:
        o.append('<circle cx="%.1f" cy="%.1f" r="3" fill="#000"/>' % (X(p[0]), Y(p[1])))
        o.append('<text x="%.1f" y="%.1f">%s</text>' % (X(p[0]) + (p[3] if len(p) > 3 else 6), Y(p[1]) + (p[4] if len(p) > 4 else -6), esc(p[2])))
    for nx, ny, t in notes: o.append('<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (X(nx), Y(ny), esc(t)))
    o.append('<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % ((X(0) + X(100)) / 2, h - 8, esc(xlabel)))
    o.append('<text x="13" y="%.1f" text-anchor="middle" transform="rotate(-90 13 %.1f)">%s</text>' % ((Y(0) + Y(100)) / 2, (Y(0) + Y(100)) / 2, esc(ylabel)))
    return {'type': 'svg', 'alt': alt, 'svg': '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="13">%s</svg>' % (w, h, w, ''.join(o))}

def curve(f, a, b, n=40): return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]

def chart(title, cats, series, ylabel, *, kind='line', fig=1, fmt_=None, show=(), ymin=None, xlabel=None, source=ILL, half=False):
    """a data chart for Figure `fig`; half = the narrower version for a context's side-by-side Extract A"""
    kw = dict(w=460, h=380, fs=13) if half else {}
    if source and not source.startswith('Source'): source = 'Source: ' + source
    return svg_chart(title, [str(c) for c in cats], [(n, [float(v) for v in vs]) for n, vs in series], kind=kind, ylabel=ylabel, source=source,
                     label_fmt=fmt_ or (lambda v: '%g' % v), show=show, ymin=ymin, xlabel=xlabel, fig='Figure %d' % fig, **kw)

class Topic:
    def __init__(self, B, name, prefix):
        self.B, self.name, self.p, self.n = B, name, prefix, 0

    def _rate(self, q, rate):
        n, why = rate
        assert 1550 <= n <= 2040 and not 1690 < n < 1700 and not 1890 < n < 1900 and len(why) > 8, rate
        k = (self.name, q.strip())
        self.B.rated.setdefault(k, []).append((n, why))
        return n

    # ---------- multiple choice ----------
    def _fam(self, kind):
        """the family a multiple choice question belongs to: the line of the topic file that wrote it, so only questions made
        by one loop (the same question with other numbers) share one. A set takes at most two of a family (papers.js), so one
        family for a whole topic left an MCQ set with as few as 4 questions out of 10 (found 26 Dec 2026)."""
        import hashlib, os
        f = sys._getframe(2)
        return '%s_%s_%s' % (self.p, kind, hashlib.sha1(('%s:%d' % (os.path.basename(f.f_code.co_filename), f.f_lineno)).encode()).hexdigest()[:6])

    def mc(self, sub, rate, src, q, right, wrong, why, fig=None):
        """word options, alphabetical; three or more wrong ones, each a neighbouring idea or a documented mistake"""
        assert len(wrong) >= 3 and right not in wrong, q[:60]
        assert ('Figure' in q) == bool(fig), q[:60]
        self.B.mcqv(self.name, sub, q, variants_text(right, wrong, why=why, q=q), source=src, rating=self._rate(q, rate), explanation=why, tpl=self._fam('mc'), diagram=fig)

    def num(self, sub, rate, src, q, right, wrong, show, why, fig=None):
        """number options, ascending; wrong = the results of named wrong methods"""
        right = F(right); wrong = [F(x) for x in wrong if show(F(x)) != show(right)]
        assert ('Figure' in q) == bool(fig), q[:60]
        self.B.mcqv(self.name, sub, q, variants_num(right, wrong, show), source=src, rating=self._rate(q, rate), explanation=why, tpl=self._fam('num'), diagram=fig)

    # ---------- written ----------
    def pair(self, sub, rate, src, title, tables, fig, q1, s1, q2, s2, real=''):
        q = title + '\n\nStudy Extract A and then answer both parts which follow.\n\nExtract A' + ''.join('\n\n' + t for t in tables)
        assert ('Figure' in q1 + q2) == bool(fig) and 'Extract A' in q1 and 'Extract A' in q2 and 'show that' in q2, title
        self.B.exam(self.name, sub, q, parts=[('01', q1, s1), ('02', q2, lib.L4() + [note(x) for x in s2] + ([note(READ)] if fig else []))],
                    source=src, rating=self._rate(q, rate), explanation=E_PAIR + real, tpl=self.p + '_data', detail='Section A · Extract A (01 and 02)', diagram=fig)

    def nine(self, sub, rate, src, title, text, quote, cmd, diagram, points, real='', own=False, facts=''):
        """own: a family of its own, so that sitting one does not push the others to the back of the queue"""
        ls = _wrap(' '.join(text.split()), 84)
        assert 4 <= len(ls) <= 14, (title, len(ls))
        at = lambda t: cite(t, lambda p: lib.lines_of(ls, p))
        q = title + '\n\nStudy Extract B and then answer the question which follows.\n\nExtract B\n\n' + lib.numbered(ls) + '\n\n' + xs(text, facts)
        assert 'diagram' in cmd
        stem = "Extract B (%s) states that '%s'.\n\n%s" % (lib.lines_of(ls, quote), quote, cmd)
        self.B.exam(self.name, sub, q, parts=[('03', stem, lib.L9() + [note('Suggested diagram: ' + at(diagram))] + [note(at(p)) for p in points])],
                    source=src, rating=self._rate(q, rate), explanation=E_NINE + real, tpl=self._own(9) if own else self.p + '_nine', detail='Section A · 9-mark')

    def _own(self, m):
        self.n += 1
        return '%s_%d_%d' % (self.p, m, self.n)

    def one(self, sub, rate, src, m, stim, q, points, real=''):
        """one half of an essay pair on its own (15 or 25 marks), with a rating of its own. It starts with 'Essay' so that the
        AQA sheet puts it in Section B (aqa-sheet.js AQ.kind)."""
        assert m in (15, 25) and len(points) >= (6 if m == 15 else 8), q
        if m == 25: assert points[-1].startswith('An overall assessment'), q
        stim = 'Essay\n\n' + stim
        self.B.exam(self.name, sub, stim, parts=[('09' if m == 15 else '10', q, (lib.L15() if m == 15 else lib.L25(data=False)) + [note(x) for x in points])],
                    source=src, rating=self._rate(stim, rate), explanation=E_ONE + real, tpl=self._own(m), detail='Section B · %d-mark' % m)

    def essay(self, sub, rate, src, labels, stim, q15, p15, q25, p25, real):
        self.B.exam(self.name, sub, stim, parts=[(labels[0], q15, lib.L15() + [note(x) for x in p15]), (labels[1], q25, lib.L25(data=False) + [note(x) for x in p25])],
                    source=src, rating=self._rate(stim, rate), explanation=lib.ESS_EXPL + real, tpl=self.p + '_essay', detail='Section B · essay pair')

    def context(self, sub, rate, src, title, figs, b, c, q1, s1, q2, s2, q3, s3, q4, s4, real, facts=''):
        """figs: the two figures of Extract A. b, c: (heading, [paragraphs]). q3, q4: (extract letter, quotation, question)."""
        ls = {}
        for x, paras in (('B', b[1]), ('C', c[1])):
            n = sum(len(_wrap(' '.join(p.split()), 84)) for p in paras)
            assert 15 <= n <= 22, '%s, Extract %s has %d lines: an AQA extract has 15 to 22' % (title, x, n)
            ls[x] = _ctx.lines([' '.join(p.split()) for p in paras])
        at = lambda t: cite(t, lambda x, p: 'Extract %s %s' % (x, lib.lines_of(ls[x], p)), r'\[\[([BC]):(.+?)\]\]')
        stem = lambda q: "Extract %s (%s) states that '%s'.\n\n%s" % (q[0], lib.lines_of(ls[q[0]], q[1]), q[1], q[2])
        body = 'Context 1: ' + title
        assert 'diagram' in q3[2]
        ea = svg_extract(figs)
        src_line = xs(' '.join(b[1] + c[1]) + ea['alt'], facts)
        full = lambda head, x: ('Extract %s: %s' % (x, head), ls[x], src_line)
        before = len(self.B.items)
        _ctx.context(self.B, self.name, sub, title=title, extract_a=ea, extracts=[full(b[0], 'B'), full(c[0], 'C')],
                     p01=(q1, s1), p02=(q2, [at(x) for x in s2] + [READ]), p03=(stem(q3), [at(x) for x in s3] + [TOP]), p04=(stem(q4), [at(x) for x in s4]),
                     source=src, rating=rate[0], tpl=self.p + '_ctx', real=real)
        self._rate(self.B.items[before]['q'], rate)
