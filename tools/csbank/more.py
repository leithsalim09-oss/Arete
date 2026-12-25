"""Helpers for the second set of Component 2 questions (t_os2.py, t_sec2.py, t_hash2.py, t_net2.py, t_arch2.py).

Every question gives a `why`: the reason it has its rank, from the real papers and examiner reports. It is not shown in
the app, but the build stops if it is missing. Ranks: B 1550 to 1690, A 1700 to 1890, A* 1900 to 2040."""
from t_os import SYN

def S(n, *lines):
    """A mark scheme worth n marks. A line starting '!' is a 0 mark note ('Do not accept ...'). With more points than
    marks it is the Eduqas 'award one mark for each of the following, up to a maximum of n': the extra points are
    ALT 1. A line starting '#' replaces that opening sentence."""
    points = [l for l in lines if l[0] not in '!#']
    head = [l[1:] for l in lines if l[0] == '#']
    assert len(points) >= n > 0, (n, lines)
    if len(points) > n and not head: head = ['Award one mark for each of the following, up to a maximum of %d marks.' % n]
    return [['', h] for h in head] + [['1', p] for p in points[:n]] + [['ALT 1', p] for p in points[n:]] + [['', l[1:]] for l in lines if l[0] == '!']

BANDS = {8: ('7 to 8', '4 to 6', '1 to 3'), 9: ('7 to 9', '4 to 6', '1 to 3'), 10: ('8 to 10', '4 to 7', '1 to 3'), 11: ('8 to 11', '4 to 7', '1 to 3'), 12: ('10 to 12', '5 to 9', '1 to 4')}

def essay(n, top, *points):
    """A banded answer worth n marks. top says what the best answers do in this question. Each valid point is ticked,
    and the band rows cap the mark when the points are listed rather than argued."""
    hi, mid, low = BANDS[n]
    assert len(points) >= n, (n, len(points))
    lim = mid.split(' to ')[1]
    return [['', 'Banded question. Decide the band first, then the mark within it.'],
            ['', '%s marks: a sustained line of reasoning that is coherent, relevant and logically structured, clear knowledge of the indicative content, a balanced discussion justified with examples, and technical terms used confidently and accurately. %s' % (hi, top)],
            ['', '%s marks: an adequate line of reasoning with some structure, sound knowledge of the indicative content, some examples and mostly correct technical terms. A list of points that are not developed or linked cannot score more than %s.' % (mid, lim)],
            ['', '%s marks: a few relevant points, limited structure and few technical terms.' % low],
            ['', 'Indicative content: tick one row for each valid point that is explained, up to %d.' % n]] + \
           [['1', p] for p in points[:n]] + [['ALT 1', p] for p in points[n:]]

class Set:
    def __init__(self, B, topic, prefix):
        self.B, self.topic, self.prefix, self.n = B, topic, prefix, 0

    def add(self, sub, r, src, why, q, *parts, scheme=None, expl='', diagram=None, code=None):
        assert why and src and 1550 <= r <= 2040 and not 1690 < r < 1700 and not 1890 < r < 1900, q[:50]
        self.n += 1
        it = self.B.add(self.topic, sub, q, scheme=scheme, parts=list(parts) or None, source=src, style='exam', rating=r,
                        tpl='%s_%d' % (self.prefix, self.n), explanation=expl, diagram=diagram, code=code)
        assert it, 'already in the bank: ' + q[:60]
        return it
