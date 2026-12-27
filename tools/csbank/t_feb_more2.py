"""Component 2 (the February mock), second round at every grade, added on 26 December 2026.
Kinds of question that the bank did not have, aimed at the items that the examiners report as weak. Every calculation, trace
and SQL answer is worked out again here."""
import sqlite3
from fractions import Fraction as F
from more import S, Set, essay, SYN
from runs import out, model, number, table, sp

ESS = ' You should draw on your knowledge, skills and understanding from a number of areas across your Computer Science course.'

def fp(m, e):
    """value of a two's complement mantissa '0.110' and exponent '0011'"""
    b = m.replace('.', ''); v = F(int(b, 2) - (1 << len(b) if b[0] == '1' else 0), 1 << (len(b) - 1))
    x = int(e, 2) - (1 << len(e) if e[0] == '1' else 0)
    return v * F(2) ** x

def register(B):
    data(B); hashing(B); databases(B); networks(B); systems(B); security(B); hardware(B)

def data(B):
    A = Set(B, 'Data representation', 'drtop').add
    FP, TC, CO, TH = 'Floating point', "Two's complement and shifts", 'Compression', 'Representation theory'
    assert fp('0.1100000', '0011') == 6 and fp('0.1010000', '0001') == F(5, 4) and fp('0.0010100', '0011') == F(5, 4) and fp('0.1110100', '0011') == F(29, 4)
    A(FP, 1920, '2024 C2 Q3', 'addition of two floating point numbers without going through denary; the exponents have to be matched first',
      "In a certain computer system, real numbers are stored with an 8 bit two's complement mantissa, with the binary point immediately after the left bit, and a 4 bit two's complement exponent. Two numbers are to be added:\nP = 0.1100000 0011\nQ = 0.1010000 0001",
      ('a', 'Rewrite Q so that it has the same exponent as P.', S(2, 'the exponent increases by 2, so the mantissa moves two places to the right', '0.0010100 0011')),
      ('b', 'Add the two numbers, giving your answer in the same floating point form.', S(2, 'the mantissas are added: 0.1100000 + 0.0010100 = 0.1110100', '0.1110100 0011')),
      ('c', 'Show that your answer is correct by changing P, Q and the answer to denary.', S(3, 'P = 6', 'Q = 1.25', 'the answer is 7.25')),
      ('d', 'Explain why accuracy may be lost when a very large number and a very small number are added in this way.', S(2, 'the mantissa of the small number is moved many places to the right', 'so its right bits are lost, and it may become 0')))
    hi, lo, sm = fp('0.1111111', '0111'), fp('1.0000000', '0111'), fp('0.1000000', '1000'); assert (hi, lo, sm) == (127, -128, F(1, 512))
    A(FP, 1910, '2019 C2 Q2', 'the limits of a format, from which overflow and underflow follow as facts and not as definitions',
      "Real numbers are stored in a normalised form with an 8 bit two's complement mantissa, with the binary point immediately after the left bit, and a 4 bit two's complement exponent.",
      ('a', 'Calculate the largest positive number that can be stored. Show its binary form.', S(2, '0.1111111 0111', '127')),
      ('b', 'Calculate the smallest positive normalised number that can be stored. Show its binary form.', S(2, '0.1000000 1000', '0.5 x 2^-8 = 1/512 (0.001953125)')),
      ('c', 'State what happens when a calculation gives (i) 200 and (ii) 0.0005.', S(2, '(i) overflow: the result is too large to be stored', '(ii) underflow: the result is too close to 0, and may be stored as 0')),
      ('d', 'One bit is moved from the mantissa to the exponent. State the effect on the range and on the precision.', S(2, 'the range increases', 'the precision decreases')))
    A(FP, 1880, '2017 C2 Q3', 'rounding error met in a program that never stops; the cause is in the number and the cure is in the code',
      'A programmer writes the algorithm below. It is meant to output 0.1, 0.2, 0.3 and so on up to 1.0 and then stop. When it is run, it never stops.',
      ('a', 'Explain why 0.1 cannot be stored exactly in binary floating point form.', S(2, '0.1 in binary is a recurring fraction (0.000110011...)', 'the mantissa has a fixed number of bits, so the rest are cut off or rounded')),
      ('b', 'Explain why the algorithm does not stop.', S(2, 'a small error is added in each pass, so x is very close to 1 but never exactly equal to it', 'the condition x <> 1.0 is therefore always true')),
      ('c', 'Describe two ways of correcting the algorithm.', S(2, 'use a condition such as x < 1.05 (or test that the difference is very small)', 'count in whole numbers from 1 to 10 and output the count divided by 10')),
      code=number(['set x = 0.0', 'while (x <> 1.0)', '    set x = x + 0.1', '    output x', 'end while']))
    x = 0.0
    for _ in range(10): x += 0.1
    assert x != 1.0
    s8 = lambda n: format(n & 255, '08b'); assert (s8(90), s8(60), s8(150)) == ('01011010', '00111100', '10010110') and 150 - 256 == -106 and s8(-90 - 60) == '01101010'
    A(TC, 1790, '2022 C2 Q3', 'overflow as a question of its own: seen in the sign bit, explained and then prevented',
      "Numbers are stored in 8 bit two's complement form.",
      ('a', 'Add 90₁₀ and 60₁₀ in this form, showing your working. State the denary value that the result represents.', S(3, '90 = 01011010 and 60 = 00111100', '10010110', '-106')),
      ('b', 'Explain why this answer is wrong, and state the name of the problem.', S(2, 'the correct total, 150, is greater than 127, the largest number that can be stored', 'overflow')),
      ('c', 'Describe how the processor can detect this problem by looking only at the sign bits.', S(2, 'the two numbers have the same sign bit', 'but the sign bit of the result is different')),
      ('d', 'Explain why the problem can never occur when a positive number is added to a negative number.', S(1, 'the result is always between the two numbers, so it is in the range')))
    assert -106 == int(s8(150), 2) - 256
    A(TH, 1800, 'SAM C2 Q2', 'sign and magnitude against two\'s complement, shown by adding and not by definition',
      'An 8 bit register can hold integers in sign and magnitude form or in two\'s complement form.',
      ('a', 'Write −5₁₀ in each form.', S(2, 'sign and magnitude: 10000101', "two's complement: 11111011")),
      ('b', 'Add your binary number for −5₁₀ to 00000101 (5₁₀) for each form, and state what the results show. Ignore any carry out of the left bit.', S(3, 'sign and magnitude: 10001010, which is -10', "two's complement: 00000000, which is 0", "ordinary binary addition gives the correct answer only in two's complement")),
      ('c', 'State the range of each form, and explain the difference.', S(3, 'sign and magnitude: -127 to 127', "two's complement: -128 to 127", 'sign and magnitude has two patterns for 0 (00000000 and 10000000)')))
    assert s8(-5) == '11111011' and s8(0b10000101 + 5) == '10001010' and s8(-5 + 5) == '00000000'
    tx = 'THE CAT AND THE DOG AND THE COW'; w = tx.split(); d = ['THE', 'CAT', 'AND', 'DOG', 'COW']; assert len(tx) == 31 and len(w) == 8
    dic = sum(len(k) for k in d) + len(d); assert dic == 20 and 2 * len(w) + dic == 36 and len(w) + dic == 28
    A(CO, 1840, '2021 C2 Q10', 'dictionary compression costed honestly, with the dictionary itself included, so that a short text gains almost nothing',
      'The text THE CAT AND THE DOG AND THE COW is stored with one byte for each character, including the spaces. It is to be compressed with a dictionary. Each different word is stored once in the dictionary, followed by one byte that shows where it ends. The text is then stored as one byte for each word: its position in the dictionary. Spaces are not stored.',
      ('a', 'State the size of the original text in bytes.', S(1, '31')),
      ('b', 'Calculate the total size of the compressed text, including the dictionary.', S(3, 'there are 5 different words: 5 x (3 + 1) = 20 bytes', '8 bytes for the 8 words', '28 bytes')),
      ('c', 'Explain why this method would be far more effective for a whole book.', S(2, 'the same words are repeated thousands of times', 'so the size of the dictionary becomes very small compared with the text')),
      ('d', 'Explain why the compression must be lossless.', S(1, 'the text must be exactly the same when it is decompressed, because a changed character could change the meaning')))
    A(CO, 1760, '2021 C2 Q10', 'lossy or lossless, chosen for four files; the reason carries the marks',
      'State whether lossy or lossless compression should be used for each of the following. Give a reason for each answer.',
      ('a', 'The source code of a program.', S(2, 'lossless', 'one missing or changed character could stop the program from working')),
      ('b', 'A film that is sent over the internet to a phone.', S(2, 'lossy', 'the file must be much smaller, and the viewer will not notice the detail that is lost on a small screen')),
      ('c', 'An X-ray image that a doctor will use to look for a small crack in a bone.', S(2, 'lossless', 'the detail that is lost could be the crack, or marks could appear that are not on the X-ray')))
    a = 0b10110100
    A(TC, 1740, '2018 C2 Q2', 'three shifts of one pattern: each has a different rule for the empty places',
      "An 8 bit register holds 10110100.",
      ('a', 'Show the contents of the register after each of the following, starting from 10110100 each time: (i) a logical shift right of two places, (ii) an arithmetic shift right of two places, (iii) a cyclic shift right of three places.', S(3, '(i) 00101101', '(ii) 11101101', '(iii) 10010110')),
      ('b', "The register holds a two's complement number. State the denary value before and after the arithmetic shift, and explain the connection.", S(3, 'before: -76', 'after: -19', 'each place divides the number by 2, so it has been divided by 4')))
    assert format(a >> 2, '08b') == '00101101' and s8((a - 256) >> 2) == '11101101' and a - 256 == -76 and (a - 256) >> 2 == -19 and format((a >> 3) | (a & 7) << 5, '08b') == '10010110'
    A(TH, 1650, '2023 C2 Q2', 'what one pattern of bits can mean: the type gives it its value',
      'A byte in main memory holds 01000001.',
      ('a', 'State the denary value if it is an unsigned integer, and the character if it is an ASCII code. The ASCII code for D is 68.', S(2, '65', 'A')),
      ('b', "State its hexadecimal value.", S(1, '41')),
      ('c', 'Explain how the computer knows which of these it is.', S(1, 'the program that uses the byte treats it as a certain data type; the bits themselves do not show it')),
      ('d', 'Explain why Unicode is used in place of ASCII in many programs, and state one disadvantage.', S(2, 'it has enough codes for the characters of every language, and for symbols', 'a character can need more than one byte, so files can be larger')))

def hashing(B):
    A = Set(B, 'Hash tables', 'hatop2').add
    C, H = 'Hashing calculations', 'Hashing and collisions'
    A(H, 1600, '2022 C1 Q4', 'the words of the topic; the 2022 item was 35% because key and value were not named',
      'A hash table stores the telephone extension of each member of staff. The name of the member of staff is used to find the extension.',
      ('a', 'State the key and the value in this hash table.', S(2, 'key: the name', 'value: the extension')),
      ('b', 'Describe how the hash table is used to find the extension of a member of staff.', S(2, 'the hashing algorithm is applied to the name', 'the result is the location in the table where the extension is stored')),
      ('c', 'Explain why every name must be different.', S(1, 'two equal keys would give the same location, so the program could not tell which extension was wanted')))
    t = [None] * 10; log = {}
    for k in (34, 71, 58, 64, 20):
        i = k % 10; n = 1
        while t[i] is not None: i = (i + 1) % 10; n += 1
        t[i] = k; log[k] = (i, n)
    assert log == {34: (4, 1), 71: (1, 1), 58: (8, 1), 64: (5, 2), 20: (0, 1)}
    A(C, 1610, '2018 C2 Q9', 'a small table to fill, with one collision',
      'A hash table has 10 locations, numbered 0 to 9. The hashing algorithm is: location = key MOD 10. If a location is in use, the next free location is used.',
      ('a', 'The keys 34, 71, 58, 64 and 20 are added in this order. State the location of each.', S(4, '34 in location 4 and 71 in location 1', '58 in location 8', '64 in location 5', '20 in location 0')),
      ('b', 'State which key had a collision, giving a reason.', S(1, '64, because location 4 already held 34')),
      ('c', 'State the number of locations that are examined to find 64.', S(1, '2')))
    A(H, 1640, '2020 C2 Q8', 'suitability of hashing, a weak spot in Autumn 2020, as four quick decisions',
      'State whether or not a hash table would be suitable for each task, giving a reason.',
      ('a', 'Finding a product from its barcode at a supermarket till.', S(1, 'suitable: the record is found almost at once from its exact key')),
      ('b', 'Printing a class list in alphabetical order.', S(1, 'not suitable: the records are not stored in any useful order')),
      ('c', 'Finding all of the customers whose age is between 20 and 30.', S(1, 'not suitable: similar keys are stored in unrelated locations, so the whole table would have to be searched')),
      ('d', 'Checking a username when a user logs in.', S(1, 'suitable: one exact key is looked up each time')))
    A(H, 1650, '2017 C2 Q7', 'a full table: the reason to reorganise and the steps, in order',
      'A file is organised by hashing. It was designed for 5000 records and now holds 4900.',
      ('a', 'Explain why it now takes longer to find a record than when the file was new.', S(2, 'there are more collisions, so more records are not in their first location', 'and several locations have to be examined')),
      ('b', 'Describe the steps needed to reorganise the file.', S(3, 'create a new file that is larger', 'with a new hashing algorithm that gives the larger range of locations', 'apply it to the key of every record and copy each one to its new location')))
    A(C, 1620, '2023 C2 Q9', 'a folding calculation with the steps given',
      'The hashing algorithm for a six-digit account number is as follows. Split the number into three pairs of digits. Add the three numbers. Find the remainder when the total is divided by 50.',
      ('a', 'Calculate the location for the account number 274185. Show your working.', S(3, '27 + 41 + 85', '= 153', '153 MOD 50 = 3')),
      ('b', 'State the number of locations in the table and the range of location numbers.', S(2, '50', '0 to 49')),
      ('c', 'Give another account number that would have the same location because its digits are in a different order.', S(1, 'the same pairs in another order, such as 412785')))
    assert (27 + 41 + 85) % 50 == 3
    A(H, 1810, '2024 C2 Q9', 'deleting from a table with open addressing: the empty location breaks a later search',
      'A hash table has 10 locations. The hashing algorithm is: location = key MOD 10. If a location is in use, the next free location is used. The keys 23, 43 and 63 have been added, in this order, and the table is otherwise empty.',
      ('a', 'State the location of each key.', S(2, '23 in location 3 and 43 in location 4', '63 in location 5')),
      ('b', 'The key 43 is deleted, and its location is made empty. Explain what happens when the program then searches for 63.', S(3, 'the search starts at location 3, which holds 23', 'it goes to location 4, which is empty', 'so it stops and reports that 63 is not in the table, although it is in location 5')),
      ('c', 'Describe a way of deleting a key that avoids this problem.', S(2, 'mark the location as deleted and not as empty', 'a search goes on past it, but a new key can be stored there')))

def databases(B):
    A = Set(B, 'Databases and SQL', 'dbtop2').add
    DC, BD, FO, SQ = 'Database concepts', 'Big Data and analytics', 'File organisation', 'Sub queries and joins'
    rows = [['1', 'bread, milk, eggs'], ['2', 'bread, butter, milk'], ['3', 'milk, tea'], ['4', 'bread, milk, butter'], ['5', 'bread, butter, jam']]
    bk = [set(r[1].split(', ')) for r in rows]; n = lambda *x: sum(set(x) <= b for b in bk); assert (n('bread'), n('bread', 'milk'), n('butter'), n('butter', 'bread'), n('milk')) == (4, 3, 3, 3, 4)
    A(BD, 1790, '2022 C2 Q8', 'data mining carried out by hand on five baskets, and then the limits of what it shows',
      'A supermarket uses data mining to look for products that are often bought together. Figure 1 shows five of its sales.',
      ('a', 'Calculate the percentage of the customers who bought bread who also bought milk.', S(2, '4 customers bought bread and 3 of them bought milk', '75%')),
      ('b', 'State the pattern that is true of every customer who bought butter.', S(1, 'they all bought bread')),
      ('c', 'Suggest one way in which the supermarket could use this pattern.', S(1, 'put butter near the bread, or send an offer on butter to customers who buy bread')),
      ('d', 'Explain why the supermarket should not rely on these results, and state how data mining avoids this problem.', S(2, 'five sales are too few, so the pattern could be chance', 'data mining looks for patterns in very large amounts of data, such as millions of sales')), diagram=table(['Sale', 'Products'], rows, 'Figure 1'))
    A(BD, 1640, '2023 C2 Q8', 'the three features of Big Data, matched to one organisation',
      'A company provides a map and traffic app that is used by millions of drivers. It collects the position and speed of every phone every few seconds, photographs of roads and messages from drivers.',
      ('a', 'Explain, using this example, what is meant by the volume, velocity and variety of Big Data.', S(3, 'volume: a very large amount of data, from millions of phones', 'velocity: new data arrives all the time, every few seconds, and must be processed quickly', 'variety: the data is of many types, such as positions, photographs and messages')),
      ('b', 'State which parts of this data are unstructured, giving a reason.', S(2, 'the photographs and the messages', 'they do not fit into the fields of a table')))
    ill, pop, caught, false = 200, 100000, .9, .02; tp = ill * caught; fps = (pop - ill) * false; assert (tp, round(fps)) == (180, 1996) and round(100 * tp / (tp + fps)) == 8
    A(BD, 1960, '2022 C2 Q8', 'predictive analytics judged by its errors: a system that is "90% accurate" is wrong most of the times that it raises an alarm',
      'A bank uses predictive analytics to find stolen cards. Out of 100 000 cards, 200 have been stolen. The software correctly marks 90% of the stolen cards. It also wrongly marks 2% of the cards that have not been stolen.',
      ('a', 'Calculate the number of stolen cards that are marked and the number of other cards that are marked.', S(3, 'stolen: 180', 'others: 2% of 99 800', '1996')),
      ('b', 'Calculate the percentage of the marked cards that have been stolen, to the nearest whole number.', S(2, '180 / 2176', '8%')),
      ('c', 'The bank plans to cancel every marked card automatically. Explain why this would be a mistake, and suggest a better use of the results.', S(3, 'more than nine out of ten of the customers would lose a card for no reason', 'they would be angry, or unable to pay for something important', 'send a message to ask the customer, or have a member of staff check, before the card is cancelled')),
      ('d', 'State one reason why the software must be given new data regularly.', S(1, 'criminals change what they do, so old patterns stop being useful')))
    m = [(101, 40), (104, 15), (107, 60), (110, 22)]; tr = [(101, -5), (103, 30), (107, None), (110, 8), (112, 9)]
    M = dict(m); err = []
    for k, d in tr:
        if d is None: M.pop(k)
        elif k in M: M[k] += d
        elif k == 103: M[k] = d
        else: err.append(k)
    assert sorted(M.items()) == [(101, 35), (103, 30), (104, 15), (110, 30)] and err == [112]
    A(FO, 1830, '2018 C2 Q8', 'a sequential update carried out record by record; most answers only describe it',
      'A shop has a sequential master file of its stock, in order of product number. Figure 1 shows the master file and a sorted transaction file. The code A means add a new product, U means change the quantity by the amount shown and D means delete the product.',
      ('a', 'Show the contents of the new master file.', S(4, '101 with quantity 35', '103 with quantity 30, between 101 and 104', '104 with quantity 15 (copied without a change) and 107 left out', '110 with quantity 30')),
      ('b', 'One transaction cannot be carried out. Identify it, explain why, and state what the program should do.', S(3, '112 (U)', 'there is no product 112 in the master file', 'write it to an error report and go on with the next transaction')),
      ('c', 'Explain why the transaction file has to be in the same order as the master file.', S(2, 'both files are read once, from beginning to end', 'otherwise the program would have to go back to the start of the master file for each transaction')),
      diagram=table(['Master: product', 'Quantity', 'Transaction: code', 'Product', 'Amount'], [['101', '40', 'U', '101', '-5'], ['104', '15', 'A', '103', '30'], ['107', '60', 'D', '107', ''], ['110', '22', 'U', '110', '8'], ['', '', 'U', '112', '9']], 'Figure 1'))
    fx, vr = 20000 * 500, 20000 * (45 + 2); assert (fx, vr) == (10_000_000, 940_000)
    A(FO, 1770, '2019 C2 Q8', 'fixed and variable length records compared with figures; the 2019 answers chose names, where the saving is small',
      'A hotel website stores 20 000 comments from guests. The longest comment allowed is 500 characters, and the mean length is 45 characters. Each character takes one byte. With variable length records, 2 more bytes are needed to store the length of each comment.',
      ('a', 'Calculate the size of the file, in megabytes, with (i) fixed length records and (ii) variable length records. Assume that 1 MB = 1 000 000 bytes.', S(4, '(i) 20 000 x 500', '10 MB', '(ii) 20 000 x (45 + 2)', '0.94 MB')),
      ('b', 'Explain one reason why the website might still use fixed length records.', S(2, 'the position of a record can be calculated: record number x record length', 'so a record can be read directly, or changed in place without moving the others')),
      ('c', 'Explain why variable length records would save little space for a field that holds a postcode.', S(1, 'postcodes are all about the same length, so few bytes are wasted by a fixed length')))
    A(DC, 1610, '2023 C2 Q6', 'consistency and redundancy named from one example each',
      'A school keeps the address of each pupil in two separate files. One is used by the office and one is used by the bus company. A family moves house, and only the office is told.',
      ('a', 'State the name of each of these problems: (i) the address is stored twice, (ii) the two files now hold different addresses.', S(2, '(i) data redundancy', '(ii) data inconsistency')),
      ('b', 'Explain how a relational database would solve both problems.', S(2, 'the address is stored once, in one table', 'and both users read the same copy, so a change is seen by everyone')),
      ('c', 'State how the school could stop the bus company from seeing the medical details of the pupils.', S(1, 'give the bus company its own user view (or access rights) that shows only the fields it needs')))
    A(DC, 1940, '2024 C2 Q8', 'record locking taken one step further, to two users who wait for each other for ever',
      'Two members of staff at a warehouse move stock from one record to another. Ana moves 10 items from product P to product Q. At the same moment, Ben moves 5 items from product Q to product P. The database locks a record when a transaction starts to change it, and unlocks it when the transaction ends.',
      ('a', 'Explain why each record needs to be locked while it is being changed.', S(2, 'two users could read the same old value', 'and the second one to save would overwrite the change made by the first')),
      ('b', 'Ana\'s transaction locks P and Ben\'s transaction locks Q. Describe what happens next, and state the name of this problem.', S(3, 'Ana\'s transaction waits for Q, which Ben has locked', 'Ben\'s transaction waits for P, which Ana has locked, so neither can ever finish', 'deadlock')),
      ('c', 'Describe two ways in which the database could deal with this problem.', S(2, 'always lock the records in the same order, for example by product number', 'cancel (roll back) one of the transactions after a time limit and start it again')),
      ('d', 'Explain why a transaction that is cancelled must be undone completely.', S(1, 'the 10 items could have been taken from P but not added to Q, so the data would be wrong')))
    A(DC, 1950, '2024 C2 Q8', 'distributed data was 21% in 2024; the arguments have to be fitted to one organisation',
      'A chain of 90 gyms keeps all of its data in one central database. Each gym uses the internet to check members in at the door, to book classes and to take payments. The connection has failed several times this year. The company is thinking about a distributed database, with a part of the data stored at each gym.\nDiscuss the advantages and disadvantages of this change.' + ESS,
      scheme=essay(9, 'Both sides are developed for this company, including how copies are kept the same, and a justified recommendation is made.',
        'in a distributed database, the data is stored on several computers in different places but can be used as one database', 'each gym could store the records of its own members', 'members could be checked in when the internet connection has failed', 'local data is found faster, because it is not sent across the internet', 'less traffic is sent to the central server, so it is less likely to be overloaded', 'if one server fails, the other 89 gyms can carry on', 'members who visit another gym need data from their own gym, so a connection is still needed', 'if copies are kept in several places, they must be updated together or the data becomes inconsistent', 'updates made while a gym is disconnected have to be combined later, and may conflict', 'there are 90 servers to secure, so there are more places where personal data could be stolen', 'each gym needs hardware, backups and staff who can deal with faults, so the cost is higher', 'a central database is easier to back up, to secure and to use for reports about the whole company', 'a cheaper choice is a second internet connection, or a local copy of the list of members only'))
    db = sqlite3.connect(':memory:')
    db.executescript("create table FILM(FilmID int,Title char,Genre char,Minutes int);create table RATING(RatingID int,FilmID int,Viewer char,Stars int);")
    db.executemany('insert into FILM values(?,?,?,?)', [(1, 'Tidal', 'Drama', 120), (2, 'Orbit', 'Science', 95), (3, 'Glade', 'Drama', 88), (4, 'Ember', 'Comedy', 101)])
    db.executemany('insert into RATING values(?,?,?,?)', [(1, 1, 'Sian', 5), (2, 1, 'Raj', 2), (3, 2, 'Sian', 4), (4, 3, 'Raj', 5), (5, 3, 'Sian', 3)])
    q = lambda s: db.execute(s).fetchall()
    q2 = "SELECT Title FROM FILM WHERE FilmID IN (SELECT FilmID FROM RATING WHERE Viewer = 'Sian' AND Stars >= 4) AND FilmID IN (SELECT FilmID FROM RATING WHERE Viewer = 'Raj')"
    q3 = "SELECT Title FROM FILM WHERE Genre = 'Drama' AND FilmID IN (SELECT FilmID FROM RATING WHERE Stars = 5) ORDER BY Minutes"
    assert q(q2) == [('Tidal',)] and q(q3) == [('Glade',), ('Tidal',)]
    bad = "SELECT Title FROM FILM WHERE FilmID IN (SELECT FilmID FROM RATING WHERE Viewer = 'Sian' AND Viewer = 'Raj')"; assert q(bad) == []
    tb = lambda: table(['RatingID', 'FilmID', 'Viewer', 'Stars'], q('select * from RATING'), 'RATING')
    A(SQ, 1940, '2023 C2 Q5', 'a condition on two different rows of the same table: one AND is not enough, and the reason has to be given',
      'A film club uses two tables:\nFILM (FilmID, Title, Genre, Minutes)\nRATING (RatingID, FilmID, Viewer, Stars)\nThe RATING table is shown. The films are 1 Tidal (Drama, 120 minutes), 2 Orbit (Science, 95 minutes), 3 Glade (Drama, 88 minutes) and 4 Ember (Comedy, 101 minutes).',
      ('a', 'Write an SQL command to output the titles of the Drama films that have been given 5 stars by any viewer, with the shortest film first.', S(4, 'SELECT Title FROM FILM', "WHERE Genre = 'Drama' AND FilmID IN", '(SELECT FilmID FROM RATING WHERE Stars = 5)', 'ORDER BY Minutes')),
      ('b', "A member writes the following to find the films that both Sian and Raj have rated:\n" + bad + "\nExplain why there is never any output.", S(2, 'the condition is tested on one row at a time', 'one row has only one viewer, so Viewer cannot be equal to both names')),
      ('c', 'Write an SQL command to output the title of each film that Raj has rated and that Sian has given 4 or more stars.', S(4, 'SELECT Title FROM FILM WHERE FilmID IN', "(SELECT FilmID FROM RATING WHERE Viewer = 'Sian' AND Stars >= 4)", 'AND FilmID IN', "(SELECT FilmID FROM RATING WHERE Viewer = 'Raj')")),
      ('d', 'State the output of your command in part (c).', S(1, 'Tidal')), diagram=tb(), expl='Model answer (run on the data shown):\n(a) ' + q3 + '\nOutput: Glade, Tidal\n(c) ' + q2 + '\nA join is acceptable if correct.')
    up = "UPDATE FILM SET Minutes = Minutes + 5 WHERE Genre = 'Drama' OR Genre = 'Comedy' AND Minutes < 100"
    db.execute(up); assert q('select Minutes from FILM') == [(125,), (95,), (93,), (101,)]
    A('INSERT and UPDATE', 1920, '2024 C2 Q6', 'AND is carried out before OR, so an UPDATE changes rows that it should not; the damage is then costed',
      'A film club has the table FILM shown in Figure 1. Five minutes of new titles are to be added to every Drama or Comedy film that is shorter than 100 minutes. A member runs this command:\n' + up,
      ('a', 'State the value of Minutes for each film after the command has been run.', S(3, 'Tidal: 125 and Glade: 93', 'Orbit: 95', 'Ember: 101')),
      ('b', 'Identify the film that should not have been changed, and explain why it was.', S(2, 'Tidal, which was 120 minutes long', 'AND is carried out before OR, so every Drama film is changed, whatever its length')),
      ('c', 'Write the correct command.', S(3, 'UPDATE FILM SET Minutes = Minutes + 5', "WHERE (Genre = 'Drama' OR Genre = 'Comedy')", 'AND Minutes < 100')),
      ('d', 'Explain why the member cannot correct the table by running the same command with a minus sign.', S(1, 'Glade, which was changed correctly, would also have 5 minutes taken away')),
      diagram=table(['FilmID', 'Title', 'Genre', 'Minutes'], [[1, 'Tidal', 'Drama', 120], [2, 'Orbit', 'Science', 95], [3, 'Glade', 'Drama', 88], [4, 'Ember', 'Comedy', 101]], 'Figure 1'))

def networks(B):
    A = Set(B, 'Networks', 'netop2').add
    NH, PR, DT, IA = 'Network hardware', 'Protocols', 'Data transmission', 'Internet and applications'
    A(PR, 1930, '2023 C2 Q4', 'TCP/IP was 27%, the lowest item of 2023: here the handshake is followed message by message, including a loss',
      'A phone opens a TCP connection to a web server and then sends data to it.',
      ('a', 'Describe the three messages of the TCP handshake, in order.', S(3, 'the phone sends SYN with its first sequence number', 'the server replies with SYN-ACK: it acknowledges this number and sends a sequence number of its own', 'the phone replies with ACK, and the connection is open')),
      ('b', 'Explain why two messages would not be enough.', S(2, 'the server would not know whether its reply had arrived', 'so it could keep a connection open for a device that is no longer there')),
      ('c', 'The phone sends packets 1 to 4. Packet 3 is lost. Describe how TCP makes sure that the server has all of the data in the correct order.', S(3, 'the server acknowledges the packets that it receives', 'the phone gets no acknowledgement for packet 3 in time, so it sends it again', 'the server uses the sequence numbers to put the packets in order')),
      ('d', 'State the part played by IP in this process.', S(1, 'it adds the addresses of the source and the destination and routes each packet between networks')))
    A(DT, 1910, '2026 C2 Q5', 'multiplexing: 31% for its function and 23% for its disadvantage in 2026; both kinds are applied to one link',
      'Four offices share one long distance cable. A multiplexer is used at one end and a demultiplexer at the other.',
      ('a', 'Explain the purpose of the multiplexer and of the demultiplexer.', S(2, 'the multiplexer combines several signals into one, so that they share a single cable', 'the demultiplexer separates them again at the other end')),
      ('b', 'Describe the difference between time division multiplexing and frequency division multiplexing.', S(2, 'time division: each signal has the whole cable for a short time slot in turn', 'frequency division: all of the signals are sent at the same time, each in its own range of frequencies')),
      ('c', 'The cable carries 80 Mbps and time division multiplexing is used with four equal slots. Two of the offices are closed. State the data transfer rate for each office that is open, and explain why it is not higher.', S(2, '20 Mbps', 'the slots of the closed offices are still kept for them, and are sent empty')),
      ('d', 'State two disadvantages of sharing one cable in this way, other than delays.', S(2, 'if the cable or a multiplexer fails, all four offices are cut off', 'the equipment at both ends adds to the cost, and must be kept exactly in time with each other')))
    A(NH, 1780, '2026 C2 Q5', 'switch and router told apart by the address that each uses; 42% in 2026',
      'Figure 1 shows the table that is held by a switch in an office.',
      ('a', 'A frame arrives at port 1 for the MAC address C4. State what the switch does.', S(1, 'it sends the frame out of port 3 only')),
      ('b', 'A frame arrives at port 2 from the MAC address E9, which is not in the table, for the MAC address A1. State two things that the switch does.', S(2, 'it adds E9 and port 2 to its table', 'it sends the frame out of port 1')),
      ('c', 'Explain why the switch cannot send data to a web server in another country without a router.', S(2, 'a switch works only within one network, using MAC addresses', 'a router reads the IP address and passes the packet to another network on the way to its destination')),
      ('d', 'Explain one advantage of a switch over an older device, a hub, that sends every frame to every port.', S(2, 'there is less traffic on the other cables, so there are fewer collisions and more bandwidth', 'or: other computers do not receive data that is not meant for them, so it is more secure')), diagram=table(['MAC address', 'Port'], [['A1', 1], ['B7', 2], ['C4', 3], ['D2', 4]], 'Figure 1'))
    A(DT, 1610, '2020 C2 Q6', 'three topologies and one fault each',
      'The computers in an office can be connected in a bus, a ring or a star.',
      ('a', 'State the effect on the rest of the network in each case: (i) the main cable of a bus breaks, (ii) one cable in a star breaks, (iii) the central switch of a star fails.', S(3, '(i) the whole network stops working', '(ii) only the computer on that cable is cut off', '(iii) the whole network stops working')),
      ('b', 'State one advantage of a bus over a star.', S(1, 'it needs less cable, or no switch, so it is cheaper')),
      ('c', 'Explain why there are no collisions in a ring in which data travels in one direction and a token is used.', S(1, 'only the computer that holds the token can send data')))
    A(PR, 1640, '2018 C2 Q6', 'the right protocol for five tasks',
      'State the protocol that would be used for each of the following.',
      ('a', 'Sending an email from a mail server to another mail server.', S(1, 'SMTP')),
      ('b', 'Reading the same emails on a phone and on a laptop, with the messages kept on the server.', S(1, 'IMAP')),
      ('c', 'Giving an IP address to a visitor\'s laptop.', S(1, 'DHCP')),
      ('d', 'Copying a large file to a web server.', S(1, 'FTP')),
      ('e', 'Sending the sound of a live phone call, where speed matters more than a few lost packets.', S(1, 'UDP')))
    A(PR, 1760, '2018 C2 Q6', 'one email followed from sender to reader; the two protocols are usually described apart',
      'Lena sends an email from her laptop to Omar. Omar\'s phone is switched off. He reads the email an hour later on his phone, and then again on his computer.',
      ('a', 'Describe the journey of the email from Lena\'s laptop to Omar\'s phone, naming the protocols that are used.', S(4, 'SMTP is used to send it from the laptop to Lena\'s mail server', 'SMTP is used again to send it to Omar\'s mail server', 'it is stored there until Omar\'s phone asks for new mail', 'IMAP is used to show it on the phone')),
      ('b', 'Explain why Omar can read the email again on his computer.', S(1, 'IMAP leaves the original on the server, so every device sees the same mailbox')),
      ('c', 'State why Lena\'s laptop does not send the email straight to Omar\'s phone.', S(1, 'the phone may be switched off, or its address may have changed')))
    pay, head, size, rate = 1460, 40, 7_300_000, 12_000_000; n = size // pay; tot = n * (pay + head) * 8; assert n == 5000 and tot == 60_000_000 and tot / rate == 5
    A(DT, 1830, '2023 C2 Q4', 'transfer time with the headers counted; bytes to bits is where 2023 lost its marks',
      'A file of 7.3 MB is sent in packets over a connection that carries 12 Mbps. Each packet holds up to 1460 bytes of the file and 40 bytes of headers. Assume that 1 MB = 1 000 000 bytes and 1 Mb = 1 000 000 bits.',
      ('a', 'Calculate the number of packets.', S(1, '7 300 000 / 1460 = 5000')),
      ('b', 'Calculate the time taken, in seconds, to send all of the packets.', S(4, 'each packet is 1500 bytes', '5000 x 1500 = 7 500 000 bytes', 'x 8 = 60 000 000 bits', '/ 12 000 000 = 5 seconds')),
      ('c', 'State two items that are found in the header of a packet.', S(2, 'the address of the source or of the destination', 'the sequence number of the packet', 'a checksum')),
      ('d', 'Explain why the file is not sent as one very large packet.', S(2, 'one error would mean sending the whole file again', 'other users of the network would have to wait until it had been sent')))
    A(IA, 1800, '2018 C2 Q6', 'DNS with its caches: which steps are left out the second time, and what goes wrong when the answer is old',
      'A user types www.birdclub.example into a browser for the first time. An hour later, a second user in the same office does the same.',
      ('a', 'Describe how the browser obtains the IP address for the first user.', S(4, 'the computer looks in its own cache and does not find the name', 'it sends a request to a DNS server', 'if that server does not hold the name, it asks other DNS servers higher in the system', 'the IP address is returned to the computer, and the DNS server keeps a copy')),
      ('b', 'Explain why the second user\'s request is answered more quickly.', S(1, 'the local DNS server has the address in its cache, so no other servers are asked')),
      ('c', 'The bird club moves its site to a new server with a different IP address. Explain why some users cannot reach the site for a few hours.', S(2, 'their DNS servers still hold the old address', 'until the stored copy expires and they ask again')))
    A(IA, 1640, '2021 C2 Q7', 'client-server and peer-to-peer, matched to two organisations',
      'Networks can be client-server or peer-to-peer.',
      ('a', 'Describe the difference between the two.', S(2, 'client-server: a central server provides files, security and other services to the clients', 'peer-to-peer: all of the computers have equal status and share files directly with each other')),
      ('b', 'State which would be more suitable for (i) a family with three computers and (ii) a college with 900 students. Give a reason for each.', S(4, '(i) peer-to-peer', 'it is cheap and simple, and no one is needed to manage a server', '(ii) client-server', 'user accounts, backups and security can be managed in one place')))
    A(NH, 1950, '2026 C2 Q12', 'a banded design: hardware, addresses, security and capacity for one building',
      'A hotel with 150 bedrooms has one wireless router in its reception. Guests complain that the Wi-Fi is slow or cannot be reached. The staff use the same network for bookings, door locks and card payments.\nDiscuss how the network should be redesigned.' + ESS,
      scheme=essay(9, 'Coverage, capacity and security are all dealt with, each recommendation is tied to the hotel, and cost or disruption is considered.',
        'radio signals become weak through walls and with distance, so one router cannot cover 150 rooms', 'wireless access points on every floor would give each guest a strong signal', 'the access points should be connected to switches by cable, so that the wireless link is not shared twice', 'all of the guests share the bandwidth of one access point, so more access points mean more bandwidth for each', 'neighbouring access points should use different channels, to avoid interference', 'the connection to the internet may also need to be faster', 'DHCP gives each guest an IP address, and there must be enough addresses for several devices in each room', 'guests and staff should be on separate networks, so that a guest cannot reach bookings or door locks', 'a firewall between the networks blocks traffic that is not allowed', 'payment data must be encrypted, and the guest network should use a password that changes', 'a limit on the data rate of each guest stops one user from slowing everyone else', 'important devices, such as door locks and payment machines, should be connected by cable or have a backup', 'the work can be done one floor at a time, so that the hotel stays open'))

def systems(B):
    A = Set(B, 'Operating systems', 'ostop2').add
    SP, IN, MM, MO, PU, AP = 'Scheduling and processes', 'Interrupts', 'Memory management', 'Modes of operation', 'Purpose and utilities', 'Applications'
    A(SP, 1760, '2019 C2 Q9', 'the three states taken from events; a process never goes straight from blocked to running',
      'A process can be running, runnable (ready) or blocked (waiting).',
      ('a', 'State the change of state in each case: (i) the process asks for data from a disk, (ii) the data arrives, (iii) the time slice of the process ends, (iv) the scheduler chooses the process.', S(4, '(i) running to blocked', '(ii) blocked to runnable', '(iii) running to runnable', '(iv) runnable to running')),
      ('b', 'Explain why a process cannot go directly from blocked to running.', S(2, 'another process is using the processor when the data arrives', 'so it joins the queue of runnable processes until the scheduler chooses it')),
      ('c', 'State the greatest number of processes that can be running at the same time on a processor with one core.', S(1, '1')))
    A(SP, 1920, '2023 C2 Q10', 'CPU scheduling was 27% in 2023: priorities, starvation and ageing are met in one queue',
      'An operating system always runs the process with the highest priority. A larger number means a higher priority. Process L has priority 2 and is ready to run. Every second, a new process with priority 5 arrives and needs 1 second of processor time.',
      ('a', 'Explain what happens to process L, and state the name of this problem.', S(2, 'there is always a process with a higher priority, so L never runs', 'starvation')),
      ('b', 'The operating system is changed so that the priority of a process goes up by 1 for every 10 seconds that it waits. When priorities are equal, the process that has waited longer runs. Calculate the longest time that L has to wait, and state the name of this method.', S(3, 'L reaches priority 5 after 3 increases', '30 seconds', 'ageing')),
      ('c', 'Explain why priorities are used at all, giving an example of a process that should have a high priority and one that should have a low priority.', S(3, 'some processes must respond quickly, while others can wait', 'high: for example moving the mouse pointer or playing sound', 'low: for example a backup or a virus scan')))
    poll = 1000 * 200; assert poll / 100_000_000 * 100 == 0.2 and 50 * 1000 / 100_000_000 * 100 == 0.05
    A(IN, 1850, '2019 C2 Q9', 'polling and interrupts compared with figures, and a case in which polling wins',
      'A processor carries out 100 million instructions each second. A device sends data about 50 times each second. With polling, the processor checks the device 1000 times each second, and each check takes 200 instructions. With interrupts, each interrupt takes 1000 instructions.',
      ('a', 'Calculate the percentage of the processor\'s time that is used by each method.', S(4, 'polling: 1000 x 200 = 200 000 instructions each second', '0.2%', 'interrupts: 50 x 1000 = 50 000 instructions each second', '0.05%')),
      ('b', 'State the longest time that the device may have to wait to be noticed when polling is used.', S(1, '1 millisecond')),
      ('c', 'A new device sends data 5000 times each second. Show by calculation that interrupts are no longer the better method, if the processor now checks the device 5000 times each second when polling is used.', S(2, '5000 interrupts would take 5 000 000 instructions, or 5% of the time', 'checking 5000 times each second would take only 5000 x 200 = 1 000 000 instructions, or 1%')))
    A(MM, 1950, '2026 C2 Q1', 'virtual memory was 24% in 2026: the mechanism is followed for one page, and then judged',
      'A laptop has 8 GB of RAM. A user has several large programs open at once, and the laptop has become very slow. The light that shows disk activity is always on.',
      ('a', 'Explain what is meant by virtual memory.', S(2, 'part of the secondary storage is used as if it were main memory', 'when main memory is full, so that more programs can be open')),
      ('b', 'A program needs a page that is not in RAM. Describe what the operating system does.', S(4, 'an interrupt (page fault) stops the program', 'a page in RAM that has not been used recently is chosen and, if it has been changed, is written to the disk', 'the page that is needed is copied from the disk into RAM', 'the page table is updated and the program goes on')),
      ('c', 'Explain why the laptop has become so slow, and state the name of this problem.', S(2, 'pages are moved between RAM and the disk most of the time, and the disk is far slower than RAM', 'disk thrashing')),
      ('d', 'Explain why replacing the hard disk with a solid state drive would help, but adding more RAM would help more.', S(2, 'pages would be moved more quickly, but still far more slowly than RAM is read', 'with more RAM, fewer pages would have to be moved at all')))
    A(MO, 1620, '2018 C2 Q10', 'a mode for each system; the word that decides it is in the description',
      'State whether each of the following should use batch processing, real time transaction processing or real time control. Give a reason for each.',
      ('a', 'Calculating the bank interest on 2 million accounts at the end of the month.', S(2, 'batch processing', 'there is a large amount of similar data and no input from users is needed')),
      ('b', 'Booking the last seat on a coach.', S(2, 'real time transaction processing', 'the file must be updated at once, before another customer can book the same seat')),
      ('c', 'Keeping a greenhouse at the correct temperature.', S(2, 'real time control', 'sensors are read all the time and the output changes what is measured')))
    A(PU, 1760, '2022 C2 Q9', 'the kernel beyond "between the hardware and the software", through one action by a user',
      'A user double clicks on the icon of a document. The word processor opens and shows the document.',
      ('a', 'Describe four tasks that the operating system carries out between the double click and the appearance of the document.', S(4, 'it handles the interrupt from the mouse', 'it finds the word processor and the document on the disk, using the directory', 'it allocates memory and loads the program and the file', 'it creates a process and schedules it to run', 'it checks that the user has permission to open the file', 'it uses a device driver to display the window on the screen')),
      ('b', 'Explain why programs ask the kernel to use the hardware and do not use it directly.', S(2, 'one program cannot interfere with the memory or the devices used by another', 'programmers do not need to write code for every model of printer or disk')))
    A(PU, 1780, '2021 C2 Q9', 'the interface judged by its users: a public machine, not a personal computer',
      'A rail company is designing the screens of a new ticket machine. It will be used by tourists, by people in a hurry and by people with disabilities.',
      ('a', 'Describe four features of the interface that would make it easy to use for these people. Explain how each would help.', S(4, 'a choice of languages, shown with flags or in each language, helps tourists', 'large buttons for the most popular tickets save time for people in a hurry', 'high contrast, large text or spoken instructions help people who cannot see well', 'controls that are low enough, or a screen that can be moved, help people who use a wheelchair', 'a button to go back or start again lets any user correct a mistake')),
      ('b', 'Explain why a command line interface would not be suitable.', S(1, 'users would have to know the commands, and most use the machine only once')),
      ('c', 'Suggest how the company could test the interface before it is used in stations.', S(1, 'watch people from each group trying to buy a ticket, and record their mistakes and the time taken')))
    A(PU, 1620, '2017 C2 Q8', 'files, folders and attributes, which the specification lists and the bank had left out',
      'An operating system stores information about every file, as well as its contents.',
      ('a', 'State three attributes of a file that an operating system stores.', S(3, 'its size', 'the date on which it was created or changed', 'who can read or change it (permissions)', 'whether it is hidden or read-only')),
      ('b', 'Explain two advantages of storing files in a hierarchy of folders.', S(2, 'related files are kept together, so they are easier to find', 'two files can have the same name if they are in different folders')))
    A(AP, 1770, '2019 C2 Q10', 'robots judged from two sides; the 2019 report says that lost jobs are an advantage to the employer',
      'A supermarket company plans to use robots to pack the orders that are placed on its website.',
      ('a', 'Explain how a robot differs from other automatic machinery, such as a conveyor belt.', S(2, 'a robot can be programmed again for a different task', 'it uses sensors to respond to what is around it')),
      ('b', 'Describe two advantages of the robots to the company and one disadvantage to the company.', S(3, 'they can work day and night without breaks', 'fewer staff are needed, so wages are lower', 'disadvantage: they are expensive to buy and to maintain, or an unusual item may be damaged')),
      ('c', 'Describe one effect on the staff.', S(1, 'some lose their jobs, or have to be trained for new work such as maintaining the robots')))
    A(AP, 1930, 'SAM C2 Q9', 'safety-critical software taken from the definition to a decision about redundancy',
      'A theme park is replacing the software that controls the brakes of a roller coaster. Three separate computers each work out when to brake. The brakes are used if at least two of the three computers agree.',
      ('a', 'Explain what is meant by safety-critical software, using this example.', S(2, 'software whose failure could injure or kill people', 'if the brakes were not used in time, the cars could crash')),
      ('b', 'Explain the advantage of using three computers and not one or two.', S(3, 'if one computer fails, the other two still agree, so the ride is safe', 'with one, a single fault is enough to cause an accident', 'with two that disagree, there is no way of knowing which is correct')),
      ('c', 'All three computers run the same program. Explain the weakness in this, and suggest a solution.', S(2, 'a mistake in the program would affect all three in the same way at the same time', 'have the programs written by different teams from the same specification')),
      ('d', 'State what the system should do if the electricity fails, giving a reason.', S(2, 'the brakes should close without power', 'so that the failure leaves the ride in a safe state')))
    A(SP, 1940, '2023 C2 Q10', 'a banded comparison of four methods for two very different computers',
      'A university has two computers. One is used by 200 students at the same time to write and run programs. The other runs long calculations for research, each of which takes several hours. The university must choose a method of scheduling for each.\nDiscuss the methods that could be used.' + ESS,
      scheme=essay(9, 'At least three methods are explained, their effect on response time and on throughput is considered, and a different justified choice is made for each computer.',
        'the scheduler decides which of the runnable processes uses the processor next', 'its aims are to keep the processor busy, to respond quickly and to be fair', 'with first come, first served, each process runs until it has finished', 'this is simple, but one long job delays every student behind it', 'with time slicing (round robin), each process has a short turn', 'time slicing gives every student a quick response, so it is suitable for the first computer', 'a change of process takes time, because the registers have to be stored and loaded', 'if the time slice is too short, much of the time is spent on these changes', 'running the shortest job first gives the lowest mean waiting time, but the length has to be known', 'long jobs can be starved if short ones keep arriving', 'priorities let urgent work go first, and ageing prevents starvation', 'the research computer gains little from quick changes, so long time slices or first come, first served would waste less time', 'processes that wait for input or output should give up the processor, so that it is not idle'))

def security(B):
    A = Set(B, 'Cyber security', 'setop2').add
    TM, PD, BK, EX, CR = 'Threats and malware', 'Protecting data', 'Backups', 'Extended answers', 'Cryptography'
    A(PD, 1820, '2021 C2 Q11', 'a firewall as a list of rules that is read from the top; the order of the rules is the trap',
      'A firewall uses the rules in Figure 1. It reads them from the top and uses the first rule that matches. Port 80 is used for web pages and port 22 is used to control a server from another computer.',
      ('a', 'State whether each packet is allowed or blocked, and the rule that decides: (i) from 10.0.0.5 to port 22, (ii) from 81.2.3.4 to port 80, (iii) from 81.2.3.4 to port 22.', S(3, '(i) allowed by rule 1', '(ii) allowed by rule 2', '(iii) blocked by rule 3')),
      ('b', 'A technician moves rule 3 to the top. Explain the effect.', S(2, 'every packet matches this rule first, so everything is blocked', 'including the web pages for customers')),
      ('c', 'Explain why the firewall would not stop a member of staff from opening a virus that arrives as an email attachment.', S(2, 'the email is allowed traffic, so its packets match a rule that lets them in', 'a firewall of this kind looks at addresses and ports, not at the contents of a file')), diagram=table(['Rule', 'Source', 'Port', 'Action'], [[1, '10.0.0.5', 22, 'allow'], [2, 'any', 80, 'allow'], [3, 'any', 'any', 'block']], 'Figure 1'))
    A(TM, 1930, '2023 C2 Q11', 'evidence to be read: a log from which an attack has to be recognised, explained and limited',
      'Figure 1 shows part of the log of a company\'s server. Jo Reed works from 9 am to 5 pm in Cardiff.',
      ('a', 'Explain how the log shows that an attacker has probably got into Jo\'s account. Refer to three pieces of evidence.', S(3, 'there were 212 failed attempts in five minutes, which is too many for a person to type', 'the login was at 02:19, when Jo does not work', 'it came from another country and was followed by a very large copy of files')),
      ('b', 'State the type of attack that was probably used to find the password.', S(1, 'a brute force attack (accept dictionary attack)')),
      ('c', 'Describe three measures that would have prevented or limited this attack.', S(3, 'lock the account after a few failed attempts', 'two-factor authentication, so that the password alone is not enough', 'access rights, so that Jo\'s account cannot read every customer file', 'an automatic warning when logins are at unusual times or from unusual places')),
      ('d', 'State two things that the company must do now, other than changing the password.', S(2, 'find out which data was copied and tell the regulator and the customers', 'check the server for malware or new accounts that the attacker has left')), diagram=table(['Time', 'User', 'Event', 'Location'], [['02:14 to 02:19', 'jreed', '212 failed logins', 'Brazil'], ['02:19', 'jreed', 'login accepted', 'Brazil'], ['02:21 to 02:58', 'jreed', '9 GB of customer files copied', 'Brazil'], ['09:02', 'jreed', 'login accepted', 'Cardiff']], 'Figure 1'))
    h = 0; tot = 1
    while tot < 1000: h += 1; tot *= 3
    assert h == 7 and 3 ** 5 == 243
    A(TM, 1780, '2017 C2 Q11', 'virus and worm told apart, and the speed of a worm calculated',
      'A worm gets into one computer in a company with 1000 computers. Every hour, each infected computer infects two more. No computer is infected twice.',
      ('a', 'Explain the difference between a worm and a virus.', S(2, 'a virus is attached to a file and spreads when a user opens or copies it', 'a worm is a program of its own that spreads across a network without any action by a user')),
      ('b', 'Calculate the number of infected computers after 5 hours, and the number of whole hours until all 1000 could be infected.', S(3, 'the number is multiplied by 3 every hour', '3^5 = 243', '7 hours')),
      ('c', 'Explain two actions that would slow the worm down.', S(2, 'disconnect infected computers, or divide the network with firewalls, so that it cannot reach the others', 'install updates that remove the weakness that the worm uses')))
    A(BK, 1610, '2022 C2 Q11', 'the three choices in any backup plan: what, when and where',
      'A photographer keeps 2 TB of pictures on one computer.',
      ('a', 'Explain why a second copy on another disk in the same computer is not a good backup.', S(1, 'a fire, a theft or a virus could destroy both copies at the same time')),
      ('b', 'Suggest a better plan. Include where the copies are kept and how often they are made.', S(3, 'copy new pictures every day or after each job', 'to an external disk that is not left connected', 'and keep another copy in a different building or in cloud storage')),
      ('c', 'State how the photographer could be sure that the backup works.', S(1, 'try to restore some of the pictures from it regularly')))
    A(BK, 1780, '2022 C2 Q11', 'archiving and backup confused in most answers; the test is what happens to the original',
      'A college stores the records of its students. Records of students who left more than two years ago are hardly ever used.',
      ('a', 'Explain the difference between a backup and an archive.', S(2, 'a backup is a second copy that is used if the original is lost or damaged', 'an archive holds data that is no longer in regular use, which is moved out of the main system')),
      ('b', 'Explain two advantages to the college of archiving the old records.', S(2, 'the main files are smaller, so searches and backups are faster', 'the archive can be kept on cheaper storage')),
      ('c', 'A transaction log is kept as well as a nightly backup. The server fails at 3 pm. Describe how the data is recovered.', S(3, 'the backup from the night before is restored', 'the changes that were made since then are read from the log', 'and carried out again in order, so that the data is as it was at 3 pm')))
    A(BK, 1640, '2019 C2 Q11', 'generations of a file, with the recovery that they allow',
      'A company updates its payroll master file every Friday. It keeps the last three versions: grandfather, father and son.',
      ('a', 'State which version is the newest.', S(1, 'son')),
      ('b', 'The son is found to be damaged. Describe how it can be made again.', S(2, 'use the father', 'and run the update again with the transaction file from that week')),
      ('c', 'Explain why the three versions should not all be kept in the same room.', S(1, 'a fire or a flood could destroy all of them')))
    A(CR, 1930, '2024 C2 Q11', 'symmetric and asymmetric used together, which is how real systems answer "compare them"',
      'A design company sends a 4 GB file to a client. The software creates a new symmetric key, encrypts the file with it, encrypts the symmetric key with the client\'s public key, and sends both.',
      ('a', 'Explain why the file is not simply encrypted with the client\'s public key.', S(2, 'asymmetric encryption is far slower than symmetric encryption', 'so it would take too long for 4 GB')),
      ('b', 'Explain why the symmetric key is encrypted before it is sent.', S(2, 'anyone who read the key on the way could decrypt the file', 'after it has been encrypted with the public key, only the client\'s private key can recover it')),
      ('c', 'Describe what the client\'s software does when the message arrives.', S(2, 'it decrypts the symmetric key with the client\'s private key', 'it decrypts the file with the symmetric key')),
      ('d', 'The company says that the client can now be sure who sent the file. State whether this is true, giving a reason.', S(2, 'it is not true', 'anyone can use the public key, so the message would also have to be signed with the company\'s private key')))
    A(EX, 1960, '2024 C2 Q12', 'a banded answer in which people matter as much as technology, as the 2019 report asks',
      'An exam board sends question papers to 3000 schools as encrypted files, one week before each exam. Last year, one paper appeared on social media two days before the exam.\nDiscuss how the leak could have happened and how the exam board should prevent another one.' + ESS,
      scheme=essay(10, 'Technical and human causes are considered, measures are matched to causes, and the limits and the cost of the measures are recognised.',
        'encryption protects a file while it is being sent, but not after it has been opened', 'a member of staff at a school may have opened the paper and shared a photograph', 'a password may have been guessed, shared or written down', 'a phishing email could have been used to get a login from a school', 'someone at the exam board or at the printer may have taken a copy', 'malware on a school computer could copy a file when it is opened', 'the key could be released to schools only an hour before the exam, so that an early copy is useless', 'a different hidden mark in each school\'s copy would show where a leak came from', 'two-factor authentication and separate accounts for each person make logins safer', 'access rights should limit the number of people who can see a paper before the exam', 'an audit log shows who opened each file and when', 'clear procedures, training and penalties for staff are as important as technology', 'a reserve paper lets the exam go ahead after a leak', 'if a file or the internet fails on the day, schools need another way to receive the paper'))

def hardware(B):
    A = Set(B, 'Computer architecture', 'artop2').add
    HS, PF, PP = 'Hardware and storage', 'Processor and fetch-execute', 'Parallel processing'
    A(HS, 1760, '2026 C2 Q1', 'magnetic, solid state, tape and cloud matched to needs with a calculation in the middle',
      'A television company stores 600 TB of finished programmes that are watched very rarely. It can use hard disks at £15 per TB or magnetic tapes at £4 per TB. A tape drive costs £3000.',
      ('a', 'Calculate the cost of storing the programmes with each method.', S(3, 'hard disks: 600 x 15 = £9000', 'tapes: 600 x 4 = £2400', '£5400 with the drive')),
      ('b', 'Explain why tape is suitable for this data but would not be suitable for the company\'s customer database.', S(2, 'the programmes are rarely needed, and are read from beginning to end', 'tape gives serial access, so it would take far too long to find single customer records')),
      ('c', 'State one advantage of tapes on a shelf over disks that are always connected.', S(1, 'they cannot be reached by malware or a hacker, or they use no electricity')))
    A(HS, 1740, '2021 C2 Q1', 'fragmentation explained by following one file; it is in the specification and rarely practised',
      'The blocks of a hard disk are numbered from 1 to 12. File A is in blocks 1 to 4, file B in blocks 5 to 7 and file C in blocks 8 to 10. File B is deleted, and file D, which needs 5 blocks, is saved.',
      ('a', 'State the blocks in which file D is stored, and explain why it is fragmented.', S(2, '5, 6, 7, 11 and 12', 'there is no free space of 5 blocks together, so it is split into two parts')),
      ('b', 'Explain why it takes longer to read file D than a file of the same size that is in one piece.', S(2, 'the read head has to move to a different part of the disk', 'and wait for the disk to turn to the next part')),
      ('c', 'Explain why a solid state drive should not be defragmented.', S(2, 'it has no moving parts, so all of the blocks can be read equally quickly', 'and extra writing wears out the memory cells')))
    A(PF, 1650, '2024 C2 Q1', 'registers and buses named from what they are doing at one moment',
      'State the register or the bus that is described in each case.',
      ('a', 'It holds the address of the next instruction.', S(1, 'program counter (PC)')),
      ('b', 'It holds the instruction that is being decoded.', S(1, 'current instruction register (CIR)')),
      ('c', 'It carries an address from the processor to main memory, in one direction only.', S(1, 'address bus')),
      ('d', 'It holds data that has just been read from main memory, or that is about to be written.', S(1, 'memory data register (MDR)')),
      ('e', 'It carries signals such as read and write.', S(1, 'control bus')))
    A(PF, 1780, '2019 C2 Q1', 'a jump instruction: why the usual cycle has to be broken, and what is wasted',
      'The program counter (PC) of a processor holds 0050. The instruction at address 0050 is JMP 0072, which means that the next instruction to be carried out is at address 0072. Each instruction takes up one address.',
      ('a', 'Describe how this instruction is fetched.', S(4, 'the contents of the PC, 0050, are copied to the MAR and sent on the address bus', 'a read signal is sent on the control bus', 'the instruction is returned on the data bus to the MDR', 'it is copied to the CIR, and the PC is increased to 0051')),
      ('b', 'State what happens when the instruction is carried out, and give the value of the PC at the end.', S(2, 'the address in the instruction is copied into the PC', '0072')),
      ('c', 'State one construct in a high-level language that is translated into jump instructions.', S(1, 'a loop or a selection')))
    A(PP, 1930, '2018 C2 Q5', 'why weather forecasting suits many processors, and what stops it from being perfectly parallel',
      'A weather forecast divides the country into 10 000 squares. The weather is calculated in steps of ten minutes of forecast time. In each step, every square needs the results of the step before for itself and for the squares next to it.',
      ('a', 'Explain why the squares can be shared between processors within one step, but the steps cannot be carried out at the same time.', S(2, 'the squares in one step use only results that are already known, so they do not depend on each other', 'each step needs the results of the step before')),
      ('b', 'There are 100 processors, and each is given a block of 10 by 10 squares. Explain why processors must send data to each other after each step.', S(2, 'squares at the edge of a block have neighbours in another block', 'so their results are held by another processor')),
      ('c', 'Each block has 36 squares on its edge. A programmer suggests using 10 000 processors, with one square each. Explain why the forecast would probably not be 100 times faster than with 100 processors.', S(3, 'every square would then be on an edge, so all of the results would have to be sent', 'sending data takes far longer than one calculation', 'and every processor must wait for the slowest one before the next step')),
      ('d', 'State why the forecast must be calculated quickly.', S(1, 'a forecast that is finished after the weather has happened is of no use')))
    assert 100 - 64 == 36
    A(PF, 1940, '2024 C2 Q2', 'a banded choice of processor and memory for two products with opposite needs',
      'A company is designing two products: a smart doorbell with a camera, which runs from a battery, and a computer for editing films.\nDiscuss the processor, memory and storage that would be suitable for each product.' + ESS,
      scheme=essay(9, 'Processor, memory and storage are dealt with for both products, with reasons that use power, cost and the type of work.',
        'the doorbell has to run for months on a battery, so low power matters more than speed', 'a slow clock speed uses less power and produces less heat', 'the doorbell runs one fixed program, so a small embedded processor is enough', 'its program can be held in ROM or flash memory, which keeps its contents when the battery is changed', 'a small amount of RAM can hold the picture while it is being sent', 'the pictures can be stored in the cloud, so little storage is needed', 'the processor can sleep until a sensor causes an interrupt', 'film editing works on many frames that do not depend on each other, so many cores can be used', 'a graphics processor carries out the same operation on many pixels at once', 'a large cache reduces the time spent waiting for main memory', 'film files are very large, so a lot of RAM is needed to avoid the use of virtual memory', 'a solid state drive reads large files quickly, and hard disks give cheap storage for finished films', 'a part of the editing that must be done in serial limits the gain from more cores'))
