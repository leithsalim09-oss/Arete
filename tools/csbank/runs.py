"""Small helpers shared by the modules added on 26 December 2026: run board pseudocode, print it, and draw a table."""
import pseudo
from core import svg_tables

def out(lines, env=None, inputs=None, call=None):
    """the outputs of an algorithm: a list of values, or of tuples where one line outputs several"""
    return [t[0] if len(t) == 1 else t for t in pseudo.run(lines, env, inputs, call)['OUT']]
def model(lines, more=''): return 'Model answer (run on test data):\n' + '\n'.join(lines) + '\nAlternative solutions are acceptable if correct.' + more
def number(lines): return list(lines)  # the app prints its own line numbers beside code
def table(head, rows, cap=''): return svg_tables([(cap, head, [[str(c) for c in r] for r in rows])])
def sp(n): return format(n, ',').replace(',', ' ')
