"""Component 1 "write an algorithm" items (7 to 9 marks): twins of 2017 Q9 (quicksort), 2019 Q9 and 2023 Q10
(insertion sort), 2020 (bubble sort), 2022 Q10 (binary search), 2018 and 2024 Q8 (a calculation with a loop,
selection and accumulators). Merge sort, linear search, rogue values and input validation are added because the
specification lists them but no live paper has asked yet.

Every model answer is board pseudocode and is run by pseudo.py on several test arrays before it is written into a
scheme. June 2025 C1 is kept unseen."""
import random
import pseudo
from core import pts

SORT, SEARCH, ALG = 'Sorting algorithms', 'Searching algorithms', 'Algorithms'

BUBBLE = ['declare procedure bubbleSort', 'declare i as integer', 'declare swapped as Boolean', 'declare temp as {T}', 'startproc', 'repeat', '    set swapped = FALSE', '    for i = 0 to len(myArray) - 2',
          '        if (myArray[i] {OP} myArray[i + 1]) then', '            set temp = myArray[i]', '            set myArray[i] = myArray[i + 1]', '            set myArray[i + 1] = temp', '            set swapped = TRUE',
          '        end if', '    next i', 'until swapped = FALSE', 'endproc']
BUBBLE_S = ['declare and initialise the variables (a loop counter, a temporary variable of the right type, a flag)', 'outer loop that repeats the passes', 'flag set to FALSE at the start of each pass',
            'inner loop over the array, stopping one before the end (len(myArray) - 2)', 'compare adjacent items, myArray[i] {OP} myArray[i + 1]', 'swap using a temporary variable',
            'set the flag to TRUE when a swap is made', 'outer loop terminates when a pass makes no swaps', 'works on the whole array, in {ORDER} order']

INSERTION = ['declare procedure insertionSort', 'declare i as integer', 'declare j as integer', 'declare current as {T}', 'startproc', 'for i = 1 to len(myArray) - 1', '    set current = myArray[i]', '    set j = i',
             '    while (j > 0 AND myArray[j - 1] {OP} current)', '        set myArray[j] = myArray[j - 1]', '        set j = j - 1', '    end while', '    set myArray[j] = current', 'next i', 'endproc']
INSERTION_S = ['declare and initialise the variables', 'outer loop from the second item (index 1) to the end', 'store the current item in a temporary variable', 'inner loop with the correct terminating condition: j > 0 AND myArray[j - 1] {OP} current',
               'shift the larger item one place to the right', 'decrement j', 'insert the current item at position j', 'outer loop increments i', 'works on the whole array, in {ORDER} order']

QUICK = ['declare procedure quickSort(low, high)', 'declare i as integer', 'declare j as integer', 'declare pivot as {T}', 'declare temp as {T}', 'startproc', 'set i = low', 'set j = high',
         'set pivot = myArray[(low + high) DIV 2]', 'while (i <= j)', '    while (myArray[i] {OPL} pivot)', '        set i = i + 1', '    end while', '    while (myArray[j] {OPR} pivot)', '        set j = j - 1', '    end while',
         '    if (i <= j) then', '        set temp = myArray[i]', '        set myArray[i] = myArray[j]', '        set myArray[j] = temp', '        set i = i + 1', '        set j = j - 1', '    end if', 'end while',
         'if (low < j) then', '    call quickSort(low, j)', 'end if', 'if (i < high) then', '    call quickSort(i, high)', 'end if', 'endproc']
QUICK_S = ['declare the procedure with low and high parameters', 'initialise the left and right pointers to low and high', 'choose a pivot (for example the middle item)', 'outer loop while the pointers have not crossed',
           'move the left pointer while its item is {LT} the pivot', 'move the right pointer while its item is {GT} the pivot', 'swap the two items using a temporary variable and move both pointers',
           'recursive call on the left part (low to j)', 'recursive call on the right part (i to high)', 'base case: a part of one item or fewer is not sorted again (the if tests)']

MERGE = ['declare procedure mergeSort(low, high)', 'declare mid as integer', 'declare i as integer', 'declare j as integer', 'declare k as integer', 'declare temp[high - low + 1] as {T}[]', 'startproc',
         'if (low < high) then', '    set mid = (low + high) DIV 2', '    call mergeSort(low, mid)', '    call mergeSort(mid + 1, high)', '    set i = low', '    set j = mid + 1', '    set k = 0',
         '    while (i <= mid AND j <= high)', '        if (myArray[i] {OPM} myArray[j]) then', '            set temp[k] = myArray[i]', '            set i = i + 1', '        else', '            set temp[k] = myArray[j]', '            set j = j + 1', '        end if', '        set k = k + 1', '    end while',
         '    while (i <= mid)', '        set temp[k] = myArray[i]', '        set i = i + 1', '        set k = k + 1', '    end while', '    while (j <= high)', '        set temp[k] = myArray[j]', '        set j = j + 1', '        set k = k + 1', '    end while',
         '    for k = 0 to high - low', '        set myArray[low + k] = temp[k]', '    next k', 'end if', 'endproc']
MERGE_S = ['declare the procedure with low and high parameters', 'base case: stop when the part has one item (low < high)', 'find the middle, (low + high) DIV 2', 'recursive call on the left half', 'recursive call on the right half',
           'merge loop while both halves have items left, comparing the front items', 'copy the {SMALLER} item into a temporary array and move that pointer', 'copy any items left in either half', 'copy the merged items back into myArray']

BINARY = ['declare procedure binarySearch(key)', 'declare low as integer', 'declare high as integer', 'declare mid as integer', 'declare found as Boolean', 'startproc', 'set low = 0', 'set high = len(myArray) - 1', 'set found = FALSE',
          'while (low <= high AND found = FALSE)', '    set mid = (low + high) DIV 2', '    if (myArray[mid] = key) then', '        set found = TRUE', '        output "Found: ", myArray[mid]', '    elseif (myArray[mid] < key) then',
          '        set low = mid + 1', '    else', '        set high = mid - 1', '    end if', 'end while', 'if (found = FALSE) then', '    output "Not found"', 'end if', 'endproc']
BINARY_S = ['declare and initialise low = 0 and high = len(myArray) - 1', 'initialise a found flag to FALSE', 'loop while low <= high and the key has not been found', 'calculate the midpoint, (low + high) DIV 2',
            'compare the middle item with the key', 'set found and output the item when it matches', 'set low = mid + 1 when the middle item is smaller than the key', 'set high = mid - 1 when it is larger', 'output a not found message after the loop']

LINEAR = ['declare procedure linearSearch(key)', 'declare i as integer', 'declare found as Boolean', 'startproc', 'set i = 0', 'set found = FALSE', 'while (i < len(myArray) AND found = FALSE)', '    if (myArray[i] = key) then',
          '        set found = TRUE', '    else', '        set i = i + 1', '    end if', 'end while', 'if (found = TRUE) then', '    output "Found at position ", i', 'else', '    output "Not found"', 'end if', 'endproc']
LINEAR_S = ['declare and initialise an index to 0', 'initialise a found flag to FALSE', 'loop until the end of the array or the key is found', 'compare myArray[i] with the key', 'set found when they match',
            'increment the index otherwise', 'output the position when found', 'output a not found message otherwise']

def fill(lines, **kw):
    out = []
    for l in lines:
        for k, v in kw.items(): l = l.replace('{%s}' % k, v)
        out.append(l)
    return out

INTS = [[41, 7, 88, 23, 7, 56, -3], [5, 4, 3, 2, 1], [1, 2, 3], [9], [], [12, 12, 12, 0, 99, 45, 31, 60]]
STRS = [['pear', 'apple', 'fig', 'kiwi', 'banana', 'date'], ['Zoe', 'adam', 'Bea'], ['b', 'a'], ['m']]

def check_sort(lines, data_sets, desc, call):
    for d in data_sets:
        arr = list(d)
        pseudo.run(lines, {'myArray': arr}, call=call.replace('N', str(len(arr) - 1)) if arr or 'quick' not in call and 'merge' not in call else None)
        assert arr == sorted(d, reverse=desc), (call, d, arr)

def check_search(lines, data, keys, binary):
    data = sorted(data) if binary else data
    for k in keys:
        g = pseudo.run(lines, {'myArray': list(data)}, call='binarySearch(%r)' % k if binary else 'linearSearch(%r)' % k)
        if k in data:
            assert g['OUT'] == ([('Found: ', k)] if binary else [('Found at position ', data.index(k))]), (k, g['OUT'])
        else:
            assert g['OUT'] == [('Not found',)], (k, g['OUT'])

def sort_items():
    out = []
    for name, lines, feats, src, r in [('Bubble Sort', BUBBLE, BUBBLE_S, '2020 C1 Q9', 1900), ('Insertion Sort', INSERTION, INSERTION_S, '2023 C1 Q10', 1920),
                                       ('quicksort', QUICK, QUICK_S, '2017 C1 Q9', 1980), ('Merge Sort', MERGE, MERGE_S, '2017 C1 Q9', 1980)]:
        for typ in ('integer', 'string'):
            for desc in (False, True):
                T = 'integer' if typ == 'integer' else 'string'
                kw = dict(T=T, ORDER='descending' if desc else 'ascending', OP='<' if desc else '>', OPL='>' if desc else '<', OPR='<' if desc else '>',
                          OPM='>=' if desc else '<=', LT='greater than' if desc else 'less than', GT='less than' if desc else 'greater than', SMALLER='larger' if desc else 'smaller')
                code = fill(lines, **kw)
                call = {'Bubble Sort': 'bubbleSort()', 'Insertion Sort': 'insertionSort()', 'quicksort': 'quickSort(0, N)', 'Merge Sort': 'mergeSort(0, N)'}[name]
                check_sort(code, INTS if typ == 'integer' else STRS, desc, call)
                feats_f = fill(feats, **kw)
                q = 'Write %s %s algorithm in pseudo-code that will sort the contents of a one-dimensional %s array (myArray) into %s order.' % ('an' if name[0] in 'AEIOU' else 'a', name, typ, kw['ORDER'])
                out.append((SORT, q, pts(feats_f, 9 if len(feats_f) >= 9 else len(feats_f)), src, r + (10 if typ == 'string' else 0), 'Model answer (run on test arrays):\n' + '\n'.join(code) + '\nAlternative solutions are acceptable if correct.', 'alg_' + name.split()[0].lower()))
    return out

CALC = [
 # (question, code, env/inputs, expected OUT, features, source, rating)
 ('Write an algorithm in pseudo-code to calculate and output the count, sum and mean (average) of the values greater than 50 in an unsorted one-dimensional integer array (myArray).',
  ['declare procedure above50', 'declare i as integer', 'declare count as integer', 'declare total as integer', 'startproc', 'set count = 0', 'set total = 0', 'for i = 0 to len(myArray) - 1', '    if (myArray[i] > 50) then', '        set count = count + 1', '        set total = total + myArray[i]', '    end if', 'next i',
   'output "Count: ", count', 'output "Sum: ", total', 'if (count > 0) then', '    output "Mean: ", total / count', 'else', '    output "No values above 50"', 'end if', 'endproc'],
  [([12, 77, 51, 50, 93], [('Count: ', 3), ('Sum: ', 221), ('Mean: ', 221 / 3)]), ([1, 2], [('Count: ', 0), ('Sum: ', 0), ('No values above 50',)])], 'above50()',
  ['declare the variables', 'initialise count and sum to 0', 'loop over the whole array', 'test myArray[i] > 50', 'increment the count', 'add the value to the sum', 'check count > 0 before dividing', 'calculate the mean as sum / count', 'output the count, sum and mean'], '2024 C1 Q8', 1900),
 ('Write an algorithm in pseudo-code to calculate and output the count, sum and mean of the even values in an unsorted one-dimensional integer array (myArray).',
  ['declare procedure evens', 'declare i as integer', 'declare count as integer', 'declare total as integer', 'startproc', 'set count = 0', 'set total = 0', 'for i = 0 to len(myArray) - 1', '    if (myArray[i] MOD 2 = 0) then', '        set count = count + 1', '        set total = total + myArray[i]', '    end if', 'next i',
   'output "Count: ", count', 'output "Sum: ", total', 'if (count > 0) then', '    output "Mean: ", total / count', 'end if', 'endproc'],
  [([3, 8, 10, -4, 7], [('Count: ', 3), ('Sum: ', 14), ('Mean: ', 14 / 3)]), ([1, 3], [('Count: ', 0), ('Sum: ', 0)])], 'evens()',
  ['declare the variables', 'initialise count and sum to 0', 'loop over the whole array', 'test myArray[i] MOD 2 = 0', 'increment the count', 'add the value to the sum', 'check count > 0 before dividing', 'calculate the mean', 'output the count, sum and mean'], '2024 C1 Q8', 1900),
 ('A runner records lap times, in seconds, in a one-dimensional real array (myArray). Write an algorithm in pseudo-code to output the fastest lap time and the lap number on which it was set (lap 1 is myArray[0]).',
  ['declare procedure fastest', 'declare i as integer', 'declare best as real', 'declare lap as integer', 'startproc', 'set best = myArray[0]', 'set lap = 1', 'for i = 1 to len(myArray) - 1', '    if (myArray[i] < best) then', '        set best = myArray[i]', '        set lap = i + 1', '    end if', 'next i', 'output "Fastest lap: ", lap, " time: ", best', 'endproc'],
  [([81.4, 79.9, 80.2, 79.1, 82.0], [('Fastest lap: ', 4, ' time: ', 79.1)]), ([75.0], [('Fastest lap: ', 1, ' time: ', 75.0)])], 'fastest()',
  ['declare the variables', 'initialise the best time to the first item (not to 0)', 'initialise the lap number to 1', 'loop from the second item to the end', 'compare each time with the best so far', 'update the best time', 'update the lap number, adding 1 to the index', 'output the lap number and time after the loop'], '2018 C1 Q10', 1860),
 ('Write an algorithm in pseudo-code that inputs a series of positive whole numbers, ending with the rogue value -1, and then outputs how many numbers were input, their total and their mean. The rogue value must not be included.',
  ['Algorithm RogueTotal', 'declare num as integer', 'declare count as integer', 'declare total as integer', 'set count = 0', 'set total = 0', 'input num', 'while (num <> -1)', '    set count = count + 1', '    set total = total + num', '    input num', 'end while',
   'output "Count: ", count', 'output "Total: ", total', 'if (count > 0) then', '    output "Mean: ", total / count', 'end if'],
  [([], [('Count: ', 3), ('Total: ', 60), ('Mean: ', 20.0)], [10, 20, 30, -1]), ([], [('Count: ', 0), ('Total: ', 0)], [-1])], None,
  ['declare the variables', 'initialise count and total to 0', 'input the first value before the loop', 'loop while the value is not -1', 'increment the count', 'add the value to the total', 'input the next value at the end of the loop body', 'check count > 0 before dividing', 'output the count, total and mean'], '2024 C1 Q8', 1880),
 ('A shop sells tickets for a raffle. Write an algorithm in pseudo-code that inputs the number of tickets a customer wants, which must be from 1 to 10. If the number is out of range, the algorithm outputs an error message and asks again. It then outputs the cost at £2.50 per ticket.',
  ['Algorithm Tickets', 'declare n as integer', 'declare PRICE = 2.50', 'input n', 'while (n < 1 OR n > 10)', '    output "Enter a number from 1 to 10"', '    input n', 'end while', 'output "Cost: £", n * PRICE'],
  [([], [('Enter a number from 1 to 10',), ('Enter a number from 1 to 10',), ('Cost: £', 7.5)], [0, 11, 3]), ([], [('Cost: £', 25.0)], [10])], None,
  ['declare the variables and the price as a constant', 'input the number of tickets', 'loop while the number is less than 1 or more than 10 (both limits)', 'output an error message inside the loop', 'input the number again inside the loop', 'calculate the cost as number × 2.50', 'output the cost'], '2018 C1 Q10', 1760),
 ('An examiner enters each candidate\'s mark out of 100 into a one-dimensional integer array (myArray). Grades are given by: 70 or more A, 55 to 69 B, 40 to 54 C, below 40 U.\nWrite an algorithm in pseudo-code that outputs each mark with its grade, then the number of A grades.',
  ['declare procedure grades', 'declare i as integer', 'declare countA as integer', 'startproc', 'set countA = 0', 'for i = 0 to len(myArray) - 1', '    if (myArray[i] >= 70) then', '        output myArray[i], " A"', '        set countA = countA + 1', '    elseif (myArray[i] >= 55) then', '        output myArray[i], " B"',
   '    elseif (myArray[i] >= 40) then', '        output myArray[i], " C"', '    else', '        output myArray[i], " U"', '    end if', 'next i', 'output "Number of A grades: ", countA', 'endproc'],
  [([70, 69, 55, 54, 40, 39, 100], [(70, ' A'), (69, ' B'), (55, ' B'), (54, ' C'), (40, ' C'), (39, ' U'), (100, ' A'), ('Number of A grades: ', 2)])], 'grades()',
  ['declare and initialise the A counter to 0', 'loop over the whole array', 'selection for 70 or more', 'boundaries correct for B (55) and C (40)', 'U for everything else', 'output each mark with its grade', 'increment the A counter in the right branch', 'output the number of A grades after the loop'], '2018 C1 Q10', 1860),
 ('Write an algorithm in pseudo-code that counts and outputs the number of times a character, which is input, appears in a string held in the variable sentence.',
  ['Algorithm CountChar', 'declare ch as char', 'declare i as integer', 'declare count as integer', 'input ch', 'set count = 0', 'for i = 0 to len(sentence) - 1', '    if (sentence[i] = ch) then', '        set count = count + 1', '    end if', 'next i', 'output ch, " appears ", count, " times"'],
  [([], [('e', ' appears ', 3, ' times')], ['e']), ([], [('z', ' appears ', 0, ' times')], ['z'])], None,
  ['declare the variables', 'input the character', 'initialise the count to 0', 'loop over every character of the string (len(sentence) - 1)', 'compare each character with the one input', 'increment the count', 'output the count after the loop'], '2024 C1 Q8', 1740),
 ('A one-dimensional integer array (myArray) holds daily step counts. Write an algorithm in pseudo-code that outputs the number of days with more than 10 000 steps, and the longest run of consecutive days with more than 10 000 steps.',
  ['declare procedure streak', 'declare i as integer', 'declare days as integer', 'declare run as integer', 'declare best as integer', 'startproc', 'set days = 0', 'set run = 0', 'set best = 0', 'for i = 0 to len(myArray) - 1', '    if (myArray[i] > 10000) then', '        set days = days + 1', '        set run = run + 1',
   '        if (run > best) then', '            set best = run', '        end if', '    else', '        set run = 0', '    end if', 'next i', 'output "Days: ", days', 'output "Longest run: ", best', 'endproc'],
  [([12000, 9000, 15000, 11000, 10001, 3000, 20000], [('Days: ', 5), ('Longest run: ', 3)])], 'streak()',
  ['declare and initialise the day count, the current run and the best run to 0', 'loop over the whole array', 'test for more than 10 000', 'increment the day count', 'increment the current run', 'update the best run when the current run is longer', 'reset the current run to 0 when the test fails', 'output both results after the loop', 'works when every day or no day qualifies'], '2018 C1 Q10', 1940),
]

def calc_items():
    out = []
    for q, code, tests, call, feats, src, r in CALC:
        for t in tests:
            data, exp = t[0], t[1]
            inp = t[2] if len(t) > 2 else []
            env = {'myArray': list(data)}
            if 'sentence' in q: env['sentence'] = 'the green bin'
            g = pseudo.run(code, env, inputs=inp, call=call)
            assert g['OUT'] == exp, (q[:40], g['OUT'], exp)
        n = 9 if len(feats) >= 9 else len(feats)
        out.append((ALG, q, pts(feats, n), src, r, 'Model answer (run on test data):\n' + '\n'.join(code) + '\nAlternative solutions are acceptable if correct.', 'alg_calc'))
    return out

def search_items():
    out = []
    for typ, data, keys in [('integer', [3, 8, 15, 22, 40, 41, 77], [3, 41, 77, 5, 100]), ('string', ['ash', 'birch', 'elm', 'hazel', 'oak', 'yew'], ['ash', 'oak', 'yew', 'pine'])]:
        check_search(BINARY, data, keys, True)
        check_search(LINEAR, data, keys, False)
        out.append((SEARCH, 'Write a Binary Search algorithm in pseudo-code that will search the contents of a one-dimensional %s array (myArray) for a key value, and if found output the contents. You can assume the array is sorted into ascending order.' % typ,
                    pts(BINARY_S, 9), '2022 C1 Q10', 1920, 'Model answer (run on test arrays):\n' + '\n'.join(BINARY) + '\nAlternative solutions, including a recursive binary search, are acceptable if correct.', 'alg_binary'))
        out.append((SEARCH, 'Write a Linear Search algorithm in pseudo-code that will search the contents of an unsorted one-dimensional %s array (myArray) for a key value, and output its position or a suitable message if it is not found.' % typ,
                    pts(LINEAR_S, 7), '2022 C1 Q10', 1780, 'Model answer (run on test arrays):\n' + '\n'.join(LINEAR) + '\nAlternative solutions are acceptable if correct.', 'alg_linear'))
    return out

def register(B):
    for sub, q, sch, src, r, expl, tpl in sort_items() + search_items() + calc_items():
        B.add(sub if sub != ALG else 'Algorithms', 'Writing algorithms', q, scheme=sch, source=src, rating=r, tpl=tpl, explanation=expl)
    TH = [
        (SORT, 'Giving an example, describe the characteristics of a recursive sorting algorithm.', pts(['it calls itself on smaller parts (sub-lists) of the data', 'it has a base case, a part of one item, where it stops calling itself', 'divide and conquer: the list is split, each part sorted, then combined', 'each call is held on the stack until it returns', 'example: quicksort or merge sort'], 4), '2019 C1 Q2', 1700),
        (SORT, 'Describe two advantages of non-recursive sorting algorithms.', pts(['no risk of stack overflow on large data', 'use less memory, because no stack frames are created for each call', 'often easier to trace and debug'], 2), '2019 C1 Q2', 1640),
        (SORT, 'Compare a bubble sort and a merge sort for sorting a large array.', pts(['bubble sort is O(n²); merge sort is O(n log n), so merge sort is much faster for large n', 'bubble sort sorts in place, O(1) extra memory; merge sort needs O(n) extra memory for the temporary arrays', 'bubble sort is simpler to write', 'a bubble sort with a flag is O(n) on data that is already sorted'], 4), '2017 C1 Q9', 1720),
        (SEARCH, 'Explain why a binary search cannot be used on an unsorted array, and describe how a binary search finds an item.', pts(['a binary search decides which half to discard by comparing with the middle item, which only works if the data is in order', 'find the middle item and compare it with the key', 'if it matches, the item is found', 'if the key is larger, search the upper half; if smaller, the lower half', 'repeat until found or the search area is empty'], 4), '2022 C1 Q10', 1660),
        ('Algorithms', 'Define the term algorithm and describe one method of defining algorithms.', parts_def := None, '2023 C1 Q1', 1580),
    ]
    for sub, q, sch, src, r in TH:
        if sch is None:
            B.add('Algorithms', 'Algorithm basics', q, parts=[('a', 'Define the term algorithm.', [['1', 'a finite sequence of unambiguous steps (instructions)'], ['1', 'that solves a problem or carries out a task']]),
                                                                 ('b', 'Describe one method of defining algorithms.', [['1', 'pseudocode: structured English-like statements that are not tied to a programming language'], ['1', 'or a flowchart, using symbols for processes, decisions and input/output, joined by arrows']])],
                  source=src, rating=r, tpl='alg_def')
            continue
        B.add(sub, 'Algorithm theory', q, scheme=sch, source=src, style='skill', rating=r, tpl='alg_theory')
