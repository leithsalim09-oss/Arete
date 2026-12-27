"""Component 1 at grade A*, first part, added on 27 December 2026 so that several S papers in a row can be sat on one topic.
Programs, objects, recursion, searching, graphs, Big O and data structures. Every listing and every model answer is run here."""
import itertools, math, re
import pseudo
from more import S, SYN, Set, essay
from runs import out, model, table, sp
from t_race_b1_2 import kit

def register(B):
    procedures(B); objects(B); recursion(B); searching(B); graphs(B); bigo(B); structures(B)

def procedures(B):
    Q = kit(B, 'Procedural programming', 'rs_proc'); PP, PL = 'Procedural programming', 'Parameters, lifetime and scope'
    v = ['declare function valid(digit)', '    set total = 0', '    for i = 0 to 12', '        if (i MOD 2 = 0) then', '            set total = total + digit[i]', '        else', '            set total = total + 3 * digit[i]', '        end if', '    next i', '    if (total MOD 10 = 0) then', '        return TRUE', '    end if', '    return FALSE', 'end function']
    m = ['set tries = 0', 'set ok = FALSE', 'while (tries < 3 AND ok = FALSE)', '    for i = 0 to 12', '        input code[i]', '    next i', '    set ok = valid(code)', '    set tries = tries + 1', 'end while', 'if (ok = TRUE) then', '    output "Accepted"', 'else', '    output "Enter by hand"', 'end if']
    good = [int(c) for c in '9780306406157']; bad = good[:]; bad[3] += 1
    assert out(v + m, {'code': [0] * 13}, bad + good) == ['Accepted'] and out(v + m, {'code': [0] * 13}, bad * 3) == ['Enter by hand']
    Q(PP, 1940, '2018 C1 Q10', 'a tested rule goes into a function, then a main program has to limit the number of attempts', 'A barcode has 13 digits. A reader checks it as follows. The first, third, fifth and every other odd-placed digit is multiplied by 1. The second, fourth and every other even-placed digit is multiplied by 3. The results are added together. The barcode is valid only if the total can be divided exactly by 10.',
      ('a', 'Write a function, in pseudo-code, that is given an array holding the 13 digits of a barcode, with indexes from 0 to 12, and returns TRUE if the barcode is valid and FALSE if it is not.', 5, 'a function with the array as a parameter|a total set to 0 and a loop through all 13 digits|a correct test for which digits are multiplied by 3|add the correct value to the total|use MOD 10 to return TRUE or FALSE'),
      ('b', 'Write a main program that inputs a barcode one digit at a time and uses your function to check it. A barcode that is not valid is input again, up to three attempts in all. The program should then output "Accepted" or "Enter by hand".', 4, 'input 13 digits into an array inside a loop for the attempts|call the function and store or test its result|the loop ends when a barcode is valid or after three attempts|output the correct message in both cases'), expl=model(v + m))
    c = ['declare procedure giveChange(amount)', '    for i = 0 to 7', '        set number = amount DIV coin[i]', '        if (number > stock[i]) then', '            set number = stock[i]', '        end if', '        if (number > 0) then', '            output number , coin[i]', '            set stock[i] = stock[i] - number', '            set amount = amount - number * coin[i]', '        end if', '    next i', '    if (amount > 0) then', '        output "Change is short by" , amount', '    end if', 'end procedure']
    a = ['declare procedure giveChange(amount)', '    for i = 0 to 7', '        set number = amount DIV coin[i]', '        if (number > 0) then', '            output number , coin[i]', '        end if', '        set amount = amount MOD coin[i]', '    next i', 'end procedure']
    co = [200, 100, 50, 20, 10, 5, 2, 1]
    assert out(a + ['call giveChange(374)'], {'coin': co}) == [(1, 200), (1, 100), (1, 50), (1, 20), (2, 2)]
    assert out(c + ['call giveChange(374)'], {'coin': co, 'stock': [0, 2, 1, 9, 9, 9, 1, 1]}) == [(2, 100), (1, 50), (6, 20), (1, 2), (1, 1), ('Change is short by', 1)]
    Q(PP, 1950, '2018 C1 Q10', 'a procedure that seems finished and must then be changed for a limit that breaks the use of MOD', 'A ticket machine gives change. The global array coin holds the values of the eight coins, in pence, in descending order: 200, 100, 50, 20, 10, 5, 2, 1.',
      ('a', 'Write a procedure, in pseudo-code, called giveChange. It has an amount in pence as its parameter. It should output how many of each coin to give, using as few coins as possible. A coin that is not needed should not be output.', 5, 'a procedure with the amount as a parameter|a loop through the coins from the largest to the smallest|the number of each coin is found with DIV|the number and the coin are output only when the number is greater than 0|the amount is reduced to the remainder before the next coin'),
      ('b', 'The machine can run out of a coin. The global array stock holds how many of each coin are left. Describe the changes that are needed to your procedure so that it never gives coins that it does not have, and so that it reports when the correct change cannot be given.', 4, 'if the number needed is greater than stock[i], use stock[i] instead|subtract number × coin[i] from the amount, because MOD is no longer correct|reduce stock[i] by the number given|after the loop, output a message if the amount is still greater than 0'), expl=model(a) + '\n\nWith the changes for part (b):\n' + '\n'.join(c))
    t = ['declare procedure change(list, n, x)', '    set n = n - 1', '    set list[n] = x', '    set x = 0', 'end procedure', 'set k = 3', 'set y = 5', 'call change(a, k, y)', 'call change(a, k, y)', 'output a[0] , a[1] , a[2] , k , y']
    assert out(t, {'a': [4, 7, 9]}) == [(4, 7, 5, 3, 5)]
    def ref(nr, xr):
        l, k, y = [4, 7, 9], 3, 5
        for _ in range(2):
            n = k - 1; l[n] = y
            if nr: k = n
            if xr: y = 0
        return (*l, k, y)
    assert ref(0, 0) == (4, 7, 5, 3, 5) and ref(1, 0) == (4, 5, 5, 1, 5) and ref(1, 1) == (4, 0, 5, 1, 0)
    Q(PL, 1960, '2022 C1 Q4', 'the same nine lines are run three times with the parameters passed in different ways', 'The array a holds 4, 7, 9, starting at index 0. In the program below, the parameter list is passed by reference.',
      ('a', 'State the five values that are output when n and x are both passed by value.', 2, '4, 7, 5 for the array|3 and 5 for k and y'),
      ('b', 'State the five values that are output when n is passed by reference and x is passed by value.', 2, '4, 5, 5 for the array|1 and 5 for k and y'),
      ('c', 'State the five values that are output when n and x are both passed by reference.', 3, '4 and 5 for a[0] and a[2]|0 for a[1], because y became 0 in the first call|1 and 0 for k and y'),
      ('d', 'A programmer writes call change(a, 3, 5). Explain why this can work only when n and x are passed by value.', 1, 'a parameter passed by reference needs a variable (an address in memory) that can be changed, and 3 and 5 are constants'), code=t)
    s = ['declare procedure drawLine(k)', '    set text = ""', '    set i = 1', '    while (i <= k)', '        set text = text + "*"', '        set i = i + 1', '    end while', '    output text', 'end procedure', 'set i = 1', 'while (i <= 5)', '    call drawLine(i)', '    set i = i + 1', 'end while']
    assert [t[0] for t in pseudo.run(s, shared=('i',))['OUT']] == ['*', '***', '*****']
    Q(PL, 1950, '2022 C1 Q4', 'an error of scope that gives output which is nearly right, so the cause has to be reasoned from the trace', 'The program below should output five lines, with one star in the first line, two in the second, and so on up to five stars. The variable i is global. The program outputs only three lines.',
      ('a', 'State the three lines that are output.', 2, 'one star, then three stars|then five stars'),
      ('b', 'Explain, using the values of i, why the line of two stars is missing.', 3, 'drawLine(1) uses the same variable i and leaves it holding 2|line 13 then adds 1, so i is 3|so the next call is drawLine(3)'),
      ('c', 'Line 12 is changed to call drawLine(2). State what happens when the program is run, and explain why.', 2, 'it outputs lines of two stars and never ends|because each call sets i back to 3 and line 13 makes it 4, so i is never greater than 5'),
      ('d', 'Describe the change that corrects the original program.', 1, 'declare i as a local variable inside drawLine (or use a variable with a different name there)'), code=s)
    mm = ['declare procedure extremes(list, n, small, large)', '    set small = list[0]', '    set large = list[0]', '    for i = 1 to n - 1', '        if (list[i] < small) then', '            set small = list[i]', '        else if (list[i] > large) then', '            set large = list[i]', '        end if', '    next i', 'end procedure']
    t2 = mm[:-1] + ['    output small , large', 'end procedure', 'call extremes(z, 6, 0, 0)']
    assert out(t2, {'z': [5, 9, -2, 4, 9, 0]}) == [(-2, 9)] and out(t2, {'z': [-5, -9, -2, -4, -9, -3]}) == [(-9, -2)]
    Q(PL, 1930, '2022 C1 Q4', 'two results from one subprogram, which is the reason for passing by reference', 'A program often needs both the smallest and the largest of a set of numbers.',
      ('a', 'Write a procedure, in pseudo-code, called extremes. It has four parameters: an array called list, the number of elements n, and two variables that receive the smallest and the largest number. It should go through the array only once. The numbers may be negative.', 5, 'a procedure with the four parameters|set both results to the first element, not to 0|a loop through the rest of the array|change the smallest when an element is less than it|change the largest when an element is greater than it'),
      ('b', 'State how each of the four parameters should be passed, and justify your answers.', 3, 'the smallest and the largest by reference, so that the calling program receives the results|n by value, because it is only used|list by reference, so that a large array is not copied (accept by value, so that the array cannot be changed)'),
      ('c', 'Explain why one function that returns a whole number could not replace the procedure.', 1, 'a function returns one value, and two are needed'), expl=model(mm, '\nThe parameters small and large are passed by reference.'))

def objects(B):
    Q = kit(B, 'Object-oriented programming', 'rs_oop'); O, C, I, T = 'Object-oriented programming', 'Classes and objects', 'Inheritance and polymorphism', 'Object-oriented terms'
    class Timer:
        def __init__(s, m, x): s.m, s.x = m, x
        def tick(s):
            if s.x > 0: s.x -= 1
            elif s.m > 0: s.m -= 1; s.x = 59
        def fin(s): return s.m == 0 and s.x == 0
    t = Timer(1, 2); k = 0
    while not t.fin(): t.tick(); k += 1
    t.tick(); assert k == 62 and (t.m, t.x) == (0, 0)
    Q(C, 1940, '2023 C1 Q4', 'a whole class from a description, with two rules that its methods must always keep', 'A kitchen timer counts down in minutes and seconds.\nWrite a class called Timer, in pseudo-code, with two private attributes, minutes and seconds. It needs:\n- a constructor that sets the starting time\n- a method tick() that takes one second from the time, but never takes it below zero\n- a method isFinished() that returns TRUE when no time is left\nThen write a short program that creates a timer for 3 minutes and calls tick() until the timer has finished.',
      ('', '', 9, 'a class with minutes and seconds as private attributes|a public constructor that sets both of them from its parameters|tick() takes 1 from seconds when seconds is greater than 0|when seconds is 0 and minutes is greater than 0, take 1 from minutes|and set seconds to 59|nothing changes when both are 0|isFinished() returns TRUE only when both are 0|create an object with the values 3 and 0|a loop that calls tick() on the object until isFinished() returns TRUE'),
      expl='Model answer:\nclass Timer\n    private minutes, seconds\n    public procedure new(m, s)\n        set minutes = m\n        set seconds = s\n    end procedure\n    public procedure tick()\n        if (seconds > 0) then\n            set seconds = seconds - 1\n        else if (minutes > 0) then\n            set minutes = minutes - 1\n            set seconds = 59\n        end if\n    end procedure\n    public function isFinished()\n        return (minutes = 0 AND seconds = 0)\n    end function\nend class\n\nset egg = new Timer(3, 0)\nwhile (egg.isFinished() = FALSE)\n    call egg.tick()\nend while\nAlternative solutions are acceptable if correct.')
    Q(T, 1920, '2021 C1 Q8', 'eight marks for terms that must each be tied to a line of an unseen program, not recited', 'Part of a program for a zoo is shown below.',
      ('a', 'Explain what is meant by each of the following terms, using an example from the program: instantiation, encapsulation, inheritance, polymorphism.', 8, 'instantiation is the creation of an object from a class|line 21 (or 22) creates an object of the class Snake (or Lion)|encapsulation keeps attributes private, so that they can be used only through the methods of their class|the attribute name can be read outside the class only by calling getName()|inheritance gives a class the attributes and methods of another class|Lion and Snake have getName() because they inherit from Animal|polymorphism means that one call can behave differently for objects of different classes|line 24 outputs "Roar" for the lion and "Hiss" for the snake'),
      ('b', 'State the first line of output of the program.', 1, 'Leo Roar'),
      code=['class Animal', '    private name', '    public procedure new(n)', '        set name = n', '    end procedure', '    public function getName()', '        return name', '    end function', 'end class', 'class Lion inherits Animal', '    public function sound()', '        return "Roar"', '    end function', 'end class', 'class Snake inherits Animal', '    public function sound()', '        return "Hiss"', '    end function', 'end class', '{main program}', 'set zoo[0] = new Lion("Leo")', 'set zoo[1] = new Snake("Kaa")', 'for i = 0 to 1', '    output zoo[i].getName() , zoo[i].sound()', 'next i'])
    Q(O, 1950, '2021 C1 Q8', 'a design question where the links between the classes earn as much as the classes themselves', 'A vending machine has 40 slots. Each slot holds one kind of snack and shows a price. A customer puts in coins and chooses the number of a slot. The machine must not sell a snack if the slot is empty or if too little money has been put in.',
      ('a', 'Design three classes for the software of the machine. For each class, state its attributes and its most important methods.', 6, 'a class for a snack, with attributes such as name and weight|and methods that return them|a class for a slot, with a snack, a price and the number left|and methods such as isEmpty(), getPrice() and removeOne()|a class for the machine, with an array of 40 slots and the money put in|and methods such as addCoin(value) and choose(number)'),
      ('b', 'Describe the calls between the objects when a customer who has put in enough money chooses slot 12.', 3, 'choose(12) in the machine calls isEmpty() of the object slot[12]|it then calls getPrice() and compares the answer with the money put in|it calls removeOne() and takes the price from the money'))
    E = lambda kind, a, b: {'S': a / 12, 'H': a * b, 'C': a / 12 + b}[kind]
    assert E('S', 36000, 0) == 3000 and E('H', 20, 80) == 1600
    Q(I, 1960, '2021 C1 Q8', 'a parent and two children are written, then one loop has to use all of them without asking which kind each one is', 'A company pays its staff once a month. Every employee has a name. A salaried employee is paid one twelfth of a yearly salary. An hourly employee is paid an hourly rate for the hours worked in the month.',
      ('a', 'Write, in pseudo-code, a class called Employee and the two classes Salaried and Hourly, which inherit from it. Each class needs its attributes and a method pay(), which returns the pay for the month. Constructors are not needed.', 6, 'Employee has the private attribute name|Employee has a method pay() (accept one that returns 0)|both classes are shown as inheriting from Employee|Salaried has the private attribute salary and Hourly has rate and hours|pay() in Salaried returns salary / 12|pay() in Hourly returns rate × hours'),
      ('b', 'The array staff holds n objects, some of each kind. Write an algorithm that outputs the total pay for the month.', 2, 'set a total to 0 and loop through all n objects|add staff[i].pay() to the total and output it after the loop'),
      ('c', 'The company starts to use people who are paid for each job. Explain why your algorithm in part (b) does not have to change.', 1, 'a new class that inherits from Employee has its own pay(), and the correct version is called for each object (polymorphism)'),
      expl='Model answer:\nclass Employee\n    private name\n    public function pay()\n        return 0\n    end function\nend class\n\nclass Salaried inherits Employee\n    private salary\n    public function pay()\n        return salary / 12\n    end function\nend class\n\nclass Hourly inherits Employee\n    private rate, hours\n    public function pay()\n        return rate * hours\n    end function\nend class\n\nset total = 0\nfor i = 0 to n - 1\n    set total = total + staff[i].pay()\nnext i\noutput total\nAlternative solutions are acceptable if correct.')
    Q(O, 1940, '2023 C1 Q4', 'one enormous class has to be divided sensibly; most candidates can define a class but not judge one', 'A student has written a game as a single class called Game. It has 45 public attributes and 60 methods. Some of the attributes are shown below.\nplayerName, playerX, playerY, playerHealth, enemyX[50], enemyY[50], enemyHealth[50], volume, musicIsOn',
      ('a', 'Suggest how these attributes should be divided between classes. You should use inheritance.', 4, 'a class for anything that moves, with the attributes x, y and health|a class Player that inherits from it and adds the name|a class Enemy that inherits from it, with an array of 50 Enemy objects in the game in place of three arrays|a class for sound, with volume and musicIsOn'),
      ('b', 'Explain two ways in which this makes the game easier to change.', 2, 'code for moving is written once and used by the player and by the enemies|the sound can be changed and tested without reading the rest of the program'),
      ('c', 'All of the attributes are public. Describe an error that this could cause, and explain how to prevent it.', 2, 'any method could set a value that makes no sense, such as a health of -20|make the attributes private and change them only through methods that check the new value'))

def recursion(B):
    Q = kit(B, 'Recursion', 'rs_rec'); R, T = 'Recursion', 'Recursion theory'
    f = ['declare function total(f)', '    set t = size[f]', '    set c = first[f]', '    while (c <> -1)', '        set t = t + total(c)', '        set c = next[c]', '    end while', '    return t', 'end function']
    env = {'size': [10, 5, 0, 20, 7], 'first': [1, 3, -1, -1, -1], 'next': [-1, 2, 4, -1, -1]}
    assert out(f + ['output total(0)', 'output total(1)', 'output total(2)'], env) == [42, 25, 0]
    Q(R, 1980, '2018 C1 Q9', 'a loop inside a recursive function: the only natural way to visit folders inside folders', 'The folders on a disk are numbered from 0. Three arrays hold the details of each folder f.\n- size[f] is the total size of the files that are directly in the folder, in MB\n- first[f] is the number of the first folder inside f, or -1 if there is none\n- next[f] is the number of the next folder that is in the same place as f, or -1 if there is none',
      ('a', 'Figure 1 shows the arrays. List the folders that are inside folder 0, at any level, and state the total size of folder 0 with everything inside it.', 2, 'folders 1, 2, 3 and 4|42 MB'),
      ('b', 'Write a recursive function, in pseudo-code, that is given the number of a folder and returns the total size of the folder with everything inside it.', 5, 'a function with the folder as its parameter, which starts with size[f]|move to first[f]|a loop that continues until -1 is reached|a recursive call for each folder inside, with the result added to the total|move to next[c] each time, and return the total after the loop'),
      ('c', 'Explain why the variables in your function must be local.', 2, 'each call has its own folder and its own total, which must still be there when the inner calls return|a global variable would be changed by the inner calls, so the results would be wrong'),
      diagram=table(['folder', '0', '1', '2', '3', '4'], [['size', 10, 5, 0, 20, 7], ['first', 1, 3, -1, -1, -1], ['next', -1, 2, 4, -1, -1]], 'Figure 1'), expl=model(f))
    h = ['declare procedure move(n, from, to, spare)', '    if (n > 0) then', '        call move(n - 1, from, spare, to)', '        output n , from , to', '        call move(n - 1, spare, to, from)', '    end if', 'end procedure']
    h_run = [l.replace('from', 'a').replace('to,', 'b,').replace(', to', ', b').replace('spare', 'c') for l in h]
    r = out(h_run + ['call move(3, "A", "C", "B")'])
    pegs = {'A': [3, 2, 1], 'B': [], 'C': []}
    for n, a, b in r:
        assert pegs[a].pop() == n and (not pegs[b] or pegs[b][-1] > n); pegs[b].append(n)
    assert pegs['C'] == [3, 2, 1] and len(r) == 7 and 2 ** 20 - 1 == 1048575 and round(1048575 / 1000 / 60, 1) == 17.5
    Q(R, 1990, '2018 C1 Q9', 'the solution is three lines once the problem is seen as two smaller copies of itself', 'A puzzle has three pegs, A, B and C, and n discs of different sizes. At the start all of the discs are on peg A, with the largest at the bottom. They must all be moved to peg C. Only the top disc of a peg can be moved, one at a time, and a disc can never be placed on a smaller one.',
      ('a', 'To move n discs from A to C, the n - 1 smaller discs are first moved to B. Describe the two steps that complete the task.', 2, 'move the largest disc from A to C|then move the n - 1 smaller discs from B to C'),
      ('b', 'Write a recursive procedure, in pseudo-code, that outputs every move. Its parameters are the number of discs and the three pegs: the one to move from, the one to move to and the spare one.', 4, 'a base case that does nothing when there are no discs (or outputs one move when there is one)|a recursive call that moves n - 1 discs to the spare peg|output the move of disc n|a recursive call that moves n - 1 discs from the spare peg to the final peg'),
      ('c', 'State the number of moves for 3 discs, and explain why one more disc a little more than doubles the number.', 2, '7|the smaller discs must be moved twice, and there is one extra move for the new disc'),
      ('d', 'A robot makes one move every millisecond. Calculate the time, in minutes, that it takes for 20 discs.', 1, '2²⁰ - 1 = 1 048 575 moves, which is about 17.5 minutes'), expl=model(h, '\nThe first call is call move(n, "A", "C", "B").'))
    p = ['declare function add(low, high)', '    if (low = high) then', '        return low', '    end if', '    set mid = (low + high) DIV 2', '    return add(low, mid) + add(mid + 1, high)', 'end function']
    assert out(p + ['output add(1, 4)', 'output add(1, 100)']) == [10, 5050]
    def depth(l, h):
        if l == h: return 1, 1
        m = (l + h) // 2; a, b = depth(l, m), depth(m + 1, h); return 1 + max(a[0], b[0]), 1 + a[1] + b[1]
    assert depth(1, 4) == (3, 7) and depth(1, 1000000) == (21, 1999999)
    Q(T, 1970, '2018 C1 Q9', 'the depth of the calls is separated from the number of calls; almost all candidates treat them as the same', 'The function sum(n) returns n + sum(n - 1), and sum(0) returns 0. Each call uses 50 bytes of the call stack, and the stack has 1 000 000 bytes.',
      ('a', 'State what is stored on the stack for each call.', 2, 'the parameters and local variables|the return address'),
      ('b', 'Calculate the largest value of n for which sum(n) can be found.', 2, '1 000 000 / 50 = 20 000 calls|the calls are for n down to 0, so n = 19 999'),
      ('c', 'The function add(low, high) below gives the same result for n when it is called with add(1, n). State the total number of calls made by add(1, 4), including the first, and the greatest number of them on the stack at one time.', 2, '7 calls|3 on the stack'),
      ('d', 'Explain whether add(1, 1 000 000) can be found without a stack overflow.', 2, 'yes, because the range is halved each time, so only about 21 calls are on the stack at one time|this is about 1050 bytes, although nearly 2 million calls are made in all'),
      ('e', 'State whether add is faster than sum. Give a reason.', 1, 'no, both have a growth rate of O(n), and add makes about twice as many calls'), code=p)
    a1 = ['declare function a(n)', '    if (n = 0) then', '        return 0', '    end if', '    return n + a(n - 2)', 'end function']
    b1 = ['declare function b(n)', '    if (n > 10) then', '        return 0', '    end if', '    return 1 + b(n * 2)', 'end function']
    c1 = ['declare function c(n)', '    if (n <= 1) then', '        return 1', '    end if', '    return c(n DIV 2) + c(n DIV 2)', 'end function']
    assert out(a1 + b1 + c1 + ['output a(6) , b(3) , c(1000)']) == [(12, 2, 512)]
    cc = lambda n: 1 if n <= 1 else 1 + 2 * cc(n // 2)
    assert cc(1000) == 1023
    Q(T, 1960, '2018 C1 Q9', 'three functions that each pass one test; two fail for some values and one is only slow', 'A student has written the three recursive functions below. Each one gives a correct result for the value that the student tested.',
      ('a', 'State the value of a(6). Explain what happens when a(5) is called, and give a change to line 2 that corrects it.', 3, '12|n becomes 1 and then -1, so it is never equal to 0 and the calls continue until the stack overflows|if (n <= 0) then'),
      ('b', 'State the value of b(3). State a value of n, of 10 or less, for which b never ends, and explain why.', 3, '2|0 (accept any negative number)|doubling 0 gives 0, so n is never greater than 10'),
      ('c', 'c(1000) returns the correct value, 512. Explain why the function is very inefficient, and rewrite line 17 to correct this. State the approximate number of calls that c(1000) makes after your change.', 3, 'the same call is made twice at every level, so 1023 calls are made|return 2 * c(n DIV 2)|10'), code=a1 + b1 + c1)
    c2 = c1[:4] + ['    return 2 * c(n DIV 2)', 'end function']
    assert out(c2 + ['output c(1000)']) == [512]; n = 1000; k = 1
    while n > 1: n //= 2; k += 1
    assert k == 10

def searching(B):
    Q = kit(B, 'Searching algorithms', 'rs_search'); W, T, TR = 'Writing algorithms', 'Algorithm theory', 'Search traces'
    assert 3 ** 8 == 6561 and math.ceil(math.log2(6561)) == 13 and 100 ** 3 == 10 ** 6 and math.ceil(math.log2(10 ** 6)) == 20
    Q(T, 1960, '2024 C1 Q9', 'an idea that sounds faster than a binary search and is not; the count of comparisons decides', 'A student suggests an improvement to the binary search. Two elements are examined in each step, one third and two thirds of the way through the part of the array that is left. This leaves only one third of the elements to be searched, not one half.',
      ('a', 'An array has 6561 elements, and 6561 = 3⁸. Calculate approximately how many steps each method needs in the worst case.', 2, '8 steps for the new method|13 steps for the binary search, because 2¹³ is the first power of 2 greater than 6561'),
      ('b', 'Calculate the number of elements that each method examines, and state which is faster.', 2, 'the new method examines 16 and the binary search examines 13|so the binary search is faster'),
      ('c', 'State the growth rate for the time performance of the new method, using Big O notation, and explain what this shows about the two methods.', 2, 'O(log n)|both grow in the same way, so the gap between them is only a constant factor'),
      ('d', 'The student now divides an array of 1 000 000 elements into 100 equal parts in each step. Show that this is much worse, and state the method it becomes when the number of parts equals the number of elements.', 3, '3 steps are needed, because 100³ = 1 000 000|99 elements are examined in each, which is 297 compared with about 20 for a binary search|a linear search'))
    assert 2 ** 20 < 2000000 < 2 ** 21
    Q(T, 1950, '2024 C1 Q9', 'the reason that a list can be in only one order, and what databases do about it', 'A library holds 2 000 000 records in an array, in order of book title. Staff also need to find books quickly by author.',
      ('a', 'Explain why a binary search for an author cannot be used on this array.', 1, 'the records are not in order of author, so half of them cannot be ruled out'),
      ('b', 'A second array, called byAuthor, holds the indexes of the records in order of author. Describe how it is used to find a book by a given author.', 3, 'a binary search is carried out on byAuthor|at each step, the middle element gives the index of a record, and the author in that record is compared with the target|the search moves to the left or right half until the author is found'),
      ('c', 'Calculate the greatest number of records that are examined.', 1, '21, because 2²⁰ is less than 2 000 000 and 2²¹ is greater'),
      ('d', 'Explain the effect of adding a new book on the time taken by the two arrays.', 2, 'the correct place in each can be found quickly with a binary search|but every later element must be moved up, which is O(n) for both arrays'),
      ('e', 'Suggest a data structure in which both finding and adding are fast, and justify your answer.', 2, 'a balanced binary search tree (or a hash table) for each of title and author|adding needs only about log2 n comparisons and no items are moved (or the position is calculated from the key)'))
    q = ['input n', 'set low = 0', 'set high = n', 'while (low <= high)', '    set mid = (low + high) DIV 2', '    if (mid * mid <= n) then', '        set best = mid', '        set low = mid + 1', '    else', '        set high = mid - 1', '    end if', 'end while', 'output best']
    for n in list(range(0, 200)) + [10 ** 6, 10 ** 6 - 1]: assert out(q, None, [n]) == [math.isqrt(n)]
    Q(W, 1970, '2018 C1 Q6', 'a binary search with no array at all: the candidate has to see that the possible answers are in order', 'The largest whole number whose square is not greater than n is needed. For example, for 50 it is 7, because 7 × 7 = 49 and 8 × 8 = 64. The whole number n is 0 or more.',
      ('a', 'Write an algorithm, in pseudo-code, that inputs n and outputs this number. It must use the method of a binary search, and must not use a square root function.', 7, 'input n and set the lowest and highest possible answers, such as 0 and n|a loop that continues while low is not greater than high|calculate the middle value with DIV|compare the square of the middle value with n|when it is not greater, store it as the best answer so far and move low to mid + 1|otherwise move high to mid - 1|output the best answer after the loop'),
      ('b', 'n is 1 000 000. Compare the approximate number of passes through the loop in your algorithm with the number needed to try 1, 2, 3 and so on in order.', 2, 'about 20 passes, because the range is halved each time|about 1000 passes, because the answer is 1000'), expl=model(q))
    L = [3, 5, 8, 12, 17, 21, 26, 30, 35, 41, 48, 52, 59, 63, 70, 77, 84]
    d = ['set high = 1', 'while (list[high] < target)', '    set high = high * 2', 'end while', 'set low = high DIV 2', 'set found = -1', 'while (low <= high AND found = -1)', '    set mid = (low + high) DIV 2', '    if (list[mid] = target) then', '        set found = mid', '    else if (list[mid] < target) then', '        set low = mid + 1', '    else', '        set high = mid - 1', '    end if', 'end while', 'output found']
    assert out(d, {'list': L, 'target': 48}) == [10] and len(L) == 17
    hi = 1; H = [1]
    while L[hi] < 48: hi *= 2; H.append(hi)
    lo, tr = hi // 2, []
    while lo <= hi:
        m = (lo + hi) // 2; tr.append((lo, hi, m))
        if L[m] == 48: break
        if L[m] < 48: lo = m + 1
        else: hi = m - 1
    assert H == [1, 2, 4, 8, 16] and tr == [(8, 16, 12), (8, 11, 9), (10, 11, 10)]
    Q(TR, 1960, '2023 C1 Q5', 'two loops, the first of which is unfamiliar and finds where the second should look', 'The array list has 17 elements in ascending order, as shown in Figure 1. The algorithm below is run with a target of 48.',
      ('a', 'State the values of high in lines 1 to 4, and the value of low after line 5.', 2, 'high: 1, 2, 4, 8, 16|low = 8'),
      ('b', 'State the values of low, high and mid in each pass through the second loop, and the output.', 4, 'pass 1: low = 8, high = 16, mid = 12|pass 2: low = 8, high = 11, mid = 9|pass 3: low = 10, high = 11, mid = 10|output 10'),
      ('c', 'State the error that occurs when the target is 90, and describe how line 2 should be changed.', 2, 'high becomes 32 and list[32] does not exist (index out of range)|stop when high reaches the last index: test that high is less than the last index before reading the element, and then set high to the last index if it is greater'),
      ('d', 'State the kind of target for which this algorithm is faster than a binary search of the whole of a very long array.', 1, 'one that is near the start of the array'),
      diagram=table(['index'] + list(range(17)), [['list'] + L], 'Figure 1'), code=d)

def graphs(B):
    Q = kit(B, 'Graph and path algorithms', 'rs_graph'); G = 'Graphs'
    o = ['set oddCount = 0', 'for r = 0 to n - 1', '    set degree = 0', '    for c = 0 to n - 1', '        set degree = degree + road[r, c]', '    next c', '    if (degree MOD 2 = 1) then', '        output r', '        set oddCount = oddCount + 1', '    end if', 'next r', 'if (oddCount = 0 OR oddCount = 2) then', '    output "Possible"', 'else', '    output "Not possible"', 'end if']
    def mat(n, es, both=True):
        m = [[0] * n for _ in range(n)]
        for a, b in es:
            m[a][b] = 1
            if both: m[b][a] = 1
        return m
    e4 = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)]; M = mat(4, e4)
    assert out(o, {'n': 4, 'road': M}) == [0, 2, 'Possible'] and out(o, {'n': 4, 'road': mat(4, e4 + [(1, 3)])}) == [0, 1, 2, 3, 'Not possible']
    Q(G, 1960, '2018 C1 Q10', 'a rule about graphs is explained and must become nested loops over the array that holds the graph', 'A snow plough must drive along every road in a village exactly once. This is possible only if no junction, or exactly two junctions, have an odd number of roads. The junctions are numbered from 0 to n - 1. In the two-dimensional array road, road[r, c] is 1 if a road joins junctions r and c, and 0 if it does not. Every junction can be reached from every other.',
      ('a', 'Figure 1 shows the array for a village with 4 junctions. State the junctions that have an odd number of roads, and whether or not the plough can do its work.', 2, 'junctions 0 and 2|it is possible, because there are exactly two'),
      ('b', 'Write an algorithm, in pseudo-code, that outputs every junction with an odd number of roads, and then "Possible" or "Not possible".', 7, 'a loop through every junction|a count of its roads that is set to 0 for each junction|an inner loop that adds up its row (or column) of the array|a test for an odd number using MOD 2|output the junction and add 1 to a separate count of odd junctions|after the outer loop, test this count for 0 or 2|output the correct message in both cases'),
      diagram=table(['', '0', '1', '2', '3'], [[i] + M[i] for i in range(4)], 'Figure 1'), expl=model(o))
    P = [(0, 2), (1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]; bf = mat(6, P, False); need = [sum(bf[r][c] for r in range(6)) for c in range(6)]
    t = ['set placed = 0', 'repeat', '    set found = -1', '    for t = n - 1 to 0 step -1', '        if (done[t] = FALSE AND need[t] = 0) then', '            set found = t', '        end if', '    next t', '    if (found <> -1) then', '        output found', '        set done[found] = TRUE', '        set placed = placed + 1', '        for t = 0 to n - 1', '            set need[t] = need[t] - before[found, t]', '        next t', '    end if', 'until (found = -1 OR placed = n)']
    assert need == [0, 0, 2, 1, 2, 1] and out(t, {'n': 6, 'done': [False] * 6, 'need': need[:], 'before': bf}) == [0, 1, 2, 3, 4, 5]
    P2 = [(5, 0), (5, 3), (0, 2), (3, 2), (2, 1), (4, 1)]; b2 = mat(6, P2, False); n2 = [sum(b2[r][c] for r in range(6)) for c in range(6)]
    res = out(t, {'n': 6, 'done': [False] * 6, 'need': n2[:], 'before': b2})
    b3 = [r[:] for r in b2]; b3[1][3] = 1; n3 = n2[:]; n3[3] += 1
    r3 = out(t, {'n': 6, 'done': [False] * 6, 'need': n3[:], 'before': b3})
    assert n2 == [1, 2, 2, 1, 0, 0] and res == [4, 5, 0, 3, 2, 1] and r3 == [4, 5, 0], (n2, res, r3)
    Q(G, 1980, '2024 C1 Q9', 'a directed graph gives an order of work, and a mistake in it stops the algorithm early', 'Six jobs in building a house are numbered from 0 to 5. In the two-dimensional array before, shown in Figure 1, the element before[r, c] is 1 if job r must be finished before job c can start. At the start, need[t] holds the number of jobs that must be finished before job t, and every element of done is FALSE. The algorithm below is run with n = 6.',
      ('a', 'State the values of need[0] to need[5] at the start.', 1, '1, 2, 2, 1, 0, 0'),
      ('b', 'State the output.', 3, '4 then 5|then 0 then 3|then 2 then 1'),
      ('c', 'State the purpose of lines 13 to 15.', 1, 'they reduce by 1 the number of jobs still waited for by each job that depends on the job just placed'),
      ('d', 'By mistake, before[1, 3] is also set to 1, and need[3] becomes 2. State the output, and explain why the algorithm stops early.', 3, '4, 5, 0|jobs 3, 2 and 1 now each wait for another of the three, in a circle|so no job is left with a need of 0, and found stays at -1'),
      ('e', 'State the growth rate for the time performance of the algorithm, using Big O notation.', 1, 'O(n²)'),
      diagram=table(['', *range(6)], [[i] + b2[i] for i in range(6)], 'Figure 1'), code=t)
    w = ['set total = 0', 'set ok = TRUE', 'for i = 0 to k - 2', '    set d = cost[route[i], route[i + 1]]', '    if (d = -1) then', '        set ok = FALSE', '    else', '        set total = total + d', '    end if', 'next i', 'for i = 0 to k - 2', '    for j = i + 1 to k - 1', '        if (route[i] = route[j]) then', '            set ok = FALSE', '        end if', '    next j', 'next i', 'if (ok = TRUE) then', '    output total', 'else', '    output "Not allowed"', 'end if']
    w2 = [l.replace('cost[route[i], route[i + 1]]', 'cost[a, b]') if 'cost' in l else l for l in w]; w2 = w2[:3] + ['    set a = route[i]', '    set b = route[i + 1]'] + w2[3:]
    CO = [[0, 5, -1, 9], [5, 0, 3, -1], [-1, 3, 0, 4], [9, -1, 4, 0]]
    for rt, a in (([0, 1, 2, 3], 12), ([0, 2, 3], 'Not allowed'), ([0, 1, 2, 1], 'Not allowed'), ([3, 0, 1], 14)): assert out(w2, {'cost': CO, 'route': rt, 'k': len(rt)}) == [a]
    Q(G, 1950, '2018 C1 Q10', 'an index that is itself an element of another array, with two separate reasons for refusing a route', 'The two-dimensional array cost holds the distance by road between towns, which are numbered from 0. The element cost[a, b] is -1 when no road joins a and b directly.\nA lorry driver enters a route of k towns in the one-dimensional array route. The first town is in route[0]. A route is allowed only if every two towns that are next to each other in it are joined directly, and no town appears more than once.\nWrite an algorithm, in pseudo-code, that outputs the total distance of the route if it is allowed, and "Not allowed" if it is not.',
      ('', '', 9, 'set a total to 0 and a flag to TRUE|a loop through the pairs of towns, which stops at the last pair (k - 2)|read the distance between route[i] and route[i + 1] from the array cost|test it for -1 and record that the route is not allowed|otherwise add it to the total|a method that compares each town with the later towns in the route, or marks each town as visited|which records that the route is not allowed when a town is repeated|output the total only when both tests have been passed|otherwise output "Not allowed", once only'), expl=model(w2))

def bigo(B):
    Q = kit(B, 'Complexity and Big O', 'rs_bigo'); A, G = 'Big O of a given algorithm', 'Growth rates'
    t = ['set count = 0', 'for i = 0 to n - 3', '    for j = i + 1 to n - 2', '        for k = j + 1 to n - 1', '            if (a[i] + a[j] + a[k] = 0) then', '                set count = count + 1', '            end if', '        next k', '    next j', 'next i', 'output count']
    assert out(t, {'n': 5, 'a': [-1, 0, 1, 2, -2]}) == [2] and math.comb(5, 3) == 10 and math.comb(4, 3) == 4 and math.comb(200, 3) / math.comb(100, 3) > 8
    Q(A, 1960, '2022 C1 Q9', 'three loops whose limits depend on each other; the exact count is separated from the growth rate', 'The algorithm below is run on an array a of n integers.',
      ('a', 'State the purpose of the algorithm.', 1, 'it counts the sets of three elements that add up to 0'),
      ('b', 'n is 5. State the number of times that line 5 is carried out for each value of i, and in total.', 3, 'i = 0: 6 times|i = 1: 3 times and i = 2: 1 time|10 in total'),
      ('c', 'State the output for the array -1, 0, 1, 2, -2.', 1, '2'),
      ('d', 'State the growth rate for the time performance, using Big O notation. Justify your answer, explaining why it does not matter that the inner loops become shorter.', 3, 'O(n³)|there are three loops, one inside another, and the length of each depends on n|the shorter loops only divide the total by a constant (about 6), which is ignored in Big O notation'),
      ('e', 'The algorithm takes 0.5 seconds when n is 1000. Estimate the time when n is 4000.', 1, '32 seconds, because 4³ = 64'), code=t)
    f = ['declare function f(n)', '    if (n = 0) then', '        return 1', '    end if', '    return f(n - 1) + f(n - 1)', 'end function']
    assert out(f + ['output f(4)']) == [16]; c = lambda n: 1 if n == 0 else 1 + 2 * c(n - 1)
    assert [c(i) for i in (1, 2, 3)] == [3, 7, 15] and c(16) == 131071 and 2 ** 31 // 10 ** 6 == 2147 and round(2 ** 31 / 1e6 / 60) == 36
    Q(A, 1970, '2022 C1 Q9', 'there is no loop to count, so the growth rate has to come from the pattern of the calls', 'The recursive function below is called with a whole number n that is not negative.',
      ('a', 'State the value returned by f(4), and the purpose of the function.', 2, '16|it returns 2 to the power n'),
      ('b', 'Calculate the total number of calls, including the first, that are made by f(1), f(2) and f(3).', 2, '3 and 7|15'),
      ('c', 'State the growth rate for the time performance, using Big O notation, and justify your answer.', 2, 'O(2ⁿ)|the number of calls roughly doubles each time that n increases by 1'),
      ('d', 'A computer makes one million calls a second. Estimate the time that it takes to find f(30).', 1, 'about 2³¹ calls, which is about 2100 seconds (36 minutes)'),
      ('e', 'Rewrite line 5 so that the growth rate is O(n), and explain why this works.', 2, 'return 2 * f(n - 1)|only one call is made at each level, so there are n + 1 calls'), code=f)
    s = ['for i = 1 to n - 1', '    set item = list[i]', '    set j = i - 1', '    while (j >= 0 AND list[j] > item)', '        set list[j + 1] = list[j]', '        set j = j - 1', '    end while', '    set list[j + 1] = item', 'next i']
    def moves(l):
        l = l[:]; k = 0
        for i in range(1, len(l)):
            x = l[i]; j = i - 1
            while j >= 0 and l[j] > x: l[j + 1] = l[j]; j -= 1; k += 1
            l[j + 1] = x
        return k
    assert moves([6, 5, 4, 3, 2, 1]) == 15 and moves([1, 2, 3, 4, 5, 6]) == 0 and moves([2, 1, 4, 3, 6, 5]) == 3
    assert out(s + ['output list[0] , list[5]'], {'n': 6, 'list': [2, 1, 4, 3, 6, 5]}) == [(1, 6)]
    Q(A, 1940, '2019 C1 Q10', 'one algorithm with two growth rates, chosen by the state of the data', 'The algorithm below sorts an array of n numbers into ascending order.',
      ('a', 'State the number of times that line 5 is carried out for each of these arrays of 6 elements: 6, 5, 4, 3, 2, 1 and 1, 2, 3, 4, 5, 6 and 2, 1, 4, 3, 6, 5.', 3, '15|0|3'),
      ('b', 'Evaluate the efficiency of the algorithm and, using Big O notation, determine the growth rate for its time performance in the best case and in the worst case.', 4, 'best case: the array is in order, so the inner loop is never entered and only the outer loop runs|O(n)|worst case: the array is in reverse order, so the inner loop runs i times for each i, giving n(n - 1)/2|O(n²)'),
      ('c', 'A shop adds 5 new sales to the end of a sorted list of 100 000 sales. Explain why this algorithm can be a better choice here than a quicksort.', 2, 'almost all of the items are in place, so its performance is close to its best case, O(n)|a quicksort takes O(n log n), and can be close to O(n²) on ordered data if the pivot is an end item'), code=s)
    z = ['for i = 1 to n', '    set j = i', '    while (j <= n)', '        set flips[j] = flips[j] + 1', '        set j = j + i', '    end while', 'next i']
    w = lambda n: sum(n // i for i in range(1, n + 1))
    assert w(8) == 20 and w(1000) == 7069 and out(z + ['output flips[6] , flips[7]'], {'n': 8, 'flips': [0] * 9}) == [(4, 2)]
    Q(A, 1970, '2022 C1 Q9', 'nested loops that are not O(n²), which a rule learnt by heart gets wrong', 'Every element of the array flips is 0 at the start. Its indexes are from 1 to n. The algorithm below is run.',
      ('a', 'n is 8. State the number of times that line 4 is carried out for each value of i from 1 to 8, and in total.', 3, '8, 4, 2 and 2 for i = 1 to 4|1 each for i = 5 to 8|20 in total'),
      ('b', 'State the value of flips[6] at the end, and what each element of the array shows.', 2, '4|the number of factors of its index'),
      ('c', 'A student says that the growth rate must be O(n²) because there are two nested loops. When n is 1000, line 4 is carried out 7069 times. Explain why the student is wrong.', 2, 'n² would be 1 000 000, and the inner loop takes bigger steps as i increases, so it does not run about n times|the total is only about 7 times n, so the growth is much slower than n² (close to O(n log n))'),
      ('d', 'State the growth rate for the memory that the algorithm uses, with a reason.', 1, 'O(n), because the array has n elements'), code=z)
    assert round(2 ** 40 / 1e9) == 1100 and round(2 ** 56 / 1e9 / 86400) == 834 and 2 ** 10 == 1024
    Q(G, 1960, '2023 C1 Q9', 'exponential growth in a real setting: a thousand times faster computer gains only ten bits', 'A program tries every possible key of n bits to break a cipher. It can try 1 000 000 000 (10⁹) keys in a second.',
      ('a', 'State the growth rate for the time performance of the program, using Big O notation, and justify it.', 2, 'O(2ⁿ)|each extra bit doubles the number of keys'),
      ('b', 'Calculate the greatest time that is needed for a key of 40 bits, in minutes, and for a key of 56 bits, in days.', 3, '2⁴⁰ / 10⁹ = 1100 seconds, which is about 18 minutes|2⁵⁶ / 10⁹ = 72 000 000 seconds|which is about 834 days'),
      ('c', 'A new computer is 1000 times faster. State how many more bits can be broken in the same time, and explain your answer.', 2, '10 more bits|because 2¹⁰ is about 1000'),
      ('d', 'A different program sorts n names in O(n²). State how many times more names the new computer can sort in the same time.', 1, 'about 32 times as many, because √1000 is about 32'))
    T = lambda k: (20 * k, 1 * k * k, 300)
    assert T(1) == (20, 1, 300) and T(10) == (200, 100, 300) and T(100) == (2000, 10000, 300) and round(10000 / 12300 * 100) == 81
    Q(G, 1950, '2023 C1 Q9', 'the step that takes the least time in a test is the one that ruins the program later', 'A program has three steps. Their times were measured with 1000 records.\n- Step 1 loads the records: O(n), 20 ms\n- Step 2 compares every record with every other: O(n²), 1 ms\n- Step 3 draws the screen: O(1), 300 ms',
      ('a', 'Estimate the time of each step for 100 000 records.', 3, 'step 1: 2000 ms|step 2: 10 000 ms, because 100² = 10 000|step 3: 300 ms'),
      ('b', 'State which step takes the greatest part of the time for 1000 records and which for 100 000, and calculate the percentage of the total time that it takes in the second case.', 3, 'step 3 for 1000 records|step 2 for 100 000 records|10 000 / 12 300 = 81%'),
      ('c', 'State the growth rate for the whole program, using Big O notation, and explain why.', 2, 'O(n²)|for a large n the step that grows fastest takes nearly all of the time, so the others can be ignored'),
      ('d', 'A programmer has time to improve only one step. State what must be known before choosing it.', 1, 'the number of records that the program will really have to deal with'))

def structures(B):
    Q = kit(B, 'Data structures', 'rs_data'); A = Set(B, 'Data structures', 'rs_dess').add; R, C = 'Records', 'Choosing a data structure'
    r = ['for i = 0 to n - 1', '    set runner[i].placed = FALSE', 'next i', 'for place = 1 to 3', '    set best = -1', '    for i = 0 to n - 1', '        if (runner[i].finished = TRUE AND runner[i].placed = FALSE) then', '            if (best = -1) then', '                set best = i', '            else if (runner[i].time < runner[best].time) then', '                set best = i', '            end if', '        end if', '    next i', '    if (best <> -1) then', '        output place , runner[best].name', '        set runner[best].placed = TRUE', '    end if', 'next place']
    flat = [re.sub(r'runner\[(\w+)\]\.(\w+)', r'\2_[\1]', l) for l in r]
    flat = [l.replace('name_', 'nm').replace('time_', 'tm').replace('finished_', 'fin').replace('placed_', 'pl') for l in flat]
    ev = {'n': 5, 'nm': list('ABCDE'), 'tm': [52, 0, 49, 55, 50], 'fin': [True, False, True, True, True], 'pl': [True] * 5}
    assert out(flat, ev) == [(1, 'C'), (2, 'E'), (3, 'A')]
    assert out(flat, {'n': 2, 'nm': list('AB'), 'tm': [5, 4], 'fin': [True, False], 'pl': [None] * 2}) == [(1, 'A')]
    Q(R, 1970, '2018 C1 Q10', 'the three best are found without sorting, using a field that belongs to the algorithm and not to the race', 'The results of a race are held in an array of n records called runner. Each record has the fields name, time (in seconds), finished (TRUE or FALSE) and placed (TRUE or FALSE). A runner who did not finish has a time of 0.\nWrite an algorithm, in pseudo-code, that outputs the names of the first, second and third runners. The order of the records must not be changed. No two runners have the same time. Fewer than three runners may have finished.',
      ('', '', 9, 'set the field placed to FALSE in every record|a loop that is carried out three times|a variable for the best runner so far, which is set again at the start of each pass|an inner loop through all of the records|runners who did not finish are ignored|runners who already have a place are ignored|compare the time with the best time so far, using the correct fields|output the name of the best runner, and set placed to TRUE in that record|nothing is output when no runner is left'), expl=model(r))
    Q(R, 1930, '2019 C1 Q3', 'one exchange is written for two designs, which shows what a record is worth in practice', 'A cinema stores the title, the length in minutes and the age rating of each of its films. Two designs are considered.\nDesign 1: three one-dimensional arrays, title, minutes and rating.\nDesign 2: one array of records, film, with the fields title, minutes and rating.',
      ('a', 'A sort must exchange the films in positions i and j. Write the statements for design 2.', 3, 'set temp = film[i]|set film[i] = film[j]|set film[j] = temp'),
      ('b', 'State the number of assignments that the same exchange needs in design 1, and describe the effect on the data if the programmer forgets one of the arrays.', 2, '9|the films would be in the correct order, but some would have the wrong length or rating'),
      ('c', 'Explain why one two-dimensional array is not suitable for all of the data.', 1, 'all of the elements of an array have the same data type, and these are strings and integers'),
      ('d', 'A field called seatsSold is added. Compare the changes that are needed in the two designs to a procedure that has all of the films as a parameter.', 2, 'in design 1 a fourth array must be added to its parameters, and to every call|in design 2 only the definition of the record changes, because the array film is still the only parameter'))
    assert 5000 * 2000 * 8 == 80000000 and 30000 * 16 == 480000 and 10 ** 7 * 8 // 16 == 5 * 10 ** 6
    Q(C, 1960, '2023 C1 Q9', 'an array wastes nearly all of its memory, yet one operation keeps it in the running', 'A spreadsheet has 5000 rows and 2000 columns. In a typical file only 30 000 cells contain a number. Each number takes 8 bytes. A programmer considers two designs.\nDesign 1: a two-dimensional array with an element for every cell.\nDesign 2: a list of records, one for each cell that is not empty. Each record has the row, the column and the number, and takes 16 bytes.',
      ('a', 'Calculate the memory that each design needs, in megabytes. Use 1 MB = 1 000 000 bytes.', 2, 'design 1: 5000 × 2000 × 8 = 80 MB|design 2: 30 000 × 16 = 0.48 MB'),
      ('b', 'Calculate the number of cells that must be in use before design 2 needs more memory than design 1, and state what percentage of the cells this is.', 2, '80 000 000 / 16 = 5 000 000 cells|50%'),
      ('c', 'Compare the time that each design takes to find the number in a given cell.', 2, 'design 1 uses the row and the column as indexes, so it is O(1)|design 2 has to search the records, which is O(n)'),
      ('d', 'Suggest an improvement to design 2 that makes this faster and still saves memory. Justify your answer.', 3, 'hold the records in a hash table|with the row and the column together as the key|so the position is calculated and the time is close to O(1), while only the cells in use are stored'))
    A(C, 1970, '2017 C1 Q12', 'four structures for four parts of one app; naming them is not enough without the operations that each part repeats', 'A music app must:\n- play the songs that a user has chosen, in the order in which they were chosen\n- let the user go back through the songs that have been played, the most recent first\n- hold playlists in which songs are often moved, added and deleted\n- find any one of 80 million songs by its title at once\nDiscuss which data structures are suitable for each part of the app. You should justify your choices by comparing them with other structures.' + SYN,
      scheme=essay(9, 'Each choice is tied to the operation that is repeated most, at least two alternatives are rejected with reasons, and growth rates are used accurately.',
        'the chosen songs are held in a queue, because the first one added is the first one played', 'a circular queue uses a fixed amount of memory again and again, but a linked queue has no limit on its length', 'the songs that have been played are held in a stack, because the last one pushed is the first one popped', 'an array of recent songs could be used, but the app needs only the top one', 'a playlist is held in a linked list, because moving a song changes only a few pointers', 'in an array, moving a song means moving all of the songs between its old and new places', 'a doubly linked list allows movement in both directions, for next and previous', 'a linked list has no direct access, so jumping to song 50 means following 50 pointers', 'the 80 million songs are held in a hash table, because the title gives the position directly, close to O(1)', 'a binary search tree takes about 27 comparisons, but can also list titles in order or those that start with the same letters', 'a linear search of 80 million songs is far too slow', 'songs with the same title cause collisions, so the hash table must be able to deal with these'))
