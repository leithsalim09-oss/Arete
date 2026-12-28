"""Builds the built-in Economics question pack packs-econ.js: python3 tools/econbank/gen.py (from the repo root).
Standard library only, deterministic: the same code always gives the same questions and ids.
How the questions are made and checked: docs/econ-bank.md."""
import re, json, hashlib, os, sys, collections, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import Bank, text_key, marks
import reword
import t_el_mcq, t_el_data, t_el_long, t_el_astar, t_el_ctx, t_pc_mcq, t_pc_data, t_pc_long, t_pc_astar, t_pc_ctx, t_pd, t_lm, t_mf, t_gi, t_ad, t_ep, t_fm, t_fp, t_ss, t_ie, t_mo, t_eg, t_me, t_bd, t_ms, t_pm, t_iw, ranks

MODULES = [t_el_mcq, t_el_data, t_el_long, t_el_astar, t_el_ctx, t_pc_mcq, t_pc_data, t_pc_long, t_pc_astar, t_pc_ctx,
           t_pd, t_lm, t_mf, t_gi, t_ad, t_ep, t_fm, t_fp, t_ss, t_ie, t_mo, t_eg, t_me, t_bd, t_ms, t_pm, t_iw]
# the 9, 15 and 25-mark questions at B, A and A* of each topic (x_<topic>.py), and more multiple choice (m_<topic>.py)
MODULES += [importlib.import_module(f[:-3]) for f in sorted(os.listdir(os.path.dirname(os.path.abspath(__file__)))) if f.startswith(('x_', 'm_')) and f.endswith('.py')]
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'packs-econ.js')

def old_ids(path):
    if not os.path.exists(path): return {}
    s = open(path).read()
    # the data pairs once ended 'Figure 1 is shown below.' (Leith, 23 Dec 2026: never write that); they keep their ids
    return {text_key(dict(it, q=it['q'].replace('\n\nFigure 1 is shown below.', ''))): it['id'] for it in json.loads(s[s.index('= [') + 2:s.rindex(']') + 1])}

def old_by_question(path):
    """an essay whose introduction is rewritten but whose question stays the same keeps its id, and so its history"""
    if not os.path.exists(path): return {}
    s, seen = open(path).read(), collections.defaultdict(list)
    for it in json.loads(s[s.index('= [') + 2:s.rindex(']') + 1]):
        if it['type'] != 'mcq': seen[(it['topic'], it['parts'][-1]['q'])].append(it['id'])
    return {k: v[0] for k, v in seen.items() if len(v) == 1}

def old_options(path):
    if not os.path.exists(path): return {}
    s = open(path).read()
    return {(it['topic'], it['q']): it['options'] for it in json.loads(s[s.index('= [') + 2:s.rindex(']') + 1]) if it['type'] == 'mcq'}

def rank(r): return 'B' if r < 1700 else 'A' if r < 1900 else 'A*'

def total_topics(items): return {it['topic'] for it in items if it['type'] == 'mcq'}

# essays and a nine-marker that named a real question on another topic (28 Dec 2026)
WRONG_TOPIC = {'xfm_25_10', 'xms2_25_13', 'xfi2_25_18', 'xpd2_15_11', 'xin2_15_6', 'xms_15_8', 'xme2_9_3'}

def relabel(it):
    """Papers 1 and 2 have no multiple choice, so a multiple choice question can't follow one of their questions."""
    if it['type'] == 'mcq' and re.search(r'P[12] Q', it['source']): it['source'] = 'AQA style, Paper 3 Section A'
    elif it['tpl'] in WRONG_TOPIC: it['source'] = 'AQA style, %s' % ('9-mark' if '_9_' in it['tpl'] else '15-mark' if '_15_' in it['tpl'] else '25-mark')

def main():
    B, new = Bank(), reword.load()
    for m in MODULES: m.register(B)
    B.finalise({**old_options(OUT), **{(w['topic'], w['q']): w['options'] for w in reword.was(new)}})   # multiple choice keys spread evenly over A to D in each topic (asserted inside)
    ranks.apply(B.items, B.rated)   # every question's rating and sub-topic, judged one by one (ranks.py)
    for it in B.items:   # one-off definition questions are not copies of each other, so each is a family of its own (topic.py _fam)
        if it['tpl'] in ('el_concept', 'pc_concept'): it['tpl'] += '_' + hashlib.sha1(it['q'].encode()).hexdigest()[:6]
    old, same = old_ids(OUT), old_by_question(OUT)
    old.update({text_key(w): w['id'] for w in reword.was(new)})
    for it in B.items: it['id'] = old.get(text_key(it)) or (it['type'] != 'mcq' and same.get((it['topic'], it['parts'][-1]['q']))) or it['id']
    assert len({it['id'] for it in B.items}) == len(B.items)
    reword.apply(B.items, new)
    for it in B.items: relabel(it)
    for it in B.items:   # never point at the figure (Leith, 23 Dec 2026): AQA does not
        assert 'shown below' not in it['q'] + ''.join(p['q'] for p in it.get('parts', [])), it['q'][:80]
    for it in B.items:   # a question that says Figure always has a real chart
        text = ' '.join([it['q']] + [p['q'] for p in it.get('parts', [])])
        assert ('Figure' not in text) or it.get('diagram'), it['q'][:80]
    TROW = re.compile(r'^[^|\n]{1,14} \| .*\|')   # diagrams.js and exam-math.js draw a table only from rows like this
    for it in B.items:
        for text in [it['q']] + [p['q'] for p in it.get('parts', [])]:
            for line in text.split('\n'):
                assert ' | ' not in line or TROW.match(line.strip()), ('row would not render as a table', line)
    long = 0
    for it in B.items:   # every 25-mark scheme names real cases and ends in a judgement (Leith's KA2 and PC essay notes)
        for p in it.get('parts') or [it]:
            if it['type'] != 'mcq' and re.search(r'(?i)(^|economics, )(assess|evaluate) the view', p['q'].split('\n')[-1]):
                text = json.dumps(p['scheme'], ensure_ascii=False)
                assert 'Examples:' in text and 'verall assessment' in text, ('25-mark scheme without examples or a judgement', p['q'][-90:])
                long += 1
    assert long >= 170, long
    keys = collections.Counter((it['topic'], 'ABCD'[it['answer']]) for it in B.items if it['type'] == 'mcq')
    for t in total_topics(B.items): assert max(keys[(t, l)] for l in 'ABCD') - min(keys[(t, l)] for l in 'ABCD') <= 1, ('keys not spread evenly', t)
    total, kinds = collections.Counter(), collections.Counter()
    for it in B.items:
        total[it['topic']] += 1
        kinds[(it['type'] if it['type'] == 'mcq' else it.get('detail', 'exam'), rank(it['difficulty']))] += 1
    body = json.dumps(B.items, separators=(',', ':'), ensure_ascii=False)
    with open(OUT, 'w') as f:
        f.write('/* Built-in Economics question pack "econ": %d AQA-style questions made by tools/econbank/gen.py. Do not edit by hand. */\n' % len(B.items))
        f.write('(function () { const A = window.A; A.SEEDS = A.SEEDS || {}; A.SEEDS.packs = A.SEEDS.packs || {}; A.SEEDS.packs["econ"] = %s; })();\n' % body)
    for k in sorted(total):
        print('%4d  %s   keys %s' % (total[k], k, ' '.join('%s%d' % (l, keys[(k, l)]) for l in 'ABCD')))
        bands = collections.Counter(rank(it['difficulty']) for it in B.items if it['topic'] == k)
        print('      B %d, A %d, A* %d, marks %d, mcq %d' % (bands['B'], bands['A'], bands['A*'], sum(sum(marks(p['scheme']) for p in it['parts']) if it.get('parts') else it['marks'] for it in B.items if it['topic'] == k),
              sum(1 for it in B.items if it['topic'] == k and it['type'] == 'mcq')))
    for k in sorted(kinds): print('      %-34s %-3s %d' % (k[0], k[1], kinds[k]))
    print('total', len(B.items), 'marks', sum(it.get('marks') or sum(marks(p['scheme']) for p in it['parts']) if it.get('parts') else it.get('marks') or marks(it['scheme']) for it in B.items))

if __name__ == '__main__': main()
