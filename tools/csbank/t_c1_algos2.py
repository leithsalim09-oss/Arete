"""Component 1: algorithms, searching, sorting, stacks and queues, and testing at every grade, added on 26 December 2026.
B is recognising and following, A is altering, comparing and mending, A* is a full algorithm of 7 to 9 marks, as on every
paper. Every listing and model answer is run on test data here, including the awkward cases."""
import math, random
import pseudo
from more import S, Set, essay, SYN
from runs import out, model, number, table

ENV = lambda **k: dict(k, Asc=ord, Chr=chr)

def register(B):
    writing(B); searching(B); sorting(B); stacks(B); testing(B)

def writing(B):
    A0 = Set(B, 'Algorithms', 'altop').add
    W, BA = 'Writing algorithms', 'Algorithm basics'
    A0(BA, 1580, '2018 C1 Q9', 'the three constructs, each picked out by line number',
       'The algorithm below gives a discount to customers.',
       ('a', 'Give the line number of an example of (i) selection and (ii) repetition.', S(2, 'selection: line 4', 'repetition: line 2 (accept lines 2 to 8)')),
       ('b', 'Explain what is meant by sequence.', S(1, 'instructions are carried out one after another, in the order in which they are written')),
       ('c', 'State how many times line 3 is carried out.', S(1, '5')),
       code=number(['set total = 0', 'for i = 1 to 5', '    input price', '    if (price > 50) then', '        set price = price - 5', '    end if', '    set total = total + price', 'next i', 'output total']))
    A0(BA, 1620, '2018 C1 Q9', 'choosing the loop for a situation, with a reason for each',
       'Pseudo-code has different types of loop. State which type of loop is the most suitable for each task below and give a reason.',
       ('a', 'Output the names of the 12 months from an array.', S(2, 'a for loop', 'the number of repetitions is known before the loop starts')),
       ('b', 'Ask a user for a password until it is correct. The user must be asked at least once.', S(2, 'a repeat ... until loop (or do ... while)', 'the test is made at the end, so the instructions are carried out at least once')),
       ('c', 'Read items from a list which may be empty.', S(2, 'a while loop', 'the test is made at the start, so the instructions may not be carried out at all')))
    A0(BA, 1600, '2024 C1 Q11', 'counts and rogue values are named in the specification; two definitions with one example each',
       'A program inputs the weights of parcels until the value 0 is input. It then outputs the number of parcels.',
       ('a', 'State the name given to a value such as 0 when it is used in this way, and explain its purpose.', S(2, 'a rogue value', 'it shows that there is no more data, so that the loop ends')),
       ('b', 'Explain why 0 is a suitable choice for this program.', S(1, 'a parcel cannot have a weight of 0, so it cannot be confused with real data')),
       ('c', 'Describe how a count is used in this program.', S(2, 'a variable is set to 0 before the loop', 'and 1 is added to it for each parcel')))
    A0(BA, 1640, '2023 C1 Q1', 'the 2023 definition of an algorithm taken to its two methods, compared',
       'Algorithms can be written as pseudo-code or drawn as flowcharts.',
       ('a', 'Describe one advantage of each method.', S(2, 'pseudo-code: it is close to the final program, so it is easy to turn into code', 'flowchart: the order of the steps and the choices can be seen at a glance')),
       ('b', 'State the purpose of a diamond shape and of a parallelogram in a flowchart.', S(2, 'diamond: a decision', 'parallelogram: input or output')),
       ('c', 'Explain why pseudo-code does not have to follow the exact rules of a programming language.', S(1, 'it is read by people and is not translated by a computer')))
    A0(BA, 1660, '2022 C1 Q6', 'four lines to put in order; each wrong order gives a specific wrong result',
       'The four lines below are the inside of a loop that finds the total cost of the items in a basket, with free delivery for totals of £30 or more. The lines are not in the correct order, and two of them should come after the loop.\nP: set total = total + price\nQ: if (total < 30) then set total = total + 4\nR: input price\nS: output total',
       ('a', 'State the two lines that belong inside the loop, in the correct order.', S(2, 'R', 'then P')),
       ('b', 'State the two lines that come after the loop, in the correct order.', S(1, 'Q, then S')),
       ('c', 'Explain what would go wrong if line Q were inside the loop.', S(2, 'the delivery charge could be added more than once', 'because the total is less than 30 after each of the first few items')))
    sw = ['input a', 'input b', 'input c', 'set m = a', 'if (b > m) then', '    set m = b', 'end if', 'if (c > m) then', '    set m = c', 'end if', 'output m']
    assert out(sw, None, [4, 9, 7]) == [9]
    A0(BA, 1610, '2017 C1 Q10', 'a short algorithm followed and then explained in one line',
       'The algorithm below is run.',
       ('a', 'State the output when 4, 9 and 7 are input.', S(1, '9')),
       ('b', 'State the purpose of the algorithm.', S(1, 'it outputs the largest of three numbers')),
       ('c', 'State the changes needed so that it outputs the smallest number.', S(1, 'change > to < in both selections')),
       ('d', 'Explain why this method would not be suitable for finding the largest of 1000 numbers, and suggest a better one.', S(2, 'a separate selection would have to be written for each number', 'store the numbers in an array and use a loop')), code=number(sw))

    ch = ['input price', 'input paid', 'if (paid < price) then', '    output "Not enough"', 'else', '    set change = paid - price', '    for i = 0 to 6', '        set number = change DIV coin[i]', '        if (number > 0) then', '            output number , coin[i]', '        end if', '        set change = change MOD coin[i]', '    next i', 'end if']
    C = {'coin': [100, 50, 20, 10, 5, 2, 1]}
    assert out(ch, dict(C), [135, 500]) == [(3, 100), (1, 50), (1, 10), (1, 5)] and out(ch, dict(C), [50, 20]) == ['Not enough'] and out(ch, dict(C), [5, 5]) == []
    A0(W, 1880, '2022 C1 Q6', 'DIV and MOD inside a loop over an array; the 2022 parts used them one at a time',
       'A vending machine gives change using as few coins as possible. All amounts are whole numbers of pence. The one-dimensional array coin holds the values 100, 50, 20, 10, 5, 2, 1 in this order.\nWrite an algorithm, in pseudo-code, that inputs the price of an item and the amount paid, and outputs how many of each coin should be given. Coins that are not needed should not be output. A suitable message should be output if not enough has been paid.',
       scheme=S(8, 'input the price and the amount paid', 'output a message if the amount paid is less than the price', 'calculate the change', 'loop through the seven coins, largest first', 'use DIV to find the number of each coin', 'output the number and the coin only when the number is more than 0', 'use MOD (or subtract) to find the change that is left', 'use the change that is left, and not the first amount, for the next coin'), expl=model(ch))
    hm = ['input start', 'input length', 'set hours = start DIV 100', 'set mins = start MOD 100', 'set total = (hours * 60 + mins + length) MOD 1440', 'set result = (total DIV 60) * 100 + total MOD 60', 'output result']
    assert [out(hm, None, x)[0] for x in ([1450, 95], [2330, 45], [900, 60])] == [1625, 15, 1000]
    A0(W, 1890, '2022 C1 Q6', 'times on the 24-hour clock: DIV and MOD by two different numbers, and the step past midnight',
       'The start time of a film is input as a whole number on the 24-hour clock. For example, 1450 means 14:50. The length of the film is input in minutes.',
       ('a', 'A film starts at 1450 and lasts 95 minutes. Calculate the time at which it ends.', S(1, '1625')),
       ('b', 'Write an algorithm, in pseudo-code, that inputs the start time and the length and outputs the end time in the same form. Films may end after midnight.', S(7, 'input the two values', 'use start DIV 100 to find the hours', 'use start MOD 100 to find the minutes', 'change the start to a number of minutes and add the length', 'use MOD 1440 (or subtract 1440) for times after midnight', 'use DIV 60 and MOD 60 to change back to hours and minutes', 'join them as hours x 100 + minutes and output the result')),
       ('c', 'Explain why simply adding 95 to 1450 gives a wrong answer.', S(1, 'there are 60 minutes in an hour and not 100, so 1545 is not the correct time')), expl=model(hm))
    pt = ['for row = 1 to n', '    set line = ""', '    for col = 1 to n - row', '        set line = line + "."', '    next col', '    for col = 1 to row', '        set line = line + "#"', '    next col', '    output line', 'next row']
    assert out(pt, {'n': 4}) == ['...#', '..##', '.###', '####']
    A0(W, 1770, '2022 C1 Q3', 'nested loops whose limits depend on the outer loop, like the 2022 triangle, but read and changed',
       'The algorithm below is run with n = 4.',
       ('a', 'State the four lines of output.', S(3, 'the first line is ...#', 'the second and third lines are ..## and .###', 'the last line is ####')),
       ('b', 'State the number of times that line 7 is carried out in total.', S(1, '1 + 2 + 3 + 4 = 10')),
       ('c', 'State the changes needed to lines 3 and 6 so that the first line has four # symbols and the last has one.', S(2, 'line 3: for col = 1 to row - 1', 'line 6: for col = 1 to n - row + 1')), code=number(pt))
    p2 = [l.replace('n - row', 'row - 1') if 'n - row' in l else l.replace('1 to row', '1 to n - row + 1') for l in pt]; assert out(p2, {'n': 4}) == ['####', '.###', '..##', '...#']
    tm = ['set total = score[0]', 'set high = score[0]', 'set low = score[0]', 'for i = 1 to n - 1', '    set total = total + score[i]', '    if (score[i] > high) then', '        set high = score[i]', '    end if', '    if (score[i] < low) then', '        set low = score[i]', '    end if', 'next i', 'output (total - high - low) / (n - 2)']
    assert out(tm, {'score': [7, 9, 4, 8, 6], 'n': 5}) == [7.0]
    A0(W, 1880, '2024 C1 Q8', 'the count, sum and mean of 2024 with two values left out, in one pass',
       'In a diving competition, n judges each give a score. The scores are held in the one-dimensional array score, where n is at least 3. The highest score and the lowest score are ignored, and the result is the mean of the others. If the highest or lowest score is given by more than one judge, only one of each is ignored.\nWrite an algorithm, in pseudo-code, that outputs the result.',
       scheme=S(7, 'initialise the total', 'initialise the highest and the lowest to the first score (or to suitable extreme values)', 'loop through all of the scores', 'add each score to the total', 'compare and update the highest and the lowest', 'subtract the highest and the lowest from the total after the loop', 'divide by n - 2 and output the result'), expl=model(tm))

    pk = ['input hours', 'input disabled', 'if (disabled = "Y") then', '    set charge = 0', 'else if (hours <= 1) then', '    set charge = 1.5', 'else if (hours <= 4) then', '    set charge = 1.5 + (hours - 1) * 2', 'else', '    set charge = 7.5 + (hours - 4) * 1', '    if (charge > 12) then', '        set charge = 12', '    end if', 'end if', 'output charge']
    f = lambda h, d='N': out(pk, None, [h, d])[0]; assert [f(1), f(3), f(4), f(5), f(20), f(9, 'Y')] == [1.5, 5.5, 7.5, 8.5, 12, 0]
    lp = ['set total = 0', 'input hours', 'while (hours <> 0)'] + ['    ' + l for l in pk[1:]] + ['    set total = total + charge', '    input hours', 'end while', 'output total']
    assert out(lp, None, [3, 'N', 20, 'N', 2, 'Y', 0]) == [5.5, 12, 0, 17.5]
    A0(W, 1950, '2018 C1 Q10', 'bands that build on each other, with a cap and an exemption, like the 2018 National Insurance algorithm but with a loop',
       'A car park charges as follows. The number of hours is always a whole number.\n- the first hour costs £1.50\n- each of the next three hours costs £2.00\n- each hour after that costs £1.00\n- the most that can be charged is £12.00\n- drivers with a disabled badge do not pay.\nWrite an algorithm, in pseudo-code, that inputs the number of hours and whether or not the driver has a badge, for each car in turn, and outputs the charge. When 0 is input for the hours, the algorithm should output the total of all of the charges and stop.',
       scheme=S(9, 'initialise the total to 0', 'loop until 0 is input for the hours, with 0 not treated as a car', 'input the hours and the badge for each car', 'charge nothing when there is a badge', 'charge 1.50 for one hour', 'charge 1.50 + 2 x (hours - 1) from 2 to 4 hours', 'charge 7.50 + 1 x (hours - 4) for more than 4 hours', 'limit the charge to 12.00', 'output each charge, add it to the total, and output the total after the loop'), expl=model(lp, '\nCheck: 4 hours cost 1.50 + 3 x 2.00 = 7.50, so the next band starts from 7.50.'))
    ru = ['set best = 1', 'set run = 1', 'for i = 1 to n - 1', '    if (steps[i] > steps[i - 1]) then', '        set run = run + 1', '    else', '        set run = 1', '    end if', '    if (run > best) then', '        set best = run', '    end if', 'next i', 'output best']
    for a, w in (([3, 5, 6, 2, 4, 7, 9, 1], 4), ([5, 4, 3], 1), ([1, 2, 3], 3), ([2, 2, 3], 2)): assert out(ru, {'steps': a, 'n': len(a)}) == [w]
    A0(W, 1960, '2024 C1 Q8', 'neighbouring elements compared and a count that restarts; the run at the end of the array is the trap',
       'The one-dimensional integer array steps holds the number of steps walked on each of n days, in order, where n is at least 1. A streak is a series of days on which each day has more steps than the day before. For example, 3, 5, 6, 2, 4, 7, 9, 1 has a streak of 3 days (3, 5, 6) and a streak of 4 days (2, 4, 7, 9).\nWrite an algorithm, in pseudo-code, that outputs the length of the longest streak.',
       scheme=S(8, 'initialise the length of the current streak to 1', 'initialise the longest streak to 1', 'loop from the second element to the last', 'compare each element with the one before it, without reading before the start of the array', 'add 1 to the current streak when the number of steps is higher', 'reset the current streak to 1, and not to 0, when it is not', 'update the longest streak in a way that includes a streak that ends on the last day', 'output the longest streak after the loop'), expl=model(ru))
    pw = ['input password', 'set upper = FALSE', 'set digit = FALSE', 'set space = FALSE', 'for i = 0 to len(password) - 1', '    set c = password[i]', '    if (c >= "A" AND c <= "Z") then', '        set upper = TRUE', '    else if (c >= "0" AND c <= "9") then', '        set digit = TRUE', '    else if (c = " ") then', '        set space = TRUE', '    end if', 'next i', 'if (len(password) >= 8 AND upper = TRUE AND digit = TRUE AND space = FALSE) then', '    output "Accepted"', 'else', '    output "Not accepted"', 'end if']
    assert [out(pw, None, [x])[0] for x in ('Castle99', 'castle99', 'Castles!', 'Cast 999', 'C9')] == ['Accepted'] + ['Not accepted'] * 4
    A0(W, 1930, '2019 C1 Q10', 'validation written as an algorithm over a string, with several flags that must be combined correctly',
       'A website accepts a new password only if it:\n- has at least 8 characters\n- contains at least one upper case letter\n- contains at least one digit\n- does not contain a space.\nWrite an algorithm, in pseudo-code, that inputs a password and outputs whether or not it is accepted. You can assume that password[i] gives the character at position i of the string, starting at 0, that len gives its length and that characters can be compared using < and >.',
       scheme=S(8, 'input the password', 'initialise a flag (or a count) for each rule', 'loop through every character, 0 to len - 1', 'test for a letter from "A" to "Z" and set a flag', 'test for a digit from "0" to "9" and set a flag', 'test for a space and set a flag', 'test the length and combine all four rules with AND after the loop', 'output one suitable message', '!Do not award the loop mark if the flags are reset inside the loop.'), expl=model(pw))
    vt = ['for i = 0 to c - 1', '    set votes[i] = 0', 'next i', 'set spoilt = 0', 'input v', 'while (v <> -1)', '    if (v >= 0 AND v < c) then', '        set votes[v] = votes[v] + 1', '    else', '        set spoilt = spoilt + 1', '    end if', '    input v', 'end while', 'set best = 0', 'for i = 1 to c - 1', '    if (votes[i] > votes[best]) then', '        set best = i', '    end if', 'next i', 'set tie = FALSE', 'for i = 0 to c - 1', '    if (i <> best AND votes[i] = votes[best]) then', '        set tie = TRUE', '    end if', 'next i', 'if (tie = TRUE) then', '    output "Tie"', 'else', '    output name[best]', 'end if', 'output spoilt']
    e = lambda: {'name': ['Ann', 'Bo', 'Cy'], 'votes': [0] * 3, 'c': 3}
    assert out(vt, e(), [0, 1, 1, 2, 7, 1, -1]) == ['Bo', 1] and out(vt, e(), [0, 2, -1]) == ['Tie', 0]
    A0(W, 1970, '2018 C1 Q10', 'input, validation, counting in an array and a decision with a special case: four short algorithms joined',
       'There are c candidates in a school election. Their names are held in the one-dimensional array name, from index 0 to index c - 1. Each vote is input as the index of a candidate, and -1 is input after the last vote. Any other number is a spoilt vote.\nWrite an algorithm, in pseudo-code, that inputs the votes and outputs the name of the winner, or the word "Tie" if two or more candidates have the most votes. It should then output the number of spoilt votes.',
       scheme=S(9, 'set all of the vote counters and the count of spoilt votes to 0', 'loop until -1 is input, with -1 not counted as a vote', 'test that a vote is from 0 to c - 1', 'add 1 to the counter for that candidate, using the vote as the index', 'count the spoilt votes', 'find the largest number of votes after all of the votes have been input', 'test whether another candidate has the same number', 'output the name of the winner or "Tie", but not both', 'output the number of spoilt votes'), expl=model(vt))
    wc = ['set words = 0', 'set inside = FALSE', 'for i = 0 to len(text) - 1', '    if (text[i] = " ") then', '        set inside = FALSE', '    else if (inside = FALSE) then', '        set inside = TRUE', '        set words = words + 1', '    end if', 'next i', 'output words']
    assert [out(wc, {'text': t})[0] for t in ('the cat sat', '  two   words ', '', '   ', 'one')] == [3, 2, 0, 0, 1]
    A0(W, 1960, '2022 C1 Q6', 'the simple answer, counting spaces, is given and shown to fail; a better rule has to be found',
       'A student wants to count the words in a string held in the variable text. Words are separated by one or more spaces, and there may be spaces before the first word and after the last.',
       ('a', 'The student suggests counting the spaces and adding 1. Give an example of a string for which this gives the wrong answer, and state the answer that it gives.', S(2, 'a string with two spaces together, or with a space at the start or the end, or an empty string', 'the correct wrong answer for the example, such as 3 for "two  words"')),
       ('b', 'Write an algorithm, in pseudo-code, that outputs the correct number of words. You can assume that text[i] gives the character at position i, starting at 0, and that len gives the length of a string.', S(7, 'initialise a count to 0', 'loop through all of the characters', 'test for a space', 'record whether the previous character was part of a word', 'add 1 only when a word starts (a letter that comes after a space or at the start)', 'reset the record when a space is found', 'output the count after the loop, giving 0 for an empty string')),
       expl=model(wc))
    gu = ['set low = 1', 'set high = 100', 'set tries = 0', 'repeat', '    set guess = (low + high) DIV 2', '    set tries = tries + 1', '    output guess', '    input reply', '    if (reply = "H") then', '        set low = guess + 1', '    else if (reply = "L") then', '        set high = guess - 1', '    end if', 'until (reply = "C" OR low > high)', 'if (reply = "C") then', '    output tries', 'else', '    output "You have made a mistake"', 'end if']
    assert out(gu, None, ['H', 'L', 'H', 'C']) == [50, 75, 62, 68, 4] and out(gu, None, ['L'] * 6)[-1] == 'You have made a mistake'
    A0(W, 1940, '2020 C1 Q10', 'a binary search in disguise: no array, answers from a person, and a check that they are possible',
       'In a game, a person thinks of a whole number from 1 to 100 and the computer has to find it. The computer outputs a guess. The person types H if their number is higher than the guess, L if it is lower and C if the guess is correct.',
       ('a', 'State the largest number of guesses that the computer needs if it uses the best method, and explain your answer.', S(2, '7', 'each guess halves the numbers that are left, and 2^7 = 128 is more than 100')),
       ('b', 'Write an algorithm, in pseudo-code, for the computer. It should find the number in as few guesses as possible, output the number of guesses when it is correct, and output a message if the replies cannot all be true.', S(8, 'initialise the lowest and the highest possible numbers to 1 and 100', 'guess the middle: (low + high) DIV 2', 'output the guess and input the reply', 'if the reply is H, set low to guess + 1', 'if the reply is L, set high to guess - 1', 'count the guesses', 'loop until the reply is C, and output the count', 'also stop, with a message, when low is greater than high')), expl=model(gu))

def searching(B):
    A = Set(B, 'Searching algorithms', 'setop1').add
    W, T, R = 'Writing algorithms', 'Algorithm theory', 'Search traces'
    A(T, 1620, '2020 C1 Q10', 'the conditions and the steps of the two searches, side by side',
      'A program needs to find a name in a list.',
      ('a', 'State what must be true of the list before a binary search can be used.', S(1, 'it must be in order')),
      ('b', 'Describe the steps of a binary search.', S(4, 'compare the item with the middle item', 'if they are equal, the item has been found', 'if it is smaller, search the lower half, and if it is larger, search the upper half', 'repeat until the item is found or there are no items left')),
      ('c', 'State one situation in which a linear search is the better choice.', S(1, 'the list is not in order, or it is very short')))
    A(T, 1640, '2018 C1 Q12', 'the largest number of comparisons for each search, worked out for three sizes',
      'Complete the table in Figure 1 to show the greatest number of items that each search has to examine.',
      scheme=S(4, 'linear search: 15 and 1 000', 'linear search: 1 000 000', 'binary search: 4 and 10', 'binary search: 20', '!2^4 = 16, 2^10 = 1024 and 2^20 = 1 048 576.'),
      diagram=table(['Number of items', 'Linear search', 'Binary search'], [['15', '', ''], ['1 000', '', ''], ['1 000 000', '', '']]))
    for n, k in ((15, 4), (1000, 10), (1000000, 20)): assert n.bit_length() == k
    es = ['input target', 'set i = 0', 'while (i < n AND code[i] < target)', '    set i = i + 1', 'end while', 'if (i < n AND code[i] = target) then', '    output i', 'else', '    output "Not found"', 'end if']
    arr = [3, 8, 12, 19, 25, 31, 40]
    for t in arr + [1, 20, 50]: assert out(es, {'code': arr, 'n': 7}, [t]) == [arr.index(t) if t in arr else 'Not found']
    A(R, 1770, '2020 C1 Q10', 'a linear search changed to use the order of the data; how it helps, and when it does not, must be explained',
      'The one-dimensional array code holds the n = 7 integers 3, 8, 12, 19, 25, 31, 40. The algorithm below searches it.',
      ('a', 'State the number of times that line 4 is carried out, and the output, when 20 is input.', S(2, '4 times', 'Not found')),
      ('b', 'Explain how the algorithm uses the fact that the array is in order.', S(2, 'it stops as soon as it reaches a value that is not less than the target', 'because every later value is larger still, so the target cannot come after it')),
      ('c', 'Explain why the test i < n is needed in both line 3 and line 6.', S(2, 'the target may be greater than every value, so the loop must stop at the end of the array', 'and code[n] does not exist, so it must not be compared with the target')),
      ('d', 'State the growth rate of the time performance in the worst case, using Big O notation.', S(1, 'O(n)')), code=number(es))
    bs = ['set low = 0', 'set high = n - 1', 'set found = FALSE', 'while (low <= high AND found = FALSE)', '    set mid = (low + high) DIV 2', '    if (list[mid] = target) then', '        set found = TRUE', '    else if (list[mid] < target) then', '        set low = mid + 1', '    else', '        set high = mid - 1', '    end if', 'end while', 'output found']
    ds = [l.replace('list[mid] < target', 'list[mid] > target') for l in bs]; L = [90, 72, 65, 41, 18, 7]
    for t in L + [50]: assert out(ds, {'list': L, 'n': 6, 'target': t}) == [t in L]
    A(W, 1760, '2020 C1 Q10', 'the specification asks for alterations to a search; one symbol changes and the reason carries the marks',
      'The algorithm below carries out a binary search on the array list, which is in ascending order.',
      ('a', 'The array is now put in descending order. State the one change that is needed to the algorithm.', S(1, 'line 8: change < to >')),
      ('b', 'Explain why this change is needed.', S(2, 'values that are smaller than list[mid] are now after it', 'so when the target is smaller, the search must continue in the part after mid')),
      ('c', 'Describe the changes needed so that the algorithm outputs the position of the target and not TRUE.', S(2, 'output mid when the target is found (or store mid in a variable)', 'output a message (or -1) if it is not found')),
      ('d', 'State what happens if line 9 is written as: set low = mid.', S(2, 'the loop may never end', 'because low and mid can stay the same when only one or two items are left')), code=number(bs))
    names = ['Bath', 'Derby', 'Ely', 'Hull', 'Leeds', 'Oxford', 'Ripon', 'Truro', 'York']; lo, hi, seen = 0, 8, []
    while lo <= hi:
        m = (lo + hi) // 2; seen.append(names[m])
        if names[m] < 'Perth': lo = m + 1
        elif names[m] > 'Perth': hi = m - 1
    assert seen == ['Leeds', 'Ripon', 'Oxford'], seen
    A(R, 1720, '2020 C1 Q10', 'a search that fails, on strings, with the reason it ends; most traces only show a success',
      'The array city holds these nine names, from index 0 to index 8: Bath, Derby, Ely, Hull, Leeds, Oxford, Ripon, Truro, York. A binary search is used to look for Perth. The middle position is found using (low + high) DIV 2.',
      ('a', 'List the names that are compared with Perth, in order.', S(3, *seen)),
      ('b', 'State the values of low and high at the end, and explain how the algorithm knows that Perth is not in the array.', S(2, 'low = %d and high = %d' % (lo, hi), 'low is greater than high, so there are no names left to examine')),
      ('c', 'State the position at which Perth would have to be inserted to keep the array in order.', S(1, 'index %d, the final value of low' % lo)))
    assert (lo, hi) == (6, 5)
    A(T, 1800, '2018 C1 Q12', 'a choice of search justified by how the data is used; the cost of keeping the data in order is the point missed',
      'State whether a linear search or a binary search is more suitable for each of the following. Justify each answer.',
      ('a', 'Finding a word in a dictionary of 200 000 words, which changes once a year.', S(2, 'binary search', 'the data is already in order and at most 18 comparisons are needed')),
      ('b', 'Finding a message that contains the word "invoice" anywhere in its text, in a list of messages in order of date.', S(2, 'linear search', 'the messages are not in order of the words that they contain, so each must be examined')),
      ('c', 'Checking whether a reading is already in a list, when a new reading is added to the end of the list every second and the list is searched once a day.', S(2, 'linear search', 'keeping the list in order would mean moving items every second, which takes longer than one slow search a day')))
    assert (200000).bit_length() == 18
    ps = ['input wanted', 'set i = 0', 'set found = FALSE', 'while (i < n AND found = FALSE)', '    if (surname[i] = wanted) then', '        set found = TRUE', '    else', '        set i = i + 1', '    end if', 'end while', 'if (found = TRUE) then', '    output phone[i]', 'else', '    output "Unknown"', 'end if']
    assert out(ps, {'surname': ['Ito', 'Roy', 'Lee'], 'phone': [11, 22, 33], 'n': 3}, ['Lee']) == [33] and out(ps, {'surname': ['Ito'], 'phone': [11], 'n': 1}, ['X']) == ['Unknown']
    A(W, 1820, '2020 C1 Q10', 'a search whose result is used in a second array, shorter than the 9 mark versions',
      'The arrays surname and phone each have n elements. The telephone number in phone[i] belongs to the person in surname[i]. The names are not in order.\nWrite an algorithm, in pseudo-code, that inputs a surname and outputs the telephone number, or a suitable message if the name is not in the array. The algorithm should stop searching as soon as the name has been found.',
      scheme=S(6, 'input the surname and start the index at 0', 'loop while there are more names', 'and while the name has not been found', 'compare surname[i] with the input', 'output phone[i], using the same index', 'output the message once only, after the whole array has been searched'), expl=model(ps))
    A(T, 1860, 'SAM C1 Q12', 'several searches counted against the cost of one sort, now with Big O to compare the totals',
      'A program must check each of m names against a list of n names. The list is not in order. Two methods are considered.\nMethod 1: a linear search of the list for each of the m names.\nMethod 2: sort the list once using a quicksort, and then use a binary search for each of the m names.',
      ('a', 'State the greatest number of comparisons for method 1, in terms of m and n.', S(1, 'm x n')),
      ('b', 'For n = 1024, a quicksort makes about n x 10 comparisons and a binary search makes at most 11. Calculate the number of comparisons for each method when m = 5 and when m = 1000.', S(4, 'm = 5, method 1: 5 x 1024 = 5 120', 'm = 5, method 2: 10 240 + 55 = 10 295', 'm = 1000, method 1: 1 024 000', 'm = 1000, method 2: 10 240 + 11 000 = 21 240')),
      ('c', 'Explain what these results show.', S(2, 'when only a few names are checked, it is not worth sorting the list', 'when many names are checked, the time taken by the sort is soon saved')))
    assert 1024 * 10 + 55 == 10295 and 1024 * 10 + 11000 == 21240

    ff = ['input target', 'set low = 0', 'set high = n - 1', 'set position = -1', 'while (low <= high)', '    set mid = (low + high) DIV 2', '    if (score[mid] = target) then', '        set position = mid', '        set high = mid - 1', '    else if (score[mid] < target) then', '        set low = mid + 1', '    else', '        set high = mid - 1', '    end if', 'end while', 'output position']
    sc = [2, 5, 5, 5, 8, 9, 9, 12]
    for t in sc + [1, 7, 20]: assert out(ff, {'score': sc, 'n': 8}, [t]) == [sc.index(t) if t in sc else -1]
    A(W, 1970, '2020 C1 Q10', 'the 9 mark binary search with a twist that breaks the learnt version: repeated values',
      'The one-dimensional integer array score has n elements in ascending order. Some values appear more than once. For example, the array could hold 2, 5, 5, 5, 8, 9, 9, 12.\nWrite an algorithm, in pseudo-code, that inputs a value and outputs the index of its first appearance, or -1 if it is not in the array. The algorithm must use a binary search and must not examine the array one element at a time.',
      scheme=S(9, 'input the value and set low and high to the two ends of the array', 'initialise the position to -1', 'loop while low <= high', 'calculate mid as (low + high) DIV 2', 'compare score[mid] with the value', 'when they are equal, store mid as the position', 'and then go on searching to the left, with high = mid - 1', 'move low to mid + 1 or high to mid - 1 correctly when they are not equal', 'output the position after the loop'), expl=model(ff, '\nMoving left one element at a time from the first match is slow when a value is repeated many times.'))
    rb = ['declare function find(target, low, high)', 'startfunction', '    if (low > high) then', '        return -1', '    end if', '    set mid = (low + high) DIV 2', '    if (list[mid] = target) then', '        return mid', '    else if (target < list[mid]) then', '        return find(target, low, mid - 1)', '    else', '        return find(target, mid + 1, high)', '    end if', 'endfunction']
    s2 = [4, 11, 15, 22, 36, 50]
    for t in s2 + [1, 20, 99]: assert out(rb, {'list': s2}, None, 'OUT.append((find(%d, 0, 5),))' % t) == [s2.index(t) if t in s2 else -1]
    A(W, 1970, '2020 C1 Q10', 'binary search written as recursion, joining two items that the papers keep apart',
      'The one-dimensional array list holds n integers in ascending order.',
      ('a', 'Write a recursive function, in pseudo-code, that is given a target and the lowest and highest positions to be searched. It should return the position of the target, or -1 if it is not there.', S(8, 'a function with the target, low and high as parameters', 'a base case when low is greater than high, which returns -1', 'calculate the middle position', 'a base case when the target is found, which returns the position', 'compare the target with the middle value', 'a recursive call on the lower part, with high = mid - 1', 'a recursive call on the upper part, with low = mid + 1', 'the value of each recursive call is returned')),
      ('b', 'Write the statement that first calls the function, storing the result in the variable place.', S(1, 'set place = find(target, 0, n - 1)')),
      ('c', 'Compare the memory used by this function with that used by a binary search that is written with a loop.', S(2, 'each call puts its parameters and return address on the stack, so the memory grows with log n', 'a loop uses the same few variables again, so the memory is constant, O(1)')), expl=model(rb))
    rg = ['input a', 'input b', 'set low = 0', 'set high = n', 'while (low < high)', '    set mid = (low + high) DIV 2', '    if (price[mid] < a) then', '        set low = mid + 1', '    else', '        set high = mid', '    end if', 'end while', 'set count = 0', 'while (low < n AND price[low] <= b)', '    set count = count + 1', '    set low = low + 1', 'end while', 'output count']
    P = [5, 9, 9, 14, 20, 31, 31, 40]
    for a in range(0, 45, 4):
        for b in range(a, 45, 5): assert out(rg, {'price': P, 'n': 8}, [a, b]) == [sum(a <= v <= b for v in P)]
    A(W, 1970, 'SAM C1 Q12', 'an unseen use of the halving idea that has to be read: it finds a place, not a value',
      'The one-dimensional array price holds the n = 8 values 5, 9, 9, 14, 20, 31, 31, 40, in ascending order. The algorithm below is run and the values 10 and 31 are input for a and b.',
      ('a', 'Complete a trace of the first loop, showing the values of low, high and mid in each pass.', S(3, 'low = 0, high = 8, mid = 4', 'low = 0, high = 4, mid = 2', 'low = 3, high = 4, mid = 3, after which high = 3 and the loop ends')),
      ('b', 'State what the value of low represents when the first loop has ended.', S(1, 'the position of the first price that is not less than a')),
      ('c', 'State the final output and the purpose of the whole algorithm.', S(2, '4', 'it counts the prices from a to b, including both')),
      ('d', 'Explain why this is faster than testing every price when the array is very large and few prices are in the range.', S(2, 'the start of the range is found in about log2 n steps', 'and only the prices in the range are then examined')), code=number(rg))
    lo, hi, tr = 0, 8, []
    while lo < hi:
        m = (lo + hi) // 2; tr.append((lo, hi, m))
        if P[m] < 10: lo = m + 1
        else: hi = m
    assert tr == [(0, 8, 4), (0, 4, 2), (3, 4, 3)] and out(rg, {'price': P, 'n': 8}, [10, 31]) == [4]
    sm = ['input target', 'set r = 0', 'set c = n - 1', 'set found = FALSE', 'while (r < m AND c >= 0 AND found = FALSE)', '    if (grid[r, c] = target) then', '        set found = TRUE', '    else if (grid[r, c] > target) then', '        set c = c - 1', '    else', '        set r = r + 1', '    end if', 'end while', 'output found']
    G = [[2, 6, 11, 17], [5, 9, 14, 21], [8, 13, 20, 26]]
    for t in range(30): assert out(sm, {'grid': G, 'm': 3, 'n': 4}, [t]) == [any(t in x for x in G)]
    path, r, c = [], 0, 3
    while True:
        path.append(G[r][c])
        if G[r][c] == 13: break
        if G[r][c] > 13: c -= 1
        else: r += 1
    assert path == [17, 11, 14, 9, 13]
    A(R, 1950, '2020 C1 Q5', 'the two-dimensional search of 2020 replaced by a better algorithm whose idea has to be discovered',
      'The two-dimensional array grid has m = 3 rows and n = 4 columns, as shown in Figure 1. Each row is in ascending order from left to right, and each column is in ascending order from top to bottom. The algorithm below searches the array.',
      ('a', 'List the values that are examined when the target is 13.', S(3, 'starts with 17 and 11', 'then 14 and 9', 'then 13')),
      ('b', 'The first value examined is 17, which is greater than 13. Explain why the whole of the last column can then be ignored.', S(2, '17 is the smallest value in its column, because the columns are in ascending order', 'so every value in the column is greater than 13')),
      ('c', 'State the greatest number of values that can be examined in an array with m rows and n columns, and compare this with a search of every element.', S(2, 'm + n - 1, because each step removes a row or a column', 'a search of every element could examine m x n values, so this is O(m + n) and not O(mn)')), code=number(sm), diagram=table(['', '', '', ''], G))
    A(T, 1950, '2018 C1 Q12', 'a banded comparison: efficiency has to be weighed against how the data is kept',
      'A mail order company has 500 000 customers. Staff find a customer by surname, by postcode or by customer number, and new customers are added all day.\nDiscuss how suitable a linear search and a binary search would be for finding a customer. You should refer to the efficiency of each in your answer.' + SYN,
      scheme=essay(9, 'Big O and figures for 500 000 records are used, and the effect of adding customers and of the three search fields is considered.',
        'a linear search examines each record in turn, on average 250 000 of them', 'its time performance is O(n), so it doubles when the number of customers doubles', 'a binary search halves the records that are left each time, so it needs at most 19 comparisons', 'its time performance is O(log n), so doubling the customers adds only one comparison', 'both need only a fixed amount of extra memory, O(1)', 'a binary search needs the data to be in order', 'the data can be in order of only one field at a time, so an index is needed for each of the other fields', 'each new customer has to be put in the correct place, which means moving records, or updating the indexes', 'a linear search works with any field and with data that is not in order', 'several customers have the same surname, so a binary search must also look at the records next to the one it finds', 'a linear search is simple to write and is suitable for a short list or an occasional search', 'conclusion: a binary search on ordered indexes is suitable for work done all day'))
    assert (500000).bit_length() == 19

def sorting(B):
    A = Set(B, 'Sorting algorithms', 'sotop').add
    T, R, W = 'Algorithm theory', 'Sort traces', 'Writing algorithms'
    def ins_moves(a):
        a = a[:]; mv = cp = 0
        for i in range(1, len(a)):
            t = a[i]; j = i - 1
            while j >= 0:
                cp += 1
                if a[j] <= t: break
                a[j + 1] = a[j]; mv += 1; j -= 1
            a[j + 1] = t
        return a, mv, cp
    x = [2, 5, 9, 14, 8, 20]; assert ins_moves(x) == ([2, 5, 8, 9, 14, 20], 2, 7)
    y = sorted(x, reverse=True); assert ins_moves(y)[1:] == (15, 15)
    A(T, 1800, '2020 C1 Q1', 'comparisons and exchanges counted for two inputs, as the specification asks, and then explained',
      'An insertion sort takes each item in turn, starting with the second, and moves it to the left past every larger item. It is used to sort these lists into ascending order.\nList P: 2, 5, 9, 14, 8, 20\nList Q: 20, 14, 9, 8, 5, 2',
      ('a', 'Calculate the number of comparisons made for each list.', S(3, 'list P: 1 + 1 + 1 + 3 + 1 = 7', 'list Q: 1 + 2 + 3 + 4 + 5', '= 15')),
      ('b', 'Explain why an insertion sort is a good choice when a few new items are added to a list that is already in order.', S(2, 'most items are compared once and do not have to move', 'so the time is close to O(n)')),
      ('c', 'State the time performance of an insertion sort in the worst case, using Big O notation, and describe the list that causes it.', S(2, 'O(n²)', 'a list that is in the opposite order')))
    A(T, 1760, '2020 C1 Q1', 'three descriptions to match to three sorts, with evidence from the behaviour',
      'Three programs each sort 100 000 items. Each uses a different one of these algorithms: bubble sort, insertion sort, quicksort. Figure 1 shows the time taken for two kinds of data.',
      ('a', 'Identify the algorithm used by each program, giving a reason for each.', S(6, 'program X: quicksort', 'it is far faster on data in random order, O(n log n)', 'program Y: bubble sort', 'it is the slowest, because it makes many comparisons and exchanges even though the data is nearly in order', 'program Z: insertion sort', 'it is slow on random data, O(n²), but very fast when the data is nearly in order')),
      ('b', 'State why the times cannot be used to predict exactly how long the programs would take on another computer.', S(1, 'the speed depends on the processor and the memory as well as on the algorithm')),
      diagram=table(['Program', 'Random order (seconds)', 'Nearly in order (seconds)'], [['X', '0.05', '0.05'], ['Y', '41', '19'], ['Z', '9', '0.01']]))
    a = [6, 3, 8, 1]; sw = []; b = a[:]
    for i in range(3):
        for j in range(3 - i):
            if b[j] > b[j + 1]: b[j], b[j + 1] = b[j + 1], b[j]; sw.append(b[:])
    assert sw == [[3, 6, 8, 1], [3, 6, 1, 8], [3, 1, 6, 8], [1, 3, 6, 8]]
    A(R, 1740, '2022 C1 Q10', 'exchanges and comparisons separated; candidates usually show only the end of each pass',
      'A bubble sort is used to put the list 6, 3, 8, 1 into ascending order. Each pass is one comparison shorter than the pass before.',
      ('a', 'Show the list after each exchange.', S(4, *[', '.join(map(str, s)) for s in sw])),
      ('b', 'State the total number of comparisons made in the three passes.', S(1, '3 + 2 + 1 = 6')),
      ('c', 'Explain why each pass can be shorter than the one before.', S(2, 'after each pass the largest item that is left is in its final place', 'so it does not need to be compared again')))
    def part(l): p = l[0]; return [v for v in l[1:] if v < p], p, [v for v in l[1:] if v >= p]
    q = [27, 41, 9, 35, 12, 50, 20]; assert part(q) == ([9, 12, 20], 27, [41, 35, 50]) and part([9, 12, 20])[0] == [] and part([41, 35, 50]) == ([35], 41, [50])
    A(R, 1790, '2021 C1 Q10', 'quicksort carried out by hand, which the bank and the papers replace with the code; the poor pivot follows from it',
      'A quicksort uses the first item of each list as the pivot. Items that are less than the pivot go into a left list and the others go into a right list, in the order in which they are found.\nThe list 27, 41, 9, 35, 12, 50, 20 is to be sorted into ascending order.',
      ('a', 'Show the left list, the pivot and the right list after the first step.', S(2, 'left: 9, 12, 20', 'pivot 27, right: 41, 35, 50')),
      ('b', 'Show the result of the next step on each of these two lists.', S(2, 'left list: pivot 9 with an empty left list and 12, 20 on the right', 'right list: pivot 41 with 35 on the left and 50 on the right')),
      ('c', 'Explain why this method is very slow when the list is already in order.', S(3, 'the pivot is the smallest item, so the left list is always empty', 'each step removes only one item, so there are n steps in place of about log n', 'the time performance becomes O(n²)')),
      ('d', 'Suggest a better way to choose the pivot.', S(1, 'the middle item, a random item or the median of three items')))
    A(T, 1740, '2020 C1 Q1', 'space as well as time: the part of the specification that sort answers leave out',
      'Compare a quicksort that works within one array with a merge sort, in terms of:',
      ('a', 'the extra memory that is needed', S(2, 'a merge sort needs a second array of about the same size to merge into, O(n)', 'the quicksort exchanges items in the same array and needs only a stack for the recursive calls, about O(log n)')),
      ('b', 'the time taken when the data is in the worst possible order.', S(2, 'a merge sort is O(n log n) for any data', 'a quicksort can become O(n²)')),
      ('c', 'State one situation in which a merge sort is the better choice.', S(1, 'when the data is too large for main memory and is held in files, or when the worst case must never be slow')))
    fl = ['set last = n - 1', 'repeat', '    set swapped = FALSE', '    for i = 0 to last - 1', '        if (list[i] > list[i + 1]) then', '            set temp = list[i]', '            set list[i] = list[i + 1]', '            set list[i + 1] = temp', '            set swapped = TRUE', '        end if', '    next i', '    set last = last - 1', 'until (swapped = FALSE)']
    L = [5, 1, 4, 2]; pseudo.run(fl, {'list': L, 'n': 4}); assert L == [1, 2, 4, 5]
    A(T, 1780, '2021 C1 Q3', 'two improvements to a bubble sort, each explained by the comparisons that it saves',
      'The algorithm below is an improved bubble sort.',
      ('a', 'Explain how the variable swapped makes the algorithm more efficient.', S(2, 'if no items are exchanged in a pass, the list is in order', 'so the loop ends and no more passes are made')),
      ('b', 'Explain the purpose of line 12.', S(2, 'the largest item is in its final place after each pass', 'so the next pass can stop one item sooner')),
      ('c', 'The list has 1000 items and is already in order. State the number of comparisons made by this algorithm.', S(1, '999')),
      ('d', 'State whether these improvements change the growth rate in the worst case, giving a reason.', S(2, 'no, it is still O(n²)', 'when the list is in the opposite order, every pass is needed and about n²/2 comparisons are made')), code=number(fl))
    sb = ['for i = 1 to n - 1', '    set current = list[i]', '    set j = i', '    while (j > 0 AND list[j - 1] > current)', '        set list[j] = list[j - 1]', '        set j = j - 1', '    end while', '    set list[j] = current', 'next i']
    L = [5, 1, 4, 2]; pseudo.run(sb, {'list': L, 'n': 4}); assert L == [1, 2, 4, 5]
    bad = [l for l in sb if 'current = ' not in l]; bad = [l.replace('> current', '> list[i]').replace('= current', '= list[i]') for l in bad]
    L = [5, 1, 4]; pseudo.run(bad, {'list': L, 'n': 3}); assert L != [1, 4, 5]
    A(W, 1840, '2023 C1 Q10', 'an insertion sort with one line left out: the 2023 report puts insertion sort at 42%, mostly for this kind of slip',
      'The algorithm below should sort the array list into ascending order using an insertion sort, but it does not work. The array holds 5, 1, 4 and n is 3.',
      ('a', 'State the contents of the array after the first pass of the outer loop (i = 1).', S(2, 'the 5 is copied into position 1, giving 5, 5, 4', 'list[0] is then set to list[1], which is now 5, so the array holds 5, 5, 4')),
      ('b', 'Explain what has gone wrong.', S(2, 'the value 1 was overwritten when 5 was moved to the right', 'no copy of it had been kept')),
      ('c', 'Describe the changes needed to correct the algorithm.', S(3, 'copy list[i] into a variable, such as current, before the inner loop', 'compare list[j - 1] with current in the inner loop', 'store current in list[j] after the inner loop')), code=number(bad), expl='Corrected algorithm:\n' + '\n'.join(sb))
    L = [5, 1, 4]; pseudo.run([l.replace('n - 1', '1') if l.startswith('for') else l for l in bad], {'list': L, 'n': 3}); assert L == [5, 5, 4]
    rs = [('Ali', 71), ('Bea', 64), ('Cam', 71), ('Dot', 58)]
    A(T, 1850, '2020 C1 Q1', 'sorting on one field while keeping the order of another; a real effect of choosing one sort and not another',
      'The records of four pupils are in order of name, as shown in Figure 1. They are to be sorted into descending order of mark. Pupils with the same mark should stay in order of name.',
      ('a', 'Write the names in the order that is wanted.', S(1, 'Ali, Cam, Bea, Dot')),
      ('b', 'A bubble sort is used. It exchanges two neighbouring records only when the first mark is less than the second. Explain why Ali will still come before Cam at the end.', S(2, 'records with equal marks are never exchanged', 'only neighbouring records are exchanged, so Cam can never pass Ali')),
      ('c', 'A programmer changes the test to "less than or equal to". Explain two problems that this causes.', S(2, 'pupils with the same mark are exchanged, so they may no longer be in order of name', 'a sort that stops when there are no exchanges would never stop, because equal marks are exchanged in every pass')),
      ('d', 'State why the whole record, and not only the mark, must be moved in each exchange.', S(1, 'the names would otherwise no longer belong to the correct marks')), diagram=table(['Name', 'Mark'], rs))
    cs = ['for v = 0 to 100', '    set count[v] = 0', 'next v', 'for i = 0 to n - 1', '    set m = mark[i]', '    set count[m] = count[m] + 1', 'next i', 'set k = 0', 'for v = 0 to 100', '    while (count[v] > 0)', '        set mark[k] = v', '        set k = k + 1', '        set count[v] = count[v] - 1', '    end while', 'next v']
    M = [70, 3, 70, 100, 0, 45]; pseudo.run(cs, {'mark': M, 'n': 6, 'count': [0] * 101}); assert M == [0, 3, 45, 70, 70, 100]
    A(W, 1970, '2023 C1 Q10', 'a sort that is not one of the learnt ones, designed from a description; its efficiency is then argued',
      'The one-dimensional integer array mark holds the marks of n pupils. Every mark is from 0 to 100. The marks can be sorted without comparing them with each other. The number of times that each mark appears is counted first. The array is then filled again, in ascending order, using the counts.',
      ('a', 'Write an algorithm, in pseudo-code, that sorts the array using this method.', S(7, 'declare an array of 101 counters and set them all to 0', 'loop through the n marks', 'add 1 to the counter for each mark, using the mark as the index', 'loop through the possible marks in order, 0 to 100', 'store each mark as many times as it was counted', 'use a separate index for the position in mark', 'add 1 to this index each time that a mark is stored')),
      ('b', 'State the growth rate of the time performance as n increases, and explain why it is better than that of a bubble sort.', S(2, 'O(n)', 'each mark is examined once and stored once, and there are no repeated comparisons of pairs of marks')),
      ('c', 'Explain why this method would not be suitable for sorting salaries in pence.', S(1, 'there are millions of possible values, so the array of counters would be far too large')), expl=model(cs))
    se = ['for i = 0 to n - 2', '    set small = i', '    for j = i + 1 to n - 1', '        if (word[j] < word[small]) then', '            set small = j', '        end if', '    next j', '    set temp = word[i]', '    set word[i] = word[small]', '    set word[small] = temp', 'next i']
    Wd = ['pear', 'fig', 'plum', 'date']; pseudo.run(se, {'word': Wd, 'n': 4}); assert Wd == sorted(Wd)
    A(W, 1940, '2017 C1 Q10', 'selection sort appears on the papers only as given code (2017 and 2026 Big O); here it has to be written from its description',
      'A selection sort works as follows. The smallest item in the list is found and exchanged with the first item. The smallest of the items that are left is then found and exchanged with the second item, and so on.\nWrite a selection sort algorithm, in pseudo-code, that will sort the contents of a one-dimensional string array (myArray), which has n elements, into ascending order.',
      scheme=S(8, 'an outer loop for each position to be filled', 'the outer loop stops at n - 2 (accept n - 1)', 'start with the current position as the smallest', 'an inner loop that starts at the position after the current one and ends at n - 1', 'compare each item with the smallest so far', 'store the position, and not only the value, of the smallest', 'exchange once in each pass, after the inner loop', 'use a temporary variable in the exchange'), expl=model([l.replace('word', 'myArray') for l in se]))
    A(T, 1950, '2020 C1 Q1', 'a banded comparison in a context where each sort is the best at one of the tasks',
      'A company runs a website that sells second-hand books. It needs to sort:\n- the 40 books on a page, each time that a user chooses a different order\n- the list of 3 million books by title, once a night\n- the list of the 100 best sellers, in which only one or two books change place each hour.\nDiscuss which sorting algorithms would be suitable for each task.' + SYN,
      scheme=essay(9, 'At least three sorts are considered, the choice for each task is justified, and Big O is used correctly.',
        'the number of items, their order at the start and the memory available all affect the choice', 'for 40 items any sort takes a tiny amount of time, so a simple one such as an insertion or bubble sort is suitable', 'simple sorts are easier to write and to test', 'bubble and insertion sorts are O(n²), so for 3 million items they would need trillions of steps', 'quicksort is O(n log n) on average, so it is suitable for the 3 million books', 'quicksort becomes O(n²) with a poor pivot, for example when the list is already nearly in order, which it is every night', 'merge sort is O(n log n) for any order, but needs extra memory of the same size as the list', 'a merge sort can work with files on a disk if the list does not fit in main memory', 'quicksort and merge sort are recursive, so each call uses memory on the stack', 'for the best sellers, an insertion sort is close to O(n), because the list is almost in order', 'a bubble sort that stops when there are no exchanges is also quick on a list that is almost in order', 'a justified choice for each of the three tasks'))

def stacks(B):
    A = Set(B, 'Stacks and queues', 'sqtop').add
    ST, QU = 'Stacks', 'Queues'
    A(ST, 1600, '2018 C1 Q7', 'uses to match with a structure, and the reason, which is the only mark-winner',
      'State whether a stack or a queue should be used in each of the following. Give a reason for each answer.',
      ('a', 'The undo button of a drawing program.', S(2, 'a stack', 'the last action must be the first to be undone')),
      ('b', 'Key presses that are waiting to be processed.', S(2, 'a queue', 'the keys must be processed in the order in which they were pressed')),
      ('c', 'The return addresses of subprograms that call each other.', S(2, 'a stack', 'the last subprogram to be called is the first to finish')))
    A(QU, 1650, '2019 C1 Q12', 'the 2019 diagram in numbers: two pointers and what each operation does to them',
      'A queue is held in an array with 8 elements, numbered from 0. The variable front holds the index of the first item and rear holds the index of the last item. At this point, front = 2 and rear = 5.',
      ('a', 'State the number of items in the queue.', S(1, '4')),
      ('b', 'Two items are removed and one is added. State the new values of front and rear.', S(2, 'front = 4', 'rear = 6')),
      ('c', 'Explain why the items that have been removed do not have to be deleted from the array.', S(1, 'front has moved past them, so they are no longer part of the queue and can be written over')))
    A(ST, 1640, '2018 C1 Q7', 'overflow and underflow, which the 2018 algorithms have to test for',
      'A stack is held in an array with 6 elements, numbered from 0. The variable top holds the index of the item at the top, and is -1 when the stack is empty.',
      ('a', 'State the value of top when the stack is full.', S(1, '5')),
      ('b', 'Explain what is meant by stack overflow and stack underflow.', S(2, 'overflow: an attempt to push an item when the stack is full', 'underflow: an attempt to pop an item when the stack is empty')),
      ('c', 'The stack holds 3 items. The operations pop, pop, push, pop are carried out. State the final value of top.', S(1, '0')))
    # postfix evaluation
    ev, tr, st = '7 2 - 3 * 4 +'.split(), [], []
    for t in ev:
        if t.isdigit(): st.append(int(t))
        else: b, a = st.pop(), st.pop(); st.append({'+': a + b, '-': a - b, '*': a * b}[t])
        tr.append(st[:])
    assert tr == [[7], [7, 2], [5], [5, 3], [15], [15, 4], [19]]
    A(ST, 1780, '2021 C1 Q7', 'a stack carrying out a calculation, in the order that a tree traversal gives; the method is explained in the stem',
      'A calculation can be written with each operator after its two values, for example 7 2 - means 7 - 2. It is worked out with a stack. Each item is read from left to right. A number is pushed. When an operator is read, two numbers are popped, the operation is carried out and the result is pushed.',
      ('a', 'Show the contents of the stack after each item of 7 2 - 3 * 4 + has been read. Write the top of the stack on the right.', S(4, '7; then 7, 2', '5 (the result of 7 - 2)', '5, 3; then 15', '15, 4; then 19')),
      ('b', 'Explain why the first number popped must be the second number in the subtraction.', S(1, 'the 2 was pushed after the 7, so it is popped first, and 2 - 7 would give the wrong answer')),
      ('c', 'State what is on the stack at the end if the calculation has been written correctly.', S(1, 'one number, the answer')))
    A(QU, 1840, '2024 C1 Q7', 'a queue in an array that runs out of space while it is nearly empty; the fault leads to wrapping round',
      'A help desk holds the callers who are waiting in a queue. The queue is held in an array with 100 elements. The variable front holds the index of the first caller and rear holds the index of the next free element. Both start at 0, and 1 is added to rear when a caller joins and to front when a caller is answered.',
      ('a', 'By 3 pm, 100 callers have joined and 97 have been answered. State the values of front and rear, and explain why the next caller cannot be added although only three are waiting.', S(3, 'front = 97 and rear = 100', 'index 100 is past the end of the array', 'the first 97 elements are not used again')),
      ('b', 'One solution is to move all of the callers one place towards the front each time that a caller is answered. State one disadvantage of this.', S(1, 'every waiting caller has to be moved each time, which is slow when the queue is long')),
      ('c', 'Describe a better solution that does not need any callers to be moved. State the calculation that is used to move a pointer.', S(3, 'the queue is circular: after the last element, the pointers go back to the first', 'set rear = (rear + 1) MOD 100, and the same for front', 'a test or a count of the callers is needed to tell a full queue from an empty one')))
    A(ST, 1760, '2018 C1 Q7', 'reading a whole program of pushes and pops: the output depends on both the loop and the structure',
      'The algorithm below uses a stack. push(x) adds x to the stack and pop() removes and returns the item at the top. The stack is empty at the start.',
      ('a', 'State the output when 6 is input.', S(3, 'the values pushed are 0, 1, 1', '1, 1, 0 is output, in that order', '!The remainders are 6 MOD 2 = 0, 3 MOD 2 = 1 and 1 MOD 2 = 1.', 'the digits are in the reverse of the order in which they were calculated')),
      ('b', 'State the purpose of the algorithm.', S(1, 'it changes a denary number to binary')),
      ('c', 'Explain why a stack is used and not a queue.', S(2, 'the last digit to be calculated is the first digit of the answer', 'a stack returns the items in the opposite order, and a queue would not')),
      code=number(['input n', 'while (n > 0)', '    push(n MOD 2)', '    set n = n DIV 2', 'end while', 'while (stack is not empty)', '    output pop()', 'end while']))
    A(ST, 1810, '2023 C1 Q7', 'undo and redo together: two stacks, and the step that most programs get wrong',
      'A drawing program lets the user undo and redo actions. It uses two stacks, called undo and redo. When an action is carried out, it is pushed onto undo.',
      ('a', 'Describe what happens to the two stacks when the user clicks Undo and then clicks Redo.', S(4, 'Undo: the last action is popped from the undo stack', 'and pushed onto the redo stack', 'Redo: the action is popped from the redo stack', 'and pushed onto the undo stack again')),
      ('b', 'The user carries out actions A, B and C, clicks Undo twice, and then carries out action D. State the contents of the undo stack.', S(1, 'A, D (with D at the top)')),
      ('c', 'Explain why the redo stack should be emptied when D is carried out.', S(2, 'it holds B and C, which followed A', 'after D they no longer make sense, because they belong to a drawing that no longer exists')))
    A(QU, 1870, '2019 C1 Q12', 'a queue with priorities, built from ordinary queues; it links to scheduling in Component 2',
      'Patients in an emergency department are given a priority of 1 (most urgent), 2 or 3. A patient with a higher priority is always seen first. Patients with the same priority are seen in the order in which they arrived.',
      ('a', 'Explain why a single ordinary queue is not suitable.', S(1, 'patients would be seen only in order of arrival, so an urgent patient would have to wait')),
      ('b', 'A programmer uses three queues, one for each priority. Describe how the next patient is chosen.', S(2, 'the front of queue 1 is taken if it is not empty', 'if it is empty, queue 2 is tried and then queue 3')),
      ('c', 'These patients arrive, shown as name (priority): Ros (3), Sam (1), Tia (2), Uma (1), Vik (3). Nobody is seen until all five have arrived. State the order in which they are seen.', S(2, 'Sam, Uma, Tia', 'Ros, Vik')),
      ('d', 'Explain one problem that the patients with priority 3 may have, and suggest how it could be dealt with.', S(2, 'they may never be seen if urgent patients keep arriving', 'move a patient up a priority after a certain time')))
    many = ['if (count = 0) then', '    output "Queue is empty"', 'else', '    set p = front', '    for i = 1 to count', '        output queue[p]', '        set p = (p + 1) MOD size', '    next i', 'end if']
    assert out(many, {'queue': list('abcde'), 'front': 3, 'count': 4, 'size': 5}) == ['d', 'e', 'a', 'b'] and out(many, {'queue': [], 'front': 0, 'count': 0, 'size': 5}) == ['Queue is empty']
    A(QU, 1930, '2019 C1 Q12', 'a traversal of a queue that wraps round; adding and removing are learnt, but this has to be worked out',
      'A circular queue is held in the one-dimensional array queue, which has size elements, numbered from 0. The variable front holds the index of the first item and count holds the number of items in the queue. After the last element of the array, the queue goes on at element 0.',
      ('a', 'The array has 5 elements, front is 3 and count is 4. State the indexes of the items in the queue, in order.', S(2, '3, 4', '0, 1')),
      ('b', 'State an expression, using front, count and size, for the index of the last item in the queue.', S(2, 'front + count - 1', '(front + count - 1) MOD size')),
      ('c', 'Write an algorithm, in pseudo-code, that outputs every item in the queue, in order, without removing any. A message should be output if the queue is empty.', S(6, 'test for an empty queue and output a message', 'start a second pointer at front, so that front is not changed', 'loop count times', 'output the item at the pointer', 'add 1 to the pointer', 'use MOD size (or a selection) to go back to 0 after the last element')), expl=model(many))
    chk = ['set top = -1', 'set ok = TRUE', 'for i = 0 to len(text) - 1', '    set c = text[i]', '    if (c = "(" OR c = "[") then', '        set top = top + 1', '        set stack[top] = c', '    else if (c = ")" OR c = "]") then', '        if (top = -1) then', '            set ok = FALSE', '        else', '            set open = stack[top]', '            set top = top - 1', '            if ((c = ")" AND open <> "(") OR (c = "]" AND open <> "[")) then', '                set ok = FALSE', '            end if', '        end if', '    end if', 'next i', 'if (top <> -1) then', '    set ok = FALSE', 'end if', 'output ok']
    for t, w in (('(a[1]+b)', True), ('([)]', False), ('(()', False), ('())', False), ('', True), (')(', False)): assert out(chk, {'text': t, 'stack': [None] * 9}) == [w], t
    A(ST, 1970, '2018 C1 Q7', 'the use of a stack in syntax analysis written as an algorithm, with three ways to fail',
      'A string, held in the variable text, contains round brackets ( ) and square brackets [ ] as well as other characters. The brackets are correct if each closing bracket matches the last opening bracket that has not yet been closed, and no bracket is left open.\nWrite an algorithm, in pseudo-code, that uses a stack to output TRUE if the brackets are correct and FALSE if they are not. The stack should be held in an array called stack with a pointer called top. You can assume that the array is large enough and that text[i] gives the character at position i, starting at 0.',
      scheme=S(9, 'set the stack pointer to show an empty stack', 'loop through every character', 'when an opening bracket is found, move the pointer and store the bracket', 'when a closing bracket is found, test for an empty stack', 'remove the bracket at the top of the stack and move the pointer', 'compare the two brackets, so that ) matches ( and ] matches [', 'record FALSE when they do not match or the stack is empty', 'test that the stack is empty after the loop', 'ignore other characters and output one result'), expl=model(chk))
    A(ST, 1940, '2024 C1 Q7', 'two stacks used to build a queue: an unseen idea that has to be traced, costed and explained',
      'A programming language provides stacks but not queues. A programmer makes a queue from two stacks, called in and out.\nTo add an item, it is pushed onto in.\nTo remove an item, if out is empty, every item is popped from in and pushed onto out. An item is then popped from out.',
      ('a', 'The items A, B and C are added. One item is removed, D is added, and one more item is removed. Show the contents of both stacks at the end, with the top of each stack on the right.', S(3, 'the first removal moves all of the items, so that out holds C, B, A with A at the top, and A is removed', 'in holds D', 'out holds C, because B has been removed')),
      ('b', 'State the two items that were removed, and explain why this shows that the structure behaves as a queue.', S(2, 'A and then B', 'they are removed in the order in which they were added: first in, first out')),
      ('c', 'Explain why an item must not be moved from in to out while there are still items in out.', S(2, 'the items already in out were added earlier and should be removed first', 'items pushed on top of them would be removed before them')),
      ('d', 'A student says that removing an item is slow because all of the items are moved. Explain why, on average, it is not.', S(2, 'each item is moved from in to out once only', 'so most removals need only a single pop')))
    A(QU, 1950, '2020 C1 Q7', 'choosing structures for one system with several needs, as a banded answer',
      'A theme park is designing a system for its rides. Visitors join a virtual queue on their phones and are told when to go to the ride. Some visitors have a fast pass. A visitor can leave the queue at any time. Staff can cancel the last change that they made.\nDiscuss the data structures that would be suitable for this system.' + SYN,
      scheme=essay(9, 'Several structures are linked to the needs of the park, and at least one alternative is rejected with a reason.',
        'visitors should be served in the order in which they joined, so a queue (first in, first out) is suitable', 'a queue in an array needs a front and a rear pointer, and should be circular so that space is used again', 'an array has a fixed size, so the queue could become full on a busy day', 'a linked list can grow and shrink as visitors join and leave', 'a visitor who leaves from the middle can be removed from a linked list by changing one pointer', 'in an array, all of the visitors behind would have to be moved', 'fast pass visitors need a separate queue, or a priority for each visitor', 'if fast pass visitors always go first, others may wait for ever, so the two queues could take turns', 'a hash table with the ticket number as the key finds a visitor quickly', 'a record holds the ticket number, the time and the type of pass for each visitor', 'a stack is suitable for the changes made by staff, because the last change is cancelled first', 'the queue must be tested for empty and full to prevent errors'))
    pl = ['set top = -1', 'set rear = -1', 'for i = 0 to len(phrase) - 1', '    if (phrase[i] <> " ") then', '        set top = top + 1', '        set stack[top] = phrase[i]', '        set rear = rear + 1', '        set queue[rear] = phrase[i]', '    end if', 'next i', 'set front = 0', 'set same = TRUE', 'while (top >= 0 AND same = TRUE)', '    if (stack[top] <> queue[front]) then', '        set same = FALSE', '    end if', '    set top = top - 1', '    set front = front + 1', 'end while', 'output same']
    for t, w in (('nurses run', True), ('hello', False), ('abca', False), ('a', True)): assert out(pl, {'phrase': t, 'stack': [None] * 20, 'queue': [None] * 20}) == [w]
    A(ST, 1950, '2018 C1 Q7', 'both structures in one algorithm, with the reason for each; the pointers have to be handled in full',
      'A palindrome is a phrase that reads the same forwards and backwards when the spaces are ignored, such as "nurses run". A phrase in lower case letters and spaces is held in the variable phrase.\nWrite an algorithm, in pseudo-code, that uses a stack and a queue to output whether or not the phrase is a palindrome. The stack and the queue should be held in arrays with suitable pointers. You can assume that the arrays are large enough.',
      scheme=S(8, 'initialise the pointers of the stack and the queue', 'loop through the characters of the phrase', 'ignore the spaces', 'push each letter onto the stack, moving the pointer', 'add each letter to the queue, moving the rear pointer', 'loop to remove one letter from each structure, moving the top and front pointers', 'compare the two letters and record when they are different', 'output one suitable message after the second loop'), expl=model(pl, '\nThe stack gives the letters backwards and the queue gives them forwards.'))

def testing(B):
    A = Set(B, 'Testing and debugging', 'tetop').add
    TD, ER, TE, TT = 'Test data and dry runs', 'Errors', 'Testing', 'Trace tables'
    A(ER, 1640, '2024 C1 Q6', 'errors to classify from real lines of code; naming alone scores half',
      'Each of the following causes an error in a program. State whether it is a syntax error, an execution (run-time) error or a logic error, and give a reason.',
      ('a', 'A closing bracket is missing from the line: set area = (w + 2 * h', S(2, 'syntax error', 'the line breaks the rules of the language, so it cannot be translated')),
      ('b', 'The program calculates total / count when count is 0.', S(2, 'execution error', 'the line follows the rules but cannot be carried out while the program is running')),
      ('c', 'The program uses > in place of >=, so a customer who is exactly 18 is refused.', S(2, 'logic error', 'the program runs, but gives the wrong result')))
    A(TD, 1620, '2020 C1 Q11', 'choosing one value of each type for a stated rule',
      'A program accepts the weight of a suitcase in kilograms, as a whole number. Weights from 1 to 32 are accepted.',
      ('a', 'Give one example of each type of test data: normal, boundary and erroneous.', S(3, 'normal: any whole number from 2 to 31', 'boundary (extreme): 0, 1, 32 or 33', 'erroneous: a value of the wrong type, such as "ten", or one far outside the range, such as 500')),
      ('b', 'State the expected result for each of your examples.', S(1, 'all three are correct: accepted, or rejected with an error message, to match the value chosen')),
      ('c', 'Explain why the boundary values are the most likely to find a mistake.', S(1, 'programmers often confuse < with <=, and only a value at the edge of the range shows this')))
    A(TE, 1650, '2019 C1 Q4', 'the 2019 item as situations to identify',
      'Name the type of testing that is being described in each of the following.',
      ('a', 'The programmers of a new game play it themselves, in their own office, before anyone else sees it.', S(1, 'alpha testing')),
      ('b', 'A bank checks that a new system does everything in the specification before it pays the company that wrote it.', S(1, 'acceptance testing')),
      ('c', 'A few hundred customers use a new app on their own phones for a month before it goes on sale, and report any problems.', S(1, 'beta testing')),
      ('d', 'Explain one advantage of the type of testing in part (c) over the type in part (a).', S(2, 'the program is used on many different devices and in ways that the programmers did not expect', 'so errors are found that would not appear in the office')))
    gr = ['input mark', 'if (mark >= 40) then', '    output "Pass"', 'else if (mark >= 60) then', '    output "Merit"', 'else if (mark >= 80) then', '    output "Distinction"', 'else', '    output "Fail"', 'end if']
    assert [out(gr, None, [m])[0] for m in (30, 45, 70, 95)] == ['Fail', 'Pass', 'Pass', 'Pass']
    A(TD, 1750, '2020 C1 Q11', 'the 2020 dry run with a fault: two of the four messages can never be produced',
      'The algorithm below should output Pass for a mark from 40 to 59, Merit from 60 to 79, Distinction for 80 or more and Fail below 40.',
      ('a', 'State the output for each of these marks: 30, 45, 70, 95.', S(2, '30: Fail and 45: Pass', '70: Pass and 95: Pass')),
      ('b', 'Explain why Merit can never be output.', S(2, 'every mark of 60 or more is also 40 or more', 'so the first condition is true and the others are not tested')),
      ('c', 'Describe how to correct the algorithm without adding any new conditions.', S(2, 'test the conditions in the opposite order', '80 first, then 60, then 40')), code=number(gr))
    ob = ['set total = 0', 'for i = 1 to n', '    set total = total + mark[i]', 'next i', 'output total / n']
    A(TD, 1790, '2020 C1 Q11', 'the most common fault with arrays, found by a dry run; two different symptoms from one cause',
      'The array mark holds n values, in mark[0] to mark[n - 1]. The algorithm below should output their mean. It is run with n = 4 and the values 6, 8, 5, 9.',
      ('a', 'State the elements of the array that the algorithm reads, and explain why the program may stop with an error.', S(2, 'mark[1], mark[2], mark[3] and mark[4]', 'mark[4] does not exist')),
      ('b', 'In some languages the program does not stop, because mark[4] is read as 0. State the output in this case and the output that is expected.', S(2, 'output: 22 / 4 = 5.5', 'expected: 28 / 4 = 7')),
      ('c', 'State the correction that is needed.', S(1, 'line 2: for i = 0 to n - 1')),
      ('d', 'Give a value of n for which the corrected algorithm still fails, and describe how to prevent this.', S(2, 'n = 0, because it divides by 0', 'test for n = 0 before the division and output a message')), code=number(ob))
    lp = ['input n', 'while (n <> 1)', '    output n', '    set n = n - 2', 'end while']
    assert out(lp, None, [7]) == [7, 5, 3]
    A(TD, 1760, '2024 C1 Q6', 'a loop that ends for half of the inputs; the test data must show both cases',
      'The algorithm below is run.',
      ('a', 'State the output when 7 is input.', S(1, '7, 5, 3')),
      ('b', 'Describe what happens when 8 is input, and explain why.', S(3, 'the output is 8, 6, 4, 2, 0, -2 and so on', 'the loop never ends', 'n is always even, so it goes past 1 without being equal to it')),
      ('c', 'State a change to line 2 that would make the loop end for every positive whole number.', S(1, 'while (n > 1)')),
      ('d', 'A tester used only the values 3, 5 and 9. State what was wrong with this choice.', S(1, 'all of them are odd, so the case that fails was never tested')), code=number(lp))
    tk = ['input age', 'input student', 'set price = 10', 'if (age < 16 OR student = TRUE) then', '    set price = 6', 'end if', 'if (age >= 65) then', '    set price = 5', 'end if', 'output price']
    assert [out(tk, None, x)[0] for x in ([12, False], [30, True], [30, False], [70, True], [16, False], [65, False])] == [6, 6, 10, 5, 10, 5]
    A(TD, 1820, '2020 C1 Q11', 'a test plan built so that every route through the program is used; two inputs have to be combined',
      'The algorithm below calculates the price of a museum ticket in pounds. A test plan is needed.',
      ('a', 'Give four sets of test data (an age and TRUE or FALSE for student) that between them test every way in which the price can be decided. State the expected output for each.', S(4, 'an age below 16: 6', 'an age from 16 to 64 with student TRUE: 6', 'an age from 16 to 64 with student FALSE: 10', 'an age of 65 or more: 5')),
      ('b', 'State two boundary ages that should be tested, and the expected output for each when student is FALSE.', S(2, '16: 10 (accept 15: 6)', '65: 5 (accept 64: 10)')),
      ('c', 'A student aged 70 is charged £5. State whether this is an error in the program, giving a reason.', S(1, 'it cannot be decided from the program: the specification must say which price applies, although the lines run in the order that gives £5')), code=number(tk))
    A(TE, 1800, '2026 C1 Q7', 'the tools of an IDE applied to one fault each; the 2026 report has IDE items at about half marks',
      'A program that calculates wages runs without stopping, but some of the results are wrong. The programmer uses the debugging tools of an integrated development environment (IDE).',
      ('a', 'Explain how each of the following would help to find the error: (i) a breakpoint, (ii) stepping through the code, (iii) a variable watch.', S(6, 'a breakpoint stops the program at a chosen line', 'so that the programmer can go straight to the part where the error may be', 'stepping carries out one line at a time', 'so the programmer can see which route is taken through the selections and loops', 'a watch shows the value of a variable as the program runs', 'so the line at which it first becomes wrong can be found')),
      ('b', 'Explain why the error was not reported by the translator.', S(1, 'it is a logic error, and the code follows the rules of the language')))
    sw = ['input a', 'input b', 'while (b <> 0)', '    set r = a MOD b', '    set a = b', '    set b = r', 'end while', 'output a']
    assert out(sw, None, [90, 24]) == [6] and out(sw, None, [24, 90]) == [6] and out(sw, None, [9, 0]) == [9]
    A(TT, 1780, '2017 C1 Q10', 'a trace whose purpose is not obvious from the code, with a second run that explains itself',
      'The algorithm below is run and the values 90 and 24 are input.',
      ('a', 'Complete a trace table to show the values of r, a and b at the end of each pass through the loop.', S(3, 'pass 1: r = 18, a = 24, b = 18', 'pass 2: r = 6, a = 18, b = 6', 'pass 3: r = 0, a = 6, b = 0')),
      ('b', 'State the output and the purpose of the algorithm.', S(2, '6', 'it finds the largest number that divides exactly into both of the numbers (the highest common factor)')),
      ('c', 'Explain why the algorithm still works when the smaller number is input first.', S(2, 'when a is less than b, a MOD b is a', 'so the first pass only exchanges the two numbers')), code=number(sw))
    ld = ['set count = 0', 'set i = 0', 'while (i < n)', '    set j = i + 1', '    while (j < n)', '        if (seat[i] = seat[j]) then', '            set count = count + 1', '        end if', '        set j = j + 1', '    end while', '    set i = i + 1', 'end while', 'output count']
    assert out(ld, {'seat': [4, 9, 4, 4], 'n': 4}) == [3]
    A(TD, 1930, '2020 C1 Q11', 'a program that works on the obvious tests and over-counts on others; the case has to be found, explained and mended',
      'The algorithm below should output the number of seat numbers that have been booked more than once. It is tested with the data 4, 9, 4 and gives the correct output, 1.',
      ('a', 'State the output for the data 4, 9, 4, 4, and the output that is expected.', S(2, 'the output is 3', '1 is expected, because only seat 4 has been booked more than once')),
      ('b', 'Explain why the output is 3.', S(2, 'the algorithm counts pairs of equal values', 'the three 4s make three pairs: first and third, first and fourth, third and fourth')),
      ('c', 'The array is put into ascending order before the algorithm is run. Describe a simpler algorithm that would then give the correct output.', S(3, 'compare each value with the one before it in a single loop', 'when they are equal, and the value has not already been counted, add 1', 'for example, by also testing that the value two places before is different, or by using a flag that is reset when the value changes')),
      ('d', 'Explain why the first test gave a false sense of confidence.', S(1, 'a value that appears exactly twice makes exactly one pair, so the fault does not show')), code=number(ld))
    ct = ['input total', 'input people', 'set each = total / people', 'set each = round(each)', 'output each * people']
    A(TD, 1910, '2019 C1 Q11', 'one input that crashes and one that loses money: an execution error and a logic error in five lines',
      'The algorithm below is part of an app that shares a bill, in pence, between friends. Each person pays a whole number of pence. The function round gives the nearest whole number. The output is the total amount collected.',
      ('a', 'State the output when total is 1000 and people is 3, and explain the problem that this shows.', S(3, 'each = 333', 'the output is 999', 'one penny of the bill has not been paid')),
      ('b', 'State a value of people that causes an execution error, and explain why.', S(2, '0', 'the program tries to divide by 0')),
      ('c', 'The app must always collect exactly the right amount, with no one paying more than one penny more than anyone else. Describe how DIV and MOD can be used to do this.', S(3, 'everyone pays total DIV people', 'total MOD people gives the number of pence left over', 'that number of people each pay one penny more')), code=number(ct))
    assert round(1000 / 3) * 3 == 999
    rt = ['set best = 0', 'set start = 0', 'for i = 0 to n - 1', '    set sum = 0', '    for j = i to n - 1', '        set sum = sum + profit[j]', '        if (sum > best) then', '            set best = sum', '            set start = i', '            set finish = j', '        end if', '    next j', 'next i', 'output best']
    assert out(rt, {'profit': [3, -5, 4, 2, -1, 6, -8], 'n': 7}) == [11] and out(rt, {'profit': [-3, -1], 'n': 2}) == [0]
    A(TD, 1960, '2023 C1 Q5', 'the purpose of an unseen algorithm found from test data, and then the kind of data that breaks it',
      'The array profit holds the daily profit of a market stall, in pounds, for n = 7 days: 3, -5, 4, 2, -1, 6, -8. The algorithm below is run.',
      ('a', 'State the values of sum in the inner loop when i is 2.', S(2, '4, 6, 5', '11, 3')),
      ('b', 'State the final values of best, start and finish.', S(2, 'best = 11', 'start = 2 and finish = 5')),
      ('c', 'State the purpose of the algorithm.', S(2, 'it finds the series of days in a row', 'that has the largest total profit')),
      ('d', 'Give an example of data for which the output is misleading, and state one change that would correct this.', S(2, 'every day makes a loss, such as -3, -1, for which the output is 0', 'set best to profit[0] at the start')),
      ('e', 'State the growth rate of the time performance, using Big O notation.', S(1, 'O(n²)')), code=number(rt))
    A(TE, 1940, '2019 C1 Q4', 'a banded answer: a plan of testing for a system where failure matters, across the whole life of the software',
      'A company is writing software that will control the traffic lights in a city. It will be used by the staff of the city council.\nDiscuss how the software should be tested, from the time when the first module is written until the council accepts the system.' + SYN,
      scheme=essay(9, 'The stages are in a sensible order, each has a purpose, and the safety of the city is used in the argument.',
        'each module is tested on its own by its programmer as it is written', 'dry runs and trace tables can find logic errors before the program is run', 'normal, boundary and erroneous data are used, with expected results written in advance', 'white box testing makes sure that every route through the code is used', 'the modules are then tested together, because errors can appear where they meet', 'black box testing checks the outputs against the specification without looking at the code', 'alpha testing is carried out inside the company, using a simulation of the roads and not real traffic', 'the system is tested with heavy loads and with failures, such as a broken sensor or a power cut', 'the lights must fail safely, for example by showing red in every direction', 'beta testing uses a few real junctions, or council staff, before the whole city', 'acceptance testing by the council checks that every requirement has been met', 'after each correction, earlier tests are repeated, because a change can cause new errors', 'testing can show that errors exist but cannot prove that there are none'))
