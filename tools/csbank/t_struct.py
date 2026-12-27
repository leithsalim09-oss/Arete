"""Component 1 data structures and graphs: binary trees (2017 Q11, 2018 Q11, 2019 Q13, Oct 2020 Q7), stacks and
queues (2018 Q7, 2019 Q12, 2023 Q7(c)), linked lists (Oct 2021 Q1, 2023 Q7), a C1 hash table, and shortest path
from an adjacency matrix (2018 Q6). Trees, traversals, deletions, stack and queue traces and shortest paths are all
computed here (Dijkstra, with a check that the cheapest route is unique). June 2025 C1 is kept unseen."""
import heapq, itertools, random
import pseudo
from core import svg_tables, svg_graph, pts

# ---------- binary search trees ----------
class Node:
    def __init__(self, k): self.k, self.l, self.r = k, None, None

def insert(root, k):
    if root is None: return Node(k)
    if k < root.k: root.l = insert(root.l, k)
    else: root.r = insert(root.r, k)
    return root

def build(keys):
    root = None
    for k in keys: root = insert(root, k)
    return root

def order(n, kind):
    if n is None: return []
    if kind == 'pre': return [n.k] + order(n.l, kind) + order(n.r, kind)
    if kind == 'in': return order(n.l, kind) + [n.k] + order(n.r, kind)
    return order(n.l, kind) + order(n.r, kind) + [n.k]

def describe(n):
    out = []
    def walk(x):
        if x is None: return
        kids = []
        if x.l: kids.append('left %s' % x.l.k)
        if x.r: kids.append('right %s' % x.r.k)
        if kids: out.append('%s: %s' % (x.k, ', '.join(kids)))
        walk(x.l); walk(x.r)
    walk(n)
    return 'root %s; ' % n.k + '; '.join(out)

def parent_of(root, k):
    p, x = None, root
    while x and x.k != k:
        p, x = x, (x.l if k < x.k else x.r)
    return p, x

def delete(root, k):
    if root is None: return None
    if k < root.k: root.l = delete(root.l, k)
    elif k > root.k: root.r = delete(root.r, k)
    else:
        if root.l is None: return root.r
        if root.r is None: return root.l
        s = root.r
        while s.l: s = s.l
        root.k = s.k
        root.r = delete(root.r, s.k)
    return root

def copy(n):
    if n is None: return None
    c = Node(n.k); c.l, c.r = copy(n.l), copy(n.r); return c

def depth(n): return 0 if n is None else 1 + max(depth(n.l), depth(n.r))

def tree_svg(root):
    ks = order(root, 'in')
    d = depth(root)
    cw = max(len(str(k)) for k in ks) * 8 + 16
    W = max(360, (cw + 14) * len(ks) + 20)
    H = 40 + 70 * (d - 1) + 30
    pos = {}
    def walk(x, lvl):
        if x is None: return
        pos[x.k] = (10 + (cw + 14) * ks.index(x.k) + cw / 2, 25 + 70 * lvl)
        walk(x.l, lvl + 1); walk(x.r, lvl + 1)
    walk(root, 0)
    o = []
    def edges(x):
        if x is None: return
        for c in (x.l, x.r):
            if c:
                (x1, y1), (x2, y2) = pos[x.k], pos[c.k]
                o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.2"/>' % (x1, y1, x2, y2))
        edges(x.l); edges(x.r)
    edges(root)
    for k, (x, y) in pos.items():
        o.append('<rect x="%.1f" y="%.1f" width="%d" height="24" rx="11" fill="#fff" stroke="#000" stroke-width="1.2"/>' % (x - cw / 2, y - 12, cw))
        o.append('<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (x, y + 5, k))
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="14"><rect width="100%%" height="100%%" fill="#fff"/>%s</svg>' % (W, H, W, ''.join(o))
    return {'type': 'svg', 'alt': 'A binary tree', 'svg': svg}

def array_rows(root):
    rows, idx = [], {}
    def walk(x):
        if x is None: return
        idx[x.k] = len(idx); walk(x.l); walk(x.r)
    # breadth-first numbering, the way the specimen answers number nodes
    q, nodes = [root], []
    while q:
        x = q.pop(0)
        if x: nodes.append(x); q += [x.l, x.r]
    for i, x in enumerate(nodes): idx[x.k] = i
    for i, x in enumerate(nodes):
        rows.append([str(i), str(idx[x.l.k]) if x.l else 'null', str(x.k), str(idx[x.r.k]) if x.r else 'null'])
    return rows

TREE_CTX = [
    ('An electrical retailer\'s stock control system stores details of its products in a binary tree structure. The tree structure uses product names as key values.', ['Kettle', 'Fridge', 'Toaster', 'Blender', 'Iron', 'Microwave', 'Washer', 'Cooker'], 'Heater'),
    ('A garden centre stores details of its plants in a binary tree structure. The tree structure uses plant names as key values.', ['Lavender', 'Fern', 'Rose', 'Aster', 'Hosta', 'Peony', 'Tulip', 'Dahlia'], 'Mint'),
    ('A football club stores details of its players in a binary tree structure. The tree structure uses surnames as key values.', ['Morgan', 'Davies', 'Thomas', 'Bowen', 'Jones', 'Price', 'Williams', 'Evans'], 'Lewis'),
    ('A parcel company stores tracking details in a binary tree structure. The tree structure uses 5-digit parcel IDs as key values.', [40526, 40511, 40548, 40503, 40519, 40537, 40552, 40514], 40541),
    ('A dentist stores patient records in a binary tree structure. The tree structure uses 5-digit patient numbers as key values.', [27183, 27160, 27199, 27171, 27152, 27190, 27165, 27174], 27195),
    ('A bookshop stores details of its authors in a binary tree structure. The tree structure uses surnames as key values.', ['Orwell', 'Austen', 'Tolkien', 'Dahl', 'Brontë', 'Pratchett', 'Woolf', 'Hardy'], 'King'),
    ('A cinema stores details of films in a binary tree structure. The tree structure uses film codes as key values.', ['MF31', 'CR07', 'TX55', 'AD12', 'HL40', 'PQ22', 'ZE90'], 'BK18'),
    ('A school stores details of its clubs in a binary tree structure. The tree structure uses club names as key values.', ['Drama', 'Chess', 'Robotics', 'Art', 'Debating', 'Netball', 'Swimming', 'Coding'], 'Music'),
    ('An airport stores details of its gates in a binary tree structure. The tree structure uses 4-digit gate codes as key values.', [3310, 3304, 3325, 3301, 3308, 3317, 3330, 3306], 3321),
    ('A vet stores details of its animals in a binary tree structure. The tree structure uses pet names as key values.', ['Milo', 'Bella', 'Rocky', 'Alfie', 'Daisy', 'Nala', 'Tilly', 'Coco'], 'Luna'),
]

def tree_items(B):
    T = 'Trees'
    for i, (ctx, keys, new) in enumerate(TREE_CTX):
        root = build(keys)
        kind = ['pre', 'post', 'in'][i % 3]
        word = {'pre': 'a pre-order', 'post': 'a post-order', 'in': 'an in-order'}[kind]
        r2 = insert(copy(root), new)
        p, _ = parent_of(r2, new)
        side = 'left' if new < p.k else 'right'
        trav = order(r2, kind)
        fmt = lambda xs: ', '.join(map(str, xs))
        parts = [('a', 'Draw a representation of the binary tree using the following key values in this order:\n' + fmt(keys),
                  [['1', 'root %s with the correct children' % root.k], ['1', 'left sub-tree correct: ' + (describe(root.l) if root.l else 'empty')], ['1', 'right sub-tree correct: ' + (describe(root.r) if root.r else 'empty')]]),
                 ('b', 'Add %s to the binary tree.' % new, [['1', '%s added as the %s child of %s' % (new, side, p.k)]]),
                 ('c', 'List the key values sorted in the order that %s traversal of the tree would produce.' % word, [['1', 'first half in the correct order: %s' % fmt(trav[:len(trav) // 2])], ['1', 'whole list correct: %s' % fmt(trav)]])]
        src = {'pre': '2017 C1 Q11', 'post': '2018 C1 Q11', 'in': '2018 C1 Q11'}[kind]
        B.add(T, 'Binary trees', ctx, parts=parts, source=src, rating=1640, tpl='tree_build',
              explanation='Each key goes left if it comes before the node (alphabetical or numerical order) and right if after, starting at the root every time. Tree after (b): ' + describe(r2) + '.')
        # 2019 Q13: 2D array and delete
        rows = array_rows(root)
        def nodes_of(x): return [] if x is None else [x] + nodes_of(x.l) + nodes_of(x.r)
        one = [x.k for x in nodes_of(root)[1:] if (x.l is None) != (x.r is None)]
        two = [x.k for x in nodes_of(root)[1:] if x.l and x.r]
        tgt = (one or two)[i % len(one or two)]
        rd = delete(copy(root), tgt)
        B.add(T, 'Binary trees', ctx + '\nThe key values are added in this order: ' + fmt(keys), parts=[
            ('a', 'Draw the binary tree.', [['1', 'root %s with the correct children' % root.k], ['1', 'left sub-tree correct'], ['1', 'right sub-tree correct']]),
            ('b', 'Show how the above binary tree can be represented using a two-dimensional array.', [['1', 'columns for left pointer, data and right pointer, one row per node'], ['1', 'every data item in the array'], ['1', 'pointers correct, with null where there is no child']]),
            ('c', 'Redraw the tree with %s deleted.' % tgt, [['1', describe(rd)]] + ([['', 'Also accept the tree with the largest key of the left sub-tree, %s, moved up to replace %s.' % (order(parent_of(root, tgt)[1].l, 'in')[-1], tgt)]] if tgt in two else []))], source='2019 C1 Q13', rating=1700, tpl='tree_array',
            explanation='Array (index, left, data, right):\n' + '\n'.join(' '.join(r) for r in rows) + '\nTree: ' + describe(root) + '.')
        # skill: traversals of a drawn tree
        for kind2 in ('pre', 'in', 'post'):
            w2 = {'pre': 'a pre-order', 'post': 'a post-order', 'in': 'an in-order'}[kind2]
            t2 = order(root, kind2)
            B.add(T, 'Tree traversals', 'The binary tree in Figure 1 stores key values for the %s.\nList the key values in the order that %s traversal of the tree would produce.' % (ctx.split(' stores')[0].replace('A ', '').replace('An ', ''), w2),
                  scheme=[['1', 'first half correct: %s' % fmt(t2[:len(t2) // 2])], ['1', 'whole list correct: %s' % fmt(t2)]], diagram=tree_svg(root), source='2018 C1 Q11', style='skill', rating=1600, tpl='tree_trav_' + kind2,
                  explanation={'pre': 'Pre-order: node, then left sub-tree, then right sub-tree.', 'in': 'In-order: left, node, right. On a binary search tree this gives the keys in sorted order.', 'post': 'Post-order: left, right, then node. The root is always last.'}[kind2])
    TH = [
        ('Describe the most efficient way to traverse a binary tree of song titles, stored in alphabetical order, when searching for one song.', pts(['compare the title with the root', 'if it comes before, follow the left pointer; if after, the right pointer', 'repeat at each node until the title is found', 'or a null pointer is reached, so the song is not in the tree', 'only one branch is followed at each level, so this is much faster than visiting every node'], 3), '2020 C1 Q7', 1660),
        ('Describe pre-order, in-order and post-order traversal of a binary tree, giving a use for each.', pts(['pre-order: visit the node, then the left sub-tree, then the right; used to copy a tree', 'in-order: left, node, right; outputs a binary search tree in sorted order', 'post-order: left, right, node; used to delete a tree or evaluate an expression tree (Reverse Polish)'], 3), '2017 C1 Q11', 1640),
        ('Draw a representation of an unbalanced binary tree using suitable example key values, and explain why it is unbalanced.', [['1', 'a tree of at least five keys in which one sub-tree is much deeper than the other, for example keys added in sorted order'], ['1', 'correct left/right placement for the keys chosen'], ['1', 'unbalanced: the depths of the left and right sub-trees differ by more than one, so searches are slower']], '2020 C1 Q7', 1660),
    ]
    for q, sch, src, r in TH:
        B.add(T, 'Binary trees', q, scheme=sch, source=src, style='skill', rating=r, tpl='tree_theory')

# ---------- stacks and queues ----------
PUSH = ['declare procedure push(item)', 'startproc', 'if (top = maxSize - 1) then', '    output "Stack full"', 'else', '    set top = top + 1', '    set stack[top] = item', 'end if', 'endproc']
POP = ['declare function pop()', 'declare item as string', 'startfunction', 'if (top = -1) then', '    output "Stack empty"', '    return ""', 'else', '    set item = stack[top]', '    set top = top - 1', '    return item', 'end if', 'endfunction']
ENQ = ['declare procedure enqueue(item)', 'startproc', 'if (rear = maxSize - 1) then', '    output "Queue full"', 'else', '    set rear = rear + 1', '    set queue[rear] = item', 'end if', 'endproc']
DEQ = ['declare function dequeue()', 'declare item as string', 'startfunction', 'if (front > rear) then', '    output "Queue empty"', '    return ""', 'else', '    set item = queue[front]', '    set front = front + 1', '    return item', 'end if', 'endfunction']

def check_sq():
    g = pseudo.run(PUSH + POP, {'stack': [None] * 3, 'top': -1, 'maxSize': 3}, call='push("a"); push("b"); push("c"); push("d"); R = [pop(), pop(), pop(), pop()]', shared=('top',))
    assert g['R'] == ['c', 'b', 'a', ''] and g['OUT'] == [('Stack full',), ('Stack empty',)], g['OUT']
    g = pseudo.run(ENQ + DEQ, {'queue': [None] * 3, 'front': 0, 'rear': -1, 'maxSize': 3}, call='enqueue("a"); enqueue("b"); R = [dequeue(), dequeue(), dequeue()]', shared=('front', 'rear'))
    assert g['R'] == ['a', 'b', ''] and g['OUT'] == [('Queue empty',)]

NAMES = [['Asha', 'Ben', 'Cerys', 'Dev', 'Eli', 'Fran', 'Gwen', 'Huw'], ['Iris', 'Jac', 'Kian', 'Lowri', 'Mo', 'Nia'], ['Owen', 'Pia', 'Quinn', 'Rhys', 'Sami', 'Tegan', 'Uma']]

def sq_items(B):
    T = 'Stacks and queues'
    check_sq()
    B.add(T, 'Stacks', 'A stack is used to hold data in a program.', parts=[
        ('a', 'Describe a stack data structure.', pts(['last in, first out (LIFO)', 'one pointer, top, points to the item most recently added', 'items are added (pushed) and removed (popped) at the top only', 'can be static (an array of fixed size) or dynamic', 'overflow when pushing onto a full stack; underflow when popping an empty one', 'used for undo, the call stack for subroutines and recursion, and evaluating Reverse Polish'], 5)),
        ('b', 'Write an algorithm to add an item to a stack.', [['1', 'check whether the stack is full (top = maxSize - 1) and report it'], ['1', 'otherwise increment top and store the item at stack[top]']]),
        ('c', 'Write an algorithm to remove an item from a stack.', [['1', 'check whether the stack is empty (top = -1) and report it'], ['1', 'otherwise copy stack[top] and decrement top']])],
        source='2018 C1 Q7', rating=1680, tpl='sq_stack', explanation='Model push:\n' + '\n'.join(PUSH) + '\nModel pop:\n' + '\n'.join(POP))
    for i, names in enumerate(NAMES):
        k = len(names)
        B.add(T, 'Queues', 'An online ticket system holds customers in a queue. The customers joined in this order:\n' + ', '.join(names), parts=[
            ('a', 'Describe a queue data structure.', [['1', 'first in, first out (FIFO)'], ['1', 'items are added at the rear and removed from the front']]),
            ('b(i)', 'Draw a clearly labelled diagram to show how the above queue can be represented using a one-dimensional array.', [['1', 'an array with the names in positions 0 to %d in the order they joined' % (k - 1)], ['1', 'front pointer at position 0 (%s)' % names[0]], ['1', 'rear pointer at position %d (%s)' % (k - 1, names[-1])]]),
            ('b(ii)', 'Write an algorithm to remove a person from the queue or identify if the queue is empty.', [['1', 'if front > rear (or the queue is empty) output a message'], ['1', 'otherwise copy queue[front] and increment front']])],
            source='2019 C1 Q12', rating=1660, tpl='sq_queue', explanation='Model dequeue:\n' + '\n'.join(DEQ))
    # traces, computed
    rng = random.Random(9)
    for i in range(14):
        is_stack = i % 2 == 0
        items = rng.sample(['17', '42', '8', '33', '91', '25', '60', '4', '76'], 6)
        ops, state, outs, it = [], [], [], iter(items)
        for step in range(8):
            if state and rng.random() < 0.4:
                ops.append('Pop()' if is_stack else 'Dequeue()')
                outs.append(state.pop() if is_stack else state.pop(0))
            else:
                v = next(it, None)
                if v is None: break
                ops.append(('Push(%s)' if is_stack else 'Enqueue(%s)') % v); state.append(v)
        what = 'stack' if is_stack else 'queue'
        B.add(T, 'Stacks' if is_stack else 'Queues', 'An empty %s is used to hold integers. The following operations are carried out in order:\n%s\nState the values output by the %s operations, and show the contents of the %s at the end, labelling the %s.' % (what, '\n'.join(ops), 'Pop' if is_stack else 'Dequeue', what, 'top' if is_stack else 'front and rear'),
              scheme=[['1', 'values output, in order: %s' % (', '.join(outs) or 'none')], ['1', 'final contents %s: %s' % ('bottom to top' if is_stack else 'front to rear', ', '.join(state) or 'empty')], ['1', ('top pointer at %s' % state[-1]) if is_stack and state else ('front at %s and rear at %s' % (state[0], state[-1]) if state else 'pointers show the structure is empty')]],
              source='2018 C1 Q7' if is_stack else '2019 C1 Q12', style='skill', rating=1600, tpl='sq_trace', explanation='A stack is last in, first out; a queue is first in, first out.')
    TH = [
        ('Queues', 'Describe how a circular queue differs from a linear queue, and why it is used.', pts(['in a linear queue the front moves along as items are removed, so space at the start of the array is wasted', 'in a circular queue the rear wraps round to position 0 when it reaches the end of the array', 'using (rear + 1) MOD maxSize', 'so the freed space is reused and the queue only fills when every position is in use'], 3), '2019 C1 Q12', 1700),
        ('Stacks', 'Other than an array or linked list, select an appropriate data structure to store the edits made in a drawing program so that they can be undone, and explain how this data structure operates.', pts(['a stack', 'last in, first out, so the most recent edit is undone first', 'each edit is pushed onto the top of the stack', 'undo pops the edit from the top and reverses it', 'a top pointer is moved up on each push and down on each pop'], 4), '2023 C1 Q7', 1660),
        ('Queues', 'Explain why a queue is an appropriate data structure for jobs sent to a shared printer.', pts(['jobs must be printed in the order they arrive: first in, first out', 'new jobs are added at the rear', 'the printer takes the next job from the front', 'it lets the computers carry on while the slower printer works through the queue'], 3), '2019 C1 Q12', 1600),
        ('Stacks', 'Explain how a stack is used when a subroutine is called and when it returns.', pts(['when a subroutine is called, the return address and local variables are pushed onto the call stack', 'parameters may be pushed too', 'when it ends, the frame is popped and the program continues from the return address', 'nested and recursive calls stack up, and too many cause a stack overflow'], 4), '2018 C1 Q7', 1680),
    ]
    for sub, q, sch, src, r in TH:
        B.add(T, sub, q, scheme=sch, source=src, style='skill', rating=r, tpl='sq_theory')

# ---------- linked lists ----------
def ll_text(xs): return 'start → ' + ' → '.join(map(str, xs)) + ' → null'

def ll_svg(xs):
    w = 30 + 90 * len(xs) + 50
    o = ['<text x="6" y="38" font-size="12">start</text>', '<line x1="40" y1="34" x2="58" y2="34" stroke="#000" marker-end="url(#a)"/>']
    for i, x in enumerate(xs):
        X = 60 + 90 * i
        o.append('<rect x="%d" y="20" width="44" height="28" fill="#fff" stroke="#000"/><rect x="%d" y="20" width="20" height="28" fill="#fff" stroke="#000"/>' % (X, X + 44))
        o.append('<text x="%d" y="39" text-anchor="middle" font-weight="bold">%s</text>' % (X + 22, x))
        if i < len(xs) - 1:
            o.append('<line x1="%d" y1="34" x2="%d" y2="34" stroke="#000" marker-end="url(#a)"/>' % (X + 54, X + 88))
        else:
            o.append('<text x="%d" y="39" text-anchor="middle" font-size="12">Ø</text>' % (X + 54))
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d 64" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="14"><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z"/></marker></defs><rect width="100%%" height="100%%" fill="#fff"/>%s</svg>' % (w, w, ''.join(o))
    return {'type': 'svg', 'alt': 'A linked list: ' + ll_text(xs), 'svg': svg}

def ll_items(B):
    T = 'Linked lists'
    rng = random.Random(21)
    for i in range(12):
        sorted_list = i % 2 == 1
        xs = rng.sample(range(10, 99), 5)
        if sorted_list: xs.sort()
        new = rng.choice([v for v in range(10, 99) if v not in xs])
        dele = xs[rng.randint(1, 3)]
        if sorted_list:
            after = sorted(xs + [new])
            add_txt = '%s is inserted in order: %s' % (new, ll_text(after))
            idx = after.index(new)
            add_rows = [['1', ('%s placed between %s and %s' % (new, after[idx - 1], after[idx + 1]) if 0 < idx < len(after) - 1 else '%s placed at the %s of the list, where it belongs in order' % (new, 'end' if idx else 'start'))], ['1', 'pointers correct: the node before now points to %s and %s points to %s' % (new, new, 'the next node' if idx < len(after) - 1 else 'null')]]
        else:
            after = xs + [new]
            add_txt = ll_text(after) + ' (or added at the start, with the start pointer moved to it)'
            add_rows = [['1', '%s added at the end (or the start)' % new], ['1', '%s now points to %s, and %s points to null' % (xs[-1], new, new)]]
        prev = after[after.index(dele) - 1]
        nxt = after[after.index(dele) + 1] if after.index(dele) + 1 < len(after) else 'null'
        final = [v for v in after if v != dele]
        B.add(T, 'Linked lists', 'Figure 1 shows %s linked list.' % ('a sorted' if sorted_list else 'an unsorted'), parts=[
            ('a', 'Describe the characteristics of the linked list.', pts(['a dynamic data structure: it can grow and shrink while the program runs', 'each node holds a data item and a pointer to the next node', 'a start pointer holds the address of the first node', 'the last node points to null', 'the order is set by the pointers, not by where the nodes are in memory', 'this list is %s' % ('sorted into ascending order' if sorted_list else 'not sorted')], 4)),
            ('b', 'Redraw the linked list with the data item %s added.' % new, add_rows),
            ('c', 'Redraw the amended linked list with the data item %s deleted.' % dele, [['1', '%s removed' % dele], ['1', '%s now points to %s' % (prev, nxt)]])],
            diagram=ll_svg(xs), source='2021 C1 Q1', rating=1640, tpl='ll_block', explanation='After (b): %s\nAfter (c): %s' % (add_txt, ll_text(final)))
    TH = [
        ('Explain why inserting an item into a sorted linked list is more effective than inserting it into a sorted array.', pts(['in a linked list only two pointers change: the previous node points to the new node, and it points to the next', 'no items need to be moved', 'in an array every item after the insertion point must be shifted along one place', 'a linked list is dynamic, so it does not run out of space the way a fixed size array does'], 3), '2023 C1 Q7', 1640),
        ('Describe one disadvantage of a linked list compared with an array.', pts(['items can only be reached by following the pointers from the start', 'so there is no direct access by index, and finding an item is slower'], 2, note='Also accept: each node needs extra memory, because a pointer is stored with every item.'), '2021 C1 Q1', 1580),
        ('Draw a representation of a linked list using suitable example values, and describe how an item is deleted from it.', [['1', 'nodes drawn with a data item and a pointer, a start pointer and null at the end'], ['1', 'find the node to delete, keeping track of the node before it'], ['1', 'change the previous node\'s pointer to the node after the deleted one'], ['1', 'the deleted node\'s memory is returned to the free list (heap)']], '2023 C1 Q7', 1660),
        ('Other than an array, select and justify an appropriate data structure to store each playlist in a music app, where songs are played in order and often added or removed.', pts(['a linked list', 'songs are played in sequence by following the pointers', 'songs can be inserted or removed anywhere by changing pointers, with nothing moved', 'it is dynamic, so playlists can be any length'], 4), '2020 C1 Q7', 1660),
    ]
    for q, sch, src, r in TH:
        B.add(T, 'Linked lists', q, scheme=sch, source=src, style='skill', rating=r, tpl='ll_theory')

# ---------- shortest path (2018 Q6) ----------
def dijkstra(n, W, s):
    dist = [float('inf')] * n; dist[s] = 0; prev = [None] * n
    pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]: continue
        for v in range(n):
            if W[u][v] and d + W[u][v] < dist[v]:
                dist[v] = d + W[u][v]; prev[v] = u; heapq.heappush(pq, (dist[v], v))
    return dist, prev

def all_paths(n, W, s, t):
    out = []
    def go(u, path, cost):
        if u == t: out.append((cost, path[:])); return
        for v in range(n):
            if W[u][v] and v not in path:
                path.append(v); go(v, path, cost + W[u][v]); path.pop()
    go(s, [s], 0)
    return sorted(out)

def path_items(B):
    T = 'Graph and path algorithms'
    rng = random.Random(64)
    made = 0
    while made < 12:
        n = rng.choice([6, 7])
        W = [[0] * n for _ in range(n)]
        for a, b in itertools.combinations(range(n), 2):
            if rng.random() < 0.45: W[a][b] = W[b][a] = rng.randint(1, 9)
        paths = all_paths(n, W, 0, n - 1)
        if len(paths) < 3 or paths[0][0] == paths[1][0] or paths[1][0] - paths[0][0] > 2 or len(paths[0][1]) < 4: continue
        L = 'ABCDEFG'[:n]
        rows = [[L[i]] + [str(W[i][j]) for j in range(n)] for i in range(n)]
        cost, best = paths[0]
        dist, _ = dijkstra(n, W, 0)
        assert dist[n - 1] == cost
        route = ' → '.join(L[i] for i in best)
        miss = '; '.join('%s costs %d' % ('-'.join(L[i] for i in p), c) for c, p in paths[1:3])
        edges = sum(1 for a, b in itertools.combinations(range(n), 2) if W[a][b])
        ctx = ['A delivery company stores the cost of travelling between its depots', 'A cycle courier stores the time, in minutes, to ride between its drop-off points', 'A railway stores the fare, in pounds, between its stations', 'A games designer stores the cost of moving between the rooms of a level',
               'A council stores the cost of laying cable between its offices', 'A theme park stores the walking time, in minutes, between its rides', 'A taxi firm stores the cost of driving between its pick-up points', 'A university stores the walking time between its buildings',
               'A ferry company stores the fuel cost of sailing between its ports', 'A network engineer stores the cost of sending data between routers', 'A hospital stores the time to move between its wards', 'A drone service stores the flight time between its charging stations'][made]
        B.add(T, 'Shortest path', ctx + ' in a two-dimensional array, shown in Figure 1. The nodes are labelled %s to %s, and a value of 0 means there is no direct route.' % (L[0], L[-1]), parts=[
            ('a', 'Explain what is meant by a shortest path algorithm.', [['1', 'finds the route between two nodes in a weighted graph'], ['1', 'with the lowest total cost (weight), for example Dijkstra\'s algorithm']]),
            ('b(i)', 'Draw a labelled diagram of the network.', [['1', 'all %d nodes, labelled %s to %s' % (n, L[0], L[-1])], ['1', 'all %d edges, with no extra edges' % edges], ['1', 'every edge labelled with its cost']]),
            ('b(ii)', 'State the shortest path from node A to node %s and calculate its cost.' % L[-1], [['1', 'path %s' % route], ['1', 'cost %d' % cost]])],
            diagram=svg_tables([('', [''] + list(L), rows)]), source='2018 C1 Q6', rating=1720, tpl='path_matrix',
            explanation='Checked with Dijkstra\'s algorithm. The nearest alternatives: %s.' % miss)
        made += 1
    B.add(T, 'Shortest path', 'Describe how Dijkstra\'s algorithm finds the shortest path from a start node to every other node in a weighted graph.', scheme=pts(['set the distance to the start node as 0 and every other node as infinity', 'pick the unvisited node with the smallest distance', 'for each neighbour, calculate distance + edge weight and replace its distance if this is smaller, recording the previous node', 'mark the node as visited', 'repeat until every node is visited (or the target is reached)', 'follow the previous nodes back from the target to give the path'], 5), source='2018 C1 Q6', style='skill', rating=1720, tpl='path_theory')
    B.add(T, 'Graphs', 'Explain the difference between a graph and a tree, and describe one way of storing a graph in a computer.', scheme=pts(['a tree is a connected graph with no cycles and one route between any two nodes (often with a root)', 'a graph may contain cycles, and its edges may be weighted or directed', 'an adjacency matrix: a two-dimensional array where row i, column j holds the weight of the edge from i to j (0 if none)', 'or an adjacency list: each node holds a list of the nodes it is joined to'], 3), source='2018 C1 Q6', style='skill', rating=1640, tpl='graph_theory')

def register(B):
    tree_items(B)
    sq_items(B)
    ll_items(B)
    path_items(B)
