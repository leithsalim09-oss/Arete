"""Component 1, second set, the parts that run: arrays of up to three dimensions, records, stacks, writing and mending
algorithms, Boolean logic from a context, growth rates with numbers, and compression. Every listing and model answer is
run by pseudo.py, and every number is worked out here."""
import itertools, math
from types import SimpleNamespace as Rec
import pseudo
from core import svg_tables
from more import S, Set

def out(lines, env=None, inputs=None, call=None):
    return [t[0] if len(t) == 1 else t for t in pseudo.run(lines, env, inputs, call)['OUT']]

def number(lines): return list(lines)  # the app prints its own line numbers beside code
def model(lines, more=''): return 'Model answer (run on test data):\n' + '\n'.join(lines) + '\nAlternative solutions are acceptable if correct.' + more

class Cube:
    """temp[t, m, y], which pseudo.py turns into temp[t][m, y]"""
    def __init__(self, f): self.f = f
    def __getitem__(self, i): return Slab(self.f, i)
class Slab:
    def __init__(self, f, i): self.f, self.i = f, i
    def __getitem__(self, k): return self.f(self.i, *k)

def register(B):
    structures(B); algorithms(B); logic(B); growth(B); compression(B)

def structures(B):
    A = Set(B, 'Data structures', 'ds2').add
    AR, RE, CH = 'Arrays', 'Records', 'Choosing a data structure'
    code = ['input town', 'input year', 'set total = 0', 'for month = 0 to 11', '    set total = total + temp[town, month, year]', 'next month', 'output total / 12']
    f = lambda t, m, y: 100 * t + 10 * m + y
    assert out(code, {'temp': Cube(f)}, [3, 2]) == [sum(f(3, m, 2) for m in range(12)) / 12]
    A(AR, 1860, 'SAM C1 Q1', 'the specification lists arrays of up to three dimensions, and the bank had none',
      'A weather service stores the highest temperature recorded in each month, in five towns, over three years. The temperatures are held in a three-dimensional array, temp[town, month, year].\nThe towns are numbered from 0 to 4, the months from 0 (January) to 11 (December) and the years from 0 (2024) to 2 (2026).',
      ('a', 'Calculate the number of elements in the array.', S(1, '5 x 12 x 3 = %d' % (5 * 12 * 3))),
      ('b', 'State the element that holds the highest temperature in town 3 in March 2026.', S(2, 'temp[3, 2, 2] has the correct month: March is 2, because January is 0', 'it has the correct town and year, in the correct order')),
      ('c', 'Write an algorithm, in pseudo-code, that inputs the number of a town and the number of a year and outputs the mean of the 12 monthly temperatures for that town in that year.',
       S(5, 'input the town and the year', 'initialise a total to 0', 'loop through the 12 months, 0 to 11', 'add temp[town, month, year] to the total, with only the month changing', 'divide the total by 12 and output it after the loop')),
      ('d', 'State the number of nested loops needed to find the highest temperature in the whole array.', S(1, 'three, one for each dimension')),
      expl=model(code))
    flip = ['for row = 0 to 5', '    for col = 0 to 3', '        set temp = image[row, col]', '        set image[row, col] = image[row, 7 - col]', '        set image[row, 7 - col] = temp', '    next col', 'next row']
    pic = [[10 * r + c for c in range(8)] for r in range(6)]; want = [r[::-1] for r in pic]
    pseudo.run(flip, {'image': pic}); assert pic == want
    full = [l.replace('0 to 3', '0 to 7') for l in flip]
    pic = [[10 * r + c for c in range(8)] for r in range(6)]; same = [r[:] for r in pic]
    pseudo.run(full, {'image': pic}); assert pic == same
    A(AR, 1920, '2022 C1 Q6', 'a two-dimensional array changed in place, with the classic trap of swapping every pair twice',
      'A small image has 6 rows of 8 pixels. The colour of each pixel is stored as an integer in the two-dimensional array image[row, column]. Rows are numbered from 0 to 5 and columns from 0 to 7.\nThe image is to be reflected from left to right, so that the first pixel in each row changes places with the last, the second changes places with the second from last, and so on. A second array must not be used.',
      ('a', 'State the element that changes places with image[4, 2].', S(1, 'image[4, 5]')),
      ('b', 'Write an algorithm, in pseudo-code, to reflect the image.',
       S(6, 'an outer loop for the rows, 0 to 5', 'an inner loop for the columns', 'the inner loop stops half way, at column 3', 'the matching column is calculated as 7 - col', 'one pixel is copied to a temporary variable before it is overwritten', 'both pixels are given their new values, so the swap is complete')),
      ('c', 'A programmer writes the inner loop so that it runs from column 0 to column 7. Explain what happens to the image.', S(2, 'every pair of pixels is swapped twice', 'so the image ends up exactly as it started')),
      expl=model(flip))
    rides = [Rec(name='Comet', minHeight=140, open=True), Rec(name='Teacups', minHeight=90, open=True), Rec(name='Plunge', minHeight=120, open=False), Rec(name='Racer', minHeight=120, open=True)]
    rc = ['input height', 'set count = 0', 'for i = 0 to n - 1', '    if (rides[i].open = TRUE AND height >= rides[i].minHeight) then', '        output rides[i].name', '        set count = count + 1', '    end if', 'next i', 'if (count = 0) then', '    output "No rides available"', 'end if']
    assert out(rc, {'rides': rides, 'n': 4}, [125]) == ['Teacups', 'Racer'] and out(rc, {'rides': rides, 'n': 4}, [80]) == ['No rides available']
    A(RE, 1840, 'SAM C1 Q1', 'records and arrays of records are on the specification; the bank only used one-dimensional arrays',
      'A theme park holds the name, the minimum height in centimetres and whether or not it is open for each of its n rides.',
      ('a', 'Explain why the details of one ride should be held in a record rather than in an array.', S(2, 'the three items have different data types (string, integer and Boolean)', 'all the elements of an array must have the same data type, but the fields of a record can be different')),
      ('b', 'The details of all of the rides are held in an array of records called rides. For example, rides[0].name is the name of the first ride, and the other fields are minHeight and open.\nWrite an algorithm, in pseudo-code, that inputs the height of a visitor and outputs the name of every ride that is open and that the visitor is tall enough to use. If there are none, a suitable message should be output.',
       S(6, 'input the height', 'loop through all n records', 'test that the ride is open', 'test that the height is greater than or equal to minHeight, joined to the first test with AND', 'output rides[i].name inside the selection', 'use a count or a flag to output a message, after the loop, if there were no rides')),
      expl=model(rc))
    A(CH, 1780, 'SAM C1 Q1', 'choosing and justifying a structure for a situation is a line of the specification that the bank hardly asked',
      'State the most suitable data structure for each of the following and justify each answer.',
      ('a', 'The telephone calls that are waiting to be answered at a helpline.', S(2, 'a queue', 'first in, first out: the caller who has waited the longest is answered first')),
      ('b', 'The number of cars counted on a road in each hour of each day of one week.', S(2, 'a two-dimensional array', 'the size is fixed at 7 by 24 and any value can be reached directly from its day and hour')),
      ('c', 'The folders and files on a disk.', S(2, 'a tree', 'the data is hierarchical: each folder can contain further folders and files')),
      ('d', 'The details of 50 000 customers, each of which must be found at once from a customer number.', S(2, 'a hash table', 'the address is calculated from the customer number, so there is no need to search')))
    SQ = Set(B, 'Stacks and queues', 'sq2').add
    names = ['Ada', 'Ben', 'Cal', 'Dee']; st = names[:]; q2 = [st.pop() for _ in names]; assert q2 == names[::-1]
    SQ('Stacks', 1800, '2026 C1 Q1', 'a stack and a queue used together, so the order has to be worked out rather than recalled',
       'A queue holds four names. Ada is at the front, followed by Ben, Cal and Dee at the back. A stack is empty.\nEach name is removed from the queue in turn and pushed onto the stack. Each name is then popped from the stack and added to the queue.',
       ('a', 'State the name at the top of the stack when the queue is empty.', S(1, 'Dee')),
       ('b', 'State the order of the names in the queue at the end, starting from the front.', S(1, ', '.join(q2))),
       ('c', 'Explain why the order has changed.', S(2, 'the queue is first in, first out, so the names go onto the stack in their original order', 'the stack is last in, first out, so the last name pushed is the first to be popped')),
       ('d', 'State what would have happened if a second queue had been used in place of the stack.', S(1, 'the names would be in their original order')))
    def bal(s):
        st, tr = [], []
        for ch in s:
            if ch in '([{': st.append(ch)
            elif not st or st.pop() != dict(zip(')]}', '([{'))[ch]: return False, tr + ['fail']
            tr.append(''.join(st) or 'empty')
        return not st, tr
    assert bal('{[]()}') == (True, ['{', '{[', '{', '{(', '{', 'empty']) and bal('([)]') == (False, ['(', '([', 'fail'])
    SQ('Stacks', 1910, '2026 C1 Q1', 'a real use of a stack (checking brackets in a compiler) that has to be traced; it links to syntax analysis',
       'A program checks that the brackets in an expression match. It reads the expression from left to right. An opening bracket is pushed onto a stack. When a closing bracket is read, a bracket is popped from the stack and the two are compared.',
       ('a', 'Show the contents of the stack after each symbol in the expression {[]()} has been read. Write the top of the stack on the right.',
        S(3, 'after { it holds { and after [ it holds { [', 'after ] it holds { and after ( it holds { (', 'after ) it holds { and after } it is empty')),
       ('b', 'Explain how the program finds that the expression ([)] is not valid.', S(2, 'when ) is read, the bracket popped from the stack is [', 'this is not the matching opening bracket, so the expression is rejected')),
       ('c', 'Describe the two other situations in which the program must reject an expression.', S(2, 'a closing bracket is read when the stack is empty', 'the end of the expression is reached and the stack is not empty')),
       ('d', 'State the stage of compilation in which this check would be made.', S(1, 'syntax analysis')))

def algorithms(B):
    A = Set(B, 'Algorithms', 'alg2').add
    W = 'Writing algorithms'
    rv = ['input temp', 'if (temp = 999) then', '    output "No data"', 'else', '    set high = temp', '    set low = temp', '    while (temp <> 999)', '        if (temp > high) then', '            set high = temp', '        end if', '        if (temp < low) then', '            set low = temp', '        end if', '        input temp', '    end while', '    output high, low, high - low', 'end if']
    assert out(rv, inputs=[-4, -9, -1, 999]) == [(-1, -9, 8)] and out(rv, inputs=[999]) == ['No data']
    A(W, 1880, '2023 C1 Q9', 'rogue values are named in the specification; the negative readings catch anyone who starts the highest at 0',
      'A scientist in Antarctica types in a series of temperatures, in degrees Celsius, which may be positive or negative. The value 999 is typed in to show that there are no more temperatures.\nWrite an algorithm, in pseudo-code, that outputs the highest temperature, the lowest temperature and the difference between them. A suitable message should be output if no temperatures are entered.',
      scheme=S(8, 'input the first temperature before the loop (or test for 999 before the value is used)', 'set the highest and the lowest to the first temperature, not to 0', 'loop until 999 is input', 'compare with the highest and update it', 'compare with the lowest and update it', 'input the next temperature inside the loop, so that 999 is never treated as a temperature', 'output the highest, the lowest and the difference after the loop', 'output a message if 999 is the first value'),
      expl=model(rv))
    ck = ['set total = 0', 'for i = 0 to 6', '    if (i MOD 2 = 0) then', '        set total = total + digit[i] * 3', '    else', '        set total = total + digit[i]', '    end if', 'next i', 'set check = (10 - total MOD 10) MOD 10', 'if (check = digit[7]) then', '    output "Valid"', 'else', '    output "Not valid"', 'end if']
    code8 = [5, 0, 3, 1, 4, 6, 2]; tot = sum(d * (3 if i % 2 == 0 else 1) for i, d in enumerate(code8)); chk = (10 - tot % 10) % 10
    assert out(ck, {'digit': code8 + [chk]}) == ['Valid'] and out(ck, {'digit': [5, 0, 3, 1, 4, 2, 6, chk]}) == ['Not valid'] and chk and tot % 10
    terms = ' + '.join('%d' % (d * 3) if i % 2 == 0 else '%d' % d for i, d in enumerate(code8))
    A(W, 1930, '2022 C1 Q6', 'validation, MOD and an array in one algorithm; check digits are on the specification under validation',
      'The barcode on a small item has eight digits. The last digit is a check digit, which is calculated from the first seven:\n- the first, third, fifth and seventh digits are each multiplied by 3\n- the second, fourth and sixth digits are not changed\n- the seven results are added to give a total\n- the check digit is the number that must be added to the total to reach a multiple of 10. It is 0 if the total is already a multiple of 10.',
      ('a', 'Calculate the check digit for a barcode that starts 5031462.', S(2, '%s = %d' % (terms, tot), '%d + %d = %d, so the check digit is %d' % (tot, chk, tot + chk, chk))),
      ('b', 'The eight digits of a barcode are held in the one-dimensional array digit, with the first digit in digit[0]. Write an algorithm, in pseudo-code, that outputs whether or not the barcode is valid.',
       S(6, 'initialise the total to 0', 'loop through the first seven digits only, index 0 to 6', 'use i MOD 2 (or an equivalent method) to pick out alternate digits', 'multiply the correct digits by 3 (index 0, 2, 4 and 6) and add all of the results to the total', 'use total MOD 10 to calculate the check digit, giving 0 when the total is a multiple of 10', 'compare with digit[7] and output a suitable message for each case')),
      ('c', 'Explain why a barcode that passes this check may still be wrong.', S(1, 'two or more errors can cancel out and give the same check digit, or it may be a correct barcode for a different item')),
      expl=model(ck, '\nA test of (total + digit[7]) MOD 10 = 0 is also correct.'))
    rle = ['set result = ""', 'set count = 1', 'for i = 1 to n - 1', '    if (pixel[i] = pixel[i - 1]) then', '        set count = count + 1', '    else', '        set result = result + str(count) + pixel[i - 1]', '        set count = 1', '    end if', 'next i', 'set result = result + str(count) + pixel[n - 1]', 'output result']
    assert out(rle, {'pixel': list('WWWWBBW'), 'n': 7}) == ['4W2B1W'] and out(rle, {'pixel': ['W'], 'n': 1}) == ['1W']
    A(W, 1960, '2023 C1 Q9', 'run-length encoding is in the bank only as a hand calculation; here it has to be programmed, and the last run is the trap',
      'A row of an image is held in a one-dimensional character array called pixel, which has n elements. Run-length encoding replaces each run of the same character with the number of times that it appears, followed by the character. For example, WWWWBBW becomes 4W2B1W.\nWrite an algorithm, in pseudo-code, that outputs the encoded version of the row. You can assume that n is at least 1 and that a number can be joined to a string using +.',
      scheme=S(8, 'initialise a count to 1 (or to 0 with matching logic)', 'initialise the result to an empty string, or output each run as it ends', 'loop through the array without going past either end', 'compare each pixel with the one next to it', 'add 1 to the count when they are the same', 'when they are different, add the count and the character of the run that has just ended', 'reset the count for the new run', 'add the last run after the loop has ended'),
      expl=model(rle))
    bi = ['input number', 'if (number = 0) then', '    set result = "0"', 'else', '    set result = ""', 'end if', 'while (number > 0)', '    set result = str(number MOD 2) + result', '    set number = number DIV 2', 'end while', 'output result']
    for v in (0, 1, 13, 200): assert out(bi, inputs=[v]) == [format(v, 'b')]
    A(W, 1870, '2022 C1 Q6', 'DIV and MOD used to solve a problem from Component 2, with the order of the digits as the twist',
      'A whole number that is 0 or more can be changed from denary to binary by dividing it by 2 again and again and writing down each remainder.',
      ('a', 'Show how this method changes 13 to binary.', S(2, '13 DIV 2 = 6 r 1, 6 DIV 2 = 3 r 0, 3 DIV 2 = 1 r 1, 1 DIV 2 = 0 r 1', 'the remainders are read from last to first: 1101')),
      ('b', 'Write an algorithm, in pseudo-code, that inputs a whole number that is 0 or more and outputs its binary value as a string.',
       S(6, 'input the number and set the result to an empty string', 'loop while the number is greater than 0', 'use number MOD 2 to find the next binary digit', 'join the digit to the front of the result, not to the end', 'use number DIV 2 to get the next number', 'output the result, giving 0 when the number is 0')),
      expl=model(bi))
    rot = ['set first = song[0]', 'for i = 0 to n - 2', '    set song[i] = song[i + 1]', 'next i', 'set song[n - 1] = first']
    bad = rot[1:4] + ['set song[n - 1] = song[0]']
    s = list('PQRST'); pseudo.run(rot, {'song': s, 'n': 5}); assert s == list('QRSTP')
    s = list('PQRST'); pseudo.run(bad, {'song': s, 'n': 5}); assert s == list('QRSTQ')
    A(W, 1850, '2022 C1 Q6', 'a faulty algorithm to dry run and mend: the specification asks for alterations as well as writing',
      'The songs in a playlist are held in a one-dimensional array, song, which has n elements. When a song has been played it should move to the end of the playlist, and every other song should move up one place. The algorithm below does not work correctly.',
      ('a', 'The array holds P, Q, R, S, T and n is 5. State the contents of the array after the algorithm has been run.', S(2, 'the first four elements are Q, R, S, T', 'the last element is Q, not P')),
      ('b', 'Explain why the algorithm does not work.', S(2, 'song[0] is overwritten the first time that the loop is carried out', 'so the song that has just been played is lost before it can be copied to the end')),
      ('c', 'State the changes that are needed to correct the algorithm.', S(2, 'before the loop, copy song[0] into a temporary variable', 'after the loop, set song[n - 1] to the temporary variable')),
      code=number(bad), expl='Corrected algorithm:\n' + '\n'.join(rot))
    T = Set(B, 'Testing and debugging', 'tst2').add
    mx = ['set max = 0', 'for i = 1 to n - 1', '    if (depth[i] > max) then', '        set max = depth[i]', '    end if', 'next i', 'output max']
    d1, d2, d3 = [12, 30, 7, 25], [41, 30, 7, 25], [-8, -3, -15, -6]
    ok = [l.replace('max = 0', 'max = depth[0]') for l in mx]
    assert [out(mx, {'depth': d, 'n': 4})[0] for d in (d1, d2, d3)] == [30, 30, 0] and [out(ok, {'depth': d, 'n': 4})[0] for d in (d1, d2, d3)] == [30, 41, -3]
    fig = svg_tables([('Table 1', ['Test', 'Contents of depth', 'Expected output'], [['1', '12, 30, 7, 25', '30'], ['2', '41, 30, 7, 25', '41'], ['3', '-8, -3, -15, -6', '-3']])])
    T('Test data and dry runs', 1840, 'SAM C1 Q7', 'dry running with test data to find a logic error, where one test passes and hides two faults',
      'The algorithm below should output the largest of the n values in the one-dimensional array depth. It is tested with the data in Table 1, where n is 4 each time.',
      ('a', 'State the output of the algorithm for each of the three tests.', S(3, 'test 1: 30', 'test 2: 30', 'test 3: 0')),
      ('b', 'Identify the type of error in the algorithm and explain why a translator would not report it.', S(2, 'a logic error', 'every statement follows the rules of the language, so the program is translated and runs, but it gives the wrong result')),
      ('c', 'Rewrite one line of the algorithm so that all three tests give the expected output.', S(2, 'line 1 is the line to change', 'set max = depth[0]')),
      ('d', 'Explain what this shows about the choice of test data.', S(1, 'one successful test does not show that an algorithm is correct, so data must be chosen to test different cases')),
      code=number(mx), diagram=fig)
    bs = ['set low = 0', 'set high = n - 1', 'set found = FALSE', 'while (low <= high AND found = FALSE)', '    set mid = (low + high) DIV 2', '    if (code[mid] = target) then', '        set found = TRUE', '    else if (code[mid] < target) then', '        set low = mid + 1', '    else', '        set high = mid - 1', '    end if', 'end while', 'output found']
    arr = [23, 8, 41, 35, 60, 12, 77]
    seen = []; lo, hi = 0, 6
    while lo <= hi:
        m = (lo + hi) // 2; seen.append(m)
        if arr[m] == 8: break
        if arr[m] < 8: lo = m + 1
        else: hi = m - 1
    assert out(bs, {'code': arr, 'n': 7, 'target': 77}) == [True] and out(bs, {'code': arr, 'n': 7, 'target': 12}) == [False] and seen[-1] == 1
    lo, hi, tr = 0, 6, []
    while lo <= hi:
        m = (lo + hi) // 2; tr.append((lo, hi, m, arr[m]))
        if arr[m] < 12: lo = m + 1
        else: hi = m - 1
    assert tr == [(0, 6, 3, 35), (0, 2, 1, 8), (2, 2, 2, 41)]
    T('Test data and dry runs', 1890, '2023 C1 Q6', 'a binary search run on data that is not in order: it sometimes works, which is why the fault is hard to find',
      'The algorithm below searches the one-dimensional array code for the value target. The array holds the n = 7 values 23, 8, 41, 35, 60, 12, 77, in that order.',
      ('a', 'The value 12 is in the array. Complete a trace, showing the values of low, high and mid each time that the loop is carried out, when target is 12.', S(3, 'low = 0, high = 6, mid = 3', 'low = 0, high = 2, mid = 1', 'low = 2, high = 2, mid = 2, after which the loop ends')),
      ('b', 'State the output and explain why it is wrong.', S(3, 'the output is FALSE', 'the array is not in order, and a binary search only works on data that is in order', 'code[3] is 35, so the right half of the array, which holds 12, was discarded')),
      ('c', 'The programmer tests the algorithm once, with a target of 77, and says that it works. Explain what happens in this test.', S(2, '77 is compared with 35 and then with 12, and each time the search moves to the right', 'so 77 is found by luck, because the parts of the array that are discarded happen not to contain it')),
      code=number(bs))
    P = Set(B, 'Programming fundamentals', 'pf2').add
    P('Validation and verification', 1720, '2019 C1 Q10', 'the 2019 report found the two terms confused; here each check has to fit a field',
      'A sports centre collects these details on a form when a new member joins: date of birth, email address, membership type (Junior, Adult or Senior) and emergency telephone number.',
      ('a', 'Give a different validation check that would be suitable for each of the four details, and state what each check would test.',
       S(4, 'date of birth: a range check, for example that the date is not in the future', 'email address: a format check, that it contains an @ with text on each side', 'membership type: a lookup (list) check, that it is one of the three types', 'emergency telephone number: a presence check that it has not been left blank, or a length check on the number of digits', '!Accept other suitable checks. Each check may be credited once only.')),
      ('b', 'Explain why the data could still be wrong after it has passed all of these checks.', S(2, 'validation only tests that data is reasonable and follows the rules', 'a value such as a telephone number with two digits swapped is still reasonable, but it is not correct')),
      ('c', 'Describe one method of verification that could be used for the email address.', S(2, 'the address is typed in twice', 'the two versions are compared, and an error is reported if they are different', '!Accept a message sent to the address that the member must reply to, or a visual check of the data on the screen against the original.')))
    P('Modular programming', 1700, 'SAM C1 Q8', 'standard functions, standard modules and user defined subprograms are a specification line that the bank left out',
      'A programmer is writing a large program to run a quiz. The program uses standard functions, standard modules and user defined subprograms.',
      ('a', 'Describe what is meant by a standard function and give two examples.', S(3, 'a function that is supplied as part of the programming language, ready to be used', 'one example, such as one that finds the length of a string', 'a second example, such as one that rounds a number or finds a square root')),
      ('b', 'Explain two benefits of using a standard module in place of writing the code again.', S(4, 'the code has already been written', 'so the program is finished sooner', 'the code has been tested, and used by many other programs', 'so it is less likely to contain errors')),
      ('c', 'Explain two benefits of splitting the rest of the program into user defined subprograms.', S(4, 'each subprogram can be written and tested on its own', 'so errors are easier to find', 'a subprogram can be called from several places', 'so the code is not repeated and needs changing in one place only', '!Accept: different programmers can work on different subprograms at the same time, so the work is finished sooner.')))
    R = Set(B, 'Trees', 'tr2').add
    data, left, right = ['Moss', 'Fern', 'Reed', 'Ash', 'Holly', 'Yew', 'Gorse'], [1, 3, -1, -1, 6, -1, -1], [2, 4, 5, -1, -1, -1, -1]
    se = ['input item', 'set p = root', 'set found = FALSE', 'while (p <> -1 AND found = FALSE)', '    if (data[p] = item) then', '        set found = TRUE', '    else if (item < data[p]) then', '        set p = left[p]', '    else', '        set p = right[p]', '    end if', 'end while', 'output found']
    env = lambda: {'data': data, 'left': left, 'right': right, 'root': 0}
    for w in data + ['Ivy', 'Zinnia']: assert out(se, env(), [w]) == [w in data]
    path, p = [], 0
    while p != -1: path.append(data[p]); p = left[p] if 'Ivy' < data[p] else right[p]
    assert path == ['Moss', 'Fern', 'Holly', 'Gorse'] or path == ['Moss', 'Fern', 'Holly']
    tab = svg_tables([('Figure 1 (root = 0)', ['index', 'data', 'left', 'right'], [[i, data[i], left[i], right[i]] for i in range(7)])])
    R('Binary trees', 1920, '2026 C1 Q9', 'searching a tree held in three arrays: the papers draw trees but the specification also asks for pointers and algorithms',
      'A binary tree of plant names is held in three one-dimensional arrays, data, left and right, as shown in Figure 1. The arrays left and right hold the index of the next node on each side. A value of -1 shows that there is no node. The variable root holds the index of the first node.\nNames that come earlier in the alphabet are on the left and names that come later are on the right.',
      ('a', 'List the names that are compared with Ivy when the tree is searched for Ivy.', S(2, 'Moss, then Fern', 'then Holly' + (', then Gorse' if len(path) == 4 else ', where the search ends because right[4] is -1'))),
      ('b', 'Write an algorithm, in pseudo-code, that inputs a name and outputs whether or not it is in the tree.',
       S(7, 'input the name and set a pointer to root', 'set a flag to FALSE', 'loop until the name is found or the pointer is -1', 'compare the name with data[p] and set the flag when they are equal', 'move to left[p] when the name comes earlier in the alphabet', 'move to right[p] when the name comes later', 'output a suitable message or the flag after the loop')),
      ('c', 'Hazel is added at index 7. State the change that must be made to a pointer that is already in the arrays.', S(1, 'right[6] becomes 7')),
      diagram=tab, expl=model(se))
    # Hazel: Moss left, Fern right, Holly left, Gorse right
    p, last = 0, None
    while p != -1: last = (p, 'left' if 'Hazel' < data[p] else 'right'); p = left[p] if 'Hazel' < data[p] else right[p]
    assert last == (6, 'right')
    co = ['declare function mystery(p)', 'if (p = -1) then', '    return 0', 'else', '    set a = mystery(left[p])', '    set b = mystery(right[p])', '    if (a > b) then', '        return a + 1', '    else', '        return b + 1', '    end if', 'end if', 'endfunction']
    g = pseudo.run(co, env(), call='OUT.append(mystery(0)); OUT.append(mystery(1)); OUT.append(mystery(2)); OUT.append(mystery(6)); OUT.append(mystery(4)); OUT.append(mystery(3)); OUT.append(mystery(5))')
    assert g['OUT'] == [4, 3, 2, 1, 2, 1, 1]
    Set(B, 'Recursion', 'rec2').add('Recursion traces', 1970, '2023 C1 Q8', 'recursion over a tree, where the calls branch in two; the purpose has to be worked out from the values',
      'A binary tree is held in the arrays data, left and right, as shown in Figure 1. A value of -1 shows that there is no node, and the variable root holds the index of the first node. Below is a recursive function.',
      ('a', 'State the value returned by each of the following calls.\nmystery(6)\nmystery(4)\nmystery(1)\nmystery(root)', S(4, 'mystery(6) returns 1', 'mystery(4) returns 2', 'mystery(1) returns 3', 'mystery(root) returns 4')),
      ('b', 'State the purpose of the function.', S(1, 'to find the height of the tree (the number of levels, or the number of nodes on the longest path from the root)')),
      ('c', 'Identify the base case and explain why every sequence of calls must reach it.', S(2, 'the base case is p = -1', 'each call moves down one level of the tree, and every path in the tree ends with a pointer of -1')),
      code=number(['function mystery(p)'] + co[1:]), diagram=tab)

def tt(expr, vs): return [expr(*v) for v in itertools.product((0, 1), repeat=vs)]

def logic(B):
    A = Set(B, 'Boolean logic', 'bl2').add
    assert tt(lambda d, s, p: d & s | d & (1 - s) & p | p & (1 - d), 3) == tt(lambda d, s, p: d & s | p, 3)
    A('Boolean simplification', 1950, '2023 C1 Q3', 'the expression has to be built from words before it can be simplified, and the simplified form then has to be read back',
      'The alarm in a shop uses three inputs. D is 1 when a door is open, S is 1 when the alarm is set and P is 1 when the panic button is pressed. The alarm sounds when at least one of the following is true:\n- a door is open and the alarm is set\n- a door is open, the alarm is not set and the panic button is pressed\n- the doors are closed and the panic button is pressed',
      ('a', 'Write a Boolean expression for when the alarm sounds.', S(2, 'two of the three terms correct', 'D.S + D.NOT(S).P + NOT(D).P')),
      ('b', 'Clearly showing each step, simplify your expression.',
       S(4, '= D.S + P.(D.NOT(S) + NOT(D))  (distributive law)', '= D.S + P.(NOT(D) + NOT(S))  (distributive law and complement)', '= D.S + P.NOT(D.S)  (De Morgan\'s law)', '= D.S + P  (distributive law and complement). Answer: D.S + P', '!A correct final answer by any route earns full marks. With a wrong final answer, award 1 mark for each correct law applied, up to a maximum of 3.')),
      ('c', 'Describe, in words, what your simplified expression means.', S(1, 'the alarm sounds when a door is open while the alarm is set, or whenever the panic button is pressed')))
    assert tt(lambda x, y, z: x & y | x | y & z, 3) == tt(lambda x, y, z: x | y & z, 3) != tt(lambda x, y, z: x & y | y & z, 3)
    A('Boolean simplification', 1860, '2020 C1 Q2', 'finding the mistake in worked lines: it needs each law to be known exactly, not just used',
      'A student has tried to simplify a Boolean expression. The working is shown below.\nX.Y + X + Y.Z\nLine 1:  = X.(Y + 1) + Y.Z\nLine 2:  = X.Y + Y.Z\nLine 3:  = Y.(X + Z)',
      ('a', 'Identify the line that contains the first mistake and explain the mistake.', S(2, 'line 2', 'Y + 1 is 1, not Y')),
      ('b', 'Give the correct simplified expression.', S(1, 'X + Y.Z')),
      ('c', 'Give one set of values of X, Y and Z that shows that the answer on line 3 is not equal to the original expression.', S(1, 'X = 1, Y = 0 and Z = 0 (or 1): the original is 1 but Y.(X + Z) is 0')))
    assert tt(lambda a, b, c: (1 - (a | 1 - b)) & (b | c), 3) == tt(lambda a, b, c: (1 - a) & b, 3)
    A('Boolean simplification', 1880, '2024 C1 Q2', 'a second set of lines to mark, with the commonest De Morgan mistake: the operator is not changed',
      'A student has tried to simplify a Boolean expression. The working is shown below.\nNOT(A + NOT(B)).(B + C)\nLine 1:  = (NOT(A) + B).(B + C)\nLine 2:  = B + NOT(A).C',
      ('a', 'Explain the mistake that the student has made in line 1.', S(2, 'De Morgan\'s law has been used wrongly', 'each term has been negated but the OR has not been changed to AND: it should be NOT(A).B')),
      ('b', 'Clearly showing each step, simplify the original expression correctly.', S(3, '= NOT(A).B.(B + C)  (De Morgan\'s law)', '= NOT(A).(B.(B + C))  (associative law)', '= NOT(A).B  (absorption law). Answer: NOT(A).B', '!A correct final answer by any route earns full marks.')),
      ('c', 'State whether line 2 follows correctly from line 1.', S(1, 'yes: (NOT(A) + B).(B + C) = B + NOT(A).C by the distributive law')))
    assert tt(lambda a, b, c: ((1 - a) | b) & (b | c), 3) == tt(lambda a, b, c: b | (1 - a) & c, 3)
    L, R = tt(lambda a, b, c: a | (b ^ c), 3), tt(lambda a, b, c: (a | b) ^ (a | c), 3)
    diff = [v for v, l, r in zip(itertools.product((0, 1), repeat=3), L, R) if l != r]; assert diff == [(1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)] or diff
    rows = list(itertools.product((0, 1), repeat=3))
    def col(name, f): return 'correct column for %s: %s' % (name, ', '.join(str(f(*v)) for v in rows))
    A('Truth tables', 1870, '2024 C1 Q3', 'a rule that is false: nearly every rule in the bank turns out to be true, so the conclusion was being guessed',
      'Draw a truth table to prove or disprove the following Boolean rule:\nA OR (B XOR C) = (A OR B) XOR (A OR C)',
      scheme=S(6, 'all 8 combinations of A, B and C, taken here in the order 000 to 111', col('B XOR C', lambda a, b, c: b ^ c), col('A OR (B XOR C)', lambda a, b, c: a | (b ^ c)), 'correct columns for A OR B (%s) and A OR C (%s)' % (', '.join(str(a | b) for a, b, c in rows), ', '.join(str(a | c) for a, b, c in rows)), col('(A OR B) XOR (A OR C)', lambda a, b, c: (a | b) ^ (a | c)), 'conclusion: the two final columns are different when %s, so the rule is disproved' % ('A is 1' if all(v[0] for v in diff) and len(diff) == 4 else 'ABC is ' + ', '.join(''.join(map(str, v)) for v in diff))),
      expl='One row in which the two sides are different is enough to disprove a rule. To prove a rule, every row must agree.')
    nand = lambda a, b: 1 - (a & b)
    assert tt(lambda a, b: nand(nand(a, a), nand(b, b)), 2) == [0, 1, 1, 1] and tt(lambda a, b: nand(nand(a, b), nand(a, b)), 2) == [0, 0, 0, 1]
    A('Truth tables', 1830, 'SAM C1 Q2', 'NAND is on the specification but rarely set; the table shows how one gate can build the others',
      'An expression uses only the NAND operator:\nQ = (A NAND A) NAND (B NAND B)',
      ('a', 'Complete a truth table for Q, with columns for A, B, A NAND A, B NAND B and Q. Take the rows in the order 00, 01, 10, 11.', S(3, 'A NAND A: 1, 1, 0, 0', 'B NAND B: 1, 0, 1, 0', 'Q: 0, 1, 1, 1')),
      ('b', 'State the single logical operator that gives the same result as Q.', S(1, 'OR')),
      ('c', 'Write an expression that uses only the NAND operator and gives the same result as A AND B.', S(1, '(A NAND B) NAND (A NAND B)')),
      ('d', 'Suggest why a manufacturer might want to build a circuit from NAND gates alone.', S(1, 'only one type of gate has to be made or stocked, so the circuit is simpler and cheaper to make')))
    lp = [((f, i >= 10), not (f or i >= 10), (not f) and i < 10) for f in (True, False) for i in (3, 10, 12)]; assert all(a == b for _, a, b in lp)
    A('Boolean laws', 1840, 'SAM C1 Q2', 'De Morgan used where a programmer needs it, on the condition of a loop; the bank only used it on letters',
      'A program searches an array of 10 elements. The loop begins with this line:\nwhile NOT(found = TRUE OR i >= 10)',
      ('a', 'Use De Morgan\'s law to rewrite the condition using AND in place of OR. Your condition should not contain the word NOT.', S(3, 'the OR becomes AND', 'found = TRUE becomes found = FALSE', 'i >= 10 becomes i < 10 (not i <= 10)')),
      ('b', 'State whether the loop is carried out again in each of these cases.\n(i) found is FALSE and i is 9\n(ii) found is FALSE and i is 10\n(iii) found is TRUE and i is 4', S(3, '(i) yes', '(ii) no', '(iii) no')),
      ('c', 'A programmer writes while (found = FALSE OR i < 10). Explain what may go wrong when the item is not in the array.', S(2, 'found is always FALSE, so the condition is always true', 'so the loop never ends, or the program fails when i goes past the end of the array')))

def growth(B):
    A = Set(B, 'Complexity and Big O', 'gr2').add
    G, BO = 'Growth rates', 'Big O of a given algorithm'
    sp = lambda n: format(n, ',').replace(',', ' ')
    f, g = lambda n: 2 * n * n + 3 * n, lambda n: 200 * n
    cross = next(n for n in range(1, 1000) if f(n) > g(n)); assert cross == 99
    A(G, 1880, '2021 C1 Q3', 'the better growth rate loses for small n: Big O understood through numbers instead of recited',
      'Two algorithms carry out the same task on n items. Algorithm P carries out 2n² + 3n operations. Algorithm Q carries out 200n operations.',
      ('a', 'State the growth rate for the time performance of each algorithm, using Big O notation.', S(2, 'P: O(n²)', 'Q: O(n)')),
      ('b', 'Calculate the number of operations that each algorithm carries out when n is 20.', S(2, 'P: 2 x 400 + 60 = %s' % sp(f(20)), 'Q: 200 x 20 = %s' % sp(g(20)))),
      ('c', 'Find the smallest value of n for which Q carries out fewer operations than P.', S(2, '2n² + 3n > 200n, so 2n > 197', 'n = %d' % cross)),
      ('d', 'State which algorithm should be used for a program that never has more than 50 items, giving a reason.', S(1, 'P, because it carries out fewer operations for every n up to 98')),
      ('e', 'Explain why Big O notation says that Q is the more efficient algorithm.', S(1, 'Big O describes growth for large n, where n² becomes far bigger than 200n')))
    A(G, 1850, '2022 C1 Q5', 'predicting a time from a growth rate: the examiners want the effect of n explained, and this makes it a calculation',
      'Three programs each take 2 seconds to process 10 000 records. The first has a growth rate of O(n), the second O(n²) and the third O(log n).',
      ('a', 'Estimate the time that each program would take to process 50 000 records. For the third program you may use log₂(10 000) = 13.3 and log₂(50 000) = 15.6.',
       S(4, 'O(n): 5 times as many records, so 5 x 2 = 10 seconds', 'O(n²): 5² = 25 times as long', '25 x 2 = 50 seconds', 'O(log n): 2 x 15.6 / 13.3 = %.1f seconds' % (2 * 15.6 / 13.3))),
      ('b', 'Give one reason why the actual times may be different from these estimates.', S(1, 'the estimate ignores the operations that do not depend on n, or the computer may be running other programs at the time')),
      ('c', 'The company buys a computer that is twice as fast. Explain why this does not solve the problem of the second program.', S(2, 'every time is halved, but the growth rate is still O(n²)', 'so when there are only about 1.4 times as many records, the time is back to what it was')))
    lst = ['set count = 0', 'for i = 1 to n', '    set j = n', '    while (j > 1)', '        set count = count + 1', '        set j = j DIV 2', '    end while', 'next i', 'output count']
    for n in (16, 64, 1000): assert out(lst, {'n': n}) == [n * int(math.log2(n))]
    A(BO, 1970, '2019 C1 Q8', 'a halving loop inside a counting loop gives O(n log n), a growth rate the bank had only named',
      'Below is an algorithm.',
      ('a', 'State the number of times that line 5 is carried out for each value of i when n is 16.', S(1, '4 (when j is 16, 8, 4 and 2)')),
      ('b', 'State the final output when n is 16.', S(1, '16 x 4 = 64')),
      ('c', 'Evaluate the efficiency of the algorithm and, using Big O notation, determine the growth rate for the time performance.',
       S(5, 'the instructions outside the loops are carried out a fixed number of times, O(1)', 'the outer loop is carried out n times', 'j is halved each time, so the inner loop is carried out about log₂ n times', 'the loops are nested, so the numbers are multiplied: n x log₂ n', 'the growth rate is O(n log n)')),
      ('d', 'Name a sorting algorithm that has this growth rate in the average case.', S(1, 'quicksort', '!Accept merge sort.')),
      code=number(lst))
    con = ['set total = 0', 'for i = 0 to n - 1', '    for j = 0 to 6', '        set total = total + sales[i, j]', '    next j', 'next i', 'output total']
    assert out(con, {'sales': [[1] * 7] * 9, 'n': 9}) == [63]
    A(BO, 1900, '2024 C1 Q7', 'nested loops that are not O(n²): the pattern "two loops means n squared" costs marks here',
      'A company has n shops. The algorithm below adds up the sales that each shop made on each of the seven days of a week.',
      ('a', 'A student says: "There are two nested loops, so the growth rate is O(n²)." Explain why the student is wrong.', S(3, 'the outer loop is carried out n times', 'the inner loop is always carried out 7 times, whatever the value of n', 'so line 4 is carried out 7n times, not n x n times')),
      ('b', 'State the growth rate for the time performance, using Big O notation.', S(1, 'O(n)', '!Do not accept O(7n).')),
      ('c', 'Describe a change to the problem that would make the growth rate O(n²).', S(1, 'the number of times that the inner loop is carried out would have to depend on n, for example if every shop were compared with every other shop')),
      code=number(con))
    lin, bi, sort = 500, 10, 10000; k = next(k for k in range(1, 100) if sort + bi * k < lin * k); assert k == 21
    Set(B, 'Searching algorithms', 'se2').add('Algorithm theory', 1890, '2022 C1 Q5', 'is it worth sorting first? The two searches are compared as a decision with numbers',
      'An array holds 1000 values that are not in order. A linear search of the array makes 500 comparisons on average. A binary search makes at most 10 comparisons, but the array must first be sorted, which takes about 10 000 comparisons.',
      ('a', 'Explain where the number 10 comes from.', S(2, 'each comparison halves the number of values that are left', '2¹⁰ = 1024, which is more than 1000')),
      ('b', 'Calculate the total number of comparisons made by each method if the array is searched 5 times.', S(2, 'linear: 5 x 500 = 2500', 'sort and binary: 10 000 + 5 x 10 = 10 050')),
      ('c', 'Calculate the smallest number of searches for which it is better to sort the array first.', S(2, '10 000 + 10k < 500k, so k > 20.4', '%d searches' % k)),
      ('d', 'State one other thing that the programmer should consider before deciding to sort the array.', S(1, 'whether new values will be added often, because the array would have to be kept in order')))

def compression(B):
    A = Set(B, 'Data representation', 'cmp2').add
    C = 'Compression'
    a, b, o = 6, 4.8, 24
    fig = svg_tables([('Table 1', ['Algorithm', 'Compressed size', 'Compression time', 'Decompression time'], [['P', '6 MB', '0.4 seconds', '0.3 seconds'], ['Q', '4.8 MB', '9 seconds', '0.3 seconds']])])
    A(C, 1840, '2023 C1 Q9', 'the four measures named in the specification (ratio, both times and saving) were missing from the bank',
      'A file of 24 MB is compressed with two different algorithms. The results are shown in Table 1.',
      ('a', 'The compression ratio is the size after compression divided by the size before compression. Calculate the compression ratio for each algorithm.', S(2, 'P: 6 / 24 = %.2f' % (a / o), 'Q: 4.8 / 24 = %.2f' % (b / o))),
      ('b', 'Calculate the saving percentage for each algorithm.', S(2, 'P: (24 - 6) / 24 x 100 = %.0f%%' % (100 * (o - a) / o), 'Q: (24 - 4.8) / 24 x 100 = %.0f%%' % (100 * (o - b) / o))),
      ('c', 'For each of the following, state which algorithm is more suitable and justify your answer.\n(i) A film that is compressed once and then downloaded by thousands of customers.\n(ii) A video call.',
       S(4, '(i) Q', 'it is compressed only once, so the time does not matter, but every download is smaller', '(ii) P', 'the picture must be compressed as it is sent, so a delay of 9 seconds is not acceptable')),
      diagram=fig)
    size = 40 * 8; assert (size / 20, size / 4 / 20, size / 200, size / 4 / 200) == (16, 4, 1.6, .4)
    A(C, 1910, '2023 C1 Q9', 'compression is not always worth it: transfer time and compression time have to be put together',
      'A file of 40 MB is to be sent to another computer. It can be compressed to 25% of its size. Compression takes 3 seconds and decompression takes 1 second. Use 1 MB = 8 Mbit.',
      ('a', 'Calculate the time taken to send the file without compression on a link of 20 Mbit/s.', S(2, '40 x 8 = 320 Mbit', '320 / 20 = 16 seconds')),
      ('b', 'Calculate the total time taken if the file is compressed first, sent on the same link and then decompressed.', S(2, '80 / 20 = 4 seconds to send', '3 + 4 + 1 = 8 seconds')),
      ('c', 'The link is replaced by one of 200 Mbit/s. Show that it is now faster to send the file without compression.', S(2, 'without compression: 320 / 200 = 1.6 seconds', 'with compression: 3 + 0.4 + 1 = 4.4 seconds')),
      ('d', 'Give one reason why the company might still compress the file.', S(1, 'it takes less storage space, or it uses less of the bandwidth, so more is left for other users')))
    def enc(s): return [(len(list(g)), k) for k, g in itertools.groupby(s)]
    r1, r2 = 'GGGGGGGGRRRRRRBB', 'GRGBGGRBRGBRGRBB'
    n1, n2 = 2 * len(enc(r1)), 2 * len(enc(r2)); assert (len(r1), len(r2), n1) == (16, 16, 6) and n2 > 16
    A(C, 1820, '2023 C1 Q9', 'the case where run-length encoding makes the file bigger; every example in the bank got smaller',
      'Two rows of an image are stored as characters, using one byte for each pixel.\nRow 1: %s\nRow 2: %s\nRun-length encoding stores each run as two bytes: the length of the run and the character.' % (r1, r2),
      ('a', 'Show the encoded version of row 1 and state its size in bytes.', S(2, ' '.join('%d%s' % x for x in enc(r1)), '%d bytes' % n1)),
      ('b', 'Calculate the size of row 2, in bytes, after it has been encoded.', S(2, 'there are %d runs' % len(enc(r2)), '%d x 2 = %d bytes' % (len(enc(r2)), n2))),
      ('c', 'Explain why the encoding is successful for row 1 but not for row 2.', S(2, 'row 1 has long runs of the same colour, so a few pairs replace many pixels', 'in row 2 most runs are only one pixel long, so one byte is replaced by two')),
      ('d', 'State a type of image for which run-length encoding would be a poor choice.', S(1, 'a photograph, because neighbouring pixels are rarely exactly the same colour')))
    text = 'NEVER SAY NEVER SAY NEVER'; words = text.split(); d = sorted(set(words)); dsize = sum(len(w) + 1 for w in d); tot = dsize + len(words)
    assert (len(text), dsize, tot) == (25, 10, 15)
    A(C, 1850, '2023 C1 Q9', 'dictionary compression worked through with a count of the bytes; the bank only had it as a definition',
      'A dictionary method of compression replaces each word in a text with a number. The dictionary is stored with the text. Each character takes one byte and each number takes one byte. In the dictionary, each word is stored with its number. Spaces do not have to be stored after compression.\nThe text is: %s' % text,
      ('a', 'State the size of the original text in bytes, including the spaces.', S(1, '21 letters + 4 spaces = 25 bytes')),
      ('b', 'Show the dictionary and the compressed text.', S(2, 'dictionary: 1 = NEVER, 2 = SAY (or the other way round)', 'compressed text: 1 2 1 2 1')),
      ('c', 'Calculate the total size after compression.', S(2, 'dictionary: 5 + 1 + 3 + 1 = 10 bytes', '10 + 5 = 15 bytes')),
      ('d', 'Calculate the saving percentage.', S(1, '(25 - 15) / 25 x 100 = 40%')),
      ('e', 'Explain why this method works better on a long book than on a short message.', S(2, 'the words in a book are repeated many more times', 'so the size of the dictionary is small compared with the space that is saved')))
