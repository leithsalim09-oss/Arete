"""Component 1: data structures, linked lists, procedures and graphs at every grade, added on 26 December 2026. These
topics had one grade only. The papers ask for a drawn list, a lifetime and a scope, or one shortest path; the
specification also asks for pointers in arrays, records, traversal algorithms, call by reference and choosing a
structure. Every listing and model algorithm is run, and every trace is worked out here."""
import heapq
from types import SimpleNamespace as Rec
import pseudo
from core import svg_graph
from more import S, Set, essay, SYN
from runs import out, model, number, table

def register(B):
    lists(B); structures(B); procedures(B); graphs(B)

def follow(nx, start, data=None):
    r, p = [], start
    while p != -1: r.append(p); p = nx[p]
    return [data[i] for i in r] if data else r

def lists(B):
    A0 = Set(B, 'Linked lists', 'lltop').add
    A = lambda *a, **k: A0('Linked lists', *a, **k)
    A(1640, '2023 C1 Q7', 'the 2023 comparison with an array, two sides developed',
      'A hospital keeps a waiting list for operations. Patients are often added in the middle of the list, because urgent cases are placed above less urgent ones. Patients are also removed from any position.',
      ('a', 'Explain two advantages of storing this waiting list in a linked list and not in an array.', S(4, 'adding or removing a patient changes only a few pointers', 'so the other patients do not have to be moved up or down', 'the size of the list does not have to be fixed at the start', 'so memory is not wasted and the list cannot become full while there is free memory')),
      ('b', 'Explain one disadvantage of using a linked list.', S(2, 'the 50th patient, for example, cannot be reached directly', 'the list has to be followed from the start, one node at a time', 'each node also stores a pointer', 'which takes up extra memory')))
    data, nx, st = ['Elm', 'Ash', 'Yew', 'Oak', 'Fir'], [4, 0, -1, 2, 3], 1
    order = follow(nx, st, data); assert order == ['Ash', 'Elm', 'Fir', 'Oak', 'Yew']
    f = table(['index', 'data', 'next'], [[i, data[i], nx[i]] for i in range(5)], 'Figure 1 (start = 1)')
    A(1620, '2021 C1 Q1', 'reading a list held in arrays: one pointer to follow at a time',
      'The names of some trees are stored in a linked list. The list is held in two one-dimensional arrays, data and next, as shown in Figure 1. The variable start holds the index of the first item.',
      ('a', 'List the names in the order in which they are linked.', S(2, 'the first item is Ash, because start is 1', ', '.join(order))),
      ('b', 'State the purpose of the value -1 in the array next.', S(1, 'it is a null pointer: it shows the end of the list')),
      ('c', 'State the number of items that are examined when the list is searched for Oak from the start.', S(1, '4')), diagram=f)
    A(1600, '2024 C1 Q1', 'describe the parts of a list, one mark each, as on the 2024 paper',
      'A sat nav stores the directions for a journey in a linked list.',
      ('a', 'Describe the two parts of each node in a linked list.', S(2, 'the data, for example one instruction such as "turn left"', 'a pointer to the next node')),
      ('b', 'State the purpose of the start pointer.', S(1, 'it shows where the first node is, so that the list can be found')),
      ('c', 'The driver misses a turning, and two new instructions must be placed after the current one. Describe how this is done without moving the other instructions.', S(3, 'the two instructions are stored in new nodes', 'the second new node is pointed at the node that used to come next', 'the current node is pointed at the first new node, which points at the second')))
    A(1660, '2023 C1 Q7', 'two pointers in place of one, with the reason for them found in the situation',
      'A photo viewer lets the user move forwards and backwards through the photos in an album. The photos are held in a doubly linked list, in which each node has two pointers.',
      ('a', 'State what each of the two pointers in a node is used for.', S(2, 'one points to the next node', 'the other points to the previous node')),
      ('b', 'Explain why a linked list with one pointer in each node would be less suitable for this program.', S(2, 'pointers can be followed in one direction only', 'so to go back one photo, the list would have to be followed again from the start')),
      ('c', 'A photo in the middle of the album is deleted. State how many pointers in other nodes must be changed, and which nodes they are in.', S(2, 'two pointers', 'the next pointer of the photo before it and the previous pointer of the photo after it')))

    # ordered insert, by hand and as an algorithm
    d2, n2, s2 = [12, 47, 30, 65], [2, 3, 1, -1], 0
    assert follow(n2, s2, d2) == [12, 30, 47, 65]
    f = table(['index', 'data', 'next'], [[i, d2[i], n2[i]] for i in range(4)] + [[4, '', ''], [5, '', '']], 'Figure 1 (start = 0, free = 4)')
    a, b = d2 + [40], n2 + [1]; b[2] = 4; assert follow(b, 0, a) == [12, 30, 40, 47, 65]
    a, b = a + [8], b + [0]; assert follow(b, 5, a) == [8, 12, 30, 40, 47, 65]
    A(1780, '2021 C1 Q1', 'the 2021 "add an item" in arrays, twice, the second time at the front, where a different variable changes',
      'A linked list of numbers in ascending order is held in two one-dimensional arrays, data and next, as shown in Figure 1. The variable start holds the index of the first item and free holds the index of the next unused element.',
      ('a', 'The number 40 is added to the list. State the values that are stored in data[4] and next[4], and the one other pointer that must be changed.', S(3, 'data[4] = 40', 'next[4] = 1, the index of 47', 'next[2] changes to 4, so that 30 points to 40')),
      ('b', 'The number 8 is then added. State every value that must be stored or changed.', S(3, 'data[5] = 8', 'next[5] = 0, the index of 12', 'start changes to 5')),
      ('c', 'Explain why the new item is always stored in the element shown by free and not in its correct place in the array.', S(2, 'no other items have to be moved', 'the order of the list is given by the pointers and not by the positions in the array')), diagram=f)
    def check_ins(seq):
        e = {'data': [None] * 9, 'next': [None] * 9, 'start': -1, 'free': 0}
        for v in seq: g = pseudo.run(ins, e, [v]); e = {k: g[k] for k in e}
        assert follow(e['next'], e['start'], e['data']) == sorted(seq), seq
    ins = ['input item', 'set data[free] = item', 'set last = -1', 'set p = start', 'while (p <> -1 AND data[p] < item)', '    set last = p', '    set p = next[p]', 'end while', 'set next[free] = p', 'if (last = -1) then', '    set start = free', 'else', '    set next[last] = free', 'end if', 'set free = free + 1']
    for seq in ([5], [30, 10, 20, 40, 5], [1, 2, 3], [3, 2, 1], [4, 9, 6, 6, 1]): check_ins(seq)
    A(1980, '2021 C1 Q1', 'the drawn "add an item" of 2021 written as a full algorithm with its special cases; a written algorithm is A*',
      'A linked list of integers in ascending order is held in two one-dimensional arrays, data and next. The variable start holds the index of the first item, or -1 if the list is empty. The next pointer of the last item is -1. The variable free holds the index of the next unused element. You can assume that there is a free element.\nWrite an algorithm, in pseudo-code, that inputs an integer and adds it to the list in the correct place.',
      scheme=S(9, 'input the integer and store it in data[free]', 'start a pointer at start', 'loop while the pointer is not -1', 'and while the data at the pointer is less than the new item', 'remember the previous position before the pointer moves on', 'move the pointer with p = next[p]', 'set next[free] to the item that will follow the new one', 'if there is no previous item, change start to free', 'otherwise change the next pointer of the previous item to free', 'add 1 to free (or update free) at the end'),
      expl=model(ins, '\nTest your own answer with three cases: an empty list, a number smaller than all of the others and a number larger than all of the others.'))
    dl = ['input item', 'set last = -1', 'set p = start', 'while (p <> -1 AND data[p] <> item)', '    set last = p', '    set p = next[p]', 'end while', 'if (p = -1) then', '    output "Not in the list"', 'else if (last = -1) then', '    set start = next[p]', 'else', '    set next[last] = next[p]', 'end if']
    # "else if" is one selection in board pseudocode
    for it, want in ((12, [30, 47, 65]), (47, [12, 30, 65]), (65, [12, 30, 47]), (99, [12, 30, 47, 65])):
        e = {'data': d2[:], 'next': n2[:], 'start': 0}; g = pseudo.run(dl, e, [it]); assert follow(g['next'], g['start'], d2) == want and (g['OUT'] != []) == (it == 99)
    A(1950, '2021 C1 Q1', 'the drawn "delete an item" of 2021 as an algorithm: first item, missing item and general case all have to work',
      'A linked list of integers is held in two one-dimensional arrays, data and next. The list is not in order. The variable start holds the index of the first item, or -1 if the list is empty. The next pointer of the last item is -1.\nWrite an algorithm, in pseudo-code, that inputs an integer and removes it from the list. A message should be output if it is not in the list. You can assume that no integer appears more than once.',
      scheme=S(8, 'input the integer', 'start a pointer at start', 'loop while the pointer is not -1 and the integer has not been found', 'remember the previous position', 'move the pointer with p = next[p]', 'output a message if the end of the list is reached', 'if the first item is removed, change start to next[p]', 'otherwise set the next pointer of the previous item to next[p]', '!The data itself does not have to be cleared. Do not award the last mark if items are moved in the array.'),
      expl=model(dl))
    cnt = ['set p = start', 'set c = 0', 'while (p <> -1)', '    if (data[p] > 20) then', '        set c = c + 1', '    end if', '    set p = next[p]', 'end while', 'output c']
    d3, n3, s3 = [25, 8, 31, 14, 20, 46], [4, 0, 5, 2, 3, -1], 1
    seq = follow(n3, s3, d3); assert seq == [8, 25, 20, 14, 31, 46] and out(cnt, {'data': d3, 'next': n3, 'start': s3}) == [3]
    f = table(['index', 'data', 'next'], [[i, d3[i], n3[i]] for i in range(6)], 'Figure 1 (start = 1)')
    A(1740, 'SAM C1 Q1', 'interpreting a traversal algorithm is on the specification and has to be done through the pointers',
      'A linked list is held in the arrays data and next, as shown in Figure 1. The variable start holds the index of the first item. The algorithm below uses the list.',
      ('a', 'State the values of p, in order, at the start of each pass through the loop.', S(2, 'the first three values are 1, 0, 4', 'then 3, 2, 5')),
      ('b', 'State the output of the algorithm and its purpose.', S(2, '3', 'it counts the items in the list that are greater than 20')),
      ('c', 'A student changes line 7 to: set p = p + 1. Explain why the algorithm is now wrong.', S(2, 'the items would be visited in the order of the array and not in the order of the list', 'the loop would not stop at the right place, because p would never become -1 (it would go past the end of the array)', 'items before index 1 in the array would be missed')), code=number(cnt), diagram=f)
    bad = ['set data[free] = item', 'set next[p] = free', 'set next[free] = next[p]']
    e = {'data': [3, 7, 9, 0], 'next': [1, 2, -1, 0], 'free': 3, 'p': 0, 'item': 5}; pseudo.run(bad, e); assert e['next'] == [3, 2, -1, 3]
    A(1840, '2023 C1 Q7', 'two correct statements in the wrong order: a fault to trace, explain and mend',
      'A linked list is held in the arrays data and next. The algorithm below should add item after the node at index p. The new node is stored at index free.\nThe list holds 3, 7, 9 at indexes 0, 1 and 2, in that order, and free is 3. The value 5 is to be added after 3, so p is 0.',
      ('a', 'State the contents of the array next, from index 0 to index 3, after the algorithm has been run.', S(2, 'next[0] = 3 and next[3] = 3', 'next[1] = 2 and next[2] = -1 have not changed')),
      ('b', 'Describe what happens when a program then tries to output the whole list.', S(2, 'it outputs 3 and then 5 again and again', 'because the new node points to itself, so the end of the list is never reached')),
      ('c', 'Explain the cause of the error and state how to correct it.', S(2, 'the pointer to 7 is overwritten before it has been copied', 'exchange lines 2 and 3, so that next[free] is set first')), code=number(bad))
    A(1820, '2024 C1 Q1', 'what happens to the space of deleted items; the free list is how pointers are really managed in an array',
      'A linked list of up to 6 items is held in two arrays, data and next. The elements that are not in use are joined together in a second linked list, called the free list. The variable start holds the index of the first item and free holds the index of the first unused element.\nAt this point start = 2 and free = 4. The array next holds, from index 0 to index 5: 3, -1, 0, 1, 5, -1',
      ('a', 'List the indexes in the list of items and the indexes in the free list, each in order.', S(2, 'items: 2, 0, 3, 1', 'free list: 4, 5')),
      ('b', 'The item at index 0 is deleted. Its element is put at the front of the free list. State the new values of next[2], next[0] and free.', S(3, 'next[2] = 3', 'next[0] = 4', 'free = 0')),
      ('c', 'Explain why the program needs a free list.', S(2, 'the elements of deleted items are spread through the array', 'without it their space could not be found and used again, so the array would become full too soon')))
    assert follow([3, -1, 0, 1, 5, -1], 2) == [2, 0, 3, 1] and follow([3, -1, 0, 1, 5, -1], 4) == [4, 5]
    A(1760, '2023 C1 Q7', 'a circular list, chosen because of the situation; the change to the last pointer and to the loop is the point',
      'In a board game, the players take turns in order, and after the last player the turn goes back to the first. The names of the players are held in a linked list.',
      ('a', 'Describe how the linked list could be changed so that a program can always find the next player by following one pointer.', S(1, 'the pointer of the last node points to the first node and is not null (a circular list)')),
      ('b', 'Explain why a loop that outputs every player can no longer stop when it finds a null pointer, and suggest a different way of ending the loop.', S(2, 'there is no null pointer, so the loop would never end', 'stop when the pointer is the same as the one at which the loop started')),
      ('c', 'Jo is followed by Kit, who is followed by Lin. Kit leaves the game. Describe the change to the list.', S(1, 'the pointer in Jo\'s node is changed to point to Lin')),
      ('d', 'State what must also be done if Kit was the player whose turn was next.', S(1, 'the variable that points to the next player must be changed to Lin')))
    A(1800, '2023 C1 Q7', 'the array and list comparison counted: the answer depends on what has to be done first',
      'A program stores 10 000 names in alphabetical order. The names could be stored in an array or in a linked list.',
      ('a', 'A new name belongs at the beginning. State the number of names that must be moved in the array, and the number of pointers that must be set or changed in the linked list.', S(2, 'array: all 10 000 names move', 'linked list: 2 (the pointer in the new node and the start pointer)')),
      ('b', 'State the greatest number of names that must be examined to find a name in the array using a binary search, and in the linked list.', S(2, 'array: 14, because 2^14 = 16 384 is more than 10 000', 'linked list: 10 000')),
      ('c', 'Explain why a binary search cannot be used on the linked list.', S(1, 'the middle item cannot be reached directly')),
      ('d', 'The names are searched thousands of times each day, but a new name is added only about once a month. State which structure should be used, giving a reason.', S(2, 'the array', 'the time saved on each search is far greater than the time lost when a name is added')))
    rv = ['set last = -1', 'set p = start', 'while (p <> -1)', '    set after = next[p]', '    set next[p] = last', '    set last = p', '    set p = after', 'end while', 'set start = last']
    n4 = [2, -1, 3, 1]; e = {'next': n4[:], 'start': 0}; g = pseudo.run(rv, e); assert follow(n4, 0) == [0, 2, 3, 1] and g['next'] == [-1, 3, 0, 2] and g['start'] == 1
    A(1970, 'SAM C1 Q1', 'the purpose of an unseen pointer algorithm has to be found from a trace; three pointers move together',
      'A linked list has four items. Its pointers are held in the array next, which contains 2, -1, 3, 1 from index 0 to index 3. The variable start is 0. The algorithm below is run.',
      ('a', 'Complete a trace to show the values of after, last and p at the end of each pass through the loop, and the value stored in the array next in that pass.', S(4, 'pass 1: after = 2, next[0] = -1, last = 0, p = 2', 'pass 2: after = 3, next[2] = 0, last = 2, p = 3', 'pass 3: after = 1, next[3] = 2, last = 3, p = 1', 'pass 4: after = -1, next[1] = 3, last = 1, p = -1')),
      ('b', 'State the final value of start and the purpose of the algorithm.', S(2, 'start = 1', 'it reverses the order of the list')),
      ('c', 'Explain why the variable after is needed.', S(2, 'next[p] is overwritten in line 5', 'so without a copy, the rest of the list could not be reached')), code=number(rv))
    enq = ['set data[free] = item', 'set next[free] = -1', 'if (front = -1) then', '    set front = free', 'else', '    set next[rear] = free', 'end if', 'set rear = free', 'set free = free + 1']
    deq = ['if (front = -1) then', '    output "Queue is empty"', 'else', '    output data[front]', '    set front = next[front]', '    if (front = -1) then', '        set rear = -1', '    end if', 'end if']
    e = {'data': [None] * 6, 'next': [None] * 6, 'front': -1, 'rear': -1, 'free': 0}; o = []
    for op in ('a', 'b', '-', '-', '-', 'c', '-'):
        g = pseudo.run(deq if op == '-' else enq, dict(e, item=op)); e = {k: g[k] for k in e}; o += [x[0] for x in g['OUT']]
    assert o == ['a', 'b', 'Queue is empty', 'c'] and e['rear'] == -1
    A(1950, '2018 C1 Q7', 'the add and remove pair of the papers, but for a queue held as a linked list with a pointer at each end',
      'A queue is held as a linked list, using the arrays data and next. The variables front and rear hold the indexes of the first and last items, and are both -1 when the queue is empty. The variable free holds the index of the next unused element.',
      ('a', 'Write an algorithm, in pseudo-code, to add the value item to the queue.', S(4, 'store item in data[free] and set next[free] to -1', 'if the queue is empty, set front to free', 'otherwise set next[rear] to free', 'set rear to free and then update free')),
      ('b', 'Write an algorithm, in pseudo-code, to remove an item from the queue and output it. A message should be output if the queue is empty.', S(4, 'test for an empty queue and output a message', 'output data[front]', 'set front to next[front]', 'set rear to -1 if the queue is now empty')),
      ('c', 'Explain one advantage of this method over a queue held in a single array with front and rear pointers that only move forwards.', S(1, 'the queue is limited only by the memory for its nodes, and does not need to wrap round or to be moved along when the end of the array is reached')),
      expl=model(enq + [''] + deq))
    mg = ['set tail = -1', 'while (a <> -1 AND b <> -1)', '    if (data[a] <= data[b]) then', '        set p = a', '        set a = next[a]', '    else', '        set p = b', '        set b = next[b]', '    end if', '    if (tail = -1) then', '        set start = p', '    else', '        set next[tail] = p', '    end if', '    set tail = p', 'end while', 'if (a <> -1) then', '    set next[tail] = a', 'else', '    set next[tail] = b', 'end if']
    dm = [4, 9, 15, 2, 9, 20, 31]; g = pseudo.run(mg, {'data': dm, 'next': [1, 2, -1, 4, 5, 6, -1], 'a': 0, 'b': 3}); assert follow(g['next'], g['start'], dm) == sorted(dm)
    A(1990, '2020 C1 Q7', 'the merge step of a merge sort done with pointers and no moving of data; the hardest list algorithm that the specification supports',
      'Two linked lists of integers, each in ascending order, are held in the same pair of arrays, data and next. The variable a holds the index of the first item of one list and b holds the index of the first item of the other. The next pointer of the last item in each list is -1. Neither list is empty.\nWrite an algorithm, in pseudo-code, that joins them into a single list in ascending order. The data must not be moved: only pointers should be changed. The variable start should hold the index of the first item of the new list.',
      scheme=S(8, 'loop while neither list has come to an end', 'compare data[a] with data[b]', 'choose the item with the smaller value', 'move the pointer of the list from which it was taken to its next item', 'set start for the first item chosen', 'for the others, set the next pointer of the last item in the new list', 'remember the new last item', 'after the loop, join the rest of the list that has not come to an end'),
      expl=model(mg))

def structures(B):
    A = Set(B, 'Data structures', 'dstop').add
    AR, RE, CH = 'Arrays', 'Records', 'Choosing a data structure'
    g = [[4, 0, 2], [7, 5, 1], [3, 8, 6], [2, 2, 9]]
    fig = table(['', '[ ,0]', '[ ,1]', '[ ,2]'], [['[%d, ]' % i] + g[i] for i in range(4)], 'goals')
    A(AR, 1580, '2022 C1 Q1', 'reading and changing single elements, the simplest use of a two-dimensional array',
      'The two-dimensional array goals holds the number of goals scored by four players in three matches, as shown in Figure 1. The first index is the player and the second is the match.',
      ('a', 'State the value of goals[2, 1].', S(1, '8')),
      ('b', 'State the element that holds the value 9.', S(1, 'goals[3, 2]')),
      ('c', 'Write a statement that adds 1 to the number of goals scored by player 0 in match 2.', S(1, 'set goals[0, 2] = goals[0, 2] + 1')),
      ('d', 'State the number of elements in the array.', S(1, '12')), diagram=fig)
    A(RE, 1600, '2022 C1 Q1', 'definition plus use; a record is named in the first line of the specification',
      'A dog rescue centre stores the name, the age in years, the weight in kilograms and whether or not the dog has been vaccinated, for each of its dogs.',
      ('a', 'Explain what is meant by a record and a field, using this example.', S(2, 'a record holds all of the data about one thing, such as one dog', 'a field is one item in the record, such as the weight')),
      ('b', 'State a suitable data type for each of the four fields.', S(4, 'name: string', 'age: integer', 'weight: real', 'vaccinated: Boolean')),
      ('c', 'State why the details of one dog could not be stored in a one-dimensional array.', S(1, 'all of the elements of an array have the same data type')))
    A(CH, 1620, '2020 C1 Q7', 'fixed against changing size, the reason that most choices rest on',
      'Data structures can be static or dynamic.',
      ('a', 'Explain the difference between a static and a dynamic data structure, giving an example of each.', S(4, 'the size of a static structure is fixed when the program is written (or starts)', 'an array', 'a dynamic structure can grow and shrink while the program is running', 'a linked list (or a tree)')),
      ('b', 'State which type is more suitable for the scores of a class of 30 pupils in one test, giving a reason.', S(2, 'static', 'the number of scores is known and does not change')))
    A(CH, 1600, '2017 C1 Q1', 'five short descriptions to name: recognition only',
      'Name the data structure that is described by each of the following.',
      ('a', 'Items are added at one end and removed from the other.', S(1, 'queue')),
      ('b', 'Each item has at most two items below it, reached by a left and a right pointer.', S(1, 'binary tree')),
      ('c', 'The last item to be added is the first to be removed.', S(1, 'stack')),
      ('d', 'The position of an item is calculated from its key.', S(1, 'hash table')),
      ('e', 'Each item holds a pointer to the item that comes after it.', S(1, 'linked list')))
    A(RE, 1660, 'SAM C1 Q1', 'parallel arrays against an array of records, with the reason that shows when the data is sorted',
      'A program stores the names and the times of 200 runners. One programmer uses two arrays, name and time, so that name[5] and time[5] belong to the same runner. Another uses one array of records, runner, with the fields name and time.',
      ('a', 'Write the statement that outputs the time of the runner at index 5 for the second method.', S(1, 'output runner[5].time')),
      ('b', 'The runners are sorted into order of time. Explain why a mistake is more likely with the first method.', S(2, 'every swap has to be made in both arrays', 'if one is forgotten, the names no longer match the times')),
      ('c', 'State one other advantage of the second method.', S(1, 'a new field can be added without another array, or all the data about one runner can be passed to a procedure as one item')))
    A(AR, 1640, 'SAM C1 Q1', 'the meaning of three dimensions, before any algorithm',
      'A chain of cinemas uses a three-dimensional array, seats[cinema, screen, showing], to hold the number of seats sold. There are 6 cinemas, 8 screens in each and 5 showings each day. All of the indexes start at 0.',
      ('a', 'State what is held in seats[2, 0, 4].', S(2, 'the seats sold at the third cinema', 'on its first screen for the fifth (last) showing of the day')),
      ('b', 'Calculate the number of elements in the array.', S(1, '6 x 8 x 5 = 240')),
      ('c', 'Only four of the cinemas have eight screens; the others have five. State one disadvantage of using this array.', S(1, 'memory is reserved for elements that are never used')))

    tr = ['for i = 0 to 2', '    set x = 0', '    for j = 0 to 3', '        set x = x + goals[j, i]', '    next j', '    output x', 'next i']
    o = out(tr, {'goals': g}); assert o == [16, 15, 18]
    A(AR, 1740, '2020 C1 Q5', 'which index moves fastest decides the meaning; the trace has to notice that it is columns and not rows',
      'The two-dimensional array goals holds the goals scored by four players in three matches, as shown in Figure 1. The first index is the player. The algorithm below is run.',
      ('a', 'State the output of the algorithm.', S(3, *[str(v) for v in o])),
      ('b', 'State what the output represents.', S(1, 'the total number of goals scored in each match')),
      ('c', 'Describe the changes needed so that the algorithm outputs the total for each player.', S(2, 'the outer loop goes through the 4 players and the inner loop through the 3 matches', 'the total is reset for each player and the element used has the player first: goals[i, j]')), code=number(tr), diagram=fig)
    dr = ['set best = -1', 'for i = 0 to 4', '    set dry = 0', '    for j = 0 to 6', '        if (rain[i, j] = 0) then', '            set dry = dry + 1', '        end if', '    next j', '    if (dry > best) then', '        set best = dry', '        set town = i', '    end if', 'next i', 'output name[town] , best']
    rn = [[0, 2, 3, 0, 0, 1, 4], [1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 5, 2, 1], [0, 0, 0, 4, 4, 4, 4], [3, 0, 0, 0, 0, 6, 6]]
    assert out(dr, {'rain': rn, 'name': list('VWXYZ')}) == [('X', 4)]
    A(AR, 1860, '2018 C1 Q10', 'a two-dimensional array, a parallel array and a best so far in one algorithm of moderate length',
      'The two-dimensional array rain holds the rainfall, in millimetres, in five towns on each of seven days. The first index is the town (0 to 4) and the second is the day (0 to 6). The one-dimensional array name holds the names of the towns in the same order.\nWrite an algorithm, in pseudo-code, that outputs the name of the town with the most dry days (days with no rain), and the number of dry days. If there is a tie, the first of these towns should be output.',
      scheme=S(8, 'initialise a variable for the best count to a value below 0 (or to the first town\'s count)', 'an outer loop for the towns, 0 to 4', 'reset the count of dry days for each town', 'an inner loop for the days, 0 to 6', 'test rain[town, day] = 0 and add 1 to the count', 'compare the count with the best after the inner loop, using > and not >=', 'store both the new best count and the index of the town', 'output name[index] and the count after both loops'), expl=model(dr))
    de = ['set i = 0', 'while (i < n AND name[i] <> target)', '    set i = i + 1', 'end while', 'if (i = n) then', '    output "Not found"', 'else', '    for k = i to n - 2', '        set name[k] = name[k + 1]', '    next k', '    set n = n - 1', 'end if']
    for t, w in (('b', list('acd')), ('d', list('abc')), ('a', list('bcd'))):
        a = list('abcd') + ['']; gg = pseudo.run(de, {'name': a, 'n': 4, 'target': t}); assert a[:gg['n']] == w and gg['n'] == 3
    assert out(de, {'name': list('abcd'), 'n': 4, 'target': 'z'}) == ['Not found']
    A(AR, 1880, '2022 C1 Q1', 'a deletion that closes the gap; the direction of the loop and its last index are where marks go',
      'The names of the n members of a chess team are held in the first n elements of a one-dimensional array called name. The names are in alphabetical order. Write an algorithm, in pseudo-code, that removes the member called target. The other names must stay in order with no gaps, and n must be updated. A suitable message should be output if the name is not found.',
      scheme=S(7, 'loop to search for target', 'stop at the end of the names (index n - 1)', 'output a message if it is not found', 'loop from the position of target', 'copy each later name one place to the left: name[k] = name[k + 1]', 'stop the loop at n - 2, so that the array is not read past its end', 'subtract 1 from n only when a name has been removed'), expl=model(de))
    si = ['set k = n - 1', 'while (k >= 0 AND score[k] < new)', '    set score[k + 1] = score[k]', '    set k = k - 1', 'end while', 'set score[k + 1] = new', 'set n = n + 1']
    for v in (95, 80, 50, 10): a = [90, 80, 70, 40, 0]; pseudo.run(si, {'score': a, 'n': 4, 'new': v}); assert a == sorted([90, 80, 70, 40, v], reverse=True)
    A(AR, 1820, '2023 C1 Q10', 'one step of an insertion sort used to keep a league table in order; three lines are missing',
      'A game keeps the n best scores in a one-dimensional array called score, in descending order. There is space for at least one more score. The algorithm below adds a new score in the correct place, but parts of three lines are missing.',
      ('a', 'Write out lines 2, 3 and 6 in full.', S(4, 'line 2: k >= 0', 'line 2: AND score[k] < new', 'line 3: set score[k + 1] = score[k]', 'line 6: set score[k + 1] = new')),
      ('b', 'Explain why the loop starts at the end of the array and not at the beginning.', S(2, 'each score is moved into the space after it, which is already empty', 'starting at the beginning would overwrite a score before it had been moved')),
      ('c', 'State which position the new score takes when it is equal to a score that is already there.', S(1, 'below (after) the equal score, because the loop stops when score[k] is not less than new')),
      code=number(['set k = n - 1', 'while ( ................................ )', '    set ................................', '    set k = k - 1', 'end while', 'set ................................', 'set n = n + 1']), expl='Completed algorithm:\n' + '\n'.join(si))
    st = [Rec(item='Tent', stock=3, reorder=5), Rec(item='Lamp', stock=9, reorder=4), Rec(item='Stove', stock=2, reorder=2), Rec(item='Rope', stock=0, reorder=6)]
    ro = ['set total = 0', 'for i = 0 to n - 1', '    if (product[i].stock < product[i].reorder) then', '        set need = 2 * product[i].reorder - product[i].stock', '        output product[i].item , need', '        set total = total + need', '    end if', 'next i', 'output total']
    assert out(ro, {'product': st, 'n': 4}) == [('Tent', 7), ('Rope', 12), 19]
    A(RE, 1840, '2024 C1 Q8', 'records with a calculation on two fields and a running total; the dot notation is new to most candidates',
      'A shop holds its stock in an array of n records called product. Each record has the fields item, stock (the number in stock) and reorder (the reorder level). When the number in stock falls below the reorder level, enough is ordered to bring the stock up to twice the reorder level.\nWrite an algorithm, in pseudo-code, that outputs the name of each item that must be ordered and the number to order, followed by the total number of items ordered.',
      scheme=S(7, 'initialise the total to 0', 'loop through all n records', 'refer to a field correctly, such as product[i].stock', 'compare stock with reorder using <', 'calculate 2 x reorder - stock', 'output the name and the number inside the selection and add the number to the total', 'output the total after the loop'), expl=model(ro))
    A(CH, 1790, '2020 C1 Q7', 'the 2020 "select and justify" with a rejected choice for each, so both structures must be understood',
      'A student has chosen data structures for an adventure game. For each one, explain why the choice is not the best and state a better one.',
      ('a', 'A stack holds the players who are waiting to join, so that they join in the order in which they arrived.', S(2, 'the last player to arrive would be the first to join', 'a queue')),
      ('b', 'A linked list holds the map, which is a grid of 100 by 100 squares. The program often needs to know what is in a square from its row and column.', S(2, 'the list must be followed from the start to reach a square', 'a two-dimensional array, in which any element can be reached directly')),
      ('c', 'A queue holds the rooms that the player has visited, so that the player can go back the way they came.', S(2, 'the first room visited would be returned and not the last', 'a stack')),
      ('d', 'An unsorted array holds 20 000 player names, and one must be found very quickly whenever a player logs in.', S(2, 'a linear search would have to examine up to 20 000 names', 'a hash table (accept a binary tree, or a sorted array with a binary search)')))
    fr = ['set free = 0', 'for r = 0 to 11', '    for w = 0 to 9', '        if (booked[night, r, w] = FALSE) then', '            set free = free + 1', '        end if', '    next w', 'next r', 'output free']
    class N:
        def __init__(s, f): s.f = f
        def __getitem__(s, i):
            class M:
                def __getitem__(_, k): return s.f(i, *k)
            return M()
    fn = lambda n, r, w: (n + r + w) % 3 == 0
    assert out(['input night'] + fr, {'booked': N(fn)}, [4]) == [sum(not fn(4, r, w) for r in range(12) for w in range(10))]
    full = ['set full = 0', 'for night = 0 to 6', '    set free = 0'] + ['    ' + l for l in fr[1:8]] + ['    if (free = 0) then', '        set full = full + 1', '    end if', 'next night', 'output full']
    assert out(full, {'booked': N(lambda n, r, w: n in (2, 5) or w > 0)}) == [2]
    A(AR, 1920, 'SAM C1 Q12', 'three nested loops with a count that must be reset at the right level; only the specimen goes to three dimensions',
      'A theatre has 12 rows of 10 seats and puts on a play on seven nights. The three-dimensional Boolean array booked[night, row, seat] shows which seats are booked. All of the indexes start at 0.\nWrite an algorithm, in pseudo-code, that outputs the number of nights on which every seat is booked.',
      scheme=S(8, 'initialise the number of full nights to 0', 'a loop for the 7 nights', 'reset a count (or a flag) inside this loop, for each night', 'a loop for the 12 rows', 'a loop for the 10 seats', 'test booked[night, row, seat] with the indexes in the correct order', 'after the two inner loops, test whether no seat was free and add 1 to the number of full nights', 'output the result after all of the loops'), expl=model(full))
    ro9 = ['for r = 0 to n - 1', '    for c = 0 to n - 1', '        set new[c, n - 1 - r] = image[r, c]', '    next c', 'next r']
    im = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]; nw = [[0] * 3 for _ in range(3)]; pseudo.run(ro9, {'image': im, 'new': nw, 'n': 3}); assert nw == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    A(AR, 1950, '2022 C1 Q6', 'the rule for the new position has to be discovered from an example and then programmed',
      'A square image has n rows and n columns. Its pixels are held in the two-dimensional array image. The image is to be turned through 90 degrees clockwise, and the result stored in a second array called new. Figure 1 shows an example for n = 3.',
      ('a', 'In the example, the value 2 is in image[0, 1]. State its position in new.', S(1, 'new[1, 2]')),
      ('b', 'State the row and the column of new in which image[r, c] is stored, for an image with n rows and n columns.', S(2, 'the row is c', 'the column is n - 1 - r')),
      ('c', 'Write an algorithm, in pseudo-code, to carry out the turn.', S(4, 'an outer loop through the rows, 0 to n - 1', 'an inner loop through the columns, 0 to n - 1', 'read from image[r, c]', 'store in new using the rule from part (b)')),
      ('d', 'State the growth rate of the time performance of your algorithm, using Big O notation, with a reason.', S(2, 'O(n²)', 'the statement in the inner loop is carried out n x n times')),
      diagram=table(['image', '', '', ' ', 'new', '', ''], [im[i] + [''] + nw[i] for i in range(3)]), expl=model(ro9))
    md = ['set best = 0', 'for v = 0 to 10', '    set count[v] = 0', 'next v', 'for i = 0 to n - 1', '    set m = mark[i]', '    set count[m] = count[m] + 1', 'next i', 'for v = 0 to 10', '    if (count[v] > best) then', '        set best = count[v]', '    end if', 'next v', 'for v = 0 to 10', '    if (count[v] = best) then', '        output v', '    end if', 'next v']
    assert out(md, {'mark': [3, 7, 7, 10, 3, 0], 'n': 6, 'count': [None] * 11}) == [3, 7]
    A(AR, 1950, '2024 C1 Q8', 'an array used as a set of counters, indexed by the data itself; ties mean that one pass for the maximum is not enough',
      'A one-dimensional integer array called mark holds the marks of n pupils in a quiz. Each mark is a whole number from 0 to 10.\nWrite an algorithm, in pseudo-code, that outputs the most common mark (the mode). If two or more marks are equally common, all of them should be output.',
      scheme=S(9, 'declare a second array of 11 counters', 'set all of the counters to 0', 'loop through the n marks', 'use the mark as the index of the counter', 'add 1 to that counter', 'loop through the 11 counters to find the largest', 'compare and update the largest correctly', 'loop through the counters again', 'output every mark whose counter is equal to the largest'), expl=model(md))
    sy = ['set same = TRUE', 'for r = 0 to n - 1', '    for c = 0 to r - 1', '        if (cost[r, c] <> cost[c, r]) then', '            set same = FALSE', '        end if', '    next c', 'next r', 'output same']
    assert out(sy, {'cost': [[0, 3, 5], [3, 0, 2], [5, 2, 0]], 'n': 3}) == [True] and out(sy, {'cost': [[0, 3, 5], [3, 0, 2], [5, 9, 0]], 'n': 3}) == [False]
    A(AR, 1910, '2018 C1 Q6', 'only half of the array needs to be examined, which changes the inner loop and invites a Big O trap',
      'The two-dimensional array cost has n rows and n columns. The element cost[r, c] holds the cost of travelling from place r to place c. If every journey costs the same in both directions, then cost[r, c] is equal to cost[c, r] for every pair of places.\nThe algorithm below outputs TRUE when this is the case.',
      ('a', 'Explain why the inner loop stops at r - 1 and does not go on to n - 1.', S(2, 'each pair of places is compared once only', 'the elements with r = c do not need to be tested')),
      ('b', 'Calculate the number of comparisons made in line 4 when n is 5.', S(2, '0 + 1 + 2 + 3 + 4', '10')),
      ('c', 'A student says that the growth rate is O(n) because only part of the array is examined. Explain why this is wrong, and state the correct growth rate.', S(3, 'the number of comparisons is n(n - 1) / 2', 'which is dominated by the n² term, so halving it does not change the growth rate', 'O(n²)')),
      ('d', 'The algorithm goes on after it has found a difference. Describe a change that would make it stop.', S(2, 'use while loops in place of the for loops', 'with the extra condition that same is TRUE')), code=number(sy))
    dd = ['set k = 0', 'for i = 1 to n - 1', '    if (code[i] <> code[k]) then', '        set k = k + 1', '        set code[k] = code[i]', '    end if', 'next i', 'set n = k + 1']
    a = [2, 2, 5, 7, 7, 7, 9]; gg = pseudo.run(dd, {'code': a, 'n': 7}); assert a == [2, 5, 7, 9, 7, 7, 9] and gg['n'] == 4
    A(AR, 1930, 'SAM C1 Q11', 'two indexes that move at different speeds; the purpose has to be found by tracing and the leftovers explained',
      'The one-dimensional array code holds the n = 7 integers 2, 2, 5, 7, 7, 7, 9 in ascending order. The algorithm below is run.',
      ('a', 'State the contents of the whole array and the value of n after the algorithm has been run.', S(3, 'the first four elements are 2, 5, 7, 9', 'the last three are still 7, 7, 9', 'n = 4')),
      ('b', 'State the purpose of the algorithm.', S(1, 'it removes repeated values, leaving one of each')),
      ('c', 'Explain why the last three elements do not cause a problem.', S(1, 'n is now 4, so the program uses only the first four elements')),
      ('d', 'Explain why the algorithm would not work correctly if the array were not in order, giving an example.', S(2, 'each value is compared only with the last one that was kept', 'for example 2, 5, 2 would keep both of the 2s')), code=number(dd))

def procedures(B):
    A = Set(B, 'Procedural programming', 'prtop').add
    PL, PP = 'Parameters, lifetime and scope', 'Procedural programming'
    A(PP, 1640, '2018 C1 Q5', 'the 2018 four mark list, with an example wanted for each point',
      'A small company writes all of its programs in a procedural language.',
      ('a', 'Describe the main features of a procedural programming language.', S(3, 'the program is a series of instructions that say how a task is carried out, step by step', 'it uses sequence, selection and repetition', 'the instructions are divided into procedures and functions', 'data is held in variables and passed to procedures as parameters')),
      ('b', 'Explain two advantages of using a procedural language.', S(4, 'code can be used again', 'because a procedure is written once and called from many places', 'programs are easier to test', 'because each procedure can be tested on its own', 'the order of the steps is clear', 'so programs such as calculations are quick to write and to follow')))
    A(PP, 1600, '2022 C1 Q4', 'the difference between two everyday terms with an example of each',
      'Programs can contain procedures and functions.',
      ('a', 'Explain the difference between a procedure and a function.', S(2, 'a function returns a value to the statement that called it', 'a procedure carries out a task and does not have to return a value')),
      ('b', 'State whether each of the following should be a function or a procedure: (i) print a receipt, (ii) calculate the VAT on a price.', S(2, 'print a receipt: procedure', 'calculate the VAT: function')),
      ('c', 'Write a statement that calls a function named vat with the parameter price and stores the result in the variable tax.', S(1, 'set tax = vat(price)')))
    A(PL, 1660, '2019 C1 Q5', 'four terms, each defined and placed in one program',
      'Below is an algorithm.',
      ('a', 'Identify a global variable, a local variable and a parameter in the algorithm.', S(3, 'global variable: visits', 'local variable: t', 'parameter: age (accept price)')),
      ('b', 'Explain the difference between the scope of a global variable and the scope of a local variable.', S(2, 'a global variable can be used anywhere in the program', 'a local variable can be used only inside the subprogram in which it is declared')),
      ('c', 'Describe the lifetime of the local variable that you identified.', S(2, 'it is created when the function ticket is called', 'and it is destroyed when the function ends')),
      code=['declare visits as integer {global}', '', 'declare function ticket(age, price)', 'declare t as real', 'startfunction', '    set t = price', '    if (age < 16) then', '        set t = price / 2', '    end if', '    set visits = visits + 1', '    return t', 'endfunction'])
    # by value / by reference, worked in python
    def prog(ref):
        a, b = 10, 4
        def f(x, y):
            x += y; y *= 2; return x, y
        x, y = f(a, b)
        if 'x' in ref: a = x
        if 'y' in ref: b = y
        return a, b
    assert [prog(''), prog('x'), prog('xy')] == [(10, 4), (14, 4), (14, 8)]
    A(PL, 1770, '2019 C1 Q5', 'the 2019 definitions put to work: one program with three different sets of parameters',
      'Below is an algorithm. The output depends on how the parameters x and y are passed to the procedure.',
      ('a', 'State the output when both parameters are passed by value.', S(1, '10 and 4')),
      ('b', 'State the output when x is passed by reference and y is passed by value.', S(2, 'a is now 14', 'b is still 4')),
      ('c', 'State the output when both parameters are passed by reference.', S(1, '14 and 8')),
      ('d', 'Explain, in terms of memory, the difference between passing by value and passing by reference.', S(2, 'by value: a copy of the value is given to the procedure, so the original cannot change', 'by reference: the address of the variable is given, so the procedure works on the original')),
      code=['declare subprocedure change(x, y)', 'startproc', '    set x = x + y', '    set y = y * 2', 'endproc', '', 'declare subprocedure MainProg', 'declare a as integer', 'declare b as integer', 'startprog', '    set a = 10', '    set b = 4', '    call change(a, b)', '    output a , b', 'endprog'])
    A(PL, 1800, '2019 C1 Q5', 'the standard test of reference parameters: a swap that does nothing',
      'A program sorts an array. It uses the procedure below to exchange two values. When the program is run, the array is not changed.',
      ('a', 'Explain why the array is not changed, although every line of the procedure is correct.', S(3, 'the parameters are passed by value', 'the procedure exchanges its own copies of the two values', 'the copies are destroyed when the procedure ends')),
      ('b', 'State the change that should be made to the procedure.', S(1, 'pass both parameters by reference')),
      ('c', 'Explain the purpose of the variable temp.', S(2, 'it holds the first value while the second is copied over it', 'without it the first value would be lost and both would be the same')),
      ('d', 'Give one reason why programmers do not pass every parameter by reference.', S(1, 'a procedure could change a variable by mistake, and the error would be hard to find')),
      code=['declare subprocedure exchange(p by value, q by value)', 'declare temp as integer', 'startproc', '    set temp = p', '    set p = q', '    set q = temp', 'endproc'])
    sh = ['declare function test(n)', 'startfunction', '    set total = 1', '    for i = 1 to n', '        set total = total * 2', '    next i', '    return total', 'endfunction']
    assert out(sh, None, None, 'OUT.append((test(5),))') == [32]
    A(PL, 1790, '2022 C1 Q4', 'one name used for two variables; the 2022 report says scope is confused with lifetime (33%)',
      'In the algorithm below, a variable called total is declared in the function test and another is declared in the main program.',
      ('a', 'State the output of the main program.', S(2, '32 (the value returned by the function)', '50 (the main program\'s own total has not changed)')),
      ('b', 'Explain why the variable total in the main program does not change when the function is called.', S(2, 'the variable declared in the function is local to it', 'so it is a different variable, in a different place in memory, although it has the same name')),
      ('c', 'State what the output would have been if total had not been declared in the function, and had been declared once as a global variable.', S(2, '32', 'then 32, because the function would have changed the only variable called total')),
      ('d', 'State the scope and the lifetime of the variable i.', S(2, 'scope: it can be used only inside the function test', 'lifetime: from when test is called until it ends')),
      code=['declare function test(n)', 'declare total as integer', 'declare i as integer', 'startfunction', '    set total = 1', '    for i = 1 to n', '        set total = total * 2', '    next i', '    return total', 'endfunction', '', 'declare subprocedure MainProg', 'declare total as integer', 'startprog', '    set total = 50', '    output test(5)', '    output total', 'endprog'])
    ne = ['declare function f(x)', 'startfunction', '    return x * x', 'endfunction', 'declare function g(x)', 'startfunction', '    if (x > 10) then', '        return f(x - 10)', '    else', '        return f(x) + 1', '    end if', 'endfunction']
    r = out(ne, None, None, 'OUT.append((g(13),)); OUT.append((g(3),)); OUT.append((g(g(3)),))'); assert r == [9, 10, 101]
    A(PL, 1750, '2017 C1 Q6', 'functions that call functions: the value returned by one is the parameter of the next',
      'Below are two functions.',
      ('a', 'State the value returned by each of the following calls: (i) g(13), (ii) g(3), (iii) g(g(3)).', S(4, 'g(13) = f(3) = 9', 'g(3) = f(3) + 1 = 10', 'g(g(3)) = g(10)', '= f(10) + 1 = 101')),
      ('b', 'Both functions have a parameter called x. Explain why this does not cause a problem.', S(2, 'each parameter is local to its own function', 'so the x in f and the x in g are separate variables')), code=ne)
    A(PP, 1850, '2022 C1 Q9', 'repeated code turned into one procedure: choosing the parameters is the decision',
      'A program for a hotel contains the code below. The same six lines are repeated 40 times, with a different room name, price and number of nights each time.',
      ('a', 'Explain two problems with writing the program in this way.', S(4, 'the program is very long', 'so it takes longer to write and is harder to read', 'a change, such as a new rate of VAT, must be made in 40 places', 'so one could be missed, and the results would be inconsistent')),
      ('b', 'Write a procedure, in pseudo-code, that could replace the repeated lines.', S(4, 'a procedure with a suitable name', 'three parameters: the name of the room, the price and the number of nights', 'the cost and the VAT are calculated with the parameters, in local variables', 'the room and the total are output')),
      ('c', 'Write the statement that would replace the lines shown.', S(1, 'call the procedure with "Garden", 90 and 3 in the correct order')),
      code=['set cost = 90 * 3', 'set vat = cost * 0.2', 'set total = cost + vat', 'output "Room: Garden"', 'output "Nights: 3"', 'output "Total: " , total'],
      expl='Model answer:\ndeclare subprocedure bill(room, price, nights)\nstartproc\n    set cost = price * nights\n    set vat = cost * 0.2\n    output "Room: " , room\n    output "Nights: " , nights\n    output "Total: " , cost + vat\nendproc\n\ncall bill("Garden", 90, 3)')
    A(PL, 1810, '2019 C1 Q5', 'lifetime shown by a counter that never gets past 1; the fault is only explained by lifetime',
      'A programmer writes the procedure below to count how many times a button has been pressed. The procedure is called each time that the button is pressed. It always outputs 1.',
      ('a', 'Explain why the procedure always outputs 1.', S(3, 'count is a local variable', 'it is created and set to 0 each time that the procedure is called', 'and it is destroyed when the procedure ends, so the last value is not kept')),
      ('b', 'Describe two different ways of correcting the program.', S(4, 'declare count as a global variable', 'and set it to 0 once, outside the procedure', 'declare count in the main program and pass it as a parameter', 'by reference, so that the procedure changes the original')),
      ('c', 'State which of your two ways is the better one, giving a reason.', S(1, 'passing it as a parameter, because no other part of the program can change it by accident')),
      code=['declare subprocedure pressed()', 'declare count as integer', 'startproc', '    set count = 0', '    set count = count + 1', '    output count', 'endproc'])
    # a full program with a global, a value and a reference parameter
    G = {'credit': 20}
    def buy(price, qty, basket):
        cost = price * qty
        if cost <= G['credit']: G['credit'] -= cost; basket += qty
        price = 0
        return basket
    p, b, log = 3, 0, []
    b = buy(p, 4, b); log.append((p, b, G['credit'])); b = buy(p, 5, b); log.append((p, b, G['credit'])); b = buy(p, 2, b); log.append((p, b, G['credit']))
    assert log == [(3, 4, 8), (3, 4, 8), (3, 6, 2)]
    A(PL, 1930, '2022 C1 Q4', 'scope and lifetime scored 33% in 2022 as single definitions; here a global, a value and a reference parameter act together',
      'Below is a program with a global variable, credit. The parameter price is passed by value and the parameter basket is passed by reference.',
      ('a', 'State the three lines of output.', S(3, '3, 4, 8', '3, 4, 8 (the second call costs 15, which is more than the credit, so nothing changes)', '3, 6, 2')),
      ('b', 'Line 11 sets price to 0. Explain why this does not change the output.', S(2, 'price is passed by value', 'so only the procedure\'s copy is set to 0 and p is still 3')),
      ('c', 'Explain why the value of b changes although the name b is never used in the procedure.', S(2, 'basket is passed by reference', 'so basket and b refer to the same place in memory')),
      ('d', 'Explain why it would be better to pass credit as a parameter than to use a global variable.', S(2, 'any part of the program can change a global variable', 'so errors are hard to find, and the procedure cannot be used in another program without it')),
      code=number(['declare credit as integer {global}', '', 'declare subprocedure buy(price, qty, basket)', 'declare cost as integer', 'startproc', '    set cost = price * qty', '    if (cost <= credit) then', '        set credit = credit - cost', '        set basket = basket + qty', '    end if', '    set price = 0', 'endproc', '', 'declare subprocedure MainProg', 'startprog', '    set credit = 20', '    set p = 3', '    set b = 0', '    call buy(p, 4, b)', '    output p , b , credit', '    call buy(p, 5, b)', '    output p , b , credit', '    call buy(p, 2, b)', '    output p , b , credit', 'endprog']))
    pr = ['declare function isPrime(n)', 'startfunction', '    if (n < 2) then', '        return FALSE', '    end if', '    set d = 2', '    while (d * d <= n)', '        if (n MOD d = 0) then', '            return FALSE', '        end if', '        set d = d + 1', '    end while', '    return TRUE', 'endfunction', 'declare subprocedure MainProg()', 'startprog', '    input low', '    input high', '    set count = 0', '    for i = low to high', '        if (isPrime(i) = TRUE) then', '            output i', '            set count = count + 1', '        end if', '    next i', '    output count', 'endprog', 'start call MainProg()']
    assert out(pr, None, [1, 20]) == [2, 3, 5, 7, 11, 13, 17, 19, 8] and out(pr, None, [24, 28]) == [0]
    A(PP, 1970, '2018 C1 Q10', 'a complete program built from a function and a main procedure; the function has to be written and used',
      'A prime number is a whole number greater than 1 that can be divided exactly only by 1 and by itself.\nWrite a program, in pseudo-code, that contains:\n- a function that is given a whole number and returns TRUE if the number is prime and FALSE if it is not\n- a main procedure that inputs two whole numbers, outputs every prime number from the first to the second, and then outputs how many there are.',
      scheme=S(9, 'a function with one parameter', 'returns FALSE for numbers less than 2', 'a loop that tries each possible divisor, starting at 2', 'uses MOD to test whether the number can be divided exactly', 'returns FALSE when a divisor is found, and TRUE only after all of the divisors have been tried', 'the main procedure inputs the two numbers', 'a loop from the first to the second, including both', 'calls the function and uses the value returned in a selection', 'counts the primes, starting from 0, and outputs the count after the loop'), expl=model(pr, '\nIt is enough to try divisors up to the square root of the number, but a loop up to n - 1 is also correct.'))
    A(PL, 1950, 'SAM C1 Q5', 'three different faults, each a misunderstanding of scope, lifetime or passing; finding them needs all three ideas',
      'The program below should input the temperatures for 7 days and output the mean and the number of days on which the temperature was above the mean. It is translated without errors, but it does not work. In this language, a variable that has not been declared in a subprogram is treated as a new local variable with the value 0, and parameters are passed by value unless "by reference" is written.',
      ('a', 'Explain why the mean that is output is always 0.', S(2, 'mean is changed in the procedure findMean, where it is a parameter that is passed by value', 'so the variable in the main program keeps its first value, 0')),
      ('b', 'Explain why the function above always compares the temperatures with 0.', S(2, 'mean is not declared or passed as a parameter in the function above', 'so it is a new local variable with the value 0, and the main program\'s variable is out of scope')),
      ('c', 'State the changes that are needed to make the program work.', S(3, 'pass mean by reference in findMean (or change findMean to a function that returns the mean)', 'add mean as a parameter of the function above', 'and include it in the call: above(temp, mean)')),
      ('d', 'State why the array temp should not be declared separately in each subprogram.', S(1, 'each one would have its own empty array and not the temperatures that were input')),
      code=['declare subprocedure findMean(temp[], mean)', 'startproc', '    set total = 0', '    for i = 0 to 6', '        set total = total + temp[i]', '    next i', '    set mean = total / 7', 'endproc', '', 'declare function above(temp[])', 'startfunction', '    set count = 0', '    for i = 0 to 6', '        if (temp[i] > mean) then', '            set count = count + 1', '        end if', '    next i', '    return count', 'endfunction', '', 'declare subprocedure MainProg', 'startprog', '    set mean = 0', '    {input temp[0] to temp[6]}', '    call findMean(temp, mean)', '    output mean', '    output above(temp)', 'endprog'])
    A(PP, 1960, 'SAM C1 Q13', 'the specimen\'s synoptic essay shape (writing programs in modules) with a claim to test',
      'A team of eight programmers is about to write a large stock control program. The team leader wants the program to be written as many small procedures and functions, using parameters and local variables. A programmer says that this will only make the work take longer.\nDiscuss the team leader\'s approach.' + SYN,
      scheme=essay(12, 'The programmer\'s claim is answered, and modules are linked to teamwork, testing and maintenance.',
        'the problem is broken down into smaller parts (decomposition), which are easier to understand', 'different programmers can work on different modules at the same time', 'the interface of each module, its parameters and return value, must be agreed first', 'each module can be tested on its own, so errors are found sooner and more easily', 'the modules must then be tested together, because errors can appear where they meet', 'a module can be used again in the same program or in others', 'tested modules from a library save time and are reliable', 'local variables cannot be changed by other modules, so programmers do not need to know each other\'s variable names', 'passing by value protects the original data, and passing by reference is used only when a change is needed', 'maintenance is easier, because a change is made in one place', 'planning, documentation and agreeing interfaces do take time at the start', 'each call uses memory and a little time, which may matter in a real time system', 'version control is needed when several people change the same program', 'conclusion: for a large program and a team, the time saved in testing and maintenance is greater than the time lost at the start'))

def dijkstra(adj, s):
    dist, prev, h, done, order = {s: 0}, {}, [(0, s)], set(), []
    while h:
        d, u = heapq.heappop(h)
        if u in done: continue
        done.add(u); order.append((u, d))
        for v, w in sorted(adj[u].items()):
            if v not in done and d + w < dist.get(v, 10 ** 9): dist[v] = d + w; prev[v] = u; heapq.heappush(h, (d + w, v))
    return dist, prev, order

def route(prev, t):
    r = [t]
    while r[0] in prev: r.insert(0, prev[r[0]])
    return r

def net(edges, one_way=()):
    adj = {}
    for a, b, w in edges:
        adj.setdefault(a, {})[b] = w; adj.setdefault(b, {})
        if (a, b) not in one_way: adj[b][a] = w
    return adj

def all_routes(adj, s, t, seen=()):
    if s == t: return [([t], 0)]
    return [([s] + r, w + c) for v, w in adj[s].items() if v not in seen for r, c in all_routes(adj, v, t, seen + (s,)) if s not in r]

def graphs(B):
    A = Set(B, 'Graph and path algorithms', 'grtop').add
    SP, GR = 'Shortest path', 'Graphs'
    pos = {'A': (0, 50), 'B': (35, 0), 'C': (35, 100), 'D': (70, 0), 'E': (70, 100), 'F': (100, 50)}
    e1 = [('A', 'B', 4), ('A', 'C', 7), ('B', 'C', 2), ('B', 'D', 9), ('C', 'E', 6), ('D', 'E', 1), ('D', 'F', 5), ('E', 'F', 8)]
    adj = net(e1); names = 'ABCDEF'; mat = [[adj[a].get(b, 0) for b in names] for a in names]
    f1 = svg_graph(pos, e1)
    A(GR, 1600, '2018 C1 Q6', 'turning a drawing into a matrix, the reverse of the 2018 part and a banker',
      'Figure 1 shows the roads between six villages. The numbers are distances in kilometres.',
      ('a', 'The distances are to be held in a two-dimensional array with 6 rows and 6 columns, in the order A to F. A value of 0 means that there is no road. Write out the row for village B and the row for village D.', S(2, 'B: ' + ', '.join(map(str, mat[1])), 'D: ' + ', '.join(map(str, mat[3])))),
      ('b', 'Explain why the row for village B contains the same values as the column for village B.', S(1, 'each road has the same distance in both directions')),
      ('c', 'State how many of the 36 elements hold the value 0.', S(1, str(sum(v == 0 for r in mat for v in r)))), diagram=f1)
    A(GR, 1620, '2018 C1 Q6', 'the vocabulary of graphs, tied to one example',
      'The routes of an airline are represented by a graph.',
      ('a', 'State what the nodes, the edges and the weights of the graph could represent.', S(3, 'nodes: the airports', 'edges: the flights between them', 'weights: the cost, the distance or the time of each flight')),
      ('b', 'Explain the difference between a directed and an undirected graph, and state which should be used if some flights operate in one direction only.', S(3, 'in a directed graph, each edge can be followed in one direction only', 'in an undirected graph, each edge can be followed both ways', 'a directed graph should be used')))
    A(SP, 1640, '2018 C1 Q6', 'purpose and uses only, as in the opening part of the 2018 question',
      'Shortest path algorithms are used in many programs.',
      ('a', 'Describe the purpose of a shortest path algorithm.', S(2, 'it finds the route between two nodes of a network', 'that has the lowest total cost')),
      ('b', 'State what the cost of an edge could be, other than a distance, giving two examples of programs that would use it.', S(4, 'time', 'such as a program that plans bus journeys', 'money', 'such as a program that finds the cheapest flights', 'the delay on a link', 'such as routers sending packets')),
      ('c', 'Explain why the route with the fewest edges is not always the shortest path.', S(1, 'a route with more edges can have a lower total cost')))
    A(GR, 1660, '2018 C1 Q6', 'a matrix read row by row for information, not for a route',
      'The array in Figure 1 shows the number of minutes that it takes to walk between the stalls at a festival. A value of 0 means that there is no direct path.',
      ('a', 'State the number of direct paths from stall Q, and name the stalls that they lead to.', S(2, '3', 'P, R and S')),
      ('b', 'Calculate the time taken to walk from P to R to S.', S(1, '6 + 3 = 9 minutes')),
      ('c', 'State whether there is a quicker way from P to S, and give its time.', S(2, 'yes, P to Q to S', '4 + 2 = 6 minutes')),
      ('d', 'Stall T is not joined to any other stall. State how this is shown in the array.', S(1, 'every value in its row and in its column is 0')),
      diagram=table(['', 'P', 'Q', 'R', 'S', 'T'], [['P', 0, 4, 6, 0, 0], ['Q', 4, 0, 1, 2, 0], ['R', 6, 1, 0, 3, 0], ['S', 0, 2, 3, 0, 0], ['T', 0, 0, 0, 0, 0]]))
    A(GR, 1590, '2018 C1 Q6', 'the drawing part of the 2018 question alone, on a small network',
      'The array in Figure 1 holds the cost, in thousands of pounds, of laying cable between five buildings. A value of 0 means that a cable cannot be laid.\nDraw a labelled diagram of the network.',
      scheme=S(3, 'five labelled nodes, V to Z', 'the six edges V-W, V-X, W-Y, X-Y, X-Z and Y-Z, and no others', 'the correct cost on each edge: V-W 5, V-X 3, W-Y 4, X-Y 8, X-Z 6, Y-Z 2'),
      diagram=table(['', 'V', 'W', 'X', 'Y', 'Z'], [['V', 0, 5, 3, 0, 0], ['W', 5, 0, 0, 4, 0], ['X', 3, 0, 0, 8, 6], ['Y', 0, 4, 8, 0, 2], ['Z', 0, 0, 6, 2, 0]]))

    e2 = [('A', 'B', 4), ('A', 'C', 9), ('B', 'C', 3), ('B', 'D', 12), ('C', 'E', 6), ('D', 'E', 2), ('D', 'F', 4), ('E', 'F', 8)]
    a2 = net(e2); r2 = sorted(all_routes(a2, 'A', 'F'), key=lambda x: x[1]); d2, p2, o2 = dijkstra(a2, 'A')
    assert r2[0][1] < r2[1][1], r2[:3]
    lab = lambda r: '-'.join(r)
    closed = net([x for x in e2 if x[:2] != ('D', 'E')]); r3 = sorted(all_routes(closed, 'A', 'F'), key=lambda x: x[1]); assert r3[0][1] < r3[1][1]
    A(SP, 1760, '2018 C1 Q6', 'the 2018 shortest path with a change to the network, so the first answer cannot be reused',
      'Figure 1 shows the time, in minutes, that it takes an ambulance to travel along each road between six places.',
      ('a', 'State the quickest route from A to F and its time.', S(2, lab(r2[0][0]), '%d minutes' % r2[0][1])),
      ('b', 'The road between D and E is closed. State the new quickest route and its time.', S(2, lab(r3[0][0]), '%d minutes' % r3[0][1])),
      ('c', 'Explain why the program that directs the ambulance should calculate the route again during the journey.', S(2, 'the times change, for example because of traffic or an accident', 'so the route that was quickest at the start may no longer be the quickest')), diagram=svg_graph(pos, e2))
    rows = [[u, d, lab(route(p2, u))] for u, d in o2]
    A(SP, 1930, '2018 C1 Q6', 'the algorithm itself, node by node, not just its answer; the specification says "explain and apply"',
      'A shortest path algorithm works as follows. The start node has a cost of 0 and every other node has no cost yet. The algorithm repeatedly takes the node with the lowest cost that has not been visited, marks it as visited, and works out a cost for each of its neighbours. If the new cost is lower than the one already held, the new cost replaces it.\nThe algorithm is used on the network in Figure 1, starting at A.',
      ('a', 'State the costs held for B and C after A has been visited.', S(1, 'B = 4 and C = 9')),
      ('b', 'Explain why the cost of C changes when B is visited.', S(2, 'the route A-B-C has a cost of 4 + 3 = 7', 'which is lower than 9, so it replaces it')),
      ('c', 'List the nodes in the order in which they are visited, with the final cost of each.', S(4, 'A 0, B 4', 'C 7, E 13', 'in the correct order, with D 15 after E 13', 'F %d' % d2['F'])),
      ('d', 'Explain why the cost of a node cannot change after the node has been visited.', S(2, 'it was the lowest of all the costs that were left', 'any other route to it would have to go through a node with a cost that is at least as high')), diagram=svg_graph(pos, e2),
      expl='Visited: ' + '; '.join('%s, cost %d, route %s' % tuple(r) for r in rows) + '.')
    assert [o[0] for o in o2] == ['A', 'B', 'C', 'E', 'D', 'F'] and d2['E'] == 13 and d2['D'] == 15
    g4 = {'A': {'B': 3, 'C': 8}, 'B': {'A': 3, 'E': 12}, 'C': {'A': 8, 'D': 2, 'E': 6}, 'D': {'B': 4, 'C': 2, 'E': 6}, 'E': {'B': 12, 'C': 6, 'D': 6}}
    go, back = sorted(all_routes(g4, 'A', 'E'), key=lambda x: x[1]), sorted(all_routes(g4, 'E', 'A'), key=lambda x: x[1])
    assert go[0][1] < go[1][1] and back[0][1] < back[1][1], (go, back)
    m4 = [[g4[a].get(b, 0) for b in 'ABCDE'] for a in 'ABCDE']
    assert go[0] == (['A', 'C', 'E'], 14) and back[0] == (['E', 'D', 'B', 'A'], 13)
    A(SP, 1920, '2018 C1 Q6', 'a matrix that is not symmetrical: the answer changes with the direction, which every earlier question let you ignore',
      'The array in Figure 1 holds the driving time, in minutes, between five places in a city. The row is the place at the start of the road and the column is the place at the end. A value of 0 means that it is not possible to drive directly.',
      ('a', 'State the one-way street in the network and the direction in which it can be used.', S(2, 'the street between B and D', 'from D to B only')),
      ('b', 'State the quickest route from A to E and its time.', S(2, lab(go[0][0]), '%d minutes' % go[0][1])),
      ('c', 'State the quickest route from E to A and its time.', S(2, lab(back[0][0]), '%d minutes' % back[0][1])),
      ('d', 'Explain why a program that stores only half of the array, to save memory, could not be used for this city.', S(1, 'the time from D to B is not the same as from B to D, so the two halves are different')),
      diagram=table([''] + list('ABCDE'), [[a] + m4[i] for i, a in enumerate('ABCDE')]))
    rc = ['set total = 0', 'set possible = TRUE', 'for i = 0 to k - 2', '    set here = route[i]', '    set there = route[i + 1]', '    if (cost[here, there] = 0) then', '        set possible = FALSE', '    else', '        set total = total + cost[here, there]', '    end if', 'next i', 'if (possible = TRUE) then', '    output total', 'else', '    output "Route not possible"', 'end if']
    M = [[0, 5, 9, 0], [5, 0, 3, 7], [9, 3, 0, 2], [0, 7, 2, 0]]
    assert out(rc, {'cost': M, 'route': [0, 1, 2, 3], 'k': 4}) == [10] and out(rc, {'cost': M, 'route': [0, 3], 'k': 2}) == ['Route not possible']
    A(SP, 1880, '2018 C1 Q6', 'the matrix used by an algorithm: the pairs in the route become the two indexes',
      'The two-dimensional array cost holds the cost of travelling directly between places, which are numbered from 0. A value of 0 means that there is no direct link. A route that visits k places is held in the one-dimensional array route. For example, the route 2, 5, 3 has k = 3.\nWrite an algorithm, in pseudo-code, that outputs the total cost of the route, or a suitable message if any step of the route has no direct link.',
      scheme=S(7, 'initialise the total to 0', 'loop through the k - 1 steps of the route', 'use route[i] and route[i + 1] as the two places in a step', 'use them as the row and the column of cost', 'test for a value of 0 and record that the route is not possible', 'add the cost to the total', 'output the total or the message once, after the loop'), expl=model(rc))
    pts = 'ABCDEF'; dd = {a: dijkstra(a2, a)[0] for a in pts}; worst = {a: max(dd[a].values()) for a in pts}; c = min(worst, key=worst.get)
    assert list(worst.values()).count(worst[c]) == 1
    A(SP, 1960, '2018 C1 Q6', 'the shortest path used repeatedly to make a decision; the question has to be turned into several path problems',
      'Figure 1 shows the driving time, in minutes, between six villages. A fire station is to be built in C or in E. It should be possible to reach every village as quickly as possible, so the longest of the six journey times should be as small as possible.',
      ('a', 'Find the shortest time from C to each of the other villages.', S(3, 'A %d and B %d' % (dd['C']['A'], dd['C']['B']), 'D %d and E %d' % (dd['C']['D'], dd['C']['E']), 'F %d' % dd['C']['F'])),
      ('b', 'Find the shortest time from E to each of the other villages.', S(3, 'A %d and B %d' % (dd['E']['A'], dd['E']['B']), 'C %d and D %d' % (dd['E']['C'], dd['E']['D']), 'F %d' % dd['E']['F'])),
      ('c', 'State which village should be chosen, giving a reason.', S(2, 'C' if worst['C'] < worst['E'] else 'E', 'its longest journey is %d minutes, and the longest from the other village is %d minutes' % (min(worst['C'], worst['E']), max(worst['C'], worst['E'])))),
      ('d', 'Suggest one other fact about the villages that should be considered.', S(1, 'the number of people who live in each, or how often there are fires')), diagram=svg_graph(pos, e2))
    assert worst['C'] != worst['E']
    A(GR, 1820, '2018 C1 Q6', 'the storage of a network judged for its size; it links the matrix to memory use in Big O',
      'A road map has 20 000 junctions. Each junction is joined directly to about 3 others. The map could be held in a two-dimensional array with a row and a column for each junction. It could also be held as a linked list for each junction, containing the junctions that are joined to it and their distances.',
      ('a', 'Calculate the number of elements in the two-dimensional array.', S(1, '20 000 x 20 000 = 400 000 000')),
      ('b', 'Calculate approximately how many of the elements would hold a distance, and explain why the array is wasteful.', S(2, '20 000 x 3 = 60 000', 'almost all of the other elements hold 0, but still use memory')),
      ('c', 'State the approximate number of nodes in all of the linked lists.', S(1, '60 000')),
      ('d', 'State one advantage that the array has over the linked lists.', S(1, 'the distance between any two junctions can be read directly, without following a list')),
      ('e', 'State the growth rate of the memory used by the array when there are n junctions, using Big O notation.', S(1, 'O(n²)')))
    cd = ['set low = 9999', 'set u = -1', 'for i = 0 to n - 1', '    if (visited[i] = FALSE AND dist[i] < low) then', '        set low = dist[i]', '        set u = i', '    end if', 'next i', 'set visited[u] = TRUE', 'for i = 0 to n - 1', '    if (cost[u, i] > 0 AND visited[i] = FALSE) then', '        set d = dist[u] + cost[u, i]', '        if (d < dist[i]) then', '            set dist[i] = d', '            set previous[i] = u', '        end if', '    end if', 'next i']
    C5 = [[0, 6, 2, 0, 0], [6, 0, 3, 5, 0], [2, 3, 0, 9, 4], [0, 5, 9, 0, 1], [0, 0, 4, 1, 0]]
    s = {'n': 5, 'cost': C5, 'visited': [True, False, True, False, False], 'dist': [0, 5, 2, 11, 6], 'previous': [-1, 2, 0, 2, 2]}
    pseudo.run(cd, s); assert s['dist'] == [0, 5, 2, 10, 6] and s['previous'] == [-1, 2, 0, 1, 2] and s['visited'] == [True, True, True, False, False]
    pseudo.run(cd, s); assert s['dist'][3] == 7 and s['previous'][3] == 4
    A(SP, 1980, '2018 C1 Q6', 'one pass of the algorithm as code: four arrays to read together, and the route rebuilt from pointers at the end',
      'The algorithm below carries out one step of a shortest path algorithm. The nodes are numbered from 0 to 4 and the start is node 0. The array cost holds the cost of each direct link, or 0 if there is no link. Before this step:\nvisited holds TRUE, FALSE, TRUE, FALSE, FALSE\ndist holds 0, 5, 2, 11, 6\nprevious holds -1, 2, 0, 2, 2\nThe links from node 1 have costs 6 (to node 0), 3 (to node 2) and 5 (to node 3).',
      ('a', 'State the purpose of lines 1 to 8, and the value of u after they have been run.', S(2, 'they find the node with the lowest cost that has not been visited', 'u = 1')),
      ('b', 'State the elements of the arrays visited, dist and previous that change in this step, and their new values.', S(3, 'visited[1] = TRUE', 'dist[3] = 10, because 5 + 5 is less than 11', 'previous[3] = 1')),
      ('c', 'Explain why the test cost[u, i] > 0 is needed in line 11.', S(1, 'a cost of 0 means that there is no link, so it must not be treated as a free journey')),
      ('d', 'At the end, previous holds -1, 2, 0, 4, 2. Explain how the program can find the shortest route from node 0 to node 3, and state the route.', S(3, 'start at node 3 and follow previous back until -1 is found', 'this gives 3, 4, 2, 0', 'so the route is 0, 2, 4, 3')), code=number(cd))
