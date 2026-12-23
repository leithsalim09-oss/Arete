"""Helpers for writing Areté Economics flashcards (docs/econ-cards.md).

Each deck module defines TOPIC (the exact Areté topic name) and CARDS, a list made with the helpers below.
build.py turns every deck into cards/econ/<slug>.json, the add_cards items sent to Areté.
"""

C_S, C_D, C_NEW, C_X = '#7FD4B5', '#E7EEF0', '#B9ADFF', '#FFB020'


def B(front, back, *tags, dia=None):
    """Basic card: a definition or a fact to recall."""
    c = {'type': 'basic', 'front': front, 'back': back, 'tags': list(tags)}
    if dia:
        c['diagram'] = dia
    return c


def S(front, points, *tags, dia=None):
    """Scheme card: an exam question and the points that earn full marks."""
    c = {'type': 'scheme', 'front': front, 'points': list(points), 'tags': list(tags)}
    if dia:
        c['diagram'] = dia
    return c


def Z(text, *tags):
    """Cloze card: a method or a formula, worked through."""
    return {'type': 'cloze', 'front': text, 'tags': list(tags)}


def line(cid, label, a, b, color=C_D, dashed=False):
    c = {'id': cid, 'label': label, 'pts': [list(a), list(b)], 'color': color}
    if dashed:
        c['dashed'] = True
    return c


def eq(label, a, b, y=None, x=None):
    p = {'label': label, 'intersect': [a, b], 'guides': True}
    if y:
        p['yTick'] = y
    if x:
        p['xTick'] = x
    return p


def at(label, xy, y=None, x=None, guides=True):
    p = {'label': label, 'at': list(xy), 'guides': guides}
    if y:
        p['yTick'] = y
    if x:
        p['xTick'] = x
    return p


def axes(alt, xl, yl, curves, points=(), shifts=()):
    d = {'type': 'axes', 'alt': alt, 'xLabel': xl, 'yLabel': yl, 'curves': list(curves)}
    if points:
        d['points'] = list(points)
    if shifts:
        d['shifts'] = [{'from': a, 'to': b} for a, b in shifts]
    return d


def cross(a, b):
    """Where two straight curves meet (for checking diagrams and placing 'at' points)."""
    (x1, y1), (x2, y2) = a
    (x3, y3), (x4, y4) = b
    m1 = (y2 - y1) / (x2 - x1) if x2 != x1 else None
    m2 = (y4 - y3) / (x4 - x3) if x4 != x3 else None
    if m1 is None:
        return x1, y3 + m2 * (x1 - x3)
    if m2 is None:
        return x3, y1 + m1 * (x3 - x1)
    x = (y3 - m2 * x3 - y1 + m1 * x1) / (m1 - m2)
    return x, y1 + m1 * (x - x1)


def on(a, x):
    (x1, y1), (x2, y2) = a
    return y1 + (y2 - y1) * (x - x1) / (x2 - x1)


# Standard curves, 0 to 100 on both axes
S1 = ((8, 12), (92, 86))
D1 = ((8, 86), (92, 12))
S_LEFT = ((8, 30), (80, 94))
S_RIGHT = ((20, 6), (100, 76))
D_RIGHT = ((26, 90), (90, 33.8))
# shorter copies for curves with long labels, so the label fits inside the figure
S1s = ((8, 12), (80, 75.4))
D1s = ((8, 86), (80, 22.6))
D_LEFT = ((8, 66), (76, 6))
