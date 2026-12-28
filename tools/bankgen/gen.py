"""Builds the built-in question packs: python3 tools/bankgen/gen.py (from the repo root).
Every module's templates use a fixed seed, so the same code always gives the same questions and ids."""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import Bank, text_key
from tidy import tidy_item
from ratings import rating, R as RATINGS
import fixes
import t_alg, t_fn, t_seq, t_trig, t_expdiff, t_int, t_stats, t_mech, t_dec, t_dec_stats, t_mock184, t_mock126, t_mock173, t_mock182, t_mock1210, t_mock172, t_mock174, t_mockspec, t_mock2026, t_mock156, t_mock125, t_mock131, t_mock144, t_mock150, t_mock127, t_mock161, t_mock146, t_mock158, t_mockB, t_mockspec2, t_mock1104, t_mock170, t_mock132, t_mock155, t_mock151, t_mock128, t_mock191, t_mock129, t_mock1103, t_mock163, t_mock165, t_mock141, t_mock166, t_mock192, t_mock181, t_mock122, t_mock185, t_mock193, t_mock143, t_mock164, t_mock190, t_mock157, t_mock145, t_mock183, t_mock142, t_mock124, t_mock171, t_mock133, t_mock123, t_mock1101, t_mock152, t_mock160, t_mock130, t_mock154, t_mock120, t_mock121, t_mock162, t_mock153, t_mock140, t_mock1100, t_mock1102, t_mock194, t_mock110, t_mock175, t_mock186, t_mock180, t_twist, t_fill1, t_fill2, t_fill3, t_fill4, t_fill5, t_fill6, t_fill7, t_fill8, t_fill9, t_top1, t_top2, t_real1, t_twist_stats, t_p3s1, t_p3s2, t_p3s3, t_p3s4, t_p3s5, t_p3s6, t_twist_mech, t_p3m1, t_p3m2, t_p3m3, t_p3m4, t_p3m5
import t_drill1, t_drill2, t_drill3, t_drill4, t_drill5, t_sl2
# newer modules keep their templates' ratings next to the templates (RATE), on the same scale as ratings.py
for _m in (t_dec, t_dec_stats, t_mock184, t_mock126, t_mock173, t_mock182, t_mock1210, t_mock172, t_mock174, t_mockspec, t_mock2026, t_mock156, t_mock125, t_mock131, t_mock144, t_mock150, t_mock127, t_mock161, t_mock146, t_mock158, t_mockB, t_mockspec2, t_mock1104, t_mock170, t_mock132, t_mock155, t_mock151, t_mock128, t_mock191, t_mock129, t_mock1103, t_mock163, t_mock165, t_mock141, t_mock166, t_mock192, t_mock181, t_mock122, t_mock185, t_mock193, t_mock143, t_mock164, t_mock190, t_mock157, t_mock145, t_mock183, t_mock142, t_mock124, t_mock171, t_mock133, t_mock123, t_mock1101, t_mock152, t_mock160, t_mock130, t_mock154, t_mock120, t_mock121, t_mock162, t_mock153, t_mock140, t_mock1100, t_mock1102, t_mock194, t_mock110, t_mock175, t_mock186, t_mock180, t_twist, t_fill1, t_fill2, t_fill3, t_fill4, t_fill5, t_fill6, t_fill7, t_fill8, t_fill9, t_top1, t_top2, t_real1, t_twist_stats, t_p3s1, t_p3s2, t_p3s3, t_p3s4, t_p3s5, t_p3s6, t_twist_mech, t_p3m1, t_p3m2, t_p3m3, t_p3m4, t_p3m5): RATINGS.update(_m.RATE)
for _m in (t_drill1, t_drill2, t_drill3, t_drill4, t_drill5, t_sl2): RATINGS.update(_m.RATE)

PACKS = [('maths-pure', 'packs-maths-pure.js', [t_alg, t_fn, t_seq, t_trig, t_expdiff, t_int, t_dec]),
         ('maths-stats', 'packs-maths-stats.js', [t_stats, t_dec_stats, t_twist_stats, t_p3s1, t_p3s2, t_p3s3, t_p3s4, t_p3s5, t_p3s6]),
         ('maths-mech', 'packs-maths-mech.js', [t_mech, t_twist_mech, t_p3m1, t_p3m2, t_p3m3, t_p3m4, t_p3m5]),
         # the Dec 2026 mock bank rebuild: real-question twins only (docs/pure-guide.md v2), one module per topic
         ('maths-mock', 'packs-maths-mock.js', [t_mock184, t_mock126, t_mock173, t_mock182, t_mock1210, t_mock172, t_mock174, t_mockspec, t_mock2026, t_mock156, t_mock125, t_mock131, t_mock144, t_mock150, t_mock127, t_mock161, t_mock146, t_mock158, t_mockB, t_mockspec2, t_mock1104, t_mock170, t_mock132, t_mock155, t_mock151, t_mock128, t_mock191, t_mock129, t_mock1103, t_mock163, t_mock165, t_mock141, t_mock166, t_mock192, t_mock181, t_mock122, t_mock185, t_mock193, t_mock143, t_mock164, t_mock190, t_mock157, t_mock145, t_mock183, t_mock142, t_mock124, t_mock171, t_mock133, t_mock123, t_mock1101, t_mock152, t_mock160, t_mock130, t_mock154, t_mock120, t_mock121, t_mock162, t_mock153, t_mock140, t_mock1100, t_mock1102, t_mock194, t_mock110, t_mock175, t_mock186, t_mock180, t_twist, t_fill1, t_fill2, t_fill3, t_fill4, t_fill5, t_fill6, t_fill7, t_fill8, t_fill9, t_top1, t_top2,
             t_sl2, t_real1]),
         # easy skill drills: one method each, 1 to 3 marks, always under B (docs/mock-bank/drills.md)
         ('maths-drills', 'packs-maths-drills.js', [t_drill1, t_drill2, t_drill3, t_drill4, t_drill5])]
# topics rebuilt in the mock pack: their old questions in the other packs are retired (Leith's go, 17 Dec 2026).
# The app shelves old connector questions on these topics too (store.js retireMockTopics, keep both lists in step).
# '1.8.4 Substitution and parts' is the name the old packs (t_int, t_dec) still use; it became 1.8.4 and 1.8.7 on 22 Dec 2026.
# parametric area questions stay until 1.3.2's area shapes join the mock bank (tools/checks/lessons.cjs needs them)
MOCK_KEEP_SUBS = {'Area under parametric curves'}
MOCK_TOPICS = {'1.8.4 Substitution and parts', '1.8.4 Integration by substitution', '1.8.7 Integration by parts', '1.2.6 Graphs of functions', '1.7.3 Chain, product, quotient', '1.8.2 Definite integrals and areas', '1.2.10 Functions in modelling', '1.7.2 Applications', '1.7.4 Implicit and parametric', '1.5.6 Solving trig equations', '1.2.5 Polynomials', '1.3.1 Circles', '1.4.4 Geometric series', '1.5.0 Sine and cosine rules, radians', '1.2.7 Composite and inverse functions', '1.6.1 Exponential model', '1.4.6 Binomial expansion, rational n', '1.5.8 Trig in context', '1.10.4 Vector problem solving', '1.7.0 First principles, second derivative', '1.3.2 Parametric equations', '1.5.5 Addition, double angle, harmonic form', '1.5.1 Small-angle approximations', '1.2.8 Transformations', '1.9.1 Iteration', '1.2.9 Partial fractions', '1.10.3 Position vectors', '1.6.3 Laws of logs', '1.6.5 Log graphs', '1.4.1 Sequences', '1.6.6 Growth and decay', '1.9.2 Newton-Raphson', '1.8.1 Standard integrals', '1.2.2 Quadratics', '1.8.5 Partial fractions in integration', '1.9.3 Trapezium rule', '1.4.3 Arithmetic series', '1.6.4 Exponential equations', '1.9.0 Locating roots', '1.5.7 Trig proofs', '1.4.5 Sequences in modelling', '1.8.3 Limit of a sum', '1.4.2 Sigma notation', '1.2.4 Inequalities', '1.7.1 Standard functions', '1.3.3 Parametric modelling', '1.2.3 Simultaneous equations', '1.10.1 Magnitude and direction', '1.5.2 Trig graphs and exact values', '1.6.0 Exponential functions', '1.3.0 Straight lines', '1.5.4 Identities', '1.2.0 Indices', '1.2.1 Surds', '1.6.2 Logarithms', '1.5.3 Reciprocal and inverse trig', '1.4.0 Binomial expansion', '1.10.0 Vectors in 2D and 3D', '1.10.2 Vector operations', '1.9.4 Numerical methods in context', '1.1.0 Methods of proof', '1.7.5 Constructing differential equations', '1.8.6 Differential equations', '1.8.0 Fundamental theorem'}
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def old_ids(path):
    """text -> id from the pack as it is now. Ids used to hash the mark scheme of questions with parts too, so
    rewriting a scheme would have orphaned the progress saved against them (packState, packDel, paperAt)."""
    if not os.path.exists(path): return {}
    s = open(path).read()
    return {text_key(it): it['id'] for it in json.loads(s[s.index('= [') + 2:s.rindex(']') + 1])}

def build(job):
    name, i, modname = job
    m = __import__(modname)
    B = Bank(seed=1000 + getattr(m, 'SEED_AT', i))  # SEED_AT: the place a module was written at, when another one took it
    m.register(B)
    return job, B.items

def main():
    from multiprocessing import Pool
    total = collections.Counter()
    jobs = [(name, i, m.__name__) for name, fname, mods in PACKS for i, m in enumerate(mods)]
    with Pool(min(len(jobs), os.cpu_count() or 2)) as pool: res = dict(pool.map(build, jobs))
    for name, fname, mods in PACKS:
        items, ids = [], set()
        old = old_ids(os.path.join(ROOT, fname))
        for i, m in enumerate(mods):
            for it in res[(name, i, m.__name__)]:
                tidy_item(it)
                it['id'] = old.get(text_key(it), it['id'])  # keep the id saved progress points at
                if it['id'] in ids: continue
                if name not in ('maths-mock', 'maths-drills') and it['topic'] in MOCK_TOPICS and it.get('subtopic') not in MOCK_KEEP_SUBS: continue
                ids.add(it['id']); total[it['topic']] += 1
                # a numeric starting rating per template (tools/bankgen/ratings.py), so papers at each grade get different questions
                it['band'] = it['difficulty']; it['difficulty'] = rating(it); items.append(it)
        if name == 'maths-mock': items = fixes.fix(items)
        body = json.dumps(items, separators=(',', ':'), ensure_ascii=False)
        with open(os.path.join(ROOT, fname), 'w') as f:
            f.write('/* Built-in Maths question pack "%s": %d questions made by tools/bankgen/gen.py. Do not edit by hand. */\n' % (name, len(items)))
            f.write('(function () { const A = window.A; A.SEEDS = A.SEEDS || {}; A.SEEDS.packs = A.SEEDS.packs || {}; A.SEEDS.packs[%s] = %s; })();\n' % (json.dumps(name), body))
        print(name, len(items))
    for k_ in sorted(total): print('%4d  %s' % (total[k_], k_))
    print('total', sum(total.values()))

if __name__ == '__main__': main()
