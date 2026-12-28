"""Takes a real paper's name off a question that does not follow it (28 Dec 2026, docs/mock-bank/real-layouts.md).

A label is kept only when the question it names exists, is in a paper that may be named, and is about the same topic. The topics
of each real question are read from the headings in docs/papers/cs/. Every other label becomes "Eduqas style". Papers kept
unseen are never opened here."""
import glob, os, re

PLAIN = 'Eduqas style'
UNSEEN = {'2017 C2', '2018 C2', '2022 C2', '2024 C2', '2025 C2', '2025 C1'}
DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'papers', 'cs')
# words in a real question's heading that mean each of the app's topics
WORDS = {
    'Data representation': 'data representation|number representation|floating point|shift|data compression',
    'Computer architecture': 'architecture|parallel|assembly|input/output|speed-up|automated plant|robotics',
    'Operating systems': 'operating system|real time|scheduling|interrupt|file organisation|transaction',
    'Networks': 'network|routing|internet applications|transfer time|email',
    'Databases and SQL': 'database|sql|big data|data mining|predictive analytics|expert system|fixed vs variable|file organisation',
    'Hash tables': 'hash|file organisation',
    'Cyber security': 'security|encryption|cyber|cryptography|backup',
    'Legal and ethical issues': 'legal|ethic|legislation|applications|robotics|employment',
    'Boolean logic': 'boolean|masking|truth table',
    'Complexity and Big O': 'complexity|big o',
    'Programming fundamentals': 'programming fundamentals|formal syntax|procedural programming|algorithms|variables|validation|errors',
    'Procedural programming': 'procedural programming|programming fundamentals|parameters|modules',
    'Object-oriented programming': 'object-oriented|oop|paradigm',
    'Software development': 'software|modules|compil|documentation|maintenance|tools|waterfall|testing',
    'Testing and debugging': 'testing|validation|errors|debugging|dry run|trace',
    'Algorithms': 'algorithm',
    'Sorting algorithms': 'sort', 'Searching algorithms': 'search',
    'Recursion': 'recursi|quicksort|traversal',
    'Stacks and queues': 'stack|queue', 'Linked lists': 'linked list', 'Trees': 'tree',
    'Graph and path algorithms': 'graph and path|shortest path|routing|lowest cost',
    'Data structures': 'data structure|array|linked list|stack|queue|tree|structure for',
}

def headings():
    out = {}
    for path in glob.glob(os.path.join(DOCS, '*.md')):
        name = os.path.basename(path)[:-3]
        m = re.match(r'(c2-)?(20\d\d)$|sam-(c[12])$', name)
        if not m: continue
        paper = 'SAM ' + m.group(3).upper() if m.group(3) else '%s C%d' % (m.group(2), 2 if m.group(1) else 1)
        if paper in UNSEEN: continue
        with open(path) as f:
            for n, text in re.findall(r'(?m)^## Q(\d+)\. (.*)$', f.read()): out['%s Q%s' % (paper, n)] = text.lower()
    return out

# puzzles: no real paper sets anything like them
PUZZLES = {
    'cxtop_11': 'storing the distances between 5000 towns',
    'rs_list_4': 'adding numbers held one digit to an item',
    'rs_stack_2': 'reordering railway wagons',
    'rs_graph_2': 'ordering the jobs in building a house',
    'rs_sort_3': 'sorting a file larger than the memory',
    'rs_rec_1': 'folder sizes from three arrays',
    'cn2_4': 'timing 400 lines before optimising',
}

def fix(items):
    """Corrects items in place and gives back how many labels changed. Unknown topics stop the build."""
    real, changed = headings(), 0
    for it in items:
        src = it.get('source')
        if not src: continue
        named = re.match(r'((?:20\d\d|SAM) C[12] Q\d+)', src).group(1)
        if named.startswith('2026'): continue   # taken from the June 2026 examiner report, so there is no paper to compare
        if named not in real or not re.search(WORDS[it['topic']], real[named]): it['source'] = PLAIN; changed += 1
    return changed
