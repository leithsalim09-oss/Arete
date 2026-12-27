"""Component 1 at grades A and A*, first part, added on 27 December 2026 so that a long run of papers on one topic does not run out
at the top. Programs, testing, algorithms, searching, sorting and graphs. Every listing and every model answer is run here."""
import itertools, math
import pseudo
from more import S, SYN, Set, essay
from runs import out, model, table, sp
from t_race_b1_2 import kit

def register(B):
    procedures(B); testing(B); writing(B); searching(B); sorting(B); graphs(B)

def procedures(B):
    Q = kit(B, 'Procedural programming', 'ra_proc'); PP, PL = 'Procedural programming', 'Parameters, lifetime and scope'
    p = ['declare function limit(x, low, high)', '    if (x < low) then', '        return low', '    end if', '    if (x > high) then', '        return high', '    end if', '    return x', 'end function', 'output limit(15, 0, 10)', 'output limit(limit(-4, 0, 10) + 3, 5, 8)']
    assert out(p) == [10, 5]
    Q(PP, 1760, '2019 C1 Q5', 'three return statements in one function, then a call inside a call', 'The function below is part of a program that controls a motor.',
      ('a', 'State the two values that are output.', 2, '10|5'), ('b', 'Describe the purpose of the function.', 2, 'it returns x if x is between low and high|and it returns the nearer limit if x is outside them'),
      ('c', 'A programmer says that an else is needed after line 3. Explain why the function works without one.', 1, 'the function ends as soon as a value is returned, so line 5 is reached only when x is not less than low'),
      ('d', 'State what is returned by limit(6, 10, 0), and what this shows about the values that are given to the function.', 2, '10|low must not be greater than high, and the function does not check this'), code=p)
    assert out(p[:9] + ['output limit(6, 10, 0)']) == [10]
    Q(PL, 1790, '2022 C1 Q4', 'one short program with every kind of variable, so each term must be placed exactly', 'A program for a car park has a global constant, SPACES, and a global variable, used. The procedure enter has a parameter, reg, and a local variable, message.',
      ('a', 'State which of these four can be used in another procedure, and which cannot.', 2, 'SPACES and used can be used in another procedure|reg and message cannot'),
      ('b', 'Explain why SPACES can safely be global, but why used might cause problems.', 2, 'the value of a constant cannot be changed by any part of the program|used can be changed by any subprogram, so an error in one of them affects all of the others and is hard to find'),
      ('c', 'Describe how enter could be changed so that it does not use the global variable used.', 2, 'pass used to it as a parameter|by reference, or return the new value from a function'),
      ('d', 'Explain why another procedure can also have a local variable called message.', 1, 'each exists only within its own procedure, so they are different variables with their own memory'))
    q = ['declare function total(n)', '    set t = 0', '    for i = 1 to n', '        set t = t + price[i]', '    next i', '    return t', 'end function']
    Q(PP, 1830, '2024 C1 Q3', 'a function made general: the change asked for in real maintenance work', 'The function below returns the total of the first n prices. The array price is global.',
      ('a', 'Explain why this function cannot be used to total an array called wage in the same program.', 1, 'the name of the array price is written in the function'),
      ('b', 'Rewrite lines 1 and 4 so that the function can total any array of numbers.', 2, 'declare function total(list, n)|set t = t + list[i]'),
      ('c', 'Write one statement that uses your function to output the mean of the 12 values in the array wage.', 2, 'output total(wage, 12)|/ 12'),
      ('d', 'Arrays are often passed by reference, even when the function does not change them. Give one advantage and one danger of this.', 2, 'the array is not copied, so time and memory are saved|the function could change the original array by mistake'), code=q)
    a = ['declare function toMinutes(h, m)', '    return h * 60 + m', 'end function', 'declare function gap(h1, m1, h2, m2)', '    set g = toMinutes(h2, m2) - toMinutes(h1, m1)', '    if (g < 0) then', '        set g = g + 24 * 60', '    end if', '    return g', 'end function', 'declare procedure showTime(t)', '    output t DIV 60 , t MOD 60', 'end procedure', 'input h1', 'input m1', 'input h2', 'input m2', 'call showTime(gap(h1, m1, h2, m2))']
    assert out(a, None, [22, 40, 5, 15]) == [(6, 35)] and out(a, None, [9, 5, 17, 0]) == [(7, 55)]
    Q(PP, 1930, '2018 C1 Q10', 'three subprograms that work together, one of which has to deal with midnight', 'The start and end times of a night shift are input as four whole numbers: the start hour, the start minute, the end hour and the end minute. The 24-hour clock is used. A shift may end on the next day, but never lasts 24 hours or more.\nWrite a program, in pseudo-code, that outputs the length of the shift in hours and minutes. Your program must contain at least two functions with parameters, and a main program that calls them.',
      ('', '', 9, 'a function with an hour and a minute as parameters|which returns the number of minutes since midnight|a second function that uses the first one for both times|subtract the start from the end|test for a negative answer|and add 1440 when the shift passes midnight|return the length of the shift|input the four values in the main program and call the function with them in the correct order|output the length as hours, using DIV 60, and minutes, using MOD 60'), expl=model(a))
    h2 = ['declare function isLeap(y)', '    if (y MOD 400 = 0) then', '        return TRUE', '    end if', '    if (y MOD 100 = 0) then', '        return FALSE', '    end if', '    if (y MOD 4 = 0) then', '        return TRUE', '    end if', '    return FALSE', 'end function', 'input first', 'input last', 'set count = 0', 'for y = first to last', '    if (isLeap(y) = TRUE) then', '        output y', '        set count = count + 1', '    end if', 'next y', 'output count']
    assert out(h2, None, [1896, 1912]) == [1896, 1904, 1908, 1912, 4] and out(h2, None, [1999, 2004]) == [2000, 2004, 2]
    Q(PP, 1920, '2018 C1 Q10', 'a Boolean function with a rule that has two exceptions, then a loop that uses it', 'A year is a leap year if it can be divided exactly by 4. However, a year that can be divided exactly by 100 is not a leap year, unless it can also be divided exactly by 400. For example, 2024 and 2000 were leap years, but 1900 was not.',
      ('a', 'Write a function, in pseudo-code, that is given a year and returns TRUE if it is a leap year and FALSE if it is not.', 5, 'a function with the year as a parameter|test y MOD 4|test y MOD 100 as an exception|test y MOD 400 as an exception to that exception|return TRUE or FALSE correctly in every case'),
      ('b', 'Write a main program that inputs two years and uses your function to output every leap year between them, and then the number of leap years.', 4, 'input both years and set a count to 0|loop from the first year to the last, including both|call the function with the loop variable and test its result|output the year and add 1 to the count, and output the count after the loop'), expl=model(h2))

def testing(B):
    Q = kit(B, 'Testing and debugging', 'ra_test'); TD, TT, ER, TE = 'Test data and dry runs', 'Trace tables', 'Errors', 'Testing'
    a = ['input n', 'set a = 0', 'set b = 1', 'while (n > 0)', '    set a = a + (n MOD 2) * b', '    set b = b * 10', '    set n = n DIV 2', 'end while', 'output a']
    g = lambda n: out(a, None, [n])[0]
    assert g(11) == 1011 and g(0) == 0
    rows, n, x, y = [], 11, 0, 1
    while n: x += n % 2 * y; y *= 10; n //= 2; rows.append((x, y, n))
    assert rows == [(1, 10, 5), (11, 100, 2), (11, 1000, 1), (1011, 10000, 0)]
    Q(TT, 1770, '2023 C1 Q5', 'an unseen algorithm traced and then named; the output looks like denary and is not', 'The algorithm below is run and 11 is input.',
      ('a', 'Complete a trace table to show the values of a, b and n at the end of each pass through the loop.', 4, 'pass 1: a = 1, b = 10, n = 5|pass 2: a = 11, b = 100, n = 2|pass 3: a = 11, b = 1000, n = 1|pass 4: a = 1011, b = 10000, n = 0'),
      ('b', 'State the purpose of the algorithm.', 1, 'it outputs the binary form of a denary whole number, using the digits 1 and 0'),
      ('c', 'State the output when 0 is input, and whether it is correct.', 1, '0, which is correct'),
      ('d', 'A computer holds each integer in 32 bits, so the largest value is about 2 billion. Explain what goes wrong when 2000 is input.', 1, '2000 needs 11 binary digits, so a would have to hold a number greater than 10 billion, which causes overflow'), code=a)
    assert len(bin(2000)) - 2 == 11 and g(2000) == 11111010000
    b = ['set count = 0', 'for i = 0 to n - 2', '    if (temp[i] < temp[i + 1]) then', '        set count = count + 1', '    end if', 'next i', 'output count']
    assert out(b, {'temp': [4, 6, 6, 9, 2], 'n': 5}) == [2]
    Q(TD, 1740, '2023 C1 Q5', 'test data chosen by the candidate for four different results, not just normal and boundary', 'The array temp holds n temperatures, in the order in which they were recorded. The algorithm below is run.',
      ('a', 'State the output when temp holds 4, 6, 6, 9, 2 and n is 5.', 1, '2'), ('b', 'State the purpose of the algorithm.', 1, 'it counts the number of times that a temperature is higher than the one before it'),
      ('c', 'Give a set of five temperatures for which the output is 0, and a set of five for which it is as large as possible. State that largest output.', 3, 'any five values that never rise, such as 9, 7, 7, 3, 1|any five values that rise every time, such as 1, 2, 3, 4, 5|4'),
      ('d', 'Explain what would happen if line 2 were changed to for i = 0 to n - 1.', 1, 'in the last pass, temp[n] would be read, which is outside the array (or holds no data)'), code=b)
    Q(ER, 1810, '2022 C1 Q7', 'five faults in a row to be sorted into four kinds, with the stage at which each one is found', 'State the type of error in each of the following, and state when it would be found.',
      ('a', 'A loop is written to run from 1 to 10 but should run from 0 to 9.', 2, 'logical error|by checking the results of the test data, because the program runs'),
      ('b', 'A bracket is missing from an expression.', 2, 'syntax error|when the program is translated'),
      ('c', 'The mean of a class is calculated when nobody is in the class.', 2, 'run-time (execution) error|while the program is running, only when the number of pupils is 0'),
      ('d', 'The value 0.1 is added to a total ten times and the total is not exactly 1.', 2, 'rounding error|when results are compared, because 0.1 cannot be stored exactly in binary'))
    c = ['set best = mark[0]', 'set second = mark[0]', 'for i = 1 to n - 1', '    if (mark[i] > best) then', '        set second = best', '        set best = mark[i]', '    else if (mark[i] > second) then', '        set second = mark[i]', '    end if', 'next i', 'output second']
    f = lambda m: out(c, {'mark': m, 'n': len(m)})[0]
    fx = c[:]; fx[0:2] = ['if (mark[0] > mark[1]) then', '    set best = mark[0]', '    set second = mark[1]', 'else', '    set best = mark[1]', '    set second = mark[0]', 'end if']; fx[7] = 'for i = 2 to n - 1'
    for m in itertools.product(range(4), repeat=4): assert out(fx, {'mark': list(m), 'n': 4})[0] == sorted(m)[-2]
    assert f([9, 7, 5, 3]) == 9 and f([5, 9, 7, 3]) == 7
    Q(TD, 1940, '2023 C1 Q5', 'code that passes the obvious test and fails when the largest value is first; the cause is one line of setting up', 'The array mark holds the marks of n pupils, and n is at least 2. The algorithm below should output the second highest mark. For example, for 5, 9, 7, 3 it should output 7.',
      ('a', 'State the output for 5, 9, 7, 3 and for 9, 7, 5, 3.', 2, '7|9'), ('b', 'Explain why the second of these results is wrong.', 2, 'second is given the first mark, 9, which is also the best mark|no later mark is greater than 9, so second is never changed'),
      ('c', 'State a condition on the data for which this error always appears.', 1, 'the first mark is the (only) highest mark'),
      ('d', 'Rewrite lines 1 to 3 so that the algorithm always works.', 4, 'compare mark[0] with mark[1]|give the larger of them to best and the other to second|when they are the other way round, exchange these two values|start the loop at 2'), code=c, expl=model(fx))
    A = Set(B, 'Testing and debugging', 'ra_test_e').add
    A(TE, 1950, '2024 C1 Q5', 'a banded answer on testing strategy where the usual list of names scores little', 'A company is writing a program that will calculate the dose of a drug for each patient in a hospital. A mistake could cause serious harm.\nDiscuss how the program should be tested before and after it is first used.' + SYN,
      scheme=essay(9, 'Each method of testing is matched to a kind of error that could harm a patient, and the limits of testing are recognised.',
        'white box testing is carried out by the programmers, so that every path through the code is run', 'each module is tested alone, and then the modules are tested together', 'black box testing compares the results with the design, without looking at the code', 'normal, boundary and erroneous data are used, such as a weight of 0 or a child of a few days old', 'doses are worked out by hand by a pharmacist and compared with the results', 'alpha testing is carried out within the company, and beta (or acceptance) testing by hospital staff with realistic patients', 'invented patients should be used, not real people whose care depends on the results', 'the program should be run beside the present method for a time and the results compared', 'testing can show that errors exist but cannot prove that there are none, so a member of staff must still check each dose', 'every fault is recorded and corrected, and all of the tests are repeated after each change', 'faults that are reported after it is first used must be dealt with quickly, and the hospital must be told'))
    d = ['input text', 'set depth = 0', 'set worst = 0', 'for i = 0 to len(text) - 1', '    if (text[i] = "(") then', '        set depth = depth + 1', '    end if', '    if (text[i] = ")") then', '        set depth = depth - 1', '    end if', '    if (depth > worst) then', '        set worst = depth', '    end if', 'next i', 'output worst , depth']
    r = lambda t: out(d, None, [t])[0]
    assert r('(a(b)c)') == (2, 0) and r(')(') == (0, 0) and r('((a)') == (2, 1)
    Q(TD, 1930, '2023 C1 Q5', 'the output for good data is right, and the candidate has to find bad data that the algorithm cannot see', 'The algorithm below examines the brackets in an expression, which is held in text. The first character is text[0].',
      ('a', 'State the output for each of these: (a(b)c) and ((a).', 2, '2, 0|2, 1'), ('b', 'State what each of the two values that are output represents.', 2, 'worst is the greatest number of brackets that are open at the same time|depth is the number of opening brackets minus the number of closing brackets'),
      ('c', 'A student says that the brackets are correct whenever the second value is 0. Give a string of two characters that shows that this is wrong, and explain why.', 2, ')(|the closing bracket comes before the opening one, but the two still cancel out'),
      ('d', 'Describe a change to the algorithm that would find this error.', 2, 'test whether depth is less than 0|inside the loop, after each closing bracket, and output an error'), code=d)

def writing(B):
    Q = kit(B, 'Algorithms', 'ra_algo'); W = 'Writing algorithms'
    a = ['input target', 'set total = 0', 'set weeks = 0', 'while (total < target)', '    set weeks = weeks + 1', '    set total = total + weeks * 2', 'end while', 'output weeks , total']
    assert out(a, None, [50]) == [(7, 56)] and out(a, None, [0]) == [(0, 0)] and out(a, None, [2]) == [(1, 2)]
    Q(W, 1750, '2022 C1 Q3', 'a loop that ends on a total, with the amount changing in each pass', 'Lowri saves money for a bicycle. She saves £2 in the first week, £4 in the second week, £6 in the third week, and so on.\nWrite an algorithm, in pseudo-code, that inputs the price of the bicycle and outputs the number of weeks that she needs to save, and the amount of money that she will then have.',
      ('', '', 7, 'input the price|set the total and the number of weeks to 0 before the loop|a loop that carries on while the total is less than the price|add 1 to the number of weeks|calculate the amount for this week, which is twice the week number|add it to the total|output both values after the loop'), expl=model(a))
    b = ['set count = 0', 'for i = 0 to n - 1', '    set found = FALSE', '    for j = 0 to m - 1', '        if (paid[j] = member[i]) then', '            set found = TRUE', '        end if', '    next j', '    if (found = FALSE) then', '        output member[i]', '        set count = count + 1', '    end if', 'next i', 'output count']
    assert out(b, {'member': [3, 8, 5, 9], 'paid': [9, 3], 'n': 4, 'm': 2}) == [8, 5, 2]
    Q(W, 1870, '2024 C1 Q8', 'two arrays compared with a flag that has to be reset; the item is output only after the inner loop', "A club holds the numbers of its n members in the one-dimensional array member. The numbers of the m members who have paid this year are held in the one-dimensional array paid. Neither array is in order.\nWrite an algorithm, in pseudo-code, that outputs the number of every member who has not paid, and then how many of them there are.",
      ('', '', 8, 'a loop through all n members|a flag that is set to FALSE for each member, inside this loop|an inner loop through the array paid|compare the member number with each element of paid|set the flag to TRUE when they match|test the flag after the inner loop has finished|output the member number if it was not found, and add 1 to a count|output the count at the end'), expl=model(b))
    c = ['input speed', 'input limit', 'set over = speed - limit', 'if (over <= 0) then', '    output "No fine"', 'else', '    set fine = 100', '    set points = 3', '    if (over > 10) then', '        set fine = fine + (over - 10) * 20', '        set points = 4', '    end if', '    if (over > 20) then', '        set points = 6', '    end if', '    if (fine > 1000) then', '        set fine = 1000', '    end if', '    output fine , points', 'end if']
    r = lambda s, l: out(c, None, [s, l])[0]
    assert r(30, 30) == 'No fine' and r(40, 30) == (100, 3) and r(45, 30) == (200, 4) and r(90, 30) == (1000, 6)
    Q(W, 1850, '2022 C1 Q3', 'a price list in words, with a cap at the end that is applied after the other rules', 'In a certain country, the fine for driving too fast depends on how many miles per hour (mph) the driver was over the speed limit.\n- Up to and including 10 mph over the limit: a fine of £100 and 3 points.\n- More than 10 mph over the limit: £100, and a further £20 for each mph above 10, and 4 points.\n- More than 20 mph over the limit: the same fine as above but 6 points.\nNo fine is ever more than £1000.\nWrite an algorithm, in pseudo-code, that inputs a speed and a speed limit, both whole numbers, and outputs the fine and the points, or "No fine" if the driver was not over the limit.',
      ('', '', 8, 'input the speed and the limit|calculate how far the speed is over the limit|output "No fine" if this is 0 or less, and nothing else|a fine of 100 and 3 points for up to and including 10|calculate 100 + (over - 10) * 20 for more than 10|4 points for more than 10, and 6 points for more than 20|reduce a fine of more than 1000 to 1000|output the fine and the points'), expl=model(c))
    dd = ['set longest = 1', 'set start = day[0]', 'set run = 1', 'for i = 1 to n - 1', '    if (day[i] = day[i - 1] + 1) then', '        set run = run + 1', '    else', '        set run = 1', '    end if', '    if (run > longest) then', '        set longest = run', '        set start = day[i] - run + 1', '    end if', 'next i', 'output longest , start']
    assert out(dd, {'day': [2, 3, 7, 8, 9, 10, 15], 'n': 7}) == [(4, 7)] and out(dd, {'day': [5], 'n': 1}) == [(1, 5)]
    Q(W, 1950, '2024 C1 Q8', 'the longest streak with its starting day, worked back from the end of the run', 'A language app gives a prize for the longest streak, which is the largest number of days in a row on which the app was used. The one-dimensional integer array day holds, in ascending order, the n different days of the year on which a user opened the app. For example, for 2, 3, 7, 8, 9, 10, 15 the longest streak lasted for 4 days and started on day 7.\nWrite an algorithm, in pseudo-code, that outputs the length of the longest streak and the day on which it started. If two streaks are equally long, the first should be output. You can assume that n is at least 1.',
      ('', '', 9, 'initialise the current run to 1|and the longest run to 1, with the first day as its start|loop from the second element to the last|test whether day[i] is one more than day[i - 1]|add 1 to the current run when it is|set the current run back to 1 when it is not|compare the current run with the longest, using > so that the first is kept|store the new longest run and its starting day, worked out from day[i] and the length|output both values after the loop, with a streak at the end of the array counted'), expl=model(dd))
    e = ['set total = 0', 'for i = len(num) - 1 to 0 step -1', '    set d = num[i]', '    if ((len(num) - 1 - i) MOD 2 = 1) then', '        set d = d * 2', '        if (d > 9) then', '            set d = d - 9', '        end if', '    end if', '    set total = total + d', 'next i', 'if (total MOD 10 = 0) then', '    output "Valid"', 'else', '    output "Not valid"', 'end if']
    e = [x.replace('len(num)', 'n') for x in e]
    v = lambda s: out(e, {'num': [int(k) for k in s], 'n': len(s)})[0]
    assert v('79927398713') == 'Valid' and v('79927398710') == 'Not valid'
    val = [k for k in range(5270, 5280) if v(str(k)) == 'Valid']; assert len(val) == 1
    good = val[0]
    ds = [int(k) for k in str(good)]; dbl = lambda z: z * 2 - 9 if z * 2 > 9 else z * 2
    tot = ds[3] + dbl(ds[2]) + ds[1] + dbl(ds[0]); assert tot % 10 == 0
    Q(W, 1960, '2018 C1 Q10', 'the check that real bank cards use, which works from the right-hand end and changes every second digit', 'The number on a bank card is checked as follows. Starting from the last digit and working to the left, every second digit is doubled. If the answer has two digits, 9 is subtracted from it. All of the digits, changed and unchanged, are then added together. The number is valid if the total can be divided exactly by 10.',
      ('a', 'Show that the four-digit number %d is valid.' % good, 2, 'the changed digits are %d (from %d) and %d (from %d)|%d + %d + %d + %d = %d, which can be divided exactly by 10' % (dbl(ds[2]), ds[2], dbl(ds[0]), ds[0], ds[3], dbl(ds[2]), ds[1], dbl(ds[0]), tot)),
      ('b', 'The n digits of a card number are held in the one-dimensional integer array num, from index 0 to index n - 1. Write an algorithm, in pseudo-code, that outputs "Valid" or "Not valid".', 7, 'set a total to 0|loop from the last digit to the first (or an equivalent method)|identify every second digit from the right, starting with the one next to the last|double it|subtract 9 when the result is more than 9|add each digit to the total|test total MOD 10 = 0 after the loop and output the correct message'), expl=model(e))
    f = ['set level = 0', 'set worst = 0', 'for h = 0 to 23', '    set level = level + rain[h]', '    if (level < drain) then', '        set level = 0', '    else', '        set level = level - drain', '    end if', '    if (level > worst) then', '        set worst = level', '        set when = h', '    end if', 'next h', 'if (worst = 0) then', '    output "No flood"', 'else', '    output worst , when', 'end if']
    assert out(f, {'rain': [0, 5, 9, 2] + [0] * 20, 'drain': 4}) == [(6, 2)] and out(f, {'rain': [3] * 24, 'drain': 4}) == ['No flood']
    Q(W, 1970, '2018 C1 Q10', 'a level that is carried from hour to hour and may not go below 0: the state has to be modelled', 'Rain falls on a road and runs into a drain. The one-dimensional real array rain holds the number of litres that fall in each hour of one day, from rain[0] to rain[23]. The drain can remove up to a certain number of litres each hour, which is held in the variable drain. Water that is not removed stays on the road and is added to the rain of the next hour. The road is dry at the start of the day.\nWrite an algorithm, in pseudo-code, that outputs the greatest amount of water on the road at the end of any hour and the hour in which this happened, or "No flood" if there was never any water left on the road.',
      ('', '', 9, 'set the amount of water and the greatest amount to 0|loop through all 24 hours|add the rain for the hour to the water that is already there|subtract the amount that the drain can remove|make sure that the amount never goes below 0|compare the amount with the greatest so far, inside the loop|store the new greatest amount and the hour|test after the loop whether there was ever any water|output the greatest amount and its hour, or "No flood"'), expl=model(f))

def searching(B):
    Q = kit(B, 'Searching algorithms', 'ra_srch'); W, TR, TH = 'Writing algorithms', 'Search traces', 'Algorithm theory'
    a = ['set found = FALSE', 'set i = 0', 'while (i < n AND found = FALSE)', '    if (list[i] = target) then', '        set found = TRUE', '    else if (list[i] > target) then', '        set i = n', '    else', '        set i = i + 1', '    end if', 'end while', 'output found']
    L = [4, 9, 13, 20, 28, 35]
    for t in range(40): assert out(a, {'list': L, 'n': 6, 'target': t}) == [t in L]
    Q(TH, 1770, '2020 C1 Q10', 'a linear search that uses the order of the data, compared with the normal one', 'The array list holds 4, 9, 13, 20, 28, 35 in ascending order. The algorithm below searches for the value in target.',
      ('a', 'State the number of elements that are compared with the target in line 4 when the target is 13, and when the target is 15.', 2, '3|4'), ('b', 'Explain the purpose of line 7.', 2, 'every later value is even greater, so the target cannot be in the array|setting i to n makes the loop stop'),
      ('c', 'State a value for which this search takes as long as a normal linear search.', 1, 'any value that is 35 or more'), ('d', 'State the growth rate for the time performance in the worst case, using Big O notation, and name a search that would be faster.', 2, 'O(n)|binary search'), code=a)
    Q(W, 1840, '2020 C1 Q10', 'the search of the paper used for a purpose: a record is found, then changed and a warning given', "A shop holds its stock in two one-dimensional arrays, each with n elements. The array id holds the code of each product and the array amount holds the number in stock. The arrays are not in order. The product in id[i] has the amount in amount[i].\nWrite an algorithm, in pseudo-code, that inputs the code of a product that has been sold and the number sold. It should take the number sold away from the amount in stock. It should output \"Order more\" if fewer than 10 are left, and \"Not found\" if there is no product with this code.",
      ('', '', 8, 'input the code and the number sold|a loop through the array id that stops when the code is found or the array ends|compare each code with the one that was input|store the position (or set a flag) when it is found|subtract the number sold from the element of amount with the same index|test whether the new amount is less than 10|and output "Order more" only in this case|output "Not found" once, after the whole array has been searched'),
      expl=model(U := ['input code', 'input sold', 'set place = -1', 'set i = 0', 'while (i < n AND place = -1)', '    if (id[i] = code) then', '        set place = i', '    end if', '    set i = i + 1', 'end while', 'if (place = -1) then', '    output "Not found"', 'else', '    set amount[place] = amount[place] - sold', '    if (amount[place] < 10) then', '        output "Order more"', '    end if', 'end if']))
    e = {'id': ['A1', 'B7', 'C3'], 'amount': [20, 12, 40], 'n': 3}
    assert out(U, dict(e), ['B7', 5]) == ['Order more'] and e['amount'][1] == 7 and out(U, dict(e), ['Z', 5]) == ['Not found'] and out(U, dict(e), ['C3', 1]) == []
    assert math.ceil(math.log2(10001)) == 14
    Q(TH, 1820, '2023 C1 Q10', 'an unseen search in words, counted for one size of list and compared with the two in the specification', 'An array holds 10 000 numbers in ascending order. A program finds a number as follows. It examines every 100th element until it reaches one that is greater than the target. It then goes back to the last element that it examined and searches from there, one element at a time.',
      ('a', 'State approximately the greatest number of elements that are examined in each of the two stages, and in total.', 2, 'about 100 in each stage|about 200 in total'),
      ('b', 'State the greatest number of elements that are examined by a linear search and by a binary search of the same array.', 2, 'linear search: 10 000|binary search: 14'),
      ('c', 'Explain why the method would not work if the array were not in order.', 1, 'an element that is greater than the target would not show that the target comes before it'),
      ('d', 'The numbers are held on a magnetic tape, on which it is slow to move backwards. Suggest why this method might be better than a binary search.', 1, 'it moves forwards nearly all of the time and goes back only once, but a binary search jumps backwards and forwards'))
    g = ['set low = 0', 'set high = n - 1', 'while (low < high)', '    set mid = (low + high) DIV 2', '    if (list[mid] < list[mid + 1]) then', '        set low = mid + 1', '    else', '        set high = mid', '    end if', 'end while', 'output list[low]']
    H = [3, 8, 14, 21, 25, 19, 6]
    assert out(g, {'list': H, 'n': 7}) == [25]
    tr, lo, hi = [], 0, 6
    while lo < hi:
        m = (lo + hi) // 2
        if H[m] < H[m + 1]: lo = m + 1
        else: hi = m
        tr.append((m, lo, hi))
    assert tr == [(3, 4, 6), (5, 4, 5), (4, 4, 4)]
    Q(TR, 1950, '2017 C1 Q7', 'halving used on data that are not sorted: a slope decides which half to keep', 'The one-dimensional array list holds 3, 8, 14, 21, 25, 19, 6 and n is 7. The algorithm below is run.',
      ('a', 'Complete a trace to show the values of mid, low and high at the end of each pass through the loop.', 3, 'pass 1: mid = 3, low = 4, high = 6|pass 2: mid = 5, low = 4, high = 5|pass 3: mid = 4, low = 4, high = 4'),
      ('b', 'State the output and the purpose of the algorithm.', 2, '25|it finds the largest value in a list that rises and then falls'),
      ('c', 'Explain why line 6 sets low to mid + 1, but line 8 sets high to mid and not to mid - 1.', 2, 'when list[mid] is less than the next value, it cannot be the largest, so it can be left out|otherwise list[mid] could itself be the largest, so it must be kept'),
      ('d', 'State the growth rate for the time performance, using Big O notation, giving a reason.', 2, 'O(log n)|the part of the array that is being searched is halved in each pass'), code=g)
    j = ['input target', 'set found = FALSE', 'for r = 0 to m - 1', '    set low = 0', '    set high = n - 1', '    while (low <= high AND found = FALSE)', '        set mid = (low + high) DIV 2', '        if (grid[r, mid] = target) then', '            set found = TRUE', '            output r , mid', '        else if (grid[r, mid] < target) then', '            set low = mid + 1', '        else', '            set high = mid - 1', '        end if', '    end while', 'next r', 'if (found = FALSE) then', '    output "Not found"', 'end if']
    G = [[5, 9, 30], [1, 2, 3], [7, 40, 60]]
    for t in range(62):
        w = [(r, c) for r in range(3) for c in range(3) if G[r][c] == t]
        assert out(j, {'grid': G, 'm': 3, 'n': 3}, [t]) == (w or ['Not found'])
    Q(W, 1960, '2020 C1 Q10', 'the 9 mark binary search placed inside a loop over rows, with one result for the whole table', "A two-dimensional integer array called grid has m rows and n columns. The values in each row are in ascending order, but there is no order from one row to the next. All of the values are different.\nWrite an algorithm, in pseudo-code, that inputs a value and outputs the row and the column in which it is found, or \"Not found\". A binary search must be used within each row.",
      ('', '', 9, 'input the value and set a flag to FALSE|loop through the rows|set low and high to the two ends inside this loop, so that they are reset for each row|a loop that continues while low <= high and the value has not been found|calculate mid as (low + high) DIV 2|compare grid[r, mid] with the value, using both indexes|output the row and the column and set the flag when they are equal|move low to mid + 1 or high to mid - 1 correctly|output "Not found" only once, after all of the rows'), expl=model(j))

def sorting(B):
    Q = kit(B, 'Sorting algorithms', 'ra_sort'); W, TR, TH = 'Writing algorithms', 'Sort traces', 'Algorithm theory'
    Q(TR, 1750, '2017 C1 Q10', 'an insertion sort shown pass by pass, then its best and worst cases on the same data', 'An insertion sort is used to put the list 7, 2, 9, 4, 5 into ascending order. The first item is taken as already sorted.',
      ('a', 'Show the list after each pass.', 4, 'after pass 1: 2, 7, 9, 4, 5|after pass 2: 2, 7, 9, 4, 5 (no change)|after pass 3: 2, 4, 7, 9, 5|after pass 4: 2, 4, 5, 7, 9'),
      ('b', 'Write the same five numbers in an order for which the insertion sort would move the most items, and state the number of moves past a larger item.', 2, '9, 7, 5, 4, 2|10'), ('c', 'State one kind of list for which an insertion sort is very fast.', 1, 'a list that is already in order, or nearly in order'))
    L = [7, 2, 9, 4, 5]; st = []
    for i in range(1, 5):
        k = L.pop(i); p = i
        while p and L[p - 1] > k: p -= 1
        L.insert(p, k); st.append(L[:])
    assert st == [[2, 7, 9, 4, 5], [2, 7, 9, 4, 5], [2, 4, 7, 9, 5], [2, 4, 5, 7, 9]]
    Q(TH, 1800, '2023 C1 Q10', 'O(n squared) and O(n log n) turned into minutes; the numbers make the choice', 'On a certain computer, a bubble sort takes 2 seconds to sort 10 000 items. A merge sort takes 0.1 seconds for the same items.',
      ('a', 'Estimate the time that the bubble sort would take to sort 100 000 items. Show your reasoning.', 2, '10 times as many items take 10 x 10 = 100 times as long, because it is O(n^2)|200 seconds'),
      ('b', 'Explain why the merge sort would take only a little more than 1 second for 100 000 items.', 2, 'its growth rate is O(n log n)|so the time is about 10 times as long, multiplied by the small growth in log n'),
      ('c', 'Give two reasons why a programmer might still choose the bubble sort for a list of 20 items.', 2, 'the difference in time is too small to notice|it is short and easy to write and test, and it needs no extra array'),
      ('d', 'State the growth rate of the extra memory used by the merge sort.', 1, 'O(n)'))
    a = ['set i = left', 'for j = left to right - 1', '    if (list[j] < list[right]) then', '        set temp = list[i]', '        set list[i] = list[j]', '        set list[j] = temp', '        set i = i + 1', '    end if', 'next j', 'set temp = list[i]', 'set list[i] = list[right]', 'set list[right] = temp']
    X = [8, 3, 9, 1, 6, 5]; pseudo.run(a, {'list': X, 'left': 0, 'right': 5}); assert X == [3, 1, 5, 8, 6, 9]
    steps, Y, i = [], [8, 3, 9, 1, 6, 5], 0
    for j in range(5):
        if Y[j] < 5: Y[i], Y[j] = Y[j], Y[i]; i += 1; steps.append((j, Y[:]))
    assert steps == [(1, [3, 8, 9, 1, 6, 5]), (3, [3, 1, 9, 8, 6, 5])]
    Q(TR, 1870, '2021 C1 Q9', 'the dividing step of a quicksort read from code: the listing is given in papers, the trace is new', 'The algorithm below carries out one stage of a quicksort. The array list holds 8, 3, 9, 1, 6, 5, left is 0 and right is 5.',
      ('a', 'State the value that is used as the pivot.', 1, '5'), ('b', 'Show the contents of the array each time that two items have been exchanged in lines 4 to 6.', 2, '3, 8, 9, 1, 6, 5|3, 1, 9, 8, 6, 5'),
      ('c', 'Show the contents of the array at the end.', 1, '3, 1, 5, 8, 6, 9'), ('d', 'Describe what is always true of the item in list[i] at the end.', 2, 'it is in its final position|every item to its left is smaller and no item to its right is smaller'),
      ('e', 'State what must be done next to finish the sort.', 1, 'the same algorithm is used on the part to the left of the pivot and on the part to the right (recursively)'), code=a)
    b = ['for i = 1 to n - 1', '    set name = team[i]', '    set p = points[i]', '    set j = i - 1', '    while (j >= 0 AND points[j] < p)', '        set team[j + 1] = team[j]', '        set points[j + 1] = points[j]', '        set j = j - 1', '    end while', '    set team[j + 1] = name', '    set points[j + 1] = p', 'next i', 'for i = 0 to 2', '    output team[i] , points[i]', 'next i']
    assert out(b, {'team': list('ABCDE'), 'points': [4, 9, 6, 9, 1], 'n': 5}) == [('B', 9), ('D', 9), ('C', 6)]
    Q(W, 1960, '2017 C1 Q10', 'the learnt sort with a second array that must move with the first, in descending order', 'The names of n football teams are held in the one-dimensional array team, and their points in the one-dimensional array points. The team in team[i] has the points in points[i]. The arrays are not in order, and n is at least 3.\nWrite an algorithm, in pseudo-code, that uses an insertion sort or a bubble sort to put the teams in order, with the most points first. The algorithm should then output the names and the points of the first three teams.',
      ('', '', 9, 'an outer loop with the correct number of passes|an inner loop with correct limits that do not go outside the array|compare elements of points, not of team|use the comparison that puts the most points first|move or exchange the elements of points|move or exchange the elements of team in the same way, so that they stay together|use a temporary variable (or variables) correctly|all of the data are in order when the loops end|output the names and points of the first three teams after the sort'), expl=model(b))
    c = ['set a = 0', 'set b = n - 1', 'while (a < b)', '    if (bit[a] = 0) then', '        set a = a + 1', '    else if (bit[b] = 1) then', '        set b = b - 1', '    else', '        set bit[a] = 0', '        set bit[b] = 1', '        set a = a + 1', '        set b = b - 1', '    end if', 'end while']
    for t in itertools.product((0, 1), repeat=6):
        z = list(t); pseudo.run(c, {'bit': z, 'n': 6}); assert z == sorted(t)
    Q(W, 1950, '2023 C1 Q10', 'a sort for data with only two values: the learnt sorts work, but credit is given for one pass', 'The one-dimensional array bit has n elements. Each element holds 0 or 1. The array has to be sorted so that every 0 comes before every 1.',
      ('a', 'Write an algorithm, in pseudo-code, that sorts the array by passing through the data no more than twice. A second array must not be used.', 7, 'a method that uses the fact that there are only two values, such as counting the zeros or using a pointer at each end|initialise the count or the two pointers|a single loop through the data with the correct limits|test each element for 0 (or 1)|update the count or move the correct pointer|write the values back in the correct positions|works when all of the elements are the same'),
      ('b', 'State the growth rate for the time performance of your algorithm, and compare it with that of a quicksort.', 2, 'O(n), because each element is examined a fixed number of times|a quicksort is O(n log n) on average, so it is slower for large values of n'), expl=model(c, '\nAnother method counts the zeros in one pass and writes the zeros and then the ones in a second pass.'))

def graphs(B):
    Q = kit(B, 'Graph and path algorithms', 'ra_grph'); G, SP = 'Graphs', 'Shortest path'
    m = [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]
    a = ['for r = 0 to n - 1', '    set d = 0', '    for c = 0 to n - 1', '        set d = d + link[r, c]', '    next c', '    output r , d', 'next r']
    assert out(a, {'link': m, 'n': 4}) == [(0, 2), (1, 2), (2, 3), (3, 1)]
    Q(G, 1760, '2024 C1 Q9', 'an algorithm that reads the array of a graph; the meaning of a row total has to be seen', 'Figure 1 shows a two-dimensional array called link. It holds 1 if there is a cable between two computers and 0 if there is not. The computers are numbered from 0 and n is 4. The algorithm below is run.',
      ('a', 'State the four lines of output.', 2, '0 2 and 1 2|2 3 and 3 1'), ('b', 'State what the second value in each line represents.', 1, 'the number of cables that are joined to the computer'),
      ('c', 'Explain why the total of these values is always an even number.', 2, 'each cable joins two computers|so it is counted twice'), ('d', 'State which computer would cause the most harm if it failed, giving a reason.', 2, 'computer 2|computer 3 could no longer reach any other computer'),
      code=a, diagram=table([''] + [str(i) for i in range(4)], [[i] + r for i, r in enumerate(m)], 'Figure 1'))
    def dj(E, s):
        N = sorted({x for e in E for x in e[:2]}); D = {x: 1e9 for x in N}; D[s] = 0; done = []; order = []
        while len(done) < len(N):
            u = min((x for x in N if x not in done), key=lambda x: D[x]); done.append(u); order.append((u, D[u]))
            for x, y, w in E:
                for p, q in ((x, y), (y, x)):
                    if p == u and D[u] + w < D[q]: D[q] = D[u] + w
        return D, order
    E1 = [('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5), ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2)]
    D, o = dj(E1, 'A'); assert o == [('A', 0), ('C', 2), ('B', 3), ('D', 8), ('E', 10)]
    Q(SP, 1840, '2024 C1 Q9', 'a full run of the shortest path method from a list of roads, with the improvements shown', 'The roads between five villages have these lengths, in kilometres: A to B 4, A to C 2, B to C 1, B to D 5, C to D 8, C to E 10, D to E 2. All of the roads can be used in both directions. A shortest path algorithm starts at A.',
      ('a', 'State the order in which the algorithm visits the five villages, with the final distance of each one from A.', 3, 'A 0, C 2|then B 3|then D 8, E 10'), ('b', 'The distance held for B changes while the algorithm runs. State its first and last values, and explain the change.', 2, 'it changes from 4 to 3|the route through C (2 + 1) is shorter than the direct road'),
      ('c', 'State the shortest route from A to E.', 1, 'A, C, B, D, E'), ('d', 'The road from D to E is closed. State the new shortest route from A to E and its length.', 1, 'A, C, E, which is 12 km long'))
    assert dj(E1[:-1], 'A')[0]['E'] == 12
    Q(SP, 1800, '2018 C1 Q6', 'the same graph with three meanings for the numbers: the choice of data decides the route', 'A route-finding app holds a graph of the roads in a city. Each road has three values: its length, the time it takes to drive along it and its toll.',
      ('a', 'Explain why the app can use the same algorithm to find the shortest, the quickest and the cheapest route.', 2, 'the algorithm only adds the values on the edges and compares totals|so a different one of the three values is used as the weight each time'),
      ('b', 'The time for each road changes during the day. Explain what the app must do.', 2, 'collect new times from traffic data and store them as the new weights|run the algorithm again from the present position of the car'),
      ('c', 'Some streets are one-way. Explain how this can be stored in a two-dimensional array.', 2, 'the row is the start and the column is the end of a road|so a value is stored in one direction only, and the element for the other direction shows that there is no road'),
      ('d', 'State one item of personal data that the app collects.', 1, 'the position of the user, or the places that the user has visited'))
    b = ['set best = -1', 'for k = 0 to n - 1', '    if (cost[a, k] > 0 AND cost[k, b] > 0) then', '        set t = cost[a, k] + cost[k, b]', '        if (best = -1 OR t < best) then', '            set best = t', '            set via = k', '        end if', '    end if', 'next k', 'if (cost[a, b] > 0 AND (best = -1 OR cost[a, b] <= best)) then', '    output "Direct" , cost[a, b]', 'else if (best > 0) then', '    output via , best', 'else', '    output "No route"', 'end if']
    C = [[0, 90, 30, 0, 0], [90, 0, 40, 25, 0], [30, 40, 0, 0, 0], [0, 25, 0, 0, 0], [0, 0, 0, 0, 0]]
    r = lambda x, y: out(b, {'cost': C, 'n': 5, 'a': x, 'b': y})[0]
    assert r(0, 1) == (2, 70) and r(1, 3) == ('Direct', 25) and r(0, 4) == 'No route' and r(0, 3) == (1, 115)
    Q(SP, 1960, '2024 C1 Q9', 'an algorithm over the array of a graph for a limited kind of route: every place has to be tried as the middle', 'The two-dimensional integer array cost holds the price of a direct flight between n airports, which are numbered from 0. The element cost[a, b] holds the price from airport a to airport b, or 0 if there is no direct flight.\nThe variables a and b hold the numbers of two different airports. Write an algorithm, in pseudo-code, that finds the cheapest way to fly from a to b with no more than one change. It should output the price and either the word "Direct" or the number of the airport in which the passenger changes. It should output "No route" if the journey cannot be made in this way.',
      ('', '', 9, 'consider the direct flight, and only if its price is not 0|loop through all n airports as the place in which to change|test that there is a flight from a to this airport|and that there is a flight from it to b|add the two prices|compare the total with the cheapest so far, with the first one accepted correctly|store the new cheapest price and the airport|output "Direct" or the number of the airport, with the price, after the loop|output "No route" when neither kind of route was found'), expl=model(b))
    c = ['set seen[start] = TRUE', 'set changed = TRUE', 'while (changed = TRUE)', '    set changed = FALSE', '    for r = 0 to n - 1', '        for c = 0 to n - 1', '            if (seen[r] = TRUE AND link[r, c] = 1 AND seen[c] = FALSE) then', '                set seen[c] = TRUE', '                set changed = TRUE', '            end if', '        next c', '    next r', 'end while', 'set count = 0', 'for r = 0 to n - 1', '    if (seen[r] = FALSE) then', '        set count = count + 1', '    end if', 'next r', 'output count']
    K = [[0, 0, 0, 1, 0, 0], [0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 0, 0], [1, 0, 0, 0, 1, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0]]
    F = lambda s: [False] * 6
    assert out(c, {'link': K, 'n': 6, 'seen': [False] * 6, 'start': 0}) == [3]
    Q(G, 1970, '2024 C1 Q9', 'an unseen spreading algorithm: its loop condition, its result and its cost are all argued from the code', 'Six computers are numbered from 0 to 5. The two-dimensional array link holds 1 where two computers are joined by a cable. The only cables are 0 to 3, 3 to 4, and 1 to 2, and each is stored in both directions. The array seen holds FALSE in every element. The variable start is 0 and n is 6. The algorithm below is run.',
      ('a', 'List the computers for which seen holds TRUE at the end, and state the output.', 2, '0, 3 and 4|3'), ('b', 'State the purpose of the algorithm.', 2, 'it finds the computers that can be reached from the start, by any number of cables|and outputs the number that cannot be reached'),
      ('c', 'Explain why the while loop always ends.', 2, 'it repeats only if at least one more computer was marked in the last pass|and there are only n computers to mark'),
      ('d', 'State the greatest number of times that the two inner loops could be repeated for n computers, and hence the growth rate of the algorithm in the worst case.', 2, 'about n passes of the while loop, each testing n x n elements|O(n^3)'), code=c)
