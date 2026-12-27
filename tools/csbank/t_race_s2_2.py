"""Grade A*, second part, added on 27 December 2026 so that several S papers in a row can be sat on one topic. Stacks, queues, linked
lists, trees, hash tables, sorting and the law, and the Component 2 sub-topics that had no A* question. Listings and answers are run here."""
import itertools, math
import pseudo
from more import S, SYN, Set, essay
from runs import out, model, table, sp
from t_race_b1_2 import kit

def register(B):
    stacks(B); lists(B); trees(B); hashing(B); sorting(B); law(B); second(B)

def stacks(B):
    Q = kit(B, 'Stacks and queues', 'rs_stack'); K, U = 'Stacks', 'Queues'
    pu = ['declare procedure push(item)', '    set top = (top + 1) MOD size', '    set stack[top] = item', '    if (count < size) then', '        set count = count + 1', '    end if', 'end procedure']
    po = ['declare function pop()', '    if (count = 0) then', '        return "Nothing to undo"', '    end if', '    set item = stack[top]', '    set top = (top - 1 + size) MOD size', '    set count = count - 1', '    return item', 'end function']
    g = pseudo.run(pu + po, {'stack': [None] * 3, 'top': -1, 'count': 0, 'size': 3}, call='[push(x) for x in "ABCDE"]; R = [stack[:], top] + [pop() for _ in range(4)]', shared=('top', 'count'))
    assert g['R'] == [['D', 'E', 'C'], 1, 'E', 'D', 'C', 'Nothing to undo']
    Q(K, 1980, '2024 C1 Q4', 'a stack that must forget its oldest item, so the wrap-around of a circular queue has to be brought into it', 'A photo editor lets the user undo recent actions. The actions are held as a stack in the array stack, which has size elements, numbered from 0. When the stack is full, a new action must replace the oldest one, and no items may be moved. The global variable top holds the index of the newest action, and count holds the number of actions in the stack. At the start, top is -1 and count is 0.',
      ('a', 'size is 3. The actions A, B, C, D and E are pushed. State the contents of the array from index 0, and the values of top and count.', 2, 'D, E, C|top = 1 and count = 3'),
      ('b', 'Write a procedure, in pseudo-code, called push that adds an action.', 3, 'move top on by 1 with MOD size, so that it goes back to 0 after the last element|store the action in stack[top]|add 1 to count only when it is less than size'),
      ('c', 'Write a function, in pseudo-code, called pop that removes and returns the newest action, or returns "Nothing to undo" if there is none.', 4, 'test for count = 0 and return the message|store stack[top] before top is changed|move top back by 1, so that it goes from 0 to size - 1|take 1 from count and return the action'), expl=model(pu + po))
    t = ['set k = 0', 'set top = -1', 'for i = 1 to n', '    set top = top + 1', '    set stack[top] = i', '    while (top >= 0 AND stack[top] = want[k])', '        set top = top - 1', '        set k = k + 1', '    end while', 'next i', 'if (top = -1) then', '    output "Possible"', 'else', '    output "Not possible"', 'end if']
    run = lambda w: out(t, {'n': len(w), 'want': list(w), 'stack': [0] * len(w)})[0]
    assert run((2, 4, 3, 1)) == 'Possible' and [w for w in itertools.permutations((1, 2, 3)) if run(w) == 'Not possible'] == [(3, 1, 2)] and run((4, 1, 2, 3)) == 'Not possible'
    Q(K, 1960, '2024 C1 Q4', 'a stack inside two loops is traced, then the reason for the one impossible order has to be found', 'Railway wagons numbered 1 to n arrive in order. Each one is pushed onto a siding, which works as a stack. A wagon can leave only from the top. The array want holds the order in which the wagons should leave, starting at index 0. The algorithm below is run.',
      ('a', 'n is 4 and want holds 2, 4, 3, 1. State the contents of the stack, from bottom to top, each time that line 10 is reached, and the output.', 4, 'i = 1: 1|i = 2: 1, because wagon 2 has left|i = 3: 1, 3|i = 4: empty, and the output is "Possible"'),
      ('b', 'With three wagons there are six possible orders. State the only one that cannot be made, and explain why it is impossible.', 3, '3, 1, 2|wagon 3 can leave first only when 1 and 2 are both on the siding|2 is then above 1, so 2 must leave before 1'),
      ('c', 'A student says that the growth rate must be O(n²), because there is a loop inside a loop. Explain why it is O(n).', 2, 'each wagon is pushed once and can be popped only once|so line 7 is carried out at most n times in the whole of the algorithm'), code=t)
    ins = ['input newJob', 'input newPriority', 'if (n = size) then', '    output "Queue is full"', 'else', '    set i = n - 1', '    while (i >= 0 AND priority[i] < newPriority)', '        set job[i + 1] = job[i]', '        set priority[i + 1] = priority[i]', '        set i = i - 1', '    end while', '    set job[i + 1] = newJob', '    set priority[i + 1] = newPriority', '    set n = n + 1', 'end if']
    g = pseudo.run(ins, {'job': ['A', 'B', 'C', None, None], 'priority': [5, 3, 1, 0, 0], 'n': 3, 'size': 5}, ['D', 3])
    assert g['job'][:4] == ['A', 'B', 'D', 'C'] and g['priority'][:4] == [5, 3, 3, 1]
    assert pseudo.run(ins, {'job': ['A', None], 'priority': [5, 0], 'n': 1, 'size': 2}, ['Z', 9])['job'] == ['Z', 'A']
    Q(U, 1950, '2018 C1 Q10', 'an insertion into two arrays, where equal priorities must still leave in the order in which they came', 'A printer serves jobs in order of priority. Jobs with a higher priority number are printed first, and jobs with the same priority are printed in the order in which they arrived. The arrays job and priority each have size elements. They hold the n jobs that are waiting, with the next one to be printed at index 0.\nWrite an algorithm, in pseudo-code, that inputs the name and the priority of a new job and puts it in the correct place. The algorithm should output a message if there is no space.',
      ('', '', 9, 'input the name and the priority|test whether n is equal to size and output a message|start at the last job, n - 1 (or find the position from the front)|a loop that stops at the front of the queue|and that stops at a job whose priority is not less than the new one, so that equal priorities stay in order of arrival|move each job that passes this test up by one place|move its priority as well|store the new job and its priority in the space that is left|add 1 to n'), expl=model(ins))
    from collections import deque
    def ring(k):
        d = deque('ABCDE'); return {'enqueue': d.append, 'dequeue': d.popleft, 'remaining': 5, 'k': k}
    h = ['while (remaining > 1)', '    for i = 1 to k - 1', '        set x = dequeue()', '        call enqueue(x)', '    next i', '    output dequeue()', '    set remaining = remaining - 1', 'end while', 'output "Winner" , dequeue()']
    assert out(h, ring(3)) == ['C', 'A', 'E', 'B', ('Winner', 'D')] and out(h, ring(1)) == ['A', 'B', 'C', 'D', ('Winner', 'E')]
    Q(U, 1940, '2023 C1 Q5', 'a queue used as a circle of people: the contents must be tracked, not only the output', 'Five players, A, B, C, D and E, are held in a queue, with A at the front. The function dequeue() removes and returns the item at the front, and the procedure enqueue(x) adds x at the rear. The algorithm below is run with remaining = 5 and k = 3.',
      ('a', 'State the contents of the queue, from front to rear, when line 7 is reached for the first time and for the second time.', 2, 'D, E, A, B|B, D, E'),
      ('b', 'State the full output, in order.', 3, 'C then A|then E then B|then Winner D'),
      ('c', 'State the winner when k is 1.', 1, 'E'),
      ('d', 'Explain why a queue is more suitable than a stack for this game.', 2, 'players who are passed over must wait behind all of the others, which is what adding at the rear does|in a stack the player just added would be the next one removed, so the others would never be reached'), code=h)

def lists(B):
    Q = kit(B, 'Linked lists', 'rs_list'); L = 'Linked lists'
    def walk(e, s): 
        r = []
        while s != -1: r.append(e['data'][s]); s = e['next'][s]
        return r
    d = ['set p = start', 'while (p <> -1)', '    set q = next[p]', '    if (q <> -1 AND data[p] = data[q]) then', '        set next[p] = next[q]', '    else', '        set p = q', '    end if', 'end while']
    for v in itertools.product((1, 2, 3), repeat=4):
        v = sorted(v); g = pseudo.run(d, {'data': v, 'next': [1, 2, 3, -1], 'start': 0}); assert walk(g, 0) == sorted(set(v))
    pseudo.run(d, {'data': [], 'next': [], 'start': -1})
    Q(L, 1950, '2021 C1 Q3', 'the pointer moves on only when nothing was removed: the step that loses marks when three items are equal', 'A linked list of integers in ascending order is held in the arrays data and next. The variable start holds the index of the first item, and a pointer of -1 marks the end. Some values appear more than once, and may appear many times.',
      ('a', 'Write an algorithm, in pseudo-code, that changes the pointers so that each value is in the list only once.', 7, 'start at the item given by start|a loop that continues until the end of the list, and works for an empty list|find the item after the current one|test that there is a next item before its value is read|compare the two values|when they are equal, make the current item point to the item after the next one|move to the next item only when they are different'),
      ('b', 'Explain why the removed items still take up space in the arrays, and describe how the space could be used again.', 2, 'only the pointers have changed, so the values are still in the array data|add each removed item to a list of free locations, from which new items are taken'), expl=model(d))
    s = ['set startB = -1', 'set a = start', 'while (a <> -1)', '    set b = next[a]', '    if (b <> -1) then', '        set next[a] = next[b]', '        set next[b] = -1', '        if (startB = -1) then', '            set startB = b', '        else', '            set next[rearB] = b', '        end if', '        set rearB = b', '    end if', '    set a = next[a]', 'end while']
    for n in range(0, 8):
        g = pseudo.run(s, {'data': list(range(n)), 'next': list(range(1, n)) + [-1], 'start': 0 if n else -1})
        assert walk(g, 0 if n else -1) == list(range(0, n, 2)) and walk(g, g['startB']) == list(range(1, n, 2))
    Q(L, 1980, '2021 C1 Q3', 'four pointers change in one pass, and one of them is lost if the statements are in the wrong order', 'A linked list of players is held in the arrays data and next. The variable start holds the index of the first player and a pointer of -1 marks the end. The players must be divided into two teams by taking them in turn: the first, third, fifth and so on stay in this list, and the second, fourth, sixth and so on form a second list in the same order.\nWrite an algorithm, in pseudo-code, that does this by changing only the pointers. The variable startB should hold the index of the first player in the second list, or -1 if it is empty.',
      ('', '', 9, 'set startB to -1 and begin at start|a loop that continues until the end of the first list|store the index of the next player, b, before any pointer is changed|test whether there is a next player|make the current player point to the player after b|make b point to -1, as the last in the second list|set startB to b when the second list is empty|otherwise make the last player of the second list point to b, and keep a record of the last player|move to the next player of the first list'), expl=model(s))
    i = ['input item', 'set data[free] = item', 'set after = start', 'set before = -1', 'while (after <> -1 AND data[after] < item)', '    set before = after', '    set after = next[after]', 'end while', 'set next[free] = after', 'set prev[free] = before', 'if (before = -1) then', '    set start = free', 'else', '    set next[before] = free', 'end if', 'if (after <> -1) then', '    set prev[after] = free', 'end if']
    for x in (1, 5, 9):
        g = pseudo.run(i, {'data': [3, 7, 0], 'next': [1, -1, 0], 'prev': [-1, 0, 0], 'start': 0, 'free': 2}, [x]); w = walk(g, g['start'])
        assert w == sorted([3, 7, x]); p, b = g['start'], -1
        while p != -1: assert g['prev'][p] == b; b, p = p, g['next'][p]
    g = pseudo.run(i, {'data': [0], 'next': [0], 'prev': [0], 'start': -1, 'free': 0}, [4]); assert g['next'] == [-1] and g['start'] == 0
    Q(L, 1970, '2021 C1 Q3', 'two pointers for every item, with special cases at both ends of the list', 'A doubly linked list of integers in ascending order is held in the arrays data, next and prev. The variable start holds the index of the first item. A pointer of -1 shows that there is no item in that direction. The variable free holds the index of an unused location.\nWrite an algorithm, in pseudo-code, that inputs an integer and adds it to the list in the correct place. It must also work when the list is empty and when the new item becomes the first or the last.',
      ('', '', 9, 'input the integer and store it in data[free]|a loop that starts at the first item and stops at the end of the list|and stops at the first item that is not less than the new one|a record of the item before this position|set next[free] to the item after the new one|set prev[free] to the item before the new one|change start when the new item is the first, and otherwise next of the item before|change prev of the item after|but only when there is an item after the new one'), expl=model(i))
    a = ['set p = startA', 'set q = startB', 'set carry = 0', 'while (p <> -1 OR q <> -1 OR carry > 0)', '    set total = carry', '    if (p <> -1) then', '        set total = total + data[p]', '        set p = next[p]', '    end if', '    if (q <> -1) then', '        set total = total + data[q]', '        set q = next[q]', '    end if', '    output total MOD 10', '    set carry = total DIV 10', 'end while']
    def add(x, y):
        X, Y = [int(c) for c in str(x)[::-1]], [int(c) for c in str(y)[::-1]]; n = len(X)
        r = out(a, {'data': X + Y, 'next': list(range(1, n)) + [-1] + list(range(n + 1, n + len(Y))) + [-1], 'startA': 0, 'startB': n}); return int(''.join(map(str, r))[::-1])
    assert add(4785, 39) == 4824 and add(999, 1) == 1000 and add(7, 5) == 12
    Q(L, 1960, '2021 C1 Q3', 'two lists of different lengths and a carry that can outlast both of them', 'Whole numbers that are too long for an integer variable are held as linked lists, with one digit in each item and the units digit first. For example, 4785 is held as 5, 8, 7, 4. Two numbers are held in the same arrays, data and next. Their first items are at startA and startB, and a pointer of -1 marks the end.',
      ('a', 'Write an algorithm, in pseudo-code, that outputs the digits of the sum of the two numbers, with the units digit first. The numbers may have different lengths.', 7, 'begin at the first item of each list, with a carry of 0|a loop that continues while either list has digits left|and while there is still a carry|add the digit of each list only if that list has not ended|move to the next item of each list|output the total MOD 10|set the carry to the total DIV 10'),
      ('b', 'Explain why it is an advantage to hold the units digit first.', 1, 'addition begins with the units, and the pointers can be followed only from the first item to the last'),
      ('c', 'State one disadvantage of this way of storing numbers.', 1, 'each digit needs a pointer, so much more memory is used (or arithmetic is much slower than with an integer variable)'), expl=model(a))

def trees(B):
    Q = kit(B, 'Trees', 'rs_tree'); T, V = 'Binary trees', 'Tree traversals'
    def build(ks):
        t = {}
        for k in ks:
            if not t: t[k] = [None, None]; r = k; continue
            p = r
            while True:
                s = k > p
                if t[p][s] is None: t[p][s] = k; t[k] = [None, None]; break
                p = t[p][s]
        return t, r
    pre = [50, 30, 20, 40, 35, 70, 90, 80]; t, r = build(pre)
    def po(p): return [] if p is None else po(t[p][0]) + po(t[p][1]) + [p]
    def pr(p): return [] if p is None else [p] + pr(t[p][0]) + pr(t[p][1])
    assert pr(r) == pre and po(r) == [20, 35, 40, 30, 80, 90, 70, 50] and t[70] == [None, 90] and t[40] == [35, None] and t[30] == [20, 40] and t[90] == [80, None]
    Q(V, 1950, '2020 C1 Q7', 'the tree is rebuilt from one traversal, which works only because it is a search tree', 'A binary search tree, with smaller numbers on the left, was saved to a file by a pre-order traversal. The file contains 50, 30, 20, 40, 35, 70, 90, 80.',
      ('a', 'State the root of the tree, and explain how you know.', 1, '50, because a pre-order traversal visits the root first'),
      ('b', 'State the numbers in the left subtree of the root, and explain how they can be recognised in the file.', 2, '30, 20, 40 and 35|they are the numbers that are less than 50, and they come straight after the root'),
      ('c', 'State the left child and the right child of each of 30, 40 and 70. Write "none" if there is no child.', 3, '30: left 20, right 40|40: left 35, right none|70: left none, right 90'),
      ('d', 'State the output of a post-order traversal of this tree.', 2, '20, 35, 40, 30 for the left subtree|80, 90, 70 for the right subtree, and then 50'),
      ('e', 'Explain why the tree could not be rebuilt from a file that was saved by an in-order traversal.', 1, 'the file would only hold the numbers in ascending order, which is the same for every search tree with these numbers'))
    c = ['set top = -1', 'set p = root', 'while (p <> -1 OR top >= 0)', '    while (p <> -1)', '        set top = top + 1', '        set stack[top] = p', '        set p = left[p]', '    end while', '    set p = stack[top]', '    set top = top - 1', '    output data[p]', '    set p = right[p]', 'end while']
    D, Lf, Rt = [40, 20, 60, 10, 30, 50], [1, 3, 5, -1, -1, -1], [2, 4, -1, -1, -1, -1]
    assert out(c, {'data': D, 'left': Lf, 'right': Rt, 'root': 0, 'stack': [0] * 6}) == [10, 20, 30, 40, 50, 60]
    st, p, log = [], 0, []
    while p != -1 or st:
        while p != -1: st.append(p); p = Lf[p]
        log.append(st[:]); p = Rt[st.pop()]
    assert log == [[0, 1, 3], [0, 1], [0, 4], [0], [2, 5], [2]]
    Q(V, 1980, '2020 C1 Q7', 'a traversal with no recursion: the stack that the computer normally hides is worked by hand', 'A binary tree is held in the arrays data, left and right, as shown in Figure 1. A value of -1 shows that there is no child. The root has index 0. The algorithm below is run.',
      ('a', 'State the contents of the stack, from bottom to top, each of the first four times that line 9 is reached.', 4, '0, 1, 3|0, 1|0, 4|0'),
      ('b', 'State the full output, and name the traversal.', 2, '10, 20, 30, 40, 50, 60|in-order'),
      ('c', 'Explain why a recursive version of this traversal does not need the array stack.', 1, 'each recursive call is stored on the call stack, which remembers the nodes to go back to'),
      ('d', 'Describe the shape of a tree with n nodes for which the stack needs n elements, and state the growth rate for the memory used in this case.', 2, 'every node has only a left child, so the tree is a single chain|O(n)'),
      diagram=table(['index', *range(6)], [['data'] + D, ['left'] + Lf, ['right'] + Rt], 'Figure 1'), code=c)
    def avg(ks):
        t, r = build(ks); d = {}
        def go(p, k):
            if p is not None: d[p] = k; go(t[p][0], k + 1); go(t[p][1], k + 1)
        go(r, 1); return sum(d.values()), max(d.values())
    assert avg([4, 2, 6, 1, 3, 5, 7]) == (17, 3) and avg(range(1, 8)) == (28, 7) and sum(k * 2 ** (k - 1) for k in range(1, 11)) == 9217
    Q(T, 1960, '2024 C1 Q9', 'the order of arrival decides the speed of the tree, shown first by calculation and then for a thousand items', 'The numbers 1 to 7 are added to an empty binary search tree. The number of comparisons needed to find a number is the same as its level, and the root is on level 1.',
      ('a', 'State an order in which the numbers could be added to give the tree with the fewest levels.', 1, '4, 2, 6, 1, 3, 5, 7 (accept any order in which 4 is first, 2 is before 1 and 3, and 6 is before 5 and 7)'),
      ('b', 'Calculate the mean number of comparisons needed to find a number in this tree, and in the tree that is made when the numbers are added in ascending order.', 3, '(1 × 1 + 2 × 2 + 4 × 3) / 7 = 17 / 7|which is 2.43|(1 + 2 + 3 + 4 + 5 + 6 + 7) / 7 = 4'),
      ('c', 'A tree has 1023 different numbers. State the greatest number of comparisons in the best tree and in the worst tree, and explain the difference using Big O notation.', 3, '10 in the best tree, because 2¹⁰ - 1 = 1023|1023 in the worst tree|the best tree halves the numbers that are left at each level, which is O(log n), but the worst is a linear search, which is O(n)'),
      ('d', 'A file of names is already in alphabetical order. Suggest how it could be loaded into a search tree without making the worst tree.', 1, 'add the middle name first and then do the same for each half (or put the names into a random order first)'))
    b = ['declare procedure show(p, low, high)', '    if (p <> -1) then', '        if (data[p] > low) then', '            call show(left[p], low, high)', '        end if', '        if (data[p] >= low AND data[p] <= high) then', '            output data[p]', '        end if', '        if (data[p] < high) then', '            call show(right[p], low, high)', '        end if', '    end if', 'end procedure']
    for lo in range(0, 70, 5):
        for hi in range(lo, 70, 5): assert out(b + ['call show(0, %d, %d)' % (lo, hi)], {'data': D, 'left': Lf, 'right': Rt}) == [x for x in sorted(D) if lo <= x <= hi]
    Q(T, 1970, '2020 C1 Q7', 'a traversal that must refuse to enter subtrees which cannot hold an answer', 'A shop holds its prices in a binary search tree, in the arrays data, left and right, with smaller prices on the left. A value of -1 shows that there is no child. Every price is different.',
      ('a', 'Write a recursive procedure, in pseudo-code, that outputs every price from low to high, including both, in ascending order. Its parameters are the index of a node, low and high. It must not visit a subtree that cannot contain a price in the range.', 7, 'a procedure with the node, low and high as parameters|a base case for a node of -1|visit the left subtree before the node is output|but only when the price is greater than low|output the price when it is in the range, including low and high|visit the right subtree after the node|but only when the price is less than high'),
      ('b', 'Explain why a hash table would not be a good choice for this task, although it finds a single price more quickly.', 2, 'the prices in a hash table are in no useful order, so neighbours in price are not near each other|so every location would have to be examined, and the results would then have to be sorted'), expl=model(b))

def hashing(B):
    Q = kit(B, 'Hash tables', 'rs_hash'); C, H = 'Hashing calculations', 'Hashing and collisions'
    ks = [15, 26, 37, 4, 48]
    def place(m):
        t, n = {}, []
        for k in ks:
            i, c = k % m, 1
            while i in t: i = (i + 1) % m; c += 1
            t[i] = k; n.append(c)
        return t, n
    assert place(11) == ({4: 15, 5: 26, 6: 37, 7: 4, 8: 48}, [1, 2, 3, 4, 5]) and place(13) == ({2: 15, 0: 26, 11: 37, 4: 4, 9: 48}, [1] * 5)
    Q(C, 1940, '2023 C2 Q11', 'the same keys in two tables: the size alone changes the search from linear to immediate', 'The keys 15, 26, 37, 4 and 48 are added, in this order, to a hash table with 11 locations, numbered 0 to 10. The hashing algorithm is: location = key MOD 11. If a location is in use, the next free location is used.',
      ('a', 'State the location of each key.', 2, '15 in location 4, 26 in 5 and 37 in 6|4 in location 7 and 48 in 8'),
      ('b', 'Calculate the mean number of locations that are examined to find a key in the table.', 2, '(1 + 2 + 3 + 4 + 5) / 5|3'),
      ('c', 'The table is replaced by one with 13 locations, using key MOD 13. State the location of each key and the new mean.', 3, '15 in location 2, 26 in 0 and 37 in 11|4 in location 4 and 48 in 9|1'),
      ('d', 'Explain why the first table performed so badly, although fewer than half of its locations were in use.', 2, 'the keys differ by multiples of 11 (each leaves a remainder of 4), so all of them hash to the same location|each new key must then pass all of the earlier ones, so the search is a linear search'))
    m = .75 + .2 * 2 + .05 * 3; assert abs(m - 1.3) < 1e-9 and abs(m * 8 - 10.4) < 1e-9 and round(3000 * m * 8 / 1000, 1) == 31.2 and 40000 // 8 == 5000 and 2 ** 12 < 5000 < 2 ** 13
    Q(C, 1960, '2023 C2 Q11', 'percentages, block reads and a second file organisation are combined to decide whether maintenance is worth it', 'A file of 40 000 records is held on a hard disk with 8 records in each block. Hashing gives the block of each record, and a full block has a pointer to an overflow block, which may point to another. Reading one block takes 8 ms.\n75% of the records are found in the first block that is read, 20% in the second and 5% in the third.',
      ('a', 'Calculate the mean number of blocks that are read to find a record, and the mean time.', 3, '0.75 × 1 + 0.2 × 2 + 0.05 × 3|1.3 blocks|10.4 ms'),
      ('b', 'Calculate the time saved in finding 3000 records if the file is reorganised so that every record is in the first block.', 2, '3000 × 10.4 ms = 31.2 s before and 3000 × 8 ms = 24 s after|7.2 s'),
      ('c', 'The same records could be held in order in 5000 blocks and found by a binary search. Calculate the greatest time to find a record.', 2, '13 blocks are read, because 2¹³ is the first power of 2 greater than 5000|13 × 8 = 104 ms'),
      ('d', 'State one task for which the ordered file is the better choice, with a reason.', 1, 'processing (or printing) all of the records in order, because neighbouring records are in the same block and no sort is needed'))
    f = ['declare function hash(text, length)', '    set total = 0', '    for i = 0 to length - 1', '        set total = (total * 31 + code(text[i])) MOD 101', '    next i', '    return total', 'end function']
    cd = lambda ch: ord(ch) - 64
    env = {'code': cd}
    assert out(f + ['output hash(w, 3) , hash(v, 3)'], {**env, 'w': 'CAB', 'v': 'BAC'}) == [(88, 37)], out(f + ['output hash(w, 3) , hash(v, 3)'], {**env, 'w': 'CAB', 'v': 'BAC'})
    Q(C, 1970, '2023 C2 Q11', 'a hashing algorithm for words is worked, written and then defended against a simpler one', 'The records in a hash table with 101 locations have a word as the key. The function code(c) returns the position of the letter c in the alphabet, so code("A") is 1. The location of a word is calculated as follows. A total starts at 0. For each letter in turn, the total is multiplied by 31, the code of the letter is added, and the remainder after division by 101 becomes the new total.',
      ('a', 'Calculate the location of the word CAB. You must show your working.', 3, 'C gives 0 × 31 + 3 = 3|A gives 3 × 31 + 1 = 94|B gives 94 × 31 + 2 = 2916, and 2916 MOD 101 = 88'),
      ('b', 'Write a function, in pseudo-code, that returns the location of a word. The letters are in the array text, from index 0, and the number of letters is length.', 3, 'a function with the parameters, a total of 0 and a loop through every letter|multiply the total by 31 and add code(text[i])|use MOD 101 and return the total after the loop'),
      ('c', 'A programmer suggests adding the codes of the letters and using MOD 101. Give two reasons why this is a poorer hashing algorithm.', 2, 'words with the same letters in a different order, such as CAB and BAC, always collide|short words have small totals, so most of the keys go to a small part of the table'), expl=model(f))
    z = ['for i = 0 to size - 1', '    set table[i] = -1', 'next i', 'set repeated = -1', 'set i = 0', 'while (i < n AND repeated = -1)', '    set p = code[i] MOD size', '    while (table[p] <> -1 AND table[p] <> code[i])', '        set p = (p + 1) MOD size', '    end while', '    if (table[p] = code[i]) then', '        set repeated = code[i]', '    else', '        set table[p] = code[i]', '    end if', '    set i = i + 1', 'end while', 'output repeated']
    for v in itertools.product((3, 8, 13, 4, 7), repeat=4):
        w = next((x for i, x in enumerate(v) if x in v[:i]), -1); assert out(z, {'code': list(v), 'n': 4, 'size': 5, 'table': [0] * 5}) == [w]
    Q(H, 1970, '2018 C1 Q10', 'a hash table used as a memory of what has been seen, which changes a slow comparison of all pairs into one pass', 'The one-dimensional array code holds n ticket numbers, which are positive integers in no particular order. The first ticket number that has appeared before must be found. Comparing each number with all of the earlier ones is too slow.',
      ('a', 'Write an algorithm, in pseudo-code, that outputs the first ticket number that has appeared before, or -1 if there is none. It must use a hash table held in the array table, which has size elements, where size is greater than n. Collisions should be dealt with by using the next free location.', 7, 'set every element of table to a value that means empty, such as -1|a loop through the ticket numbers|calculate the location with MOD size|a loop that moves on while the location holds a different number|moving on with MOD size, so that it continues from the start of the table|when the location holds the same number, output it and stop|otherwise store the number in the empty location, and output -1 if the end of the array is reached'),
      ('b', 'Compare the growth rate for the time performance of your algorithm with that of the slow method, using Big O notation.', 2, 'O(n), if there are few collisions|O(n²) for comparing each number with all of the earlier ones'), expl=model(z))
    assert 1200 / 400 == 3 and 400 * 4 + 1200 * 54 == 66400 and 1600 * 4 + 1200 * 54 == 71200 and round(4800 / 66400 * 100, 1) == 7.2
    Q(C, 1950, '2023 C2 Q11', 'chaining costed in comparisons and in bytes, to see what a larger table really buys', 'A hash table deals with collisions by chaining. It has 400 locations, and each holds a 4 byte pointer to a linked list of the records with that location. There are 1200 records, spread evenly. Each record takes 50 bytes and has a 4 byte pointer to the next one.',
      ('a', 'Calculate the length of each list, and the mean number of records examined to find a record that is in the table.', 2, '1200 / 400 = 3|(1 + 2 + 3) / 3 = 2'),
      ('b', 'Calculate the total memory used.', 2, '400 × 4 + 1200 × 54|66 400 bytes'),
      ('c', 'The number of locations is increased to 1600. Calculate the percentage increase in the memory used.', 2, '1200 more pointers take 4800 bytes|4800 / 66 400 = 7.2%'),
      ('d', 'Explain whether the change in part (c) is worth making.', 2, 'yes, because there is now less than one record for each location, so most records are found at the first attempt|about half of the time is saved for only a small amount of extra memory'))

def sorting(B):
    Q = kit(B, 'Sorting algorithms', 'rs_sort'); R, A = 'Sort traces', 'Algorithm theory'
    c = ['set low = 0', 'set high = n - 1', 'repeat', '    set swapped = FALSE', '    for i = low to high - 1', '        if (list[i] > list[i + 1]) then', '            call swap(i, i + 1)', '            set swapped = TRUE', '        end if', '    next i', '    set high = high - 1', '    for i = high to low + 1 step -1', '        if (list[i - 1] > list[i]) then', '            call swap(i - 1, i)', '            set swapped = TRUE', '        end if', '    next i', '    set low = low + 1', 'until (swapped = FALSE OR low >= high)']
    def cock(l):
        l = list(l); cnt = []
        def swap(i, j): l[i], l[j] = l[j], l[i]; cnt.append(1)
        out(c, {'list': l, 'n': len(l), 'swap': swap}); return l, len(cnt)
    for v in itertools.permutations(range(5)): assert cock(v)[0] == sorted(v)
    l = [4, 7, 2, 9, 5, 1]; st = []; lo, hi = 0, 5
    for _ in range(2):
        for i in range(lo, hi):
            if l[i] > l[i + 1]: l[i], l[i + 1] = l[i + 1], l[i]
        hi -= 1; st.append(l[:])
        for i in range(hi, lo, -1):
            if l[i - 1] > l[i]: l[i - 1], l[i] = l[i], l[i - 1]
        lo += 1; st.append(l[:])
    assert st == [[4, 2, 7, 5, 1, 9], [1, 4, 2, 7, 5, 9], [1, 2, 4, 5, 7, 9], [1, 2, 4, 5, 7, 9]] and cock([2, 3, 4, 5, 6, 1]) == ([1, 2, 3, 4, 5, 6], 5)
    Q(R, 1940, '2023 C1 Q5', 'a familiar sort changed so that it works in both directions; the benefit shows only for one kind of list', 'The algorithm below sorts the array list, which has n elements. The procedure swap(i, j) exchanges the items in positions i and j.',
      ('a', 'The array holds 4, 7, 2, 9, 5, 1. State its contents each time that line 11 and line 18 are reached in the first pass of the outer loop, and when line 11 is reached in the second pass.', 3, 'line 11, first pass: 4, 2, 7, 5, 1, 9|line 18, first pass: 1, 4, 2, 7, 5, 9|line 11, second pass: 1, 2, 4, 5, 7, 9'),
      ('b', 'Explain why high is reduced by 1 and low is increased by 1 in each pass.', 2, 'the largest item that is left has reached its final place at the top, so it need not be examined again|the smallest item that is left has reached its final place at the bottom'),
      ('c', 'The array holds 2, 3, 4, 5, 6, 1. Explain why this algorithm is faster than an ordinary bubble sort for this array.', 2, 'an ordinary bubble sort moves the 1 only one place in each pass, so it needs five passes to reach the front|the backward loop moves it to the front in the first pass'),
      ('d', 'State the growth rate for the time performance in the worst case, using Big O notation.', 1, 'O(n²)'), code=c)
    L = [38, 27, 43, 3, 9, 82, 10]; M = []; w = 1; x = L[:]
    while w < len(x):
        x = [v for i in range(0, len(x), 2 * w) for v in sorted(x[i:i + 2 * w])]; M.append(x); w *= 2
    assert M == [[27, 38, 3, 43, 9, 82, 10], [3, 27, 38, 43, 9, 10, 82], [3, 9, 10, 27, 38, 43, 82]] and 2 ** 19 < 10 ** 6 < 2 ** 20
    Q(R, 1920, '2022 C1 Q8', 'a merge sort that starts from single items, with no recursion, and a list whose length is not a power of 2', 'A merge sort can be carried out without recursion. In the first pass, neighbouring items are merged into sorted groups of 2. In the second pass, neighbouring groups are merged into sorted groups of 4, and so on until there is one group. A group at the end may be shorter than the others.',
      ('a', 'Show the list 38, 27, 43, 3, 9, 82, 10 after each pass.', 3, '27, 38, 3, 43, 9, 82, 10|3, 27, 38, 43, 9, 10, 82|3, 9, 10, 27, 38, 43, 82'),
      ('b', 'State the pairs of items that are compared in the last pass, in order.', 2, '3 with 9, 27 with 9 and 27 with 10|27 with 82, 38 with 82 and 43 with 82'),
      ('c', 'Calculate the number of passes for a list of 1 000 000 items.', 1, '20, because 2²⁰ is the first power of 2 that is not less than 1 000 000'),
      ('d', 'Use your answers to explain why the growth rate for the time performance is O(n log n).', 2, 'each pass merges all n items, so it takes a time in proportion to n|the size of the groups doubles, so there are about log₂ n passes'))
    a, b, k = [3, 27, 38, 43], [9, 10, 82], []
    while a and b: k.append((a[0], b[0])); (a if a[0] <= b[0] else b).pop(0)
    assert k == [(3, 9), (27, 9), (27, 10), (27, 82), (38, 82), (43, 82)] and 48 * 2 * 1000 / 200 == 480
    Q(A, 1960, '2022 C1 Q8', 'the usual comparison of sorts fails when the data does not fit in memory, so the merging idea has to be reused', 'A bank must sort a file of 48 GB on a computer that has 8 GB of memory free for data. The data can be read from or written to the disk at 200 MB per second. Use 1 GB = 1000 MB.',
      ('a', 'Explain why a quicksort of the whole file in memory is not possible.', 1, 'all of the items must be in memory, and the file is six times larger than the memory'),
      ('b', 'The file is first divided into parts that fit in memory. Each part is sorted and written back to the disk. State the number of parts, and calculate the time taken by the reading and writing.', 3, '6 parts|48 GB is read and 48 GB is written, so 96 000 / 200|480 seconds (8 minutes)'),
      ('c', 'Describe how the sorted parts are combined into one sorted file, using only a small area of memory for each part.', 3, 'read the first few items of each part into memory|compare the first item left in each part, and write the smallest to the output file|when the items from one part have been used, read more from that part, until all of the parts are empty'),
      ('d', 'State the total time for reading and writing in the whole method. Explain why the speed of the processor has little effect.', 2, '960 seconds (16 minutes), because the file is read and written once more|nearly all of the time is spent waiting for the disk'))

def law(B):
    Q = kit(B, 'Legal and ethical issues', 'rs_law'); A = Set(B, 'Legal and ethical issues', 'rs_lawe').add; E = 'Ethics'
    Q('Legislation scenarios', 1930, '2023 C1 Q8', 'one story with two Acts, two guilty sides and a duty to report that most answers leave out', 'Rhys leaves his job at an estate agency. Two weeks later he finds that his username and password still work. From home, he copies the details of 3000 customers, deletes the file of house viewings, and sends the details to his new employer.',
      ('a', 'Describe the offences that Rhys has committed, naming the Acts.', 4, 'he used the system without permission, which is an offence under the Computer Misuse Act 1990, although the password worked|deleting the file is unauthorised modification of data, which is a more serious offence under the same Act|he obtained personal data without the consent of the agency, which is an offence under the Data Protection Act 2018|and passed it to another company'),
      ('b', 'Explain how the agency has also failed in its legal duties.', 2, 'the Data Protection Act 2018 requires personal data to be held securely|his account should have been closed on the day he left'),
      ('c', 'State what the agency must do when it discovers what has happened.', 2, 'report the breach to the Information Commissioner\'s Office, within 72 hours|tell the customers, if there is a high risk to them'),
      ('d', 'Explain why the new employer must not use the details.', 1, 'the customers have not agreed to it, so there is no lawful reason for it to process the data'))
    Q('Legislation', 1920, '2023 C1 Q8', 'four habits of a real website have to be matched to different principles, not to one general statement', 'An online shoe shop is checked by an adviser on data protection, who makes these notes.\n1. New customers must give their date of birth and their religion.\n2. The records of customers are never deleted.\n3. Addresses that were given for deliveries are sold to an advertising company.\n4. Staff share one password for the customer database.\nFor each note, state the principle of data protection that is broken and describe a change that would correct it.',
      ('', '', 8, 'note 1: only data that is needed for the purpose should be collected|ask only for what is needed to sell and deliver shoes|note 2: data should not be kept for longer than necessary|delete (or make anonymous) records after a stated time without an order|note 3: data must be used only for the purpose for which it was collected|do not sell the addresses unless each customer has clearly agreed to it|note 4: data must be kept secure|give each member of staff their own account, with access only to the data that the job needs'))
    A('Legislation and society', 1950, '2017 C1 Q11', 'a banded judgement about the law itself; naming Acts without testing them stays in the middle band', '"The laws that control the use of computers will always be out of date."\nDiscuss how far you agree with this statement. You should refer to legislation in your answer.' + SYN,
      scheme=essay(9, 'Particular Acts are tested against developments that came after them, points are made on both sides, and a justified judgement is reached.',
        'the Computer Misuse Act 1990 was passed before most people had access to the internet', 'its wording is general, about unauthorised access, so it still covers attacks that did not exist in 1990', 'it has been changed since then, for example to include denial of service attacks', 'the Data Protection Act 2018 replaced earlier Acts, which shows that laws can be brought up to date', 'Parliament takes years to pass an Act, but new technology can reach millions of people in months', 'the law is not clear about who is responsible when software that learns makes a harmful decision', 'the Copyright, Designs and Patents Act 1988 is difficult to apply to images and text produced by artificial intelligence', 'services operate from other countries, where the laws of the UK are difficult to enforce', 'laws that are too detailed would go out of date more quickly than laws based on principles', 'laws made too quickly may stop useful developments or be badly written', 'professional codes of conduct can be changed more quickly and can fill the gaps', 'the greater problem may be enforcement, because many attackers are never found'))
    A(E, 1940, '2023 C1 Q13', 'a decision about real people made from a pattern; both the help and the harm have to be weighed', 'A university has 20 000 students. New software predicts which of them are likely to leave their course. It uses their marks, how often they enter the library, the times at which they use the Wi-Fi and their home postcode. Tutors will contact the students on the list.\nDiscuss the ethical issues raised by the use of this software, and suggest how the university should use it.' + SYN,
      scheme=essay(9, 'The benefit to students is weighed against privacy and fairness, each kind of data is judged separately, and practical conditions are suggested.',
        'students who are in difficulty could be offered help before it is too late', 'tutors with many students may not notice these signs without help', 'the students gave this data for other purposes, such as using the Wi-Fi, and may not know how it is used', 'the times at which a person uses the Wi-Fi show where they are and when they sleep, which many would see as spying', 'using the postcode may treat students from poorer areas as likely to fail', 'software that has learnt from the past repeats any unfairness that was in the past', 'a wrong prediction could harm the confidence of a student or change how a tutor treats them', 'students who know that they are watched may change their behaviour, for example by avoiding support services', 'students should be told what is collected, and should be able to refuse', 'a person, not the software, should make every decision, and the reasons should be explained', 'only data that is clearly linked to study, such as marks, should be used', 'the results should be checked regularly to see whether they are accurate and fair to all groups'))
    A(E, 1950, '2023 C1 Q13', 'free speech against safety, with errors in both directions that must be compared', 'A social network receives 500 million messages a day. It uses software to find and delete messages that contain threats, hatred or false information. Some harmful messages are missed, and some harmless ones are deleted.\nDiscuss the ethical issues raised by this use of software, and the responsibilities of the people who design it.' + SYN,
      scheme=essay(9, 'Both kinds of error are considered, freedom of speech is weighed against protection from harm, and duties are given to particular people.',
        'no company could employ enough people to read 500 million messages, so software is the only practical way', 'people, and children in particular, are protected from threats and hatred', 'people who check messages are harmed by reading them, and software reduces this', 'software does not understand jokes, quotations or local expressions, so harmless messages are deleted', 'deleting a true message limits freedom of speech, and may affect some groups more than others', 'even 1% of errors would affect 5 million messages a day', 'a private company decides what is true, which gives it great power over public debate', 'the company makes money from messages that cause strong feelings, so its aims are not neutral', 'users should be told why a message was deleted and be able to ask a person to look at it again', 'designers should test the software on the language of many different groups before it is used', 'designers should publish the rules and the number of errors, so that others can judge them', 'professional codes of conduct require designers to consider the public good and not only the wishes of the company'))

def second(B):
    D = 'Data representation'; Q = kit(B, D, 'rs_rep')
    w = 0xB002; bits = format(w, '016b'); assert bits == '1011000000000010' and w == 45058 and w - 65536 == -20478
    man = (int(bits[:10], 2) - 1024) / 512; ex = int(bits[10:], 2); assert man == -.625 and ex == 2 and man * 2 ** ex == -2.5
    lim = ((2 ** 9 - 1) / 512) * 2 ** 31; assert lim > 32767
    Q('Number representation blocks', 1930, '2023 C2 Q2', 'the same sixteen bits read in three ways, then the reason why the pattern alone means nothing', 'A 16 bit word in main memory contains B002₁₆.',
      ('a', 'Write the word in binary.', 1, '1011 0000 0000 0010'),
      ('b', 'Calculate the denary value of the word when it is (i) an unsigned integer and (ii) a two\'s complement integer.', 3, '45058|45058 - 65536 (or invert the bits and add 1)|-20478'),
      ('c', 'Calculate its denary value when it is a real number with a 10 bit mantissa followed by a 6 bit exponent, both in two\'s complement form. The binary point is after the first bit of the mantissa.', 3, 'the mantissa 1.011000000 is -0.625|the exponent 000010 is 2|-0.625 × 2² = -2.5'),
      ('d', 'Explain how the computer knows which of these values is meant.', 1, 'the word itself does not show it; the program treats it as the data type that was declared (or the instruction used decides)'),
      ('e', 'State one advantage of the real number form over the 16 bit integers.', 1, 'it can hold fractions (or much larger numbers)'))
    v = 0b10110010; assert v & 0b11011111 == 0b10010010 and v | 0b00001001 == 0b10111011 and v ^ 0b11110000 == 0b01000010 and v >> 4 == 0b1011 and v & 0b00000010
    f8 = lambda x: format(x, '08b')
    Q('Masking and logical operations', 1920, '2024 C2 Q3', 'a mask and an operation must be chosen for five different aims; one memorised example does not cover them', 'The state of eight lamps is held in an 8 bit register. Bit 7 is on the left and bit 0 is on the right. A lamp is on when its bit is 1. The register holds 10110010.',
      ('a', 'State the operation and the mask that turn lamp 5 off and leave the others unchanged, and give the result.', 2, 'AND with 11011111|10010010'),
      ('b', 'Starting again from 10110010, state the operation and the mask that turn lamps 0 and 3 on, and give the result.', 2, 'OR with 00001001|10111011'),
      ('c', 'Starting again from 10110010, state the operation and the mask that change the state of lamps 4 to 7, and give the result.', 2, 'XOR with 11110000|01000010'),
      ('d', 'Describe how a program can find out whether lamp 1 is on.', 2, 'AND the register with 00000010|the lamp is on if the result is not 0'),
      ('e', 'Lamps 4 to 7 should be moved into bits 0 to 3, with 0 in bits 4 to 7. Explain why a logical shift right of four places should be used and not an arithmetic shift.', 1, 'an arithmetic shift copies the sign bit, 1, into bits 4 to 7 and would give 11111011'))
    assert v - 256 >> 4 & 255 == 0b11111011
    assert format(-25 & 255, '08b') == '11100111' and format(-25 & 65535, '016b') == '1111111111100111' and format(300, '016b') == '0000000100101100' and format(275, '016b') == '0000000100010011' and (300 - 25) == 275 and 200 - 256 == -56
    Q("Two's complement and shifts", 1950, '2023 C2 Q2', 'numbers of two different lengths are added, which works only if the sign is extended correctly', 'To save space, a data logger stores its first reading as a 16 bit two\'s complement integer. Each later reading is stored as the change from the one before, as an 8 bit two\'s complement integer. The first reading is 0000 0001 0010 1100 and the first change is 1110 0111.',
      ('a', 'Convert the first reading and the first change into denary.', 2, '300|-25'),
      ('b', 'Before the two are added, the change must be written in 16 bits. State the 16 bit pattern, and explain how it is made from the 8 bit pattern.', 2, '1111 1111 1110 0111|the sign bit, 1, is copied into all of the new places on the left'),
      ('c', 'Add the two 16 bit numbers in binary, showing the result.', 2, '1 0000 0001 0001 0011 with the carry shown|the carry out of the 16 bits is ignored, leaving 0000 0001 0001 0011 (275)'),
      ('d', 'One reading is 200 higher than the one before. Explain the error that this causes in every later reading.', 2, '200 is greater than 127, so it is stored as 1100 1000, which means -56|each later reading is found by adding to this one, so they are all 256 too low'))
    assert 640 * 3 // 8 == 240 and 640 // 32 == 20 and round(8 / 3, 2) == 2.67
    Q('Compression', 1940, '2022 C2 Q3', 'a run-length code is tested at its best, at its worst and at the point where it stops being worth using', 'An image uses 8 colours and each row has 640 pixels. Without compression, each pixel is stored in 3 bits. To compress a row, each run of pixels of the same colour is stored in one byte: 3 bits for the colour and 5 bits for the length of the run, from 1 to 32. A longer run uses more than one byte.',
      ('a', 'Calculate the size of a row, in bytes, (i) without compression, (ii) when it is compressed and has only one colour, and (iii) when it is compressed and every pixel is different from the one before.', 3, '640 × 3 / 8 = 240 bytes|640 / 32 = 20 bytes|640 bytes'),
      ('b', 'Calculate the mean length of a run for which compression makes no difference to the size.', 2, '240 bytes would hold 240 runs, and 640 / 240 (or 8 / 3)|about 2.67 pixels'),
      ('c', 'Explain why this method is suitable for a cartoon but not for a photograph.', 2, 'a cartoon has large areas of one colour, so the runs are long|neighbouring pixels in a photograph differ slightly, so most runs would be very short'),
      ('d', 'Suggest a change to the method so that no row is ever much larger than it would be without compression.', 2, 'store the row without compression when that is smaller|with one extra bit (or byte) at the start of the row to show which form was used'))
    A = Set(B, D, 'rs_repe').add
    A('Representation theory', 1940, '2017 C2 Q12', 'a design decision for money, where the most familiar form for decimals is the wrong one', 'A programmer is designing the software for a bank. Amounts of money in pounds and pence, from 0.01 to 10 billion, must be stored, added and compared. The programmer is considering storing each amount as a floating point number, or as an integer number of pence.\nDiscuss the two methods and recommend the one that the bank should use.' + SYN,
      scheme=essay(9, 'The effect of rounding on real accounts is explained with an example, the size of the integer is calculated, and a justified recommendation is made.',
        'floating point can hold both very large and very small values in the same number of bits', 'an amount such as 0.10 cannot be stored exactly in binary, because its binary fraction never ends', 'the error in one amount is tiny, but it grows when millions of amounts are added', 'two amounts that should be equal may differ in the last bit, so tests for equality fail', 'a large balance uses up the bits of the mantissa, so adding 0.01 may have no effect', 'a bank must account for every penny, so any error is unacceptable to customers and auditors', 'whole numbers of pence are stored exactly, so addition and comparison are exact', '10 billion pounds is 1000 billion pence, which is too large for 32 bits', 'a 64 bit integer is large enough, and modern processors add it in one instruction', 'overflow must still be considered when very many amounts are added', 'calculating interest gives parts of a penny, so a clear rule for rounding is needed in either method', 'the decimal point has to be added when an amount is displayed, which is easy to do'))
    N = kit(B, 'Networks', 'rs_net')
    assert 2e6 * 5e6 == 10e12 and 2e6 / 400 == 5000 and 5000 * 5e6 == 25e9
    N('Internet and applications', 1930, '2021 C2 Q9', 'a calculation shows that the obvious design cannot work, and the better design has to follow from it', 'A broadcaster will stream a cup final live over the internet. It expects 2 million people to watch at the same time. Each viewer needs 5 Mbps.',
      ('a', 'Calculate the total bandwidth, in terabits per second, if every viewer is connected to one data centre. Use 1 Tb = 1 000 000 Mb.', 1, '2 000 000 × 5 = 10 000 000 Mbps = 10 Tbps'),
      ('b', 'The stream is instead copied once to each of 400 servers, which are placed in different cities. Calculate the bandwidth that each of these servers needs, in gigabits per second, if the viewers are shared equally.', 2, '2 000 000 / 400 = 5000 viewers for each server|5000 × 5 = 25 000 Mbps = 25 Gbps'),
      ('c', 'Explain two other advantages of using the 400 servers.', 2, 'the data travels a shorter distance through fewer routers, so there is less delay (latency)|if one server fails, its viewers can be moved to another'),
      ('d', 'Explain why a live match cannot be buffered as far ahead as a film, and the effect of this on a viewer with a poor connection.', 2, 'the pictures do not exist until they happen, so only a few seconds can be stored in advance|a short drop in the speed of the connection empties the buffer, so the picture stops or its quality falls'),
      ('e', 'Suggest how the software could prevent the picture from stopping when a connection becomes slower.', 1, 'change to a version of the stream with a lower bit rate'))
    Y = kit(B, 'Cyber security', 'rs_sec')
    assert round(26 ** 8 / 1e9) == 209 and round(62 ** 10 / 1e9 / 86400 / 365, 1) == 26.6
    Y('Protecting data', 1950, '2023 C2 Q9', 'the strength of a password is worked out, then three defences are compared by what each does to that number', 'A website stores a hash of each password, not the password itself. A thief steals the file of hashes. The thief\'s computer can calculate 1 000 000 000 (10⁹) hashes in a second.',
      ('a', 'Calculate the greatest time that is needed to try every password of 8 lower case letters, to the nearest second.', 2, '26⁸ = 208 827 064 576 passwords|divided by 10⁹ is 209 seconds'),
      ('b', 'Passwords of 10 characters that use lower case letters, capital letters and digits would take about 27 years. Explain why the number is so much greater.', 2, 'there are 62 possible characters, not 26, in each position|and each extra character multiplies the number of passwords by 62 (62¹⁰ in all)'),
      ('c', 'A random value, called a salt, is stored for each user and added to the password before it is hashed. Explain how this slows down the thief, although the thief also has the salts.', 3, 'two users with the same password have different hashes|a list of hashes of common passwords that was calculated in advance is useless|so each password in the file has to be attacked separately'),
      ('d', 'Explain why a website might deliberately choose a hashing algorithm that is slow.', 1, 'a tenth of a second is not noticed by a user who logs in once, but it makes trying billions of passwords impractical'),
      ('e', 'State one defence that protects an account even when the password is known.', 1, 'two factor authentication, such as a code sent to a phone'))
    assert 2e6 / 200 == 10000 and round(10000 / 3600, 1) == 2.8
    Y('Backups', 1930, '2023 C2 Q10', 'two targets for recovery rule out the usual nightly backup, so a plan has to be built from the numbers', 'A hospital has a database of 2 TB. After a failure, it must be working again within one hour, and no more than ten minutes of data may be lost. At present a full backup is made to a hard disk every night. Data can be copied from this disk at 200 MB per second. Use 1 TB = 1 000 000 MB.',
      ('a', 'Show that the present system does not meet either target.', 3, '2 000 000 / 200 = 10 000 seconds, which is about 2.8 hours|this is longer than one hour|a failure in the evening would lose nearly a day of data'),
      ('b', 'Describe a system that would meet both targets. Explain your answer.', 4, 'a second server in another building holds a complete copy of the database|which can take over at once, so nothing has to be copied back|every change is written to a transaction log|which is sent to the second server at least every ten minutes (or each change is sent as it is made)'),
      ('c', 'Explain why the hospital must still keep a backup that is not connected to the network.', 2, 'ransomware, or a mistake such as deleting a table, would be copied to the second server as well|a copy that is offline cannot be changed, so the data can be restored from it'))
    C = kit(B, 'Computer architecture', 'rs_arch')
    t = 40 * 4 / 8 * 86400 * 30 / 1e6; assert abs(t - 51.84) < 1e-9 and math.ceil(t / 8) == 7 and 40 * 4 / 8 == 20
    C('Hardware and storage', 1940, '2021 C2 Q1', 'the storage is calculated from bit rates and then matched to a device by the way it is used, not by its speed alone', 'A shopping centre has 40 security cameras. Each one produces video at 4 Mbps, all day and night. The recordings must be kept for 30 days and are then overwritten. They are watched only when there has been an incident.',
      ('a', 'Calculate the storage that is needed, in terabytes. Use 1 TB = 1 000 000 MB. You must show your working.', 3, '40 × 4 / 8 = 20 MB per second|20 × 86 400 × 30 = 51 840 000 MB|51.84 TB'),
      ('b', 'Hard disks of 8 TB are used. State the smallest number of disks that is needed, and explain why the centre should buy more than this.', 2, '7 disks|so that the recordings are not lost when a disk fails (or to have a copy of the data)'),
      ('c', 'Explain why hard disks are more suitable than solid state drives for this system.', 3, 'hard disks cost less for each terabyte, and a large amount is needed|the data is written continuously in order at only 20 MB per second, so the speed of a solid state drive is not needed|the memory cells of a solid state drive wear out when they are written to many times, and these disks are always being written to'),
      ('d', 'State one reason why magnetic tape would not be suitable.', 1, 'tape has only serial access, so finding the recording of an incident would be slow (or it cannot be written and searched at the same time)'))
