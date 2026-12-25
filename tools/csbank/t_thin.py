"""Top-up for the thinnest Component 1 topics (coordinator ask, 22 Dec 2026): object-oriented programming, recursion,
legal and ethical issues and write-an-algorithm calculations. Recursive functions and model algorithms are run by
pseudo.py on several inputs; recursion values, call counts and stack depths are taken from those runs."""
import random
import pseudo
from core import pts, art
from t_os import banded

OOP, REC, LE, ALG = 'Object-oriented programming', 'Recursion', 'Legal and ethical issues', 'Algorithms'
SYN = '\nYou should draw on your knowledge, skills and understanding from a number of areas across your Computer Science course when answering this question.'

# ---------------- OOP ----------------
# (context, superclass, attributes, methods, sub1, extra attrs 1, sub2, extra attrs 2, method that subclasses override, what each does)
CLS = [
 ('a school library system', 'Item', ['title', 'itemID', 'onLoan'], ['borrow', 'giveBack'], 'Book', ['author', 'pages'], 'DVD', ['runningTime', 'ageRating'], 'loanPeriod', ('returns 3 weeks', 'returns 1 week')),
 ('a vet\'s booking system', 'Animal', ['name', 'ownerID', 'weight'], ['book', 'updateWeight'], 'Dog', ['breed', 'microchip'], 'Bird', ['species', 'wingspan'], 'checkupCost', ('returns a set fee', 'returns a lower fee')),
 ('a platform game', 'Character', ['name', 'health', 'xPos', 'yPos'], ['move', 'takeDamage'], 'Player', ['score', 'lives'], 'Enemy', ['damage', 'speed'], 'draw', ('draws the player sprite', 'draws the enemy sprite')),
 ('a car hire system', 'Vehicle', ['registration', 'make', 'dailyRate'], ['hire', 'returnVehicle'], 'Car', ['seats', 'fuelType'], 'Van', ['loadSpace', 'maxWeight'], 'hireCost', ('returns the daily rate times the number of days', 'returns the daily rate times the number of days, plus a loading charge')),
 ('a bank', 'Account', ['accountNumber', 'balance', 'owner'], ['deposit', 'withdraw'], 'CurrentAccount', ['overdraftLimit'], 'SavingsAccount', ['interestRate'], 'monthEnd', ('takes off any overdraft fees', 'adds interest')),
 ('a school timetable system', 'Person', ['name', 'email', 'dateOfBirth'], ['updateEmail', 'getAge'], 'Student', ['yearGroup', 'tutorGroup'], 'Teacher', ['department', 'staffCode'], 'printTimetable', ('prints the lessons that they attend', 'prints the lessons that they teach')),
 ('a drawing program', 'Shape', ['xPos', 'yPos', 'colour'], ['moveTo', 'setColour'], 'Circle', ['radius'], 'Rectangle', ['width', 'height'], 'area', ('returns pi times the radius squared', 'returns the width times the height')),
 ('an online shop', 'Product', ['productID', 'name', 'price', 'stock'], ['sell', 'restock'], 'Clothing', ['size', 'material'], 'Electronic', ['warrantyYears', 'power'], 'deliveryCharge', ('returns a flat rate', 'returns a charge worked out from the weight')),
 ('a hotel booking system', 'Room', ['roomNumber', 'floor', 'pricePerNight'], ['book', 'checkOut'], 'Suite', ['lounge', 'butler'], 'SingleRoom', ['deskSpace'], 'cleaningTime', ('returns 90 minutes', 'returns 30 minutes')),
 ('a music streaming app', 'MediaItem', ['title', 'durationSecs', 'plays'], ['play', 'addToPlaylist'], 'Song', ['artist', 'album'], 'Podcast', ['host', 'episodeNumber'], 'describe', ('outputs the title and artist', 'outputs the title, host and episode number')),
 ('a zoo management system', 'Enclosure', ['enclosureID', 'area', 'capacity'], ['addAnimal', 'clean'], 'Aquarium', ['waterTemp', 'volume'], 'Aviary', ['height', 'netting'], 'dailyCheck', ('lists the water tests to do', 'lists the netting to inspect')),
 ('a delivery company', 'Parcel', ['trackingID', 'weight', 'destination'], ['dispatch', 'deliver'], 'ExpressParcel', ['deadline'], 'FragileParcel', ['insuranceValue'], 'price', ('adds a charge for speed', 'adds the cost of insurance')),
 ('a sports club', 'Member', ['memberID', 'name', 'joinDate'], ['renew', 'bookCourt'], 'JuniorMember', ['parentContact'], 'SeniorMember', ['handicap'], 'annualFee', ('returns a reduced fee', 'returns the full fee')),
 ('a cinema booking system', 'Seat', ['row', 'number', 'booked'], ['reserve', 'release'], 'VipSeat', ['reclines'], 'StandardSeat', ['nearAisle'], 'ticketPrice', ('returns a higher price', 'returns the standard price')),
 ('a hospital system', 'Staff', ['staffID', 'name', 'ward'], ['clockIn', 'clockOut'], 'Doctor', ['speciality'], 'Nurse', ['band'], 'rota', ('lists the on-call shifts', 'lists the ward shifts')),
 ('an estate agent', 'Property', ['address', 'price', 'bedrooms'], ['listForSale', 'markSold'], 'House', ['gardenSize'], 'Flat', ['floorLevel', 'serviceCharge'], 'councilTaxBand', ('uses the value and the size of the land', 'uses the value and the floor')),
 ('a smart home app', 'Device', ['deviceID', 'room', 'isOn'], ['switchOn', 'switchOff'], 'Thermostat', ['targetTemp'], 'Light', ['brightness', 'colour'], 'status', ('returns the temperature', 'returns the brightness')),
 ('an airline booking system', 'Ticket', ['ticketNumber', 'passenger', 'flight'], ['issue', 'cancel'], 'BusinessTicket', ['loungeAccess'], 'EconomyTicket', ['bagAllowance'], 'refund', ('returns the full fare', 'returns part of the fare')),
]

def oop_more(B):
    for i, (ctx, sup, at, me, s1, a1, s2, a2, poly, how) in enumerate(CLS):
        cap = {'a bank': 'A bank\'s system', 'a delivery company': 'A delivery company\'s system', 'a sports club': 'A sports club\'s system', 'an estate agent': 'An estate agent\'s system'}.get(ctx, ctx[0].upper() + ctx[1:])
        # class definition (model, not run: board pseudocode has no class syntax on the live papers)
        model = ['class %s' % sup] + ['    private %s' % a for a in at] + ['    public procedure new(%s)' % ', '.join(at)] + ['        %s = %s' % (a, a) for a in []] + \
                ['        set this.%s = %s' % (a, a) for a in at] + ['    end procedure', '    public function get%s()' % (at[-1][0].upper() + at[-1][1:]), '        return %s' % at[-1], '    end function', 'end class']
        B.add(OOP, 'Classes and objects', '%s is being written using an object-oriented language. The class %s has the attributes %s.' % (cap, sup, ', '.join(at)), parts=[
            ('a', 'Write pseudo-code to define the class %s, with private attributes, a constructor and a method that returns the value of %s.' % (sup, at[-1]),
             [['1', 'class header and end'], ['1', 'all attributes declared private'], ['1', 'a constructor that takes a parameter for each attribute'], ['1', 'and assigns each parameter to its attribute'], ['1', 'a public get method that returns %s' % at[-1]]]),
            ('b', 'Write a statement that creates an object of the class %s.' % sup, [['1', 'for example: my%s = new %s(...) with one value for each attribute, in order' % (sup, sup)]]),
            ('c', 'Explain why the attributes are declared private.', [['1', 'encapsulation: other code cannot read or change them directly'], ['1', 'they are accessed through public methods, which can check (validate) any new value']])],
            source='2020 C1 Q9', rating=1740, tpl='oop_class', explanation='Model answer:\n' + '\n'.join(model))
        B.add(OOP, 'Inheritance and polymorphism', 'In %s, the classes %s and %s inherit from the class %s. Both subclasses have a method %s(). For %s it %s, and for %s it %s.' % (ctx, s1, s2, sup, poly, art(s1), how[0], art(s2), how[1]), parts=[
            ('a', 'Draw a class diagram to show the relationship between the three classes, including one extra attribute for each subclass.', [['1', '%s at the top, with arrows from %s and %s pointing to it (inheritance)' % (sup, s1, s2)], ['1', '%s shown with an extra attribute such as %s' % (s1, a1[0])], ['1', '%s shown with an extra attribute such as %s' % (s2, a2[0])]]),
            ('b', 'Explain how the method %s() shows polymorphism.' % poly, [['1', 'the same method name is used in both subclasses'], ['1', 'but each class has its own version (it is overridden): for %s it %s, and for %s it %s' % (art(s1), how[0], art(s2), how[1])], ['1', 'the right version is chosen when the program runs, from the class of the object']])],
            source='2017 C1 Q2', rating=1720, tpl='oop_poly', explanation='Inheritance: is-a relationship (%s is %s). Polymorphism: same message, different behaviour.' % (art(s1), art(sup)))
        B.add(OOP, 'Object-oriented programming', 'In %s, the class %s has the attributes %s and the methods %s.\nIdentify %s, and state what is meant by each of: a class, an object, an attribute and a method.' % (ctx, sup, ', '.join(at), ', '.join(m + '()' for m in me), 'one attribute and one method'),
              scheme=[['1', 'attribute: any of %s; method: any of %s' % (', '.join(at), ', '.join(me))], ['1', 'class: a template (blueprint) for objects'], ['1', 'object: an instance of a class with its own data'], ['1', 'attribute: data held by an object; method: a procedure or function belonging to the class']],
              source='2020 C1 Q9', style='skill', rating=1560, tpl='oop_terms')
    TERMS = [
        ('Explain the term instantiation.', [['1', 'creating an object from a class'], ['1', 'memory is allocated and the constructor sets its starting values']]),
        ('Explain what a constructor is.', [['1', 'a special method that runs when an object is created'], ['1', 'it sets the starting values of the attributes, often from parameters']]),
        ('Explain the difference between overriding and overloading a method.', [['1', 'overriding: a subclass replaces a method it inherited with its own version'], ['1', 'overloading: several methods with the same name but different parameters in one class']]),
        ('Explain the terms public and private when applied to attributes and methods.', [['1', 'public: can be used by code outside the class'], ['1', 'private: can only be used by code inside the class']]),
        ('Explain the difference between aggregation and composition.', [['1', 'aggregation: an object contains other objects that can exist on their own, for example a team and its players'], ['1', 'composition: the contained objects cannot exist without the container, for example a house and its rooms']]),
        ('Explain what is meant by a getter and a setter method, and why they are used.', [['1', 'a getter returns the value of a private attribute; a setter changes it'], ['1', 'so access to the data is controlled and new values can be validated']]),
        ('Describe two reasons why object-oriented code is easier to maintain than procedural code.', pts(['encapsulation: a change inside one class does not affect the rest of the program', 'inheritance: a change to a superclass is passed on to every subclass', 'classes model real-world things, so the code is easier to understand', 'classes can be tested on their own'], 2)),
        ('Explain what is meant by a superclass and a subclass.', [['1', 'a superclass (base or parent class) is the class others inherit from'], ['1', 'a subclass (derived or child class) inherits its attributes and methods and can add or override them']]),
        ('Explain the term abstraction as it is used in object-oriented design.', [['1', 'only the attributes and methods the program needs are modelled'], ['1', 'unnecessary detail of the real-world object is left out']]),
        ('Explain why multiple inheritance is not allowed in some object-oriented languages.', [['1', 'multiple inheritance means a class inherits from more than one superclass'], ['1', 'if both define the same method it is unclear which is used (the diamond problem), so some languages allow only one']]),
    ]
    for q, sch in TERMS:
        B.add(OOP, 'Object-oriented terms', q, scheme=sch, source='2020 C1 Q9', style='skill', rating=1600, tpl='oop_term')

# ---------------- recursion ----------------
FUNS = [
 ('declare function fact(n)', ['startfunction', 'if (n <= 1) then', '    return 1', 'else', '    return n * fact(n - 1)', 'end if', 'endfunction'], 'fact', [(4,), (6,), (3,)], 'n! (n factorial)'),
 ('declare function power(b, e)', ['startfunction', 'if (e = 0) then', '    return 1', 'else', '    return b * power(b, e - 1)', 'end if', 'endfunction'], 'power', [(2, 6), (5, 3), (10, 2)], 'b raised to the power e'),
 ('declare function sumTo(n)', ['startfunction', 'if (n = 0) then', '    return 0', 'else', '    return n + sumTo(n - 1)', 'end if', 'endfunction'], 'sumTo', [(4,), (9,), (10,)], '1 + 2 + ... + n'),
 ('declare function digits(n)', ['startfunction', 'if (n < 10) then', '    return 1', 'else', '    return 1 + digits(n DIV 10)', 'end if', 'endfunction'], 'digits', [(305,), (7,), (123456,)], 'the number of digits in n'),
 ('declare function gcd(a, b)', ['startfunction', 'if (b = 0) then', '    return a', 'else', '    return gcd(b, a MOD b)', 'end if', 'endfunction'], 'gcd', [(48, 18), (100, 75), (17, 5)], 'the highest common factor of a and b'),
 ('declare function fib(n)', ['startfunction', 'if (n <= 1) then', '    return n', 'else', '    return fib(n - 1) + fib(n - 2)', 'end if', 'endfunction'], 'fib', [(5,), (6,), (4,)], 'the nth Fibonacci number'),
 ('declare function digitSum(n)', ['startfunction', 'if (n = 0) then', '    return 0', 'else', '    return n MOD 10 + digitSum(n DIV 10)', 'end if', 'endfunction'], 'digitSum', [(4718,), (909,), (55,)], 'the sum of the digits of n'),
 ('declare function multiply(a, b)', ['startfunction', 'if (b = 0) then', '    return 0', 'else', '    return a + multiply(a, b - 1)', 'end if', 'endfunction'], 'multiply', [(7, 4), (12, 3), (9, 5)], 'a × b by repeated addition'),
 ('declare function reverse(s)', ['startfunction', 'if (len(s) <= 1) then', '    return s', 'else', '    return reverse(s[1:]) + s[0]', 'end if', 'endfunction'], 'reverse', [('"stack"',), ('"loop"',), ('"code"',)], 'the string reversed'),
 ('declare function moves(n)', ['startfunction', 'if (n = 1) then', '    return 1', 'else', '    return 2 * moves(n - 1) + 1', 'end if', 'endfunction'], 'moves', [(3,), (5,), (4,)], 'the number of moves to solve the Towers of Hanoi with n discs (2ⁿ - 1)'),
 ('declare function countDown(n)', ['startfunction', 'if (n < 0) then', '    return 0', 'else', '    output n', '    return countDown(n - 2)', 'end if', 'endfunction'], 'countDown', [(7,), (6,), (3,)], 'outputs n, n - 2, n - 4 and so on, stopping before a negative number'),
 ('declare function toBinary(n)', ['startfunction', 'if (n < 2) then', '    return str(n)', 'else', '    return toBinary(n DIV 2) + str(n MOD 2)', 'end if', 'endfunction'], 'toBinary', [(13,), (20,), (6,)], 'n written in binary'),
 ('declare function countDivs(n, d)', ['startfunction', 'if (n MOD d <> 0) then', '    return 0', 'else', '    return 1 + countDivs(n DIV d, d)', 'end if', 'endfunction'], 'countDivs', [(48, 2), (54, 3), (40, 5)], 'how many times d divides exactly into n'),
 ('declare function search(low, high, key)', ['startfunction', 'if (low > high) then', '    return -1', 'end if', 'set mid = (low + high) DIV 2', 'if (myArray[mid] = key) then', '    return mid', 'elseif (myArray[mid] < key) then', '    return search(mid + 1, high, key)', 'else', '    return search(low, mid - 1, key)', 'end if', 'endfunction'], 'search', [(0, 7, 31), (0, 7, 4), (0, 7, 50)], 'the position of key in the sorted array, or -1 (a recursive binary search)'),
]
def does(what): return what if what.startswith('outputs') else 'works out ' + what
ARR = [4, 9, 15, 22, 31, 40, 52, 67]

def calls_of(head, body, fn, args):
    """Run with a counter: wrap the function so every call is recorded."""
    rec = []
    code = [head] + body
    g = pseudo.run(code, {'myArray': ARR})
    orig = g[fn]
    def wrap(*a):
        rec.append(a)
        return orig(*a)
    g[fn] = wrap
    g['OUT'].clear()
    r = wrap(*[eval(str(x)) for x in args])
    return r, rec, list(g['OUT'])

def depth_of(head, body, fn, args):
    code = [head] + body
    g = pseudo.run(code, {'myArray': ARR})
    orig, d, best = g[fn], [0], [0]
    def wrap(*a):
        d[0] += 1; best[0] = max(best[0], d[0])
        try: return orig(*a)
        finally: d[0] -= 1
    g[fn] = wrap
    wrap(*[eval(str(x)) for x in args])
    return best[0]

def rec_more(B):
    for head, body, fn, argsets, what in FUNS:
        code = [head] + body
        for k, args in enumerate(argsets):
            r, calls, out = calls_of(head, body, fn, args)
            dep = depth_of(head, body, fn, args)
            a_txt = ', '.join(str(x) for x in args)
            show = lambda x: '"%s"' % x if isinstance(x, str) else str(x)
            res = ', '.join(str(o[0]) for o in out) if out else show(r)
            call_txt = '; '.join('%s(%s)' % (fn, ', '.join(show(x) for x in c)) for c in calls)
            if fn == 'fib':  # two calls each time: the expansion is what a learner writes down
                F = lambda n: n if n < 2 else F(n - 1) + F(n - 2)
                call_txt = '; '.join('fib(%d) = fib(%d) + fib(%d)' % (n, n - 1, n - 2) for n in range(args[0], 1, -1)) + '; fib(1) = 1 and fib(0) = 0'
                worked = ' Values on the way back: ' + ', '.join('fib(%d) = %d' % (n, F(n)) for n in range(2, args[0] + 1)) + '.'
            else: worked = ''
            if k == 0:
                B.add(REC, 'Recursion', 'Below is a recursive function.' + (' s[1:] means the string s without its first character.' if fn == 'reverse' else '') + (' myArray holds %s, in positions 0 to 7.' % ', '.join(map(str, ARR)) if 'myArray' in ' '.join(body) else ''), parts=[
                    ('a', 'State the %s when %s(%s) is called, showing each call that is made.' % ('output' if out else 'value returned', fn, a_txt), [['1', 'calls shown in order: %s' % call_txt], ['1', ('output: ' if out else 'returns ') + res]]),
                    ('b', 'State the maximum number of stack frames for %s in use at one time during this call, and explain why.' % fn, [['1', '%d' % dep], ['1', 'each call stays on the stack until the call it made returns, so the frames build up until the base case is reached']]),
                    ('c', 'Describe what the function does.', [['1', 'it ' + does(what)], ['1', 'by calling itself on a smaller problem until it reaches the base case']])],
                    code=code, source='2020 C1 Q1', rating=1760, tpl='rec_block', explanation='Run with these arguments: %d calls in total, deepest stack %d.' % (len(calls), dep) + worked)
            else:
                B.add(REC, 'Recursion traces', 'Below is a recursive function.' + (' s[1:] means the string s without its first character.' if fn == 'reverse' else '') + (' myArray holds %s.' % ', '.join(map(str, ARR)) if 'myArray' in ' '.join(body) else '') + '\nState the %s of %s(%s), showing each call.' % ('output' if out else 'result', fn, a_txt),
                      scheme=[['1', 'calls: %s' % call_txt], ['1', res]], code=code, source='2020 C1 Q1', style='skill', rating=1660, tpl='rec_trace',
                      explanation='The function %s. %d %s made.' % (does(what), len(calls), 'call was' if len(calls) == 1 else 'calls were') + worked)
    TH = [
        ('Compare recursion and iteration as ways of repeating code.', pts(['recursion: a subroutine calls itself; iteration: a loop repeats code', 'recursion can give shorter, clearer code for problems that are naturally recursive, such as tree traversal and quicksort', 'recursion uses a stack frame for each call, so uses more memory and can overflow', 'iteration is usually faster and uses constant memory', 'any recursive algorithm can be rewritten iteratively, sometimes with an explicit stack'], 4)),
        ('Explain why a recursive function to calculate Fibonacci numbers is inefficient, and how it can be improved.', [['1', 'each call makes two more calls, so the number of calls grows exponentially'], ['1', 'the same values are worked out many times, for example fib(3) is calculated twice for fib(5)'], ['1', 'store results already found (memoisation) or use a loop, so each value is found once']]),
        ('Describe what happens if a recursive function has no base case, or a base case that is never reached.', [['1', 'the function keeps calling itself without stopping'], ['1', 'each call adds a frame to the stack'], ['1', 'until the stack is full, causing a stack overflow and the program crashes']]),
        ('Explain why tree traversal algorithms are usually written recursively.', [['1', 'each sub-tree is itself a tree, so the same procedure can be applied to it'], ['1', 'the base case is an empty (null) sub-tree'], ['1', 'the code is much shorter than an iterative version, which would need its own stack']]),
    ]
    for q, sch in TH:
        B.add(REC, 'Recursion theory', q, scheme=sch, source='2020 C1 Q1', style='skill', rating=1660, tpl='rec_theory2')

# ---------------- legal and ethical ----------------
SCEN = [
 ('A student guesses a teacher\'s password and logs in to read the exam papers on the school network.', 'Computer Misuse Act 1990', 'unauthorised access to computer material', 'the student had no permission to use that account'),
 ('An employee logs in to the company payroll system with a colleague\'s password and changes her own salary.', 'Computer Misuse Act 1990', 'unauthorised access with intent to commit a further offence (fraud), and unauthorised modification', 'the salary change is a crime made possible by the access'),
 ('A person emails a file that secretly encrypts the files on any computer that opens it, then demands payment.', 'Computer Misuse Act 1990', 'unauthorised modification of computer material (ransomware)', 'files are changed without permission'),
 ('A gym sells its members\' names, addresses and fitness records to an insurance company without asking them.', 'Data Protection Act 2018 (UK GDPR)', 'personal data used for a purpose it was not collected for, without consent', 'the data was collected only to run the members\' accounts'),
 ('A shop keeps the details of customers who closed their accounts ten years ago, with no reason to do so.', 'Data Protection Act 2018 (UK GDPR)', 'personal data kept longer than necessary', 'it should be deleted when no longer needed'),
 ('A hospital leaves patients\' records on an unencrypted laptop which is stolen from a car.', 'Data Protection Act 2018 (UK GDPR)', 'personal data not kept secure', 'appropriate security measures were not taken, so the breach must be reported and may be fined'),
 ('A customer asks a mobile phone company for a copy of all the data it holds about her, and is refused.', 'Data Protection Act 2018 (UK GDPR)', 'the right of access (a subject access request) was denied', 'individuals have the right to see the data held about them'),
 ('A journalist asks a council how much it spent on consultants last year.', 'Freedom of Information Act 2000', 'a request for information held by a public authority', 'the council must normally reply within 20 working days unless an exemption applies'),
 ('A games company finds copies of its new game being sold cheaply on a market stall.', 'Copyright, Designs and Patents Act 1988', 'software copied and sold without the owner\'s permission', 'the game is protected by copyright'),
 ('A business installs one licensed copy of a design program on 40 computers.', 'Copyright, Designs and Patents Act 1988', 'breaking the terms of the software licence', 'the licence covers one computer, so 39 copies are illegal'),
 ('A website owner copies photographs from a professional photographer\'s site and uses them without permission.', 'Copyright, Designs and Patents Act 1988', 'copyrighted images used without permission', 'the photographer owns the copyright'),
 ('The police ask an internet service provider for the records of which websites a suspect visited.', 'Investigatory Powers Act 2016 (and the Regulation of Investigatory Powers Act 2000)', 'lawful access to communications data', 'the authorities may require it in set circumstances, such as investigating serious crime'),
 ('A hacker floods a company\'s website with requests so that it stops working for customers.', 'Computer Misuse Act 1990', 'unauthorised acts that impair the operation of a computer (denial of service)', 'the website is deliberately stopped from working'),
 ('A marketing firm sends advertising texts to people who never agreed to receive them.', 'Data Protection Act 2018 and the Privacy and Electronic Communications Regulations', 'direct marketing without consent', 'people must opt in to marketing messages'),
 ('A programmer leaves a company and takes a copy of its source code to use in a rival product.', 'Copyright, Designs and Patents Act 1988', 'copying software owned by the employer', 'the employer owns the copyright of code written for it'),
 ('A student writes a program that collects the passwords people type into a school computer.', 'Computer Misuse Act 1990', 'unauthorised access, and making a tool to commit computer misuse offences', 'the passwords are collected without permission to access accounts'),
]

def le_more(B):
    for i, (sc, law, offence, why) in enumerate(SCEN):
        B.add(LE, 'Legislation scenarios', sc + '\nIdentify the legislation that applies, and explain how it applies in this case.',
              scheme=[['1', law], ['1', offence], ['1', why]], source=['2022 C1 Q5', '2024 C1 Q3', '2019 C1 Q14'][i % 3], style='skill', rating=1600, tpl='le_scenario')
    pairs = [(SCEN[i], SCEN[i + 8]) for i in range(0, 8)]
    for a, b in pairs:
        B.add(LE, 'Legislation scenarios', 'For each of the following situations, identify the legislation that applies and explain why.', parts=[
            ('a', a[0], [['1', a[1]], ['1', a[2]]]), ('b', b[0], [['1', b[1]], ['1', b[2]]])], source='2024 C1 Q3', rating=1620, tpl='le_pair')
    D = [
        ('Describe the main features of the Computer Misuse Act 1990.', pts(['makes unauthorised access to computer material a criminal offence', 'access with intent to commit or help a further offence is more serious', 'unauthorised modification, such as spreading malware or deleting files, is an offence', 'making or supplying tools for computer misuse is an offence', 'penalties include fines and prison'], 4), '2022 C1 Q5'),
        ('Describe the principles of data protection that an organisation holding personal data must follow.', pts(['processed lawfully, fairly and transparently', 'collected for a stated purpose and not used for anything else', 'only the data needed is collected', 'kept accurate and up to date', 'kept no longer than necessary', 'kept secure against loss, theft and damage', 'the organisation is accountable and must be able to show it complies'], 6), '2024 C1 Q3'),
        ('Describe the rights an individual has under the Data Protection Act 2018.', pts(['to be told how their data is used', 'to see the data held about them (subject access request)', 'to have wrong data corrected', 'to have data deleted (right to be forgotten)', 'to object to marketing and to some processing', 'to challenge decisions made by automated processing'], 4), '2024 C1 Q3'),
        ('Explain how the use of computers has changed the way people communicate, and one moral issue this raises.', pts(['instant messaging, email and video calls let people talk worldwide for free', 'social media lets people share with large audiences', 'fewer face to face conversations', 'moral issue: cyberbullying, misinformation or loss of privacy, with an explanation'], 4), '2023 C1 Q8'),
        ('Explain the cultural consequences of developments in computing.', pts(['music, films and games are shared globally', 'the dominance of a few countries\' media may weaken local cultures and languages', 'new forms of culture, such as online communities and streaming, have grown', 'access to culture depends on access to technology (the digital divide)'], 4), '2023 C1 Q8'),
        ('Discuss the ethical issues around the use of facial recognition cameras in public places.', pts(['can help find wanted criminals and missing people', 'people are monitored without consent, which is a loss of privacy', 'systems can be less accurate for some groups, leading to bias and wrongful stops', 'the data must be stored securely and lawfully under data protection law', 'there is a risk of misuse by governments or companies', 'there should be clear laws and oversight'], 6), '2022 C1 Q12'),
        ('Discuss the ethical issues raised by driverless vehicles.', pts(['who is responsible when an accident happens: the owner, the maker or the programmer', 'how the software should choose between harms in an unavoidable crash', 'job losses for drivers', 'could reduce accidents caused by human error', 'the vehicles collect large amounts of location data', 'security risk if the vehicle is hacked'], 6), '2023 C1 Q12'),
        ('Explain why computing professionals should consider accessibility when designing software, giving two examples of accessibility features.', pts(['so that people with disabilities can use the software, which is fair', 'it is required by equality law for many organisations', 'it increases the number of users', 'example: screen reader support and alternative text for images', 'example: adjustable text size and high contrast colours', 'example: keyboard navigation and captions for videos'], 4), '2022 C1 Q12'),
    ]
    for q, sch, src in D:
        B.add(LE, 'Legislation and society', q, scheme=sch, source=src, rating=1620, tpl='le_describe')
    E = [
        ('Discuss the impact of social media on society, and the legal and ethical responsibilities of the companies that run social media platforms.', [
            'people can keep in touch and share information instantly, worldwide', 'businesses use it for marketing and customer service', 'it has helped campaigns and protests to organise', 'cyberbullying and online abuse, with effects on mental health', 'misinformation and fake news spread quickly', 'algorithms create filter bubbles and can be addictive', 'platforms collect large amounts of personal data, which must be handled under data protection law', 'duty to remove illegal content quickly and protect children (online safety law)', 'copyright: users may share material they do not own', 'balancing free speech against harm', 'professional codes of conduct for the developers', 'a justified conclusion']),
        ('Discuss how developments in artificial intelligence are changing employment, and the moral and ethical issues that AI raises.', [
            'AI automates tasks such as customer service, translation and data analysis', 'some jobs are lost, especially routine office work', 'new jobs are created in AI development, data science and supervision of AI', 'workers need retraining, and the benefits may not be shared fairly', 'bias in training data can lead to unfair decisions in hiring or loans', 'decisions can be hard to explain or challenge', 'it is unclear who is responsible when AI makes a mistake', 'privacy: AI needs large amounts of personal data', 'AI can create convincing fake images and text', 'laws and professional codes are needed to control its use', 'environmental cost of training large models', 'a justified conclusion']),
        ('Discuss the measures an organisation should take to keep its data secure, and the legislation that requires it to do so.', [
            'Data Protection Act 2018 / UK GDPR requires personal data to be kept secure, with fines for breaches', 'breaches must be reported to the Information Commissioner\'s Office', 'Computer Misuse Act makes hacking and malware criminal offences', 'firewalls to control network traffic', 'anti-malware software kept up to date', 'encryption of data stored and sent', 'strong passwords, two-factor authentication and access levels', 'regular backups kept off site', 'physical security such as locked server rooms', 'staff training about phishing and social engineering', 'a disaster recovery plan and regular security audits', 'a justified conclusion']),
        ('Discuss the environmental impact of computing, and how professionals in the computing industry can reduce it.', [
            'data centres and devices use large amounts of electricity', 'manufacturing devices uses rare metals and energy', 'electronic waste contains toxic materials and is often exported', 'short product lifetimes and planned obsolescence add to waste', 'computing can also help the environment: smart energy grids, remote working reduces travel, modelling climate', 'efficient algorithms and code use less processing and energy', 'designing hardware to be repaired and recycled', 'using renewable energy for data centres', 'cloud computing can share resources efficiently', 'professional codes ask members to consider the environment', 'laws on recycling electronic waste', 'a justified conclusion']),
    ]
    for q, points in E:
        B.add(LE, 'Extended response', q + SYN, scheme=banded(12, points, '10-12 / 5-9 / 1-4'), source='2023 C1 Q12', rating=1960, tpl='le_essay',
              explanation='Cover both parts of the question with examples, weigh benefits against problems, and end with a justified conclusion.')

# ---------------- write-an-algorithm calculations ----------------
CALC = [
 ('A one-dimensional real array (myArray) holds the daily rainfall, in mm, for a month. Write an algorithm in pseudo-code that outputs the total rainfall, the number of dry days (0 mm) and the wettest day\'s rainfall.',
  ['declare procedure rain', 'declare total as real', 'declare dry as integer', 'declare wettest as real', 'declare i as integer', 'startproc', 'set total = 0', 'set dry = 0', 'set wettest = myArray[0]', 'for i = 0 to len(myArray) - 1', '    set total = total + myArray[i]', '    if (myArray[i] = 0) then', '        set dry = dry + 1', '    end if', '    if (myArray[i] > wettest) then', '        set wettest = myArray[i]', '    end if', 'next i', 'output total, dry, wettest', 'endproc'],
  [([0, 4.5, 0, 12.0, 3.5], [(20.0, 2, 12.0)])], 'rain()', ['declare and initialise total and the dry count to 0', 'initialise the wettest to the first item', 'loop over the whole array', 'add each value to the total', 'test for 0 and increment the dry count', 'compare with the wettest and update it', 'output the three results after the loop']),
 ('Write an algorithm in pseudo-code that inputs a whole number and outputs whether or not it is a prime number.',
  ['Algorithm Prime', 'declare n as integer', 'declare d as integer', 'declare prime as Boolean', 'input n', 'set prime = TRUE', 'if (n < 2) then', '    set prime = FALSE', 'end if', 'set d = 2', 'while (d * d <= n AND prime = TRUE)', '    if (n MOD d = 0) then', '        set prime = FALSE', '    end if', '    set d = d + 1', 'end while', 'if (prime = TRUE) then', '    output n, " is prime"', 'else', '    output n, " is not prime"', 'end if'],
  [([], [(29, ' is prime')], [29]), ([], [(1, ' is not prime')], [1]), ([], [(91, ' is not prime')], [91]), ([], [(2, ' is prime')], [2])], None,
  ['declare the variables and input n', 'numbers below 2 are not prime', 'loop through possible divisors from 2', 'stop at the square root of n (d * d <= n), or at n - 1', 'test n MOD d = 0', 'set a flag (or exit) when a divisor is found', 'output the correct message']),
 ('A one-dimensional integer array (myArray) holds the scores of a class. Write an algorithm in pseudo-code that outputs how many scores are above the mean score.',
  ['declare procedure aboveMean', 'declare total as integer', 'declare mean as real', 'declare count as integer', 'declare i as integer', 'startproc', 'set total = 0', 'for i = 0 to len(myArray) - 1', '    set total = total + myArray[i]', 'next i', 'set mean = total / len(myArray)', 'set count = 0', 'for i = 0 to len(myArray) - 1', '    if (myArray[i] > mean) then', '        set count = count + 1', '    end if', 'next i', 'output count', 'endproc'],
  [([40, 60, 55, 70, 25], [(3,)])], 'aboveMean()', ['initialise the total to 0', 'first loop adds every score to the total', 'calculate the mean after the first loop', 'initialise the count to 0', 'second loop over the array', 'compare each score with the mean and increment the count', 'output the count']),
 ('Write an algorithm in pseudo-code that inputs a password and outputs "strong" if it is at least 8 characters long and contains at least one digit and at least one upper case letter, and "weak" otherwise.',
  ['Algorithm Strength', 'declare pw as string', 'declare digits as integer', 'declare upper as integer', 'declare i as integer', 'input pw', 'set digits = 0', 'set upper = 0', 'for i = 0 to len(pw) - 1', '    if (pw[i] >= "0" AND pw[i] <= "9") then', '        set digits = digits + 1', '    elseif (pw[i] >= "A" AND pw[i] <= "Z") then', '        set upper = upper + 1', '    end if', 'next i', 'if (len(pw) >= 8 AND digits > 0 AND upper > 0) then', '    output "strong"', 'else', '    output "weak"', 'end if'],
  [([], [('strong',)], ['Kettle42x']), ([], [('weak',)], ['kettle42x']), ([], [('weak',)], ['Ke42'])], None,
  ['input the password and initialise the counters to 0', 'loop over every character', 'test for a digit', 'test for an upper case letter', 'increment the right counter', 'test the length is at least 8', 'combine all three conditions with AND', 'output strong or weak']),
 ('Two one-dimensional integer arrays, listA and listB, each hold n values sorted into ascending order. Write an algorithm in pseudo-code that merges them into a third array, merged, also in ascending order.',
  ['declare procedure mergeLists', 'declare i as integer', 'declare j as integer', 'declare k as integer', 'startproc', 'set i = 0', 'set j = 0', 'set k = 0', 'while (i < n AND j < n)', '    if (listA[i] <= listB[j]) then', '        set merged[k] = listA[i]', '        set i = i + 1', '    else', '        set merged[k] = listB[j]', '        set j = j + 1', '    end if', '    set k = k + 1', 'end while',
   'while (i < n)', '    set merged[k] = listA[i]', '    set i = i + 1', '    set k = k + 1', 'end while', 'while (j < n)', '    set merged[k] = listB[j]', '    set j = j + 1', '    set k = k + 1', 'end while', 'endproc'],
  [None], 'mergeLists()', ['declare and initialise three indexes to 0', 'loop while both arrays have items left', 'compare the front items of the two arrays', 'copy the smaller into merged', 'move on the index of the array it came from', 'increment the merged index', 'copy any items left in listA', 'copy any items left in listB']),
 ('A one-dimensional string array (myArray) holds usernames. Write an algorithm in pseudo-code that outputs any username that appears more than once, each only once.',
  ['declare procedure repeats', 'declare i as integer', 'declare j as integer', 'declare seen as Boolean', 'declare count as integer', 'startproc', 'for i = 0 to len(myArray) - 1', '    set seen = FALSE', '    for j = 0 to i - 1', '        if (myArray[j] = myArray[i]) then', '            set seen = TRUE', '        end if', '    next j', '    if (seen = FALSE) then', '        set count = 0', '        for j = i to len(myArray) - 1', '            if (myArray[j] = myArray[i]) then', '                set count = count + 1', '            end if', '        next j', '        if (count > 1) then', '            output myArray[i]', '        end if', '    end if', 'next i', 'endproc'],
  [(['amy', 'bo', 'amy', 'cy', 'bo', 'amy'], [('amy',), ('bo',)])], 'repeats()', ['outer loop over every username', 'check whether the name has already been dealt with earlier in the array', 'inner loop to count the matches', 'compare usernames', 'increment the count', 'output names with a count above 1', 'each repeated name output only once']),
]

def calc_more(B):
    for q, code, tests, call, feats in CALC:
        for t in tests:
            if t is None:
                env = {'listA': [1, 4, 9], 'listB': [2, 3, 10], 'n': 3, 'merged': [None] * 6}
                pseudo.run(code, env, call=call)
                assert env['merged'] == [1, 2, 3, 4, 9, 10], env['merged']
                continue
            data, exp = t[0], t[1]
            inp = t[2] if len(t) > 2 else []
            g = pseudo.run(code, {'myArray': list(data)}, inputs=inp, call=call)
            assert g['OUT'] == exp, (q[:40], g['OUT'])
        B.add(ALG, 'Writing algorithms', q, scheme=pts(feats, min(len(feats), 9)), source='2024 C1 Q8', rating=1880, tpl='alg_calc2',
              explanation='Model answer (run on test data):\n' + '\n'.join(code) + '\nAlternative solutions are acceptable if correct.')

def register(B):
    oop_more(B)
    rec_more(B)
    le_more(B)
    calc_more(B)
