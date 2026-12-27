"""Component 1, second round for the topics that were still thin, added on 26 December 2026.
Every listing is run, and every route, count and structure is worked out by a separate program before it goes in."""
import itertools, random
import pseudo
from core import svg_graph
from more import S, Set, essay, SYN
from runs import out, model, number, table, sp
from t_c1_structs2 import follow, dijkstra, route, net, all_routes
from t_c1_theory2 import build, fn
from t_struct import order, tree_svg

def register(B):
    algorithms(B); structures(B); graphs(B); lists(B); procedures(B); searching(B); stacks(B); testing(B); others(B)

def algorithms(B):
    A = Set(B, 'Algorithms', 'altop3').add
    BA, W = 'Algorithm basics', 'Writing algorithms'
    a = ['set n = 1', 'while (n < 50)', '    set n = n * 3', 'end while', 'output n']; assert out(a) == [81]
    A(BA, 1600, '2017 C1 Q10', 'a short loop to follow; the value goes past the limit before the test is made',
      'The algorithm below is run.',
      ('a', 'List the values that n takes, in order.', S(2, '1, 3, 9', '27, 81')),
      ('b', 'State the output, and explain why it is greater than 50.', S(2, '81', 'the condition is tested only before each pass, and 27 was still less than 50')),
      ('c', 'State the number of times that line 2 is carried out.', S(1, '5')), code=number(a))
    A(BA, 1590, '2018 C1 Q9', 'variables, constants and data types chosen for one program',
      'A program for a swimming pool stores the following: the name of a swimmer, the number of lengths swum, the time in seconds to two decimal places, whether or not the swimmer is a member, and the length of the pool, which never changes.',
      ('a', 'State a suitable data type for each of the first four items.', S(4, 'name: string', 'number of lengths: integer', 'time: real', 'member: Boolean')),
      ('b', 'Explain why the length of the pool should be stored as a constant.', S(1, 'its value cannot be changed by mistake while the program is running (or: it has to be changed in only one place)')))
    b = ['set count = 0', 'for i = 1 to 6', '    input temp', '    if (temp < 0) then', '        set count = count + 1', '    end if', 'next i', 'output count']; assert out(b, None, [3, -1, 0, -4, 7, -2]) == [3]
    A(BA, 1580, '2024 C1 Q8', 'a count inside a loop: the purpose stated and one word of the condition changed',
      'The algorithm below is run and the values 3, -1, 0, -4, 7, -2 are input.',
      ('a', 'State the output.', S(1, '3')), ('b', 'State the purpose of the algorithm.', S(1, 'it counts how many of the six temperatures are below 0')),
      ('c', 'State the output for the same data if line 4 is changed to: if (temp <= 0) then.', S(1, '4')),
      ('d', 'Explain why line 1 is needed.', S(1, 'the count must start from 0, otherwise it could hold any value')), code=number(b))
    c = ['input n', 'repeat', '    output n', '    set n = n - 4', 'until (n < 0)']; assert out(c, None, [10]) == [10, 6, 2] and out(c, None, [-3]) == [-3]
    d = ['input n', 'while (n >= 0)', '    output n', '    set n = n - 4', 'end while']; assert out(d, None, [10]) == [10, 6, 2] and out(d, None, [-3]) == []
    A(BA, 1660, '2022 C1 Q3', 'repeat and while compared on the one input for which they differ',
      'Two algorithms are shown below.\nAlgorithm 1:\n' + '\n'.join(c) + '\nAlgorithm 2:\n' + '\n'.join(d),
      ('a', 'State the output of each algorithm when 10 is input.', S(1, 'both: 10, 6, 2')),
      ('b', 'State the output of each algorithm when -3 is input.', S(2, 'algorithm 1: -3', 'algorithm 2: nothing is output')),
      ('c', 'Explain the difference.', S(2, 'the first tests the condition at the end of the loop, so the loop is always carried out at least once', 'the second tests it at the start')))
    e = ['input km', 'set miles = km * 5 / 8', 'if (miles > 100) then', '    output "Take a break"', 'end if', 'output miles']; assert out(e, None, [200]) == ['Take a break', 125.0]
    A(BA, 1570, '2023 C1 Q1', 'input, process and output picked out, then the algorithm used once',
      'The algorithm below is part of a program for drivers.',
      ('a', 'Give the line number of (i) an input, (ii) an assignment and (iii) an output that is not always carried out.', S(3, '(i) line 1', '(ii) line 2', '(iii) line 4')),
      ('b', 'State the output when 200 is input.', S(2, 'Take a break', '125')), code=number(e))
    f = ['set total = 0', 'for hour = 9 to 17', '    input visitors', '    set total = total + visitors', 'next hour', 'output total / 9']; assert len(range(9, 18)) == 9
    A(BA, 1650, '2024 C1 Q8', 'a loop that does not start at 0 or 1: counting its passes is where the slip is made',
      'The algorithm below is used by a museum each day. The number of visitors is input for each hour.',
      ('a', 'State the number of times that the loop is carried out.', S(1, '9')),
      ('b', 'State what is output.', S(1, 'the mean number of visitors in an hour')),
      ('c', 'The museum starts to open at 8. State the two changes that are needed.', S(2, 'line 2: for hour = 8 to 17', 'line 6: output total / 10')),
      ('d', 'Suggest how the algorithm could be written so that only one change would be needed.', S(1, 'store the opening hour in a constant (or count the passes with a variable) and calculate the number of hours from it')), code=number(f))
    ps = ['input n', 'set total = 0', 'for i = 1 to n - 1', '    if (n MOD i = 0) then', '        set total = total + i', '    end if', 'next i', 'if (total = n) then', '    output "Perfect"', 'else if (total > n) then', '    output "Abundant"', 'else', '    output "Deficient"', 'end if']
    assert [out(ps, None, [x])[0] for x in (6, 12, 8, 28)] == ['Perfect', 'Abundant', 'Deficient', 'Perfect']
    A(W, 1880, '2024 C1 Q8', 'factors found with MOD and a three-way decision after the loop',
      'The factors of a number are the whole numbers that divide it exactly. A number is called perfect if its factors, not including the number itself, add up to the number. For example, 6 is perfect because 1 + 2 + 3 = 6. If the total is greater than the number, it is called abundant. If the total is less, it is called deficient.\nWrite an algorithm, in pseudo-code, that inputs a whole number greater than 1 and outputs "Perfect", "Abundant" or "Deficient".',
      scheme=S(7, 'input the number', 'initialise a total to 0', 'loop from 1 to n - 1 (or to n DIV 2)', 'use MOD to test whether each value is a factor', 'add each factor to the total, but not the number itself', 'compare the total with the number after the loop, with all three cases dealt with', 'output one message only'), expl=model(ps))
    dv = ['input d', 'input m', 'input y', 'set days = 31', 'if (m = 4 OR m = 6 OR m = 9 OR m = 11) then', '    set days = 30', 'else if (m = 2) then', '    set days = 28', '    if ((y MOD 4 = 0 AND y MOD 100 <> 0) OR y MOD 400 = 0) then', '        set days = 29', '    end if', 'end if', 'if (m >= 1 AND m <= 12 AND d >= 1 AND d <= days) then', '    output "Valid"', 'else', '    output "Not valid"', 'end if']
    import datetime
    def ok(x, m, y):
        try: datetime.date(y, m, x); return True
        except ValueError: return False
    for x, m, y in itertools.product((0, 1, 28, 29, 30, 31, 32), range(0, 14), (1900, 2000, 2023, 2024)): assert (out(dv, None, [x, m, y]) == ['Valid']) == ok(x, m, y)
    A(W, 1950, '2019 C1 Q10', 'validation whose limit depends on two other values: the logic of leap years is given and has to be coded',
      'The day, month and year of a date are input as three whole numbers. April, June, September and November have 30 days. February has 28 days, or 29 in a leap year. All of the other months have 31. A year is a leap year if it can be divided exactly by 4 but not by 100, or if it can be divided exactly by 400.\nWrite an algorithm, in pseudo-code, that outputs whether or not the date is valid.',
      scheme=S(9, 'input the three numbers', 'test that the month is from 1 to 12', 'set the number of days to 30 for the four short months', 'set the number of days to 28 for February', 'test for a year that is divisible by 4 but not by 100', 'OR divisible by 400, with the conditions grouped correctly', 'use 29 for February in a leap year', 'test that the day is at least 1 and not more than the number of days', 'output one message for every possible input'), expl=model(dv))
    ses = ['if (n = 0) then', '    output "No visits"', 'else', '    set sessions = 1', '    set first = time[0]', '    set longest = 0', '    for i = 1 to n - 1', '        if (time[i] - time[i - 1] > 30) then', '            set sessions = sessions + 1', '            set first = time[i]', '        end if', '        if (time[i] - first > longest) then', '            set longest = time[i] - first', '        end if', '    next i', '    output sessions', '    output longest', 'end if']
    assert out(ses, {'time': [5, 12, 40, 100, 110, 190], 'n': 6}) == [3, 35] and out(ses, {'time': [7], 'n': 1}) == [1, 0] and out(ses, {'time': [], 'n': 0}) == ['No visits']
    A(W, 1970, '2024 C1 Q8', 'two results from one pass over the data, where the start of each group has to be remembered',
      'A website records the time of each click by a user, in minutes from the start of the day. The n times are held in ascending order in the one-dimensional array time. A new visit begins when there are more than 30 minutes between a click and the one before it. The length of a visit is the time from its first click to its last.\nFor example, 5, 12, 40, 100, 110, 190 is three visits, with lengths of 35, 10 and 0 minutes.\nWrite an algorithm, in pseudo-code, that outputs the number of visits and the length of the longest visit. A message should be output if there are no clicks.',
      scheme=S(9, 'test for n = 0 and output a message', 'set the number of visits to 1 for the first click', 'store the time of the first click of the visit', 'loop from the second click to the last', 'compare each time with the one before it', 'when the gap is more than 30, add 1 to the number of visits', 'and store the start of the new visit', 'calculate the length so far and update the longest, so that the last visit is included', 'output both results after the loop'), expl=model(ses))

def structures(B):
    A = Set(B, 'Data structures', 'dstop3').add
    AR, RE, CH = 'Arrays', 'Records', 'Choosing a data structure'
    A(AR, 1570, '2023 C1 Q2', 'indexes that start at 0, the length of the array and an index that does not exist',
      'The one-dimensional array day holds "Mon", "Tue", "Wed", "Thu", "Fri" in this order. The first index is 0.',
      ('a', 'State the value of day[3].', S(1, 'Thu')), ('b', 'State the index of the last element.', S(1, '4')),
      ('c', 'Explain what happens when a program tries to output day[5].', S(1, 'there is no such element, so there is an error (index out of range)')),
      ('d', 'Write a loop that outputs all of the elements.', S(2, 'a loop from 0 to 4', 'output day[i] inside the loop')))
    sw = ['set temp = a[0]', 'set a[0] = a[3]', 'set a[3] = temp', 'set a[1] = a[1] + a[2]']; L = [4, 7, 1, 9]; pseudo.run(sw, {'a': L}); assert L == [9, 8, 1, 4]
    A(AR, 1610, '2023 C1 Q2', 'assignments to elements followed one line at a time',
      'The one-dimensional array a holds 4, 7, 1, 9, from index 0 to index 3. The algorithm below is run.',
      ('a', 'State the contents of the array at the end.', S(3, 'a[0] = 9 and a[3] = 4', 'a[1] = 8', 'a[2] = 1, which has not changed')),
      ('b', 'State the purpose of the first three lines.', S(1, 'they exchange the first and last elements')), code=number(sw))
    A(RE, 1630, '2022 C1 Q2', 'a record used in code: one field read, one changed and one array of records',
      'A library uses a record for each book, with the fields title, author, copies and onLoan. The records are held in the array book.',
      ('a', 'State a suitable data type for title and for copies.', S(2, 'title: string', 'copies: integer')),
      ('b', 'Write a statement that outputs the author of the book at index 12.', S(1, 'output book[12].author')),
      ('c', 'One copy of the book at index 12 is lent to a member. The field onLoan holds the number of copies that are on loan. Write the statement that changes it.', S(1, 'set book[12].onLoan = book[12].onLoan + 1')),
      ('d', 'Write a condition that is TRUE when at least one copy is still in the library.', S(1, 'book[12].onLoan < book[12].copies')))
    A(CH, 1650, '2021 C1 Q2', 'array, linked list, stack or queue: one feature of the data decides each',
      'State the most suitable data structure for each of the following and give a reason.',
      ('a', 'The rainfall for each of the 365 days of a year.', S(2, 'a one-dimensional array', 'the number of items is fixed, and any day can be read directly')),
      ('b', 'The pages that a user has visited, for the Back button of a browser.', S(2, 'a stack', 'the last page to be visited is the first to be shown again')),
      ('c', 'The folders and files on a disk.', S(2, 'a tree', 'each folder can contain other folders below it')))
    A(AR, 1640, '2022 C1 Q3', 'a two-dimensional array designed from its use',
      'A school has 6 year groups, numbered 0 to 5. It records the number of pupils who are absent on each of the 5 days of a week.',
      ('a', 'Describe a suitable two-dimensional array for this data, and state its size.', S(2, 'the first index is the year group and the second is the day (or the other way round)', '6 rows and 5 columns')),
      ('b', 'Write a statement that stores 14 absences for year group 2 on the first day.', S(1, 'set absent[2, 0] = 14')),
      ('c', 'State how many elements must be added to find the total for one year group.', S(1, '5')))
    tr = ['for r = 0 to n - 2', '    for c = r + 1 to n - 1', '        set temp = g[r, c]', '        set g[r, c] = g[c, r]', '        set g[c, r] = temp', '    next c', 'next r']
    G = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]; pseudo.run(tr, {'g': G, 'n': 3}); assert G == [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    A(AR, 1870, '2022 C1 Q3', 'loops over half of a square array; the reason for the limits is worth more than the output',
      'The two-dimensional array g has n = 3 rows and 3 columns, as shown in Figure 1. The first index is the row. The algorithm below is run.',
      ('a', 'Show the contents of the array at the end.', S(3, 'first row: 1, 4, 7', 'second row: 2, 5, 8', 'third row: 3, 6, 9')),
      ('b', 'State the number of exchanges that are made.', S(1, '3')),
      ('c', 'A student changes line 2 to: for c = 0 to n - 1, and line 1 to: for r = 0 to n - 1. State the contents of the array at the end, and explain why.', S(2, 'the array is not changed', 'each pair of elements is exchanged twice, so they return to their first places')), code=number(tr), diagram=table(['', '0', '1', '2'], [[0, 1, 2, 3], [1, 4, 5, 6], [2, 7, 8, 9]], 'Figure 1'))
    rt = ['set last = a[n - 1]', 'for i = n - 1 down to 1', '    set a[i] = a[i - 1]', 'next i', 'set a[0] = last']
    A(AR, 1780, '2023 C1 Q2', 'the direction of a loop that moves data: one direction works and the other destroys it',
      'A sign shows a message that moves one place to the right every second. The last character moves to the front. The characters are held in the one-dimensional array a, which has n elements. The array holds S, A, L, E.',
      ('a', 'Show the contents of the array after one move.', S(1, 'E, S, A, L')),
      ('b', 'A student writes a loop, i from 1 to n - 1, that sets a[i] = a[i - 1]. Show the contents of the array after this loop, and explain what has gone wrong.', S(3, 'S, S, S, S', 'a[1] is overwritten before it has been copied', 'so the first character is copied into every element')),
      ('c', 'Describe the two changes that are needed so that the move is carried out correctly.', S(2, 'store the last character in a variable, and put it in a[0] after the loop', 'make the loop go from the end of the array to the start')))
    ms = ['set ok = TRUE', 'for r = 0 to 8', '    for d = 1 to 9', '        set seen[d] = FALSE', '    next d', '    for c = 0 to 8', '        set d = grid[r, c]', '        if (seen[d] = TRUE) then', '            set ok = FALSE', '        end if', '        set seen[d] = TRUE', '    next c', 'next r', 'output ok']
    g = [[(3 * (r % 3) + r // 3 + c) % 9 + 1 for c in range(9)] for r in range(9)]; assert out(ms, {'grid': g, 'seen': [False] * 10}) == [True]
    g[4][2] = g[4][7]; assert out(ms, {'grid': g, 'seen': [False] * 10}) == [False]
    A(AR, 1960, '2024 C1 Q8', 'an array used as a set of flags that must be reset for each row; the reset is what most answers forget',
      'A number puzzle is held in the two-dimensional array grid, which has 9 rows and 9 columns. Every element holds a whole number from 1 to 9. In a correct solution, no number appears twice in the same row.',
      ('a', 'Write an algorithm, in pseudo-code, that outputs TRUE if every row is correct and FALSE if any row is not.', S(7, 'a loop through the 9 rows', 'reset the record of the numbers that have been seen at the start of each row', 'a loop through the 9 columns', 'test whether the number has already been seen in this row', 'record FALSE when it has, without this being changed back to TRUE later', 'mark the number as seen, using the number as the index', 'output one result after both loops')),
      ('b', 'Describe the change that is needed to test the columns.', S(1, 'exchange the two indexes: grid[c, r]')),
      ('c', 'Explain why this method needs fewer comparisons than comparing each number with the others in its row.', S(1, 'each number is looked up once, so there are 9 tests in a row and not 36')), expl=model(ms))
    jn = ['for i = 0 to n - 1', '    set total = 0', '    for j = 0 to m - 1', '        if (sale[j].memberID = member[i].id) then', '            set total = total + sale[j].amount', '        end if', '    next j', '    if (total > 100) then', '        output member[i].name', '    end if', 'next i']
    from types import SimpleNamespace as N
    M = [N(id=1, name='Al'), N(id=2, name='Bo'), N(id=3, name='Cy')]; SL = [N(memberID=2, amount=70), N(memberID=1, amount=90), N(memberID=2, amount=45), N(memberID=1, amount=10)]
    assert out(jn, {'member': M, 'sale': SL, 'n': 3, 'm': 4}) == ['Bo']
    A(RE, 1930, '2022 C1 Q2', 'two arrays of records linked by a key, as in a database, but searched with loops',
      'A club shop holds n members in the array member, with the fields id and name. It holds m sales in the array sale, with the fields memberID and amount. A member can have any number of sales, including none.\nWrite an algorithm, in pseudo-code, that outputs the name of every member whose sales come to a total of more than £100.',
      scheme=S(7, 'an outer loop through the members', 'reset the total to 0 for each member', 'an inner loop through all of the sales', 'compare the memberID of the sale with the id of the member', 'add the amount to the total when they match', 'test the total after the inner loop has ended', 'output the name, using the field of the record'), expl=model(jn))
    A(CH, 1950, '2020 C1 Q7', 'structures for a whole program as a banded answer, where data moves from one to another',
      'A programmer is writing a program for a post office. Customers take a ticket and wait to be called. The program must find a parcel from its 12-character code. It must also keep the number of customers served at each of 6 counters in every hour of the day, and let the staff undo their last few actions.\nDiscuss the data structures that would be suitable.' + SYN,
      scheme=essay(9, 'A structure is chosen for each task and compared with an alternative, with correct technical detail such as pointers, hashing and indexes.',
        'a queue is suitable for the tickets, because the first customer to arrive is the first to be served', 'a circular queue uses the space of customers who have left', 'if there are different services, a separate queue could be used for each', 'a hash table is suitable for the parcels, because the key gives the location directly', 'collisions must be dealt with, for example by using the next free location', 'the table should have more space than is needed, so that collisions are rare', 'a sorted array with a binary search is O(log n), but adding a parcel means moving others', 'a binary tree lets parcels be added without moving others', 'a two-dimensional array with 6 rows and a column for each hour is suitable for the counters', 'its size is fixed, and any element can be read directly from the counter and the hour', 'a stack is suitable for undo, because the last action is the first to be undone', 'a record can hold the details of one parcel, because they have different data types', 'the program must test for an empty queue and an empty stack'))

def graphs(B):
    A = Set(B, 'Graph and path algorithms', 'grtop3').add
    SP, GR = 'Shortest path', 'Graphs'
    P5 = {'A': (0, 50), 'B': (40, 0), 'C': (40, 100), 'D': (80, 0), 'E': (100, 80)}
    e = [('A', 'B', 3), ('A', 'C', 8), ('B', 'C', 4), ('B', 'D', 7), ('C', 'E', 5), ('D', 'E', 2)]; adj = net(e); rs = sorted((c, ''.join(r)) for r, c in all_routes(adj, 'A', 'E'))
    assert rs == [(12, 'ABCE'), (12, 'ABDE'), (13, 'ACE'), (21, 'ACBDE')]
    A(SP, 1580, '2018 C1 Q6', 'routes added up from a small drawing',
      'Figure 1 shows the time, in minutes, to walk along the paths of a park.',
      ('a', 'Calculate the time taken for each of these routes: (i) A-C-E, (ii) A-B-D-E, (iii) A-B-C-E.', S(3, '(i) 13', '(ii) 12', '(iii) 12')),
      ('b', 'State the shortest time from A to E, and explain why a program could output either of two routes.', S(2, '12 minutes', 'two routes have the same lowest time')), diagram=svg_graph(P5, e))
    A(GR, 1610, '2018 C1 Q6', 'the parts of a graph read from a list of links',
      'Six computers, P to U, are joined by these cables: P-Q, P-R, Q-R, R-S, S-T, S-U, T-U.',
      ('a', 'Draw the graph.', S(2, 'six nodes with correct labels', 'seven edges, all correct')),
      ('b', 'State the number of cables that are joined to S.', S(1, '3')),
      ('c', 'State the one cable whose failure would divide the network into two parts, and list the computers in each part.', S(2, 'R-S', 'P, Q, R and S, T, U')))
    A(GR, 1640, '2018 C1 Q6', 'three situations: directed or not, weighted or not',
      'State whether each of the following should be represented by a directed or an undirected graph, and whether the edges need weights. Give a reason for each.',
      ('a', 'Which pupils follow which others on a social media site.', S(2, 'directed, because A can follow B when B does not follow A', 'no weights, because only the link matters')),
      ('b', 'The lengths of the pipes between the taps in a garden.', S(2, 'undirected, because a pipe has the same length in both directions', 'weights, because the lengths are needed')))
    A(SP, 1650, '2026 C1 Q10', 'uses of path algorithms, with the meaning of cost in each',
      'Shortest path algorithms are used in sat navs, in routers and in computer games.',
      ('a', 'State what the nodes and the costs could represent in each of these three uses.', S(6, 'sat nav: nodes are junctions (or places)', 'costs are distances or times', 'routers: nodes are routers', 'costs are delays, or are based on the bandwidth of the links', 'game: nodes are squares or rooms', 'costs are the effort or danger of moving between them')))
    m = [[0, 5, 0, 9], [5, 0, 3, 0], [0, 3, 0, 1], [9, 0, 1, 0]]; ad = {i: {j: m[i][j] for j in range(4) if m[i][j]} for i in range(4)}; assert dijkstra(ad, 0)[0] == {0: 0, 1: 5, 2: 8, 3: 9}
    dg = ['input node', 'set count = 0', 'for i = 0 to n - 1', '    if (cost[node, i] > 0) then', '        set count = count + 1', '    end if', 'next i', 'output count']; assert out(dg, {'cost': m, 'n': 4}, [0]) == [2]
    A(GR, 1630, '2018 C1 Q6', 'one row of the array read by a short algorithm',
      'The two-dimensional array cost in Figure 1 shows the cost of travelling between four islands, numbered 0 to 3. The value 0 means that there is no ferry. The algorithm below is run with n = 4, and 0 is input.',
      ('a', 'State the output, and what it represents.', S(2, '2', 'the number of islands that can be reached directly from island 0')),
      ('b', 'State the cheapest cost of travelling from island 0 to island 3, and the number of routes that have this cost.', S(2, '9', '2 (directly, or by islands 1 and 2)')), code=number(dg), diagram=table(['', '0', '1', '2', '3'], [[i] + r for i, r in enumerate(m)], 'Figure 1'))
    P6 = {'S': (0, 50), 'P': (30, 0), 'Q': (30, 100), 'R': (65, 0), 'T': (65, 100), 'G': (100, 50)}
    e2 = [('S', 'P', 2), ('S', 'Q', 6), ('P', 'Q', 3), ('P', 'R', 10), ('Q', 'R', 4), ('Q', 'T', 7), ('R', 'G', 5), ('T', 'G', 1)]; a2 = net(e2); d2, p2, o2 = dijkstra(a2, 'S')
    assert d2 == {'S': 0, 'P': 2, 'Q': 5, 'R': 9, 'T': 12, 'G': 13} and route(p2, 'G') == list('SPQTG')
    A(SP, 1800, '2018 C1 Q6', 'the working of the algorithm in a table, with one row for each node; a guess of the route gains few marks',
      'Figure 1 shows the cost of sending data between six routers. A shortest path algorithm starts at S with a cost of 0. It always takes the node with the lowest cost that has not been visited, and updates the costs of the nodes joined to it.',
      ('a', 'State the costs of P and Q after S has been visited, and then after P has been visited.', S(2, 'after S: P = 2, Q = 6', 'after P: Q = 5 (and R = 12)')),
      ('b', 'State the order in which the nodes are visited.', S(2, 'S, P, Q', 'R, T, G')),
      ('c', 'State the lowest cost from S to G and the route.', S(2, '13', 'S-P-Q-T-G')),
      ('d', 'When R is visited, G is given a cost of 14. Explain why the algorithm does not stop at this point.', S(1, 'T has a lower cost (12) and has not been visited, and it gives a cheaper way to G')), diagram=svg_graph(P6, e2))
    assert [x for x, _ in o2] == list('SPQRTG')
    A(GR, 1780, '2018 C1 Q6', 'a list of links in place of an array: the third way of storing a graph, costed',
      'A graph can be stored as a list of its edges. Each edge is a record with the fields from, to and cost. A graph has 200 nodes and 500 edges, which can be used in both directions.',
      ('a', 'State the number of values that are stored in the list of edges, and in a two-dimensional array.', S(2, 'list: 500 x 3 = 1500', 'array: 200 x 200 = 40 000')),
      ('b', 'Describe how a program would find all of the nodes joined to node 17 with each method.', S(2, 'list: examine all 500 edges for 17 in either field', 'array: read the 200 values in row 17')),
      ('c', 'State which method would be better if a shortest path algorithm were run many times, giving a reason.', S(2, 'the array', 'the neighbours of a node are found often, and only one row has to be read each time')))
    A(SP, 1790, '2026 C1 Q10', 'shortest by one measure is not shortest by another; the weights are a decision by the programmer',
      'A sat nav holds the length and the speed limit of every road. The driver can choose the shortest route or the quickest route. A route from X to Y by road 1 is 30 km at 60 km/h. The route by road 2 is 40 km at 100 km/h.',
      ('a', 'Calculate the time for each route, in minutes.', S(2, 'road 1: 30 minutes', 'road 2: 24 minutes')),
      ('b', 'Explain what the program must change so that the same algorithm finds the quickest route and not the shortest.', S(2, 'the weight of each edge becomes the time', 'which is the length divided by the speed')),
      ('c', 'Suggest one other choice that could be offered to drivers, and explain how the weights would show it.', S(2, 'avoid toll roads, or use the least fuel', 'a large extra cost is added to toll roads, or the weight is the fuel used on each road')))
    A(SP, 1960, '2018 C1 Q6', 'the condition on which the algorithm depends, found from an example that breaks it',
      'A shortest path algorithm visits the node with the lowest cost that has not been visited and never changes the cost of a node that has been visited. It is used on this directed graph: A to B costs 4, A to C costs 6 and C to B costs -3. The negative cost is a refund that is paid for using that link.',
      ('a', 'State the order in which the nodes are visited, starting at A, and the cost that the algorithm gives for B.', S(3, 'A, then B', 'then C', 'B has a cost of 4')),
      ('b', 'State the true lowest cost from A to B, and explain why the algorithm does not find it.', S(3, '3, by A-C-B', 'B was visited before C', 'so its cost could not be changed when the cheaper route was found')),
      ('c', 'Explain why the algorithm is always correct when no cost is negative.', S(2, 'every other route to the node would have to go through a node with a cost that is at least as high', 'and adding more links cannot make the cost lower')))
    hop = ['for i = 0 to n - 1', '    set dist[i] = -1', 'next i', 'set dist[0] = 0', 'set queue[0] = 0', 'set front = 0', 'set rear = 0', 'while (front <= rear)', '    set u = queue[front]', '    set front = front + 1', '    for v = 0 to n - 1', '        if (link[u, v] = 1 AND dist[v] = -1) then', '            set dist[v] = dist[u] + 1', '            set rear = rear + 1', '            set queue[rear] = v', '        end if', '    next v', 'end while']
    lk = [[0, 1, 1, 0, 0, 0], [1, 0, 0, 1, 0, 0], [1, 0, 0, 1, 1, 0], [0, 1, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0] * 6]; dd = [0] * 6; qq = [0] * 6; pseudo.run(hop, {'link': lk, 'n': 6, 'dist': dd, 'queue': qq}); assert dd == [0, 1, 1, 2, 2, -1] and qq[:5] == [0, 1, 2, 3, 4]
    A(SP, 1980, '2024 C1 Q7', 'a queue used to explore a graph level by level: two topics in one algorithm that has not been met',
      'Six people are numbered 0 to 5. The two-dimensional array link in Figure 1 holds 1 when two people are friends. The algorithm below is run with n = 6.',
      ('a', 'State the numbers that are put into the queue, in order.', S(2, '0, 1, 2', '3, 4')),
      ('b', 'State the final contents of the array dist.', S(3, 'dist[0] = 0, dist[1] = 1, dist[2] = 1', 'dist[3] = 2 and dist[4] = 2', 'dist[5] = -1')),
      ('c', 'State what dist[v] represents, and what is shown by the value -1.', S(2, 'the smallest number of friendships that join person v to person 0', '-1: there is no connection')),
      ('d', 'Explain why the test dist[v] = -1 is needed in line 12.', S(2, 'each person is added to the queue once only', 'without it, friends would add each other again and again and the loop would never end')), code=number(hop), diagram=table([''] + list('012345'), [[i] + r for i, r in enumerate(lk)], 'Figure 1'))
    P7 = {'A': (0, 0), 'B': (50, 0), 'C': (100, 0), 'D': (0, 100), 'E': (50, 100), 'F': (100, 100)}
    e3 = [('A', 'B', 7), ('B', 'C', 4), ('A', 'D', 3), ('B', 'E', 1), ('C', 'F', 6), ('D', 'E', 5), ('E', 'F', 8), ('B', 'D', 9)]
    best = min((sum(w for *_, w in s), s) for s in itertools.combinations(e3, 5) if (lambda ad: len(ad) == 6 and len(dijkstra(ad, 'A')[0]) == 6)(net(s)))
    assert best[0] == 19 and {x[:2] for x in best[1]} == {('A', 'D'), ('B', 'E'), ('B', 'C'), ('C', 'F'), ('D', 'E')} and dijkstra(net(e3), 'A')[0]['F'] == 16
    A(GR, 1940, '2018 C1 Q6', 'joining every node as cheaply as possible is a different problem from the shortest path, and the difference has to be explained',
      'Figure 1 shows the cost, in thousands of pounds, of laying cables between six buildings. A company wants every building to be connected to the network, directly or through other buildings, for the lowest total cost.',
      ('a', 'State the number of cables that are needed to connect six buildings without any that could be left out.', S(1, '5')),
      ('b', 'Find the cheapest set of cables and its total cost.', S(4, 'B-E (1) and A-D (3)', 'B-C (4) and D-E (5)', 'C-F (6)', '£19 000')),
      ('c', 'Calculate the shortest route from A to F in the full network, and explain why it is not made only from the cables in part (b).', S(3, 'A-D-E-F, with a cost of 16', 'E-F is not in the cheapest set', 'the aim in part (b) is the lowest total for all of the buildings, not the best route between two of them')),
      ('d', 'State one disadvantage of building only the cheapest set of cables.', S(1, 'if one cable fails, part of the network is cut off, because there is no other route')), diagram=svg_graph(P7, e3))
    ck = ['set total = 0', 'set ok = TRUE', 'for i = 0 to k - 2', '    set a = path[i]', '    set b = path[i + 1]', '    if (cost[a, b] = 0) then', '        set ok = FALSE', '    else', '        set total = total + cost[a, b]', '    end if', 'next i', 'if (path[0] <> path[k - 1]) then', '    set ok = FALSE', 'end if', 'if (ok = TRUE) then', '    output total', 'else', '    output "Not possible"', 'end if']
    assert out(ck, {'cost': m, 'path': [0, 1, 2, 3, 0], 'k': 5}) == [18] and out(ck, {'cost': m, 'path': [0, 2, 0], 'k': 3}) == ['Not possible'] and out(ck, {'cost': m, 'path': [0, 1, 2], 'k': 3}) == ['Not possible']
    A(SP, 1930, '2021 C1 Q4', 'an algorithm over a matrix and a list of nodes, with two ways to fail',
      'The two-dimensional array cost holds the cost of travelling directly between towns, which are numbered from 0. The value 0 means that there is no direct road. A delivery driver plans a journey as a list of k towns in the one-dimensional array path. The journey must start and end at the same town.\nWrite an algorithm, in pseudo-code, that outputs the total cost of the journey, or a message if it is not possible.',
      scheme=S(7, 'initialise the total to 0 and a flag', 'loop through the pairs of towns, stopping at k - 2 so that path[k] is not read', 'use path[i] and path[i + 1] as the two indexes of cost', 'test for a cost of 0 and record that the journey is not possible', 'otherwise add the cost to the total', 'test that the first and last towns are the same', 'output the total or one message after the loop'), expl=model(ck))
    A(SP, 1950, '2026 C1 Q10', 'a banded essay on real maps: storage, changing weights and what "best" means',
      'An ambulance service covers a large region. A program will choose which ambulance to send to an emergency and will give the driver the best route.\nDiscuss how the program could represent the roads and how it could choose the ambulance and the route.' + SYN,
      scheme=essay(9, 'The graph, its storage and the algorithm are described correctly, and the choice of ambulance and changes during the journey are dealt with.',
        'junctions are nodes, roads are edges, and the time to drive along a road is its weight', 'one-way streets need a directed graph', 'a two-dimensional array for every pair of junctions would be very large and almost empty', 'a linked list of neighbours for each junction needs far less memory', 'a shortest path algorithm finds the route with the lowest total time', 'the nearest ambulance in a straight line may not be the quickest to arrive', 'starting the algorithm at the emergency finds the times to all of the ambulances in one run, if roads can be used in both directions', 'the weights change with traffic, accidents and the time of day', 'the route must be calculated again during the journey', 'the algorithm must be fast, because seconds matter', 'the search can stop as soon as the first free ambulance is reached', 'an ambulance that is busy, or that does not have the correct equipment, must be left out', 'the program should still work if the connection to the traffic data is lost', 'a person should be able to change the decision'))

def lists(B):
    A0 = Set(B, 'Linked lists', 'lltop3').add
    A = lambda *a, **k: A0('Linked lists', *a, **k)
    d, nx = ['Dan', 'Amy', 'Zoe', 'Eve', 'Kim'], [3, 0, -1, 4, 2]; assert follow(nx, 1, d) == ['Amy', 'Dan', 'Eve', 'Kim', 'Zoe']
    n2 = nx[:]; n2[0] = 4; assert follow(n2, 1, d) == ['Amy', 'Dan', 'Kim', 'Zoe']
    f = table(['index', 'data', 'next'], [[i, d[i], nx[i]] for i in range(5)], 'Figure 1 (start = 1)')
    A(1740, '2023 C1 Q7', 'deleting from the middle, from the start and from the end: three different pointers',
      'A linked list of names is held in the arrays data and next, as shown in Figure 1. The variable start holds the index of the first item.',
      ('a', 'State the one value that must change to delete each of these from the list as it is shown: (i) Eve, (ii) Amy, (iii) Zoe.', S(3, '(i) next[0] becomes 4', '(ii) start becomes 0', '(iii) next[4] becomes -1')),
      ('b', 'Explain why the name Eve can still be seen in the array data after it has been deleted.', S(1, 'only the pointer has changed; no pointer leads to index 3, so it is no longer part of the list')),
      ('c', 'Explain why deleting an item from the middle needs the item before it to be found.', S(1, 'the pointer in the item before it has to be changed, and pointers can be followed in one direction only')), diagram=f)
    de = ['input item', 'set p = start', 'set prev = -1', 'while (p <> -1 AND data[p] <> item)', '    set prev = p', '    set p = next[p]', 'end while', 'if (p = -1) then', '    output "Not found"', 'else if (prev = -1) then', '    set start = next[p]', 'else', '    set next[prev] = next[p]', 'end if', 'output start']
    for it, w in (('Eve', ['Amy', 'Dan', 'Kim', 'Zoe']), ('Amy', ['Dan', 'Eve', 'Kim', 'Zoe']), ('Zoe', ['Amy', 'Dan', 'Eve', 'Kim'])):
        z = nx[:]; s = out(de, {'data': d, 'next': z, 'start': 1}, [it])[0]; assert follow(z, s, d) == w
    assert out(de, {'data': d, 'next': nx[:], 'start': 1}, ['Bob'])[0] == 'Not found'
    A(1790, '2023 C1 Q7', 'a deletion algorithm to read: the variable that trails behind and the special case',
      'A linked list is held in the arrays data and next, as shown in Figure 1. The variable start holds the index of the first item. The algorithm below deletes an item.',
      ('a', 'State the values of p and prev when the loop ends, if Kim is input.', S(2, 'p = 4', 'prev = 3')),
      ('b', 'Explain the purpose of the variable prev.', S(2, 'it holds the index of the item before the current one', 'so that its pointer can be changed when the current item is deleted')),
      ('c', 'Explain when line 11 is carried out, and why it is needed.', S(2, 'when the item to be deleted is the first in the list', 'there is no item before it, so start must be changed')),
      ('d', 'Explain why the order of the two conditions in line 4 matters.', S(1, 'if p is -1, data[p] does not exist, so p must be tested first')), code=number(de[:-1]), diagram=f)
    A(1770, '2023 C1 Q7', 'memory costed: pointers against empty space, with the size of an item deciding',
      'A program must hold up to 1000 items but usually holds about 300. A pointer takes 4 bytes.',
      ('a', 'Each item takes 100 bytes. Calculate the memory used by an array with 1000 elements, and by a linked list that holds 300 items.', S(3, 'array: 100 000 bytes', 'linked list: 300 x (100 + 4)', '31 200 bytes')),
      ('b', 'Each item takes 4 bytes. Repeat the calculation for 1000 items in each structure.', S(2, 'array: 4000 bytes', 'linked list: 8000 bytes')),
      ('c', 'Explain what these results show about when a linked list saves memory.', S(2, 'it saves memory when the number of items changes a lot and the items are large', 'it wastes memory when the items are small and the array would be full')))
    A(1810, '2023 C1 Q7', 'two pointers in each node: insertion changes four, and the order decides whether the list survives',
      'A music player holds a playlist as a doubly linked list. Each node has a pointer to the next song and a pointer to the previous song. The list contains Sun, Rain and Snow, in this order. A new song, Wind, is to be placed between Rain and Snow.',
      ('a', 'List the four pointers that must be set and the node to which each points.', S(4, 'next of Wind points to Snow', 'previous of Wind points to Rain', 'next of Rain points to Wind', 'previous of Snow points to Wind')),
      ('b', 'Explain what goes wrong if next of Rain is changed first and nothing else holds the address of Snow.', S(1, 'the rest of the list can no longer be reached, so Wind cannot be joined to Snow')),
      ('c', 'State one advantage and one disadvantage of a doubly linked list compared with a singly linked list.', S(2, 'advantage: the list can be followed in both directions', 'disadvantage: a second pointer in every node uses more memory, and more pointers must be updated')))
    A(1830, '2023 C1 Q7', 'a linked list that is out of order after a careless program: diagnose from the pointers',
      'A linked list should hold 10, 20, 30, 40 in this order. The arrays are data = 30, 10, 40, 20 and next = 2, 3, -1, 2, from index 0 to index 3. The variable start is 1.',
      ('a', 'List the numbers that are output when the list is followed from the start.', S(2, '10, 20', '40')),
      ('b', 'Identify the pointer that is wrong, and give its correct value.', S(2, 'next[3]', 'it should be 0')),
      ('c', 'Two pointers now lead to index 2. Explain why this cannot happen in a correct linked list of this kind.', S(1, 'each item has only one item before it, so its index appears once only in next (or in start)')),
      ('d', 'Describe a test that a program could make to find that an item has been lost.', S(1, 'count the items while following the list and compare the total with the number that should be there')))
    assert follow([2, 3, -1, 2], 1, [30, 10, 40, 20]) == [10, 20, 40] and follow([2, 3, -1, 0], 1, [30, 10, 40, 20]) == [10, 20, 30, 40]
    cy = ['set slow = start', 'set fast = start', 'set loop = FALSE', 'while (fast <> -1 AND loop = FALSE)', '    set fast = next[fast]', '    if (fast <> -1) then', '        set fast = next[fast]', '        set slow = next[slow]', '        if (fast = slow AND fast <> -1) then', '            set loop = TRUE', '        end if', '    end if', 'end while', 'output loop']
    assert out(cy, {'next': [1, 2, 3, 1], 'start': 0}) == [True] and out(cy, {'next': [1, 2, 3, -1], 'start': 0}) == [False] and out(cy, {'next': [], 'start': -1}) == [False]
    sl, ft, st = 0, 0, []
    N_ = [1, 2, 3, 1]
    while True:
        ft = N_[N_[ft]]; sl = N_[sl]; st.append((sl, ft))
        if sl == ft: break
    assert st == [(1, 2), (2, 1), (3, 3)]
    A(1980, '2023 C1 Q7', 'two pointers that move at different speeds: an unseen idea to trace, explain and compare',
      'A mistake in a program can make a linked list join back onto itself, so that it has no end. The algorithm below is run on a list with next = 1, 2, 3, 1, from index 0 to index 3, and start = 0.',
      ('a', 'State the values of slow and fast at the end of each pass, and the output.', S(4, 'pass 1: slow = 1, fast = 2', 'pass 2: slow = 2, fast = 1', 'pass 3: slow = 3, fast = 3', 'TRUE')),
      ('b', 'State what happens to fast if the list is correct, and the output in this case.', S(2, 'it reaches -1, the end of the list', 'FALSE')),
      ('c', 'Explain why the two pointers must meet if the list has a loop.', S(2, 'both pointers stay in the loop for ever', 'and fast gains one place on slow in each pass, so it must catch up')),
      ('d', 'Another method marks each node when it is visited, using an extra array. State one advantage of the algorithm above.', S(1, 'it needs only two variables, O(1) extra memory, and not one mark for each node')), code=number(cy))
    mv = ['set p = start', 'set prev = -1', 'while (p <> -1 AND data[p] <> item)', '    set prev = p', '    set p = next[p]', 'end while', 'if (p = -1) then', '    output "Not found"', 'else if (prev <> -1) then', '    set next[prev] = next[p]', '    set next[p] = start', '    set start = p', 'end if', 'output start']
    z = nx[:]; s = out(mv, {'data': d, 'next': z, 'start': 1, 'item': 'Kim'})[0]; assert follow(z, s, d) == ['Kim', 'Amy', 'Dan', 'Eve', 'Zoe']
    z = nx[:]; s = out(mv, {'data': d, 'next': z, 'start': 1, 'item': 'Amy'})[0]; assert follow(z, s, d) == ['Amy', 'Dan', 'Eve', 'Kim', 'Zoe']
    A(1970, '2023 C1 Q7', 'delete and insert joined in one algorithm, with two special cases, from a real use of linked lists',
      'A phone shows the apps that have been used most recently first. The apps are held in a linked list, using the arrays data and next. The variable start holds the index of the first app and -1 is the null pointer. When an app is opened, it is moved to the start of the list.\nWrite an algorithm, in pseudo-code, that moves the app whose name is in the variable item to the start of the list. No names should be moved in the array data. A message should be output if the app is not in the list.',
      scheme=S(9, 'start a pointer at start', 'loop until the item is found or the end of the list is reached', 'keep the index of the node before the current one', 'move to the next node with next[p]', 'output a message if the end of the list is reached', 'do nothing if the app is already first', 'join the node before to the node after: next[prev] = next[p]', 'point the app to the old first node: next[p] = start', 'change start last, so that the rest of the list is not lost'), expl=model(mv[:-1]))
    A(1950, '2023 C1 Q7', 'a banded decision with numbers of items and kinds of use that pull in different directions',
      'A programmer is writing a text editor. A document can have 100 000 lines. Users add and delete lines in any place, scroll up and down, jump to a line by its number and search for words. The programmer must choose between an array of lines and a linked list of lines.\nDiscuss which would be more suitable.' + SYN,
      scheme=essay(9, 'Each use of the editor is judged for both structures, with Big O, and a justified choice or a combination is given.',
        'adding a line in an array means moving all of the lines after it, O(n)', 'in a linked list, only the pointers next to the new line change, O(1) when the place is known', 'an array has a fixed size, so it could become full, or waste memory for a short document', 'a linked list grows and shrinks with the document', 'jumping to a line by its number is immediate in an array, O(1)', 'in a linked list, the lines have to be followed from the start, O(n)', 'scrolling up needs a pointer to the previous line, so a doubly linked list would be needed', 'searching for a word examines every line in both structures, O(n)', 'the pointers take extra memory for each of the 100 000 lines', 'moving 100 000 short pointers in an array may still be too quick for a user to notice', 'an array of pointers to lines means that the text itself is never moved', 'most changes are made near the last change, so the program can remember that place', 'a combination, such as a linked list of small arrays, would give some of the advantages of both'))

def procedures(B):
    A = Set(B, 'Procedural programming', 'prtop3').add
    PS, PP = 'Parameters, lifetime and scope', 'Procedural programming'
    A(PS, 1760, '2019 C1 Q7', 'lifetime asked for by a table of moments; scope is not accepted as the answer, as the 2019 report says',
      'A program has a global variable, score. It calls the procedure play twice. The procedure play has a parameter, level, and a local variable, lives.',
      ('a', 'State which of the three variables exist (i) before play is first called, (ii) while play is running, (iii) between the two calls.', S(3, '(i) score', '(ii) score, level and lives', '(iii) score')),
      ('b', 'Lives has the value 1 at the end of the first call. State whether the second call can use this value, giving a reason.', S(2, 'no', 'lives was destroyed when the first call ended, and a new variable is created for the second')),
      ('c', 'State one advantage of destroying local variables.', S(1, 'the memory can be used again by other parts of the program')))
    A(PP, 1780, '2023 C1 Q9', 'which parameters a subprogram needs, and how each should be passed',
      'A programmer is designing these subprograms.\n1. findTotal is given an array of prices and gives back their total.\n2. sortNames is given an array of names and puts it into order.\n3. printLabel is given a name and an address and prints them.',
      ('a', 'State which one should be a function, giving a reason.', S(2, 'findTotal', 'it gives back a single value')),
      ('b', 'State which one must have a parameter that is passed by reference, giving a reason.', S(2, 'sortNames', 'it has to change the array that belongs to the calling program')),
      ('c', 'Explain why some languages pass every array by reference.', S(1, 'copying a large array for each call would take time and memory')),
      ('d', 'Explain the risk of this for findTotal.', S(1, 'a mistake in the function could change the prices in the calling program')))
    pr = ['declare function best(a, b)', 'startfunction', '    if (a > b) then', '        return a', '    else', '        return b', '    end if', 'endfunction']
    assert fn(pr, 'best(best(4, 9), best(7, 2))') == [9]
    A(PP, 1750, '2024 C1 Q3', 'a function used inside its own call: the order of evaluation has to be shown',
      'The function below is part of a program.',
      ('a', 'State the value of best(best(4, 9), best(7, 2)), showing the value returned by each call.', S(3, 'best(4, 9) returns 9', 'best(7, 2) returns 7', 'best(9, 7) returns 9')),
      ('b', 'Write one statement that uses the function to store the largest of the variables p, q and r in the variable top.', S(2, 'set top =', 'best(best(p, q), r)')),
      ('c', 'Explain one advantage of writing this as a function that is used many times.', S(1, 'the code is written and tested once only, so the program is shorter and has fewer errors')), code=number(['function best(a, b)'] + pr[2:-1] + ['end function']))
    A(PS, 1820, '2022 C1 Q8', 'side effects: a function that also changes a global variable makes the order of two calls matter',
      'Below is part of a program. The variable stock is global and holds 10.',
      ('a', 'State the output of line 8.', S(2, 'the first call returns 7 and the second returns 4', '11')),
      ('b', 'State what is output if line 8 is carried out a second time.', S(2, 'the first call returns 1 and the second returns -2', '-1')),
      ('c', 'Explain why a function that changes a global variable makes a program harder to test.', S(2, 'the same call with the same parameter gives different results', 'the result depends on what has happened before, so the function cannot be tested on its own')),
      ('d', 'Describe a better design.', S(1, 'pass the stock as a parameter and return the new value')), code=number(['set stock = 10', '', 'function take(n)', '    set stock = stock - n', '    return stock', 'end function', '', 'output take(3) + take(3)']))
    s = [10]
    def take(n): s[0] -= n; return s[0]
    assert take(3) + take(3) == 11 and take(3) + take(3) == -1
    A(PP, 1840, '2018 C1 Q6', 'stepwise design: a task divided into subprograms, with a main program that only calls them',
      'A program will play a game of noughts and crosses for two people.',
      ('a', 'Suggest five subprograms that the program could contain.', S(5, 'set up (clear) the board', 'display the board', 'get a move from a player and check that the square is empty', 'test whether a player has won', 'test whether the board is full (a draw)', 'change to the other player')),
      ('b', 'Write the main program, in pseudo-code, using your subprograms. It should not contain any of the details.', S(4, 'set up the board before the loop', 'a loop that ends when there is a win or a draw', 'in the loop: display the board, get a move and change player', 'output the result after the loop')))
    A(PS, 1940, '2022 C1 Q8', 'the same variable passed twice by reference: two names for one place, so a reliable exchange fails',
      'The procedure below exchanges two numbers without using another variable. Both parameters are passed by reference.',
      ('a', 'The variables p and q hold 8 and 5. State the values of x and y after each line of the call mix(p, q).', S(3, 'x = 13, y = 5', 'x = 13, y = 8', 'x = 5, y = 8')),
      ('b', 'State the value of p after the call mix(p, p), if p holds 8. Explain your answer.', S(3, '0', 'x and y refer to the same place in memory', 'so after line 2 the value is 16, and line 3 sets it to 16 - 16 = 0')),
      ('c', 'Explain why an exchange that uses a temporary variable would work for mix(p, p).', S(1, 'the value is only copied, so it is stored and then put back')),
      ('d', 'Describe a sort in which a program might exchange an element with itself.', S(1, 'a selection sort, when the smallest element is already in the correct place')), code=number(['procedure mix(x, y)', '    set x = x + y', '    set y = x - y', '    set x = x - y', 'end procedure']))
    # aliasing: x=x+y=16 ; y=x-y=0 ; x=x-y=0
    p = 8; p = p + p; p = p - p; p = p - p; assert p == 0
    lg = ['declare function days(m, y)', 'startfunction', '    if (m = 2) then', '        if ((y MOD 4 = 0 AND y MOD 100 <> 0) OR y MOD 400 = 0) then', '            return 29', '        else', '            return 28', '        end if', '    else if (m = 4 OR m = 6 OR m = 9 OR m = 11) then', '        return 30', '    else', '        return 31', '    end if', 'endfunction', 'declare function number(d, m, y)', 'startfunction', '    set total = d', '    for i = 1 to m - 1', '        set total = total + days(i, y)', '    next i', '    return total', 'endfunction']
    assert fn(lg, 'number(1, 3, 2024)') == [61] and fn(lg, 'number(31, 12, 2023)') == [365]
    A(PP, 1950, '2024 C1 Q8', 'one function that uses another: only the interface of the first is given, so it must be trusted and not rewritten',
      'The function days(m, y) returns the number of days in month m of year y. It has already been written and tested.',
      ('a', 'Write a function, in pseudo-code, that uses days to return the position of a date in its year. For example, 1 March 2024 is day 61.', S(5, 'a function with the day, month and year as parameters', 'a local variable for the total that starts at the day (or at 0 with the day added later)', 'a loop through the months before the given one, 1 to m - 1', 'add days(i, y) in each pass', 'return the total')),
      ('b', 'Write statements that use your function to output the number of days between two dates in the same year. The variables d1, m1, d2, m2 and y hold the dates, and the second date is later.', S(2, 'call the function for each date', 'output the difference')),
      ('c', 'Explain why the programmer who writes your function does not need to know how days works.', S(1, 'only its name, its parameters and the value that it returns are needed')),
      ('d', 'The function is called with m = 14. State what would happen, and suggest how this should be prevented.', S(2, 'days(13, y) would be called for a month that does not exist, so the result would be wrong', 'test that the month is from 1 to 12 and output a message or return -1')), expl=model(['function number(d, m, y)'] + lg[16:-1] + ['end function']))
    rec = ['declare function digits(n)', 'startfunction', '    set c = 0', '    repeat', '        set n = n DIV 10', '        set c = c + 1', '    until (n = 0)', '    return c', 'endfunction', 'declare function arm(n)', 'startfunction', '    set k = digits(n)', '    set total = 0', '    set left = n', '    while (left > 0)', '        set d = left MOD 10', '        set p = 1', '        for i = 1 to k', '            set p = p * d', '        next i', '        set total = total + p', '        set left = left DIV 10', '    end while', '    if (total = n) then', '        return TRUE', '    else', '        return FALSE', '    end if', 'endfunction']
    assert fn(rec, 'arm(153)') == [True] and fn(rec, 'arm(154)') == [False]
    A(PS, 1960, '2024 C1 Q3', 'two functions to read, in which one changes its parameter; passing by value is what makes the program work',
      'The two functions below are part of a program. All of the parameters are passed by value.',
      ('a', 'State the value returned by digits(153), and explain what the function does.', S(2, '3', 'it counts the digits in a whole number')),
      ('b', 'State the values of d, in order, and of total after each pass, when arm(153) is called.', S(3, 'd = 3, total = 27', 'd = 5, total = 152', 'd = 1, total = 153')),
      ('c', 'State the value returned by arm(153).', S(1, 'TRUE')),
      ('d', 'The parameter of digits is changed so that it is passed by reference. Explain why arm(153) no longer gives the correct answer.', S(2, 'digits divides its parameter by 10 until it is 0', 'so n in arm would also become 0, the loop would never be carried out and 0 would be compared with 0')),
      ('e', 'State the value that would be returned for every number after this change.', S(1, 'TRUE')), code=number([l.replace('declare function', 'function').replace('endfunction', 'end function') for l in rec if l != 'startfunction']))

def searching(B):
    A = Set(B, 'Searching algorithms', 'setop3').add
    W, T, R = 'Writing algorithms', 'Algorithm theory', 'Search traces'
    co = ['input target', 'set count = 0', 'for i = 0 to n - 1', '    if (colour[i] = target) then', '        output i', '        set count = count + 1', '    end if', 'next i', 'if (count = 0) then', '    output "None"', 'end if']
    assert out(co, {'colour': ['red', 'blue', 'red', 'green'], 'n': 4}, ['red']) == [0, 2] and out(co, {'colour': ['a'], 'n': 1}, ['b']) == ['None']
    A(W, 1780, '2020 C1 Q10', 'a search that must not stop at the first match, which changes the loop and the message',
      'The one-dimensional array colour holds the colours of n cars. The array is not in order.\nWrite an algorithm, in pseudo-code, that inputs a colour and outputs the position of every car of that colour. A message should be output if there are none.',
      scheme=S(6, 'input the colour', 'initialise a count (or a flag)', 'loop through the whole array without stopping early', 'compare each element with the input', 'output the position of each match and update the count', 'output the message once only, after the loop, when there were no matches'), expl=model(co))
    A(T, 1790, '2018 C1 Q12', 'best, worst and average cases for both searches, in one table',
      'An array holds 127 different numbers in ascending order.',
      ('a', 'Complete Figure 1 to show the number of elements that are examined by each search.', S(4, 'linear search, best: 1', 'linear search, worst: 127', 'binary search, best: 1', 'binary search, worst: 7')),
      ('b', 'State where the number is in the array in the best case of each search.', S(2, 'linear: the first element', 'binary: the middle element')),
      ('c', 'Explain why the worst case is usually the one that is considered.', S(1, 'it gives a guarantee: the search will never take longer than this')), diagram=table(['Search', 'Best case', 'Worst case'], [['Linear', '', ''], ['Binary', '', '']], 'Figure 1'))
    assert (127).bit_length() == 7
    L = [6, 13, 18, 27, 31, 44, 52, 60, 71, 85, 93]
    def vis(t):
        lo, hi, v = 0, 10, []
        while lo <= hi:
            m = (lo + hi) // 2; v.append(L[m])
            if L[m] == t: break
            if L[m] < t: lo = m + 1
            else: hi = m - 1
        return v
    assert vis(60) == [44, 71, 52, 60] and vis(13) == [44, 18, 6, 13] and [x for x in L if len(vis(x)) == 2] == [18, 71] and sum(len(vis(x)) for x in L) == 33
    A(R, 1810, '2020 C1 Q10', 'every search of one array seen as a tree of comparisons, and the mean found from it',
      'The array below has 11 elements, with indexes from 0 to 10. A binary search is used, with the middle position (low + high) DIV 2.\n' + ', '.join(map(str, L)),
      ('a', 'List the elements that are examined in a search for (i) 60 and (ii) 13.', S(4, '(i) 44, 71', '52, 60', '(ii) 44, 18', '6, 13')),
      ('b', 'State the two elements that are found after exactly two comparisons.', S(1, '18 and 71')),
      ('c', 'One element is found after 1 comparison, two after 2, four after 3 and four after 4. Calculate the mean number of comparisons for a successful search.', S(2, '(1 + 4 + 12 + 16) / 11', '3')))
    ro = ['set low = 0', 'set high = n - 1', 'while (low < high)', '    set mid = (low + high) DIV 2', '    if (a[mid] > a[high]) then', '        set low = mid + 1', '    else', '        set high = mid', '    end if', 'end while', 'output low']
    b = [3, 8, 11, 15, 20, 26, 30]
    for k in range(7): r = b[k:] + b[:k]; assert out(ro, {'a': r, 'n': 7}) == [r.index(3)]
    A(R, 1980, 'SAM C1 Q12', 'halving on data that is only partly in order; the comparison with the last element has to be explained',
      'A one-dimensional array was in ascending order. Some elements from the front were then moved to the end, so that it now holds 20, 26, 30, 3, 8, 11, 15, from index 0 to index 6. The algorithm below is run with n = 7.',
      ('a', 'State the values of low, high and mid in each pass through the loop.', S(3, 'low = 0, high = 6, mid = 3', 'low = 0, high = 3, mid = 1', 'low = 2, high = 3, mid = 2')),
      ('b', 'State the output, and what it represents.', S(2, '3', 'the index of the smallest element (the place where the original array starts)')),
      ('c', 'Explain what is known about the position of the smallest element when a[mid] is greater than a[high].', S(2, 'the elements from mid to high are not all in ascending order', 'so the smallest element is after mid')),
      ('d', 'State the growth rate of the time performance, using Big O notation, and explain how the result could be used to search the array for any value.', S(2, 'O(log n)', 'carry out a binary search on the part before this index or on the part from it, because each is in order')), code=number(ro))
    a = [20, 26, 30, 3, 8, 11, 15]; lo, hi, tr = 0, 6, []
    while lo < hi:
        m = (lo + hi) // 2; tr.append((lo, hi, m))
        if a[m] > a[hi]: lo = m + 1
        else: hi = m
    assert tr == [(0, 6, 3), (0, 3, 1), (2, 3, 2)] and lo == 3
    pf = ['set i = 0', 'set j = n - 1', 'set found = FALSE', 'while (i < j AND found = FALSE)', '    set total = price[i] + price[j]', '    if (total = money) then', '        set found = TRUE', '    else if (total < money) then', '        set i = i + 1', '    else', '        set j = j - 1', '    end if', 'end while', 'if (found = TRUE) then', '    output price[i] , price[j]', 'else', '    output "No pair"', 'end if']
    pr = [2, 5, 7, 11, 14, 20]
    for t in range(3, 45): r = out(pf, {'price': pr, 'n': 6, 'money': t})[0]; assert (r == 'No pair') == (not any(x + y == t for x, y in itertools.combinations(pr, 2)))
    A(W, 1960, '2020 C1 Q10', 'a search for a pair: nested loops work, and better use of the order is rewarded',
      'The one-dimensional array price holds n different prices in ascending order. A customer has a gift card for exactly the amount in the variable money and wants to buy two different items that use it all.',
      ('a', 'Write an algorithm, in pseudo-code, that outputs two prices with this total, or a message if there are none. For full marks, your algorithm must not compare every pair of prices.', S(8, 'one index at the start of the array and another at the end', 'loop while the first index is less than the second', 'and stop when a pair has been found', 'add the two prices and compare the total with the amount', 'move the first index to the right when the total is too small', 'move the second index to the left when the total is too large', 'output the two prices', 'output one message if there is no pair', '!A correct algorithm that compares every pair with nested loops: maximum 5.')),
      ('b', 'State the growth rate of the time performance of your algorithm, using Big O notation.', S(1, 'O(n) (accept O(n log n) or O(n²) if it is correct for the algorithm that has been written)')), expl=model(pf))

def stacks(B):
    A = Set(B, 'Stacks and queues', 'sqtop3').add
    ST, QU = 'Stacks', 'Queues'
    q = [None] * 5; f, c, log = 0, 0, []
    for o in ['P', 'Q', 'R', -1, 'S', 'T', -1, 'U', 'V']:
        if o == -1: f = (f + 1) % 5; c -= 1
        elif c < 5: q[(f + c) % 5] = o; c += 1
        else: log.append(o)
    assert q == ['U', 'V', 'R', 'S', 'T'] and f == 2 and c == 5 and not log
    A(QU, 1780, '2019 C1 Q12', 'a circular queue filled through its wrap: the array and the pointers have to be drawn, not described',
      'A circular queue is held in an array with 5 elements, numbered 0 to 4. The queue is empty and the next item will be stored at index 0. These operations are carried out: add P, add Q, add R, remove, add S, add T, remove, add U, add V.',
      ('a', 'Show the contents of the array at the end. Ignore items that have been removed.', S(3, 'R, S and T are in elements 2, 3 and 4', 'U is in element 0', 'V is in element 1')),
      ('b', 'State the index of the front of the queue and of the last item.', S(2, 'front: 2', 'last item: 1')),
      ('c', 'Explain what must happen if the program now tries to add W.', S(1, 'the queue is full, so W must be refused with a message (or it would overwrite R)')))
    po = ['if (top = -1) then', '    output "Stack is empty"', 'else', '    output stack[top]', '    set top = top - 1', 'end if']
    A(ST, 1770, '2018 C1 Q7', 'three faulty versions of pop; each symptom has to be matched with its line',
      'A stack is held in the array stack. The variable top holds the index of the item at the top and is -1 when the stack is empty. A correct algorithm for removing and outputting an item is shown below. Explain what would go wrong in each of these cases.',
      ('a', 'Lines 4 and 5 are exchanged.', S(2, 'top is reduced first, so the item below the top is output', 'and the item at the top is lost (or stack[-1] is read when there is only one item)')),
      ('b', 'Line 5 is left out.', S(1, 'the same item is output every time, because it is never removed')),
      ('c', 'Line 1 is changed to: if (top = 0) then.', S(2, 'the last item can never be removed, because the stack is said to be empty when it still holds one item', 'when the stack really is empty, the program tries to read stack[-1]')), code=number(po))
    A(QU, 1790, '2024 C1 Q7', 'buffers as queues: speeds given, so the size needed can be calculated',
      'A keyboard buffer is a queue. A program is busy for 3 seconds, and a user types 8 characters each second. When the program is free again, it takes 20 characters from the queue each second, and the user goes on typing.',
      ('a', 'Calculate the number of characters in the queue when the program becomes free, and state the smallest size for the buffer.', S(2, '24', 'at least 24 characters')),
      ('b', 'Calculate the time that the program then takes to empty the queue.', S(2, 'the queue becomes shorter by 20 - 8 = 12 characters each second', '2 seconds')),
      ('c', 'Explain why a stack would not be suitable for the buffer.', S(1, 'the last key would be processed first, so the text would be in the wrong order')),
      ('d', 'State what the computer should do when the buffer is full.', S(1, 'refuse more characters and warn the user, for example with a sound')))
    A(ST, 1750, '2018 C1 Q7', 'nested calls shown as the growing and shrinking of a stack',
      'A main program calls procedure A. Procedure A calls procedure B, and B calls procedure C. When C has finished, B calls procedure D.',
      ('a', 'State the subprograms that have return addresses on the stack while D is running, starting from the bottom of the stack.', S(2, 'A, B', 'D (C has finished, so it is no longer there)')),
      ('b', 'State the greatest number of return addresses that are on the stack at one time.', S(1, '3')),
      ('c', 'Explain how the program finds the correct place to go on from when D finishes.', S(2, 'the return address at the top of the stack is popped', 'it is the address of the instruction in B after the call of D')))
    ms = ['if (top = size - 1) then', '    output "Full"', 'else', '    set top = top + 1', '    set stack[top] = item', '    if (top = 0) then', '        set small[top] = item', '    else if (item < small[top - 1]) then', '        set small[top] = item', '    else', '        set small[top] = small[top - 1]', '    end if', 'end if']
    E = {'stack': [0] * 5, 'small': [0] * 5, 'size': 5}; 
    for k, x in enumerate((7, 9, 4, 6)): pseudo.run(ms, dict(E, top=k - 1, item=x))
    assert E['small'][:4] == [7, 7, 4, 4]
    A(ST, 1970, '2018 C1 Q7', 'an extra array gives the smallest item at once, even after items are removed: designed, traced and justified',
      'A program uses a stack of prices, held in the array stack, with the variable top holding the index of the top item, or -1 when it is empty. The program often needs the smallest price in the stack. A second array, small, is used so that small[i] holds the smallest of the items from stack[0] to stack[i].',
      ('a', 'The prices 7, 9, 4 and 6 are pushed, in this order. State the contents of small, and the smallest price after two items have then been popped.', S(3, '7, 7', '4, 4', 'the smallest price is then 7')),
      ('b', 'Write an algorithm, in pseudo-code, that pushes item onto the stack and updates small. The arrays have size elements.', S(6, 'test for a full stack and output a message', 'add 1 to top', 'store item in stack[top]', 'when the stack was empty, set small[top] to item', 'otherwise compare item with small[top - 1]', 'and store the smaller of the two in small[top]')),
      ('c', 'Explain why one variable that holds the smallest price would not be enough.', S(1, 'when the smallest price is popped, the program would not know the next smallest without searching the whole stack')), expl=model(ms))
    inf = '3 + 4 * 2 - 1'; 
    def conv(t):
        pr = {'+': 1, '-': 1, '*': 2, '/': 2}; o, s, tr = [], [], []
        for x in t.split():
            if x in pr:
                while s and pr[s[-1]] >= pr[x]: o.append(s.pop())
                s.append(x)
            else: o.append(x)
            tr.append((' '.join(o), ' '.join(s)))
        while s: o.append(s.pop())
        return ' '.join(o), tr
    r, tr = conv(inf); assert r == '3 4 2 * + 1 -' and tr[4] == ('3 4 2', '+ *') and tr[5] == ('3 4 2 * +', '-')
    A(ST, 1960, '2021 C1 Q7', 'a rule in words applied item by item: how a compiler removes the need for brackets',
      'A compiler changes a calculation into a form in which each operator comes after its values. It reads the calculation from left to right and uses a stack for the operators, as follows.\n- A number is output.\n- When an operator is read, operators are popped from the stack and output while the one at the top is * or /, or is any operator when the new one is + or -. The new operator is then pushed.\n- At the end, all of the operators that are left are popped and output.\nThe calculation is 3 + 4 * 2 - 1.',
      ('a', 'Show the output so far and the contents of the stack just after each of these has been read: (i) the *, (ii) the 2, (iii) the -.', S(3, '(i) output 3 4, stack + *', '(ii) output 3 4 2, stack + *', '(iii) output 3 4 2 * +, stack -')),
      ('b', 'State the complete output.', S(1, '3 4 2 * + 1 -')),
      ('c', 'Explain why the * is output before the +, although the + was read first.', S(2, 'the + is still on the stack below the * when the - is read', 'so the multiplication is carried out first, as it should be')),
      ('d', 'Explain why a stack is suitable for the operators.', S(1, 'the operator that was read last, and is waiting, may have to be used first')))
    assert tr[3] == ('3 4', '+ *')
    sm = ['set time = 0', 'set free = 0', 'set worst = 0', 'for i = 0 to n - 1', '    if (free < arrive[i]) then', '        set free = arrive[i]', '    end if', '    set wait = free - arrive[i]', '    if (wait > worst) then', '        set worst = wait', '    end if', '    set free = free + serve[i]', 'next i', 'output worst']
    ar, sv = [0, 2, 3, 12], [5, 4, 2, 3]; assert out(sm, {'arrive': ar, 'serve': sv, 'n': 4}) == [6]
    A(QU, 1950, '2019 C1 Q12', 'a queue simulated without storing it: arrival and service times give the waits',
      'Customers arrive at a shop with one till. The arrays arrive and serve hold the minute at which each of n customers arrives and the number of minutes that each takes to be served. The customers are in order of arrival. The first four have arrive = 0, 2, 3, 12 and serve = 5, 4, 2, 3.',
      ('a', 'Calculate the time that each of these customers waits before being served.', S(3, 'the first waits 0 minutes and the second waits 3', 'the third waits 6', 'the fourth waits 0')),
      ('b', 'Write an algorithm, in pseudo-code, that outputs the longest wait.', S(6, 'initialise the longest wait to 0 and the time at which the till is free', 'loop through the customers in order', 'when the till is already free, start at the time of arrival', 'calculate the wait as the time at which the till is free minus the time of arrival', 'compare the wait with the longest and update it', 'add the service time to find when the till is free again, and output the longest wait after the loop')), expl=model([l for l in sm if l != 'set time = 0']))

def testing(B):
    A = Set(B, 'Testing and debugging', 'tetop3').add
    TD, ER, TE, TT = 'Test data and dry runs', 'Errors', 'Testing', 'Trace tables'
    fz = ['for i = 1 to 15', '    if (i MOD 3 = 0) then', '        output "Fizz"', '    else if (i MOD 5 = 0) then', '        output "Buzz"', '    else if (i MOD 3 = 0 AND i MOD 5 = 0) then', '        output "FizzBuzz"', '    end if', 'next i']
    o = out(fz); assert o.count('Fizz') == 5 and o.count('Buzz') == 2 and 'FizzBuzz' not in o
    A(TD, 1760, '2020 C1 Q11', 'counting outputs without a full table, and finding a branch that can never be used',
      'The algorithm below is run. It should output FizzBuzz for numbers that are multiples of both 3 and 5.',
      ('a', 'State the number of times that Fizz and Buzz are output.', S(2, 'Fizz: 5', 'Buzz: 2')),
      ('b', 'Explain why FizzBuzz is never output.', S(2, 'the only number to 15 that is a multiple of both is 15', '15 MOD 3 is 0, so the first condition is true and the others are not tested')),
      ('c', 'State the change that is needed.', S(1, 'test for a multiple of both 3 and 5 first')),
      ('d', 'State the line that was not carried out in any pass, and the type of testing that looks for such lines.', S(2, 'line 7', 'white box testing')), code=number(fz))
    A(ER, 1780, '2024 C1 Q6', 'the same slip in three places: what type of error it is depends on what the language makes of it',
      'A programmer means to write: set total = total + price. Explain the type of error in each of these versions and how it would be found.',
      ('a', 'set total = total + prce, in a language in which every variable must be declared', S(2, 'a semantic (translation) error: prce has not been declared', 'the translator reports it when it finds that the name is not in the symbol table')),
      ('b', 'set total = total + prce, in a language that creates a variable, with the value 0, when a new name is used', S(2, 'a logic error: the program runs but nothing is added to the total', 'it is found by testing, for example with a trace table')),
      ('c', 'set total = total + + price)', S(2, 'a syntax error: the line does not fit the rules of the language', 'it is reported during syntax analysis')),
      ('d', 'State one advantage of a language in which every variable must be declared.', S(1, 'spelling mistakes in names are found before the program is run')))
    pw = ['set x = 0', 'set y = 1', 'while (y < 40)', '    set z = x + y', '    set x = y', '    set y = z', 'end while', 'output x']; assert out(pw) == [34]
    A(TT, 1760, '2019 C1 Q9', 'three variables that pass values along; one row out of step spoils every later row',
      'The algorithm below is run.',
      ('a', 'Complete a trace table to show the values of z, x and y at the end of each of the first five passes.', S(4, '1, 1, 1', '2, 1, 2', '3, 2, 3 and 5, 3, 5', '8, 5, 8')),
      ('b', 'State the output.', S(1, '34')),
      ('c', 'Lines 5 and 6 are exchanged. State the values of x and y after the first two passes.', S(2, 'after pass 1: x = 1, y = 1', 'after pass 2: x = 2, y = 2')), code=number(pw))
    x, y = 0, 1; T = []
    for _ in range(5): z = x + y; x = y; y = z; T.append((z, x, y))
    assert T == [(1, 1, 1), (2, 1, 2), (3, 2, 3), (5, 3, 5), (8, 5, 8)]
    x, y = 0, 1
    for w in ((1, 1), (2, 2)): z = x + y; y = z; x = y; assert (x, y) == w
    mg = ['set i = 0', 'set j = 0', 'set k = 0', 'while (i < n AND j < m)', '    if (a[i] < b[j]) then', '        set c[k] = a[i]', '        set i = i + 1', '    else', '        set c[k] = b[j]', '        set j = j + 1', '    end if', '    set k = k + 1', 'end while']
    C = [None] * 5; pseudo.run(mg, {'a': [2, 9, 15], 'b': [4, 6], 'c': C, 'n': 3, 'm': 2}); assert C == [2, 4, 6, None, None]
    A(TD, 1930, '2023 C1 Q5', 'an algorithm that is correct as far as it goes: the tester has to see what is missing at the end',
      'The algorithm below should merge two sorted arrays, a (with n elements) and b (with m elements), into one sorted array, c. It is tested with a = 2, 9, 15 and b = 4, 6.',
      ('a', 'State the values that are stored in c.', S(2, '2, 4, 6', 'nothing is stored in c[3] and c[4]')),
      ('b', 'Explain the error.', S(2, 'the loop ends as soon as one array has been used up', 'so the values that are left in the other array, 9 and 15, are never copied')),
      ('c', 'Write the lines that should be added after the loop.', S(4, 'a loop while i < n', 'that copies a[i] to c[k] and adds 1 to both indexes', 'a loop while j < m', 'that copies b[j] to c[k] and adds 1 to both indexes')),
      ('d', 'Give one other set of test data that should be used, and explain why.', S(2, 'one of the arrays is empty, or all of the values of b are greater than those of a', 'the main loop is then carried out no times, or a is used up first, so that the other copying loop is tested')), code=number(mg))
    dt = ['input target', 'set low = 0', 'set high = n - 1', 'set found = FALSE', 'while (low < high AND found = FALSE)', '    set mid = (low + high) DIV 2', '    if (list[mid] = target) then', '        set found = TRUE', '    else if (list[mid] < target) then', '        set low = mid + 1', '    else', '        set high = mid - 1', '    end if', 'end while', 'output found']
    L = [10, 20, 30, 40, 50, 60, 70]; miss = [t for t in L if not out(dt, {'list': L, 'n': 7}, [t])[0]]; assert miss == [10, 30, 50, 70]
    A(TD, 1950, '2020 C1 Q11', 'one symbol wrong in a binary search: the tests that pass, the tests that fail and the pattern behind them',
      'A programmer tests the binary search below on the array 10, 20, 30, 40, 50, 60, 70. It correctly finds 40, 20 and 60.',
      ('a', 'Trace a search for 30, giving the values of low, high and mid in each pass. State the output.', S(4, 'pass 1: low = 0, high = 6, mid = 3', 'pass 2: low = 0, high = 2, mid = 1', 'low then becomes 2, which is equal to high, so the loop ends', 'FALSE')),
      ('b', 'State the correction that is needed, and explain why it works.', S(2, 'line 5: low <= high', 'when low is equal to high, there is still one element that has not been examined')),
      ('c', 'State the other three values in the array that are not found.', S(1, '10, 50 and 70')),
      ('d', 'Suggest a better set of tests for a search algorithm.', S(3, 'search for every value in the array, including the first and the last', 'search for values that are not in the array: too small, too large and between two elements', 'use arrays with one element and with no elements')), code=number(dt))
    cl = ['input h', 'input m', 'input add', 'set m = m + add', 'if (m >= 60) then', '    set m = m - 60', '    set h = h + 1', 'end if', 'output h , m']
    assert out(cl, None, [9, 50, 25]) == [(10, 15)] and out(cl, None, [23, 50, 25]) == [(24, 15)] and out(cl, None, [9, 10, 130]) == [(10, 80)]
    A(TD, 1910, '2019 C1 Q11', 'tests to be invented so that two hidden faults appear, and the smallest repair for each',
      'The algorithm below should add a number of minutes to a time on the 24-hour clock. The tester has used only the data h = 9, m = 50, add = 25, for which the output, 10 and 15, is correct.',
      ('a', 'Give test data that shows an error in the hours, and state the output and the correct answer.', S(3, 'a time that passes midnight, such as 23, 50 and 25', 'output: 24 and 15', 'correct answer: 0 and 15')),
      ('b', 'Give test data that shows an error in the minutes, and state the output and the correct answer.', S(3, 'a value of add that is large enough for the minutes to be 120 or more, such as 9, 10 and 130', 'output: 10 and 80', 'correct answer: 11 and 20')),
      ('c', 'Rewrite lines 5 to 8 so that both errors are corrected.', S(3, 'set h = h + m DIV 60', 'set m = m MOD 60', 'set h = h MOD 24', '!The hours must be changed before m is replaced by m MOD 60.')), code=number(cl))
    A(TE, 1950, '2023 C1 Q5', 'a banded answer on why tested software still fails, with a real choice about time',
      'A bank has written a new version of its phone app. The programmers have tested it for a month and have found no errors for a week. The manager wants to release it to all 6 million customers tomorrow. The test team asks for three more weeks.\nDiscuss what the bank should do.' + SYN,
      scheme=essay(9, 'The limits of testing, the risks for this bank and a staged alternative are all considered before a justified decision.',
        'finding no errors for a week does not show that there are none', 'the programmers may test only what they expect users to do', 'customers have hundreds of models of phone and versions of operating system', 'normal, boundary and erroneous data should have been used for every input', 'black box testing against the specification should be carried out by people who did not write the code', 'white box testing should show that every route through the code has been used', 'the app must be tested with a very large number of users at the same time', 'security testing, such as penetration testing, is essential for a bank', 'an error could show customers the wrong balance or stop payments, and trust would be lost', 'delay also has a cost: the old version may have faults, and rivals may move first', 'a beta version could be given to a few thousand customers first', 'the release could then be made in stages, with a way of returning to the old version', 'older tests should be repeated after each correction', 'the bank must watch for errors after the release and have staff ready to correct them'))

def others(B):
    A = Set(B, 'Trees', 'trtop3').add
    hp = ['function height(p)', '    if (p = -1) then', '        return 0', '    end if', '    set a = height(left[p])', '    set b = height(right[p])', '    if (a > b) then', '        return a + 1', '    else', '        return b + 1', '    end if', 'end function']
    r = build([50, 30, 70, 20, 40, 35]); h = lambda n: 0 if n is None else 1 + max(h(n.l), h(n.r)); assert h(r) == 4 and h(r.l) == 3 and h(r.r) == 1
    A('Binary trees', 1940, '2024 C1 Q3', 'recursion on a tree where two results are combined: the purpose is found from the leaves upwards',
      'A binary search tree is held in the arrays data, left and right. It is shown in Figure 1. The function below is called with the index of a node.',
      ('a', 'State the value that is returned for each of these nodes: 35, 40, 70, 30 and 50.', S(4, '35 and 70: 1', '40: 2', '30: 3', '50: 4')),
      ('b', 'State what the function finds.', S(1, 'the number of levels in the tree (its height) below and including the node')),
      ('c', 'State the number of calls that are made for the whole tree, including the calls for null pointers.', S(2, '6 nodes and 7 null pointers', '13')),
      ('d', 'The tree is said to be balanced if, for every node, the values returned for its two sides differ by no more than 1. State whether this tree is balanced, giving a reason.', S(2, 'it is not balanced', 'at 50, the left side returns 3 and the right side returns 1')), code=number(hp), diagram=tree_svg(r))
    A('Tree traversals', 1930, '2017 C1 Q9', 'copying, deleting and printing: which order of visiting suits each job, reasoned from what must happen first',
      'A binary search tree holds the numbers 50, 30, 70, 20, 40, added in this order. Smaller numbers are on the left.',
      ('a', 'State the output of a pre-order, an in-order and a post-order traversal.', S(3, 'pre-order: 50, 30, 20, 40, 70', 'in-order: 20, 30, 40, 50, 70', 'post-order: 20, 40, 30, 70, 50')),
      ('b', 'The numbers are to be saved in a file, so that adding them to an empty tree in the order of the file makes exactly the same tree. State which traversal should be used, and explain why.', S(2, 'pre-order', 'each node is added before the nodes below it, so the root is first and every branch starts from the same node')),
      ('c', 'Explain what would happen if the file were made with an in-order traversal.', S(1, 'the numbers would be added in ascending order, so every node would be on the right and the tree would be like a linked list')),
      ('d', 'All of the nodes are to be deleted, one at a time. Explain why a post-order traversal is suitable.', S(2, 'both sides of a node are deleted before the node itself', 'so the pointers to them are not lost')))
    r = build([50, 30, 70, 20, 40]); P = order(r, 'pre'); assert P == [50, 30, 20, 40, 70] and order(r, 'post') == [20, 40, 30, 70, 50] and order(build(P), 'pre') == P
    nx = ['if (right[p] <> -1) then', '    set q = right[p]', '    while (left[q] <> -1)', '        set q = left[q]', '    end while', 'end if']
    A('Binary trees', 1970, '2026 C1 Q9', 'a deletion written in full for the hardest case, with the others recognised',
      'A binary search tree is held in the arrays data, left and right. The value -1 shows that there is no node. The variable p holds the index of a node that is to be deleted. This node has nodes on both sides.\nThe number in the node is replaced by the smallest number on its right side, and the node that held that number is then removed.',
      ('a', 'Explain why this replacement keeps the tree in the correct order.', S(2, 'it is greater than everything on the left side of p', 'and smaller than everything else on the right side')),
      ('b', 'Explain why the node that is then removed can never have a node on its left.', S(1, 'a node on its left would hold a smaller number, so it would not have been the smallest')),
      ('c', 'Write an algorithm, in pseudo-code, to carry out the deletion.', S(6, 'start at right[p] and store the node before it (p)', 'loop while there is a node on the left', 'move to the left, updating the node before', 'copy the number into data[p]', 'when the node was reached by going left, set the left pointer of the node before to right[q]', 'when it is right[p] itself, set right[p] to right[q]')),
      expl='Model answer (run on test data):\nset before = p\nset q = right[p]\nwhile (left[q] <> -1)\n    set before = q\n    set q = left[q]\nend while\nset data[p] = data[q]\nif (before = p) then\n    set right[p] = right[q]\nelse\n    set left[before] = right[q]\nend if\nAlternative solutions are acceptable if correct.')
    dl = ['set before = p', 'set q = right[p]', 'while (left[q] <> -1)', '    set before = q', '    set q = left[q]', 'end while', 'set data[p] = data[q]', 'if (before = p) then', '    set right[p] = right[q]', 'else', '    set left[before] = right[q]', 'end if']
    from t_c1_theory2 import arrays
    for ks in ([50, 30, 70, 60, 80, 65], [50, 30, 70, 80], [50, 30, 70]):
        d, l, rr = arrays(build(ks)); pseudo.run(dl, {'data': d, 'left': l, 'right': rr, 'p': 0})
        def V(i, o):
            if i != -1: V(l[i], o); o.append(d[i]); V(rr[i], o)
            return o
        assert V(0, []) == sorted(set(ks) - {50})
    A = Set(B, 'Complexity and Big O', 'cxtop3').add
    A('Growth rates', 1920, '2021 C1 Q12', 'measurements to growth rates: ratios have to be calculated and one set of data does not fit at first',
      'A student measures the time that three programs take for different numbers of items. The results are shown in Figure 1.',
      ('a', 'Determine the growth rate of each program, using Big O notation. Show how you decided.', S(6, 'P: the time is multiplied by 4 when n is doubled', 'O(n²)', 'Q: the same amount (3 ms) is added when n is doubled', 'O(log n)', 'R: the time is multiplied by about 2 when n is doubled, more closely as n increases', 'O(n)')),
      ('b', 'Program R takes 10 ms before it begins to work on the data. Explain why this makes its results hard to judge from the first two rows.', S(1, 'the fixed 10 ms is a large part of the short times, but becomes unimportant as n increases')),
      ('c', 'Estimate the time that each program would take for 16 000 items.', S(3, 'P: 512 ms', 'Q: 42 ms', 'R: 90 ms')), diagram=table(['n', 'P (ms)', 'Q (ms)', 'R (ms)'], [[1000, 2, 30, 15], [2000, 8, 33, 20], [4000, 32, 36, 30], [8000, 128, 39, 50]], 'Figure 1'))
    assert [2 * 4 ** k for k in range(5)] == [2, 8, 32, 128, 512] and [10 + 5 * 2 ** k for k in range(5)] == [15, 20, 30, 50, 90]
    sq = ['set i = 1', 'set count = 0', 'while (i * i <= n)', '    if (n MOD i = 0) then', '        set count = count + 2', '        if (i * i = n) then', '            set count = count - 1', '        end if', '    end if', '    set i = i + 1', 'end while', 'output count']
    assert [out(sq, {'n': k})[0] for k in (12, 36, 13)] == [6, 9, 2]
    A('Big O of a given algorithm', 1960, '2022 C1 Q9', 'a loop that stops at the square root: the growth rate is not one of the learnt names',
      'The algorithm below counts the factors of the whole number n. For example, the factors of 12 are 1, 2, 3, 4, 6 and 12.',
      ('a', 'State the output when n is 36, and explain the purpose of lines 6 to 8.', S(3, '9', 'factors are counted in pairs, such as 4 and 9', 'when n is a square number, its square root is one factor and not two')),
      ('b', 'State the number of passes through the loop when n is 10 000 and when n is 1 000 000.', S(2, '100', '1000')),
      ('c', 'Determine the growth rate of the time performance. Explain your answer.', S(2, 'the loop stops when i is the square root of n', 'O(√n)')),
      ('d', 'A simpler algorithm tests every number from 1 to n. State its growth rate, and state which algorithm is more efficient when n is large.', S(2, 'O(n)', 'the algorithm above, because √n grows more slowly than n')), code=number(sq))
    A('Big O of a given algorithm', 1930, 'SAM C1 Q10', 'the cost of calls hidden inside a loop: a short program with a long running time',
      'The function contains(list, x) carries out a linear search of an array. The function sort(list) uses a merge sort. Both arrays, a and b, have n elements. State the growth rate of the time performance of each program, using Big O notation, and explain your answer.',
      ('a', 'for i = 0 to n - 1\n    if (contains(b, a[i]) = TRUE) then\n        output a[i]\n    end if\nnext i', S(2, 'O(n²)', 'the loop is carried out n times and each search takes up to n steps')),
      ('b', 'call sort(a)\ncall sort(b)', S(2, 'O(n log n)', 'the two sorts are carried out one after the other, so the constant 2 is ignored')),
      ('c', 'for i = 0 to n - 1\n    call sort(a)\nnext i', S(2, 'O(n² log n)', 'n sorts are carried out, each of O(n log n)')),
      ('d', 'Suggest a change to the program in part (a) that would make it more efficient, and state the new growth rate.', S(2, 'sort b first and then use a binary search for each element of a', 'O(n log n)')))
    A = Set(B, 'Object-oriented programming', 'ootop3').add
    A('Classes and objects', 1950, '2020 C1 Q9', 'a structure hidden inside a class: the methods stay the same when the inside changes',
      'A class called Queue is to be written. Other programmers will use only its public methods: add(item), remove(), which returns the item at the front, and isEmpty().',
      ('a', 'Write the class, in pseudo-code. The items should be held in a private array with 100 elements that is used as a circular queue.', S(8, 'private attributes for the array, the front and the number of items (or the rear)', 'a constructor that sets the queue to be empty', 'add: test for a full queue', 'add: store the item at the end and update the count or the pointer', 'remove: test for an empty queue', 'remove: return the item at the front and move the front pointer', 'use MOD 100 when the pointers move', 'isEmpty: return TRUE when there are no items')),
      ('b', 'The array is later replaced by a linked list. Explain why programs that use the class do not have to be changed, and state the name of this principle.', S(2, 'they use only the public methods, whose names, parameters and results are the same', 'encapsulation (accept information hiding)')),
      expl='Model answer:\nclass Queue\n    private items[100]\n    private front\n    private count\n    public procedure new()\n        set front = 0\n        set count = 0\n    end procedure\n    public function isEmpty()\n        return (count = 0)\n    end function\n    public procedure add(item)\n        if (count = 100) then\n            output "Full"\n        else\n            set items[(front + count) MOD 100] = item\n            set count = count + 1\n        end if\n    end procedure\n    public function remove()\n        if (count = 0) then\n            output "Empty"\n            return null\n        else\n            set item = items[front]\n            set front = (front + 1) MOD 100\n            set count = count - 1\n            return item\n        end if\n    end function\nend class\nAlternative solutions are acceptable if correct.')
    A('Inheritance and polymorphism', 1930, '2021 C1 Q9', 'when inheritance forces a class to promise something that it cannot do',
      'In a game, the class Bird has the methods eat() and fly(). The classes Robin and Eagle inherit from Bird. A programmer now adds the class Penguin, which also inherits from Bird. Penguins cannot fly.',
      ('a', 'The programmer overrides fly() in Penguin so that it does nothing. Explain a problem that this could cause.', S(2, 'other code calls fly() for every Bird and expects it to move', 'for example, a loop that waits for all of the birds to leave the screen would never end')),
      ('b', 'Suggest a better set of classes, stating which methods belong to each and what each inherits from.', S(4, 'Bird has eat() only', 'a class FlyingBird inherits from Bird and has fly()', 'Robin and Eagle inherit from FlyingBird', 'Penguin inherits from Bird')),
      ('c', 'The game has an array of Bird objects. Explain why a program can call eat() for every object in it without testing which class each belongs to.', S(2, 'every subclass inherits eat() or has its own version of it', 'the correct version is chosen for each object when the program runs (polymorphism)')))
    A = Set(B, 'Sorting algorithms', 'sotop3').add
    A('Sort traces', 1720, '2020 C1 Q1', 'a merge sort followed through its splits and joins, with the comparisons of the last merge',
      'A merge sort is used to put the list 8, 3, 5, 1 into ascending order.',
      ('a', 'Show how the list is split until each part holds one item.', S(2, '8, 3 and 5, 1', '8 and 3 and 5 and 1')),
      ('b', 'Show the lists after each stage of merging.', S(2, '3, 8 and 1, 5', '1, 3, 5, 8')),
      ('c', 'State the pairs of items that are compared in the final merge, in order.', S(3, '3 and 1', '3 and 5', '8 and 5')),
      ('d', 'State the number of stages of merging that would be needed for a list of 64 items.', S(1, '6')))
    l1, l2, cmpd = [3, 8], [1, 5], []
    while l1 and l2: cmpd.append((l1[0], l2[0])); (l1 if l1[0] < l2[0] else l2).pop(0)
    assert cmpd == [(3, 1), (3, 5), (8, 5)]
    A('Algorithm theory', 1780, '2023 C1 Q10', 'a sort identified from its passes, with the reason; four snapshots of data and three candidates',
      'The list 6, 2, 9, 4, 1 is sorted into ascending order by three different algorithms. The list after the first two passes of each is shown in Figure 1.',
      ('a', 'Identify which algorithm is the bubble sort, which is the insertion sort and which is the selection sort. Give a reason for each.', S(6, 'X is the insertion sort', 'the first three items are in order among themselves, and the rest have not been touched', 'Y is the bubble sort', 'the largest items have moved to the end', 'Z is the selection sort', 'the smallest items have been exchanged into the first places')),
      ('b', 'State the list after the third pass of the insertion sort.', S(1, '2, 4, 6, 9, 1')), diagram=table(['Algorithm', 'After pass 1', 'After pass 2'], [['X', '2, 6, 9, 4, 1', '2, 6, 9, 4, 1'], ['Y', '2, 6, 4, 1, 9', '2, 4, 1, 6, 9'], ['Z', '1, 2, 9, 4, 6', '1, 2, 9, 4, 6']], 'Figure 1'))
    b = [6, 2, 9, 4, 1]; s1 = []
    for i in range(4):
        for j in range(4 - i):
            if b[j] > b[j + 1]: b[j], b[j + 1] = b[j + 1], b[j]
        s1.append(b[:])
    assert s1[:2] == [[2, 6, 4, 1, 9], [2, 4, 1, 6, 9]]
