"""Question pack generator for Arete. Every question is built from a template with random numbers,
and every answer is computed with sympy, so nothing is typed by hand. Run gen.py to rebuild packs-*.js."""
from decimal import Decimal, ROUND_HALF_UP
import random, json, hashlib, signal
class Slow(BaseException): pass
def _alarm(*a): raise Slow()
from sympy import *
import re as _re

x, y, t, u, k, n, r, theta = symbols('x y t u k n r theta')
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'

def fmt(e, asc=False):
    """sympy expression -> Arete plain maths (docs/question-format.md)."""
    if isinstance(e, str): return e
    if isinstance(e, (int, float)): e = sympify(e)
    if isinstance(e, Pow) and isinstance(e.base, Add) and e.exp.is_Rational and e.exp > 0:
        ex = e.exp
        if ex == Rational(1, 2): return 'sqrt(' + fmt(e.base, asc) + ')'
        return '(' + fmt(e.base, asc) + ')^' + (str(ex) if ex.is_Integer else '(' + str(ex) + ')')
    if isinstance(e, Add) and not e.free_symbols:
        c, rest = e.as_independent(*[a for a in e.atoms(Pow) if not a.is_Rational] or [pi, E])
        if c != 0 and rest != 0:
            rs = fmt(rest)
            return fmt(c) + (' - ' + rs[1:] if rs.startswith('-') else ' + ' + rs)
    order = 'rev-lex' if asc else 'grlex'
    if isinstance(e, Add) and len(e.free_symbols) == 1:
        v = list(e.free_symbols)[0]
        try:
            p = Poly(e, v)
            if p.degree() == 1 and p.all_coeffs()[0] < 0 and p.all_coeffs()[1] > 0: order = 'rev-lex'
        except Exception: pass
    s = sstr(e, order=order)
    s = s.replace('**', '^')
    s = _re.sub(r'exp\(', 'e^(', s)
    s = _re.sub(r'\blog\(', 'ln(', s)
    s = s.replace('E^', 'e^')
    s = _re.sub(r'e\^\(([a-z0-9])\)', r'e^\1', s)
    s = _re.sub(r'\bE\b', 'e', s)
    s = _re.sub(r'(\d)\*(?=[a-zA-Z(])', r'\1', s)       # 3*x -> 3x
    s = _re.sub(r'\)\*\(', ')(', s)
    s = _re.sub(r'(?<![a-z])([a-z])\*([a-z])(?![a-z(^])', r'\1\2', s)  # h*x -> hx
    s = _re.sub(r'([a-z0-9)])\*([a-z(])', r'\1 \2', s)   # x*sin(x) -> x sin(x)
    s = s.replace('*', ' x ')
    s = _re.sub(r'\^\((\d+)\)', r'^\1', s)
    s = _re.sub(r'(\d)(sqrt|sin|cos|tan|sec|csc|cot|ln|e\^|pi)', r'\1 \2', s)
    s = _re.sub(r'\b(sin|cos|tan|sec|csc|cot)\((\w+)\)\^(\d)', r'\1^\3 \2', s)
    s = _re.sub(r'\b(sin|cos|tan|sec|csc|cot)\(([\w/]+)\)', r'\1 \2', s)
    s = _re.sub(r'\(-(\d*)([a-z]) \+ (\d+)\)', r'(\3 - \1\2)', s)
    s = s.replace('csc', 'cosec').replace('acosec','arccosec')
    s = _re.sub(r'\ba(sin|cos|tan) ', r'arc\1 ', s)
    return s

def half_up(v, d):
    """v to d decimal places as text, a 5 rounding up as it does on paper (21.25 -> 21.3; '%.1f' gives 21.2)"""
    q = Decimal('%.12g' % float(v)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return '%.*f' % (max(d, 0), q)

def num(v, sf=3):
    """number to sf significant figures as text"""
    v = float(v)
    if v == 0: return '0'
    from math import log10, floor
    d = sf - int(floor(log10(abs(v)))) - 1
    return half_up(v, d)

def dp(v, d): return half_up(v, d)

def Q(topic, sub, diff, q, parts=None, scheme=None, expl='', style='exam', source=None):
    d = {'type': 'exam', 'subject': 'maths', 'topic': topic, 'subtopic': sub, 'difficulty': diff, 'style': style, 'q': q, 'explanation': expl}
    if parts: d['parts'] = [{'label': chr(97 + i), 'q': p[0], 'scheme': p[1]} for i, p in enumerate(parts)]
    else: d['scheme'] = scheme
    if source: d['source'] = source
    assert q.strip(), 'empty q'
    return d

def text_key(it):
    """What makes a question itself: its text and its parts' text, never the mark scheme, so a better scheme keeps the id
    (gen.py also keeps the id an older pack gave the same text)."""
    return it['q'] + json.dumps([p['q'] for p in it['parts']] if it.get('parts') else '')

class Bank:
    def __init__(self, seed=1):
        self.items, self.seen = [], set()
        self.rng = random.Random(seed)
    def run(self, tmpl, count, tries=400):
        got = 0
        for _ in range(tries):
            if got >= count: break
            signal.signal(signal.SIGALRM, _alarm); signal.alarm(8)
            try: it = tmpl(self.rng)
            except Slow: continue
            except (ZeroDivisionError, ValueError, AssertionError, TypeError, IndexError, KeyError, AttributeError): continue
            finally: signal.alarm(0)
            if not it: continue
            key = text_key(it)
            if key in self.seen: continue
            self.seen.add(key)
            it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
            it['tpl'] = tmpl.__name__
            self.items.append(it); got += 1
        return got

def tm(c, s, first=False):
    """signed term: tm(-3, 'cos x') -> '- 3 cos x'; tm(1, 'tan x') -> '+ tan x'"""
    c = sympify(c)
    if c == 0: return ''
    a = abs(c); body = (s if a == 1 else fmt(a) + ' ' + s) if s else fmt(a)
    if first: return ('-' if c < 0 else '') + body
    return ('- ' if c < 0 else '+ ') + body
def poly_in(co, s):
    """co = [a, b, c] -> 'a s^2 + b s + c' with s like 'cos x' -> uses cos^2 x"""
    fn, arg = s.split(' ', 1) if ' ' in s else (s, '')
    sq = (fn + '^2 ' + arg) if arg else s + '^2'
    out = [tm(co[0], sq, True), tm(co[1], s), tm(co[2], '')]
    return ' '.join(o for o in out if o)


def bin_line(n, cx, k=3):
    """The binomial series written out with its numbers, as a mark scheme M1 shows it:
    1 + (-1/2)(4x) + ((-1/2)(-3/2)/(2!))(4x)^2 + ... up to k terms (k = 3 gives the x^2 term)."""
    from sympy import Rational, factorial
    n = Rational(n); out = ['1']; fs = []
    for r in range(1, k):
        fs.append('(%s)' % fmt(n - r + 1))
        out.append(('(' + ''.join(fs) + '/(%d!))' % r if r > 1 else ''.join(fs)) + '(%s)' % fmt(cx) + ('^%d' % r if r > 1 else ''))
    return ' + '.join(out)
