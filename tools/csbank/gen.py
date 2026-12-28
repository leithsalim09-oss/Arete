"""Builds the built-in Comp Sci question pack packs-cs.js: python3 tools/csbank/gen.py (from the repo root).
Standard library only. Every module is deterministic, so the same code always gives the same questions and ids.
How the questions are made and checked: docs/cs-bank.md."""
import glob, importlib, json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import Bank, text_key, marks
import labels, merge
import t_sql, t_er, t_db_theory, t_datarep, t_hash, t_net, t_os, t_sec, t_arch, t_bool, t_bigo, t_bnf, t_algo, t_struct, t_prog, t_sdev, t_trace, t_thin

MODULES = [t_sql, t_er, t_db_theory, t_datarep, t_hash, t_net, t_os, t_sec, t_arch, t_bool, t_bigo, t_bnf, t_algo, t_struct, t_prog, t_sdev, t_trace, t_thin]
# the second set of Component 2 questions, one module per topic (t_os2.py and so on), found by name
MODULES += [importlib.import_module(os.path.basename(f)[:-3]) for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 't_*2.py')))]
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'packs-cs.js')

def old_ids(path):
    if not os.path.exists(path): return {}
    s = open(path).read()
    return {text_key(it): it['id'] for it in json.loads(s[s.index('= [') + 2:s.rindex(']') + 1])}

def moved_ids():
    """kept_ids.json: {id the new wording would get: the id it had before}. When a question is reworded, its old id is
    noted here (python3 tools/csbank/reword.py), so a learner's progress on it is not lost."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kept_ids.json')
    return json.load(open(p)) if os.path.exists(p) else {}

def main():
    B = Bank()
    for m in MODULES: m.register(B)
    old, kept = old_ids(OUT), moved_ids()
    for it in B.items: it['id'] = kept.get(it['id']) or old.get(text_key(it), it['id'])
    assert len({it['id'] for it in B.items}) == len(B.items), 'an id is used twice'
    B.items = [it for it in B.items if it['tpl'] not in labels.PUZZLES]
    print('labels changed', labels.fix(B.items))
    print('parts joined in', sum(merge.merge(it) for it in B.items))
    total, styles, mk = collections.Counter(), collections.Counter(), collections.Counter()
    for it in B.items:
        total[it['topic']] += 1; styles[(it['topic'], it['style'])] += 1
        mk[it['topic']] += sum(marks(p['scheme']) for p in it['parts']) if it.get('parts') else marks(it['scheme'])
    body = json.dumps(B.items, separators=(',', ':'), ensure_ascii=False)
    with open(OUT, 'w') as f:
        f.write('/* Built-in Comp Sci question pack "cs": %d Eduqas-style questions made by tools/csbank/gen.py. Do not edit by hand. */\n' % len(B.items))
        f.write('(function () { const A = window.A; A.SEEDS = A.SEEDS || {}; A.SEEDS.packs = A.SEEDS.packs || {}; A.SEEDS.packs["cs"] = %s; })();\n' % body)
    for k in sorted(total): print('%4d  %-22s exam %3d  skill %3d  marks %d' % (total[k], k, styles[(k, 'exam')], styles[(k, 'skill')], mk[k]))
    print('total', len(B.items))

if __name__ == '__main__': main()
