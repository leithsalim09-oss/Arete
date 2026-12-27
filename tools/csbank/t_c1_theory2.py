"""Component 1: trees, recursion, Big O and objects at every grade, added on 26 December 2026.
The bank already had many routine versions (draw the tree, state the value returned, define the class, evaluate the listing).
These are other kinds of question. Trees, recursive functions, counts and object listings are all worked out again here."""
import pseudo
from more import S, Set, essay, SYN
from runs import out, model, number, table, sp
from t_struct import Node, order, tree_svg, depth

def ins(root, k):
    if root is None: return Node(k)
    if k < root.k: root.l = ins(root.l, k)
    else: root.r = ins(root.r, k)
    return root
def build(ks):
    r = None
    for k in ks: r = ins(r, k)
    return r
def tree(k, l=None, r=None):
    n = Node(k); n.l, n.r = l, r; return n
def arrays(root):
    q, i = [root], 0; idx = {}
    while i < len(q):
        for c in (q[i].l, q[i].r):
            if c: q.append(c)
        i += 1
    for i, n in enumerate(q): idx[id(n)] = i
    g = lambda c: idx[id(c)] if c else -1
    return [n.k for n in q], [g(n.l) for n in q], [g(n.r) for n in q]
def fig(d, l, r, cap='Figure 1 (root = 0)'): return table(['Index', 'left', 'data', 'right'], [[i, l[i], d[i], r[i]] for i in range(len(d))], cap)
def fn(lines, call, env=None):
    return out(lines, env, None, 'OUT.append((%s,))' % call)

def register(B):
    trees(B); recursion(B); bigo(B); objects(B)

def trees(B):
    A = Set(B, 'Trees', 'trtop').add
    BT, TT = 'Binary trees', 'Tree traversals'
    ks = [40, 20, 60, 10, 30, 50, 70]
    assert depth(build(ks)) == 3 and depth(build(sorted(ks))) == 7
    A(BT, 1790, '2026 C1 Q9', 'the build is a banker (93% in 2026); what the order of adding does to the search is not',
      'The same seven numbers are added to two empty binary search trees. Smaller numbers go to the left.\nTree 1: 40, 20, 60, 10, 30, 50, 70\nTree 2: 10, 20, 30, 40, 50, 60, 70',
      ('a', 'State the number of levels in each tree.', S(2, 'tree 1: 3', 'tree 2: 7')),
      ('b', 'State the number of nodes that are examined to find 70 in each tree.', S(2, 'tree 1: 3', 'tree 2: 7')),
      ('c', 'Explain, using Big O notation, why the shape of tree 2 is a problem.', S(3, 'each node has only a right pointer, so the tree is really a linked list', 'each comparison removes only one node and not half of them', 'the search is O(n) and not O(log n)')),
      ('d', 'Suggest how a program could avoid this problem when the data that it reads is already in order.', S(1, 'add the items in a random order, or rebuild (balance) the tree')))
    e = tree('-', tree('*', tree('8'), tree('+', tree('2'), tree('3'))), tree('6'))
    assert order(e, 'post') == list('823+*6-') and order(e, 'pre') == list('-*8+236') and order(e, 'in') == list('8*2+3-6') and 8 * (2 + 3) - 6 == 34
    # tree_svg places by key order, so give every node of the figure its own key first
    lab = {'1': '8', '2': '*', '3': '2', '4': '+', '5': '3', '6': '-', '7': '6'}
    t = tree('6', tree('2', tree('1'), tree('4', tree('3'), tree('5'))), tree('7')); sv = tree_svg(t)
    import re
    sv = dict(sv, svg=re.sub(r'>(\d)</text>', lambda m: '>%s</text>' % lab[m[1]], sv['svg']))
    A(TT, 1760, '2021 C1 Q7', 'traversals used for a purpose: the three orders of an expression tree and what they mean',
      'A compiler stores a calculation as the binary tree in Figure 1.',
      ('a', 'Write the calculation in the usual way, with any brackets that are needed, and state its value.', S(2, '8 * (2 + 3) - 6', '34')),
      ('b', 'State the output of a post-order traversal and of a pre-order traversal.', S(2, 'post-order: 8 2 3 + * 6 -', 'pre-order: - * 8 + 2 3 6')),
      ('c', 'An in-order traversal gives 8 * 2 + 3 - 6. Explain why this is not enough to work out the correct answer.', S(1, 'the brackets have been lost, so 8 * 2 would be calculated first, giving 13')),
      ('d', 'Explain why a computer can use the post-order version without any brackets.', S(2, 'each operator comes straight after the two values that it uses', 'so the values can be held on a stack and the calculation is done from left to right')), diagram=dict(sv, alt='Figure 1'))
    assert 8 * 2 + 3 - 6 == 13
    r = build([50, 30, 80, 20, 40, 60, 90, 70])
    A(BT, 1770, '2026 C1 Q9', 'deleting a leaf scored 90%; a node with two branches needs a replacement chosen for a reason',
      'The numbers 50, 30, 80, 20, 40, 60, 90, 70 are added, in this order, to an empty binary search tree. Smaller numbers go to the left. Figure 1 shows the tree.',
      ('a', 'The node 80 is to be deleted. Explain why it cannot simply be removed like a leaf.', S(1, 'the nodes 60, 70 and 90 are below it and would be cut off from the tree')),
      ('b', 'State the two numbers that could take the place of 80, and explain why each is suitable.', S(4, '70', 'it is the largest number in the left branch of 80, so everything that is left in that branch is smaller', '90', 'it is the smallest number in the right branch of 80, so everything in the left branch is smaller than it')),
      ('c', 'State the changes to the tree if 70 is used.', S(2, '80 is replaced by 70', 'the right pointer of 60 becomes null')), diagram=tree_svg(r))
    A(BT, 1740, '2019 C1 Q8', 'the numbers behind the shape of a tree; it explains the O(log n) that candidates only quote',
      'A full binary tree has as many nodes as possible on every level. Level 1 holds only the root.',
      ('a', 'State the number of nodes on level 5 and the total number of nodes in a full tree with 5 levels.', S(2, '16', '31')),
      ('b', 'Give an expression for the total number of nodes in a full tree with h levels.', S(1, '2^h - 1')),
      ('c', 'A full binary search tree holds 1023 names. State the greatest number of names that must be examined in a search, and the greatest number after 1024 more names have been added in a way that fills the next level.', S(2, '10', '11')),
      ('d', 'Use these results to state the growth rate of a search of a full tree, using Big O notation.', S(1, 'O(log n), because doubling the number of names adds only one comparison')))
    io = ['procedure visit(p)', '    if (p <> -1) then', '        call visit(left[p])', '        output data[p]', '        call visit(right[p])', '    end if', 'end procedure']
    d, l, r_ = arrays(build(['Kite', 'Crow', 'Owl', 'Swan', 'Lark']))
    def V(p, o): 
        if p != -1: V(l[p], o); o.append(d[p]); V(r_[p], o)
        return o
    assert V(0, []) == ['Crow', 'Kite', 'Lark', 'Owl', 'Swan'] and d == ['Kite', 'Crow', 'Owl', 'Lark', 'Swan']
    A(TT, 1800, '2017 C1 Q9', 'a traversal as recursive code over arrays: which line decides the order, and how many calls there are',
      'A binary tree is held in the arrays left, data and right, as shown in Figure 1. The value -1 shows that there is no node. The procedure below is called with visit(0).',
      ('a', 'State the output.', S(2, 'Crow, Kite, Lark', 'Owl, Swan')),
      ('b', 'State the name of this traversal, and one use for it.', S(2, 'in-order', 'it outputs the data in ascending order')),
      ('c', 'State the change that is needed to give a post-order traversal.', S(1, 'move line 4 so that it comes after line 5')),
      ('d', 'State the number of times that visit is called altogether, including the first call and the calls that do nothing.', S(2, 'one call for each of the 5 nodes and one for each of the 6 null pointers', '11')), code=number(io), diagram=fig(d, l, r_))
    assert (l + r_).count(-1) == 6
    A(BT, 1830, '2019 C1 Q8', 'the array form of a tree is the weak area (44% in 2026); here it has two mistakes to find from the rule',
      'A binary search tree of whole numbers is held in the arrays left, data and right, as shown in Figure 1. Smaller numbers should be on the left. Two of the pointers are wrong.',
      ('a', 'State which nodes would be examined in a search for 25, using the pointers as they are, and the result of the search.', S(2, '30, 15, then 10', 'it is not found, because right[3] is -1, although 25 is in the tree')),
      ('b', 'Identify the two pointers that are wrong and give the correct value of each.', S(4, 'right[1] is wrong', 'it should be 4 (the index of 25)', 'left[1] is wrong', 'it should be 3 (the index of 10)')),
      ('c', 'Explain why an in-order traversal is a good way of testing whether a binary search tree has been stored correctly.', S(1, 'the output should be in ascending order, so any number out of place shows that there is a mistake')),
      diagram=fig([30, 15, 42, 10, 25, 50], [1, 4, -1, -1, -1, -1], [2, 3, 5, -1, -1, -1]))
    mn = ['set p = root', 'if (p = -1) then', '    output "The tree is empty"', 'else', '    while (left[p] <> -1)', '        set p = left[p]', '    end while', '    output data[p]', 'end if']
    d, l, r_ = arrays(build([50, 30, 80, 20, 40, 25])); E = dict(data=d, left=l, right=r_)
    assert out(mn, dict(E, root=0)) == [20] and out(mn, dict(E, root=-1)) == ['The tree is empty']
    A(BT, 1850, '2019 C1 Q8', 'a short algorithm on the arrays; the loop must look one node ahead',
      'A binary search tree of whole numbers is held in the one-dimensional arrays data, left and right. The value -1 shows that there is no node. The variable root holds the index of the first node, or -1 if the tree is empty. Smaller numbers are on the left.',
      ('a', 'Write an algorithm, in pseudo-code, that outputs the smallest number in the tree without examining every node. A message should be output if the tree is empty.', S(5, 'test for an empty tree and output a message', 'start a pointer at root', 'loop while there is a node on the left of the current one, left[p] <> -1', 'move the pointer to left[p]', 'output data[p] after the loop')),
      ('b', 'State the change that would make the algorithm output the largest number.', S(1, 'use the array right in place of left')),
      ('c', 'Explain what would go wrong if the loop were written as: while (p <> -1).', S(1, 'the loop would end with p = -1, and data[-1] is not in the array')), expl=model(mn))
    pre, inn = ['M', 'F', 'B', 'J', 'T', 'P', 'W'], sorted('MFBJTPW')
    def rb(p, i):
        if not p: return None
        k = i.index(p[0]); return tree(p[0], rb(p[1:k + 1], i[:k]), rb(p[k + 1:], i[k + 1:]))
    # not a search tree: letters in an arbitrary tree
    g = tree('R', tree('K', tree('D'), tree('H', tree('A'))), tree('C', None, tree('E')))
    P, I = order(g, 'pre'), order(g, 'in'); g2 = rb(P, I); assert order(g2, 'post') == order(g, 'post') == ['D', 'A', 'H', 'K', 'E', 'C', 'R']
    A(TT, 1950, '2021 C1 Q7', 'a traversal run backwards: the tree has to be rebuilt from two outputs, which needs the meaning of each order',
      'A binary tree holds seven letters. It is not a search tree, so the letters are in no special order. Two traversals of the tree give these outputs.\nPre-order: ' + ' '.join(P) + '\nIn-order: ' + ' '.join(I),
      ('a', 'Explain how the first letter of the pre-order output and the in-order output together show which letters are on each side of the root.', S(2, 'the first letter of the pre-order output, R, is the root', 'in the in-order output, D, K, A and H come before R so they are on the left, and C and E come after it so they are on the right')),
      ('b', 'Draw the tree.', S(4, 'R at the root, with K on the left and C on the right', 'D on the left of K and H on the right of K', 'A on the left of H', 'E on the right of C')),
      ('c', 'State the output of a post-order traversal.', S(2, 'D A H K', 'E C R')))
    adn = ['input item', 'set data[free] = item', 'set left[free] = -1', 'set right[free] = -1', 'if (root = -1) then', '    set root = free', 'else', '    set p = root', '    set placed = FALSE', '    while (placed = FALSE)', '        if (item < data[p]) then', '            if (left[p] = -1) then', '                set left[p] = free', '                set placed = TRUE', '            else', '                set p = left[p]', '            end if', '        else', '            if (right[p] = -1) then', '                set right[p] = free', '                set placed = TRUE', '            else', '                set p = right[p]', '            end if', '        end if', '    end while', 'end if', 'set free = free + 1', 'output root']
    E = dict(data=[0] * 8, left=[0] * 8, right=[0] * 8); root, free = -1, 0; seq = [50, 30, 80, 20, 40, 60, 35]
    for x in seq: root = out(adn, dict(E, root=root, free=free), [x])[0]; free += 1
    def V(p, o):
        if p != -1: V(E['left'][p], o); o.append(E['data'][p]); V(E['right'][p], o)
        return o
    assert root == 0 and V(0, []) == sorted(seq)
    A(BT, 1970, '2019 C1 Q8', 'adding to the array form, written in full; candidates move the pointer past the node that has to be changed',
      'A binary search tree of whole numbers is held in the one-dimensional arrays data, left and right. The value -1 shows that there is no node. The variable root holds the index of the first node, or -1 if the tree is empty, and free holds the index of the next element that is not in use. Smaller numbers go to the left. You can assume that there is space in the arrays.\nWrite an algorithm, in pseudo-code, that inputs a number and adds it to the tree in the correct place.',
      scheme=S(9, 'input the number and store it in data[free]', 'set left[free] and right[free] to -1', 'when the tree is empty, set root to free', 'otherwise start a pointer at the root', 'loop until the new node has been placed', 'compare the number with data[p] to choose a side', 'test whether the pointer on that side is -1 before moving', 'set that pointer to free when it is -1, and otherwise move to the next node', 'add 1 to free'), expl=model(adn[:-1]))
    rg = ['procedure show(p, low, high)', '    if (p <> -1) then', '        if (data[p] > low) then', '            call show(left[p], low, high)', '        end if', '        if (data[p] >= low AND data[p] <= high) then', '            output data[p]', '        end if', '        if (data[p] < high) then', '            call show(right[p], low, high)', '        end if', '    end if', 'end procedure']
    root = build([50, 25, 75, 10, 35, 60, 90, 30, 40]); seen = []
    def show(n, lo, hi, o):
        if n:
            seen.append(n.k)
            if n.k > lo: show(n.l, lo, hi, o)
            if lo <= n.k <= hi: o.append(n.k)
            if n.k < hi: show(n.r, lo, hi, o)
        return o
    assert show(root, 28, 45, []) == [30, 35, 40] and seen == [50, 25, 35, 30, 40]
    A(TT, 1960, '2017 C1 Q9', 'a traversal with decisions in it; the work it avoids has to be explained from the rule of a search tree',
      'A binary search tree is held in the arrays data, left and right. It is shown in Figure 1. The procedure below is called with p at the root, low = 28 and high = 45.',
      ('a', 'State the output.', S(1, '30, 35, 40')),
      ('b', 'List the nodes that are examined, in the order in which they are reached.', S(2, '50, 25, 35', '30, 40')),
      ('c', 'Explain why the node 10 is never examined.', S(2, '25 is less than low (28)', 'so everything on the left of 25 is also too small, and the test in line 3 leaves out that branch')),
      ('d', 'State what the procedure does, and explain why it is better than a full in-order traversal with a test for each number.', S(3, 'it outputs, in ascending order, every number from low to high', 'whole branches that cannot hold a suitable number are left out', 'so far fewer nodes are examined when the tree is large and the range is small')), code=number(rg), diagram=tree_svg(root))
    bad = tree(50, tree(30, tree(20), tree(60)), tree(80))
    ck = ['function check(p)', '    if (p = -1) then', '        return TRUE', '    end if', '    if (left[p] <> -1 AND data[left[p]] > data[p]) then', '        return FALSE', '    end if', '    if (right[p] <> -1 AND data[right[p]] < data[p]) then', '        return FALSE', '    end if', '    return check(left[p]) AND check(right[p])', 'end function']
    def chk(n): return True if n is None else (not (n.l and n.l.k > n.k)) and (not (n.r and n.r.k < n.k)) and chk(n.l) and chk(n.r)
    def chk2(n, lo, hi): return True if n is None else lo < n.k < hi and chk2(n.l, lo, n.k) and chk2(n.r, n.k, hi)
    assert chk(bad) and not chk2(bad, 0, 100)
    A(BT, 1980, '2026 C1 Q9', 'an algorithm that looks right and is wrong; the counter-example and the repair both need the full rule of a search tree',
      'A student writes the function below to test whether a binary tree is a correct binary search tree, with smaller numbers on the left. All of the numbers are different and are from 1 to 99. It is called with the index of the root.\nThe tree has 50 at the root, 30 on its left and 80 on its right. The node 30 has 20 on its left and 60 on its right.',
      ('a', 'State the value that the function returns for this tree, giving a reason.', S(2, 'TRUE', 'each node is in the correct order with the nodes directly below it: 30 < 50 < 80 and 20 < 30 < 60')),
      ('b', 'Explain why this value is wrong, and describe what would happen in a search for 60.', S(2, '60 is in the left branch of 50, but it is greater than 50', 'the search would go to the right of 50, to 80, and would not find 60')),
      ('c', 'The function is changed so that it has two more parameters, low and high, and every number in the branch must be between them. State the first call, and the two recursive calls, of the new function.', S(3, 'the first call has a range that includes every number: check(root, 0, 100)', 'left: check(left[p], low, data[p])', 'right: check(right[p], data[p], high)')),
      ('d', 'State what an in-order traversal of the tree would show.', S(1, '20, 30, 60, 50, 80, which is not in ascending order')), code=number(ck))
    assert order(bad, 'in') == [20, 30, 60, 50, 80]
    A(BT, 1950, '2020 C1 Q7', 'a banded choice between three structures; each is the best at one of the tasks',
      'A phone company is writing the contacts app for a new phone. Contacts are found by name, new ones are added at any time, and the app must show a list in alphabetical order that the user can scroll. As the user types the first few letters of a name, all of the names that begin with those letters are shown.\nDiscuss how suitable a sorted array, a binary search tree and a hash table would be for storing the contacts.' + SYN,
      scheme=essay(9, 'All three structures are judged against finding, adding, listing in order and matching the first letters, using Big O correctly.',
        'a sorted array can be searched with a binary search, which is O(log n)', 'adding a contact to a sorted array means moving all of those after it, O(n)', 'an array has a fixed size, so space may be wasted or run out', 'a sorted array is easy to show in order and to scroll, because any position can be reached directly', 'a binary search tree also takes about O(log n) to search when it is balanced', 'adding to a tree changes only one pointer and moves no data', 'a tree becomes unbalanced if contacts are copied in alphabetical order, and is then as slow as a linked list, O(n)', 'an in-order traversal of a tree gives the names in alphabetical order', 'each node of a tree needs two pointers, which take extra memory', 'a hash table finds a whole name in O(1) time if there are few collisions', 'the names in a hash table are in no order, so they would have to be sorted before they were shown', 'a hash table cannot find names from their first letters, because the whole key is needed', 'a phone holds only a few hundred contacts, so any of the methods would seem fast to the user'))

def recursion(B):
    A = Set(B, 'Recursion', 'retop').add
    RE, RT, TH = 'Recursion', 'Recursion traces', 'Recursion theory'
    od = ['declare function show(n)', 'startfunction', '    if (n > 0) then', '        output n', '        call show(n - 1)', '        output n', '    end if', 'endfunction']
    pr = lambda lines: [l.replace('declare function', 'procedure').replace('endfunction', 'end procedure') for l in lines if l != 'startfunction']
    def show(n, o):
        if n > 0: o.append(n); show(n - 1, o); o.append(n)
        return o
    assert show(3, []) == [3, 2, 1, 1, 2, 3]
    A(RT, 1750, '2019 C1 Q9', 'output on both sides of the recursive call; it tests what happens after a call returns',
      'The procedure below is called with show(3).',
      ('a', 'State the output.', S(3, '3, 2, 1', 'then 1, 2, 3', 'in that order, as six values')),
      ('b', 'Explain why the second half of the output is in ascending order.', S(2, 'line 5 is carried out only after the call in line 4 has finished', 'so the last call, with n = 1, reaches line 5 first')),
      ('c', 'State the output if line 3 is removed.', S(1, '1, 2, 3')), code=number(pr(od)))
    A(TH, 1780, '2019 C1 Q9', 'the stack behind recursion: what is stored, when, and what happens without a base case',
      'A recursive function calls itself while an earlier call is still running.',
      ('a', 'State three things that are stored on the stack each time that a function is called.', S(3, 'the return address', 'the parameters', 'the local variables', 'the contents of the registers')),
      ('b', 'Explain why a stack is suitable for this and a queue is not.', S(2, 'the last call to start is the first to finish', 'so its data must be the first to be removed')),
      ('c', 'Explain what happens if the base case is never reached.', S(2, 'a new set of data is stored for every call, and none is removed', 'until the memory for the stack is full and the program stops with a stack overflow error')))
    hv = ['declare function steps(n)', 'startfunction', '    if (n = 1) then', '        return 0', '    else', '        return 1 + steps(n DIV 2)', '    end if', 'endfunction']
    ff = lambda ls: [l.replace('declare function', 'function').replace('endfunction', 'end function') for l in ls if l != 'startfunction']
    assert fn(hv, 'steps(20)') == [4] and fn(hv, 'steps(1000)') == [9]
    A(RT, 1790, '2024 C1 Q3', 'a function that halves: the value, the input that never ends and the growth rate follow from one idea',
      'Below is a recursive function.',
      ('a', 'State the value returned by steps(20), showing each call that is made.', S(3, 'the calls are steps(20), steps(10), steps(5)', 'then steps(2), steps(1)', 'steps(1) returns 0, so steps(20) returns 4')),
      ('b', 'Explain what happens when steps(0) is called.', S(2, '0 DIV 2 is 0, so the base case n = 1 is never reached', 'the function goes on calling itself until there is a stack overflow')),
      ('c', 'State the growth rate of the number of calls, using Big O notation, with a reason.', S(2, 'O(log n)', 'n is halved in each call')), code=number(ff(hv)))
    ev = ['function isEven(n)', '    if (n = 0) then', '        return TRUE', '    else', '        return isOdd(n - 1)', '    end if', 'end function', '', 'function isOdd(n)', '    if (n = 0) then', '        return FALSE', '    else', '        return isEven(n - 1)', '    end if', 'end function']
    A(RT, 1760, '2019 C1 Q9', 'two functions that call each other: recursion that does not look like the usual pattern',
      'Below are two functions.',
      ('a', 'State the value returned by isEven(3), showing each call that is made.', S(3, 'isEven(3) calls isOdd(2), which calls isEven(1)', 'isEven(1) calls isOdd(0)', 'isOdd(0) returns FALSE, so FALSE is returned')),
      ('b', 'Explain why these functions are said to be recursive although neither contains a call to itself.', S(1, 'each one calls the other, so isEven is called again before its first call has finished')),
      ('c', 'Write a single statement, without recursion, that returns the same value as isEven(n).', S(1, 'return (n MOD 2 = 0)')),
      ('d', 'State one reason why the statement in part (c) is better.', S(1, 'it takes the same short time for any n and does not use the stack')), code=[l for l in ev])
    sa = ['declare function total(k)', 'startfunction', '    if (k = 0) then', '        return 0', '    else', '        return myArray[k - 1] + total(k - 1)', '    end if', 'endfunction']
    assert fn(sa, 'total(4)', {'myArray': [6, 1, 9, 4]}) == [20]
    A(RE, 1800, '2024 C1 Q3', 'recursion to be written, not read; the smallest version of the usual pattern on an array',
      'The one-dimensional integer array myArray has n elements, from index 0 to index n - 1.',
      ('a', 'Write a recursive function, in pseudo-code, that returns the total of the first k elements of the array.', S(4, 'a function with k as a parameter', 'a base case that returns 0 when k is 0 (or myArray[0] when k is 1)', 'a recursive call with k - 1', 'add myArray[k - 1] to the value returned and return the result')),
      ('b', 'Write the statement that uses the function to output the mean of the whole array.', S(1, 'output total(n) / n')),
      ('c', 'State one disadvantage of using recursion for this task.', S(1, 'n sets of data are stored on the stack, so it uses more memory than a loop (or may overflow for a large array)')), expl=model(ff(sa)))
    rv = ['declare function reverse(s)', 'startfunction', '    if (len(s) <= 1) then', '        return s', '    else', '        return reverse(right(s, len(s) - 1)) + left(s, 1)', '    end if', 'endfunction']
    R = lambda s: s if len(s) <= 1 else R(s[1:]) + s[0]; assert R('FROG') == 'GORF'
    A(RT, 1770, '2024 C1 Q3', 'recursion on a string; the order in which the parts are joined decides everything',
      'In the function below, left(s, k) returns the first k characters of s and right(s, k) returns the last k characters. The + operator joins two strings.',
      ('a', 'State the value returned by reverse("FROG"), showing each call that is made.', S(3, 'the calls have the parameters FROG, ROG, OG and G', 'the values returned are G, GO, GOR', 'and finally GORF')),
      ('b', 'State the value that would be returned if line 5 were: return left(s, 1) + reverse(right(s, len(s) - 1)).', S(1, 'FROG, the same string')),
      ('c', 'Explain why the base case uses <= 1 and not = 1.', S(1, 'the function would never end for an empty string, because its length is 0')), code=number(ff(rv)))
    fb = lambda n: 1 if n <= 2 else fb(n - 1) + fb(n - 2)
    calls = lambda n: 1 if n <= 2 else 1 + calls(n - 1) + calls(n - 2)
    assert [calls(n) for n in range(1, 8)] == [1, 1, 3, 5, 9, 15, 25] and fb(7) == 13
    A(RT, 1950, '2018 C1 Q8', 'the cost of recursion that branches, counted; the usual questions follow a single chain of calls',
      'The function below returns the nth number in a series.',
      ('a', 'State the value returned by fib(6).', S(1, '8')),
      ('b', 'Complete Figure 1 to show the total number of calls that are made, including the first, for each value of n.', S(3, 'n = 3: 3 and n = 4: 5', 'n = 5: 9', 'n = 6: 15')),
      ('c', 'State how many times fib(3) is calculated when fib(6) is called.', S(1, '3')),
      ('d', 'Explain why the function becomes very slow as n increases, and describe a method that would need only about n steps.', S(3, 'the same values are calculated again and again, so the number of calls grows very quickly (by about 1.6 times for each extra 1)', 'use a loop that keeps the last two numbers', 'and adds them to get the next one')),
      code=number(['function fib(n)', '    if (n <= 2) then', '        return 1', '    else', '        return fib(n - 1) + fib(n - 2)', '    end if', 'end function']),
      diagram=table(['n', '1', '2', '3', '4', '5', '6'], [['Number of calls', '1', '1', '', '', '', '']]))
    c3 = lambda n: 1 if n == 3 else 0 if n < 3 else c3(n - 1) + c3(n - 2); assert c3(6) == 3 and fb(6) == 8
    pw = ['declare function power(b, n)', 'startfunction', '    if (n = 0) then', '        return 1', '    end if', '    set half = power(b, n DIV 2)', '    if (n MOD 2 = 0) then', '        return half * half', '    else', '        return half * half * b', '    end if', 'endfunction']
    assert fn(pw, 'power(3, 10)') == [59049]
    A(RT, 1960, '2024 C1 Q3', 'a better recursive algorithm for a familiar task: it must be traced, costed and compared',
      'The function below returns b to the power n, where n is a whole number that is not negative.',
      ('a', 'List the values of n in the calls that are made when power(3, 10) is called.', S(2, '10, 5, 2', '1, 0')),
      ('b', 'State the value returned by each of these calls, starting with the last.', S(3, '1, then 3, then 9', '243', '59 049')),
      ('c', 'Explain why line 9 multiplies by b once more.', S(1, 'when n is odd, n DIV 2 is rounded down, so two halves are one multiplication short')),
      ('d', 'A simpler function returns b * power(b, n - 1). Compare the number of calls made by the two functions when n is 1000, and state the growth rate of each.', S(3, 'the simpler one makes 1001 calls and this one makes 11', 'the simpler one is O(n)', 'this one is O(log n)')), code=number(ff(pw)))
    cc = lambda n: 1 if n == 0 else 1 + cc(n // 2); assert cc(1000) == 11
    pa = ['declare function same(low, high)', 'startfunction', '    if (low >= high) then', '        return TRUE', '    else if (word[low] <> word[high]) then', '        return FALSE', '    else', '        return same(low + 1, high - 1)', '    end if', 'endfunction']
    for w, x in (('level', True), ('noon', True), ('lever', False), ('a', True)): assert fn(pa, 'same(0, %d)' % (len(w) - 1), {'word': w}) == [x]
    A(RE, 1930, '2020 C1 Q10', 'a recursive function to design from the description of the problem, with two base cases',
      'A word is a palindrome if it reads the same in both directions, such as LEVEL or NOON. The characters of a word are held in the array word, starting at index 0.',
      ('a', 'Write a recursive function, in pseudo-code, that is given the indexes of the first and last characters of part of the word. It should return TRUE if that part is a palindrome and FALSE if it is not.', S(6, 'a function with two parameters, low and high', 'a base case that returns TRUE when low is equal to or greater than high', 'both odd and even lengths are dealt with, by using >= and not =', 'compare the two end characters', 'a base case that returns FALSE when they are different', 'otherwise return the result of a call with low + 1 and high - 1')),
      ('b', 'State the first call for the word LEVEL and the total number of calls that are made.', S(2, 'same(0, 4)', '3')), expl=model(ff(pa)))
    G = ['..##.', '.###.', '#...#', '..#.#'];  GR = [list(r) for r in G]
    fl = ['declare function area(r, c)', 'startfunction', '    if (r < 0 OR r >= rows OR c < 0 OR c >= cols) then', '        return 0', '    end if', '    if (map[r, c] <> "#") then', '        return 0', '    end if', '    set map[r, c] = "x"', '    return 1 + area(r - 1, c) + area(r + 1, c) + area(r, c - 1) + area(r, c + 1)', 'endfunction']
    import copy
    f = lambda r, c: fn(fl, 'area(%d, %d)' % (r, c), {'map': copy.deepcopy(GR), 'rows': 4, 'cols': 5})[0]
    assert (f(1, 2), f(2, 0), f(2, 4), f(0, 0)) == (5, 1, 2, 0)
    A(RT, 1980, '2018 C1 Q8', 'recursion in four directions over a two-dimensional array: the idea has to be seen, not followed line by line',
      'The two-dimensional array map has 4 rows and 5 columns, as shown in Figure 1. The # symbol shows land and a dot shows sea. The first index is the row. The function below is used.',
      ('a', 'State the value returned by each of these calls, made on the map as it is shown: (i) area(0, 0), (ii) area(1, 2), (iii) area(2, 4).', S(3, '(i) 0', '(ii) 5', '(iii) 2')),
      ('b', 'State what the function finds.', S(2, 'the number of squares of land', 'in the island that contains the square (r, c), joined up, down, left and right')),
      ('c', 'Explain why line 8 is needed.', S(2, 'it marks the square so that it is not counted again', 'without it, two neighbouring squares would call each other for ever')),
      ('d', 'Explain why the test in line 2 must come before the test in line 5.', S(1, 'a square outside the map does not exist, so map[r, c] cannot be read')), code=number(ff(fl)), diagram=table(['', '0', '1', '2', '3', '4'], [[i] + list(r) for i, r in enumerate(G)], 'Figure 1'))
    bn = ['procedure codes(s, k)', '    if (k = 0) then', '        output s', '    else', '        call codes(s + "0", k - 1)', '        call codes(s + "1", k - 1)', '    end if', 'end procedure']
    def cod(s, k): return [s] if k == 0 else cod(s + '0', k - 1) + cod(s + '1', k - 1)
    assert cod('', 3) == ['000', '001', '010', '011', '100', '101', '110', '111']
    tot = lambda k: 1 if k == 0 else 1 + 2 * tot(k - 1); assert tot(3) == 15
    A(RT, 1940, '2018 C1 Q8', 'two calls in each call produce every possibility; growth that is exponential for a visible reason',
      'The procedure below is called with codes("", 3). The + operator joins two strings.',
      ('a', 'State the first three lines of output and the last.', S(3, '000', '001 and then 010', '111')),
      ('b', 'State the number of lines that are output, and the total number of calls that are made, including the first.', S(2, '8', '1 + 2 + 4 + 8 = 15')),
      ('c', 'State the growth rate of the time performance as k increases, using Big O notation, and explain your answer.', S(2, 'O(2^k)', 'the number of lines doubles each time that k increases by 1')),
      ('d', 'State the greatest number of calls that are on the stack at the same time, and explain why this is far smaller than the total.', S(2, '4 (k = 3, 2, 1 and 0)', 'the first call in line 5 finishes, and its data is removed, before the call in line 6 is made')), code=number(bn))
    ta = ['declare function ways(i, left)', 'startfunction', '    if (left = 0) then', '        return 1', '    end if', '    if (left < 0 OR i = n) then', '        return 0', '    end if', '    return ways(i + 1, left) + ways(i + 1, left - weight[i])', 'endfunction']
    assert fn(ta, 'ways(0, 10)', {'weight': [2, 3, 5, 8], 'n': 4}) == [2]
    A(RT, 1980, '2024 C1 Q3', 'a recursive choice, take it or leave it, whose purpose has to be worked out from a small case',
      'A lift can be loaded with parcels. The array weight holds the weights of n = 4 parcels: 2, 3, 5 and 8. The function below is called with ways(0, 10).',
      ('a', 'The two recursive calls in line 8 represent a choice about parcel i. State the choice that each call represents.', S(2, 'ways(i + 1, left): parcel i is not loaded', 'ways(i + 1, left - weight[i]): parcel i is loaded')),
      ('b', 'State the value that is returned, and explain it by listing the sets of parcels.', S(3, '2', '2, 3 and 5', '2 and 8')),
      ('c', 'Explain the purpose of the base case in lines 5 to 7.', S(2, 'left < 0: the parcels are already too heavy', 'i = n: there are no more parcels to choose from, and the total has not been reached')),
      ('d', 'State why the function would be unsuitable for 60 parcels.', S(1, 'the number of calls can double with each parcel, so there could be about 2^60')), code=number(ff(ta)))
    A(TH, 1950, '2018 C1 Q8', 'a banded comparison with four tasks, so that recursion is right for some and wrong for others',
      'A programmer always uses recursion when it is possible. A colleague always uses loops. They are about to write programs that will:\n- add up the values in an array of 1 million numbers\n- output the contents of a binary tree in order\n- sort a large file using a quicksort\n- find the total size of all of the files in a folder, which can contain other folders.\nDiscuss which method would be suitable for each of these tasks.' + SYN,
      scheme=essay(9, 'The use of the stack is explained, each task is given a justified method, and both programmers are shown to be partly wrong.',
        'a recursive subprogram calls itself until it reaches a base case', 'each call stores a return address, parameters and local variables on the stack', 'a loop uses the same variables again, so it needs a constant amount of memory', 'calling a subprogram takes time, so a loop is usually a little faster', 'adding 1 million numbers with recursion would need 1 million calls at once and could cause a stack overflow', 'so a loop is suitable for the array', 'a binary tree is itself recursive, because each branch is a smaller tree', 'a recursive traversal takes a few lines, while a loop would need the programmer to manage a stack', 'the depth of the calls in a balanced tree is small, about log n', 'a quicksort is naturally recursive, because each part is sorted in the same way', 'a poor pivot can make the calls as deep as the number of items', 'folders contain folders to an unknown depth, so recursion is suitable', 'recursive code can be shorter and closer to the definition of the problem, but harder to debug'))

def bigo(B):
    A = Set(B, 'Complexity and Big O', 'cxtop').add
    GV, GR = 'Big O of a given algorithm', 'Growth rates'
    A(GR, 1580, '2019 C1 Q5', 'the names and the order of the growth rates, before any algorithm is considered',
      'Growth rates are written in Big O notation.',
      ('a', 'Put these growth rates in order, starting with the most efficient for a large value of n: O(n²), O(1), O(2^n), O(n), O(log n).', S(3, 'O(1) first and O(2^n) last', 'O(log n) before O(n)', 'O(n) before O(n²)')),
      ('b', 'State the name given to each of the following: (i) O(n), (ii) O(n²), (iii) O(2^n).', S(3, 'linear', 'polynomial (accept quadratic)', 'exponential')))
    A(GR, 1620, '2023 C1 Q3', 'what doubling the data does, for four growth rates',
      'Four algorithms each take 1 second to process 1000 items. State the approximate time that each would take to process 2000 items.',
      ('a', 'O(1)', S(1, '1 second')), ('b', 'O(n)', S(1, '2 seconds')), ('c', 'O(n²)', S(1, '4 seconds')), ('d', 'O(n³)', S(1, '8 seconds')))
    A(GV, 1640, '2024 C1 Q10', 'short lines of code to match with a growth rate; no counting is needed yet',
      'State the growth rate of the time performance of each of these pieces of code, using Big O notation. n is the number of items.',
      ('a', 'output myArray[0]', S(1, 'O(1)')),
      ('b', 'for i = 0 to n - 1\n    output myArray[i]\nnext i', S(1, 'O(n)')),
      ('c', 'for i = 0 to n - 1\n    for j = 0 to n - 1\n        output myArray[i] * myArray[j]\n    next j\nnext i', S(1, 'O(n²)')),
      ('d', 'for i = 1 to 10\n    output myArray[i]\nnext i', S(1, 'O(1), because the loop is always carried out 10 times')))
    A(GR, 1600, '2024 C1 Q10', 'time and memory kept apart, which the 2026 report says candidates mix up',
      'The efficiency of an algorithm can be measured by its time performance and by its memory (space) requirement.',
      ('a', 'Explain what each of these terms means.', S(2, 'time performance: how the number of steps grows as the amount of data grows', 'memory requirement: how the amount of extra storage grows as the amount of data grows')),
      ('b', 'An algorithm adds up n numbers that are already in an array, using one variable for the total. State the growth rate of the time performance and of the extra memory that is needed.', S(2, 'time: O(n)', 'memory: O(1)')),
      ('c', 'State why the speed of the processor does not appear in Big O notation.', S(1, 'it describes how the time grows with n and not the time on one particular computer')))
    A(GR, 1650, '2022 C1 Q9', 'expressions to turn into Big O by keeping the dominant term',
      'The expressions below give the number of instructions carried out by four algorithms for n items. State the growth rate of each, using Big O notation.',
      ('a', '3n + 12', S(1, 'O(n)')), ('b', '5n² + 100n + 7', S(1, 'O(n²)')), ('c', '48', S(1, 'O(1)')),
      ('d', 'Explain why the 100n in part (b) can be ignored.', S(2, 'n² is the dominant term', 'as n becomes large, 5n² becomes far greater than 100n')))
    A(GR, 1640, '2019 C1 Q5', 'reading the shape of a growth curve from figures',
      'Figure 1 shows the number of steps taken by three algorithms, P, Q and R.',
      ('a', 'State the growth rate of each algorithm, using Big O notation.', S(3, 'P: O(log n)', 'Q: O(n²)', 'R: O(n)')),
      ('b', 'State which algorithm would be the best choice for a very large amount of data, giving a reason.', S(1, 'P, because its number of steps grows the most slowly')),
      ('c', 'Calculate the number of steps that Q would take for 32 items.', S(1, '1024')), diagram=table(['Number of items', 'P', 'Q', 'R'], [[2, 1, 4, 10], [4, 2, 16, 20], [8, 3, 64, 40], [16, 4, 256, 80]]))
    hl = ['set i = n', 'set count = 0', 'while (i > 1)', '    set i = i DIV 2', '    set count = count + 1', 'end while', 'output count']
    assert [out(hl, {'n': x})[0] for x in (16, 1000, 1024)] == [4, 9, 10]
    A(GV, 1850, '2022 C1 Q9', 'a loop that halves: the usual count of instructions does not work, so the growth has to be reasoned out',
      'Below is an algorithm. n is a whole number greater than 0.',
      ('a', 'State the output when n is 16 and when n is 1024.', S(2, '4', '10')),
      ('b', 'Determine the growth rate of the time performance, using Big O notation. Explain your answer.', S(3, 'the value of i is halved in each pass, so there are about log2 n passes', 'each pass has a fixed number of instructions, and those outside the loop do not depend on n', 'O(log n)')),
      ('c', 'Line 4 is changed to: set i = i - 2. State the new growth rate, giving a reason.', S(2, 'O(n)', 'there are about n / 2 passes, and the constant 1/2 is ignored')), code=number(hl))
    tr = ['set count = 0', 'for i = 0 to n - 2', '    for j = i + 1 to n - 1', '        if (name[i] = name[j]) then', '            set count = count + 1', '        end if', '    next j', 'next i', 'output count']
    A(GV, 1920, 'SAM C1 Q10', 'an inner loop that gets shorter: the count is a series, and it is still O(n²)',
      'The algorithm below counts the pairs of equal names in an array.',
      ('a', 'State the number of times that line 4 is carried out when n is 6, showing your working.', S(2, '5 + 4 + 3 + 2 + 1', '15')),
      ('b', 'Give an expression, in terms of n, for the number of times that line 4 is carried out.', S(2, 'n(n - 1) / 2', '(n² - n) / 2 or an equivalent expression', '!Award 1 mark for the sum (n - 1) + (n - 2) + ... + 1.')),
      ('c', 'Use your expression to determine the growth rate of the time performance, using Big O notation.', S(2, 'n² is the dominant term and the constant 1/2 is ignored', 'O(n²)')),
      ('d', 'The names are put into order first, using a merge sort, so that equal names are next to each other and a single loop can be used. State the growth rate of this new method, giving a reason.', S(2, 'the merge sort is O(n log n) and the loop is O(n)', 'so the whole method is O(n log n), because that is the dominant term')), code=number(tr))
    assert sum(range(6)) == 15
    A(GV, 1840, '2021 C1 Q12', 'two sizes, not one: the answer is not O(n²), although the loops are nested',
      'A school has s pupils and offers c clubs. The algorithm below outputs the number of members of each club. The array member[p, k] is TRUE if pupil p belongs to club k.',
      ('a', 'Give an expression for the number of times that line 4 is carried out.', S(1, 's x c')),
      ('b', 'A student says that the growth rate is O(n²) because there are nested loops. Explain why this is misleading, and give a better answer.', S(2, 'the two loops depend on two different sizes', 'O(sc)')),
      ('c', 'The number of clubs is always 20. State the growth rate as the number of pupils increases, giving a reason.', S(2, 'O(s), which is linear', '20 is a constant, so it is ignored')),
      ('d', 'Describe the memory that is needed for the array member, using Big O notation.', S(1, 'O(sc), because there is one element for each pupil and club')),
      code=number(['for k = 0 to c - 1', '    set total = 0', '    for p = 0 to s - 1', '        if (member[p, k] = TRUE) then', '            set total = total + 1', '        end if', '    next p', '    output total', 'next k']))
    n0 = next(n for n in range(1, 10000) if n * n > 100 * n + 0 and n > 100); assert n0 == 101
    A(GR, 1870, '2023 C1 Q3', 'two algorithms that cross over: Big O alone gives the wrong choice for small data',
      'Algorithm A takes n² microseconds to process n items. Algorithm B takes 100n microseconds.',
      ('a', 'Calculate the time that each algorithm takes for 20 items and for 10 000 items. Give your answers for 10 000 items in seconds.', S(4, 'A, 20 items: 400 microseconds', 'B, 20 items: 2000 microseconds', 'A, 10 000 items: 100 seconds', 'B, 10 000 items: 1 second')),
      ('b', 'Find the number of items for which the two times are equal.', S(1, '100')),
      ('c', 'A program always processes between 10 and 50 items. State which algorithm should be used, and explain why this is not the one with the better growth rate.', S(2, 'algorithm A', 'Big O describes what happens when n is large, and ignores the constant 100, which matters when n is small')))
    A(GR, 1940, '2021 C1 Q12', 'time bought with memory, and the point at which it stops being worth it',
      'A website shows the distance between any two of 5000 towns. The programmer considers two methods.\nMethod 1: calculate the shortest route each time that a user asks. This takes 2 seconds.\nMethod 2: calculate every distance once and store the results in a two-dimensional array. Each distance takes 2 bytes.',
      ('a', 'Calculate the memory, in megabytes, that is needed for the array in method 2. Assume that 1 MB = 1 000 000 bytes.', S(2, '5000 x 5000 x 2', '50 MB')),
      ('b', 'State the growth rate of (i) the memory for the array and (ii) the time to answer a user, for method 2, where n is the number of towns.', S(2, '(i) O(n²)', '(ii) O(1)')),
      ('c', 'The distance from town X to town Y is the same as from Y to X. Explain how the memory could be reduced, and state whether this changes the growth rate.', S(2, 'store each pair once only, which needs about half of the memory', 'it is still O(n²)')),
      ('d', 'Explain two reasons why method 1 might still be used.', S(2, 'roads close and change, so stored distances would be out of date', 'the memory grows with the square of the number of towns, so it would be too large for a much bigger map', 'most of the pairs of towns may never be asked for')))
    assert 5000 * 5000 * 2 == 50_000_000
    q = ['set found = FALSE', 'for i = 0 to n - 1', '    for j = 0 to n - 1', '        for k = 0 to n - 1', '            if (a[i] = b[j] AND b[j] = c[k]) then', '                set found = TRUE', '            end if', '        next k', '    next j', 'next i', 'output found']
    b = ['set i = 0', 'set j = 0', 'set k = 0', 'set found = FALSE', 'while (i < n AND j < n AND k < n AND found = FALSE)', '    if (a[i] = b[j] AND b[j] = c[k]) then', '        set found = TRUE', '    else if (a[i] <= b[j] AND a[i] <= c[k]) then', '        set i = i + 1', '    else if (b[j] <= a[i] AND b[j] <= c[k]) then', '        set j = j + 1', '    else', '        set k = k + 1', '    end if', 'end while', 'output found']
    import random; rn = random.Random(4)
    for _ in range(300):
        E = {x: sorted(rn.sample(range(12), 4)) for x in 'abc'}; E['n'] = 4
        w = bool(set(E['a']) & set(E['b']) & set(E['c'])); assert out(q, dict(E)) == [w] == out(b, dict(E))
    A(GV, 1980, 'SAM C1 Q10', 'O(n³) reduced to O(n) by using the order of the data; the second listing has no nested loop and must be argued',
      'Three arrays, a, b and c, each hold n different whole numbers in ascending order. Algorithms 1 and 2 both find out whether there is a number that is in all three arrays.\nAlgorithm 1 is:\n' + '\n'.join(q) + '\nAlgorithm 2 is shown below.',
      ('a', 'State the number of times that the comparison in algorithm 1 is carried out when n is 100, and the growth rate of its time performance.', S(2, '1 000 000', 'O(n³)')),
      ('b', 'Explain why the loop in algorithm 2 cannot be carried out more than 3n times.', S(2, 'each pass, except the last, adds 1 to i, j or k', 'and the loop ends when any of them reaches n, so there are never more than 3n passes')),
      ('c', 'State the growth rate of the time performance of algorithm 2.', S(1, 'O(n)')),
      ('d', 'Explain why algorithm 2 is allowed to move past the smallest of the three numbers.', S(2, 'the numbers in the other two arrays only get larger', 'so the smallest one cannot match anything that comes later')),
      ('e', 'State the condition under which algorithm 2 cannot be used, although algorithm 1 can.', S(1, 'when the arrays are not in order')), code=number(b))
    A(GR, 1960, '2018 C1 Q12', 'a banded answer: growth rates turned into a decision for a company whose data will grow',
      'A small company has 500 customers. It hopes to have 5 million in ten years. Its programs compare every customer with every other to find duplicates, sort the customers with a bubble sort, and find a customer with a linear search.\nDiscuss how these programs will perform as the company grows, and how they could be improved.' + SYN,
      scheme=essay(9, 'Big O is used for all three programs, figures support the argument, and the improvements are judged by cost as well as by speed.',
        'with 500 customers all of the programs will seem to be instant', 'comparing every pair is O(n²)', 'with 10 000 times as many customers, an O(n²) program takes 100 million times as long', 'a bubble sort is also O(n²)', 'a quicksort or a merge sort is O(n log n), so it is far better for 5 million records', 'a merge sort needs extra memory, but its time is the same for any order of the data', 'a linear search is O(n), so it would take 10 000 times as long', 'a binary search is O(log n) and would need at most 23 comparisons for 5 million customers', 'a hash table would find a customer in O(1) time if there are few collisions', 'duplicates can be found by sorting the data first, so that equal records are next to each other', 'a faster computer helps by a constant amount, but does not change the growth rate', 'simple programs are quicker to write and to test, so they were a sensible choice for a small company', 'the programs should be changed before the data grows, and tested with large amounts of data'))
    assert (5_000_000).bit_length() == 23

def objects(B):
    A = Set(B, 'Object-oriented programming', 'ootop').add
    CO, IP, OO, TM = 'Classes and objects', 'Inheritance and polymorphism', 'Object-oriented programming', 'Object-oriented terms'
    bank = ['class Wallet', '    private balance', '    public procedure new(amount)', '        set balance = amount', '    end procedure', '    public procedure pay(amount)', '        if (amount > 0 AND amount <= balance) then', '            set balance = balance - amount', '        else', '            output "Refused"', '        end if', '    end procedure', '    public function getBalance()', '        return balance', '    end function', 'end class', '', 'set w = new Wallet(20)', 'call w.pay(15)', 'call w.pay(10)', 'output w.getBalance()']
    A(CO, 1760, '2020 C1 Q9', 'a class to read and use; encapsulation shown by what it prevents',
      'Below is a class and a short program that uses it.',
      ('a', 'State the output of the program.', S(2, 'Refused', '5')),
      ('b', 'A programmer adds the line: set w.balance = 1000. Explain why this causes an error.', S(1, 'balance is private, so it can be used only by the methods of the class')),
      ('c', 'Explain how making balance private protects the data, using lines 6 to 12 in your answer.', S(2, 'the balance can be changed only by calling pay', 'which checks that the amount is possible, so the balance can never become negative')),
      ('d', 'Write a method that adds an amount to the balance. It should refuse an amount that is not greater than 0.', S(3, 'a public procedure with the amount as a parameter', 'test that the amount is greater than 0 and output a message if it is not', 'add the amount to balance')), code=number(bank))
    sub = ['class Student inherits Person', '    private course', '    public procedure new(name, age, course)', '        call super.new(name, age)', '        set this.course = course', '    end procedure', '    public function describe()', '        return super.describe() + " studies " + course', '    end function', 'end class']
    A(IP, 1820, '2020 C1 Q9', 'a subclass written in full, using the parent for the part that it already does; usually only the class itself is asked for',
      'The class Person has the private attributes name and age. It has a constructor, new(name, age), and a public method, describe(), which returns the name. For example, it returns "Mia".',
      ('a', 'Write the class Student, which inherits from Person. It has one more attribute, course. Its version of describe() should return, for example, "Mia studies Physics". You should use the methods of the parent class where possible.', S(6, 'class Student that inherits from Person', 'course declared as private, with name and age not declared again', 'a constructor with three parameters', 'the constructor of the parent is called for the name and the age', 'describe() is defined again (overridden)', 'it uses the describe() of the parent and joins the course to the result')),
      ('b', 'Explain why describe() in Student cannot use the attribute name directly.', S(1, 'name is private to the class Person (accept: it would have to be declared as protected)')), expl='Model answer:\n' + '\n'.join(sub) + '\nAlternative solutions are acceptable if correct.')
    A(TM, 1770, '2021 C1 Q9', 'is-a against has-a: when inheritance is the wrong choice',
      'A student is designing classes for a program and suggests the following.\n1. Car inherits from Engine.\n2. Van inherits from Vehicle.\n3. Library inherits from Book.',
      ('a', 'State which of these is a correct use of inheritance, giving a reason.', S(2, '2', 'a van is a kind of vehicle, so it has all of the attributes and methods of a vehicle')),
      ('b', 'Explain why each of the other two is wrong, and state how the classes should be related.', S(4, 'a car is not a kind of engine; it has an engine', 'so an Engine object should be an attribute of Car', 'a library is not a kind of book; it contains many books', 'so Library should have an array (or a list) of Book objects as an attribute')),
      ('c', 'State one benefit of using inheritance correctly.', S(1, 'code that is shared is written and tested once, in the parent class')))
    A(TM, 1740, '2021 C1 Q9', 'the four terms applied to one listing, line by line',
      'Below is part of a program.',
      ('a', 'Identify one example of each of the following in the program: (i) a class, (ii) an object, (iii) an attribute, (iv) a method.', S(4, '(i) Pet or Parrot', '(ii) p', '(iii) name or word', '(iv) speak (or new)')),
      ('b', 'Explain what is meant by overriding, using the program as an example.', S(2, 'a subclass has its own version of a method that it inherits', 'speak() in Parrot is used in place of speak() in Pet')),
      ('c', 'State the output of the program.', S(1, 'Hello')),
      code=number(['class Pet', '    private name', '    public procedure speak()', '        output "..."', '    end procedure', 'end class', '', 'class Parrot inherits Pet', '    private word', '    public procedure new(w)', '        set word = w', '    end procedure', '    public procedure speak()', '        output word', '    end procedure', 'end class', '', 'set p = new Parrot("Hello")', 'call p.speak()']))
    A(CO, 1800, '2020 C1 Q9', 'five mistakes of design and syntax in a class that a beginner might write',
      'A student has written the class below for a program that sells train tickets.',
      ('a', 'The price should never be negative. Explain two reasons why the class does not make sure of this.', S(2, 'price is public, so any part of the program can change it to any value', 'the constructor and setPrice do not check the value')),
      ('b', 'Rewrite the class so that the price can be set only through setPrice, and only to a value that is 0 or more.', S(4, 'price is private', 'setPrice tests that the value is 0 or more before storing it', 'the constructor calls setPrice, or makes the same check', 'a public method, such as getPrice, returns the price')),
      ('c', 'Explain why other programmers do not need to change their code if the check inside setPrice is altered later.', S(1, 'they only call the method, so its name and parameters are all that they depend on')),
      code=number(['class Ticket', '    public price', '    public procedure new(p)', '        set price = p', '    end procedure', '    public procedure setPrice(p)', '        set price = p', '    end procedure', 'end class']),
      expl='Model answer:\nclass Ticket\n    private price\n    public procedure new(p)\n        set price = 0\n        call setPrice(p)\n    end procedure\n    public procedure setPrice(p)\n        if (p >= 0) then\n            set price = p\n        end if\n    end procedure\n    public function getPrice()\n        return price\n    end function\nend class\nAlternative solutions are acceptable if correct.')
    class C:
        def __init__(s, v): s.v = v
        def add(s): s.v += 1
    a = C(5); b_ = a; c = C(5); a.add(); b_.add(); c.add(); assert (a.v, b_.v, c.v) == (7, 7, 6)
    A(CO, 1920, '2020 C1 Q9', 'two names for one object: it needs a model of what an object variable really holds',
      'The class Counter has a private attribute value. Its constructor sets value to the parameter, the method add() adds 1 to value and get() returns value. The program below is run. An object variable holds a reference to (the address of) an object.',
      ('a', 'State the three values that are output.', S(3, 'line 7: 7', 'line 8: 7', 'line 9: 6')),
      ('b', 'State the number of objects that are created, and explain why it is not three.', S(2, '2', 'line 2 copies the reference in a, so a and b refer to the same object')),
      ('c', 'Line 2 is changed to: set b = new Counter(a.get()). State the new output.', S(2, '6, 6 and 6', 'each object now has 1 added to it once')),
      code=number(['set a = new Counter(5)', 'set b = a', 'set c = new Counter(5)', 'call a.add()', 'call b.add()', 'call c.add()', 'output a.get()', 'output b.get()', 'output c.get()']))
    class Sh:
        def __init__(s, w): s.w = w
        def cost(s): return 3
        def label(s): return s.cost() + 1
    class Bx(Sh):
        def cost(s): return s.w * 2
    class Tb(Sh):
        def cost(s): return 5 + super().cost()
    L = [Sh(4), Bx(4), Tb(4)]; assert [x.label() for x in L] == [4, 9, 9] and sum(x.cost() for x in L) == 19
    poly = ['class Parcel', '    private weight', '    public procedure new(w)', '        set weight = w', '    end procedure', '    public function getWeight()', '        return weight', '    end function', '    public function cost()', '        return 3', '    end function', '    public function charge()', '        return cost() + 1', '    end function', 'end class', '', 'class Box inherits Parcel', '    public function cost()', '        return getWeight() * 2', '    end function', 'end class', '', 'class Tube inherits Parcel', '    public function cost()', '        return 5 + super.cost()', '    end function', 'end class']
    A(IP, 1960, '2021 C1 Q9', 'polymorphism inside an inherited method: which cost() is called by charge() is the whole question',
      'Three classes are shown below. An array, item, holds three objects:\nitem[0] = new Parcel(4)\nitem[1] = new Box(4)\nitem[2] = new Tube(4)',
      ('a', 'State the value returned by charge() for each of the three objects.', S(3, 'item[0]: 4', 'item[1]: 9', 'item[2]: 9')),
      ('b', 'The method charge() is written only in Parcel. Explain why it gives a different result for a Box.', S(2, 'charge() is inherited by Box', 'when it calls cost(), the version that belongs to the class of the object is used, which is the one in Box')),
      ('c', 'Write an algorithm, in pseudo-code, that outputs the total cost() of all of the objects in item, and state how many lines would have to be changed if a new class, Envelope, were added.', S(3, 'loop through the array', 'add item[i].cost() to a total and output it after the loop', 'none: the correct version of cost() is chosen for each object')),
      ('d', 'State the name of this feature of object-oriented programming.', S(1, 'polymorphism')), code=number(poly))
    lib = ['set best = -1', 'for i = 0 to n - 1', '    if (room[i].isFree() = TRUE AND room[i].getBeds() >= needed) then', '        if (best = -1) then', '            set best = i', '        else if (room[i].getPrice() < room[best].getPrice()) then', '            set best = i', '        end if', '    end if', 'next i', 'if (best = -1) then', '    output "No room"', 'else', '    call room[best].book()', '    output room[best].getNumber()', 'end if']
    class Rm:
        def __init__(s, n, b, p, f): s.n, s.b, s.p, s.f = n, b, p, f
        def getNumber(s): return s.n
        def getBeds(s): return s.b
        def getPrice(s): return s.p
        def isFree(s): return s.f
        def book(s): s.f = False
    rm = [Rm(1, 2, 90, True), Rm(2, 3, 70, True), Rm(3, 2, 60, False), Rm(4, 1, 40, True)]
    def best(need):
        k = -1
        for i, r in enumerate(rm):
            if r.isFree() and r.getBeds() >= need and (k == -1 or r.getPrice() < rm[k].getPrice()): k = i
        if k == -1: return 'No room'
        rm[k].book(); return rm[k].getNumber()
    assert [best(2), best(2), best(2)] == [2, 1, 'No room']
    A(CO, 1950, '2024 C1 Q8', 'a search with a condition over an array of objects, where the data can be reached only through methods',
      'A hostel has a class Room with private attributes and these public methods: getNumber(), getBeds(), getPrice(), isFree(), which returns TRUE or FALSE, and book(), which marks the room as taken. The array room holds n Room objects.\nWrite an algorithm, in pseudo-code, that inputs the number of beds that are needed. It should book the cheapest free room that has enough beds and output its number, or output a message if there is no suitable room.',
      scheme=S(8, 'input the number of beds', 'initialise a variable for the best room so that "none found" can be recognised', 'loop through all n objects', 'test that the room is free and has enough beds, using the methods', 'compare the price with the best so far, using getPrice()', 'store the index (or the object) of the best room, with the first suitable room dealt with correctly', 'call book() once, for the best room only, after the loop', 'output the number of the room, or a message if there was none', '!Do not award the test mark if private attributes are used directly.'), expl='Model answer:\ninput needed\n' + '\n'.join(lib) + '\nAlternative solutions are acceptable if correct.')
    A(OO, 1940, '2021 C1 Q9', 'a design from a description: which class each attribute belongs to is judged, not only the vocabulary',
      'A leisure centre needs a program for its bookings. Every booking has a date, a start time and a customer. A court booking also has a court number and costs £12 an hour. A class booking also has the name of the instructor and costs £6. Every customer has a name, an email address and may be a member. Members pay half price for every booking.',
      ('a', 'Design a set of classes for the program. For each class, state its attributes, its main methods and any class from which it inherits.', S(7, 'a parent class, such as Booking, with date, start time and customer', 'a subclass CourtBooking that inherits from Booking and adds the court number and the number of hours', 'a subclass ClassBooking that inherits from Booking and adds the instructor', 'a separate class Customer, which is not a subclass, with name, email and member', 'Booking has a Customer object as an attribute', 'cost() is defined in the subclasses, with a different version in each', 'attributes are private and are reached through methods, such as isMember()')),
      ('b', 'The centre wants to change the discount for members from half price to a quarter off. Explain how your design makes this change easy to make.', S(2, 'the discount is applied in one method only, for example in Booking', 'so one line changes, and every kind of booking uses the new discount')))
    A(OO, 1960, '2026 C1 Q2', 'the 2026 comparison (37%) taken to a decision, with a program that already works',
      'A company has a procedural program for its three cash machines. It works well and has 20 000 lines. The company now wants to sell the program to other banks, which have many kinds of machine, screen and account. Half of the programmers want to rewrite it using an object-oriented language.\nDiscuss whether the program should be rewritten.' + SYN,
      scheme=essay(9, 'Both paradigms are described with correct terms, the needs of the new customers are used, and the cost and risk of a rewrite are weighed before a decision.',
        'a procedural program is a series of procedures that work on data, which is often shared', 'an object-oriented program is made of objects that hold both data and the methods that use it', 'encapsulation protects data such as balances, because it can be changed only by methods', 'in a large procedural program, a change to a shared structure can affect many procedures', 'a parent class, such as Account, can hold what all accounts share', 'inheritance lets a new kind of account or machine be added with little new code', 'polymorphism lets the same call work for every kind of machine', 'classes can be tested alone and used again in other programs', 'several programmers can work on different classes at the same time', 'the program that exists has been tested and is trusted, and a rewrite would bring new errors', 'rewriting 20 000 lines is slow and expensive, and the programmers may need training', 'object-oriented programs can use more memory and run a little more slowly', 'a compromise is to write the new parts as objects and to replace the old parts a little at a time'))
