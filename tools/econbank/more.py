"""Shorter calls for the essay-bank modules (x_more_*.py, 26 Dec 2026): 9, 15 and 25-mark questions, each with its own rating,
the real question it twins and a dated note of what was checked."""
from topic import Topic

CHECKED = 'Checked 26 Dec 2026: '
DIA = 'With the help of a diagram, '

class More:
    def __init__(self, B, name, prefix): self.T = Topic(B, name, prefix)

    def nine(self, sub, n, why, src, title, text, quote, ask, diagram, points, real, facts=''):
        """real: what was checked at the source; it starts with '-' when nothing in the extract is a checked figure"""
        self.T.nine(sub, (n, why), src, title, text, quote, ask if 'diagram' in ask else DIA + ask, diagram, points, real=self._real(real), own=True, facts=facts)

    def e15(self, sub, n, why, src, stim, q, points, real): self._one(15, sub, n, why, src, stim, q, points, real)

    def e25(self, sub, n, why, src, stim, q, points, real):
        assert any(p.startswith('Examples: ') for p in points), q
        self._one(25, sub, n, why, src, stim, q, points, real)

    def _one(self, m, sub, n, why, src, stim, q, points, real):
        stim = ' '.join(stim.split())
        assert 40 <= len(stim.split()) <= 95, (len(stim.split()), stim[:80])
        self.T.one(sub, (n, why), src, m, stim, q, points, self._real(real))

    def _real(self, real): return real[1:].strip() if real.startswith('-') else CHECKED + real
