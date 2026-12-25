"""Keeps ids when questions are reworded: python3 tools/csbank/reword.py, run BEFORE gen.py after an edit to a module.
Compares the modules with the built pack. A question whose text changed is matched to the one it replaced by its
template and its place in that template, and the pair is written to kept_ids.json, which gen.py reads. A template whose
number of questions changed cannot be matched this way: it is listed, and add_new=N in the call says N were added at
the end."""
import collections, json, os
import gen
from core import Bank, text_key

def main():
    B = Bank()
    for m in gen.MODULES: m.register(B)
    s = open(gen.OUT).read()
    old = json.loads(s[s.index('= [') + 2:s.rindex(']') + 1])
    kept, ids = gen.moved_ids(), {text_key(i): i['id'] for i in old}
    new_text = {text_key(i) for i in B.items}
    gone, came = collections.defaultdict(list), collections.defaultdict(list)
    for i in old:
        if text_key(i) not in new_text: gone[i['tpl']].append(i)
    for i in B.items:
        if text_key(i) not in ids: came[i['tpl']].append(i)
    for t in sorted(set(gone) | set(came)):
        if len(gone[t]) == len(came[t]):
            for a, b in zip(gone[t], came[t]):
                kept[b['id']] = a['id']
                print('kept', a['id'], t, '\n   was', a['q'][:150].replace('\n', ' / '), '\n   now', b['q'][:150].replace('\n', ' / '))
        elif gone[t]: print('LOOK AT', t, len(gone[t]), 'gone', len(came[t]), 'new:', [i['id'] for i in gone[t]])
        else: print('new', t, len(came[t]))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kept_ids.json'), 'w') as f: json.dump(kept, f, indent=0, sort_keys=True)

if __name__ == '__main__': main()
