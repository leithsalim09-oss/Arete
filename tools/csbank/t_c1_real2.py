"""Question types from real papers that no exam question in the bank had (28 Dec 2026), found by reading every question of the papers
that may be used (docs/papers/cs) against the bank. Whole describe and explain questions at the marks the real ones carry, with new
settings. The unseen papers were not opened. Numbers and tables are worked out by code."""
from more import S, Set, essay, SYN

def register(B):
    growth(B); matrices(B); fundamentals(B); tools(B); walks(B); signs(B); internet(B); parallel(B); modules(B); conduct(B)

# ---------------------------------------------------------------- 2018 C1 Q12: Big O from a graph
def plot(kind):
    """a sketch of time to complete against size of data, with no numbers, as on the paper"""
    W, H, x0, y0 = 300, 200, 44, 160
    f = {'constant': lambda u: .45, 'log': lambda u: .8 * (1 - (1 - u) ** 6) * .92 + .06 * u, 'linear': lambda u: .85 * u, 'square': lambda u: .95 * u * u, 'exp': lambda u: .95 * (2 ** (7 * u) - 1) / 127}[kind]
    p = ' '.join('%.1f,%.1f' % (x0 + 230 * i / 60, y0 - 140 * f(i / 60)) for i in range(61))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Times New Roman, serif" font-size="13">' % (W, H, W, H)
            + '<path d="M%d 12V%dH%d" fill="none" stroke="#000" stroke-width="1.2"/>' % (x0, y0, x0 + 240)
            + '<polyline points="%s" fill="none" stroke="#000" stroke-width="2"/>' % p
            + '<text x="%d" y="%d" text-anchor="middle">Size of data</text>' % (x0 + 120, y0 + 26)
            + '<text x="22" y="%d" text-anchor="middle" transform="rotate(-90 22 %d)">Time to complete</text></svg>' % (86, 86))

def growth(B):
    A = Set(B, 'Complexity and Big O', 'rlbigo').add
    A('Growth rates', 1590, '2018 C1 Q12', 'a constant graph read off, an example, and a linear graph drawn: each is one line of work',
      'The graph shows how the time to complete an algorithm changes with the size of the data.',
      ('a', 'Identify the order of efficiency of the algorithm illustrated by the graph.', S(1, 'O(1), constant time')),
      ('b', 'Give an example of an algorithm with this order of efficiency.', S(1, 'reading one element of an array when its index is known', 'pushing an item onto a stack or popping one from it', 'finding a record from its hash value when there are no collisions')),
      ('c', 'Draw a graph of an algorithm with an order of efficiency O(n). Graph paper is not required.', S(3, 'the vertical axis is labelled time (to complete)', 'the horizontal axis is labelled size of data, or n', 'a straight line that slopes upwards')),
      ('d', 'Describe an example of an algorithm with an order of efficiency O(n).', S(2, 'a linear search, or any single loop through every item in a list', 'the time is directly proportional to the number of items, because each item is processed once')),
      diagram=plot('constant'), expl='A flat line means that the time does not depend on the amount of data. For O(n) the line is straight, because twice the data takes twice the time.')
    A('Growth rates', 1740, '2018 C1 Q12', 'the logarithmic graph has to be recognised from its shape and explained, which part (d) of the real question does for three marks',
      'The graph shows how the time to complete an algorithm changes with the size of the data.',
      ('a', 'Explain the relationship between the size of the input data and the time required to complete the algorithm shown in the graph.',
       S(3, 'the order of efficiency is O(log n)', 'the time rises quickly at first and then more and more slowly, so it is a logarithmic relationship', 'each time the size of the data is doubled, only one more step is needed: for example 16 items take 4 steps and 32 items take 5')),
      ('b', 'Give an example of an algorithm with this order of efficiency.', S(1, 'a binary search of a sorted list', 'a search of a balanced binary tree')),
      ('c', 'Draw a graph of an algorithm with an order of efficiency O(n²). Graph paper is not required.', S(3, 'the vertical axis is labelled time (to complete)', 'the horizontal axis is labelled size of data, or n', 'a curve that starts near the origin and becomes steeper')),
      ('d', 'Describe an example of an algorithm with an order of efficiency O(n²).', S(2, 'a bubble sort or an insertion sort', 'it has one loop inside another, so for n items the inner steps are carried out about n × n times')),
      diagram=plot('log'), expl='Halving the data at every step gives a logarithm, so the curve flattens. Nested loops give n², so the curve becomes steeper.')
    A('Growth rates', 1760, '2018 C1 Q12', 'an exponential graph must be told apart from a quadratic one and its effect explained',
      'A program finds the best route for a delivery van by testing every possible combination of roads. The graph shows how the time to complete the algorithm changes with the size of the data. Adding one more road to the data doubles the time.',
      ('a', 'Identify the order of efficiency of this algorithm. Give a reason for your answer.', S(2, 'O(2ⁿ), exponential', 'one more item of data doubles the time')),
      ('b', 'Explain why the program becomes unusable when the number of roads is large.', S(3, 'the curve becomes steeper and steeper, so a small increase in the data causes a very large increase in time', 'for example 10 more roads multiply the time by 2¹⁰, which is about 1000', 'a faster processor does not solve this: a processor that is twice as fast only allows one more road')),
      ('c', 'Draw a graph of an algorithm with an order of efficiency O(1). Graph paper is not required.', S(3, 'the vertical axis is labelled time (to complete)', 'the horizontal axis is labelled size of data, or n', 'a horizontal straight line')),
      diagram=plot('exp'), expl='Look at what happens when one item is added. If the time is multiplied, the growth is exponential. In O(n²) the time is multiplied by 4 only when the data is doubled.')

# ---------------------------------------------------------------- SAM C1 Q12: three nested loops
def matrices(B):
    A = Set(B, 'Complexity and Big O', 'rlcubic').add
    def count(loops, inner):
        """operations counted by running the loops for some values of n"""
        from itertools import product
        return [sum(inner for _ in product(range(n), repeat=loops)) for n in (2, 5, 10)]
    assert count(3, 1) == [8, 125, 1000]
    A('Big O of a given algorithm', 1930, 'SAM C1 Q12', 'three nested loops: the only cubic algorithm on a specimen paper, with the memory needed as well',
      'The algorithm below multiplies two matrices, X and Y, each stored in a two-dimensional array with n rows and n columns. The answer is stored in a third array, Z.',
      ('a', 'State how many times line 4 is carried out when n = 10 and when n = 100.', S(1, '10³ = 1000 and 100³ = 1 000 000 (both needed)')),
      ('b', 'Evaluate the efficiency of the algorithm and, using Big O notation, determine the growth rate for the time performance.',
       S(5, 'the i loop is carried out n times', 'the j loop is carried out n × n = n² times', 'the k loop is carried out n × n × n = n³ times', 'the total is about n³ + n² + n operations, and n³ is the dominant term', 'the time performance is O(n³)')),
      ('c', 'Determine the growth rate for the memory use of the algorithm, using Big O notation.', S(2, 'three arrays of n × n elements are stored, which is 3n² elements', 'the constant 3 is ignored, so the memory use is O(n²)')),
      code=['1  for i = 0 to n - 1', '2      for j = 0 to n - 1', '3          for k = 0 to n - 1', '4              Z[i, j] = Z[i, j] + X[i, k] * Y[k, j]', '5          next k', '6      next j', '7  next i'],
      expl='Count each loop from the outside in, and multiply because each is inside the last. Keep only the largest power of n and drop the number in front.')
    A('Big O of a given algorithm', 1910, 'SAM C1 Q12', 'three loops over a cube of data, where a fixed inner loop must not be counted as a third power',
      'A medical scanner stores a picture as a two-dimensional array with n rows and n columns. It takes n pictures, one after the other. The algorithm below finds the brightest point in all of the pictures. A picture is loaded into the same array each time.',
      ('a', 'Evaluate the efficiency of the algorithm and, using Big O notation, determine the growth rate for the time performance.',
       S(5, 'the outer loop is carried out n times, once for each picture', 'the row loop is carried out n × n = n² times in total', 'the comparison in the column loop is carried out n × n × n = n³ times', 'the other operations are of order n² or less, so n³ is the dominant term', 'the time performance is O(n³)')),
      ('b', 'Determine the growth rate for the memory use of the algorithm, using Big O notation. Give a reason.', S(2, 'only one picture is stored at a time, which is n × n elements', 'the memory use is O(n²)')),
      ('c', 'The scanner takes 2 seconds when n is 200. Estimate the time that it takes when n is 400.', S(2, 'n is multiplied by 2, so the time is multiplied by 2³ = 8', '2 × 8 = 16 seconds')),
      code=['1  max = 0', '2  for p = 1 to n', '3      load picture p into picture', '4      for r = 0 to n - 1', '5          for c = 0 to n - 1', '6              if picture[r, c] > max then', '7                  max = picture[r, c]', '8              endif', '9          next c', '10     next r', '11 next p', '12 output max'],
      expl='Time and memory are separate questions. The same array is used again for every picture, so memory grows with n² although the time grows with n³.')

# ---------------------------------------------------------------- 2017 C1 Q12, 2020 C1 Q3, 2018 C1 Q5, SAM C1 Q5 and Q7
def fundamentals(B):
    A = Set(B, 'Programming fundamentals', 'rlfund').add
    A('Language levels', 1620, '2017 C1 Q12', 'ambiguity described, then the other difficulties of a natural language interface, each worth one mark',
      'A company is developing a natural language interface for a personal computer, so that a user can type or speak ordinary sentences to it.',
      ('a', 'Describe ambiguity and explain why high-level programming languages must be unambiguous.',
       S(3, 'an ambiguous statement can have more than one meaning', 'for example "print the letters and reports in red" could mean that only the reports are in red', 'each statement in a program must have exactly one meaning, so that the translator always produces the same machine code and the program does what the programmer intended')),
      ('b', 'Describe other difficulties that programmers have had to overcome to create a natural language interface for a personal computer.',
       S(4, 'words that sound the same but are spelled differently, such as "there" and "their"', 'one word with several meanings, such as "file" or "bank", so the context must be used', 'different accents and speeds of speech', 'background noise', 'slang, dialect and new words that are not in the vocabulary', 'many ways of saying the same thing', 'spelling mistakes and incomplete sentences', 'a large vocabulary needs a lot of storage and processing')),
      expl='The first part is about one sentence with two meanings. The second part asks for other difficulties, so do not repeat ambiguity there.')
    A('Self-documenting code', 1640, '2020 C1 Q3', 'three good practices, each with a reason and an example, for eight marks',
      'A team of programmers is given a set of rules for writing programs.\nGiving one example for each, describe why the following are important in programs:\n• self-documenting identifiers\n• annotation\n• program layout',
      scheme=S(8, 'self-documenting identifiers: the name of a variable or function tells the reader what it holds or does', 'the code is easier to follow and needs less extra documentation', 'example: totalMarks and not t, or VAT_RATE and not v',
               'annotation: comments explain what a section of code does and why', 'another programmer, or the same one a year later, can maintain the program more quickly', 'example: // count the pupils who passed',
               'program layout: indentation and blank lines show where each loop, selection and function begins and ends', 'errors such as a missing endif are easier to find, and all of the team\'s code looks the same', 'example: the lines inside a for loop are indented'),
      expl='There are eight marks for three bullets, so each one needs what it is, why it helps and an example.')
    A('Self-documenting code', 1610, 'SAM C1 Q5', 'good practice picked out from a short procedure, then value and reference identified',
      'The procedure below is part of a program for a decorating company. It is called with the statement FindPaint(wallWidth, wallHeight, litres).',
      ('a', 'Identify three examples of good programming practice in this procedure. Give a reason why each one is good practice.',
       S(3, 'a constant is used for the coverage, so the value has to be changed in only one place', 'the identifiers have meaningful names, such as wallArea, so the code is easier to understand', 'an annotation explains the calculation, so another programmer can maintain it', 'the code is indented, so it is clear which lines belong to the procedure', 'parameters and a local variable are used and not global variables, so the procedure can be used again in another program')),
      ('b', 'State which parameters are passed by value and which are passed by reference.', S(1, 'width and height are passed by value, and paint is passed by reference (all needed)')),
      ('c', 'Explain the difference between passing a parameter by value and passing it by reference.',
       S(3, 'by value: the procedure receives a copy of the data', 'so the original variable in the calling program is not changed', 'by reference: the procedure receives the address of the variable, so a change made in the procedure changes the original variable')),
      code=['procedure FindPaint(value width, value height, reference paint)', '    constant COVERAGE = 12', '    declare wallArea as real', '    // one litre of paint covers 12 square metres', '    wallArea = width * height', '    paint = wallArea / COVERAGE', 'end procedure'],
      expl='The answer has to get back to the calling program, so the variable that holds it is passed by reference. The measurements only go in, so copies are enough.')
    A('BNF and syntax diagrams', 1750, 'SAM C1 Q7', 'a definition, the matching syntax diagram and the reasons for formal methods in one question',
      'A garden centre gives every plant a code. The code has one or more capital letters, then a hyphen, then two digits. For example: ROSA-07',
      ('a', 'Produce a syntax diagram to define the plant code. You can assume that letter and digit have already been defined.',
       S(4, 'a letter box, with an arrow that loops back so that it can be used again', 'a hyphen shown as a literal symbol after the letters', 'two digit boxes, one after the other', 'arrows show one direction of flow from the start to the end')),
      ('b', 'Produce a Backus-Naur Form (BNF) definition of the plant code. You can assume that <letter> and <digit> have already been defined.',
       S(3, '<letters> ::= <letter> | <letter><letters>', '<number> ::= <digit><digit>', '<plantCode> ::= <letters>-<number>')),
      ('c', 'Explain why a programming language needs a formal definition of its syntax, and why both syntax diagrams and BNF are used.',
       S(3, 'the rules must be exact, because English is ambiguous and a translator needs one meaning for each statement', 'a syntax diagram is easy for a person to follow', 'BNF is text, so it can be written into a compiler, which uses it to check the program')),
      expl='A loop in the diagram and a recursive rule in BNF say the same thing: one or more. Both parts must match, so check them with the example code.')
    A('BNF and syntax diagrams', 1760, 'SAM C1 Q7', 'the optional part needs a bypass in the diagram and an alternative in BNF',
      'A swimming club gives each race a code. The code starts with the distance, which is one or more digits. This is followed by one capital letter for the stroke. The letter R is added at the end if the race is a relay. For example: 50B or 200FR',
      ('a', 'Produce a syntax diagram to define the race code. You can assume that digit and letter have already been defined.',
       S(4, 'a digit box, with an arrow that loops back so that it can be used again', 'one letter box after the digits', 'the literal symbol R after the letter', 'a line that goes round the R, to show that it is optional')),
      ('b', 'Produce a Backus-Naur Form (BNF) definition of the race code. You can assume that <digit> and <letter> have already been defined.',
       S(3, '<distance> ::= <digit> | <digit><distance>', '<raceCode> ::= <distance><letter>', '| <distance><letter>R')),
      ('c', 'Explain why the definition of the distance in your answer to part (b) is recursive.', S(2, 'the rule for the distance refers to itself', 'so the distance can have any number of digits, and the single digit is the base case that ends it')),
      expl='In BNF an optional ending is written as a second alternative. In a diagram it is a line that goes round the box.')
    A = Set(B, 'Procedural programming', 'rlproc').add
    A('Procedural programming', 1600, '2018 C1 Q5', 'one describe question for four marks, answered from the features of the language',
      'A programmer has designed an algorithm to calculate the pay of each worker in a factory.\nDescribe the advantages of using a procedural language to write a program based on this algorithm.',
      scheme=S(4, 'an algorithm is a sequence of steps, and a procedural language is also written as a sequence of steps, so the algorithm is easy to translate', 'it has selection and iteration, which match the decisions and repetition in the algorithm', 'the program can be divided into procedures and functions, which can be written and tested separately', 'subroutines can be used again, for example one that calculates tax', 'libraries of tested code are available', 'the programmer has control over the exact order in which the instructions are carried out', 'the program can be translated for different types of computer'),
      expl='Link each feature to this program. A list of features alone says what the language has but not why it is an advantage.')

# ---------------------------------------------------------------- 2021 C1 Q8
def tools(B):
    A = Set(B, 'Software development', 'rltools').add
    A('Software tools', 1640, '2021 C1 Q8', 'a type of tool and what it does for four stages of a project, two marks each',
      'Describe the types of software tools that are used to assist in the following:',
      ('a', 'system analysis', S(2, 'software for drawing data flow diagrams and flowcharts of the current system', 'the analyst can show how data moves and check this with the client', 'requirements management software', 'which stores each requirement and shows when it has been met')),
      ('b', 'system design', S(2, 'software for wireframes and mock-ups, or a prototyping tool', 'so that the client can see and comment on the user interface before any code is written', 'UML (class diagram) software', 'which shows the classes and how they are related')),
      ('c', 'version management', S(2, 'a version control system with a shared repository', 'it stores each version, so the team can return to an earlier one', 'and stops two programmers from overwriting each other\'s work')),
      ('d', 'system testing', S(2, 'an automated testing tool', 'it runs a large set of tests again each time the program is changed and reports any that fail', 'a debugger with breakpoints and variable watch', 'which shows the values of variables while the program is running')),
      expl='Each part has two marks: name a type of tool, then say what it does for that stage.')
    A('Software tools', 1690, '2021 C1 Q8', 'the same four stages, but each tool must be applied to the project that is described',
      'Six programmers in three cities are developing a new booking system for a chain of vets. They have not yet spoken to the staff who will use it.\nDescribe how software tools could assist the team with each of the following.',
      ('a', 'finding out and recording what the vets need', S(2, 'online survey or video call software to collect the needs of staff in many surgeries', 'requirements management software records each need, so that all six programmers work from the same list', 'data flow diagram software shows how a booking is handled now')),
      ('b', 'agreeing the design of the screens', S(2, 'a wireframe or prototyping tool shows how each screen will look', 'the receptionists can try it and suggest changes before the code is written')),
      ('c', 'working on the same code from three cities', S(2, 'a version control system keeps the code in one shared repository', 'each programmer works on a branch, and the changes are merged without overwriting the work of others')),
      ('d', 'checking that a change has not caused new errors', S(2, 'an automated testing tool stores the tests and runs all of them after each change', 'it reports the tests that now fail, so the error is found before the system is released')),
      expl='Use the details in the question. Three cities points to a shared repository, and many surgeries points to tools that collect needs from a distance.')

# ---------------------------------------------------------------- 2021 C1 Q7
def walks(B):
    A = Set(B, 'Trees', 'rlwalk').add
    for sett, pre, ino, post, r in [
        ('A cloud photo service stores the albums of each user in a binary tree. Each node is an album, and the key is its name.',
         'making a copy of the whole tree on another server, because each parent is created before its children', 'displaying the names of the albums in alphabetical order', 'deleting every album, because the children are deleted before their parent', 1650),
        ('A calculator program stores each expression that is typed in a binary tree. The operators are stored in the parent nodes and the numbers are stored in the leaf nodes.',
         'displaying the expression in prefix (Polish) form, with each operator before its operands', 'displaying the expression in the usual infix form, with each operator between its operands', 'working out the value of the expression with a stack (reverse Polish form), because both operands are found before the operator is used', 1750),
        ('A company stores its parts list in a binary tree. The key is the part number, and each node also holds the number of that part in stock.',
         'saving the tree to a file, so that adding the parts back in the same order builds the same tree', 'printing a list of the parts in order of part number', 'removing the whole tree from memory, because the nodes below a part are removed before the part itself', 1670)]:
        A('Tree traversals', r, '2021 C1 Q7', 'three traversals described, two marks each, with a use in the setting for the third mark',
          sett + '\nDescribe the following methods of traversal and give an example of how each method could be used in this program.',
          ('a', 'in-order traversal', S(3, 'the left sub-tree is visited, then the root', 'and then the right sub-tree, and this is repeated for each sub-tree', 'use: ' + ino)),
          ('b', 'post-order traversal', S(3, 'the left sub-tree is visited, then the right sub-tree', 'and the root is visited last, and this is repeated for each sub-tree', 'use: ' + post)),
          ('c', 'pre-order traversal', S(3, 'the root is visited first', 'then the left sub-tree and then the right sub-tree, and this is repeated for each sub-tree', 'use: ' + pre)),
          expl='The name says when the root is visited: before, between or after the two sub-trees. For the use, ask whether the parent is needed first, in the middle or last.')

# ---------------------------------------------------------------- 2021 C1 Q9
def signs(B):
    A = Set(B, 'Data representation', 'rlsign').add
    for v in (-77, 58, -110, 101):
        b = format(v % 256, '08b'); res = format((v % 256) & 128, '08b'); neg = v < 0
        A('Masking and logical operations', 1700, '2021 C1 Q9', 'one worked example with the mask, the result and the conclusion; the candidate must choose the mask',
          'This is a signed eight-bit integer: %s₂\nInclude this integer in a worked example to demonstrate how masking can be used to determine the sign of the integer.' % b,
          scheme=S(3, 'the mask is 10000000, used with the logical operation AND', '%s AND 10000000 = %s' % (b, res), 'the most significant bit is the sign bit. It is %s in the result, so the integer is %s' % (('1', 'negative') if neg else ('0', 'positive'))),
          expl='Only the most significant bit shows the sign. AND with 1 keeps a bit and AND with 0 clears it, so the mask has a 1 on the left and 0 everywhere else.')

# ---------------------------------------------------------------- 2021 C2 Q9
def internet(B):
    A = Set(B, 'Networks', 'rlapps').add
    email = S(3, 'messages are stored on a mail server until the person who receives them collects them (store and forward)', 'the two people do not need to be online at the same time', 'a message can be sent to many people at once, with files attached', 'it leaves a written record')
    forum = S(3, 'messages are posted on a website, where all members can read and reply to them', 'the messages are organised in topics (threads) and are kept, so they can be searched later', 'a moderator can approve or remove messages')
    voip = S(3, 'voice, and often video, is sent over the internet in real time', 'a codec changes the analogue sound into digital data, which is sent in packets', 'there can be two people or a conference of many people, but they must all be available at the same time')
    chat = S(3, 'short messages are sent and appear at once on the other person\'s screen', 'both people are usually online at the same time, and the program shows who is available', 'a group can share one conversation, and files or pictures can be sent')
    A('Internet and applications', 1620, '2021 C2 Q9', 'three ways to communicate, three marks each for what makes each one different',
      'The staff of an architecture firm work from home and visit building sites. They communicate with each other and with clients in several ways.\nDescribe the distinguishing characteristics of each of the following.',
      ('a', 'email', email), ('b', 'online forums', forum), ('c', 'voice over internet protocol (VoIP)', voip),
      expl='Distinguishing means different from the others. Say whether people must be online together, who can see the message and whether it is kept.')
    A('Internet and applications', 1660, '2021 C2 Q9', 'the characteristics must be used to choose a method, and each choice needs a reason',
      'A charity has volunteers in many countries and in different time zones.',
      ('a', 'Describe the distinguishing characteristics of instant messaging.', chat),
      ('b', 'Describe the distinguishing characteristics of online forums.', forum),
      ('c', 'State which of email, instant messaging, online forums and VoIP is the most suitable for each of the following. Give a reason for each answer.\n(i) New volunteers have questions that many others have asked before.\n(ii) The leaders of three teams must agree on a plan today and want to discuss it.',
       S(4, '(i) online forums', 'because earlier questions and answers are kept and can be searched by anyone', '(ii) VoIP', 'because it is a conference call in real time, so people can answer each other at once')),
      expl='Match the need to the feature. Questions that come up again need a place where the answers stay. A discussion needs everyone at the same time.')

# ---------------------------------------------------------------- SAM C2 Q5
def parallel(B):
    A = Set(B, 'Computer architecture', 'rlpar').add
    for sett, lines, good, why in [
        ('part of a program that draws graphics', ['p = q + r', 's = p * t', 'u = s - v'], ['p = q + r', 's = q * t', 'u = r - v'], 's needs p, and u needs s'),
        ('part of a program that prints bills', ['total = price * number', 'tax = total * rate', 'bill = total + tax'], ['total = price * number', 'area = width * height', 'limit = rate + 5'], 'tax needs total, and bill needs total and tax')]:
        A('Parallel processing', 1720, 'SAM C2 Q5', 'the dependence between the lines has to be seen and then removed',
          'A processor with three cores is used to run the fragment of code below, which is %s.' % sett,
          ('a', 'Explain why the three statements cannot be carried out at the same time.', S(2, 'each statement uses a result from an earlier one: ' + why, 'so a core has to wait for that result before it can start')),
          ('b', 'Write a fragment of code with three statements that is suitable for parallel processing.', S(2, 'two assignment statements that do not use each other\'s results', 'a third statement that does not use the result of either, for example: ' + ' / '.join(good))),
          code=lines, expl='Statements can run at the same time only if none of them needs a value that another one is still working out.')

# ---------------------------------------------------------------- SAM C1 Q13
def modules(B):
    A = Set(B, 'Software development', 'rlmod').add
    A('Extended response', 1920, 'SAM C1 Q13', 'an extended answer that has to join modular design, team work, testing and tools',
      'A software company is going to develop a large program for controlling the traffic lights of a city. The program will be written as a set of modules.\nDiscuss the advantages of writing large programs in modules, and the good practices and software tools that help a team to do this well.\nYou should draw on your knowledge, skills and understanding from a number of areas across your Computer Science course when answering this question.',
      scheme=essay(12, 'Modular design, good practice inside each module, and the tools that join the work of a team are all discussed and linked to a large program.',
                   'the problem is decomposed into smaller parts that are easier to understand and solve', 'different programmers can work on different modules at the same time, so the program is finished sooner', 'each module can be tested on its own (unit testing) before the modules are joined (integration testing)', 'an error is easier to find, because it is inside one module', 'a module can be used again in other programs, or stored in a library',
                   'each module should do one job (high cohesion) and depend as little as possible on the others (low coupling)', 'data is passed as parameters, and local variables are used and not global ones, so there are no side effects', 'classes in object-oriented programming are modules that keep their data private (encapsulation)', 'constants, meaningful identifiers and annotation make each module easier to maintain', 'the interface of each module is documented, so others can use it without reading its code', 'a version management system stores the modules and combines the changes made by the team', 'an IDE helps with breakpoints, stepping and variable watch', 'a linker joins the translated modules and libraries into one executable program', 'one module can be changed during maintenance without rewriting the rest', 'disadvantage: the modules must fit together, so more time is needed for planning and integration testing'),
      expl='Do not stop at "it is easier". Say what is easier, for whom and why, and bring in testing, version management and object-oriented programming.')

# ---------------------------------------------------------------- SAM C1 Q2
def conduct(B):
    A = Set(B, 'Legal and ethical issues', 'rlcode').add
    A('Ethics', 1650, 'SAM C1 Q2', 'reasons are wanted and not rules, which is where the specimen scheme refuses marks',
      'Many people who work in computing agree to follow a professional code of conduct. The code tells them, for example, to respect privacy and only to accept work that they are able to do.\nExplain the reasons why programmers should follow a code of conduct. You should give reasons and not only state rules.',
      scheme=S(5, 'users trust programs with private data, and people could be harmed if it was misused or made public', 'a programmer who takes on work beyond their ability may produce a system that fails, which could be dangerous, for example in a hospital', 'keeping knowledge up to date means that systems are protected against new threats', 'following the law protects the programmer and the employer from fines and legal action', 'treating all users fairly means that nobody is shut out because of a disability, age or background', 'honest advice about the cost and limits of a system lets the client make a good decision', 'good conduct protects the reputation of the profession, so that people are willing to use computer systems', '!Do not award marks for a rule that is stated without a reason.'),
      expl='For each rule ask who would be harmed if it was broken. The harm that is avoided is the reason.')
