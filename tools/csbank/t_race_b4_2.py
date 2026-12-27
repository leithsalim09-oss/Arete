"""Component 1 at grade B, last part, added on 27 December 2026: a second round for the topics that still ran out first when the paper
picker was asked for several 40 mark papers in a row. Kinds the bank did not have. Every listing is run here."""
import itertools
import pseudo
from more import S
from runs import out, model, table, sp
from t_race_b1_2 import kit

def register(B):
    procedures(B); testing(B); searching(B); sorting(B); bigo(B); structures(B); lists(B); boolean(B)

def procedures(B):
    Q = kit(B, 'Procedural programming', 'rc_proc'); PP, PL = 'Procedural programming', 'Parameters, lifetime and scope'
    a = ['declare function larger(a, b)', '    if (a > b) then', '        return a', '    else', '        return b', '    end if', 'end function', 'output larger(6, 11)', 'output larger(8, 8)', 'output larger(3, 2) * 10']
    assert out(a) == [11, 8, 30]
    Q(PP, 1590, '2019 C1 Q5', 'a function with a decision, read with three calls', 'The program below contains a function called larger.', ('a', 'State the three values that are output.', 3, '11|8|30'), ('b', 'Write a statement that stores the larger of x and y in the variable top.', 1, 'set top = larger(x, y)'),
      ('c', 'State why larger is a function and not a procedure.', 1, 'it returns a value'), code=a)
    b = ['declare procedure line(n)', '    for i = 1 to n', '        output "*"', '    next i', 'end procedure', 'call line(3)', 'call line(2)']
    assert len(out(b)) == 5
    Q(PP, 1580, '2024 C1 Q3', 'a procedure called twice; the flow of control is followed line by line', 'The program below contains a procedure called line.', ('a', 'State the number of stars that are output in total.', 1, '5'), ('b', 'State the line that is carried out first when the program is run.', 1, 'line 6 (lines 1 to 5 only define the procedure)'),
      ('c', 'State the value of n during each call.', 2, '3 in the first call|2 in the second call'), ('d', 'Write a statement that outputs ten stars.', 1, 'call line(10)'), code=b)
    Q(PL, 1610, '2022 C1 Q4', 'the four terms of this topic matched to plain descriptions', 'State the term that is being described in each case.', ('a', 'A variable that can be used in every part of a program.', 1, 'global variable'), ('b', 'A variable that exists only while a subprogram is running.', 1, 'local variable'),
      ('c', 'A value that is passed to a subprogram when it is called.', 1, 'parameter (accept argument)'), ('d', 'The part of a program in which a variable can be used.', 1, 'scope'), ('e', 'A named value that cannot change while the program runs.', 1, 'constant'))
    c = ['declare function price(kind)', '    if (kind = "child") then', '        return 4', '    end if', '    if (kind = "adult") then', '        return 9', '    end if', '    return 0', 'end function', 'output 2 * price("adult") + 3 * price("child")', 'output price("dog")']
    assert out(c) == [30, 0]
    Q(PP, 1640, '2018 C1 Q10', 'a function that hides a price list; the change asked for shows why it helps', 'A zoo uses the function below in several of its programs.', ('a', 'State the two values that are output.', 2, '30|0'), ('b', 'The price for a child rises to £5. State the one change that is needed.', 1, 'line 3 becomes return 5'),
      ('c', 'Explain why this is better than writing the prices in every part of the program.', 1, 'the price is stored in only one place, so no copy can be forgotten'), ('d', 'Write the lines that must be added so that the price for a student is £6.', 2, 'if (kind = "student") then|return 6, and end if'), code=c)
    Q(PL, 1630, '2022 C1 Q4', 'by value or by reference decided from what the subprogram has to do', 'State whether each parameter should be passed by value or by reference, and give a reason.', ('a', 'A procedure that outputs a name in capital letters on a badge.', 2, 'by value|the original name does not have to be changed'),
      ('b', 'A procedure that adds 1 to a score that belongs to the main program.', 2, 'by reference|the change must be made to the original variable'), ('c', 'A procedure that sorts a very large array.', 2, 'by reference|the original array must be sorted, and copying it would waste memory'))
    Q(PP, 1660, '2021 C1 Q12', 'a problem split into modules by the candidate, one mark for each sensible part', 'A program for a vending machine shows the list of drinks, takes the money, checks that enough has been paid, gives the drink and gives the change.',
      ('a', 'State three subprograms that the program could contain, giving the data that is passed to each one.', 3, 'for example, showDrinks with the list of drinks|checkPayment with the price and the amount paid|giveChange with the price and the amount paid'),
      ('b', 'State which of your subprograms should be a function, and what it should return.', 2, 'for example, checkPayment|it returns TRUE if enough has been paid and FALSE if not'), ('c', 'State one advantage of dividing the program in this way if three programmers are working on it.', 1, 'each programmer can write and test a different subprogram at the same time'))

def testing(B):
    Q = kit(B, 'Testing and debugging', 'rc_test'); TD, TT, ER, TE = 'Test data and dry runs', 'Trace tables', 'Errors', 'Testing'
    Q(TD, 1580, '2024 C1 Q5', 'the three kinds of test data for a range, with the result expected each time', 'A form accepts a whole number from 1 to 12 for a month.', ('a', 'Give one item of normal data, two items of boundary data that should be accepted and one item of erroneous data.', 4, 'any whole number from 2 to 11|1|12|for example, 0, 13, -4 or "June"'),
      ('b', 'State what the program should do when erroneous data are entered.', 1, 'reject the data and show a message that asks for them again'))
    a = ['set t = 0', 'set n = 5', 'while (n > 0)', '    set t = t + n', '    set n = n - 2', 'end while', 'output t']
    assert out(a) == [9]
    Q(TT, 1600, '2023 C1 Q5', 'a loop that steps down in twos: a short table and the output', 'The algorithm below is run.', ('a', 'Complete a trace table to show the values of t and n at the end of each pass through the loop.', 3, 't = 5, n = 3|t = 8, n = 1|t = 9, n = -1'), ('b', 'State the output.', 1, '9'),
      ('c', 'State the output if line 2 is changed to set n = 0.', 1, '0'), code=a)
    b = ['input age', 'if (age > 18) then', '    output "You can vote"', 'else', '    output "You cannot vote yet"', 'end if']
    assert out(b, None, [18]) == ['You cannot vote yet']
    Q(ER, 1590, '2022 C1 Q7', 'one wrong sign that only the boundary value shows', 'People can vote from the age of 18. The algorithm below should tell a user whether they can vote, but it contains an error.', ('a', 'State the output for each of the ages 17, 18 and 19.', 3, '17: You cannot vote yet|18: You cannot vote yet|19: You can vote'),
      ('b', 'State which of the three outputs is wrong, and write the corrected line.', 2, 'the output for 18|if (age >= 18) then'), ('c', 'State the type of error that this is.', 1, 'a logical error'), code=b)
    Q(TE, 1610, '2024 C1 Q5', 'who tests, when and with what: one line each', 'A company is about to finish a new game for mobile phones.', ('a', 'State who carries out alpha testing and where it takes place.', 1, 'the staff of the company, at the company'), ('b', 'State who carries out beta testing and where it takes place.', 1, 'a number of real users, on their own phones'),
      ('c', 'Give two problems that beta testing might find but alpha testing might not.', 2, 'the game does not work on some kinds of phone, or with a slow connection|players do things that the programmers did not expect, or find a part too hard'),
      ('d', 'Explain why the game should be tested again after an error has been corrected.', 1, 'the correction may have caused a new error in another part'))
    c = ['for i = 1 to 3', '    for j = i to 3', '        output i * j', '    next j', 'next i']
    assert out(c) == [1, 2, 3, 4, 6, 9]
    Q(TT, 1650, '2023 C1 Q5', 'nested loops in which the inner loop starts later each time', 'The algorithm below is run.', ('a', 'State the values that are output, in order.', 3, '1, 2, 3|4, 6|9'), ('b', 'State the number of times that line 3 is carried out for each value of i.', 1, '3, 2 and 1'),
      ('c', 'State the values that would be output if line 2 were changed to for j = 1 to 1.', 1, '1, 2, 3'), code=c)
    Q(ER, 1630, '2022 C1 Q7', 'what the computer does at each kind of error, asked with ready-made cases', 'A student runs four programs. State the type of error in each case.', ('a', 'The compiler shows the message "end if expected in line 12".', 1, 'syntax (translation) error'), ('b', 'The program stops with the message "cannot divide by zero".', 1, 'run-time (execution) error'),
      ('c', 'The program runs, but adds VAT twice.', 1, 'logical error'), ('d', 'The program stops with the message "index 10 is outside the array".', 1, 'run-time (execution) error'), ('e', 'Explain why the error in part (c) is often the hardest to find.', 1, 'the program does not stop or give a message, so the results have to be checked by a person'))

def searching(B):
    Q = kit(B, 'Searching algorithms', 'rc_srch'); W, TR, TH = 'Writing algorithms', 'Search traces', 'Algorithm theory'
    Q(TR, 1580, '2020 C1 Q9', 'a linear search counted by hand for three targets', 'An array holds these animals, in this order: goat, hen, cow, pig, duck, sheep. A linear search starts at the first item.', ('a', 'State the number of items that are compared in a search for goat, for pig and for sheep.', 3, '1|4|6'),
      ('b', 'State the number of items that are compared in a search for horse.', 1, '6'), ('c', 'State why a binary search cannot be used on this array.', 1, 'the items are not in order'))
    a = ['set found = FALSE', 'for i = 0 to n - 1', '    if (list[i] = target) then', '        set found = TRUE', '    end if', 'next i', 'output found']
    assert out(a, {'list': [4, 8, 1], 'n': 3, 'target': 8}) == [True]
    Q(W, 1640, '2020 C1 Q9', 'a correct search that wastes time; the fix is a change of loop', 'The algorithm below searches the array list, which has n elements, for the value in target.', ('a', 'State the output if target is in the array.', 1, 'TRUE'), ('b', 'The target is in the first element of an array of 500 elements. State the number of elements that are examined.', 1, '500'),
      ('c', 'Explain why this is inefficient.', 1, 'the search goes on after the target has been found'), ('d', 'Describe how the algorithm could be changed to stop as soon as the target is found.', 2, 'use a while (or repeat) loop|that ends when found is TRUE or the end of the array has been reached'), code=a)
    L = [12, 18, 25, 33, 41, 56, 60]
    def bs(t):
        lo, hi, o = 0, 6, []
        while lo <= hi:
            m = (lo + hi) // 2; o.append(L[m])
            if L[m] == t: break
            if t < L[m]: hi = m - 1
            else: lo = m + 1
        return o
    assert bs(18) == [33, 18] and bs(60) == [33, 56, 60] and bs(30) == [33, 18, 25]
    Q(TR, 1620, '2020 C1 Q10', 'three binary searches of one list, the last for a number that is not there', 'A binary search is used on the list 12, 18, 25, 33, 41, 56, 60.', ('a', 'State the numbers that are examined, in order, in a search for 18.', 1, '33, 18'), ('b', 'State the numbers that are examined, in order, in a search for 60.', 1, '33, 56, 60'),
      ('c', 'State the numbers that are examined, in order, in a search for 30, and state how the search ends.', 2, '33, 18, 25|no items are left to search, so 30 is not in the list'), ('d', 'State the greatest number of comparisons for a list of 7 numbers.', 1, '3'))
    Q(TH, 1650, '2020 C1 Q9', 'a comparison in a table of four short facts', 'A company holds the numbers of its 1 000 000 customers in ascending order.', ('a', 'State the greatest number of items that would be examined by a linear search and by a binary search.', 2, '1 000 000|20'), ('b', 'State the growth rate for the time performance of each search in the worst case, using Big O notation.', 2, 'linear search: O(n)|binary search: O(log n)'),
      ('c', 'State one disadvantage of the binary search for data that change every few seconds.', 1, 'the list has to be kept in order, which takes time after each change'))
    b = ['set count = 0', 'set i = 0', 'while (i < n AND count < 2)', '    if (mark[i] < 40) then', '        output i', '        set count = count + 1', '    end if', '    set i = i + 1', 'end while']
    assert out(b, {'mark': [55, 31, 72, 28, 39], 'n': 5}) == [1, 3]
    Q(TR, 1670, '2024 C1 Q8', 'a search that stops at the second match', 'The array mark holds 55, 31, 72, 28, 39, from index 0 to index 4, and n is 5. The algorithm below is run.', ('a', 'State the output.', 2, '1|3'), ('b', 'State the number of times that line 4 is carried out.', 1, '4'),
      ('c', 'Describe the purpose of the algorithm.', 2, 'it outputs the positions of the marks below 40|but only of the first two that are found'), code=b)

def sorting(B):
    Q = kit(B, 'Sorting algorithms', 'rc_sort'); W, TR, TH = 'Writing algorithms', 'Sort traces', 'Algorithm theory'
    a = ['set temp = x', 'set x = y', 'set y = temp', 'output x , y']
    assert out(a, {'x': 3, 'y': 8}) == [(8, 3)]
    Q(W, 1590, '2017 C1 Q10', 'the exchange that every sort depends on, tested on its own', 'The variable x holds 3 and y holds 8. The algorithm below is run.', ('a', 'State the output.', 1, '8 3'), ('b', 'State the output if line 1 is left out and line 3 is changed to set y = x.', 1, '8 8'),
      ('c', 'Explain why the variable temp is needed.', 2, 'line 2 replaces the first value of x|so it has to be kept in temp, or it would be lost'), ('d', 'State the name of a sort that uses this exchange.', 1, 'bubble sort (accept selection sort or quicksort)'), code=a)
    Q(TR, 1610, '2017 C1 Q10', 'the end of a pass recognised: which item is certain to be in place', 'A bubble sort puts the largest item at the end in its first pass. It is used on 4, 9, 2, 7, 5.', ('a', 'Show the list after the first pass.', 2, '9 is at the end|the full list is 4, 2, 7, 5, 9'), ('b', 'State the number of exchanges in the first pass.', 1, '3'),
      ('c', 'State which item is certain to be in its final position after the first pass, and why.', 2, '9|it is the largest, so it is exchanged with every item after it'), ('d', 'State the largest number of passes that could be needed for five items.', 1, '4'))
    L = [4, 9, 2, 7, 5]; x = 0
    for j in range(4):
        if L[j] > L[j + 1]: L[j], L[j + 1] = L[j + 1], L[j]; x += 1
    assert L == [4, 2, 7, 5, 9] and x == 3
    Q(TR, 1620, '2021 C1 Q9', 'the splitting half and the joining half of a merge sort, a mark a line', 'A merge sort is used to put 6, 2, 9, 1 into ascending order.', ('a', 'Show how the list is split until every part holds one item.', 2, '6, 2 and 9, 1|6 and 2 and 9 and 1'), ('b', 'Show the two lists after the first merge.', 1, '2, 6 and 1, 9'), ('c', 'Show the final list, and state the first two numbers that are compared in the last merge.', 2, '1, 2, 6, 9|2 and 1'))
    Q(TH, 1640, '2021 C1 Q9', 'true or false with a correction, on the facts that are mixed up most often', 'State whether each statement is true or false. If it is false, write a correct statement.', ('a', 'A merge sort needs more memory than an insertion sort.', 1, 'true'), ('b', 'A bubble sort takes twice as long when the number of items is doubled.', 2, 'false|it takes about four times as long, because it is O(n^2)'),
      ('c', 'A quicksort always divides the list into two equal parts.', 2, 'false|the sizes of the parts depend on the value of the pivot'), ('d', 'An insertion sort is quick when the list is nearly in order.', 1, 'true'))
    b = ['for i = 0 to n - 2', '    if (list[i] > list[i + 1]) then', '        output "Not sorted"', '    end if', 'next i']
    assert out(b, {'list': [3, 5, 4, 8, 6], 'n': 5}) == ['Not sorted'] * 2 and out(b, {'list': [1, 2, 2], 'n': 3}) == []
    Q(W, 1660, '2017 C1 Q10', 'a test for order uses the comparison at the heart of a bubble sort', 'The algorithm below is run on the array list, which has n elements.', ('a', 'State the number of times that the message is output for 3, 5, 4, 8, 6.', 1, '2'), ('b', 'State what is output for 1, 2, 2.', 1, 'nothing'), ('c', 'State why the loop ends at n - 2 and not at n - 1.', 1, 'list[i + 1] would be outside the array when i is n - 1'),
      ('d', 'Describe a change so that the message is output only once.', 2, 'set a flag to FALSE before the loop and to TRUE inside the if statement|output the message after the loop if the flag is TRUE'), code=b)

def bigo(B):
    Q = kit(B, 'Complexity and Big O', 'rc_bigo'); G, A = 'Growth rates', 'Big O of a given algorithm'
    a = ['set total = 0', 'for i = 0 to n - 1', '    set total = total + list[i]', 'next i', 'output total / n']
    assert out(a, {'list': [2, 4], 'n': 2}) == [3]
    Q(A, 1590, '2019 C1 Q9', 'a single loop with a sentence of reasoning, then the effect of more data', 'The algorithm below finds the mean of the n values in the array list.', ('a', 'State the number of times that line 3 is carried out when n is 200.', 1, '200'), ('b', 'State the growth rate for the time performance, using Big O notation, and give a reason.', 2, 'O(n)|the loop is repeated once for each of the n values'),
      ('c', 'The algorithm takes 3 milliseconds for 1000 values. State approximately how long it would take for 4000 values.', 1, '12 milliseconds'), ('d', 'State why lines 1 and 5 do not affect the growth rate.', 1, 'each is carried out only once, whatever the value of n'), code=a)
    Q(G, 1600, '2022 C1 Q9', 'each rate named and given an algorithm: the pairs that must be known', 'State one algorithm that has each of these growth rates for its time performance in the worst case.', ('a', 'O(1)', 1, 'reading one element of an array (accept push or pop on a stack)'), ('b', 'O(log n)', 1, 'binary search'), ('c', 'O(n)', 1, 'linear search (accept adding up an array)'), ('d', 'O(n log n)', 1, 'merge sort'), ('e', 'O(n^2)', 1, 'bubble sort or insertion sort'))
    b = ['for i = 1 to n', '    for j = 1 to 5', '        output i , j', '    next j', 'next i']
    assert len(out(b, {'n': 7})) == 35
    Q(A, 1660, '2022 C1 Q9', 'nested loops that are not O(n squared): the inner limit is a constant', 'The algorithm below is run.', ('a', 'State the number of times that line 3 is carried out when n is 7, and when n is 100.', 2, '35|500'), ('b', 'A student says that the growth rate is O(n^2) because one loop is inside another. Explain why the student is wrong.', 2, 'the inner loop is always repeated 5 times, whatever the value of n|so line 3 is carried out 5n times, which is O(n)'),
      ('c', 'State the change to line 2 that would make the growth rate O(n^2).', 1, 'for j = 1 to n'), code=b)
    Q(G, 1630, '2022 C1 Q9', 'doubling the data as the test for each growth rate', 'A program is timed for n items and then for 2n items. State the growth rate that fits each result.', ('a', 'The time does not change.', 1, 'O(1)'), ('b', 'The time doubles.', 1, 'O(n)'), ('c', 'The time is four times as long.', 1, 'O(n^2)'), ('d', 'The time is only a tiny amount longer.', 1, 'O(log n)'), ('e', 'State why the program should be timed several times, on the same computer.', 1, 'other programs and the speed of the computer affect the time, so single times cannot be compared fairly'))
    c = ['set low = 1', 'set count = 0', 'while (low < n)', '    set low = low * 2', '    set count = count + 1', 'end while', 'output count']
    assert out(c, {'n': 16}) == [4] and out(c, {'n': 1024}) == [10]
    Q(A, 1680, '2022 C1 Q9', 'a loop that doubles, met through its counts before the notation is asked for', 'The algorithm below is run with n = 16.', ('a', 'State the values of low after each pass through the loop.', 2, '2, 4|8, 16'), ('b', 'State the output, and state the output when n is 1024.', 2, '4|10'), ('c', 'State the growth rate for the time performance, using Big O notation.', 1, 'O(log n)'), code=c)
    Q(G, 1650, '2019 C1 Q9', 'space as well as time, for four familiar jobs', 'State the growth rate of the extra memory that is needed for each of these, using Big O notation, and give a reason for each.', ('a', 'Finding the largest value in an array of n values.', 2, 'O(1)|only one or two variables are needed, whatever the size of the array'), ('b', 'Making a copy of an array of n values.', 2, 'O(n)|the copy has one element for each value'), ('c', 'Storing the distance between every pair of n towns.', 2, 'O(n^2)|the table has n rows and n columns'))

def structures(B):
    Q = kit(B, 'Data structures', 'rc_dstr'); AR, RE, CH = 'Arrays', 'Records', 'Choosing a data structure'
    a = ['set big = a[0]', 'for i = 1 to 4', '    if (a[i] > big) then', '        set big = a[i]', '    end if', 'next i', 'output big']
    assert out(a, {'a': [6, 9, 2, 14, 11]}) == [14]
    Q(AR, 1590, '2018 C1 Q8', 'the largest value in an array followed one element at a time', 'The array a holds 6, 9, 2, 14, 11, from index 0 to index 4. The algorithm below is run.', ('a', 'State each value that is held by big while the algorithm runs, in order.', 3, '6|9|14'), ('b', 'State the purpose of the algorithm.', 1, 'it outputs the largest value in the array'), ('c', 'State the change to line 3 that would find the smallest value.', 1, 'if (a[i] < big) then'), code=a)
    M = [[3, 0, 5], [1, 4, 2]]
    b = ['set t = 0', 'for c = 0 to 2', '    set t = t + m[1, c]', 'next c', 'output t']
    assert out(b, {'m': M}) == [7]
    Q(AR, 1620, '2018 C1 Q8', 'one row of a table is added; the change needed for a column shows the two indexes are understood', 'The two-dimensional array m is shown in Figure 1. The first index is the row and the second is the column. The algorithm below is run.', ('a', 'State the value of m[0, 2] and the value of m[1, 1].', 2, '5|4'), ('b', 'State the output.', 1, '7'), ('c', 'State what the algorithm does.', 1, 'it adds up the values in row 1'), ('d', 'Rewrite lines 2 and 3 so that column 2 is added up.', 2, 'for r = 0 to 1|set t = t + m[r, 2]'), code=b, diagram=table(['Row', '0', '1', '2'], [[i] + r for i, r in enumerate(M)], 'Figure 1'))
    Q(RE, 1610, '2022 C1 Q2', 'fields, types and the memory of one record', 'A cinema stores the following for each film: the title (30 characters), the length in minutes (a 2 byte integer), the price of a ticket (a 4 byte real number) and whether or not it is suitable for children (1 byte). Each character takes 1 byte.', ('a', 'State the number of fields in the record.', 1, '4'), ('b', 'State the data type of the last field.', 1, 'Boolean'), ('c', 'Calculate the number of bytes needed for one record and for 200 films.', 2, '37 bytes|7400 bytes'), ('d', 'State which field would be a poor choice of key, and why.', 1, 'for example, the price, because many films have the same price'))
    Q(CH, 1630, '2024 C1 Q4', 'stack, queue or neither, from three everyday descriptions', 'State whether a stack or a queue should be used in each case, and give a reason.', ('a', 'Documents that are waiting to be printed.', 2, 'queue|the first document sent should be printed first'), ('b', 'The changes made to a drawing, so that they can be undone.', 2, 'stack|the last change made must be undone first'), ('c', 'The return addresses when one subprogram calls another.', 2, 'stack|the last subprogram called is the first to end'))
    c = ['for i = 0 to 2', '    set b[i] = a[i + 1]', 'next i', 'set b[3] = a[0]']
    e = {'a': [5, 6, 7, 8], 'b': [0] * 4}; pseudo.run(c, e); assert e['b'] == [6, 7, 8, 5]
    Q(AR, 1660, '2018 C1 Q8', 'elements moved along by one, with the first one put at the end', 'The array a holds 5, 6, 7, 8, from index 0 to index 3. The array b is the same size. The algorithm below is run.', ('a', 'State the contents of b.', 2, '6, 7, 8 in b[0] to b[2]|5 in b[3]'), ('b', 'Describe what the algorithm does.', 1, 'it moves every item one place to the left, and the first item goes to the end'), ('c', 'Line 4 is left out. State which element of b has no value stored in it.', 1, 'b[3]'), ('d', 'State what would go wrong if line 1 were changed to for i = 0 to 3.', 1, 'a[4] would be read, which is outside the array'), code=c)

def lists(B):
    Q = kit(B, 'Linked lists', 'rc_list'); L = 'Linked lists'
    Q(L, 1580, '2023 C1 Q7', 'the words of the topic, one mark each', 'State the term that is being described in each case.', ('a', 'One element of a linked list, which holds data and at least one pointer.', 1, 'node'), ('b', 'The value that gives the position of the next element.', 1, 'pointer'), ('c', 'The value that shows that there is no next element.', 1, 'null pointer (accept -1)'), ('d', 'A linked list in which each element also points to the one before it.', 1, 'doubly linked list'), ('e', 'The pointer to the first element.', 1, 'start (or head) pointer'))
    V, N = ['Oak', 'Ash', 'Yew', 'Elm'], [2, 3, -1, 0]
    a = ['set p = start', 'while (p <> -1)', '    output data[p]', '    set p = next[p]', 'end while']
    assert out(a, {'data': V, 'next': N, 'start': 1}) == ['Ash', 'Elm', 'Oak', 'Yew']
    T = table(['Index', '0', '1', '2', '3'], [['data'] + V, ['next'] + N], 'Figure 1')
    Q(L, 1610, '2023 C1 Q7', 'the standard walk along a list, with its output and its stopping rule', 'A linked list is held in the arrays data and next, as shown in Figure 1. The variable start is 1. The algorithm below is run.', ('a', 'State the output, in order.', 2, 'Ash, Elm|Oak, Yew'), ('b', 'State what the value -1 shows.', 1, 'the end of the list'), ('c', 'State the values of p, in order, when line 3 is carried out.', 1, '1, 3, 0, 2'), ('d', 'State the output if start is changed to 0.', 1, 'Oak, Yew'), code=a, diagram=T)
    Q(L, 1630, '2023 C1 Q7', 'an insertion at each of three places, counted in pointers', 'A linked list holds Cat, Fox, Hen, in this order. Each node has one pointer.', ('a', 'Ape is added at the start. State the two pointers that are set, and where each one points.', 2, 'the pointer of Ape points to Cat|the start pointer points to Ape'), ('b', 'Dog is then added between Cat and Fox. State the two pointers that are set, and where each one points.', 2, 'the pointer of Dog points to Fox|the pointer of Cat points to Dog'), ('c', 'Owl is then added at the end. State where the pointer of Hen and the pointer of Owl point.', 1, 'Hen points to Owl and Owl has a null pointer'))
    Q(L, 1650, '2023 C1 Q7', 'array and list compared for four tasks, a mark for each choice with its reason', 'State whether an array or a linked list is better for each task, and give a reason.', ('a', 'Reading the 500th item straight away.', 2, 'array|the item can be reached directly by its index, but a list must be followed from the start'), ('b', 'Adding an item in the middle of a list that is in order.', 2, 'linked list|only two pointers are changed, and no items are moved'), ('c', 'Holding a number of items that is not known and changes all the time.', 2, 'linked list|its size can grow and shrink while the program runs'))
    b = ['set p = start', 'set count = 0', 'while (p <> -1)', '    set count = count + 1', '    set p = next[p]', 'end while', 'output count']
    assert out(b, {'next': N, 'start': 1}) == [4] and out(b, {'next': N, 'start': -1}) == [0]
    Q(L, 1660, '2023 C1 Q7', 'a count made by following pointers, with the empty list as the test case', 'A linked list is held in the arrays data and next. The variable start holds the index of the first node. The algorithm below is run.', ('a', 'State the purpose of the algorithm.', 1, 'it counts the nodes in the list'), ('b', 'State the output when start is -1, and explain what this shows about the list.', 2, '0|the list is empty'), ('c', 'State what would happen if line 5 were left out, for a list that is not empty.', 1, 'the loop would never end'), ('d', 'State the growth rate for the time performance, using Big O notation.', 1, 'O(n)'), code=b)
    Q(L, 1640, '2023 C1 Q7', 'a drawing turned into the two arrays, the step before a program is written', 'A linked list holds Bat, Eel, Gnu, Jay, in this order. In the arrays data and next, the names were stored in the order in which they were added: Gnu (index 0), Bat (index 1), Jay (index 2), Eel (index 3).', ('a', 'State the value of the start pointer.', 1, '1'), ('b', 'State the contents of the array next, from index 0 to index 3. Use -1 for the end of the list.', 4, 'next[0] = 2|next[1] = 3|next[2] = -1|next[3] = 0'), ('c', 'Gnu is deleted. State the one value in next that must change, and its new value.', 1, 'next[3] becomes 2'))

def boolean(B):
    Q = kit(B, 'Boolean logic', 'rc_bool'); TT, LA, SI = 'Truth tables', 'Boolean laws', 'Boolean simplification'
    P = lambda: itertools.product((0, 1), repeat=3)
    eq = lambda f, g: all(bool(f(a, b, c)) == bool(g(a, b, c)) for a, b, c in P())
    assert eq(lambda a, b, c: (a and b) or (a and not b), lambda a, b, c: a) and eq(lambda a, b, c: b and (b or c), lambda a, b, c: b) and eq(lambda a, b, c: a or (a and c), lambda a, b, c: a)
    Q(SI, 1620, '2019 C1 Q4', 'three one-step or two-step simplifications, each with its law', 'Clearly showing each step, simplify the following Boolean expressions using Boolean algebra and identities.', ('a', 'A.B + A.NOT(B)', 3, 'A.(B + NOT(B))|A.1|A'), ('b', 'B.(B + C)', 2, 'B.B + B.C = B + B.C = B.(1 + C)|B'), ('c', 'A + A.C', 2, 'A.(1 + C)|A'))
    assert eq(lambda a, b, c: (a or b) and (a or not b), lambda a, b, c: a) and eq(lambda a, b, c: (a and b and c) or (a and b and not c), lambda a, b, c: a and b)
    Q(SI, 1670, '2022 C1 Q5', 'brackets multiplied out and a common factor taken from three letters', 'Clearly showing each step, simplify the following Boolean expressions using Boolean algebra and identities.', ('a', 'A.B.C + A.B.NOT(C)', 2, 'A.B.(C + NOT(C))|A.B'), ('b', '(A + B).(A + NOT(B))', 4, 'A.A + A.NOT(B) + A.B + B.NOT(B)|A + A.NOT(B) + A.B, because A.A = A and B.NOT(B) = 0|A.(1 + NOT(B) + B)|A'))
    rows = [(a, b, c, int((a and b) or c)) for a, b, c in P()]
    assert [r[3] for r in rows] == [0, 1, 0, 1, 0, 1, 1, 1]
    Q(TT, 1610, '2017 C1 Q3', 'a three-input table built one column at a time', 'Complete a truth table for X = A.B + C. Take the inputs A, B, C in the order 000, 001, 010, 011, 100, 101, 110, 111.', ('a', 'State the eight values of A.B, in order.', 1, '0, 0, 0, 0, 0, 0, 1, 1'), ('b', 'State the eight values of X, in order.', 2, '0, 1, 0, 1|0, 1, 1, 1'), ('c', 'State the number of rows that a truth table with four inputs would have.', 1, '16'))
    Q(TT, 1640, '2020 C1 Q2', 'a rule in words becomes an expression and is then tested on four cases', 'A gate at a car park opens, X, if a ticket has been paid, P, or if the car has a permit, M, but only when the exit is clear, E.', ('a', 'Write a Boolean expression for X.', 2, 'P + M|(P + M).E'), ('b', 'State the value of X when P = 1, M = 0 and E = 0, and when P = 0, M = 1 and E = 1.', 2, '0|1'), ('c', 'State the number of the eight rows of the truth table in which X is 1.', 1, '3'), ('d', 'The brackets are left out by mistake, giving P + M.E. Describe a case in which the gate would then open when it should not.', 1, 'the ticket has been paid but the exit is not clear (P = 1, E = 0)'))
    assert sum((p or m) and e for p, m, e in P()) == 3
    Q(LA, 1630, '2018 C1 Q4', 'De Morgan met in words before it is met in symbols', 'A program outputs "Reject" when NOT(age >= 18 AND member = TRUE).', ('a', 'State the output for a person aged 20 who is not a member.', 1, 'Reject'), ('b', "Use De Morgan's law to write the condition without a NOT in front of the brackets.", 2, 'age < 18|OR member = FALSE'), ('c', "State De Morgan's law for NOT(A.B).", 1, 'NOT(A.B) = NOT(A) + NOT(B)'), ('d', 'State the value of the condition for a member aged 18.', 1, 'FALSE'))
    Q(LA, 1600, '2018 C1 Q4', 'identities with 0, 1 and a repeated letter: the facts that every simplification uses', 'State the simplest form of each expression.', ('a', 'A.1', 1, 'A'), ('b', 'A + 1', 1, '1'), ('c', 'A.A', 1, 'A'), ('d', 'NOT(NOT(A))', 1, 'A'), ('e', 'A.NOT(A) + B', 1, 'B'))
