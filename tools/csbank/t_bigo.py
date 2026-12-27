"""Component 1 Big O on a given algorithm: twins of 2017 Q10, 2019, Oct 2020, Oct 2021 Q3, 2022, 2023 Q5 and 2024 Q7
((a) time and Big O [5], memory [2], type and graph [4]), the 2018 graphs-to-identify item and the specimen's
matrix (O(n^2) memory) case. Every listing is board pseudocode and is run by pseudo.py on test data before use, so the
algorithm really does what its stem says. June 2025 C1 is kept unseen."""
import random
import pseudo
from core import pts

TOPIC = 'Complexity and Big O'
SUB = 'Big O of a given algorithm'

def number(lines):
    return ['%-3d %s' % (i + 1, l) if l.strip() else '%-3d' % (i + 1) for i, l in enumerate(lines)]

A_STEM = 'Evaluate the efficiency of the %s algorithm and, using Big O notation, determine the growth rate for the time performance.'
M_STEM = 'Determine the growth rate of memory space during a single run of the algorithm.'
G_STEM = 'Identify the type of time complexity and draw a graph of the algorithm above to illustrate the order of time performance. Graph paper is not required.'

SHAPE = {
    'O(n)': ('linear', 'a straight line from the origin: time rises in proportion to n', 'doubling n doubles the time'),
    'O(n²)': ('polynomial (quadratic)', 'a curve that gets steeper as n grows (a parabola)', 'doubling n roughly quadruples the time'),
    'O(log n)': ('logarithmic', 'a curve that rises quickly then flattens out', 'doubling n adds only one more pass of the loop'),
    'O(n³)': ('polynomial (cubic)', 'a curve that gets steeper much faster than n²', 'doubling n multiplies the time by about eight'),
}

def graph_rows(big):
    t, shape, _ = SHAPE[big]
    return [['1', '%s, %s' % (t, big)], ['1', 'vertical axis labelled time (or number of operations)'], ['1', 'horizontal axis labelled n, the number of items (input size)'], ['1', 'correct shape: ' + shape]]

def mem_rows(kind):
    if kind == 'matrix':
        return [['1', 'the data is a two-dimensional n by n array, so it holds n² items, plus a fixed number of single variables'], ['1', 'memory grows with the square of n: O(n²) (the extra variables are constant, O(1))']]
    return [['1', 'only uses one data structure, a one-dimensional array of n items, plus a fixed number of single variables'], ['1', 'no extra memory is needed as n grows: constant, O(1) extra space (O(n) including the array itself)']]

# ---------- contexts ----------
SEARCH_CTX = [('booking references', 'string', ['BK204', 'BK117', 'BK390', 'BK052'], 'BK390'), ('student ID numbers', 'integer', [5023, 4410, 6178, 5590], 6178),
              ('postcodes', 'string', ['CF10', 'SA1', 'NP20', 'LL57'], 'NP20'), ('product barcodes', 'integer', [50213, 77801, 40922, 61155], 40922),
              ('usernames', 'string', ['ffox', 'jlee', 'mrai', 'tobe'], 'mrai')]
NUM_CTX = [('daily rainfall readings in millimetres', 'float'), ('race lap times in seconds', 'float'), ('test scores', 'integer'), ('hourly temperature readings', 'float'), ('ticket sales for each day', 'integer')]

def t_linear(ctx, rng):
    what, typ, data, target = ctx
    code = ['Algorithm Search', 'declare i as integer', 'declare found as Boolean', 'declare target as %s' % typ, '', 'input target', 'set i = 0', 'set found = FALSE',
            'while (i < n AND found = FALSE)', '    if (myArray[i] = target) then', '        set found = TRUE', '    else', '        set i = i + 1', '    end if', 'end while',
            'if (found = TRUE) then', '    output "Found at position ", i', 'else', '    output "Not found"', 'end if']
    g = pseudo.run(code, {'myArray': data, 'n': len(data)}, inputs=[target])
    assert g['OUT'] == [('Found at position ', data.index(target))]
    stem = 'The following algorithm searches an unsorted one-dimensional %s array (myArray) of n %s for a value that is input.' % (typ, what)
    time = pts(['the while loop runs at most n times (worst case: the value is last or not present)', 'each pass does a constant amount of work: one comparison and one assignment, so about 2n + 4 operations in total', 'the total is dominated by the n term; constants and the instructions outside the loop are ignored', 'growth rate O(n)', 'best case O(1): the value is in myArray[0] and the loop stops after one pass (the found flag)', 'linear: doubling n doubles the worst case time; fine for small arrays but slower than a binary search on large sorted data'], 5)
    return stem, code, time, 'O(n)', 'array', 'search'

def t_queue(ctx, rng):
    what, typ, data, target = ctx
    code = ['Algorithm QueueSearch', 'declare p as integer', 'declare found as Boolean', 'declare item as %s' % typ, '', 'input item', 'set p = front', 'set found = FALSE',
            'while (p <= rear AND found = FALSE)', '    if (queue[p] = item) then', '        set found = TRUE', '    end if', '    set p = p + 1', 'end while', 'output found']
    g = pseudo.run(code, {'queue': data, 'front': 0, 'rear': len(data) - 1}, inputs=[target])
    assert g['OUT'] == [(True,)]
    stem = 'A queue of %s is held in a one-dimensional array (queue) with pointers front and rear. The following algorithm searches the queue, from the front, for an item that is input. The queue holds n items.' % what
    time = pts(['the loop runs at most n times, from front to rear', 'each pass does one comparison and one increment: about 2n + 4 operations', 'the n term dominates; the constant instructions are ignored', 'growth rate O(n)', 'best case O(1) when the item is at the front', 'linear: the time grows in direct proportion to the length of the queue'], 5)
    return stem, code, time, 'O(n)', 'array', 'search'

def t_stats(ctx, rng):
    what, typ = ctx
    data = [12.5, 3.0, 8.25, 19.0, 7.5] if typ == 'float' else [41, 67, 52, 88, 35]
    code = ['Algorithm Summary', 'declare i as integer', 'declare high as %s' % typ, 'declare low as %s' % typ, 'declare total as %s' % typ, '',
            'set high = myArray[0]', 'set low = myArray[0]', 'set total = myArray[0]', 'set i = 1', 'while (i < n)', '    if (myArray[i] > high) then', '        set high = myArray[i]',
            '    elseif (myArray[i] < low) then', '        set low = myArray[i]', '    end if', '    set total = total + myArray[i]', '    set i = i + 1', 'end while',
            'output "Highest: ", high', 'output "Lowest: ", low', 'output "Mean: ", total / n']
    g = pseudo.run(code, {'myArray': data, 'n': len(data)})
    assert g['OUT'] == [('Highest: ', max(data)), ('Lowest: ', min(data)), ('Mean: ', sum(data) / len(data))]
    stem = 'The following algorithm outputs the highest, lowest and mean of n %s held in a one-dimensional %s array (myArray). You can assume the array has already been populated with data.' % (what, typ)
    time = pts(['the loop runs n - 1 times (i from 1 to n - 1)', 'each pass does a constant number of operations (up to two comparisons and two or three assignments), so about 4(n - 1) + 7 operations', 'the n term dominates; the constant work before and after the loop is ignored', 'growth rate O(n)', 'every case is the same: the whole array is always visited, so best = worst = O(n)', 'linear: doubling the number of readings doubles the time, which is efficient'], 5)
    return stem, code, time, 'O(n)', 'array', 'statistics'

def t_bubble(ctx, rng):
    what, typ = ctx
    desc = rng.random() < 0.5
    data = [12.5, 3.0, 8.25, 19.0, 7.5] if typ == 'float' else [41, 67, 52, 88, 35]
    code = ['Algorithm Sort', 'declare i as integer', 'declare j as integer', 'declare temp as %s' % typ, '', 'for i = 0 to n - 2', '    for j = 0 to n - 2',
            '        if (myArray[j] %s myArray[j + 1]) then' % ('<' if desc else '>'), '            set temp = myArray[j]', '            set myArray[j] = myArray[j + 1]', '            set myArray[j + 1] = temp', '        end if', '    next j', 'next i']
    arr = list(data)
    pseudo.run(code, {'myArray': arr, 'n': len(arr)})
    assert arr == sorted(data, reverse=desc)
    stem = 'The following algorithm sorts n %s, held in a one-dimensional %s array (myArray), into %s order.' % (what, typ, 'descending' if desc else 'ascending')
    time = pts(['the outer loop runs n - 1 times', 'the inner loop runs n - 1 times for every pass of the outer loop', 'so (n - 1)² = n² - 2n + 1 comparisons, plus up to three assignments for each swap', 'the n² term dominates; lower terms and constants are ignored', 'growth rate O(n²)', 'there is no early exit, so even a sorted array takes n² time: inefficient for large n'], 5)
    return stem, code, time, 'O(n²)', 'array', 'sort'

def t_flag(ctx, rng):
    what, typ = ctx
    data = [12.5, 3.0, 8.25, 19.0, 7.5] if typ == 'float' else [41, 67, 52, 88, 35]
    code = ['Algorithm FlagSort', 'declare i as integer', 'declare temp as %s' % typ, 'declare swapped as Boolean', '', 'repeat', '    set swapped = FALSE', '    set i = 0',
            '    while (i < n - 1)', '        if (myArray[i] < myArray[i + 1]) then', '            set temp = myArray[i]', '            set myArray[i] = myArray[i + 1]', '            set myArray[i + 1] = temp',
            '            set swapped = TRUE', '        end if', '        set i = i + 1', '    end while', 'until swapped = FALSE']
    arr = list(data)
    pseudo.run(code, {'myArray': arr, 'n': len(arr)})
    assert arr == sorted(data, reverse=True)
    stem = 'The following algorithm sorts n %s, held in a one-dimensional %s array (myArray), into descending order.' % (what, typ)
    time = pts(['each pass of the repeat loop makes n - 1 comparisons (the inner while loop)', 'in the worst case (array in ascending order) up to n passes are needed', 'so about n(n - 1) = n² - n comparisons, plus the swaps', 'the n² term dominates', 'growth rate O(n²) in the worst and average case', 'best case O(n): an array already in order needs one pass, because the swapped flag stays FALSE and ends the loop'], 5)
    return stem, code, time, 'O(n²)', 'array', 'sort'

def t_dups(ctx, rng):
    what, typ, data, target = ctx
    data = data + [data[1]]
    code = ['Algorithm Duplicates', 'declare i as integer', 'declare j as integer', 'declare count as integer', '', 'set count = 0', 'for i = 0 to n - 2', '    for j = i + 1 to n - 1',
            '        if (myArray[i] = myArray[j]) then', '            set count = count + 1', '        end if', '    next j', 'next i', 'output "Duplicate pairs: ", count']
    g = pseudo.run(code, {'myArray': data, 'n': len(data)})
    assert g['OUT'] == [('Duplicate pairs: ', 1)]
    stem = 'The following algorithm counts how many pairs of entries are the same in an array (myArray) of n %s.' % what
    time = pts(['the outer loop runs n - 1 times', 'the inner loop runs n - 1 times on the first pass, then n - 2, down to 1', 'so (n - 1) + (n - 2) + ... + 1 = n(n - 1) / 2 comparisons, which is ½n² - ½n', 'the n² term dominates; the ½ and the lower term are ignored', 'growth rate O(n²)', 'quadratic: doubling n roughly quadruples the time, so this is slow for large arrays (sorting first, then comparing neighbours, would be faster)'], 5)
    return stem, code, time, 'O(n²)', 'array', 'search'

def t_binary(ctx, rng):
    what, typ, data, target = ctx
    data = sorted(data)
    code = ['Algorithm BinarySearch', 'declare low as integer', 'declare high as integer', 'declare mid as integer', 'declare found as Boolean', 'declare item as %s' % typ, '',
            'input item', 'set low = 0', 'set high = n - 1', 'set found = FALSE', 'while (low <= high AND found = FALSE)', '    set mid = (low + high) DIV 2',
            '    if (myArray[mid] = item) then', '        set found = TRUE', '    elseif (myArray[mid] < item) then', '        set low = mid + 1', '    else', '        set high = mid - 1', '    end if', 'end while', 'output found']
    for t in data:
        assert pseudo.run(code, {'myArray': data, 'n': len(data)}, inputs=[t])['OUT'] == [(True,)]
    stem = 'The following algorithm searches a one-dimensional %s array (myArray) of n %s, sorted into ascending order, for an item that is input.' % (typ, what)
    time = pts(['each pass of the loop halves the part of the array still to be searched', 'so the loop runs at most log₂ n + 1 times', 'each pass does a constant amount of work (one calculation and up to two comparisons): about 3 log₂ n + 5 operations', 'the log n term dominates', 'growth rate O(log n)', 'logarithmic: doubling n adds only one pass, so this is very efficient for large arrays; best case O(1) when the middle item is found first'], 5)
    return stem, code, time, 'O(log n)', 'array', 'search'

def t_matrix(ctx, rng):
    what, typ = ctx
    data = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    code = ['Algorithm GridTotal', 'declare r as integer', 'declare c as integer', 'declare total as %s' % typ, '', 'set total = 0', 'for r = 0 to n - 1', '    for c = 0 to n - 1',
            '        set total = total + grid[r,c]', '    next c', 'next r', 'output "Total: ", total']
    g = pseudo.run(code, {'grid': data, 'n': 3})
    assert g['OUT'] == [('Total: ', 45)]
    stem = 'A grid of %s is held in a two-dimensional array (grid) with n rows and n columns. The following algorithm outputs the total of every value in the grid.' % what
    time = pts(['the outer loop runs n times', 'the inner loop runs n times for each pass of the outer loop', 'so the addition is carried out n × n = n² times, about n² + 2 operations', 'the n² term dominates', 'growth rate O(n²)', 'quadratic: doubling the number of rows and columns makes four times as many values to add'], 5)
    return stem, code, time, 'O(n²)', 'matrix', 'total'

def t_triple(ctx, rng):
    what, typ = ctx
    data = [41, 67, 52, 88, 35]
    code = ['Algorithm Triples', 'declare i as integer', 'declare j as integer', 'declare k as integer', 'declare count as integer', 'declare target as integer', '', 'input target', 'set count = 0',
            'for i = 0 to n - 1', '    for j = 0 to n - 1', '        for k = 0 to n - 1', '            if (myArray[i] + myArray[j] + myArray[k] = target) then',
            '                set count = count + 1', '            end if', '        next k', '    next j', 'next i', 'output count']
    g = pseudo.run(code, {'myArray': data, 'n': 5}, inputs=[41 + 52 + 88])
    exp = sum(1 for a in data for b in data for c in data if a + b + c == 181)
    assert g['OUT'] == [(exp,)]
    stem = 'The following algorithm counts the ways that three of the n %s in myArray (repeats allowed) can add up to a target that is input.' % what.replace('readings in millimetres', 'readings')
    time = pts(['three nested loops, each running n times', 'so the comparison is carried out n × n × n = n³ times', 'the n³ term dominates; the constant instructions are ignored', 'growth rate O(n³)', 'polynomial (cubic): doubling n multiplies the time by about eight, so it soon becomes impractical'], 5)
    return stem, code, time, 'O(n³)', 'array', 'count'

TEMPLATES = [(t_linear, SEARCH_CTX, 'search', '2024 C1 Q7'), (t_queue, SEARCH_CTX, 'search', '2024 C1 Q7'), (t_stats, NUM_CTX, 'search', '2023 C1 Q5'),
             (t_bubble, NUM_CTX, 'sort', '2017 C1 Q10'), (t_flag, NUM_CTX, 'sort', '2021 C1 Q3'), (t_dups, SEARCH_CTX, 'duplicate check', '2020 C1 Q6'),
             (t_binary, SEARCH_CTX, 'binary search', '2022 C1 Q5'), (t_matrix, [('pixel brightness values', 'integer'), ('seat bookings', 'integer'), ('sensor readings', 'integer')], 'grid total', '2019 C1 Q6'),
             (t_triple, [('test scores', 'integer'), ('parcel weights', 'integer')], 'counting', '2019 C1 Q6')]

GRAPHS = [
    ('a horizontal straight line: the time stays the same however many items there are', 'O(1)', 'constant', 'for example reading myArray[0], or pushing onto a stack'),
    ('a curve that rises steeply at first and then flattens out', 'O(log n)', 'logarithmic', 'for example a binary search'),
    ('a straight line through the origin', 'O(n)', 'linear', 'for example a linear search'),
    ('a curve that gets steeper and steeper, doubling n quadruples the time', 'O(n²)', 'polynomial (quadratic)', 'for example a bubble sort with nested loops'),
    ('a curve where each extra item doubles the time', 'O(2ⁿ)', 'exponential', 'for example a recursive solution that tries every subset'),
]

def register(B):
    rng = random.Random(55)
    for fn, ctxs, word, src in TEMPLATES:
        for k, ctx in enumerate(ctxs):
            stem, code, time, big, mem, _ = fn(ctx, rng)
            lines = code
            graph_first = src in ('2017 C1 Q10', '2019 C1 Q6', '2020 C1 Q6', '2021 C1 Q3', '2022 C1 Q5', '2023 C1 Q5') and k % 2 == 0
            parts = [('a', A_STEM % word, time)]
            if graph_first:
                parts += [('b', M_STEM, mem_rows(mem)), ('c', G_STEM, graph_rows(big))]
            else:
                parts += [('b', G_STEM, graph_rows(big)), ('c', M_STEM, mem_rows(mem))]
            expl = 'Count how many times each loop runs, write the total as a formula in n, say which term dominates, then give the Big O. %s.' % SHAPE[big][2].capitalize()
            B.add(TOPIC, SUB, stem + '\nBelow is the algorithm.', parts=parts, code=lines, source=src, rating=1800 if big != 'O(n)' else 1760, tpl='bigo_' + fn.__name__, explanation=expl)
            B.add(TOPIC, SUB, stem + '\n' + A_STEM % word, scheme=time, code=lines, source=src, style='skill', rating=1740, tpl='bigo_time_' + fn.__name__, explanation=expl)
    # 2018: identify graphs, then draw one
    for desc, big, typ, eg in GRAPHS:
        B.add(TOPIC, 'Growth rates', 'A graph of time against the number of items, n, for an algorithm is %s.\nIdentify the order of time complexity shown, using Big O notation, and give an example of an algorithm with this growth rate.' % desc,
              scheme=[['1', '%s (%s)' % (big, typ)], ['1', eg]], source='2018 C1 Q6', style='skill', rating=1620, tpl='bigo_graph')
    B.add(TOPIC, 'Growth rates', 'Put the following growth rates in order, from the most efficient to the least efficient, and explain what happens to each as n doubles:\nO(n²), O(1), O(2ⁿ), O(log n), O(n)',
          scheme=[['1', 'O(1), O(log n), O(n), O(n²), O(2ⁿ)'], ['1', 'O(1) no change; O(log n) one more step'], ['1', 'O(n) doubles; O(n²) quadruples'], ['1', 'O(2ⁿ) squares: the time is multiplied by 2ⁿ']], source='2018 C1 Q6', style='skill', rating=1680, tpl='bigo_order')
    TH = [
        ('Explain why Big O notation ignores constants and lower order terms, using 3n² + 5n + 2 as an example.', pts(['Big O describes how the time grows as n becomes very large', 'for large n the n² term is far bigger than 5n + 2, so the lower terms make little difference', 'the constant 3 depends on the computer and the language, not on the algorithm, so it is dropped', 'so 3n² + 5n + 2 is O(n²)'], 4), '2021 C1 Q3', 1680),
        ('Explain the difference between the best case, average case and worst case time of a linear search, using Big O notation.', pts(['best case O(1): the item is the first one checked', 'worst case O(n): the item is last or not there, so every item is checked', 'average case about n/2 comparisons, which is still O(n)', 'Big O is usually quoted for the worst case, the upper bound on time'], 4), '2024 C1 Q7', 1660),
        ('Compare the time efficiency of a binary search and a linear search on a sorted array of one million items.', pts(['a linear search may need up to 1 000 000 comparisons: O(n)', 'a binary search halves the list each time, so needs at most about 20 comparisons (log₂ of a million): O(log n)', 'so the binary search is far faster on large sorted data', 'but a binary search needs the data sorted first; a linear search works on unsorted data'], 4), '2022 C1 Q5', 1700),
        ('Explain what is meant by the space complexity of an algorithm, and why an in-place sort has O(1) extra space.', pts(['space complexity is how the memory needed grows with the size of the input, n', 'an in-place sort rearranges the items inside the original array', 'it only needs a fixed number of extra variables, such as a loop counter and a temporary variable for swaps', 'so the extra memory does not grow with n: O(1)'], 4), '2021 C1 Q3', 1660),
        ('Explain why an algorithm with exponential time complexity is described as intractable for large inputs.', pts(['O(2ⁿ): each extra item doubles the time', 'so even moderate n (for example n = 100) would take longer than the age of the universe', 'the problem can be solved in principle but not in a reasonable time', 'heuristics or approximate solutions are used instead'], 3), '2018 C1 Q6', 1760),
    ]
    for q, sch, src, r in TH:
        B.add(TOPIC, 'Growth rates', q, scheme=sch, source=src, style='skill', rating=r, tpl='bigo_theory')
