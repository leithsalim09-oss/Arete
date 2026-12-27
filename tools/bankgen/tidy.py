"""Last pass over every string gen.py writes: the slips templates make when a random number lands on 1, 0 or a negative
(1x, + -3, - -2, x/1, £-4). It only rewrites how something is written, never its value."""
import re
V = r'a-zA-Zθλμπαβ'
RULES = [
    (r'£-(\d[\d,. ]*\d|\d)', r'-£\1'),
    (r'(?<![\d.^/,\w)}°|])1(?=[a-zθλμ](?![a-zA-Z(])|e\^|√)', ''),                       # 1x -> x (not h^-1(x), 1.1x, 2/1x)
    (r'(?<=[ (=\-])1 (?=(?:ln|sin|cos|tan|sec|cosec|cot)\b|sqrt\()', ''),                # 1 ln x -> ln x
    (r'(?<=\d) \+ -(\d+(?:\.\d+)?)(?=\))', r' + (-\1)'),                                  # pairs of (6 + (-5))
    (r'\+ -(?=[\d(√' + V + r'])(?!\d+\^)', '- '),                                                 # 3 + -2 -> 3 - 2
    (r'(?<=[\w)] )- -(\d+(?:\.\d+)?(?:/\d+)?)', r'- (-\1)'),                             # 3 - -1 -> 3 - (-1)
    (r'([×x]) -(\d+(?:\.\d+)?(?:/\d+)?)(?![\d(])', r'\1 (-\2)'),                         # 2 x -3 -> 2 x (-3)
    (r'(?<!\w)\((-?\d+)/1\)', r'\1'), (r'\((-?\d+)/1\)', r'(\1)'),
    (r'(?<=[( ])\(([a-z])\)\^', r'\1^'), (r'e\^\(([a-z])\)', r'e^\1'), (r'(?<![\w.^/)])(-?\d+)/1(?![\d./])', r'\1'), (r'\((\([^()]*\))/1\)', r'\1'),
    (r'\(([a-z]) \+ 0\)\^', r'\1^'), (r'\(([a-z]) \+ 0\)', r'\1'),
    (r'(?<=[a-z\d)]) [+-] 0(?=$|\n| =| cso|, )', ''),
    (r'(?<=[a-z])\^1(?![\d/.])(?=[ ,)]|$)', ''),
    (r'(?<=[\d)]) [+-] 0[a-z](?= )', ''),                                                # 6n^2 - 0n - 864
    (r'(?<=\d)(?<!C\d) (?=[yk]\^\d)', ''),                                                      # 2 y^6 -> 2y^6
    (r'(?<![\d.])\b1 (second|metre|minute|hour|day|week|month|year)s\b', r'1 \1'),
]
RULES = [(re.compile(a), b) for a, b in RULES]

PROB = re.compile(r'P\([^()]*\)')

# a lone part (a) is not how a paper sets a question: its words join the stem and its marks become the question's
def lone_part(it):
    p = it.pop('parts')[0]
    it['q'] += ('\n' + p['q'] if p['q'] else ''); it['scheme'] = p['scheme']

def tidy(s):
    for rx, to in RULES: s = rx.sub(to, s)
    return PROB.sub(lambda m: m.group(0).replace(' n ', ' ∩ ').replace(' u ', ' ∪ '), s)      # P(A n B) -> P(A ∩ B)

def tidy_item(it):
    if len(it.get('parts') or []) == 1: lone_part(it)
    for k in ('q', 'explanation'): it[k] = tidy(it[k])
    for rows in [it.get('scheme') or []] + [p['scheme'] for p in it.get('parts') or []]:
        for r in rows: r[1] = tidy(r[1])
    for p in it.get('parts') or []: p['q'] = tidy(p['q'])
    return it
