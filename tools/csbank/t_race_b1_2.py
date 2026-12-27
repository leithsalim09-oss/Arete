"""Component 1 at grade B, first part, added on 27 December 2026 so that every topic can fill several papers at B with no question
coming back. Kinds the bank did not have: short, multi-part, one idea a mark, at the level of the opening questions of a real paper.
Every listing is run here and every value in a scheme comes from the run."""
from more import S, Set, SYN
from runs import out, model, table, sp

def kit(B, topic, prefix):
    """Q(subtopic, rating, source, why, question, (label, text, marks, 'point|point|!note'), ...)"""
    add = Set(B, topic, prefix).add
    def Q(sub, r, src, why, q, *parts, code=None, diagram=None, expl=''):
        if len(parts) == 1 and not parts[0][0]:
            return add(sub, r, src, why, q, scheme=S(parts[0][2], *parts[0][3].split('|')), code=code, diagram=diagram, expl=expl)
        return add(sub, r, src, why, q, *[(a, t, S(n, *p.split('|'))) for a, t, n, p in parts], code=code, diagram=diagram, expl=expl)
    return Q

def register(B):
    fundamentals(B); procedures(B); objects(B); recursion(B); testing(B); basics(B)

def fundamentals(B):
    Q = kit(B, 'Programming fundamentals', 'rb_fund')
    c = ['set seconds = 200', 'set mins = seconds DIV 60', 'set secs = seconds MOD 60', 'output mins , secs']
    assert out(c) == [(3, 20)]
    Q('DIV and MOD', 1590, '2022 C1 Q6', 'DIV and MOD read, not written: the first marks of the 2022 question', 'A stopwatch stores a time as a number of seconds. The algorithm below is run.',
      ('a', 'State the two values that are output.', 2, '3|20'), ('b', 'State the purpose of the algorithm.', 1, 'it changes a number of seconds into minutes and seconds'),
      ('c', 'State the values that are output when line 1 is changed to set seconds = 45.', 2, '0|45'), code=c)
    assert [n for n in range(1, 21) if n % 6 == 0] == [6, 12, 18] and 347 % 10 == 7 and 347 // 10 % 10 == 4
    Q('DIV and MOD', 1650, '2022 C1 Q6', 'three everyday uses of MOD, each one line', 'MOD gives the remainder of a division and DIV gives the whole number part.',
      ('a', 'Write a condition that is TRUE only when the whole number n is even.', 1, 'n MOD 2 = 0'), ('b', 'Write an expression that gives the last digit of n, and an expression that gives n without its last digit.', 2, 'n MOD 10|n DIV 10'),
      ('c', 'The output is shown in rows of 6 items. Items are counted from 1 in the variable count. Write a condition that is TRUE when a new row should be started after an item.', 1, 'count MOD 6 = 0'),
      ('d', 'State the value of (347 DIV 10) MOD 10.', 1, '4'))
    Q('Selection', 1610, '2020 C1 Q3', 'the constructs explained with a use for each, as real papers ask with a listing', 'Programs are built from sequence, selection and repetition.',
      ('a', 'Explain what is meant by selection and give an example of its use in a program for a cash machine.', 2, 'a condition decides which instructions are carried out|for example, the money is given only if the balance is large enough'),
      ('b', 'Explain what is meant by repetition and give an example of its use in the same program.', 2, 'a set of instructions is carried out more than once|for example, the PIN is asked for until it is correct or three attempts have been made'),
      ('c', 'Explain why the order of the instructions matters, using the same program.', 1, 'for example, the balance must be checked before the money is given'))
    f = ['input temp', 'if (temp < 0) then', '    output "Ice"', 'else if (temp < 100) then', '    output "Water"', 'else', '    output "Steam"', 'end if']
    assert [out(f, None, [t])[0] for t in (-4, 0, 100)] == ['Ice', 'Water', 'Steam']
    Q('Selection', 1580, '2020 C1 Q11', 'one output for each value, including the two values on a boundary', 'The algorithm below is part of a science program.',
      ('a', 'State the output for each of these inputs: -4, 0, 100.', 3, 'Ice|Water|Steam'), ('b', 'State the range of values for which Water is output.', 1, 'from 0 up to, but not including, 100'),
      ('c', 'Explain why line 4 does not need to test that temp is at least 0.', 1, 'line 4 is reached only when the test in line 2 is false, so temp must already be at least 0'), code=f)
    Q('Language levels', 1630, '2019 C1 Q1', 'the difference between levels applied to three short pieces of code', 'The same instruction is shown in three forms.\nForm 1: 1011 0110 0000 0101\nForm 2: MOV R1, #5\nForm 3: set count = 5',
      ('a', 'State which form is high-level language, which is assembly language and which is machine code.', 2, 'form 1 is machine code and form 3 is high-level language|form 2 is assembly language'),
      ('b', 'State which form can be carried out directly by the processor, and explain what must be done to the other two.', 2, 'form 1|the others must be translated, form 2 by an assembler and form 3 by a compiler or an interpreter'),
      ('c', 'State one advantage of form 3 over form 2 for a programmer.', 1, 'it is easier to read and write, or it can be used on different types of processor'))
    Q('Self-documenting code', 1600, '2020 C1 Q3', 'annotation, names and layout: the points of the 2020 scheme found in one example', 'Two programmers have written the same calculation.\nProgrammer 1: set x = a * b * 1.2\nProgrammer 2: set totalPrice = quantity * unitPrice * VAT_RATE',
      ('a', 'State which version is self-documenting and give two reasons.', 3, "programmer 2's version|the identifiers describe the data that they hold|a named constant is used in place of the number 1.2"),
      ('b', 'Explain one advantage of using a constant for the rate of VAT.', 2, 'if the rate changes, it has to be altered in only one place|so mistakes are less likely (or, its value cannot be changed by accident while the program runs)'),
      ('c', 'State one other way of making a program easier to understand.', 1, 'comments, indentation, blank lines or short subprograms'))
    Q('Validation and verification', 1590, '2019 C1 Q11', 'matching a named check to the error it catches', 'State the validation check that would find each of the following errors in a form on a website.',
      ('a', 'The user leaves the surname box empty.', 1, 'presence check'), ('b', 'The user types 45 for the month of birth.', 1, 'range check'), ('c', 'The user types "ten" for the number of tickets.', 1, 'type check'),
      ('d', 'The user types a mobile telephone number with only nine digits.', 1, 'length check'), ('e', 'The user types a postcode as 12 CF3 instead of letters followed by digits.', 1, 'format check'))
    Q('BNF and syntax diagrams', 1660, '2017 C1 Q8', 'reading a given definition: the step before producing one', 'A shop uses the definitions below for the size of a shirt.\n<digit> ::= 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9\n<letter> ::= S | M | L\n<size> ::= <letter> | <digit> <digit> | X <size>',
      ('a', 'State whether each of the following is a valid size: M, 16, XXL, 8, X12.', 3, 'M, 16 and XXL are valid|8 is not valid|X12 is valid|!Award 1 mark for M, 16 and XXL together.'),
      ('b', 'Explain why 8 is given the answer that you have chosen.', 1, 'a size made of digits must have exactly two of them'),
      ('c', 'State the name given to a definition, such as <size>, that uses itself, and explain what it allows here.', 2, 'recursive|any number of X characters can come before the rest of the size'))
    Q('Paradigms', 1640, '2026 C1 Q2', 'naming a paradigm from a clear description, then one use of each', 'State the programming paradigm that is being described in each case and give one suitable use for it.',
      ('a', 'The program is a set of step by step instructions, divided into subprograms.', 2, 'procedural|for example, a program that calculates wages'),
      ('b', 'The program is made of classes that hold both data and the methods that use the data.', 2, 'object-oriented|for example, a game with many kinds of character'),
      ('c', 'The programmer states the facts and rules, or what is wanted, and not how to find it.', 2, 'declarative (accept logic)|for example, an expert system or a database query'))

def procedures(B):
    Q = kit(B, 'Procedural programming', 'rb_proc'); PP, PL = 'Procedural programming', 'Parameters, lifetime and scope'
    f = ['declare function area(w, h)', '    set a = w * h', '    return a', 'end function', 'output area(4, 5)', 'output area(2, 3) + area(1, 6)']
    assert out(f) == [20, 12]
    Q(PP, 1600, '2019 C1 Q5', 'the 2019 function read rather than described', 'The program below contains a function.',
      ('a', 'State the two values that are output.', 2, '20|12'), ('b', 'State the line number of the statement that sends a value back from the function.', 1, '3'),
      ('c', 'State the two parameters of the function.', 1, 'w and h'), ('d', 'Write a statement that outputs the area of a room that is 7 metres wide and 3 metres high.', 1, 'output area(7, 3)'), code=f)
    Q(PP, 1620, '2023 C1 Q9', 'benefits of subprograms, each tied to the example', 'A program for a theatre prints a ticket in five different places. The programmer writes a procedure called printTicket and calls it each time.',
      ('a', 'Give three advantages of using a procedure here.', 3, 'the code is written only once, so the program is shorter|a change to the ticket is made in one place|the procedure can be tested on its own|the program is easier to read|the procedure can be used again in another program'),
      ('b', 'The name of the show and the seat number are different on every ticket. Explain how the same procedure can print them all.', 2, 'the name of the show and the seat number are parameters|different values are passed to them in each call'),
      ('c', 'State what happens after the last line of the procedure has been carried out.', 1, 'the program continues from the line after the call'))
    g = ['set level = 1', 'declare procedure bonus()', '    set points = 50', '    set level = level + 1', 'end procedure', 'call bonus()', 'output level']
    import pseudo; assert pseudo.run(g, shared=('level',))['OUT'] == [(2,)]
    Q(PL, 1650, '2022 C1 Q4', 'scope as a yes or no question about each line', 'In the program below, level is a global variable and points is a local variable.',
      ('a', 'State the value that is output by line 7.', 1, '2'), ('b', 'The line output points is added after line 7. Explain why this causes an error.', 2, 'points is local to the procedure bonus|it does not exist outside it (its memory was released when the procedure ended)'),
      ('c', 'State when memory is given to points and when it is released.', 2, 'when the procedure is called|when the procedure ends'), ('d', 'State the line that shows that a procedure can use a global variable.', 1, 'line 4'), code=g)
    Q(PL, 1640, '2022 C1 Q4', 'by value and by reference on one line of numbers each', 'The procedure addTax(p) adds 20 to its parameter p. A program sets cost to 100, calls addTax(cost) and then outputs cost.',
      ('a', 'State the output if the parameter is passed by value.', 1, '100'), ('b', 'State the output if the parameter is passed by reference.', 1, '120'),
      ('c', 'Explain the difference between your two answers.', 3, 'by value, the procedure is given a copy of the data|so changes to the copy do not affect cost|by reference, the procedure is given the address of cost, so it changes cost itself'))
    Q(PL, 1610, '2019 C1 Q5', 'constants and variables, asked with the lifetime and scope program on real papers', 'A program for a petrol station uses the identifiers PRICE_PER_LITRE and litres.',
      ('a', 'State which should be a constant and which should be a variable, giving a reason for each.', 2, 'PRICE_PER_LITRE is a constant because its value does not change while the program runs|litres is a variable because it is different for each customer'),
      ('b', 'Give two advantages of using a named constant.', 2, 'its value cannot be changed by accident|its value can be updated in one place|the name makes the program easier to understand'),
      ('c', 'State what is meant by the scope of an identifier.', 1, 'the part of the program in which it can be used'))
    Q(PP, 1660, '2018 C1 Q6', 'standard functions used in one line each', 'A programming language has these standard functions: length(s) returns the number of characters in s, upper(s) returns s in capital letters, and round(x, d) returns x to d decimal places.',
      ('a', 'State the value of each of the following: length("RACE"), upper("Pit"), round(3.14159, 2).', 3, '4|PIT|3.14'),
      ('b', 'Write a condition that is TRUE when a password held in pw has fewer than 8 characters.', 1, 'length(pw) < 8'),
      ('c', 'Give two reasons for using a standard function instead of writing your own.', 2, 'it has already been tested, so it is reliable|it saves time|it may be more efficient'))

def objects(B):
    Q = kit(B, 'Object-oriented programming', 'rb_oop'); T, C, I = 'Object-oriented terms', 'Classes and objects', 'Inheritance and polymorphism'
    Q(T, 1580, '2021 C1 Q9', 'four terms matched to four plain descriptions', 'State the object-oriented term that is described in each case.',
      ('a', 'A template from which objects are made.', 1, 'class'), ('b', 'A subprogram that belongs to a class.', 1, 'method'), ('c', 'An item of data that belongs to an object.', 1, 'attribute (accept property)'),
      ('d', 'The method that runs when an object is created.', 1, 'constructor'), ('e', 'Creating an object from a class.', 1, 'instantiation'))
    Q(C, 1600, '2020 C1 Q9', 'the 2020 class table with the class given and the choices asked for', 'A program for a cinema has a class called Film.',
      ('a', 'Suggest three attributes of the class and a suitable data type for each.', 3, 'title: string|length in minutes: integer|age rating: integer or string|price of a ticket: real|director: string'),
      ('b', 'Suggest two methods of the class and state what each one does.', 2, 'getTitle: returns the title of the film|setPrice: changes the price of a ticket|isAllowed: is given an age and returns TRUE if the person can see the film'),
      ('c', 'The program creates an object for each film that is showing this week. There are 14 films. State how many times the class is defined.', 1, 'once'))
    Q(I, 1620, '2017 C1 Q2', 'inheritance read from a diagram in words', 'A program for an airport has a class Aircraft with the attributes registration and maxSpeed and the method takeOff(). The class Helicopter inherits from Aircraft. It has the attribute rotorLength and the method hover().',
      ('a', 'State which is the superclass (parent) and which is the subclass (child).', 1, 'Aircraft is the superclass and Helicopter is the subclass'),
      ('b', 'List all of the attributes and all of the methods of a Helicopter object.', 2, 'registration, maxSpeed and rotorLength|takeOff() and hover()'),
      ('c', 'State whether hover() can be used with an object of the class Aircraft, giving a reason.', 1, 'no, because a superclass does not have the methods of its subclasses'),
      ('d', 'Give one advantage of using inheritance here.', 1, 'the code for registration, maxSpeed and takeOff() does not have to be written again'))
    Q(T, 1640, '2020 C1 Q9', 'public and private decided for each member, with the reason', 'The class Thermostat has the attribute target, the temperature that has been set, and the methods setTarget(t) and getTarget(). The temperature must always be from 5 to 30.',
      ('a', 'State which of the three should be private and which should be public.', 2, 'target should be private|setTarget and getTarget should be public'),
      ('b', 'Explain how this makes sure that the temperature is always from 5 to 30.', 2, 'target can be changed only by calling setTarget|setTarget can check the value before it stores it'),
      ('c', 'State the name of this principle.', 1, 'encapsulation'))
    Q(C, 1650, '2020 C1 Q9', 'reading statements that use objects: which one is changed, and why', 'The class Player has the public methods addPoints(p), which adds p to the points of the player, and getPoints(), which returns them. A new player has 0 points. These statements are carried out:\nset p1 = new Player("Ana")\nset p2 = new Player("Raj")\np1.addPoints(10)\np2.addPoints(5)\np1.addPoints(3)',
      ('a', 'State the number of objects and the number of classes.', 2, 'two objects|one class'), ('b', 'State the values returned by p1.getPoints() and p2.getPoints().', 2, '13|5'),
      ('c', 'Explain why the two values are different although both objects are made from the same class.', 1, 'each object has its own copy of the attributes'))
    Q(I, 1660, '2021 C1 Q9', 'polymorphism recognised from what is output', 'The classes Dog, Cat and Duck all inherit from the class Animal. Each has its own version of the method speak(). An array holds one object of each class. A loop calls speak() for each element of the array, and Woof, Meow and Quack are output.',
      ('a', 'State the term for methods that have the same name but behave differently in different classes.', 1, 'polymorphism'),
      ('b', 'Explain how the program knows which version of speak() to use.', 1, 'the version that belongs to the class of the object is used'),
      ('c', 'A new class, Cow, is added. State what must be written in this class and explain why the loop does not have to change.', 2, 'its own version of speak()|the loop already calls speak() for whatever object is in the array'),
      ('d', 'State what is meant by overriding a method.', 1, 'a subclass has its own version of a method that is in its superclass'))
    Q('Object-oriented programming', 1620, '2017 C1 Q2', 'the advantages of the paradigm, which the 2017 question asks for in prose', 'A company is going to write a large game. The team leader wants to use an object-oriented language.',
      ('a', 'Describe three advantages of the object-oriented approach for this project.', 3, 'classes can be used again in this game or in others|different programmers can work on different classes|inheritance avoids writing the same code more than once|encapsulation protects data from other parts of the program|a class can be tested on its own|objects match things in the game, so the design is easier to understand'),
      ('b', 'Describe one disadvantage.', 1, 'more planning is needed before coding starts|the program may be larger or slower|programmers may need training'))
    Q(C, 1670, '2024 C1 Q8', 'a short listing of a class with each part named', 'Below is part of a class for a bank card.\n1 class Card\n2     private balance\n3     public procedure new(amount)\n4         set balance = amount\n5     end procedure\n6     public function pay(cost)\n7         if (cost <= balance) then\n8             set balance = balance - cost\n9             return TRUE\n10        end if\n11        return FALSE\n12    end function\n13 end class',
      ('a', 'State the line number on which each of the following starts: an attribute, the constructor, a method that returns a value.', 3, 'line 2|line 3|line 6'),
      ('b', 'A card is created with 20 in its balance. State the value returned by, and the balance after, each of these calls, which are made in this order: pay(15), pay(8).', 2, 'pay(15) returns TRUE and the balance is 5|pay(8) returns FALSE and the balance is still 5'),
      ('c', 'Write a statement that creates a card called c1 with 50 in its balance.', 1, 'set c1 = new Card(50)'))
    Q('Object-oriented programming', 1640, '2026 C1 Q2', 'procedural and object-oriented compared on three fixed points', 'Compare procedural programming with object-oriented programming in terms of each of the following.',
      ('a', 'How the program is divided up.', 2, 'procedural: into procedures and functions|object-oriented: into classes and objects'),
      ('b', 'Where the data is held.', 2, 'procedural: in variables that are separate from the subprograms that use them|object-oriented: inside objects, with the methods that use it'),
      ('c', 'How code can be used again.', 2, 'procedural: by calling a subprogram or using a library|object-oriented: by using a class again or by inheriting from it'))
    Q(I, 1610, '2017 C1 Q2', 'sorting attributes between a parent and two children', 'A music shop sells guitars and pianos. For every instrument it stores the make and the price. For a guitar it also stores the number of strings, and for a piano the number of pedals.',
      ('a', 'Suggest a superclass and state the attributes that it should have.', 2, 'Instrument|make and price'), ('b', 'State the two subclasses and the attribute that belongs in each.', 2, 'Guitar: number of strings|Piano: number of pedals'),
      ('c', 'The shop starts to sell violins. State what must be added to the program.', 1, 'a new class, Violin, that inherits from Instrument'))
    Q(T, 1590, '2021 C1 Q9', 'class and object told apart in a list', 'The following are part of a program for a railway: Train, the 09:15 to Cardiff, Station, Swansea station, numberOfPlatforms, stop().',
      ('a', 'State the two items that are classes.', 1, 'Train and Station'), ('b', 'State the two items that are objects, and the class to which each belongs.', 2, 'the 09:15 to Cardiff is an object of the class Train|Swansea station is an object of the class Station'),
      ('c', 'State which item is an attribute and which is a method.', 2, 'numberOfPlatforms is an attribute|stop() is a method'))
    Q(C, 1630, '2020 C1 Q9', 'why get and set methods exist, on one attribute', 'The class Patient has a private attribute called dateOfBirth and a public method called getAge().',
      ('a', 'Explain why another part of the program cannot use dateOfBirth directly.', 1, 'it is private, so only the methods of the class can use it'),
      ('b', 'Explain why the class does not need an attribute called age.', 2, 'the age can be calculated from the date of birth and the date today|a stored age would become wrong after each birthday'),
      ('c', 'The programmer changes the way that the date of birth is stored. Explain why the rest of the program does not have to be changed.', 2, 'the rest of the program uses only getAge()|as long as getAge() still returns the age, the change is hidden inside the class'))

def recursion(B):
    Q = kit(B, 'Recursion', 'rb_rec'); TH, TR, R = 'Recursion theory', 'Recursion traces', 'Recursion'
    def fn(lines, call): return out(lines, None, None, 'OUT.append((%s,))' % call)[0]
    c = ['declare function stars(n)', '    if (n = 0) then', '        return 0', '    else', '        return 2 + stars(n - 1)', '    end if', 'end function']
    assert [fn(c, 'stars(%d)' % i) for i in (0, 1, 3)] == [0, 2, 6]
    Q(TR, 1600, '2018 C1 Q8', 'a one-step recursion followed for the smallest values first', 'Below is a recursive function.',
      ('a', 'State the value returned by stars(0) and by stars(1).', 2, '0|2'), ('b', 'State the value returned by stars(3).', 1, '6'), ('c', 'State what the function calculates.', 1, 'n multiplied by 2'),
      ('d', 'State the line that contains the base case value and the line that contains the recursive call.', 2, 'line 3|line 5'), code=c)
    c = ['declare procedure up(n)', '    if (n > 0) then', '        call up(n - 1)', '        output n', '    end if', 'end procedure', 'call up(4)']
    assert out(c) == [1, 2, 3, 4]; d = [c[0], c[1], c[3], c[2]] + c[4:]; assert out(d) == [4, 3, 2, 1]
    Q(TR, 1660, '2018 C1 Q8', 'the order of the output depends on which side of the call it is on', 'The program below contains a recursive procedure.',
      ('a', 'State the output, in order.', 2, 'the numbers 1, 2, 3 and 4|in this order'), ('b', 'Lines 3 and 4 are exchanged. State the output.', 1, '4, 3, 2, 1'),
      ('c', 'State what happens when up(0) is called.', 1, 'nothing is output and the procedure ends'), ('d', 'State the total number of times that the procedure is called, including the call with 0.', 1, '5'), code=c)
    Q(TH, 1590, '2019 C1 Q9', 'the good and bad points of recursion, the standard short item', 'Some problems can be solved with recursion or with a loop.',
      ('a', 'State two advantages of recursion.', 2, 'the code can be shorter|it can be easier to understand for a problem that is defined in terms of itself, such as a tree|less code means fewer places for mistakes'),
      ('b', 'State two disadvantages of recursion.', 2, 'more memory is used, because each call is stored on the stack|it can be slower, because of the time taken to make each call|the stack may overflow|it can be harder to trace'),
      ('c', 'Name one data structure that is often processed with recursion.', 1, 'a (binary) tree'))
    Q(TH, 1610, '2018 C1 Q8', 'what goes wrong without a base case, in the right order', 'A student writes this function:\nfunction count(n)\n    return 1 + count(n - 1)\nend function',
      ('a', 'State what is missing from the function.', 1, 'a base case (a condition that stops the recursion)'), ('b', 'Describe what happens when count(3) is called.', 3, 'the function calls itself again and again, with 2, 1, 0, -1 and so on|each call uses more of the stack|the stack becomes full (stack overflow) and the program stops with an error'),
      ('c', 'Write the line or lines that should be added so that count(3) returns 3.', 2, 'if (n = 0) then return 0|placed before the recursive call'))
    c = ['declare function total(n)', '    if (n = 1) then', '        return 5', '    else', '        return total(n - 1) + 3', '    end if', 'end function']
    v = [fn(c, 'total(%d)' % i) for i in range(1, 6)]; assert v == [5, 8, 11, 14, 17]
    Q(R, 1620, '2020 C1 Q1', 'a sequence rule turned into calls, as a table to fill', 'A cinema has 5 seats in row 1. Each row has 3 more seats than the row in front of it. The function below returns the number of seats in row n.',
      ('a', 'State the value returned by total(1), total(2) and total(5).', 3, '5|8|17'), ('b', 'State the line that shows that each row has 3 more seats.', 1, 'line 5'),
      ('c', 'Another cinema has 10 seats in row 1 and each row has 2 more than the row in front. State the changes to the function.', 2, 'line 3: return 10|line 5: return total(n - 1) + 2'), code=c)
    c = ['declare function power(n)', '    if (n = 0) then', '        return 1', '    else', '        return 10 * power(n - 1)', '    end if', 'end function']; assert fn(c, 'power(3)') == 1000
    w = ['set result = 1', 'for i = 1 to n', '    set result = result * 10', 'next i']; assert out(w + ['output result'], {'n': 3}) == [1000]
    Q(R, 1670, '2020 C1 Q1', 'a recursive function set beside its loop, comparing the two line by line', 'The recursive function below returns 10 to the power n.\nThe same answer can be found with a loop:\nset result = 1\nfor i = 1 to n\n    set result = result * 10\nnext i',
      ('a', 'State the value returned by power(3).', 1, '1000'), ('b', 'State the line of the loop version that does the same job as the base case.', 1, 'set result = 1'),
      ('c', 'State the number of times that power is called when n is 3, and the number of times that the loop is repeated when n is 3.', 2, '4 calls|3 repetitions'),
      ('d', 'State which version uses less memory, giving a reason.', 2, 'the loop|only a few variables are stored, but the recursive version adds to the stack for every call'), code=c)
    c = ['declare function find(n)', '    if (box[n] = "key") then', '        return n', '    else', '        return find(n + 1)', '    end if', 'end function']
    assert out(c, {'box': ['pen', 'cup', 'key', 'map']}, None, 'OUT.append((find(0),))') == [2]
    Q(TR, 1640, '2018 C1 Q8', 'a search done recursively, with the missing case easy to spot', 'The array box holds pen, cup, key, map, from index 0 to index 3. The function below is called with find(0).',
      ('a', 'List the calls that are made, in order.', 1, 'find(0), find(1), find(2)'), ('b', 'State the value that is returned.', 1, '2'),
      ('c', 'Explain what goes wrong if key is not in the array.', 2, 'the function keeps calling itself after the last element|it reads past the end of the array, which causes an error'),
      ('d', 'State an extra condition that should be tested to prevent this.', 1, 'whether n is greater than 3 (the last index), in which case return -1 or a message'), code=c)
    Q(TH, 1650, '2019 C1 Q9', 'what is put on the stack and taken off, for one small call', 'A recursive function f is called with f(2). It calls f(1), which calls f(0). f(0) is the base case.',
      ('a', 'State the number of calls of f that are on the stack while f(0) is running.', 1, '3'), ('b', 'State which call is removed from the stack first and which is removed last.', 2, 'f(0) is removed first|f(2) is removed last'),
      ('c', 'Explain why the parameter n can have three different values at the same time.', 1, 'each call has its own copy of its parameters and local variables on the stack'), ('d', 'State what is meant by stack overflow.', 1, 'there is no more room on the stack for another call'))
    c = ['declare function halves(n)', '    if (n <= 1) then', '        return 0', '    else', '        return 1 + halves(n DIV 2)', '    end if', 'end function']; assert [fn(c, 'halves(%d)' % i) for i in (1, 8, 20)] == [0, 3, 4]
    Q(TR, 1680, '2024 C1 Q3', 'the value of n written out for each call, then counted', 'The function below counts how many times a number can be halved before it reaches 1. DIV gives the whole number part of a division.',
      ('a', 'List the values of n in each call when halves(20) is called.', 2, '20, 10, 5|then 2, 1'), ('b', 'State the value returned by halves(20).', 1, '4'),
      ('c', 'State the value returned by halves(8).', 1, '3'), ('d', 'State the value returned by halves(1), and explain why no other call is made.', 2, '0|n <= 1 is TRUE, so the base case is used'), code=c)
    Q(TH, 1580, '2018 C1 Q8', 'recursion recognised in everyday definitions', 'For each of the following, state whether or not the definition is recursive, giving a reason.',
      ('a', 'A folder can contain files and other folders.', 2, 'recursive|a folder is described using a folder'), ('b', 'A week is seven days.', 1, 'not recursive, because the word week is not used in its own definition'),
      ('c', "A person's ancestors are their parents and the ancestors of their parents.", 2, 'recursive|ancestors are described using ancestors'))
    c = ['declare function mult(a, b)', '    if (b = 0) then', '        return 0', '    else', '        return a + mult(a, b - 1)', '    end if', 'end function']; assert fn(c, 'mult(6, 3)') == 18
    Q(R, 1610, '2020 C1 Q1', 'the calls of one multiplication put into order and added up', 'The function below multiplies two whole numbers by adding.',
      ('a', 'Complete the working for mult(6, 3): 6 + mult(6, 2) = 6 + 6 + mult(6, 1) = ...', 2, '6 + 6 + 6 + mult(6, 0)|6 + 6 + 6 + 0 = 18'), ('b', 'State which parameter changes in each call and by how much.', 1, 'b, which goes down by 1'),
      ('c', 'State what happens if the function is called with b = -1.', 2, 'b never becomes 0|so the function never reaches the base case and the stack overflows'), code=c)
    c = ['declare function sumDown(n)', '    if (n <= 0) then', '        return 0', '    else', '        return n + sumDown(n - 2)', '    end if', 'end function']; assert [fn(c, 'sumDown(%d)' % i) for i in (7, 6, 0)] == [16, 12, 0]
    Q(TR, 1650, '2024 C1 Q3', 'steps of 2, so odd and even starts end at different base values', 'Below is a recursive function.',
      ('a', 'State the numbers that are added when sumDown(7) is called, and the value returned.', 2, '7, 5, 3 and 1|16'), ('b', 'State the value returned by sumDown(6).', 1, '12'),
      ('c', 'Line 2 is changed to if (n = 0) then. State which of sumDown(7) and sumDown(6) would never end, and explain why.', 2, 'sumDown(7)|n goes from 1 to -1, so it is never equal to 0'), code=c)

def testing(B):
    Q = kit(B, 'Testing and debugging', 'rb_test'); E, D, T, TT = 'Errors', 'Test data and dry runs', 'Testing', 'Trace tables'
    c = ['set x = 3', 'set y = 10', 'while (x < y)', '    set x = x + 2', '    set y = y - 1', 'end while', 'output x , y']
    assert out(c) == [(9, 7)]
    Q(TT, 1620, '2020 C1 Q11', 'two variables changing in a short loop', 'The algorithm below is run.',
      ('a', 'Complete a trace table to show the values of x and y after each time round the loop.', 3, 'x = 5, y = 9|x = 7, y = 8|x = 9, y = 7'), ('b', 'State the output.', 1, '9 and 7'), ('c', 'Explain why the loop ends.', 1, 'x is no longer less than y'), code=c)
    c = ['set count = 0', 'for i = 0 to 5', '    if (a[i] > 10) then', '        set count = count + 1', '    end if', 'next i', 'output count']
    assert out(c, {'a': [12, 7, 10, 15, 3, 11]}) == [3]
    Q(TT, 1610, '2020 C1 Q11', 'one pass over a six element array with a count', 'The array a holds 12, 7, 10, 15, 3, 11, from index 0 to index 5. The algorithm below is run.',
      ('a', 'State the values of i for which line 4 is carried out.', 1, '0, 3 and 5'), ('b', 'State the output.', 1, '3'), ('c', 'State the purpose of the algorithm.', 1, 'it counts the elements that are greater than 10'),
      ('d', 'Line 3 is changed to if (a[i] >= 10) then. State the new output and explain the difference.', 2, '4|the element with the value 10 is now counted'), code=c)
    c = ['set word = ""', 'for i = 1 to 3', '    for j = 1 to i', '        set word = word + "*"', '    next j', 'next i', 'output word']; assert out(c) == ['******']
    Q(TT, 1660, '2020 C1 Q11', 'nested loops counted by hand for a very small size', 'The algorithm below is run. The + operator joins two strings.',
      ('a', 'State the number of times that line 4 is carried out when i is 1, when i is 2 and when i is 3.', 2, '1 when i is 1 and 2 when i is 2|3 when i is 3'), ('b', 'State the output.', 1, 'six * characters (******)'),
      ('c', 'State the output if line 2 is changed to for i = 1 to 4.', 1, 'ten * characters (**********)'), code=c)
    Q(T, 1600, '2019 C1 Q4', 'black box and white box from what the tester can see', 'A program calculates the cost of sending a parcel. Two people test it. Tester 1 has the specification but has not seen the code. Tester 2 reads the code and chooses data so that every line is carried out.',
      ('a', 'State the type of testing that is being done by each tester.', 2, 'tester 1: black box testing|tester 2: white box testing'),
      ('b', 'Give one advantage of each type of testing.', 2, 'black box: it checks the program against what the user asked for, or it can be done by someone who cannot program|white box: every path through the code can be checked'),
      ('c', 'State one kind of error that tester 2 might miss.', 1, 'something in the specification that has been left out of the program'))
    Q(T, 1620, '2019 C1 Q4', 'unit, integration and system testing put in order', 'A team of programmers is writing a system for a library. Each programmer writes one module.',
      ('a', 'Describe what is meant by unit testing, integration testing and system testing.', 3, 'unit testing: each module is tested on its own|integration testing: modules are tested together, to check that data passes between them correctly|system testing: the whole system is tested against the specification'),
      ('b', 'State the order in which they are carried out.', 1, 'unit, integration, system'), ('c', 'Explain why the modules are not simply joined together and tested once.', 1, 'an error would be harder to find, because it could be in any of the modules'))
    Q(D, 1590, '2019 C1 Q11', 'normal, boundary and erroneous data picked from a list', 'A lift can carry from 0 to 8 people. A program accepts the number of people as a whole number. These test data are suggested: 5, 0, 8, 9, -1, "six", 3.',
      ('a', 'State the test data that are normal but not boundary data.', 1, '5 and 3'), ('b', 'State the two values that are the boundaries of the data that should be accepted.', 1, '0 and 8'),
      ('c', 'State the whole numbers from the list that should be rejected.', 1, '9 and -1'), ('d', 'State the item that is of the wrong type and what the program should do when it is entered.', 2, '"six"|output an error message and ask for the number again'))
    Q(D, 1630, '2019 C1 Q11', 'a small test plan table with one row done', 'A program works out the cost of posting a letter. Up to 100 g costs £1. More than 100 g and up to 750 g costs £2. Anything heavier is not accepted. The first line of the test plan is: test 1, weight 50, normal data, expected result £1.',
      ('a', 'Give the weight, the reason and the expected result for a test at the boundary between the two prices.', 2, 'weight 100, boundary data, expected result £1 (or weight 101, expected result £2)|the reason is that it checks whether 100 is included in the lower price'),
      ('b', 'Give the weight, the reason and the expected result for a test of data that should not be accepted.', 2, 'a weight of more than 750, or a negative weight|erroneous data, expected result an error message'),
      ('c', 'Explain why the expected result is written before the program is run.', 1, 'so that the actual result can be compared with it fairly'))
    c = ['set total = 0', 'for i = 1 to 4', '    input price', '    set total = price', 'next i', 'output total']; assert out(c, None, [3, 5, 2, 4]) == [4]
    Q(E, 1600, '2024 C1 Q6', 'a one-line logic error found from its output', 'The algorithm below should output the total of four prices. When 3, 5, 2 and 4 are input, the output is 4.',
      ('a', 'State the output that was expected.', 1, '14'), ('b', 'State the line that contains the error and write the correct line.', 2, 'line 4|set total = total + price'),
      ('c', 'State the type of error and explain why the translator did not report it.', 2, 'a logical error|the line follows the rules of the language, so it can be translated and run'), code=c)
    c = ['set i = 1', 'while (i <> 10)', '    output i', '    set i = i + 2', 'end while']
    Q(E, 1650, '2024 C1 Q6', 'an endless loop explained and mended in one change', 'A student writes the algorithm below to output the odd numbers that are less than 10. It never stops.',
      ('a', 'State the first six values of i.', 1, '1, 3, 5, 7, 9, 11'), ('b', 'Explain why the loop does not stop.', 2, 'i is always odd|so it is never equal to 10 and the condition is always TRUE'),
      ('c', 'Write the change to line 2 that corrects the algorithm.', 1, 'while (i < 10)'), ('d', 'State the type of error that this is.', 1, 'a logical error'), code=c)
    Q(E, 1580, '2024 C1 Q6', 'three types of error, one mark for the name and one for an example', 'Give an example of each of the following types of error in a program, and state when each would be found.',
      ('a', 'syntax error', 2, 'for example, a missing bracket or a misspelt keyword|when the program is translated'), ('b', 'execution (run-time) error', 2, 'for example, dividing by zero or opening a file that does not exist|while the program is running'),
      ('c', 'logical error', 2, 'for example, using < instead of >|when the results are checked during testing'))
    Q(T, 1640, '2026 C1 Q7', 'debugging tools matched to a use', 'A programmer is looking for an error in a program of 2000 lines. The error appears only after the program has been running for some time.',
      ('a', 'Describe how a breakpoint could be used.', 2, 'the programmer marks a line of the program|the program stops when it reaches this line, so that the values of the variables can be examined'),
      ('b', 'Describe how single stepping could then be used.', 1, 'the program is run one line at a time, so that the line on which a value becomes wrong can be found'),
      ('c', 'Describe how a watch on a variable could be used.', 1, 'the value of the variable is shown as it changes'), ('d', 'State one simpler method that needs no special tools.', 1, 'add extra output statements to show the values, or dry run the algorithm on paper'))
    c = ['input n', 'set f = 1', 'repeat', '    set f = f * n', '    set n = n - 1', 'until (n = 0)', 'output f']; assert out(c, None, [4]) == [24]
    Q(D, 1670, '2020 C1 Q11', 'a dry run, then the value that breaks it', 'The algorithm below is tested with whole numbers.',
      ('a', 'State the output when 4 is input.', 1, '24'), ('b', 'State the values of n and f at the end of each repetition when 4 is input.', 2, 'n = 3, f = 4 and n = 2, f = 12|n = 1, f = 24 and n = 0, f = 24'),
      ('c', 'Explain what happens when 0 is input, and state a change to the algorithm that prevents it.', 2, 'n becomes -1 and is never 0 again, so the loop does not end|use a while loop that tests n > 0 at the start (or check the input)'), code=c)

def basics(B):
    Q = kit(B, 'Algorithms', 'rb_algo'); BA, W = 'Algorithm basics', 'Writing algorithms'
    c = ['input n', 'if (n MOD 2 = 0) then', '    output "even"', 'else', '    output "odd"', 'end if']; assert out(c, None, [7]) == ['odd']
    Q(BA, 1580, '2018 C1 Q9', 'five lines read, then one changed', 'The algorithm below is run. MOD gives the remainder of a division.',
      ('a', 'State the output when 7 is input and when 12 is input.', 2, 'odd|even'), ('b', 'State the value of n MOD 2 when n is 7.', 1, '1'), ('c', 'State the change to line 2 so that the algorithm tests whether a number can be divided exactly by 5.', 1, 'if (n MOD 5 = 0) then'),
      ('d', 'State the construct that is used in lines 2 to 6.', 1, 'selection'), code=c)
    c = ['set big = a[0]', 'for i = 1 to 4', '    if (a[i] > big) then', '        set big = a[i]', '    end if', 'next i', 'output big']; assert out(c, {'a': [6, 9, 2, 9, 11]}) == [11]
    Q(BA, 1620, '2017 C1 Q10', 'the standard maximum algorithm with each line given a reason', 'The array a holds 6, 9, 2, 9, 11, from index 0 to index 4. The algorithm below is run.',
      ('a', 'State the output.', 1, '11'), ('b', 'State the number of times that line 4 is carried out.', 1, '2'), ('c', 'Explain why the loop starts at 1 and not at 0.', 1, 'the first element has already been used as the starting value of big'),
      ('d', 'State two changes that make the algorithm output the smallest element.', 2, 'change > to < in line 3|change the name big to small (or, no other change is needed: the starting value is still a[0])'), code=c)
    c = ['set total = 0', 'set count = 0', 'input mark', 'while (mark <> -1)', '    set total = total + mark', '    set count = count + 1', '    input mark', 'end while', 'output total / count']; assert out(c, None, [6, 8, 7, -1]) == [7]
    Q(BA, 1650, '2024 C1 Q8', 'the 2024 count, sum and mean read rather than written', 'The algorithm below is run and the values 6, 8, 7, -1 are input.',
      ('a', 'State the final values of total and count.', 2, '21|3'), ('b', 'State the output.', 1, '7'), ('c', 'Explain the purpose of the value -1.', 1, 'it is a rogue value that shows the end of the data'),
      ('d', 'State what goes wrong if -1 is the first value that is input.', 1, 'count is 0, so there is a division by zero'), code=c)
    r = ['input length', 'input width', 'set area = length * width', 'set tins = area DIV 12', 'if (area MOD 12 > 0) then', '    set tins = tins + 1', 'end if', 'output tins']; assert [out(r, None, x)[0] for x in ([5, 6], [4, 6])] == [3, 2]
    Q(W, 1670, '2022 C1 Q6', 'a sequence with one decision: the shortest algorithm a paper asks for', 'One tin of paint covers 12 square metres. The length and the width of a wall are whole numbers of metres.\nWrite an algorithm, in pseudo-code, that inputs the length and the width of a wall and outputs the number of whole tins that are needed.',
      ('', '', 5, 'input the length and the width|calculate the area|divide the area by 12 (DIV)|add 1 when there is a remainder, but not when the area is an exact number of tins|output the number of tins'), expl=model(r))
    r = ['set count = 0', 'for i = 1 to 20', '    input age', '    if (age < 18) then', '        set count = count + 1', '    end if', 'next i', 'output count']; assert out(r, None, [17] * 4 + [18] * 16) == [4]
    Q(W, 1660, '2024 C1 Q8', 'one loop, one test and one count', 'Twenty people go into a cinema.\nWrite an algorithm, in pseudo-code, that inputs the age of each person and then outputs the number of people who are under 18.',
      ('', '', 5, 'set a count to 0 before the loop|loop 20 times|input an age inside the loop|add 1 to the count when the age is less than 18|output the count after the loop'), expl=model(r))
    r = ['repeat', '    input month', 'until (month >= 1 AND month <= 12)', 'output "Accepted"']; assert out(r, None, [0, 13, 12]) == ['Accepted']
    Q(W, 1640, '2019 C1 Q10', 'validation with a loop, the shortest useful one', 'A program needs the number of a month, from 1 to 12.',
      ('a', 'Write an algorithm, in pseudo-code, that asks for the number again and again until a valid number is input.', 3, 'a loop that contains the input|the condition tests both ends of the range|the loop ends only when the number is valid'),
      ('b', 'Explain why a repeat ... until loop is a good choice.', 1, 'the number must be input at least once'), ('c', 'State what should also be output when the number is not valid.', 1, 'a message that tells the user what is wrong'), expl=model(r))
    c = ['set a = 5', 'set b = 8', 'set a = b', 'set b = a', 'output a , b']; assert out(c) == [(8, 8)]
    Q(BA, 1610, '2018 C1 Q9', 'assignment understood: a value is copied and the old one is lost', 'A student writes the algorithm below to exchange the values of a and b.',
      ('a', 'State the output.', 1, '8 and 8'), ('b', 'Explain why the values have not been exchanged.', 2, 'line 3 replaces the value of a, so the 5 is lost|line 4 then copies 8 back into b'),
      ('c', 'Write three lines that exchange the values correctly, using a third variable called temp.', 2, 'set temp = a|then set a = b and set b = temp'), code=c)
    Q(BA, 1590, '2023 C1 Q1', 'data types and why they matter, one example each', 'State the most suitable data type for each of the following and give a reason for part (d).',
      ('a', 'whether or not a light is on', 1, 'Boolean'), ('b', 'the number of cars in a car park', 1, 'integer'), ('c', 'the average speed of a runner', 1, 'real'), ('d', 'a telephone number such as 02920 123456', 2, 'string|the zero at the start must be kept (or, it is not used in calculations, or it contains a space)'))
    c = ['set y = 1', 'set balance = 100', 'while (balance < 200)', '    set balance = balance * 1.5', '    set y = y + 1', 'end while', 'output y']; assert out(c) == [3]
    Q(BA, 1660, '2017 C1 Q10', 'a condition loop followed until it ends', 'The algorithm below models money in an account that grows by half each year.',
      ('a', 'State the values of balance after each time round the loop.', 2, '150|225'), ('b', 'State the output.', 1, '3'), ('c', 'Explain why a while loop is used here and not a for loop.', 1, 'the number of repetitions is not known before the loop starts'),
      ('d', 'State how many times the loop is carried out if the balance starts at 250.', 1, '0'), code=c)
    Q(BA, 1600, '2023 C1 Q1', 'the properties that make a set of steps an algorithm', 'A recipe says: "Mix the flour and the eggs. Bake for a while. Serve when ready."',
      ('a', 'Give two reasons why this would not be a good algorithm for a robot.', 2, '"for a while" is not exact, because no time is given|"when ready" is not something that can be tested|the amounts of flour and eggs are not given'),
      ('b', 'Rewrite the second sentence so that it could be followed exactly.', 1, 'for example, bake at 180 degrees for 25 minutes'), ('c', 'State two features that every algorithm should have.', 2, 'each step is clear and exact|it ends after a finite number of steps|it produces the correct result|the steps are in the correct order'))
    c = ['input p', 'if (p >= 50 AND p < 70) then', '    output "Silver"', 'end if', 'if (p >= 70 OR p = 1) then', '    output "Gold"', 'end if']; assert [out(c, None, [x]) for x in (50, 70, 1, 49)] == [['Silver'], ['Gold'], ['Gold'], []]
    Q(BA, 1630, '2020 C1 Q11', 'AND and OR decided for four values', 'The algorithm below is run.',
      ('a', 'State the output, if any, for each of these inputs: 50, 70, 1, 49.', 4, '50: Silver|70: Gold|1: Gold|49: nothing is output'), ('b', 'State the number of tests that are made in line 2 when p is 60, and whether each one is TRUE or FALSE.', 1, 'two, and both are TRUE'), code=c)
