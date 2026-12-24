"""Rebuild maths-stretch.js, the Maths stretch set, and stretch-topics.js, how many questions each Arete topic has in it. Run from the repo root: python3 tools/stretch/build.py
Needs mpmath. Every question's second solve runs first, and one that disagrees with its mark scheme stops the build."""
import importlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from notes import NOTES
ORDER = ['t_integration', 't_differentiation', 't_algebra', 't_trigonometry', 't_sequences', 't_coordinate', 't_exponentials', 't_vectors', 't_numerical', 't_proof', 't_equations']

topics, seen, bad = [], set(), 0
spec = open(os.path.join(HERE, '..', '..', 'docs', 'maths-spec.md'), encoding='utf-8').read()
for mod in ORDER:
    T = importlib.import_module(mod).T
    for it, check in T.items:
        assert it['id'] not in seen, it['title']
        seen.add(it['id'])
        year, q = re.fullmatch(r'(\d{4}(?: Nov)? P\d) (Q\d+)', it['source']).groups()
        paper = open(os.path.join(HERE, '..', '..', 'docs', 'papers', year.lower().replace(' ', '-') + '.md'), encoding='utf-8').read()
        assert re.search(r'\| *%s\b' % q[1:], paper) or q in paper, (it['title'], 'no such real question', it['source'])
        for c in it['topics']: assert re.search(r'\b' + re.escape(c) + r'\b', spec), (it['title'], c)
        try: check()
        except Exception as err: bad += 1; print('DISAGREES', mod, it['title'], repr(err))
    qs = [it for it, _ in T.items]
    topics.append({'key': T.key, 'name': T.name, 'onMock': T.on_mock, 'questions': qs})
    print('%-26s %3d questions %4d marks' % (T.name, len(qs), sum(q['marks'] for q in qs)))
unused = set(NOTES) - {it['title'] for t in topics for it in t['questions']}
assert not unused, unused
if bad: sys.exit('%d question(s) failed the second solve: nothing written' % bad)
out = os.path.join(HERE, '..', '..', 'maths-stretch.js')
with open(out, 'w', encoding='utf-8') as f:
    f.write('/* Maths stretch set: harder than A*. Made by tools/stretch/build.py, do not edit by hand. Read only by stretch.html.\n'
            '   Never load this in index.html or add it to A.SEEDS: these questions must not reach ratings or papers (docs/maths-stretch.md). */\n'
            'window.ARETE_STRETCH = ' + json.dumps({'topics': topics}, ensure_ascii=False, indent=1) + ';\n')
count = {}
for t in topics:
    for q in t['questions']:
        for code in q['topics']: count[code] = count.get(code, 0) + 1
with open(os.path.join(HERE, '..', '..', 'stretch-topics.js'), 'w', encoding='utf-8') as f:
    f.write('/* How many Maths stretch questions use each topic. Made by tools/stretch/build.py. Numbers only: the app uses it to show a link. */\n'
            'window.ARETE_STRETCH_TOPICS = ' + json.dumps(dict(sorted(count.items(), key=lambda kv: [int(n) for n in kv[0].split('.')]))) + ';\n')
print(sum(len(t['questions']) for t in topics), 'questions written')
