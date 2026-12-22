"""Component 1 programming items: lifetime, scope and parameters on a small maths function (2019 Q5, 2022 Q4,
2017 Q6), reserved word and identifier token tables (2017 Q3(d), 2018 Q13), dry run test data (Oct 2020 Q11), DIV
and MOD with a MOD algorithm (2022 Q6), recursion traces, and describe items for compilers, errors, paradigms, OOP,
self-documenting code, natural language and compression.

Every listing is board pseudocode run by pseudo.py; token tables, test data ranges, DIV/MOD values and recursion
outputs are computed. June 2025 C1 is kept unseen."""
import re, random
import pseudo
from core import svg_tables, pts

PF, PP, OOP, REC, TD, SD = 'Programming fundamentals', 'Procedural programming', 'Object-oriented programming', 'Recursion', 'Testing and debugging', 'Software development'

# ---------- small maths functions (2019 Q5, 2022 Q4) ----------
FUNCS = [
 ('Circle', 'circleArea', ['r'], 'area', 'set area = PI * r * r', ['radius'], [2.0], lambda r: 3.14159 * r * r, 'PI = 3.14159'),
 ('Pythagoras', 'hypotenuse', ['x', 'y'], 'h', 'set h = SQRT(x * x + y * y)', ['sideA', 'sideB'], [3.0, 4.0], lambda x, y: 5.0, None),
 ('Cylinder', 'cylinderVolume', ['rad', 'ht'], 'vol', 'set vol = PI * rad * rad * ht', ['radius', 'height'], [1.0, 2.0], lambda r, h: 3.14159 * 2, 'PI = 3.14159'),
 ('Speed', 'averageSpeed', ['d', 't'], 'spd', 'set spd = d / t', ['distance', 'duration'], [150.0, 2.5], lambda d, t: 60.0, None),
 ('Fahrenheit', 'toFahrenheit', ['c'], 'f', 'set f = c * 1.8 + 32', ['celsius'], [25.0], lambda c: 77.0, None),
 ('Line', 'lineY', ['m', 'x', 'c'], 'yValue', 'set yValue = m * x + c', ['gradient', 'xValue', 'intercept'], [2.0, 3.0, -1.0], lambda m, x, c: 5.0, None),
 ('Energy', 'kineticEnergy', ['mass', 'vel'], 'ke', 'set ke = 0.5 * mass * vel * vel', ['m', 'v'], [4.0, 3.0], lambda m, v: 18.0, None),
 ('Interest', 'finalAmount', ['p', 'rate', 'yrs'], 'total', 'set total = p * (1 + rate / 100) ^ yrs', ['principal', 'percent', 'years'], [1000.0, 10.0, 2.0], lambda p, r, y: 1210.0, None),
 ('Triangle', 'triangleArea', ['b', 'ht'], 'tArea', 'set tArea = 0.5 * b * ht', ['base', 'height'], [6.0, 4.0], lambda b, h: 12.0, None),
 ('Perimeter', 'rectPerimeter', ['len1', 'wid'], 'per', 'set per = 2 * (len1 + wid)', ['length', 'width'], [3.5, 2.0], lambda l, w: 11.0, None),
]

def func_code(name, fn, params, local, body, mainvars, const):
    code = ['Algorithm %s' % name]
    if const: code.append('declare %s' % const)
    code += ['declare function %s(%s)' % (fn, ','.join(params)), '    declare %s as real' % local, 'startfunction', '    ' + body, '    return %s' % local, 'endfunction', '',
             'declare subprocedure MainProg', '    declare %s as real' % ', '.join(mainvars + ['result']), 'startprog']
    code += ['    input %s' % v for v in mainvars]
    code += ['    set result = %s(%s)' % (fn, ', '.join(mainvars)), '    output "Result: ", result', 'endprog', '', 'start', '    call MainProg', 'end']
    return code

def func_items(B):
    for i, (name, fn, params, local, body, mainvars, ins, f, const) in enumerate(FUNCS):
        code = func_code(name, fn, params, local, body, mainvars, const)
        g = pseudo.run(code, inputs=ins)
        assert abs(g['OUT'][0][1] - f(*ins)) < 1e-6, (name, g['OUT'])
        mv = mainvars[0]
        parts = [('a', 'Identify one parameter and one local variable used in the function %s.' % fn, [['1', 'parameter: %s' % ' or '.join(params)], ['1', 'local variable: %s' % local]]),
                 ('b', 'Describe the lifetime of variable %s.' % local, [['1', '%s is created (memory allocated) when %s is called' % (local, fn)], ['1', 'and destroyed (memory released) when the function returns (endfunction)']]),
                 ('c', 'Describe the scope of variable %s.' % mv, [['1', '%s is local to MainProg: it can only be used inside MainProg' % mv], ['1', 'the function cannot see it; its value is passed in as the parameter %s' % params[0]]])]
        if i % 2 == 0:
            parts = [('a', 'Explain the purpose of procedures and functions in algorithms.', pts(['a named block of code that carries out one task', 'can be called many times, so code is reused, not repeated', 'makes the program modular: easier to read, test and maintain', 'parts can be written by different programmers', 'a function returns a value; data is passed in through parameters'], 4)),
                     ('b', 'Explain what is meant by parameter passing by reference and by value.', [['1', 'by value: a copy of the data is passed'], ['1', 'changes inside the subroutine do not affect the original variable'], ['1', 'by reference: the address of the variable is passed'], ['1', 'changes inside the subroutine change the original variable']])] + [(chr(ord(p[0]) + 2),) + p[1:] for p in parts[1:]]
            src, r = '2019 C1 Q5', 1640
        else:
            src, r = '2022 C1 Q4', 1620
        B.add(PP, 'Parameters, lifetime and scope', 'Below is an algorithm in pseudo-code.' if i % 2 else 'The following algorithm uses a function and a subprocedure.', parts=parts, code=code, source=src, rating=r, tpl='prog_scope',
              explanation='Local variables exist only while their subroutine runs (lifetime) and can only be used inside it (scope). A global variable is declared outside every subroutine and lasts for the whole program.')
    B.add(PP, 'Parameters, lifetime and scope', 'Explain the use of variables and constants in a program, giving an example of each.', scheme=pts(['a variable is a named memory location whose value can change while the program runs', 'example: a running total', 'a constant is a named value that cannot change while the program runs', 'example: PI = 3.14159 or VAT_RATE', 'constants make code easier to read and to update in one place, and stop the value being changed by mistake'], 4), source='2024 C1 Q11', style='skill', rating=1580, tpl='prog_varconst')
    B.add(PP, 'Procedural programming', 'Describe four advantages of a procedural language.', scheme=pts(['programs are split into procedures and functions, so they are modular', 'code can be reused by calling the same procedure', 'easy to follow: instructions run in sequence, with selection and iteration', 'each procedure can be tested on its own', 'well suited to algorithms that follow a series of steps; widely taught and supported'], 4), source='2018 C1 Q5', style='skill', rating=1580, tpl='prog_procadv')

# ---------- token tables (2017 Q3(d), 2018 Q13) ----------
FRAGS = [
    ['input price', 'input quantity', 'total = price * quantity', 'output total'],
    ['input hours', 'input rate', 'pay = hours * rate + bonus', 'output pay'],
    ['input mark', 'percent = mark / maxMark * 100', 'output percent'],
    ['input width', 'input depth', 'area = width * depth', 'cost = area * pricePerM2', 'output cost'],
    ['input distance', 'input litres', 'mpl = distance / litres', 'output mpl'],
    ['input adults', 'input children', 'fare = adults * adultFare + children * childFare', 'output fare'],
    ['input score1', 'input score2', 'mean = (score1 + score2) / 2', 'output mean'],
    ['input weight', 'charge = weight * ratePerKg + handling', 'output charge'],
]

def token_tables(frag):
    reserved, idents = [], []
    for line in frag:
        for t in re.findall(r'[A-Za-z]\w*|\d+|[=*+/()-]', line):
            if t in ('input', 'output') or t in '=*+/()-':
                if t not in reserved: reserved.append(t)
            elif not t.isdigit():
                if t not in idents: idents.append(t)
    rt = [[w, '%02X' % (i + 1)] for i, w in enumerate(reserved)]
    it = [[w, '%02X' % (i + 1 + 0x20)] for i, w in enumerate(idents)]
    return rt, it

def stream(line, rt, it):
    m = dict(rt + it)
    return ' '.join(m.get(t, t) for t in re.findall(r'[A-Za-z]\w*|\d+|[=*+/()-]', line))

def token_items(B):
    for i, frag in enumerate(FRAGS):
        rt, it = token_tables(frag)
        calc = next(l for l in frag if '=' in l)
        fig = svg_tables([('Reserved word table', ['Reserved word', 'Token'], rt), ('Identifier table', ['Identifier', 'Token'], it)])
        B.add(SD, 'Compilation', 'Below is a segment of code from a high level language.', code=frag, parts=[
            ('a', 'Construct a reserved word table and an identifier table that could be used by the compiler to translate this segment of code into a stream of Hex tokens.', [
                ['1', 'reserved word table containing all of: %s' % ', '.join(r[0] for r in rt)], ['1', 'a unique hex token for each reserved word'], ['1', 'identifier table containing all of: %s' % ', '.join(r[0] for r in it)], ['1', 'a unique hex token for each identifier, different from the reserved word tokens']]),
            ('b', 'Use the above tables to translate the following line of code:\n' + calc, [['1', 'token stream: %s (using the tokens from (a))' % stream(calc, rt, it)]])],
            source='2018 C1 Q13', rating=1720, tpl='prog_tokens', explanation='Model tables (any unique hex values are fine):\nReserved: ' + '; '.join('%s %s' % tuple(r) for r in rt) + '\nIdentifiers: ' + '; '.join('%s %s' % tuple(r) for r in it))

# ---------- dry run test data (Oct 2020 Q11) ----------
VALID = [
 ('Algorithm CheckAge', ['input age', 'if (age < 0 OR age > 120) then', '    output "error: impossible age"', 'elseif (age < 18) then', '    output "child ticket"', 'elseif (age >= 65) then', '    output "senior ticket"', 'else', '    output "adult ticket"', 'end if'], range(-5, 130)),
 ('Algorithm CheckMark', ['input mark', 'if (mark < 0 OR mark > 80) then', '    output "invalid mark"', 'elseif (mark >= 56) then', '    output "distinction"', 'elseif (mark >= 40) then', '    output "pass"', 'else', '    output "fail"', 'end if'], range(-5, 90)),
 ('Algorithm CheckPin', ['input pin', 'if (len(pin) <> 4) then', '    output "error 1"', 'elseif (pin[0] = "0") then', '    output "error 2"', 'elseif (pin = "1234") then', '    output "error 3"', 'else', '    output "accepted"', 'end if'], ['12', '12345', '0123', '1234', '4821', '9999', '1', '01234']),
 ('Algorithm CheckTemp', ['input temp', 'if (temp < -40) then', '    output "sensor fault"', 'elseif (temp < 4) then', '    output "too cold"', 'elseif (temp <= 8) then', '    output "safe"', 'else', '    output "too warm"', 'end if'], range(-50, 30)),
 ('Algorithm CheckUser', ['input user', 'set digits = 0', 'for i = 0 to len(user) - 1', '    if (user[i] >= "0" AND user[i] <= "9") then', '        set digits = digits + 1', '    end if', 'next i', 'if (len(user) < 6) then', '    output "too short"', 'elseif (digits = 0) then', '    output "needs a digit"', 'elseif (digits = len(user)) then', '    output "needs a letter"', 'else', '    output "valid"', 'end if'],
  ['abc', 'abcdef', '123456', 'abc123', 'ab1', 'leith7', '9999999', 'longname']),
]

def dry_items(B):
    for name, body, domain in VALID:
        code = [name] + body
        res = {}
        for v in domain:
            o = pseudo.run(code, inputs=[v])['OUT'][0][0]
            res.setdefault(o, []).append(v)
        def show(vs):
            if all(isinstance(v, int) for v in vs):
                runs, start = [], vs[0]
                lo, hi = min(domain), max(domain)
                for a, b in zip(vs, vs[1:] + [None]):
                    if b != a + 1:
                        if start == lo: runs.append('%d or less' % a)
                        elif a == hi: runs.append('%d or more' % start)
                        else: runs.append('%d to %d' % (start, a) if a != start else str(a))
                        start = b
                return 'any value ' + ' or '.join(runs).replace('any value ', '') if len(vs) > 1 else str(vs[0])
            return 'for example "%s"' % vs[0]
        rows = [['1', '"%s": %s' % (o, show(vs))] for o, vs in res.items()]
        B.add(TD, 'Test data and dry runs', 'Below is an algorithm.', parts=[('a', 'Select appropriate test data to dry run the algorithm which will produce each output message.', rows),
              ('b', 'Explain why boundary data should also be included in the test plan, giving an example from this algorithm.', [['1', 'boundary data is at the edge of a valid range, where mistakes such as < instead of <= are most likely'], ['1', 'example: a value at a limit in the algorithm and the value just past it']])],
              code=code, source='2020 C1 Q11', rating=1720, tpl='prog_dryrun', explanation='Every range in the scheme was found by running the algorithm on each value.')

# ---------- DIV and MOD (2022 Q6) ----------
MODALGS = [
 ('Algorithm DigitSum', ['set total = 0', 'while (num > 0)', '    set total = total + num MOD 10', '    set num = num DIV 10', 'end while', 'output total'], 'num', [4072, 98, 5], 'adds up the digits of num and outputs the total'),
 ('Algorithm CountMultiples', ['set count = 0', 'set i = 0', 'while (i < len(myArray))', '    if (myArray[i] MOD 3 = 0) then', '        set count = count + 1', '    end if', '    set i = i + 1', 'end while', 'output count'], 'myArray', [[9, 4, 12, 7, 30]], 'counts how many values in the array are multiples of 3 and outputs the count'),
 ('Algorithm Convert', ['set hrs = mins DIV 60', 'set left = mins MOD 60', 'output hrs, " h ", left, " min"'], 'mins', [135, 59, 600], 'converts a number of minutes into hours and minutes'),
 ('Algorithm Reverse', ['set rev = 0', 'while (num > 0)', '    set rev = rev * 10 + num MOD 10', '    set num = num DIV 10', 'end while', 'output rev'], 'num', [1234, 507], 'outputs the digits of num in reverse order'),
]

def divmod_items(B):
    rng = random.Random(7)
    for k in range(10):
        a, b = rng.randint(23, 199), rng.randint(3, 12)
        B.add(PF, 'DIV and MOD', 'State the value of each of the following:\n(i) %d DIV %d\n(ii) %d MOD %d' % (a, b, a, b), scheme=[['1', '%d DIV %d = %d' % (a, b, a // b)], ['1', '%d MOD %d = %d' % (a, b, a % b)]],
              source='2022 C1 Q6', style='skill', rating=1540, tpl='prog_divmod', explanation='DIV gives the whole number part of the division; MOD gives the remainder.')
    for name, body, var, tests, purpose in MODALGS:
        code = [name] + body
        outs = []
        for t in tests:
            g = pseudo.run(code, {var: list(t) if isinstance(t, list) else t})
            outs.append('%s = %s gives %s' % (var, t, ''.join(str(x) for x in g['OUT'][0])))
        B.add(PF, 'DIV and MOD', 'Below is an algorithm.', parts=[
            ('a', 'Explain what is meant by DIV and MOD, giving an example of each.', [['1', 'DIV: integer division, giving the whole number part, for example 17 DIV 5 = 3'], ['1', 'MOD: the remainder after division, for example 17 MOD 5 = 2']]),
            ('b(i)', 'Explain the purpose of the algorithm.', [['1', 'it ' + purpose], ['1', 'for example ' + outs[0]]]),
            ('b(ii)', 'Explain the use of iteration or sequence in the algorithm.', [['1', 'sequence: the statements run in order, for example the total is set before the loop and output after it'], ['1', 'iteration: the loop repeats its body while the condition is true' if 'while' in ' '.join(body) else 'there is no loop: each line runs once, in order']]),
            ('b(iii)', 'Dry run the algorithm with the test data shown and state the output.\n' + '; '.join('%s = %s' % (var, t) for t in tests[1:2] or tests), [['1', outs[1] if len(outs) > 1 else outs[0]]])],
            code=code, source='2022 C1 Q6', rating=1620, tpl='prog_modalg', explanation='Outputs (run): ' + '; '.join(outs))

# ---------- recursion traces ----------
RECS = [
 ('declare function fact(n)', ['startfunction', 'if (n <= 1) then', '    return 1', 'else', '    return n * fact(n - 1)', 'end if', 'endfunction'], 'fact', 5, 'factorial'),
 ('declare function power(b, e)', ['startfunction', 'if (e = 0) then', '    return 1', 'else', '    return b * power(b, e - 1)', 'end if', 'endfunction'], 'power', (3, 4), 'b to the power e'),
 ('declare function sumTo(n)', ['startfunction', 'if (n = 0) then', '    return 0', 'else', '    return n + sumTo(n - 1)', 'end if', 'endfunction'], 'sumTo', 6, 'the sum 1 + 2 + ... + n'),
 ('declare function digits(n)', ['startfunction', 'if (n < 10) then', '    return 1', 'else', '    return 1 + digits(n DIV 10)', 'end if', 'endfunction'], 'digits', 40917, 'the number of digits in n'),
 ('declare function gcd(a, b)', ['startfunction', 'if (b = 0) then', '    return a', 'else', '    return gcd(b, a MOD b)', 'end if', 'endfunction'], 'gcd', (84, 36), 'the highest common factor of a and b'),
]

def rec_items(B):
    for head, body, fn, arg, what in RECS:
        code = [head] + body
        args = arg if isinstance(arg, tuple) else (arg,)
        g = pseudo.run(code, call='R = %s(%s)' % (fn, ', '.join(map(str, args))))
        B.add(REC, 'Recursion', 'Below is a recursive function.', parts=[
            ('a', 'State the value returned by %s(%s), showing each call that is made.' % (fn, ', '.join(map(str, args))), [['1', 'each recursive call shown with its arguments, ending at the base case'], ['1', 'returns %s' % g['R']]]),
            ('b', 'Identify the base case and explain why a recursive function must have one.', [['1', 'base case: ' + body[1].replace('if (', '').replace(') then', '')], ['1', 'without it the function would keep calling itself until the stack overflows']]),
            ('c', 'Describe one disadvantage of using recursion rather than iteration for this function.', pts(['each call adds a frame to the stack, so it uses more memory', 'a large input could cause a stack overflow', 'calls take extra time, so it can be slower', 'it can be harder to trace and debug'], 1))],
            code=code, source='2020 C1 Q1', rating=1700, tpl='prog_rec', explanation='The function works out %s. Value checked by running it: %s.' % (what, g['R']))

def register(B):
    func_items(B)
    token_items(B)
    dry_items(B)
    divmod_items(B)
    rec_items(B)
    D = []
    def d(topic, sub, q, sch, src, r=1620, style='skill'): D.append((topic, sub, q, sch, src, r, style))
    d(SD, 'Compilation', 'Compare the translation process carried out by a compiler with the translation process carried out by an interpreter.', pts(['a compiler translates the whole program into object (machine) code before it runs', 'an interpreter translates and executes one line at a time, every time the program runs', 'a compiler lists all the errors after translating; an interpreter stops at the first error', 'compiled code runs faster and can be distributed without the source code'], 3), '2017 C1 Q3', 1600)
    d(SD, 'Compilation', 'Explain why a compiled program can take more time to debug than an interpreted one.', [['1', 'the whole program must be recompiled after each correction'], ['1', 'errors are reported after the whole program is translated, not at the point they occur']], '2017 C1 Q3', 1620)
    d(TD, 'Errors', 'Describe, giving an example of each, two types of translation error.', [['1', 'syntax error: the code breaks the rules of the language'], ['1', 'example: a missing bracket or a misspelt keyword such as ouptut'], ['1', 'semantic error: the code is grammatically correct but has no valid meaning'], ['1', 'example: assigning a string to an integer variable, or using a variable that has not been declared']], '2017 C1 Q3', 1620)
    d(TD, 'Errors', 'Using examples, describe the difference between translation errors and execution errors.', [['1', 'translation errors are found by the compiler or interpreter while the code is translated'], ['1', 'example: a syntax error such as a missing end if'], ['1', 'execution (run-time) errors happen while the program runs, after it has translated'], ['1', 'example: division by zero, an array index out of range, or a file not found']], '2019 C1 Q11', 1600, 'exam')
    d(TD, 'Errors', 'Describe what is meant by a logic error, and explain why logic errors are harder to find than syntax errors.', [['1', 'the program runs but gives the wrong result, for example using < instead of <='], ['1', 'the translator cannot detect it, because the code is valid'], ['1', 'it is found only by testing with known expected results, dry runs or trace tables']], '2024 C1 Q6', 1620)
    d(SD, 'Compilation', 'Describe the processes carried out during the lexical, syntax and semantic analysis stages of compilation.', pts(['lexical: white space and comments are removed', 'lexical: the code is split into tokens and a symbol table of identifiers is built', 'syntax: the tokens are checked against the rules (grammar) of the language', 'syntax: a parse tree is built and syntax errors are reported', 'semantic: checks that the code makes sense, for example variables declared before use', 'semantic: type checking, for example a string is not assigned to an integer'], 6), '2023 C1 Q11', 1660, 'exam')
    d(SD, 'Compilation', 'Explain the purpose of code optimisation during compilation, and describe two ways code can be optimised.', [['1', 'to make the object code run faster or use less memory, without changing what it does'], ['1', 'remove code that can never run (dead code), or redundant instructions'], ['1', 'work out constant expressions at compile time, for example 60 * 60 becomes 3600'], ['ALT 1', 'move calculations that do not change out of loops']], '2018 C1 Q2', 1700, 'exam')
    d(SD, 'Compilation', 'Describe what happens during the code generation stage of compilation, and the role of the linker.', [['1', 'the parse tree is turned into object (machine) code for the target processor'], ['1', 'memory addresses are allocated for variables'], ['1', 'the linker joins the object code with library routines and other modules'], ['1', 'to make one executable file']], '2018 C1 Q2', 1680)
    d(PF, 'Language levels', 'Describe the differences between high-level and low-level languages, and give one reason a programmer might choose a low-level language.', [['1', 'high-level languages use English-like keywords and are independent of the processor'], ['1', 'one high-level statement becomes many machine instructions'], ['1', 'low-level languages (assembly, machine code) are specific to one processor, one instruction per machine operation'], ['1', 'high-level code must be compiled or interpreted; assembly is assembled'], ['1', 'reason: direct control of hardware and registers, or fast, compact code for an embedded system']], '2019 C1 Q1', 1600, 'exam')
    d(PF, 'Language levels', 'Explain the ambiguities in natural language syntax compared with computer language syntax.', pts(['natural language depends on context to give meaning', 'words can have more than one meaning (homonyms), for example "bank"', 'the same sentence can be read in more than one way, for example "I saw the man with the telescope"', 'grammar is flexible and word order varies', 'computer languages have a strict, formally defined syntax, for example in BNF', 'every statement has exactly one meaning', 'keywords are reserved and cannot be used for anything else', 'so a translator can process code with no guessing'], 8), '2022 C1 Q11', 1620, 'exam')
    d(PF, 'Self-documenting code', 'Explain the features of self-documenting code, and why it is used.', pts(['meaningful identifiers for variables, constants and subroutines, for example totalCost not x', 'consistent naming conventions, such as camelCase', 'indentation to show the structure of loops and selection', 'comments that explain the purpose of sections', 'constants named in capitals, for example VAT_RATE', 'small, single purpose subroutines with clear names', 'so other programmers can understand and maintain the code', 'less separate documentation is needed and errors are easier to find'], 8), '2020 C1 Q3', 1600, 'exam')
    d(PF, 'Selection', 'Explain the use of selection in a program, giving an example of a statement that uses it.', [['1', 'selection chooses which statements run, depending on whether a condition is true or false'], ['1', 'example: if (mark >= 40) then output "pass" else output "fail" end if (or a case statement)']], '2018 C1 Q9', 1540)
    d(PF, 'Paradigms', 'Describe the characteristics of event-driven programming, and give an example of where it is used.', [['1', 'the flow of the program is decided by events, such as a click or a key press'], ['1', 'event handlers (listeners) run when their event happens'], ['1', 'a main loop waits for events'], ['1', 'example: a graphical user interface with buttons']], '2021 C1 Q12', 1620)
    d(PF, 'Paradigms', 'Describe two differences between procedural and non-procedural (declarative) languages.', [['1', 'procedural: the programmer gives the steps, in order, to solve the problem'], ['1', 'declarative: the programmer states the facts, rules or result wanted, and the language works out how, for example SQL or Prolog'], ['1', 'procedural code uses variables whose values change, with loops'], ['1', 'declarative code often uses queries or rules with backtracking instead of loops']], '2017 C1 Q13', 1660)
    d(PF, 'Paradigms', 'Describe the use of mark-up languages, giving an example.', [['1', 'mark-up languages add tags to text to describe its structure or how it is displayed'], ['1', 'example: HTML tags such as <h1> and <p> on a web page, or XML to describe data']], '2021 C1 Q12', 1560)
    d(OOP, 'Object-oriented programming', 'Explain what is meant by inheritance, giving an example.', [['1', 'a subclass (derived class) takes on the attributes and methods of a superclass (base class)'], ['1', 'and can add its own or override them'], ['1', 'so code is reused and not repeated'], ['1', 'example: a Car class and a Van class both inherit from a Vehicle class with a registration attribute']], '2017 C1 Q2', 1620, 'exam')
    d(OOP, 'Object-oriented programming', 'Describe the object-oriented paradigm.', pts(['programs are built from objects that hold data (attributes) and code (methods)', 'a class is a template from which objects are created (instantiated)', 'encapsulation: data is hidden in the object and accessed only through its methods', 'inheritance: classes can be based on other classes', 'polymorphism: a method can behave differently depending on the object that uses it', 'it models real-world things, making large programs easier to maintain and reuse'], 4), '2020 C1 Q9', 1620, 'exam')
    d(OOP, 'Object-oriented programming', 'Explain the difference between a class and an object, and explain the term encapsulation.', [['1', 'a class is a template that defines attributes and methods'], ['1', 'an object is one instance created from a class, with its own values'], ['1', 'encapsulation keeps an object\'s attributes private'], ['1', 'so they can only be changed through the object\'s public methods, protecting the data']], '2020 C1 Q9', 1600)
    d(OOP, 'Object-oriented programming', 'Explain what is meant by polymorphism, giving an example.', [['1', 'the same method name can do different things for different classes'], ['1', 'example: a draw() method gives a circle for a Circle object and a square for a Square object, both from a Shape class']], '2020 C1 Q9', 1640)
    d(TD, 'Testing', 'Describe alpha testing, beta testing and acceptance testing.', [['1', 'alpha testing is carried out by the developers, in house, before release'], ['1', 'it finds errors while the software is still being finished'], ['1', 'beta testing gives a nearly finished version to a group of real users outside the company'], ['1', 'they report faults found in real use on different hardware'], ['1', 'acceptance testing is carried out by the client, against the requirements'], ['1', 'to show the system does what was agreed before it is signed off']], '2019 C1 Q4', 1600, 'exam')
    d(TD, 'Testing', 'Explain the difference between black box and white box testing.', [['1', 'black box: tests the inputs and outputs against the specification, without looking at the code'], ['1', 'white box: tests using knowledge of the code, so that every path is run'], ['1', 'black box is done by testers or users; white box by the programmers'], ['1', 'white box can find code that is never used or paths that are wrong']], '2019 C1 Q4', 1600)
    d(TD, 'Testing', 'Explain the difference between validation and verification, giving an example of each.', [['1', 'validation checks that the data is sensible and follows rules, for example a range check that an age is from 0 to 120'], ['1', 'verification checks that the data has been entered correctly, matching the original, for example entering a password twice or double entry']], '2019 C1 Q10', 1560, 'exam')
    d(TD, 'Testing', 'Explain the use of trace tables when testing an algorithm.', [['1', 'a trace table records the value of each variable after every step of a dry run'], ['1', 'with known test data, the values are compared with those expected, to find logic errors']], '2019 C1 Q11', 1560)
    d(TD, 'Testing', 'Explain the purpose of a test plan, and describe the three types of test data that should be included.', [['1', 'a test plan lists each test, the data used, the expected result and the actual result'], ['1', 'normal (valid) data the program should accept'], ['1', 'boundary (extreme) data at the edges of the valid range'], ['1', 'erroneous (invalid) data the program should reject']], '2020 C1 Q11', 1560)
    d('Data representation', 'Compression', 'Giving examples, explain the term data compression and describe how data compression algorithms are used.', pts(['compression reduces the size of a file, so it uses less storage', 'and is faster to transmit over a network', 'lossy compression removes data that is not needed and cannot be got back, for example JPEG or MP3', 'lossless compression keeps all the data, so the original can be rebuilt exactly, for example PNG or ZIP', 'run-length encoding replaces runs of the same value with the value and a count', 'dictionary methods replace repeated patterns with short codes', 'the algorithm used depends on the type of file'], 6), '2023 C1 Q9', 1600, 'exam')
    rng = random.Random(3)
    for k in range(6):
        run = ''.join(c * rng.randint(2, 7) for c in rng.sample('ABWXYZ', 4))
        enc, i = [], 0
        while i < len(run):
            j = i
            while j < len(run) and run[j] == run[i]: j += 1
            enc.append('%d%s' % (j - i, run[i])); i = j
        d('Data representation', 'Compression', 'A line of pixels in an image is stored as the characters:\n%s\nShow how run-length encoding would compress this line, and calculate the compression ratio as a fraction of the original size, assuming each character and each count takes one byte.' % run,
          [['1', 'encoded: %s' % ' '.join(enc)], ['1', '%d bytes compressed, %d bytes originally' % (2 * len(enc), len(run))], ['1', 'ratio %d/%d' % (2 * len(enc), len(run))]], '2023 C1 Q9', 1640)
    for topic, sub, q, sch, src, r, style in D:
        B.add(topic, sub, q, scheme=sch, source=src, style=style, rating=r, tpl='prog_' + sub[:8].lower().replace(' ', '_'))
