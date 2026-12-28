"""Joins 1-mark parts into bigger ones (28 Dec 2026, docs/mock-bank/real-layouts.md).

In the real papers 6% of parts are worth 1 mark and a part is worth 3.9 marks on average. Many questions here were broken into
four or five parts of 1 mark. Nothing is reworded: neighbouring parts become one part that asks for both things, as Eduqas does
("State ... Explain ..."), and every mark stays. Ids are worked out before this runs, so progress is kept."""
import re
from core import marks

BIG = 6        # no joined part is worth more than this
STEPS = 3      # or asks for more than this many things
KEEP = set()   # templates that read better as they were

def loose(part):
    """True when the scheme offers more points than marks: joining it would let a spare point pay for the other half"""
    return any(not r[0].isdigit() for r in part['scheme'])

def small(q): return marks(q['scheme']) == 1

def due(it):
    ps = it.get('parts') or []
    return (it['style'] == 'exam' and it['tpl'] not in KEEP and not it['tpl'].startswith('rl') and len(ps) >= 3
            and it.get('source') != '2018 C1 Q4'   # this one real question has 1 + 1 + 1 + 5
            and all(re.fullmatch('[a-z]', p['label']) for p in ps)
            and (sum(map(small, ps)) >= 2 or 2 * sum(map(small, ps)) >= len(ps)))

VERB = r'(State|Explain|Describe|Give|Write|Show|Draw|Complete|Calculate|Convert|Suggest|List|Name|Identify|Define|Find|Compare|Evaluate|Discuss|Outline|Trace|Simplify|Prove|Use|Work|Add|Rewrite|Change|Say|Correct|Choose|Estimate|Copy|How|What|Why|Which)\b'
def asks(p): return bool(re.search(r'(^|[.:;,?]\s+|\n|\band |\bthen )' + VERB, p['q']))

ORDER = ['First', 'Second', 'Third', 'Fourth']

def pages(ps):
    """Groups of neighbours: each 1-mark part goes with the smaller neighbour that has room, and at least two parts stay"""
    g = [[p] for p in ps]
    size = lambda x: sum(marks(p['scheme']) for p in x)
    while len(g) > 2:
        best = None
        for i in (i for i, x in enumerate(g) if size(x) == 1 and not loose(x[0])):
            for j in (i - 1, i + 1):
                if 0 <= j < len(g) and not any(map(loose, g[j])) and size(g[i]) + size(g[j]) <= BIG and len(g[i]) + len(g[j]) <= STEPS:
                    k = (size(g[j]), j < i, min(i, j))
                    if best is None or k < best: best = k
        if best is None: break
        a = best[2]; g[a:a + 2] = [g[a] + g[a + 1]]
    return g

def listed(ps):
    """The things a stem asks about ("State the protocol for each of the following"), as one numbered list"""
    return {'q': '\n'.join('%d. %s' % (n, p['q']) for n, p in enumerate(ps, 1)),
            'scheme': [[r[0], '%d: %s' % (n, r[1])] + r[2:] for n, p in enumerate(ps, 1) for r in p['scheme']]}

def joined(ps):
    text = [p['q'] for p in ps]
    short = len(ps) > 1 and any(len(p['scheme']) == 1 and len(p['scheme'][0][1]) <= 25 for p in ps)   # "4" alone does not say what it answers
    rows = [[r[0], ('%s: ' % ORDER[n] if short and k == 0 else '') + r[1]] + r[2:] for n, p in enumerate(ps) for k, r in enumerate(p['scheme'])]
    return {'q': ('\n' if any('\n' in t for t in text) else ' ').join(text), 'scheme': rows}

def merge(it):
    """Joins the parts of one question in place. True when it changed."""
    if not due(it): return False
    ps = it['parts']
    bare = [p for p in ps if not asks(p)]
    if bare and (bare != ps[:len(bare)] or len(bare) < 2 or any(map(loose, bare)) or any('\n' in p['q'] for p in bare)): return False
    rest = ps[len(bare):]
    groups = ([bare] if bare else []) + (pages(rest) if rest else [])
    if len(groups) == len(ps): return False
    new, item = {}, {}
    for i, x in enumerate(groups):
        for n, p in enumerate(x, 1):
            new[p['label']] = 'abcdefgh'[i]
            if x is bare: item[p['label']] = n
    if bare: it['q'] = re.sub(r'\bpart \(([a-h])\)', lambda m: 'item %d' % item[m.group(1)], it['q'])
    out = []
    for i, x in enumerate(groups):
        mine = {p['label'] for p in x}
        def ref(m):
            lead, l = m.group(1) or '', m.group(2)
            if x is not bare and l in item: return lead + 'item %d' % item[l]
            if l in mine: return '' if lead in (' in ', ' to ') else lead + 'this part'
            return lead + 'part (%s)' % new[l]
        fixed = [dict(p, q=re.sub(r'( in | to )?\bpart \(([a-h])\)', ref, p['q'])) for p in x]
        out.append({'label': 'abcdefgh'[i], **(listed(fixed) if x is bare else joined(fixed))})
    if len(out) == 1: it['q'] += '\n' + out[0]['q']; it['scheme'] = out[0]['scheme']; del it['parts']
    else: it['parts'] = out
    return True
