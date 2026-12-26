"""Component 1: more first-step (B) exam questions, and legal questions at A, added on 26 December 2026.
The grade pages use exam-style questions only, and these topics had almost none at B: the easy ones were short drills."""
import pseudo
from more import S, Set
from runs import out, model, number, table
from t_c1_theory2 import fn
from t_struct import tree_svg, order
from t_c1_theory2 import build

ff = lambda ls: [l.replace('declare function', 'function').replace('endfunction', 'end function') for l in ls if l != 'startfunction']

def register(B):
    recursion(B); searching(B); sorting(B); rest(B); legal(B)

def recursion(B):
    A = Set(B, 'Recursion', 'refir').add
    R, T, H = 'Recursion', 'Recursion traces', 'Recursion theory'
    A(H, 1580, '2019 C1 Q9', 'the three ideas that every recursion question uses',
      'Some problems can be solved with a recursive function.',
      ('a', 'Explain what is meant by a recursive function.', S(1, 'a function that calls itself')),
      ('b', 'Explain what is meant by the base case, and why it is needed.', S(2, 'a case in which the function does not call itself', 'without it, the calls would never end')),
      ('c', 'State one advantage and one disadvantage of recursion compared with a loop.', S(2, 'advantage: the code can be shorter and closer to the problem', 'disadvantage: it uses more memory, because each call is stored on the stack')))
    tw = ['declare function f(n)', 'startfunction', '    if (n = 0) then', '        return 3', '    else', '        return f(n - 1) + 2', '    end if', 'endfunction']; assert fn(tw, 'f(4)') == [11]
    A(T, 1610, '2024 C1 Q3', 'one chain of calls with addition; the values are found on the way back',
      'Below is a recursive function.',
      ('a', 'State the value returned by f(0).', S(1, '3')),
      ('b', 'State the value returned by f(4), showing each call that is made.', S(3, 'f(4) calls f(3), f(2), f(1) and f(0)', 'the values returned are 3, 5, 7, 9', '11')),
      ('c', 'State the number of times that the function is called altogether for f(4).', S(1, '5')), code=number(ff(tw)))
    db = ['declare function grow(n)', 'startfunction', '    if (n = 1) then', '        return 5', '    else', '        return 2 * grow(n - 1)', '    end if', 'endfunction']; assert fn(db, 'grow(4)') == [40]
    A(R, 1640, '2019 C1 Q9', 'a recursive rule linked to a real situation: the meaning of each line is asked for',
      'A colony starts with 5 bacteria in hour 1. The number doubles every hour. The function below returns the number of bacteria in hour n.',
      ('a', 'State the line that shows the starting number of bacteria.', S(1, 'line 3')),
      ('b', 'Explain what line 5 means in this situation.', S(1, 'the number in any hour is twice the number in the hour before')),
      ('c', 'State the value returned by grow(4), showing your working.', S(2, '5, 10, 20', '40')),
      ('d', 'State what is wrong with the call grow(0).', S(1, 'n is never equal to 1, so the calls never end (stack overflow)')), code=number(ff(db)))
    cd = ['procedure blast(n)', '    output n', '    if (n > 0) then', '        call blast(n - 1)', '    end if', 'end procedure']
    A(T, 1590, '2019 C1 Q9', 'output from a recursive procedure with nothing to add up',
      'Below is a recursive procedure.',
      ('a', 'State the output of blast(3).', S(2, '3, 2', '1, 0')),
      ('b', 'State which line contains the recursive call.', S(1, 'line 4')),
      ('c', 'Write a loop that gives the same output as blast(3).', S(2, 'a loop that counts down from 3 to 0', 'output the counter in each pass')), code=number(cd))
    A(R, 1650, '2024 C1 Q3', 'two short functions to judge: only one of them ends',
      'Two functions are shown below. Both are called with n = 5.\nFunction 1:\nfunction p(n)\n    if (n <= 1) then\n        return 1\n    end if\n    return n + p(n - 2)\nend function\nFunction 2:\nfunction q(n)\n    if (n = 2) then\n        return 1\n    end if\n    return n + q(n - 2)\nend function',
      ('a', 'State the value returned by p(5).', S(2, 'the calls are p(5), p(3) and p(1)', '5 + 3 + 1 = 9')),
      ('b', 'Explain why q(5) never returns a value.', S(2, 'n takes the values 5, 3, 1, -1 and so on', 'so it is never equal to 2 and the base case is not reached')),
      ('c', 'Explain why the condition in function 1 is safer.', S(1, 'it uses <=, so it is true for every value at or below 1, even if n goes past it')))
    mx = ['declare function m(k)', 'startfunction', '    if (k = 1) then', '        return a[0]', '    end if', '    set rest = m(k - 1)', '    if (a[k - 1] < rest) then', '        return a[k - 1]', '    else', '        return rest', '    end if', 'endfunction']
    assert fn(mx, 'm(4)', {'a': [9, 4, 7, 6]}) == [4]
    A(T, 1690, '2018 C1 Q8', 'a recursive function on an array, with its values given back one element at a time',
      'The array a holds 9, 4, 7, 6, from index 0 to index 3. The function below is called with m(4).',
      ('a', 'State the value returned by each of m(1), m(2), m(3) and m(4).', S(3, 'm(1) = 9', 'm(2) = 4 and m(3) = 4', 'm(4) = 4')),
      ('b', 'State the purpose of the function.', S(1, 'it finds the smallest value in the first k elements of the array')),
      ('c', 'State the change that would make it find the largest value.', S(1, 'change < to > in line 6')), code=number(ff(mx)))
    A(H, 1660, '2018 C1 Q8', 'the order in which calls start and finish',
      'A function is called with rec(3). It calls rec(2), which calls rec(1). rec(1) is the base case.',
      ('a', 'State the order in which the three calls start.', S(1, 'rec(3), rec(2), rec(1)')),
      ('b', 'State the order in which they finish.', S(1, 'rec(1), rec(2), rec(3)')),
      ('c', 'State the data structure that is used to store the details of the calls, and explain why it is suitable.', S(2, 'a stack', 'the last call to start is the first to finish')))

def searching(B):
    A = Set(B, 'Searching algorithms', 'sefir').add
    R, T, W = 'Search traces', 'Algorithm theory', 'Writing algorithms'
    L = [4, 9, 13, 22, 30, 37, 45]
    def bs(L, t):
        lo, hi, v = 0, len(L) - 1, []
        while lo <= hi:
            m = (lo + hi) // 2; v.append(L[m])
            if L[m] == t: break
            if L[m] < t: lo = m + 1
            else: hi = m - 1
        return v
    assert bs(L, 37) == [22, 37] and bs(L, 30) == [22, 37, 30] and bs(L, 9) == [22, 9]
    A(R, 1600, '2020 C1 Q10', 'both searches on one list, counted',
      'The array contains 4, 9, 13, 22, 30, 37, 45. The number 30 is to be found.',
      ('a', 'State the numbers that are examined, in order, by a linear search.', S(1, '4, 9, 13, 22, 30')),
      ('b', 'State the numbers that are examined, in order, by a binary search.', S(2, '22, 37', '30')),
      ('c', 'State which search examines fewer numbers when 4 is to be found, giving the number for each.', S(2, 'linear search: 1', 'binary search: 3')))
    assert len(bs(L, 4)) == 3
    ls = ['input name', 'set i = 0', 'set found = FALSE', 'while (i < n AND found = FALSE)', '    if (list[i] = name) then', '        set found = TRUE', '    end if', '    set i = i + 1', 'end while', 'output found']
    assert out(ls, {'list': ['Ed', 'Mo', 'Pat'], 'n': 3}, ['Mo']) == [True] and out(ls, {'list': ['Ed', 'Mo', 'Pat'], 'n': 3}, ['Al']) == [False]
    A(W, 1650, '2020 C1 Q10', 'a linear search to complete: four blanks, each a decision that the full algorithm needs',
      'The algorithm below is a linear search. Four parts have been left out.',
      ('a', 'State what should be written at (A), (B), (C) and (D).', S(4, '(A) FALSE', '(B) i < n', '(C) TRUE', '(D) i + 1')),
      ('b', 'Explain the purpose of the variable found.', S(2, 'it records whether the name has been found', 'so that the loop can stop early and the correct result is output')),
      code=number(['input name', 'set i = 0', 'set found = (A)', 'while ( (B) AND found = FALSE)', '    if (list[i] = name) then', '        set found = (C)', '    end if', '    set i = (D)', 'end while', 'output found']))
    A(T, 1630, '2018 C1 Q12', 'true or false statements on the two searches; each false one has to be put right',
      'State whether each statement is true or false. If it is false, explain why.',
      ('a', 'A linear search can be used on a list that is not in order.', S(1, 'true')),
      ('b', 'A binary search always needs fewer comparisons than a linear search.', S(2, 'false', 'if the item is at the beginning of the list, a linear search finds it first')),
      ('c', 'If the number of items is doubled, a binary search needs about twice as many comparisons.', S(2, 'false', 'it needs only one more comparison')))
    A(R, 1660, '2020 C1 Q10', 'low, high and mid in a table, for a small list of strings',
      'The array fruit holds Apple, Cherry, Fig, Kiwi, Mango, Pear, Plum, from index 0 to index 6. A binary search is used to find Mango.',
      ('a', 'Complete the table in Figure 1.', S(3, 'pass 1: low 0, high 6, mid 3, Kiwi', 'pass 2: low 4, high 6, mid 5, Pear', 'pass 3: low 4, high 4, mid 4, Mango')),
      ('b', 'Explain how the program can decide whether Mango comes before or after Kiwi.', S(1, 'the strings are compared by the codes of their characters: M has a greater code than K')), diagram=table(['Pass', 'low', 'high', 'mid', 'Item'], [[1, 0, 6, '', ''], [2, '', '', '', ''], [3, '', '', '', '']], 'Figure 1'))
    assert bs(['Apple', 'Cherry', 'Fig', 'Kiwi', 'Mango', 'Pear', 'Plum'], 'Mango') == ['Kiwi', 'Pear', 'Mango']
    A(T, 1590, '2018 C1 Q12', 'halving counted by repeated division',
      'A binary search is used on a list of 32 000 names.',
      ('a', 'State approximately how many names are left after (i) one comparison and (ii) three comparisons.', S(2, '(i) 16 000', '(ii) 4000')),
      ('b', 'State the greatest number of comparisons that a linear search of the same list could need.', S(1, '32 000')),
      ('c', 'State what must be done to the list before a binary search can be used, if the names are in the order in which they were typed.', S(1, 'it must be sorted into alphabetical order')))
    ct = ['input target', 'set count = 0', 'for i = 0 to n - 1', '    if (size[i] = target) then', '        set count = count + 1', '    end if', 'next i', 'output count']; assert out(ct, {'size': [6, 8, 6, 7, 6], 'n': 5}, [6]) == [3]
    A(R, 1610, '2020 C1 Q10', 'a search that counts, followed and then explained',
      'The array size holds the shoe sizes 6, 8, 6, 7, 6. The algorithm below is run with n = 5 and 6 is input.',
      ('a', 'State the output.', S(1, '3')), ('b', 'State the output if 9 is input.', S(1, '0')),
      ('c', 'Explain why the loop must not stop when the first match is found.', S(1, 'there may be more matches later in the array, and all of them must be counted')), code=number(ct))

def sorting(B):
    A = Set(B, 'Sorting algorithms', 'sofir').add
    R, T, W = 'Sort traces', 'Algorithm theory', 'Writing algorithms'
    def passes(a):
        a = a[:]; o = []
        for i in range(len(a) - 1):
            for j in range(len(a) - 1 - i):
                if a[j] > a[j + 1]: a[j], a[j + 1] = a[j + 1], a[j]
            o.append(a[:])
        return o
    assert passes([7, 3, 9, 2]) == [[3, 7, 2, 9], [3, 2, 7, 9], [2, 3, 7, 9]]
    A(R, 1600, '2022 C1 Q10', 'a bubble sort on four numbers, one pass for each mark',
      'A bubble sort is used to put 7, 3, 9, 2 into ascending order.',
      ('a', 'Show the list after each of the three passes.', S(3, '3, 7, 2, 9', '3, 2, 7, 9', '2, 3, 7, 9')),
      ('b', 'State the number that is certain to be in its final place after the first pass, giving a reason.', S(2, '9', 'the largest number is moved to the end in the first pass')))
    A(R, 1620, '2023 C1 Q10', 'an insertion sort by hand, with the sorted part marked',
      'An insertion sort is used to put 5, 8, 2, 6 into ascending order.',
      ('a', 'Show the list after each item has been inserted.', S(3, '5, 8, 2, 6 (8 does not move)', '2, 5, 8, 6', '2, 5, 6, 8')),
      ('b', 'State which part of the list is in order after the second item has been inserted.', S(1, 'the first two items')))
    A(T, 1630, '2021 C1 Q10', 'quicksort described with the correct words',
      'A quicksort is used to sort a list of names.',
      ('a', 'Explain what is meant by the pivot.', S(1, 'an item that is chosen so that the others can be compared with it')),
      ('b', 'Describe what happens to the other items in the list.', S(2, 'items that are smaller than the pivot go to its left, and larger ones go to its right', 'the same method is then used on each part')),
      ('c', 'State when the process stops.', S(1, 'when each part has one item or none')))
    A(T, 1650, '2020 C1 Q1', 'memory and time for three sorts put into a table',
      'Complete Figure 1 with the growth rate of the time performance of each sort for a list in random order, using Big O notation.',
      scheme=S(3, 'bubble sort: O(n²)', 'insertion sort: O(n²)', 'quicksort: O(n log n)'), diagram=table(['Sort', 'Time performance'], [['Bubble sort', ''], ['Insertion sort', ''], ['Quicksort', '']], 'Figure 1'))
    sw = ['for i = 0 to n - 2', '    if (list[i] > list[i + 1]) then', '        set temp = list[i]', '        set list[i] = list[i + 1]', '        set list[i + 1] = temp', '    end if', 'next i']
    L = [6, 1, 8, 5]; pseudo.run(sw, {'list': L, 'n': 4}); assert L == [1, 6, 5, 8]
    A(R, 1640, '2022 C1 Q10', 'one pass in code: what each line does, and why one pass is not enough',
      'The array list holds 6, 1, 8, 5 and n is 4. The algorithm below is one pass of a bubble sort.',
      ('a', 'Show the contents of the array after the algorithm has been run.', S(2, '1, 6', '5, 8')),
      ('b', 'Explain why the variable temp is needed.', S(1, 'without it, list[i] would be overwritten and its value would be lost')),
      ('c', 'Explain why the loop ends at n - 2 and not at n - 1.', S(1, 'list[i + 1] would not exist when i is n - 1')),
      ('d', 'State what must be added so that the whole list is always sorted.', S(1, 'an outer loop that repeats the passes')), code=number(sw))
    A(T, 1610, '2020 C1 Q1', 'reasons for sorting, and the choice for a small list',
      'A teacher\'s program holds the names and marks of 25 pupils.',
      ('a', 'Give two reasons why the program might sort this data.', S(2, 'to print the names in alphabetical order, or the marks in order', 'so that a binary search can be used to find a pupil')),
      ('b', 'A programmer uses a bubble sort. Explain why this is a reasonable choice for this program, although it is not the fastest algorithm.', S(2, 'it is simple to write and to test', 'with only 25 items, any sort would take a very short time')))
    A(W, 1680, '2022 C1 Q10', 'lines of a bubble sort to put back in order',
      'The lines below belong to a bubble sort, but they are in the wrong order.\nP: next i\nQ: for j = 0 to n - 2 - i\nR: if (list[j] > list[j + 1]) then exchange list[j] and list[j + 1]\nS: for i = 0 to n - 2\nT: next j',
      ('a', 'State the correct order of the lines.', S(3, 'S, then Q', 'R in the middle', 'T, then P')),
      ('b', 'State the change to line R that would sort the list into descending order.', S(1, 'change > to <')))
    srt = ['for i = 0 to n - 2', '    for j = 0 to n - 2 - i', '        if (list[j] > list[j + 1]) then', '            set t = list[j]', '            set list[j] = list[j + 1]', '            set list[j + 1] = t', '        end if', '    next j', 'next i']
    L = [5, 4, 3, 9, 1]; pseudo.run(srt, {'list': L, 'n': 5}); assert L == [1, 3, 4, 5, 9]

def rest(B):
    A = Set(B, 'Object-oriented programming', 'oofir').add
    C, I, T = 'Classes and objects', 'Inheritance and polymorphism', 'Object-oriented terms'
    A(T, 1610, '2021 C1 Q9', 'class, object, attribute and method, matched with one example',
      'A program for a car park has a class called Car. Each car has a registration number and an arrival time. The program can calculate the fee for a car. The car with registration AB12 CDE is in the car park now.',
      ('a', 'State whether each of the following is a class, an object, an attribute or a method: (i) Car, (ii) arrival time, (iii) calculate the fee, (iv) the car with registration AB12 CDE.', S(4, '(i) class', '(ii) attribute', '(iii) method', '(iv) object')),
      ('b', 'Explain the difference between a class and an object.', S(2, 'a class is a template that describes the attributes and methods', 'an object is one instance of the class, with its own values')))
    A(I, 1650, '2021 C1 Q9', 'inheritance read from a small diagram in words',
      'The class Shape has the attribute colour and the method move(). The class Circle inherits from Shape and adds the attribute radius.',
      ('a', 'List the attributes and methods of a Circle object.', S(2, 'attributes: colour and radius', 'method: move()')),
      ('b', 'State whether a Shape object has a radius, giving a reason.', S(1, 'no, inheritance works in one direction only: from the parent to the subclass')),
      ('c', 'Explain one advantage of inheritance, using this example.', S(2, 'colour and move() are written once in Shape', 'and can be used by Circle and by other shapes, such as Square')))
    A(C, 1660, '2020 C1 Q9', 'calls of a constructor and of methods written from the first line of the class',
      'The class Lamp has a constructor, new(room, power), and the methods switchOn(), switchOff() and getPower(), which returns the power in watts.',
      ('a', 'Write a statement that creates an object called hall, for the room "Hall" with a power of 9 watts.', S(2, 'set hall = new Lamp( )', 'with the parameters "Hall" and 9 in this order')),
      ('b', 'Write statements that switch this lamp on and then output its power.', S(2, 'call hall.switchOn()', 'output hall.getPower()')),
      ('c', 'State the purpose of a constructor.', S(1, 'it is run when an object is created, and gives its attributes their first values')))
    A(T, 1640, '2020 C1 Q9', 'private and public, and the reason for each',
      'In a class called Account, the attribute balance is private and the method deposit() is public.',
      ('a', 'Explain what private and public mean in this class.', S(2, 'private: balance can be used only by the methods of the class', 'public: deposit() can be called from any part of the program')),
      ('b', 'State the name of the principle of keeping data and methods together and protecting the data.', S(1, 'encapsulation')),
      ('c', 'Explain why this is important for a bank account.', S(1, 'other code cannot set the balance to a wrong value by mistake')))
    A = Set(B, 'Complexity and Big O', 'cxfir').add
    G, V = 'Growth rates', 'Big O of a given algorithm'
    A(G, 1590, '2023 C1 Q3', 'the everyday meaning of each growth rate',
      'State the growth rate, using Big O notation, that fits each description.',
      ('a', 'The time is the same for any amount of data.', S(1, 'O(1)')), ('b', 'The time doubles when the data doubles.', S(1, 'O(n)')),
      ('c', 'The time is multiplied by four when the data doubles.', S(1, 'O(n²)')), ('d', 'One more step is needed when the data doubles.', S(1, 'O(log n)')))
    A(G, 1630, '2018 C1 Q12', 'known algorithms matched with their growth rates',
      'State the growth rate of the time performance of each of these in the worst case, using Big O notation.',
      ('a', 'A linear search.', S(1, 'O(n)')), ('b', 'A binary search.', S(1, 'O(log n)')), ('c', 'A bubble sort.', S(1, 'O(n²)')), ('d', 'A merge sort.', S(1, 'O(n log n)')),
      ('e', 'Reading the element of an array at a given index.', S(1, 'O(1)')))
    A(V, 1660, '2024 C1 Q10', 'a count of instructions with every step given, before the full version',
      'The algorithm below is run on an array with n elements.',
      ('a', 'State the number of times that (i) line 1, (ii) line 3 and (iii) line 5 are carried out.', S(3, '(i) once', '(ii) n times', '(iii) once')),
      ('b', 'State the growth rate of the time performance, using Big O notation, giving a reason.', S(2, 'O(n)', 'the instruction in the loop is carried out n times, and the others do not depend on n')),
      code=number(['set total = 0', 'for i = 0 to n - 1', '    set total = total + myArray[i]', 'next i', 'output total']))
    A = Set(B, 'Stacks and queues', 'sqfir').add
    A('Stacks', 1590, '2018 C1 Q7', 'push and pop on paper, with one attempt too many',
      'A stack is empty. These operations are carried out: push 4, push 9, pop, push 6, push 2, pop, pop.',
      ('a', 'State the three values that are popped, in order.', S(2, '9', '2 and then 6')),
      ('b', 'State what is left in the stack.', S(1, '4')),
      ('c', 'Explain what happens if two more items are popped.', S(2, '4 is popped, and the stack is then empty', 'the second pop causes an error (underflow), or a message is output')))
    A('Queues', 1600, '2019 C1 Q12', 'the same operations on a queue, so that the two orders can be compared',
      'A queue is empty. These operations are carried out: add 4, add 9, remove, add 6, add 2, remove, remove.',
      ('a', 'State the three values that are removed, in order.', S(2, '4', '9 and then 6')),
      ('b', 'State what is left in the queue.', S(1, '2')),
      ('c', 'State the terms that describe the order in which items leave (i) a queue and (ii) a stack.', S(2, '(i) first in, first out (FIFO)', '(ii) last in, first out (LIFO)')))
    s, q, o1, o2 = [], [], [], []
    for x in (4, 9, 0, 6, 2, 0, 0): (s.append(x), q.append(x)) if x else (o1.append(s.pop()), o2.append(q.pop(0)))
    assert (o1, s, o2, q) == ([9, 2, 6], [4], [4, 9, 6], [2])
    A('Queues', 1660, '2024 C1 Q7', 'the algorithm for adding, with each line explained',
      'The algorithm below adds an item to a queue that is held in an array with size elements. The variable rear holds the index of the last item.',
      ('a', 'Explain the purpose of line 1.', S(1, 'it tests whether the last element of the array is already in use, so that nothing is stored past the end')),
      ('b', 'Explain why line 4 comes before line 5.', S(1, 'rear must move to the next free element first, otherwise the last item would be overwritten')),
      ('c', 'State the variable that is changed when an item is removed from the queue.', S(1, 'front')), code=number(['if (rear = size - 1) then', '    output "Queue is full"', 'else', '    set rear = rear + 1', '    set queue[rear] = item', 'end if']))
    A('Stacks', 1670, '2018 C1 Q7', 'peek: an operation that looks but does not remove',
      'A stack is held in the array stack, and top holds the index of the item at the top, or -1 when the stack is empty.',
      ('a', 'Write an algorithm, in pseudo-code, that outputs the item at the top of the stack without removing it. A message should be output if the stack is empty.', S(3, 'test whether top is -1 and output a message', 'otherwise output stack[top]', 'do not change top')),
      ('b', 'State the extra line that would be needed to remove the item.', S(1, 'set top = top - 1')))
    A = Set(B, 'Trees', 'trfir').add
    r = build([45, 20, 70, 30, 60, 90]); assert order(r, 'in') == [20, 30, 45, 60, 70, 90]
    A('Binary trees', 1600, '2026 C1 Q9', 'the vocabulary of a tree, read from a figure',
      'Figure 1 shows a binary search tree.',
      ('a', 'State the root and the leaves of the tree.', S(2, 'root: 45', 'leaves: 30, 60 and 90')),
      ('b', 'List the nodes that are examined in a search for 60.', S(1, '45, 70, 60')),
      ('c', 'The number 25 is added. State the node that it is joined to, and on which side.', S(2, '30', 'on the left')),
      ('d', 'State the output of an in-order traversal of the tree before 25 is added.', S(1, '20, 30, 45, 60, 70, 90')), diagram=tree_svg(r))
    A('Tree traversals', 1660, '2021 C1 Q7', 'three traversals of one small tree, with the use of the ordered one',
      'The letters M, D, S, A, G, V are added, in this order, to an empty binary search tree. Letters that come earlier in the alphabet go to the left.',
      ('a', 'State the output of (i) a pre-order, (ii) an in-order and (iii) a post-order traversal.', S(3, '(i) M, D, A, G, S, V', '(ii) A, D, G, M, S, V', '(iii) A, G, D, V, S, M')),
      ('b', 'State which traversal outputs the letters in alphabetical order.', S(1, 'in-order')))
    t = build(list('MDSAGV')); assert ''.join(order(t, 'pre')) == 'MDAGSV' and ''.join(order(t, 'post')) == 'AGDVSM'

def legal(B):
    A = Set(B, 'Legal and ethical issues', 'lefir').add
    LS, ET = 'Legislation scenarios', 'Ethics'
    A(LS, 1830, '2022 C1 Q12', 'the rights of one person set against what a company says; each reply has to be judged',
      'Mei asks an online shop for a copy of all the data that it holds about her. The shop replies: "We do not have to give you this. It would take too long, and the data belongs to us."',
      ('a', 'Explain why the shop is wrong.', S(2, 'the Data Protection Act 2018 gives a person the right to see personal data that is held about them', 'this applies whoever collected the data, and the shop must reply within a set time (one month)')),
      ('b', 'Mei finds that her address is wrong and that the shop has recorded her as "difficult". State what she can ask the shop to do about each.', S(2, 'correct the address (the right to have wrong data put right)', 'explain or remove the comment, or object to it, if it is unfair or not needed')),
      ('c', 'State one kind of data that the shop could refuse to delete, giving a reason.', S(1, 'records of her payments, because they must be kept for tax or legal reasons')))
    A(LS, 1850, '2024 C1 Q2', 'the powers of the state against privacy: both sides of one Act',
      'The Investigatory Powers Act 2016 lets certain bodies obtain data about how people use the internet.',
      ('a', 'Describe what the Act requires an internet service provider to do.', S(2, 'keep a record of the websites and services to which its customers connect, for up to 12 months', 'and give it to certain bodies, such as the police, when it is lawfully requested')),
      ('b', 'Explain one argument for the Act and one argument against it.', S(2, 'for: it helps to find people who are planning serious crimes', 'against: data is kept about everyone, most of whom have done nothing wrong, which is a loss of privacy')),
      ('c', 'Explain how the Act protects people against misuse of these powers.', S(1, 'a warrant is needed to read the contents of messages, and it must be approved by a judge')))
    A(ET, 1780, '2023 C1 Q12', 'effects on the environment sorted into the life of a device: making, using and throwing away',
      'A school replaces its 300 computers every three years.',
      ('a', 'Describe one harmful effect on the environment at each stage: making the computers, using them and throwing them away.', S(3, 'making: metals are mined and a lot of energy and water is used', 'using: electricity is used, and much of it may come from burning fuel', 'throwing away: poisonous materials can leak into the ground')),
      ('b', 'Suggest two ways in which the school could reduce these effects, and state one disadvantage of one of them.', S(3, 'keep the computers for longer, or replace only the parts that are slow', 'give old computers to a charity or a recycling company', 'disadvantage: older computers may run new software slowly or stop receiving security updates')))
    A(ET, 1800, '2022 C1 Q13', 'a clash between a manager and a professional duty, short enough for four or five marks',
      'A programmer finds that a program for a chemist sometimes prints the wrong dose on a label. The manager says: "It happens once in ten thousand labels. We will correct it next year."',
      ('a', 'Explain what the programmer should do, and why.', S(3, 'report the fault in writing and ask for the program to be corrected at once or withdrawn', 'a wrong dose could seriously harm a patient', 'a professional code of conduct puts the safety of the public before the wishes of an employer')),
      ('b', 'Explain why the number of errors, once in ten thousand, does not make the fault acceptable.', S(1, 'chemists print millions of labels, so many patients would be given a wrong dose')),
      ('c', 'State one step that the company should have taken before the program was sold.', S(1, 'thorough testing of the calculation of doses, including acceptance testing by chemists')))
