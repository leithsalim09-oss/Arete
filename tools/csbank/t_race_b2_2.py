"""Component 1 at grade B, second part (27 December 2026): searching, sorting, graphs, Big O, data structures, stacks and queues,
linked lists, trees, software development, Boolean logic and the law. See t_race_b1_2.py. Traces are worked out in code."""
from t_race_b1_2 import kit
from runs import out, model, table
from t_struct import order, tree_svg
from t_c1_theory2 import build
from core import svg_graph

def register(B):
    searching(B); sorting(B); graphs(B); bigo(B); structures(B); stacks(B); lists(B); trees(B); software(B); boolean(B); law(B)

def bsearch(a, t):
    lo, hi, seen = 0, len(a) - 1, []
    while lo <= hi:
        m = (lo + hi) // 2; seen.append(a[m])
        if a[m] == t: break
        if a[m] < t: lo = m + 1
        else: hi = m - 1
    return seen

def searching(B):
    Q = kit(B, 'Searching algorithms', 'rb_srch'); TH, TR, W = 'Algorithm theory', 'Search traces', 'Writing algorithms'
    a = [3, 7, 11, 15, 19, 23, 27]; assert bsearch(a, 27) == [15, 23, 27] and bsearch(a, 8) == [15, 7, 11]
    Q(TR, 1600, '2020 C1 Q10', 'seven items, so the middle is never in doubt', 'A list holds 3, 7, 11, 15, 19, 23, 27. A binary search is used.',
      ('a', 'State the numbers that are examined, in order, in a search for 27.', 2, '15|then 23, then 27'), ('b', 'State the numbers that are examined in a search for 8, and how the search ends.', 2, '15, 7, 11|there are no items left to examine, so 8 is not in the list'),
      ('c', 'State the number of comparisons that a linear search would make to find 27.', 1, '7'))
    Q(TH, 1580, '2018 C1 Q12', 'choosing a search from the state of the data', 'State which search, linear or binary, should be used in each case and give a reason.',
      ('a', 'A list of 10 names in no particular order.', 2, 'linear|a binary search needs the list to be in order'), ('b', 'A list of 1 000 000 account numbers in ascending order.', 2, 'binary|it halves the list each time, so about 20 comparisons are enough'),
      ('c', 'A sorted list held on a magnetic tape, which can be read only from the beginning.', 2, 'linear|a binary search has to go straight to the middle item'))
    c = ['set found = -1', 'for i = 0 to n - 1', '    if (name[i] = wanted) then', '        set found = i', '    end if', 'next i', 'output found']
    E = {'name': ['Ali', 'Bea', 'Cai', 'Bea'], 'n': 4}; assert out(c, dict(E, wanted='Bea')) == [3] and out(c, dict(E, wanted='Dan')) == [-1]
    Q(TR, 1660, '2020 C1 Q10', 'a linear search that does not stop early, and what that does with a duplicate', 'The array name holds Ali, Bea, Cai, Bea, from index 0 to index 3. The algorithm below is run.',
      ('a', 'State the output when wanted is Dan.', 1, '-1'), ('b', 'State the output when wanted is Bea, and explain why it is not 1.', 2, '3|the loop carries on after the first match, so found is replaced'),
      ('c', 'State how many elements are examined when wanted is Ali.', 1, '4'), ('d', 'State the name of a type of loop that would let the search stop at the first match.', 1, 'a while loop (or repeat ... until)'), code=c)
    Q(TH, 1620, '2018 C1 Q12', 'the halving of a binary search as a list of numbers', 'A binary search is used on a sorted list of 1000 items.',
      ('a', 'State the largest number of items that could be left after one, two and three comparisons.', 3, '500|250|125'), ('b', 'State how many comparisons are needed, at most, to find an item.', 1, '10'),
      ('c', 'The list grows to 2000 items. State the new greatest number of comparisons.', 1, '11'))
    Q(TH, 1610, '2018 C1 Q12', 'best, worst and average case for the simplest algorithm', 'A linear search is used to look for an item in a list of 60 items.',
      ('a', 'State the number of comparisons in the best case, and where the item is in the list.', 2, '1|it is the first item'), ('b', 'State the number of comparisons in the worst case, and give two situations in which it happens.', 3, '60|the item is last in the list|the item is not in the list'),
      ('c', 'State approximately how many comparisons are made on average when the item is in the list.', 1, 'about 30'))
    b = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]; assert bsearch(b, 23) == [16, 56, 23]
    Q(TR, 1670, '2020 C1 Q10', 'ten items, so the rule for the middle has to be used', 'The array list holds 2, 5, 8, 12, 16, 23, 38, 56, 72, 91, from index 0 to index 9. In a binary search, the middle position is (low + high) DIV 2.',
      ('a', 'Calculate the first middle position and state the number that is held there.', 2, '(0 + 9) DIV 2 = 4|16'), ('b', 'The number wanted is 23. State the new values of low and high.', 1, 'low = 5 and high = 9'),
      ('c', 'State the other numbers that are examined before 23 is found, in order.', 1, '56 (then 23)'), ('d', 'State what the program does when low becomes greater than high.', 1, 'it stops, because the number is not in the list'))
    r = ['input wanted', 'set found = FALSE', 'for i = 0 to 29', '    if (seat[i] = wanted) then', '        set found = TRUE', '    end if', 'next i', 'output found']
    assert out(r, {'seat': list(range(30))}, [7]) == [True]
    Q(W, 1680, 'SAM C1 Q12', 'the linear search with every hard part removed', 'The one-dimensional array seat holds the numbers of 30 seats that have been sold, from index 0 to index 29. They are in no particular order.\nWrite an algorithm, in pseudo-code, that inputs a seat number and outputs TRUE if it has been sold and FALSE if it has not.',
      ('', '', 5, 'input the seat number|set a Boolean variable to FALSE before the loop|loop through all 30 elements|compare each element with the number and set the variable to TRUE when they are equal|output the variable once, after the loop'), expl=model(r))
    Q(TH, 1640, '2020 C1 Q10', 'the conditions for a binary search, and the cost of meeting them', 'A program keeps the names of the members of a club in the order in which they joined. The programmer wants to use a binary search to find a name.',
      ('a', 'Explain why a binary search cannot be used yet.', 1, 'the names are not in alphabetical order'), ('b', 'Explain what must be done first, and why this may not be worthwhile if only one search is made.', 2, 'the names must be sorted|sorting takes longer than one linear search'),
      ('c', 'Describe how a binary search uses the result of one comparison.', 2, 'if the name wanted comes before the middle name, the second half is ignored|if it comes after, the first half is ignored'))

def bubble(a):
    a, P = a[:], []
    for i in range(len(a) - 1):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]: a[j], a[j + 1] = a[j + 1], a[j]
        P.append(a[:])
    return P
def insertion(a):
    a, P = a[:], []
    for i in range(1, len(a)):
        x = a.pop(i); j = 0
        while j < i and a[j] <= x: j += 1
        a.insert(j, x); P.append(a[:])
    return P
L = lambda a: ', '.join(map(str, a))

def sorting(B):
    Q = kit(B, 'Sorting algorithms', 'rb_sort'); TH, TR, W = 'Algorithm theory', 'Sort traces', 'Writing algorithms'
    a = [9, 4, 6, 1, 3]; P = bubble(a)
    Q(TR, 1640, '2022 C1 Q10', 'five items, the usual bubble sort passes', 'A bubble sort is used to put the list %s into ascending order.' % L(a),
      ('a', 'Show the list after each of the first three passes.', 3, '|'.join('pass %d: %s' % (i + 1, L(p)) for i, p in enumerate(P[:3]))), ('b', 'State the list after the fourth pass.', 1, L(P[3])), ('c', 'State which number is certain to be in the correct place after the first pass, and why.', 1, '9, because the largest number is moved along by every comparison'))
    w = ['Mia', 'Dev', 'Zoe', 'Ben']; P = bubble(w)
    Q(TR, 1600, '2022 C1 Q10', 'strings compared in place of numbers', 'A bubble sort is used to put the names Mia, Dev, Zoe, Ben into alphabetical order.',
      ('a', 'Show the list after each pass.', 3, '|'.join('pass %d: %s' % (i + 1, L(p)) for i, p in enumerate(P))), ('b', 'Explain how a computer decides that Dev comes before Mia.', 1, 'the character codes are compared, and the code of D is less than the code of M'))
    a = [7, 2, 9, 5, 4]; P = insertion(a)
    Q(TR, 1660, '2021 C1 Q10', 'an insertion sort shown one item at a time', 'An insertion sort is used to put the list %s into ascending order.' % L(a),
      ('a', 'Show the list after each item has been inserted.', 4, '|'.join('after %d: %s' % (a[i + 1], L(p)) for i, p in enumerate(P))), ('b', 'State the first item that does not have to move when it is inserted, and explain why.', 2, '9|it is larger than every item before it'))
    Q(TH, 1590, '2020 C1 Q1', 'the name of each sort from one sentence about it', 'State the name of the sort that is described in each case.',
      ('a', 'Neighbouring items are compared and exchanged if they are in the wrong order.', 1, 'bubble sort'), ('b', 'The list is split into halves again and again, and the parts are then joined together in order.', 1, 'merge sort'),
      ('c', 'Each item is taken in turn and put into its correct place among the items that have already been sorted.', 1, 'insertion sort'), ('d', 'An item is chosen as the pivot, and the others are divided into those that are smaller and those that are larger.', 1, 'quicksort'))
    Q(TH, 1630, '2020 C1 Q1', 'small, large and nearly sorted lists matched to a sort', 'Suggest a suitable sort for each of the following and give a reason.',
      ('a', 'A list of 12 test marks, in a short program written by a beginner.', 2, 'bubble sort (or insertion sort)|it is simple to write and the list is too small for the speed to matter'),
      ('b', 'A list of 500 000 customers in random order.', 2, 'quicksort or merge sort|the time grows with n log n and not with n squared'),
      ('c', 'A list that is already in order, except for one new item at the end.', 2, 'insertion sort|only the new item has to be moved'))
    Q(TR, 1620, '2023 C1 Q10', 'the merging step of a merge sort on its own', 'In a merge sort, two sorted lists are merged into one. List 1 holds 3, 8, 12 and list 2 holds 5, 6, 20.',
      ('a', 'State the first two numbers that are compared, and which one is copied to the new list.', 2, '3 and 5|3'), ('b', 'State the next two numbers that are compared, and which one is copied.', 1, '8 and 5, and 5 is copied'),
      ('c', 'State the new list when the merge is complete.', 1, '3, 5, 6, 8, 12, 20'), ('d', 'Explain why 20 can be copied without any comparison.', 1, 'there are no numbers left in list 1'))
    Q(TR, 1650, '2022 C1 Q10', 'the first partition of a quicksort only', 'A quicksort is used on the list 6, 9, 2, 8, 4, 7. The first item is used as the pivot.',
      ('a', 'State the pivot.', 1, '6'), ('b', 'State the items that go into the lower list and into the upper list.', 2, 'lower: 2, 4|upper: 9, 8, 7'), ('c', 'State what is done next to each of the two lists.', 1, 'the same method is used on each of them (recursively)'),
      ('d', 'State the final position of 6 in the sorted list, counting from 1.', 1, '3'))
    c = ['set done = FALSE', 'while (done = FALSE)', '    set done = TRUE', '    for i = 0 to n - 2', '        if (a[i] > a[i + 1]) then', '            set temp = a[i]', '            set a[i] = a[i + 1]', '            set a[i + 1] = temp', '            set done = FALSE', '        end if', '    next i', 'end while', 'output a[0] , a[n - 1]']
    assert out(c, {'a': [4, 1, 3], 'n': 3}) == [(1, 4)]
    Q(W, 1680, '2017 C1 Q9', 'reading the parts of a bubble sort that a later question asks the learner to write', 'The algorithm below sorts the array a, which has n elements.',
      ('a', 'State the name of this sort.', 1, 'bubble sort'), ('b', 'State the purpose of lines 6 to 8.', 1, 'they exchange two elements that are in the wrong order'),
      ('c', 'Explain why the loop in line 4 ends at n - 2 and not at n - 1.', 2, 'line 5 compares a[i] with a[i + 1]|if i were n - 1, a[i + 1] would be past the end of the array'), ('d', 'State the change that would sort the array into descending order.', 1, 'line 5: change > to <'), code=c)
    Q(TH, 1610, '2020 C1 Q1', 'why data is sorted at all, with the cost of keeping it so', 'An online shop shows its products in order of price.',
      ('a', 'Give two other orders in which a customer might want to see the products.', 2, 'name|average rating|newest first|how many have been sold'), ('b', 'Explain why the shop sorts a copy of the list of product numbers and not the full records.', 2, 'less data has to be moved for each exchange|so the sort is quicker'),
      ('c', 'State one advantage of keeping a list in sorted order.', 1, 'a binary search can be used'))
    a = [5, 1, 4, 2]; ex = 0; z = a[:]
    for i in range(3):
        for j in range(3 - i):
            if z[j] > z[j + 1]: z[j], z[j + 1] = z[j + 1], z[j]; ex += 1
    assert ex == 4 and z == [1, 2, 4, 5] and bubble(a)[0] == [1, 4, 2, 5]
    Q(TR, 1670, '2022 C1 Q10', 'the comparisons inside one pass, not only the result of it', 'A bubble sort is used to put 5, 1, 4, 2 into ascending order.',
      ('a', 'State the three pairs of numbers that are compared in the first pass, in order.', 2, '5 and 1, then 5 and 4|then 5 and 2'), ('b', 'State the list after the first pass.', 1, '1, 4, 2, 5'), ('c', 'State how many exchanges are made in the whole sort.', 1, '4'), ('d', 'State a list of four numbers for which no exchanges would be made.', 1, 'any list that is already in ascending order, such as 1, 2, 3, 4'))

def graphs(B):
    Q = kit(B, 'Graph and path algorithms', 'rb_grph'); G, SP = 'Graphs', 'Shortest path'
    import heapq, itertools
    def best(E, s, t):
        adj = {}
        for a, b, w in E: adj.setdefault(a, []).append((b, w)); adj.setdefault(b, []).append((a, w))
        R = []
        def go(p, d):
            if p[-1] == t: R.append((d, ''.join(p))); return
            for b, w in adj[p[-1]]:
                if b not in p: go(p + [b], d + w)
        go([s], 0); return sorted(R)
    E = [('A', 'B', 4), ('A', 'C', 2), ('B', 'D', 5), ('C', 'D', 8), ('C', 'E', 3), ('E', 'D', 4)]; R = best(E, 'A', 'D'); assert R[:2] == [(9, 'ABD'), (9, 'ACED')]
    E[0] = ('A', 'B', 6); R = best(E, 'A', 'D'); assert R == [(9, 'ACED'), (10, 'ACD'), (11, 'ABD')], R
    fig = svg_graph({'A': (0, 50), 'B': (45, 0), 'C': (30, 95), 'E': (70, 95), 'D': (100, 40)}, E)
    Q(SP, 1610, '2018 C1 Q6', 'every route listed for a small network, then the cheapest chosen', 'Figure 1 shows the time, in minutes, that it takes to drive along the roads between five towns.',
      ('a', 'List the three routes from A to D that do not visit a town twice, and the time for each.', 3, 'A-B-D: 11 minutes|A-C-D: 10 minutes|A-C-E-D: 9 minutes'), ('b', 'State the quickest route.', 1, 'A-C-E-D'),
      ('c', 'Explain why the quickest route is not the one that passes through the fewest towns.', 1, 'the cost of the edges matters and not the number of edges'), diagram=dict(fig, alt='Figure 1: five towns joined by roads labelled with times'))
    T = table(['', 'A', 'B', 'C', 'D'], [['A', 0, 7, 3, 0], ['B', 7, 0, 2, 5], ['C', 3, 2, 0, 0], ['D', 0, 5, 0, 0]], 'Figure 1')
    Q(G, 1630, '2018 C1 Q6', 'reading the 2018 array: a value, its mirror image and a missing link', 'The two-dimensional array in Figure 1 shows the length, in kilometres, of the paths between four lakes. A value of 0 means that there is no path.',
      ('a', 'State the length of the path between B and D.', 1, '5 km'), ('b', 'State the two pairs of lakes that are not joined by a path.', 2, 'A and D|C and D'), ('c', 'State the shortest distance from A to B, giving the route.', 2, '5 km|A-C-B'), diagram=T)
    Q(G, 1580, '2018 C1 Q6', 'the vocabulary of graphs on one familiar example', 'A map of an underground railway is stored in a computer as a graph. Each station is joined to the next one on its line, and the time between stations is also stored.',
      ('a', 'State what is represented by the nodes, the edges and the weights.', 3, 'nodes: the stations|edges: the track between two stations|weights: the time between stations'), ('b', 'State one other kind of information that could be used as a weight.', 1, 'distance, cost or the number of passengers'),
      ('c', 'Trains run in both directions on every line. State whether the graph is directed or undirected.', 1, 'undirected'))
    Q(G, 1640, '2018 C1 Q6', 'a drawing turned into an array, small enough to do in full', 'Four computers are joined in a network. The cost of sending data is 3 between P and Q, 6 between P and S, 1 between Q and R, and 2 between R and S. There are no other links.',
      ('a', 'Draw the graph.', 2, 'four nodes labelled P, Q, R and S, with the four correct links|the correct cost on every link'), ('b', 'State the row for Q in a two-dimensional array that represents the graph, with the columns in the order P, Q, R, S and 0 for no link.', 2, '3 in the first column and 1 in the third|0 in the other two columns'),
      ('c', 'State the number of elements in the array.', 1, '16'))
    Q(SP, 1650, '2018 C1 Q6', 'what a shortest path program needs and gives back', 'A delivery company uses a shortest path algorithm to plan its routes.',
      ('a', 'State three pieces of data that the algorithm needs.', 3, 'the places (nodes)|the roads that join them and the cost of each (edges and weights)|the start and the destination'), ('b', 'State two results that the algorithm should output.', 2, 'the route, as a list of places in order|the total cost of the route'),
      ('c', 'Explain why the routes are calculated again during the day.', 1, 'the times change with the traffic or when a road is closed'))
    Q(G, 1660, '2018 C1 Q6', 'the degree of a node and what happens when one is lost', 'Five offices are joined by these cables: V-W, V-X, W-X, X-Y, Y-Z.',
      ('a', 'State which office has the most cables, and how many it has.', 1, 'X, which has 3'), ('b', 'The cable V-W is cut. State whether every office can still reach every other office, giving a reason.', 2, 'yes|V and W are still joined through X'),
      ('c', 'Office Y closes. State which office can no longer reach the others.', 1, 'Z'), ('d', 'Suggest one extra cable that would solve the problem in part (c).', 1, 'Z-V, Z-W or Z-X'))
    F = [('S', 'P', 2), ('S', 'Q', 6), ('P', 'Q', 3), ('P', 'T', 9), ('Q', 'T', 4)]; assert best(F, 'S', 'T')[0] == (9, 'SPQT') and best(F, 'S', 'Q')[0] == (5, 'SPQ')
    Q(SP, 1670, '2018 C1 Q6', 'the first steps of the method: a direct link that is beaten', 'Figure 1 shows the cost of the links in a network.',
      ('a', 'State the cost of the direct link from S to Q, and find a cheaper route.', 2, '6|S-P-Q, which costs 5'), ('b', 'State the cheapest route from S to T and its cost.', 2, 'S-P-Q-T|9'), ('c', 'The cost of the link Q-T rises from 4 to 7. State the new cheapest route and its cost.', 1, 'S-P-T, which costs 11'),
      diagram=dict(svg_graph({'S': (0, 50), 'P': (40, 0), 'Q': (45, 100), 'T': (100, 45)}, F), alt='Figure 1: four nodes joined by links labelled with costs'))
    assert 2 + 9 == 11 and 5 + 7 == 12
    Q(G, 1600, '2018 C1 Q6', 'directed edges on a one-way system', 'A town has one-way streets. The array below uses 1 to show that a car can drive straight from the junction in the row to the junction in the column.',
      ('a', 'State the junctions that can be reached in one step from J.', 1, 'K and L'), ('b', 'State whether a car can drive straight from K to J, giving a reason.', 1, 'no, because the value in row K and column J is 0'),
      ('c', 'Give a route from K back to J.', 1, 'K-L-J'), ('d', 'Explain how the array shows that this graph is directed.', 1, 'it is not symmetrical: J to K is 1 but K to J is 0'), diagram=table(['', 'J', 'K', 'L'], [['J', 0, 1, 1], ['K', 0, 0, 1], ['L', 1, 0, 0]], 'Figure 1'))

def bigo(B):
    Q = kit(B, 'Complexity and Big O', 'rb_bigo'); G, A = 'Growth rates', 'Big O of a given algorithm'
    Q(A, 1610, '2024 C1 Q7', 'one loop, then the same loop with something added after it', 'The algorithm below is run on an array with n elements.',
      ('a', 'State the number of times that line 3 is carried out when n is 10 and when n is 500.', 2, '10|500'), ('b', 'State the growth rate of the time performance, using Big O notation, and give a reason.', 2, 'O(n)|there is one loop, which is repeated n times'),
      ('c', 'A second loop from 0 to n - 1 is added after line 4. State the new growth rate.', 1, 'O(n) (the loops follow each other, giving 2n steps)'), code=['set total = 0', 'for i = 0 to n - 1', '    set total = total + a[i]', 'next i', 'output total'])
    Q(A, 1650, '2022 C1 Q5', 'nested loops with small sizes counted', 'The algorithm below outputs every square of an n by n board.',
      ('a', 'State the number of times that line 3 is carried out when n is 3, when n is 6 and when n is 100.', 3, '9|36|10 000'), ('b', 'State the growth rate of the time performance, using Big O notation.', 1, 'O(n²)'),
      ('c', 'State what happens to the time when n is doubled.', 1, 'it becomes about four times as long'), code=['for row = 1 to n', '    for col = 1 to n', '        output row , col', '    next col', 'next row'])
    Q(G, 1600, '2018 C1 Q12', 'graphs described in words and matched to a notation', 'The time taken by an algorithm can be shown on a graph, with the number of items, n, on the horizontal axis. State the growth rate, using Big O notation, that matches each description.',
      ('a', 'A horizontal line.', 1, 'O(1)'), ('b', 'A straight line that slopes upwards from the origin.', 1, 'O(n)'), ('c', 'A curve that gets steeper and steeper, passing through (10, 100) and (20, 400).', 1, 'O(n²)'), ('d', 'A curve that rises quickly at first and then becomes almost flat.', 1, 'O(log n)'),
      ('e', 'State which of these algorithms would be the best for very large amounts of data.', 1, 'the one in part (a), O(1)'))
    Q(G, 1630, '2021 C1 Q12', 'doubling the data for three growth rates', 'Three algorithms each take 10 milliseconds for 100 items. Algorithm 1 is O(1), algorithm 2 is O(n) and algorithm 3 is O(n²).',
      ('a', 'State approximately how long each takes for 200 items.', 3, 'algorithm 1: 10 milliseconds|algorithm 2: 20 milliseconds|algorithm 3: 40 milliseconds'), ('b', 'State approximately how long algorithm 3 takes for 1000 items.', 1, '1000 milliseconds (1 second)'),
      ('c', 'Explain why Big O notation does not give an exact time.', 1, 'it shows how the time grows with n, and the time itself depends on the computer'))
    Q(A, 1620, '2023 C1 Q5', 'constant time explained, a term learners often misread', 'The function below returns the price of a product.',
      ('a', 'State the growth rate of the time performance, using Big O notation.', 1, 'O(1)'), ('b', 'Explain why the number of products does not affect the time that it takes.', 2, 'there is no loop|the element is read directly by using its index'),
      ('c', 'State the name given to this type of time complexity.', 1, 'constant'), ('d', 'A different function has to look at every product to find the cheapest one. State its growth rate.', 1, 'O(n)'), code=['function getPrice(id)', '    return price[id]', 'end function'])
    Q(G, 1660, '2019 C1 Q5', 'space told apart from time on two versions of one task', 'Two algorithms reverse the order of the n items in an array. Algorithm 1 exchanges items inside the same array, using one extra variable. Algorithm 2 copies the items into a second array of the same size.',
      ('a', 'State the growth rate of the extra memory needed by each algorithm.', 2, 'algorithm 1: O(1)|algorithm 2: O(n)'), ('b', 'State the growth rate of the time for both algorithms.', 1, 'O(n)'), ('c', 'Give one situation in which algorithm 1 would be the better choice.', 1, 'when the array is very large or the computer has little memory'),
      ('d', 'Give one situation in which algorithm 2 would be the better choice.', 1, 'when the original order also has to be kept'))
    Q(G, 1640, '2019 C1 Q5', 'worst and best case for one loop that can stop early', 'A program looks through a list of n words and stops as soon as it finds a word that is spelt wrongly.',
      ('a', 'Describe the best case and state its growth rate.', 2, 'the first word is spelt wrongly|O(1)'), ('b', 'Describe the worst case and state its growth rate.', 2, 'only the last word is wrong, or no word is wrong|O(n)'), ('c', 'State which of the two is normally used to describe an algorithm.', 1, 'the worst case'))
    c = ['set n = 32', 'set steps = 0', 'while (n > 1)', '    set n = n DIV 2', '    set steps = steps + 1', 'end while', 'output steps']; assert out(c) == [5]
    Q(A, 1680, '2024 C1 Q10', 'the halving loop, with the counts done for the learner first', 'The algorithm below is run.',
      ('a', 'State the values of n after each time round the loop.', 2, '16, 8, 4|then 2, 1'), ('b', 'State the output.', 1, '5'), ('c', 'State the output if line 1 is changed to set n = 64.', 1, '6'), ('d', 'State the growth rate of the time performance, using Big O notation.', 1, 'O(log n)'), code=c)
    Q(G, 1590, '2018 C1 Q12', 'comparing two growth rates in a table of small numbers', 'Algorithm X carries out 10n steps and algorithm Y carries out n² steps for n items.',
      ('a', 'State the number of steps carried out by each algorithm when n is 5.', 2, 'X: 50|Y: 25'), ('b', 'State the number of steps carried out by each algorithm when n is 100.', 2, 'X: 1000|Y: 10 000'), ('c', 'State which algorithm should be used for large amounts of data, and its growth rate.', 1, 'X, which is O(n)'))
    Q(A, 1670, '2022 C1 Q5', 'four short pieces of code, one of them a trap with a fixed limit', 'State the growth rate of the time performance of each of the following, using Big O notation. The array a has n elements.',
      ('a', 'for i = 1 to 100\n    output i\nnext i', 1, 'O(1)|!The number of repetitions is always 100 and does not depend on n.'), ('b', 'for i = 0 to n - 1\n    output a[i]\nnext i', 1, 'O(n)'),
      ('c', 'for i = 0 to n - 1\n    for j = 0 to n - 1\n        output a[i] + a[j]\n    next j\nnext i', 1, 'O(n²)'), ('d', 'output a[0] + a[n - 1]', 1, 'O(1)'), ('e', 'Explain your answer to part (a).', 1, 'the loop is repeated 100 times for any size of array'))

def structures(B):
    Q = kit(B, 'Data structures', 'rb_ds'); A, R, C = 'Arrays', 'Records', 'Choosing a data structure'
    c = ['for i = 0 to 4', '    set b[i] = a[4 - i]', 'next i', 'output b[0] , b[1] , b[4]']; assert out(c, {'a': [3, 8, 1, 6, 2], 'b': [0] * 5}) == [(2, 6, 3)]
    Q(A, 1640, '2022 C1 Q3', 'copying into a second array in the opposite order', 'The array a holds 3, 8, 1, 6, 2, from index 0 to index 4. The array b is the same size.',
      ('a', 'State the contents of b after the algorithm below has been run.', 2, '2, 6, 1|then 8, 3'), ('b', 'State the element of a that is copied when i is 1.', 1, 'a[3]'), ('c', 'State the purpose of the algorithm.', 1, 'it copies the array in reverse order'), code=c[:3])
    T = [[4, 7, 2], [5, 5, 9]]; c = ['set total = 0', 'for c = 0 to 2', '    set total = total + sales[1, c]', 'next c', 'output total']; assert out(c, {'sales': T}) == [19]
    Q(A, 1650, '2023 C1 Q2', 'one row of a small table added up', 'The two-dimensional array sales holds the number of cars sold by two people in three months, as shown in Figure 1. The first index is the row.',
      ('a', 'State the value of sales[0, 2].', 1, '2'), ('b', 'State the element that holds 7.', 1, 'sales[0, 1]'), ('c', 'State the output of the algorithm below and what it represents.', 2, '19|the number of cars sold by the second person (row 1) in the three months'),
      ('d', 'State the change to line 3 that gives the total for the first person.', 1, 'use sales[0, c]'), code=c, diagram=table(['', '0', '1', '2'], [['0'] + T[0], ['1'] + T[1]], 'Figure 1'))
    Q(R, 1610, '2022 C1 Q2', 'record, field and key on one example', 'A vet stores the following for each animal: name, type, date of birth, weight and whether it has been vaccinated.',
      ('a', 'State a suitable data type for weight and for whether it has been vaccinated.', 2, 'real|Boolean'), ('b', 'Explain why a record is more suitable than an array for the details of one animal.', 2, 'the fields have different data types|all of the elements of an array have the same data type'),
      ('c', 'State how the details of 500 animals could be held.', 1, 'in an array of records (or a file of records)'), ('d', 'Explain why name should not be used to identify an animal.', 1, 'two animals could have the same name'))
    Q(C, 1590, '2020 C1 Q7', 'four short uses, each with one clear answer', 'State the data structure that a program would use in each case.',
      ('a', 'To hold the pages that a user has visited, so that the back button returns to the last one.', 1, 'stack'), ('b', 'To hold jobs that are waiting for a printer, first come, first served.', 1, 'queue'), ('c', 'To hold the 52 weekly totals for a year.', 1, '(one-dimensional) array'),
      ('d', 'To hold the parents and the grandparents of a person.', 1, '(binary) tree'), ('e', 'To hold the squares of a chess board.', 1, 'two-dimensional array'))
    Q(A, 1600, '2022 C1 Q1', 'what an array is and what it cannot do', 'A program stores the ages of 30 pupils.',
      ('a', 'Explain two advantages of using an array instead of 30 separate variables.', 2, 'a loop can be used to process all of the ages|only one identifier is needed|the code is shorter and easier to change'), ('b', 'The array is declared with indexes from 0 to 29. State what happens when the program tries to use the element with index 30.', 1, 'there is an error, because the index is out of range'),
      ('c', 'Six more pupils join the class. Explain why this is a problem for a static array.', 1, 'its size is fixed when the program is written, so there is no room for them'), ('d', 'State one simple way of avoiding the problem in part (c).', 1, 'declare the array larger than is needed, or use a dynamic structure such as a linked list'))
    c = ['set k = 0', 'for i = 0 to 5', '    if (a[i] <> 0) then', '        set a[k] = a[i]', '        set k = k + 1', '    end if', 'next i', 'output k']; assert out(c, {'a': [5, 0, 7, 0, 0, 9]}) == [3]
    Q(A, 1670, '2023 C1 Q2', 'moving elements down inside one array', 'The array a holds 5, 0, 7, 0, 0, 9, from index 0 to index 5. The algorithm below is run.',
      ('a', 'State the output.', 1, '3'), ('b', 'State the contents of the first three elements at the end.', 2, '5, 7|9'), ('c', 'State what the algorithm does.', 1, 'it moves the values that are not 0 to the front of the array, in the same order'), ('d', 'State the value of a[5] at the end, and explain why.', 1, '9, because the element has been copied and not cleared'), code=c)
    Q(A, 1620, 'SAM C1 Q1', 'two and three dimensions chosen for a described set of data', 'A school has 5 blocks. Each block has 3 floors and each floor has 12 rooms. The number of seats in every room is stored.',
      ('a', 'State the number of dimensions of a suitable array.', 1, '3'), ('b', 'State the number of elements in the array.', 1, '5 x 3 x 12 = 180'), ('c', 'The first index of every dimension is 0. State the element for the last room on the top floor of the first block.', 2, 'seats[0, 2, 11]|!Award 1 mark for two correct indexes.|the indexes are in the order block, floor, room'),
      ('d', 'State the number of nested loops that are needed to add up all of the seats.', 1, '3'))
    Q(R, 1660, 'SAM C1 Q1', 'the dot notation used three times', 'The array car holds 40 records, from index 0 to index 39. Each record has the fields make, price and sold. The field sold is Boolean.',
      ('a', 'Write the statement that outputs the make of the first car.', 1, 'output car[0].make'), ('b', 'Write the statement that takes £500 off the price of the last car.', 1, 'set car[39].price = car[39].price - 500'),
      ('c', 'Write a condition that is TRUE when car i has not been sold and costs less than £2000.', 2, 'car[i].sold = FALSE|AND car[i].price < 2000'), ('d', 'Write the statement that records that car i has been sold.', 1, 'set car[i].sold = TRUE'))
    Q(C, 1680, '2021 C1 Q2', 'array against linked list on three fixed tasks', 'A list of 1000 names could be held in an array or in a linked list. State which is better for each task and give a reason.',
      ('a', 'Reading the 500th name.', 2, 'array|it can be read directly by using its index, but a linked list has to be followed from the start'), ('b', 'Adding a name in the middle of the list.', 2, 'linked list|only pointers are changed, but the names after it in an array have to be moved'), ('c', 'Using as little memory as possible for exactly 1000 names.', 1, 'array, because no pointers are stored'))

def stacks(B):
    Q = kit(B, 'Stacks and queues', 'rb_stq'); ST, QU = 'Stacks', 'Queues'
    Q(ST, 1580, '2018 C1 Q7', 'definitions and one everyday picture', 'A stack is a data structure.',
      ('a', 'State what is meant by LIFO.', 1, 'last in, first out'), ('b', 'State the names of the operations that add an item to a stack and remove an item from it.', 2, 'push|pop'), ('c', 'State what is meant by the top of a stack.', 1, 'the item that was added most recently, which is the next one to be removed'),
      ('d', 'State the error that is caused by removing an item from an empty stack.', 1, 'stack underflow'))
    Q(QU, 1580, '2019 C1 Q12', 'definitions, and the two pointers', 'A queue is a data structure.',
      ('a', 'State what is meant by FIFO.', 1, 'first in, first out'), ('b', 'State the purpose of the front pointer and of the rear pointer.', 2, 'front: shows the next item to be removed|rear: shows the last item that was added (or the next free place)'), ('c', 'Give two uses of a queue in a computer system.', 2, 'jobs waiting for a printer|key presses in a keyboard buffer|processes waiting for the processor|messages waiting to be sent'))
    Q(ST, 1630, '2018 C1 Q7', 'the array and the pointer after each step', 'A stack is held in an array called s, with indexes 0 to 4. The variable top holds the index of the top item, and is -1 when the stack is empty. The stack is empty. These operations are carried out: push K, push L, push M, pop, push N.',
      ('a', 'State the value of top after push M.', 1, '2'), ('b', 'State the contents of the stack at the end, from the bottom to the top.', 2, 'K, L|then N'), ('c', 'State the index at which N is stored.', 1, '2'), ('d', 'State how many more items can be pushed before the stack is full.', 1, '2'))
    Q(QU, 1640, '2019 C1 Q12', 'the pointers of a simple queue, and the space it wastes', 'A queue is held in an array called q, with indexes 0 to 5. The names Ann, Bob, Cat and Dan have been added, starting at index 0.',
      ('a', 'State the indexes of the front and the rear items.', 1, 'front 0 and rear 3'), ('b', 'Two items are removed. State which names are removed and the new index of the front item.', 2, 'Ann and Bob|2'), ('c', 'Eve and Fay are added. Explain why there is a problem when Gil is added, although there are free elements in the array.', 2, 'the rear is at the last index, 5|the free elements are at the beginning, before the front'),
      ('d', 'State the name of a type of queue that solves this problem.', 1, 'circular queue'))
    c = ['if (top = 4) then', '    output "Full"', 'else', '    set top = top + 1', '    set s[top] = item', 'end if']
    Q(ST, 1650, '2018 C1 Q7', 'the push algorithm of the real papers, read a line at a time', 'The algorithm below adds an item to a stack that is held in the array s, with indexes 0 to 4.',
      ('a', 'State the purpose of line 1.', 1, 'it checks whether the stack is full'), ('b', 'State the name given to the error that line 1 prevents.', 1, 'stack overflow'), ('c', 'Explain why line 4 must be carried out before line 5.', 1, 'the new item has to go in the next free element and not replace the present top item'),
      ('d', 'State the value of top when the stack is empty, giving a reason.', 2, '-1|so that the first item is stored at index 0'), code=c)
    Q(QU, 1660, '2024 C1 Q7', 'a stack and a queue given the same data, compared by what comes out', 'The letters T, R, A, P are added, in this order, to an empty stack and to an empty queue.',
      ('a', 'All of the letters are removed from the queue. State the order in which they come out.', 1, 'T, R, A, P'), ('b', 'All of the letters are removed from the stack. State the order in which they come out.', 1, 'P, A, R, T'),
      ('c', 'State which of the two would be used to reverse a word, and explain why.', 2, 'the stack|the last letter that is added is the first to be removed'), ('d', 'State which of the two would be used for callers to a helpline, and explain why.', 2, 'the queue|the caller who has waited the longest is answered first'))
    c = ['push 1', 'push 2']; s = []
    for x in (5, 2, 8): s.append(x)
    a, b = s.pop(), s.pop(); s.append(a + b); assert s == [5, 10]
    Q(ST, 1670, '2021 C1 Q7', 'a stack used for one small calculation', 'A calculator uses a stack. These steps are carried out on an empty stack: push 5, push 2, push 8, add, multiply. Add and multiply each pop two numbers and push the answer.',
      ('a', 'Show the contents of the stack before add is carried out.', 1, '5, 2, 8, with 8 at the top'), ('b', 'Show the contents of the stack after add.', 1, '5, 10, with 10 at the top'), ('c', 'Show the contents of the stack after multiply.', 1, '50'), ('d', 'State what would happen if there were a third operation, and why.', 2, 'an error (stack underflow)|two numbers are needed, but only one is left on the stack'))
    Q(QU, 1620, '2019 C1 Q12', 'why peripherals are given a queue at all', 'Ten computers in an office share one printer.',
      ('a', 'Explain why a queue is used for the documents that are sent to the printer.', 2, 'the printer is much slower than the computers, and can print only one document at a time|a queue makes sure that they are printed in the order in which they were sent'),
      ('b', 'Describe what happens to the queue when a document has been printed.', 1, 'it is removed from the front, and the next document becomes the front of the queue'), ('c', 'The manager wants urgent documents to be printed first. State the type of queue that is needed and describe how it differs from an ordinary queue.', 2, 'a priority queue|items with a higher priority are removed before items that joined earlier'))
    Q(ST, 1610, '2018 C1 Q7', 'the uses of a stack inside a computer', 'Stacks are used by the system software of a computer.',
      ('a', 'Describe how a stack is used when a program calls a subprogram.', 2, 'the return address (and the local variables) are pushed when it is called|they are popped when it ends, so that the program carries on from the right place'), ('b', 'Explain why a stack is suitable when one subprogram calls another.', 1, 'the last subprogram to be called is the first to finish'), ('c', 'Describe one use of a stack in a word processor.', 1, 'undo: each action is pushed, and the most recent one is popped when the user clicks undo'))
    Q(QU, 1680, '2019 C1 Q12', 'a circular queue with only one wrap', 'A circular queue is held in an array with indexes 0 to 4. The front item is at index 3 and there are 2 items in the queue.',
      ('a', 'State the index of the last item in the queue.', 1, '4'), ('b', 'A new item is added. State the index at which it is stored, and explain why.', 2, '0|after the last index, the queue continues at the beginning of the array'), ('c', 'One item is removed. State the new index of the front item.', 1, '4'), ('d', 'State the number of items that are now in the queue.', 1, '2'))

def lists(B):
    Q = kit(B, 'Linked lists', 'rb_ll'); LL = 'Linked lists'
    T = table(['Index', 'data', 'next'], [[0, 'Cardiff', 3], [1, 'Bangor', 0], [2, 'Tenby', -1], [3, 'Swansea', 2]], 'Figure 1 (start = 1)')
    Q(LL, 1640, '2021 C1 Q1', 'following pointers, then one insertion at the front', 'A linked list of towns is held in two arrays, as shown in Figure 1. A next value of -1 marks the end of the list.',
      ('a', 'List the towns in the order in which they are linked.', 2, 'Bangor, Cardiff|then Swansea, Tenby'), ('b', 'State the number of pointers that are followed, including start, to reach Tenby.', 1, '4'), ('c', 'Aberaeron is stored at index 4 and must be the first town in the list. State the value of next[4] and the new value of start.', 2, 'next[4] = 1|start = 4'), diagram=T)
    Q(LL, 1660, '2023 C1 Q7', 'delete done with one pointer, described in order', 'A linked list holds Ant, Bee, Cow, Dog, in this order.',
      ('a', 'Describe the change that deletes Cow from the list.', 2, 'the pointer of Bee is changed|so that it points to Dog'), ('b', 'Describe the change that deletes Ant from the list.', 1, 'the start pointer is changed to point to Bee'), ('c', 'Explain why the program has to remember the node before Cow while it searches for Cow.', 1, 'it is the pointer in that node that must be changed'),
      ('d', 'State what should be done with the memory that was used by a deleted node.', 1, 'it should be released, or added to a list of free nodes, so that it can be used again'))

def trees(B):
    Q = kit(B, 'Trees', 'rb_tree'); BT, TT = 'Binary trees', 'Tree traversals'
    ks = [50, 25, 75, 10, 35, 90]; t = build(ks); assert order(t, 'in') == sorted(ks); pre, post = order(t, 'pre'), order(t, 'post')
    Q(TT, 1640, '2021 C1 Q7', 'the three traversals of a drawn tree', 'Figure 1 shows a binary tree.',
      ('a', 'State the output of a pre-order traversal.', 2, L(pre[:3]) + '|then ' + L(pre[3:])), ('b', 'State the output of an in-order traversal.', 2, L(sorted(ks)[:3]) + '|then ' + L(sorted(ks)[3:])), ('c', 'State the output of a post-order traversal.', 2, L(post[:3]) + '|then ' + L(post[3:])), diagram=dict(tree_svg(t), alt='Figure 1'))
    ks = [30, 12, 45, 6, 20, 60]; t = build(ks)
    Q(BT, 1600, '2017 C1 Q11', 'the vocabulary of a tree on a drawing', 'Figure 1 shows a binary search tree.',
      ('a', 'State the root node.', 1, '30'), ('b', 'State the leaf nodes.', 1, '6, 20 and 60'), ('c', 'State the parent of 20 and the children of 30.', 2, '12|12 and 45'), ('d', 'State the number of nodes in the left sub-tree of the root.', 1, '3'), ('e', 'State the value that is found by always going left from the root, and what is special about it.', 1, '6, which is the smallest value in the tree'), diagram=dict(tree_svg(t), alt='Figure 1'))
    Q(BT, 1650, '2018 C1 Q11', 'where a new value goes, with the comparisons written out', 'The numbers 40, 20, 60, 50 are added, in this order, to an empty binary search tree. Smaller numbers go to the left.',
      ('a', 'Draw the tree.', 2, '40 at the root, with 20 on its left and 60 on its right|50 on the left of 60'), ('b', 'The number 55 is added. State the numbers that it is compared with, and where it is placed.', 2, '40, 60, 50|on the right of 50'), ('c', 'State the traversal that outputs the numbers in ascending order.', 1, 'in-order'))
    T = table(['Index', 'left', 'data', 'right'], [[0, 1, 'M', 2], [1, 3, 'F', -1], [2, -1, 'T', -1], [3, -1, 'B', -1]], 'Figure 1')
    Q(BT, 1660, '2018 C1 Q11', 'the array form read back into a drawing', 'A binary tree is held in arrays, as shown in Figure 1. The root is at index 0, and -1 shows that there is no node.',
      ('a', 'Draw the tree.', 3, 'M at the root|F on the left of M and T on the right of M|B on the left of F'), ('b', 'State which nodes are leaves, and how the arrays show this.', 2, 'T and B|both of their pointers are -1'), ('c', 'The letter H is added at index 4. State the one pointer that changes and its new value.', 1, 'the right pointer of F (index 1) becomes 4'), diagram=T)
    Q(BT, 1610, '2017 C1 Q11', 'why a tree, against a list, for the business in the stem', 'A shop holds its products in a binary search tree, with the product name as the key.',
      ('a', 'Describe how the shop would search the tree for a product.', 3, 'compare the name with the root|go left if the name comes before it, or right if it comes after|repeat until the name is found or there is no node'), ('b', 'Explain why this is usually faster than searching an unsorted list.', 1, 'about half of the remaining nodes are ignored after each comparison'), ('c', 'State one disadvantage of using a binary tree.', 1, 'memory is needed for two pointers in every node, or the tree can become unbalanced'))
    Q(TT, 1670, '2017 C1 Q9', 'the order of the three steps in each traversal', 'Each traversal of a binary tree has three steps. Step L: traverse the left sub-tree. Step R: traverse the right sub-tree. Step O: output the node.',
      ('a', 'State the order of the steps in a pre-order, an in-order and a post-order traversal.', 3, 'pre-order: O, L, R|in-order: L, O, R|post-order: L, R, O'), ('b', 'State which traversal outputs the root last.', 1, 'post-order'), ('c', 'State the order of the steps that would output a binary search tree in descending order.', 1, 'R, O, L'))
    Q(BT, 1630, '2026 C1 Q9', 'words as keys, only the comparisons asked', 'The words pit, lap, tyre, box, race are added, in this order, to an empty binary search tree. Words that come earlier in the alphabet go to the left.',
      ('a', 'State the word at the root.', 1, 'pit'), ('b', 'State the words that race is compared with, and its position.', 2, 'pit, then tyre|on the left of tyre'), ('c', 'State the number of levels in the tree.', 1, '3'), ('d', 'State the words that are compared in a search for flag, and how the search ends.', 2, 'pit, lap, box|there is no node on the right of box, so flag is not in the tree'))

def software(B):
    Q = kit(B, 'Software development', 'rb_sdev')
    Q('Implementation', 1610, '2024 C1 Q12', 'a changeover method chosen for each of three businesses', 'Suggest a suitable method of changeover for each of the following and give a reason.',
      ('a', 'A hospital is replacing the system that stores the medicines given to patients.', 2, 'parallel|the old system can still be used if the new one fails'), ('b', 'A shop with 200 branches is replacing its tills.', 2, 'pilot|problems can be found in one branch before the others change'), ('c', 'A small office is replacing the program that prints address labels.', 2, 'direct|it is quick and cheap, and a failure would not be serious'))
    Q('Analysis', 1600, '2018 C1 Q3', 'one advantage and one drawback of each method of investigation', 'An analyst is finding out how a library works.',
      ('a', 'Give one advantage and one disadvantage of interviewing the staff.', 2, 'advantage: questions can be followed up to get more detail|disadvantage: it takes a long time'), ('b', 'Give one advantage and one disadvantage of giving a questionnaire to borrowers.', 2, 'advantage: the views of a large number of people can be collected quickly|disadvantage: people may not return it, or may not understand a question'),
      ('c', 'Give one advantage and one disadvantage of observing the staff at work.', 2, 'advantage: the analyst sees what really happens|disadvantage: people may work differently when they are being watched'))
    Q('Compilation', 1620, '2023 C1 Q11', 'compiler and interpreter on the points that schemes reward', 'A program can be translated by a compiler or by an interpreter.',
      ('a', 'State two differences between a compiler and an interpreter.', 2, 'a compiler translates the whole program before it is run, but an interpreter translates one line at a time|a compiler produces object code that can be saved, but an interpreter does not|a compiler lists all of the errors together, but an interpreter stops at the first one'),
      ('b', 'Explain why a compiler is used for a program that is going to be sold.', 2, 'the customer does not need the source code or a translator|the program runs faster because it has already been translated'), ('c', 'Explain why an interpreter is useful while a program is being written.', 1, 'part of a program can be run and tested without translating all of it'))
    Q('Methodologies', 1640, '2020 C1 Q8', 'the stages of the waterfall model with one task in each', 'A company follows the waterfall approach to develop a new system.',
      ('a', 'State the stage in which each of these tasks is carried out: drawing the screen layouts, finding out what the users need, writing the code, checking the system with test data.', 4, 'design|analysis|implementation (coding)|testing'), ('b', 'State one disadvantage of this approach if the users change their minds.', 1, 'earlier stages have to be repeated, which is slow and expensive'))
    Q('Documentation', 1590, '2023 C1 Q3', 'user and maintenance documents sorted', 'State whether each of the following belongs in the user documentation or in the maintenance documentation.',
      ('a', 'Instructions for installing the program.', 1, 'user documentation'), ('b', 'A list of the variables and their data types.', 1, 'maintenance documentation'), ('c', 'An explanation of the error messages.', 1, 'user documentation'), ('d', 'The test plan and the results of testing.', 1, 'maintenance documentation'),
      ('e', 'Explain why a company keeps maintenance documentation although the original programmers still work there.', 1, 'they may leave, or they may forget how the program works'))
    Q('Design', 1650, 'SAM C1 Q12', 'the parts of a design, each for a named system', 'A school is designing a system in which parents book appointments with teachers.',
      ('a', 'Suggest two items of data that would be input and a suitable validation check for each.', 4, 'the date of the evening|range check, or a check that the date is one on which appointments are offered|the email address of the parent|format check or presence check'), ('b', 'Suggest one output from the system.', 1, 'a list of appointments for each parent or teacher, or an email that confirms a booking'),
      ('c', 'State one feature that would make the system easy to use on a phone.', 1, 'large buttons, a simple layout or choosing from lists instead of typing'))
    Q('Version management', 1660, '2022 C1 Q8', 'version control in a small team, by what goes wrong without it', 'Three programmers are working on the same program. They send files to each other by email.',
      ('a', 'Describe two problems that could happen.', 2, 'two people change the same file, and one set of changes is lost|nobody is sure which file is the latest version|a mistake cannot be undone because the old version was replaced'), ('b', 'Describe three things that version management software does to help.', 3, 'it keeps every version of each file|it records who made each change, when and why|it lets the programmers go back to an earlier version|it warns them when two people have changed the same part of a file'))

def boolean(B):
    Q = kit(B, 'Boolean logic', 'rb_bool'); BL, TT, SI = 'Boolean laws', 'Truth tables', 'Boolean simplification'
    import itertools
    def tt(f): return [int(bool(f(a, b))) for a, b in itertools.product((0, 1), repeat=2)]
    assert tt(lambda a, b: a and not b) == [0, 0, 1, 0] and tt(lambda a, b: not (a or b)) == [1, 0, 0, 0] and tt(lambda a, b: a != b) == [0, 1, 1, 0]
    Q(TT, 1590, '2020 C1 Q4', 'three gates known from their outputs', 'Complete truth tables for two inputs, A and B, taking the inputs in the order 00, 01, 10, 11.',
      ('a', 'State the outputs of A AND B, A OR B and A XOR B.', 3, 'AND: 0, 0, 0, 1|OR: 0, 1, 1, 1|XOR: 0, 1, 1, 0'), ('b', 'State the outputs of A NOR B.', 1, '1, 0, 0, 0'), ('c', 'State the outputs of A.NOT(B).', 1, '0, 0, 1, 0'))
    Q(TT, 1640, '2023 C1 Q4', 'a real situation turned into an expression and a table', 'An alarm, X, sounds when the system is switched on, S, and either the door, D, or the window, W, is open. A value of 1 means on or open.',
      ('a', 'Write a Boolean expression for X.', 2, 'S AND ...|... (D OR W)|!Accept S.(D + W) or S.D + S.W.'), ('b', 'State the value of X when S = 1, D = 0 and W = 1.', 1, '1'), ('c', 'State the value of X when S = 0, D = 1 and W = 1, and explain why.', 2, '0|the system is switched off, and AND needs both parts to be 1'),
      ('d', 'State the number of rows in a truth table with three inputs, and the number of rows here in which X is 1.', 2, '8|3'))
    Q(BL, 1610, '2023 C1 Q6', 'the laws named from an example of each', 'State the name of the law or identity that is used in each step.',
      ('a', 'A + B = B + A', 1, 'commutative law'), ('b', 'A.(B + C) = A.B + A.C', 1, 'distributive law'), ('c', 'NOT(A + B) = NOT(A).NOT(B)', 1, "De Morgan's law"), ('d', '(A + B) + C = A + (B + C)', 1, 'associative law'), ('e', 'NOT(NOT(A)) = A', 1, 'double negation (involution)'))
    ok = all(((a and b) or (a and not b)) == a for a in (0, 1) for b in (0, 1)); assert ok
    Q(SI, 1660, '2022 C1 Q2', 'two short simplifications of two steps each, before the five-mark ones', 'Clearly showing each step, simplify the following Boolean expressions using Boolean algebra and identities.',
      ('a', 'A.B + A.NOT(B)', 3, 'A.(B + NOT(B))|A.1|A'), ('b', 'B.(NOT(B) + C)', 3, 'B.NOT(B) + B.C|0 + B.C|B.C'))
    for a, b in itertools.product((0, 1), repeat=2): assert int(not ((not a) or b)) == int(a and not b) and int(not ((not a) and (not b))) == int(a or b)
    Q(SI, 1680, '2020 C1 Q2', "De Morgan's law used once in each part", "Use De Morgan's law to simplify each of the following expressions, showing each step.",
      ('a', 'NOT(NOT(A) + B)', 2, 'NOT(NOT(A)).NOT(B)|A.NOT(B)'), ('b', 'NOT(NOT(A).NOT(B))', 2, 'NOT(NOT(A)) + NOT(NOT(B))|A + B'), ('c', 'NOT(A.B) + A', 3, 'NOT(A) + NOT(B) + A|1 + NOT(B)|1'))
    assert all((not (a and b)) or a for a in (0, 1) for b in (0, 1))
    Q(BL, 1650, 'SAM C1 Q2', 'spotting the mistake in a line of algebra', 'A student simplifies A.(A + B) + B.NOT(B) like this:\nLine 1: A.A + A.B + B.NOT(B)\nLine 2: A + A.B + 1\nLine 3: 1',
      ('a', 'State the law that is used in line 1.', 1, 'distributive law'), ('b', 'State the mistake in line 2 and write the correct line.', 2, 'B.NOT(B) is 0 and not 1|A + A.B + 0'), ('c', 'Complete the simplification.', 2, 'A.(1 + B)|A'))

def law(B):
    Q = kit(B, 'Legal and ethical issues', 'rb_law'); LS, LG, S2, ET = 'Legislation scenarios', 'Legislation', 'Legislation and society', 'Ethics'
    Q(LS, 1600, '2022 C1 Q12', 'three offences of one Act told apart', 'The Computer Misuse Act 1990 created several offences. State the offence that has been committed in each case.',
      ('a', "An employee uses a colleague's password to look at their emails, out of curiosity.", 2, 'unauthorised access to computer material|the employee did not have permission to use the account'), ('b', 'A person breaks into the system of a bank to find account numbers, so that they can steal money.', 2, 'unauthorised access with intent to commit a further offence|the person planned to steal'),
      ('c', 'A former employee logs in and deletes the records of customers.', 2, 'unauthorised modification of (or impairing) computer material|data has been changed or destroyed without permission'))
    Q(LG, 1620, '2024 C1 Q3', 'one Act that learners often leave out: copyright', 'The Copyright, Designs and Patents Act 1988 applies to software.',
      ('a', 'State two actions that this Act makes illegal.', 2, 'copying software without the permission of the owner|sharing or selling copies|installing a program on more computers than the licence allows|using code or images from someone else without permission'), ('b', 'Explain what is meant by a software licence.', 2, 'an agreement between the owner of the software and the user|it sets out how the software may be used, such as the number of computers'),
      ('c', 'State two effects of software piracy on the company that wrote the program.', 2, 'it loses income|it has less money for new products or jobs may be lost|prices may rise for customers who pay'))
    Q(S2, 1610, '2024 C1 Q3', 'rights over personal data, one mark for each right used', 'A gym holds the name, the address, the weight and the attendance of each member.',
      ('a', 'State which item is the most sensitive, giving a reason.', 1, 'weight, because it is about the health of the member'), ('b', 'State three rights that a member has over this data under the Data Protection Act 2018.', 3, 'to see the data that is held|to have mistakes corrected|to have the data deleted|to object to the way it is used|to be told how it is used'),
      ('c', 'The gym sells the list of names and addresses to a company that makes sports drinks. Explain why this could break the law.', 2, 'the data was collected for a different purpose|the members have not given their consent'))
    Q(ET, 1640, '2023 C1 Q12', 'one development, its good and bad effects on work', 'A supermarket replaces most of its tills with self-service tills.',
      ('a', 'Describe two advantages for the supermarket.', 2, 'fewer staff are needed, so wages cost less|more tills can fit into the same space|the tills can be open at all times'), ('b', 'Describe two disadvantages for customers.', 2, 'some people, such as those with a disability, find them hard to use|there is less contact with staff|they have to do the work themselves and wait for help when there is a problem'),
      ('c', 'Describe one new kind of job that is created by this change.', 1, 'engineers who install and repair the tills, or programmers who write the software'), ('d', 'State what is meant by a moral issue, using this example.', 1, 'a question of what is right or wrong, such as whether it is fair for staff to lose their jobs to save money'))
    Q(LG, 1630, '2022 C1 Q5', 'freedom of information told apart from data protection', 'A resident wants to know how much money a council spent on computers last year, and also what information the council holds about them.',
      ('a', 'State the Act that gives the resident the right to the first piece of information, and explain why it applies to the council.', 2, 'the Freedom of Information Act 2000|the council is a public body'), ('b', 'State the Act that gives the resident the right to the second.', 1, 'the Data Protection Act 2018'),
      ('c', 'Give two reasons why a request to a public body could be refused.', 2, 'it would reveal personal data about someone else|it would harm national security or a criminal investigation|it would cost too much to answer'), ('d', 'State whether the first Act could be used to ask a private company about its spending.', 1, 'no, it applies only to public bodies'))
