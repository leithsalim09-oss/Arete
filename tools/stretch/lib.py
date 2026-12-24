"""Maths stretch set: the format of a question and the second solve.

Each topic module calls S(...) once per question. The mark scheme is the first solve, worked by hand. `check` is the second:
it gets the same answers a different way (numerical integration, root finding, brute force) and compares them, so a slip in
the scheme stops the build. See docs/maths-stretch.md."""
import hashlib, math, re
import mpmath as mp
from notes import NOTES

mp.mp.dps = 30
SHOW = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\n'
CODES = {'M1', 'dM1', 'ddM1', 'A1', 'A1*', 'A1ft', 'B1', 'B1ft', '-'}


def plain(s):
    """Shorthand used in the topic modules -> the spelling A.mathHtml draws (docs/question-format.md)."""
    s = re.sub(r'\bint (?=\S)', '∫ ', s)
    s = re.sub(r'-> (-?)infinity', r'-> \1∞', s)
    s = re.sub(r' in R(?=\n|,|$)', ' ∈ ℝ', s)
    # x^3/8 is drawn as the power 3/8: it has to be written (1/8)x^3 or x^(3/8)
    for p, q in re.findall(r'\^(\d+)/(\d+)', s): assert int(p) >= int(q) or math.gcd(int(p), int(q)) > 1, s
    s = re.sub(r'(?<![\w)^])(\d+)sqrt\((\w+)\)/(\d+)', r'(\1 sqrt(\2))/\3', s)
    return re.sub(r'(\d)sqrt\(', r'\1 sqrt(', s)


class Topic:
    def __init__(self, key, name, on_mock=True):
        self.key, self.name, self.on_mock, self.items = key, name, on_mock, []

    def S(self, topics, title, stem, parts, why, check, bold=''):
        """topics: Arete codes, main one first. parts: [(question, scheme)], scheme one 'CODE text' per line ('-' is a 0-mark note).
        bold: the letters that name vectors, which the paper prints in bold."""
        out = []
        for i, (q, scheme) in enumerate(parts):
            rows = []
            for line in scheme.strip().split('\n'):
                code, text = line.strip().split(' ', 1)
                assert code in CODES, (title, line)
                assert code not in ('dM1', 'ddM1') or '(needs the ' in text, ('name the mark it depends on', title, line)
                rows.append(['' if code == '-' else code, plain(text)])
            out.append({'label': chr(97 + i), 'q': plain(q.strip()), 'scheme': rows})
        source, trap = NOTES[title]
        marks = sum(1 for p in out for r in p['scheme'] if r[0])
        it = {'id': 'st-' + hashlib.sha1((title + stem).encode()).hexdigest()[:10], 'topics': topics, 'title': title,
              'rank': 'S', 'marks': marks, 'q': plain(stem.strip()), 'parts': out, 'source': source, 'why': why, 'trap': plain(trap)}
        if bold: it['bold'] = bold
        self.items.append((it, check))


def eq(got, want, tol=1e-9):
    """The two solves agree."""
    got, want = mp.mpf(got), mp.mpf(want)
    assert abs(got - want) <= tol * max(1, abs(want)), (got, want)


def quad(f, *pts):
    return mp.quad(f, pts)


def roots(f, a, b, n=4000):
    """Every sign-changing root of f in (a, b), by scanning then bisecting. Jumps across an asymptote are dropped."""
    a, b = mp.mpf(a), mp.mpf(b)
    xs = [a + (b - a) * (i + mp.mpf('0.5137')) / n for i in range(n)]
    ys = [f(x) for x in xs]
    out = []
    for i in range(n - 1):
        if ys[i] * ys[i + 1] < 0:
            r = mp.findroot(f, (xs[i], xs[i + 1]), solver='anderson', tol=1e-20, verify=False)
            if abs(f(r)) < 1e-8: out.append(r)
    return out
