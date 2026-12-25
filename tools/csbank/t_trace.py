"""Component 1 top-ups for the thinner topics: sort traces (the array after each pass), binary search traces,
trace tables for short algorithms (recorded by running the pseudocode with tracing on), more recursion with an
iterative rewrite, and object-oriented design items. Every trace is computed. June 2025 C1 is kept unseen; the
trace-table items twin the dry-run question of Oct 2020 Q11 and the specimen paper."""
import random
import pseudo
from core import pts

SORT, SEARCH, TD, REC, OOP, LE = 'Sorting algorithms', 'Searching algorithms', 'Testing and debugging', 'Recursion', 'Object-oriented programming', 'Legal and ethical issues'

def bubble_passes(a):
    a, out = list(a), []
    while True:
        sw = False
        for i in range(len(a) - 1):
            if a[i] > a[i + 1]: a[i], a[i + 1] = a[i + 1], a[i]; sw = True
        out.append(list(a))
        if not sw: break
    return out

def insertion_passes(a):
    a, out = list(a), []
    for i in range(1, len(a)):
        cur, j = a[i], i
        while j > 0 and a[j - 1] > cur: a[j] = a[j - 1]; j -= 1
        a[j] = cur
        out.append(list(a))
    return out

def merge_levels(a):
    levels = []
    def split(xs):
        return [xs] if len(xs) <= 1 else [xs[:(len(xs) + 1) // 2], xs[(len(xs) + 1) // 2:]]
    cur = [a]
    while any(len(x) > 1 for x in cur):
        cur = [p for x in cur for p in split(x)]
        levels.append([list(x) for x in cur])
    merges, cur = [], [[x] for x in a]
    # merge back in the same pairs, bottom up
    def build(xs):
        if len(xs) <= 1: return list(xs)
        m = (len(xs) + 1) // 2
        l, r = build(xs[:m]), build(xs[m:])
        res = sorted(l + r)
        merges.append(res)
        return res
    build(a)
    return levels, merges

def fmt(xs): return ', '.join(map(str, xs))

def sort_traces(B):
    rng = random.Random(31)
    for k in range(10):
        a = rng.sample(range(3, 99), 6)
        p = bubble_passes(a)
        B.add(SORT, 'Sort traces', 'The following integers are held in a one-dimensional array (myArray):\n%s\nA bubble sort is used to sort them into ascending order. Show the contents of the array after each pass, and state how many passes are made.' % fmt(a),
              scheme=[['1', 'after pass 1: %s' % fmt(p[0])], ['1', 'after pass 2: %s' % fmt(p[1])], ['1', 'every later pass correct, ending %s' % fmt(p[-1])], ['1', '%d passes (the last pass makes no swaps, so the flag ends the sort)' % len(p)]],
              source='2020 C1 Q9', style='skill', rating=1620, tpl='trace_bubble', explanation='Passes:\n' + '\n'.join('%d: %s' % (i + 1, fmt(x)) for i, x in enumerate(p)))
    for k in range(8):
        a = rng.sample(range(3, 99), 6)
        p = insertion_passes(a)
        B.add(SORT, 'Sort traces', 'An insertion sort is used to sort the following array into ascending order:\n%s\nShow the contents of the array after each item has been inserted.' % fmt(a),
              scheme=[['1', 'after inserting %s: %s' % (a[1], fmt(p[0]))], ['1', 'after inserting %s: %s' % (a[2], fmt(p[1]))], ['1', 'after inserting %s: %s' % (a[3], fmt(p[2]))], ['1', 'final passes correct, ending %s' % fmt(p[-1])]],
              source='2023 C1 Q10', style='skill', rating=1640, tpl='trace_insertion', explanation='\n'.join(fmt(x) for x in p))
    for k in range(6):
        a = rng.sample(range(3, 99), 8)
        lv, mg = merge_levels(a)
        B.add(SORT, 'Sort traces', 'A merge sort is used to sort the following array into ascending order:\n%s\nShow how the array is split into single items, and then how the lists are merged back together.' % fmt(a),
              scheme=[['1', 'split into halves: %s' % ' | '.join(fmt(x) for x in lv[0])], ['1', 'split down to single items'], ['1', 'merged into sorted pairs: %s' % ' | '.join(fmt(x) for x in mg if len(x) == 2)], ['1', 'merged into sorted fours, then the final list %s' % fmt(sorted(a))]],
              source='2017 C1 Q9', style='skill', rating=1680, tpl='trace_merge', explanation='Merges in order: ' + ' ; '.join(fmt(x) for x in mg))

def search_traces(B):
    rng = random.Random(41)
    for k in range(12):
        n = rng.choice([9, 11, 13, 15])
        a = sorted(rng.sample(range(2, 199), n))
        key = rng.choice(a) if k % 3 else rng.choice([v for v in range(2, 199) if v not in a])
        lo, hi, seen = 0, n - 1, []
        while lo <= hi:
            m = (lo + hi) // 2
            seen.append(a[m])
            if a[m] == key: break
            if a[m] < key: lo = m + 1
            else: hi = m - 1
        found = key in a
        B.add(SEARCH, 'Search traces', 'A sorted one-dimensional array (myArray) holds the following %d integers, in positions 0 to %d:\n%s\nA binary search is used to look for %d, with mid = (low + high) DIV 2.\nList the items compared with %d, in order, and state the outcome.' % (n, n - 1, fmt(a), key, key),
              scheme=[['1', 'first comparison with %d (position %d)' % (seen[0], (n - 1) // 2)], ['1', 'all comparisons in order: %s' % fmt(seen)], ['1', ('found after %d comparisons' % len(seen)) if found else 'not found: low passes high after %d comparisons' % len(seen)]],
              source='2022 C1 Q10', style='skill', rating=1640, tpl='trace_binary', explanation='A linear search would need %s comparisons for the same key.' % ((a.index(key) + 1) if found else n))

TRACES = [
 ('Algorithm Mystery', ['set total = 0', 'set count = 0', 'for i = 1 to n', '    if (i MOD 3 = 0) then', '        set total = total + i', '        set count = count + 1', '    end if', 'next i', 'output total, count'], 'n', [10, 7]),
 ('Algorithm Halve', ['set steps = 0', 'while (x > 1)', '    if (x MOD 2 = 0) then', '        set x = x DIV 2', '    else', '        set x = 3 * x + 1', '    end if', '    set steps = steps + 1', 'end while', 'output steps'], 'x', [6, 5]),
 ('Algorithm Biggest', ['set big = myArray[0]', 'set pos = 0', 'for i = 1 to len(myArray) - 1', '    if (myArray[i] > big) then', '        set big = myArray[i]', '        set pos = i', '    end if', 'next i', 'output big, pos'], 'myArray', [[14, 31, 9, 31, 40], [7, 3, 5]]),
 ('Algorithm Binary', ['set result = ""', 'while (num > 0)', '    set result = str(num MOD 2) + result', '    set num = num DIV 2', 'end while', 'output result'], 'num', [13, 6]),
 ('Algorithm Fib', ['set a = 0', 'set b = 1', 'for i = 1 to n', '    set c = a + b', '    set a = b', '    set b = c', 'next i', 'output a'], 'n', [5, 4]),
 ('Algorithm Power', ['set result = 1', 'set count = 0', 'while (count < e)', '    set result = result * b', '    set count = count + 1', 'end while', 'output result'], ('b', 'e'), [(2, 5), (3, 3)]),
 ('Algorithm Countdown', ['set total = 0', 'repeat', '    set total = total + n', '    set n = n - 2', 'until n <= 0', 'output total'], 'n', [9, 6]),
 ('Algorithm Vowels', ['set count = 0', 'for i = 0 to len(word) - 1', '    if (word[i] = "a" OR word[i] = "e" OR word[i] = "i" OR word[i] = "o" OR word[i] = "u") then', '        set count = count + 1', '    end if', 'next i', 'output count'], 'word', ['quiet', 'rhythm']),
]

def trace_tables(B):
    for name, body, var, tests in TRACES:
        code = [name] + body
        for t in tests:
            env = dict(zip(var, t)) if isinstance(var, tuple) else {var: list(t) if isinstance(t, list) else t}
            g = pseudo.run(code, env, trace=True)
            tr = [(n, v) for n, v in g['TR'] if n != 'i']
            out = ' '.join(str(x) for x in g['OUT'][0])
            vars_ = []
            for n, _ in tr:
                if n not in vars_: vars_.append(n)
            seq = {v: ([str(env[v])] if v in env and not isinstance(env[v], list) else []) + [('"%s"' % x if isinstance(x, str) else str(x)) for n, x in tr if n == v] for v in vars_}
            rows = [['1', ('%s takes the values %s' if len(seq[v]) > 1 else '%s stays at %s') % (v, ', '.join(seq[v]))] for v in vars_[:4]]
            rows.append(['1', 'output: %s' % out])
            given = ', '.join('%s = %s' % (k, '"%s"' % v if isinstance(v, str) else v) for k, v in env.items())
            B.add(TD, 'Trace tables', 'Below is an algorithm.\nComplete a trace table to dry run the algorithm when %s, and state the output.' % given, scheme=rows, code=code,
                  source='2020 C1 Q11', style='skill' if t is tests[1] else 'exam', rating=1680, tpl='trace_table',
                  explanation='Values recorded by running the algorithm. One row per change; a strong answer also has a column for each condition.')

RECX = [
 ('declare function sumList(n)', ['startfunction', 'if (n = 0) then', '    return 0', 'else', '    return myArray[n - 1] + sumList(n - 1)', 'end if', 'endfunction'], 'sumList(len(myArray))', {'myArray': [4, 9, 2, 7]}, 'the total of the first n items of myArray',
  ['declare function sumList(n)', 'declare total as integer', 'startfunction', 'set total = 0', 'for i = 0 to n - 1', '    set total = total + myArray[i]', 'next i', 'return total', 'endfunction']),
 ('declare function countdown(n)', ['startfunction', 'if (n > 0) then', '    output n', '    call countdown(n - 1)', 'end if', 'return 0', 'endfunction'], 'countdown(4)', {}, 'outputs the numbers from n down to 1',
  ['declare function countdown(n)', 'startfunction', 'while (n > 0)', '    output n', '    set n = n - 1', 'end while', 'return 0', 'endfunction']),
 ('declare function triangle(n)', ['startfunction', 'if (n = 1) then', '    return 1', 'else', '    return n + triangle(n - 1)', 'end if', 'endfunction'], 'triangle(7)', {}, 'the nth triangle number',
  ['declare function triangle(n)', 'declare t as integer', 'startfunction', 'set t = 0', 'for i = 1 to n', '    set t = t + i', 'next i', 'return t', 'endfunction']),
 ('declare function largest(n)', ['startfunction', 'if (n = 1) then', '    return myArray[0]', 'else', '    set rest = largest(n - 1)', '    if (myArray[n - 1] > rest) then', '        return myArray[n - 1]', '    else', '        return rest', '    end if', 'end if', 'endfunction'], 'largest(len(myArray))', {'myArray': [12, 45, 7, 30]}, 'the largest of the first n items',
  ['declare function largest(n)', 'declare big as integer', 'startfunction', 'set big = myArray[0]', 'for i = 1 to n - 1', '    if (myArray[i] > big) then', '        set big = myArray[i]', '    end if', 'next i', 'return big', 'endfunction']),
]

def rec_more(B):
    for head, body, call, env, what, iterative in RECX:
        g1 = pseudo.run([head] + body, dict(env), call='R = ' + call)
        g2 = pseudo.run(iterative, dict(env), call='R = ' + call)
        assert g1['R'] == g2['R'] and g1['OUT'] == g2['OUT'], (head, g1['R'], g2['R'])
        res = g1['R'] if not g1['OUT'] else ', '.join(str(o[0]) for o in g1['OUT'])
        B.add(REC, 'Recursion', 'Below is a recursive function.' + (' myArray holds %s.' % fmt(env['myArray']) if env else ''), parts=[
            ('a', 'State the result of %s.' % call.replace('len(myArray)', str(len(env.get('myArray', []))) if env else call), [['1', str(res)]]),
            ('b', 'Rewrite the function using iteration instead of recursion.', [['1', 'a loop replaces the recursive call'], ['1', 'a variable accumulates the result (or the loop counter changes n)'], ['1', 'the loop runs the right number of times and the function returns or outputs the same result']])],
            code=[head] + body, source='2020 C1 Q1', rating=1760, tpl='rec_rewrite', explanation='It %s. Model iterative version (checked to give the same result):\n%s' % (what if what.startswith('outputs') else 'works out ' + what, '\n'.join(iterative)))
    B.add(REC, 'Recursion', 'Explain what is meant by recursion, and describe how the stack is used when a recursive function runs.', scheme=pts(['a recursive function calls itself', 'with a smaller or simpler version of the problem each time', 'until it reaches a base case, which returns without calling itself', 'each call pushes a stack frame holding its parameters, local variables and return address', 'when the base case returns, the frames are popped in reverse order and each call finishes its work', 'too many calls cause a stack overflow'], 4), source='2020 C1 Q1', style='skill', rating=1660, tpl='rec_theory')

OOPS = [
 ('A school library system is being designed using an object-oriented approach. It has a class Item, with the subclasses Book and DVD.', 'Item', ['title', 'itemID', 'onLoan'], ['borrow()', 'giveBack()'], 'Book', ['author', 'pages'], 'DVD', ['runningTime', 'ageRating']),
 ('A vet\'s booking system is being designed using an object-oriented approach. It has a class Animal, with the subclasses Dog and Bird.', 'Animal', ['name', 'ownerID', 'weight'], ['book()', 'updateWeight()'], 'Dog', ['breed', 'microchip'], 'Bird', ['species', 'wingspan']),
 ('A game is being designed using an object-oriented approach. It has a class Character, with the subclasses Player and Enemy.', 'Character', ['name', 'health', 'xPos', 'yPos'], ['move()', 'takeDamage()'], 'Player', ['score', 'lives'], 'Enemy', ['damage', 'speed']),
 ('A car hire company\'s system is being designed using an object-oriented approach. It has a class Vehicle, with the subclasses Car and Van.', 'Vehicle', ['registration', 'make', 'dailyRate'], ['hire()', 'returnVehicle()'], 'Car', ['seats', 'fuelType'], 'Van', ['loadSpace', 'maxWeight']),
]

def oop_items(B):
    for ctx, sup, attrs, meths, s1, a1, s2, a2 in OOPS:
        B.add(OOP, 'Object-oriented programming', ctx, parts=[
            ('a', 'Identify two attributes and two methods that the class %s could have.' % sup, [['1', 'attributes, for example %s' % ', '.join(attrs)], ['1', 'a second attribute'], ['1', 'methods, for example %s' % ', '.join(meths)], ['1', 'a second method']]),
            ('b', 'Explain how inheritance would be used for the classes %s and %s, giving an example of an attribute each would add.' % (s1, s2), [['1', '%s and %s inherit all the attributes and methods of %s' % (s1, s2, sup)], ['1', 'so they are written once and reused'], ['1', '%s adds its own attributes, for example %s' % (s1, ' or '.join(a1))], ['1', '%s adds, for example, %s' % (s2, ' or '.join(a2))]]),
            ('c', 'Explain how encapsulation would protect the attribute %s.' % attrs[-1], [['1', '%s is declared private, so other code cannot change it directly' % attrs[-1]], ['1', 'it can only be read or changed through public methods, which can validate the value']])],
            source='2020 C1 Q9', rating=1680, tpl='oop_design', explanation='Attributes are data the object holds (nouns); methods are what it can do (verbs).')
    B.add(OOP, 'Object-oriented programming', 'Describe two advantages and one disadvantage of the object-oriented paradigm for a large software project.', scheme=[['', 'Two marks for the advantages and one for the disadvantage.'], ['1', 'classes can be reused in other projects, and through inheritance'], ['1', 'encapsulation makes the code more secure and easier to maintain, as each class can be changed without affecting the rest'], ['ALT 1', 'classes can be written and tested separately by different programmers'], ['1', 'disadvantage: the design takes longer and needs skill, and programs can be larger and slower']], source='2020 C1 Q9', style='skill', rating=1620, tpl='oop_adv')

def register(B):
    sort_traces(B)
    search_traces(B)
    trace_tables(B)
    rec_more(B)
    oop_items(B)
    LEG = [
        ('Describe the Regulation of Investigatory Powers Act 2000 and why it is controversial.', pts(['it allows public bodies such as the police and security services to intercept communications', 'and to carry out surveillance and access communications data', 'in set circumstances, for example to prevent crime or protect national security', 'internet service providers may have to provide access or help', 'critics say it invades privacy and could be misused for minor matters'], 4), '2019 C1 Q14', 1620),
        ('Describe how the Copyright, Designs and Patents Act 1988 applies to software.', pts(['software is protected by copyright as soon as it is written', 'it is illegal to copy, distribute or sell software without the owner\'s permission', 'software licences say how many users or devices may use it', 'the Act also covers images, music and text used in programs and on websites'], 3), '2022 C1 Q5', 1580),
        ('Explain how the use of computers in the workplace has changed employment.', pts(['repetitive manual and clerical jobs have been automated', 'new jobs in IT support, development and data analysis have been created', 'workers need new skills and retraining', 'remote working is possible', 'staff can be monitored more closely'], 4), '2023 C1 Q12', 1580),
        ('Discuss the issues of the digital divide, both within a country and between countries.', pts(['some people cannot afford devices or broadband', 'rural areas may have poor connections', 'older people may lack the skills or confidence', 'they miss out on services that have moved online, such as banking and job applications', 'poorer countries have less infrastructure, which widens global inequality', 'solutions: public access, cheaper devices, training, government investment'], 6), '2023 C1 Q8', 1620),
    ]
    for q, sch, src, r in LEG:
        B.add(LE, 'Legislation and society', q, scheme=sch, source=src, style='skill', rating=r, tpl='le_more')
