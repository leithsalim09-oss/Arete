"""The five February topics that were light on A*, filled on 26 December 2026. Ranks follow the examiner reports: what
scores below 35% (double booking, random access files, scheduling, partitioning, virtual memory, TCP/IP, multiplexers,
symmetric against asymmetric) or is a full algorithm or a banded essay is A*. Every schedule, sum, key, query and
algorithm is worked out or run here."""
import math
import pseudo
from core import svg_tables
from more import S, Set, essay, SYN
from t_sql2 import D, model as sql

def out(lines, env=None, inputs=None): return [t[0] if len(t) == 1 else t for t in pseudo.run(lines, env, inputs)['OUT']]
def model(lines, more=''): return 'Model answer (run on test data):\n' + '\n'.join(lines) + '\nAlternative solutions are acceptable if correct.' + more
def sp(n): return format(n, ',').replace(',', ' ')
def table(head, rows, cap=''): return svg_tables([(cap, head, [[str(c) for c in r] for r in rows])])

def register(B):
    databases(B); hashing(B); security(B); systems(B); networks(B)

def databases(B):
    A = Set(B, 'Databases and SQL', 'dbtop').add
    FO, DC, SQ, JN, IU, ER = 'File organisation', 'Database concepts', 'SELECT queries', 'Sub queries and joins', 'INSERT and UPDATE', 'ER diagrams and normalisation'
    FIGS = '\nThe data in the tables is shown in Figure 1.'

    up = ['set i = 0', 'for j = 0 to t - 1', '    while (i < m - 1 AND mKey[i] < tKey[j])', '        set i = i + 1', '    end while', '    if (mKey[i] = tKey[j]) then', '        set balance[i] = balance[i] - paid[j]', '    else', '        output "No such account" , tKey[j]', '    end if', 'next j']
    e = {'m': 5, 't': 6, 'mKey': [104, 118, 131, 150, 177], 'balance': [60, 25, 90, 40, 75], 'tKey': [104, 131, 131, 140, 177, 180], 'paid': [20, 30, 10, 15, 75, 5]}
    r = pseudo.run(up, e); assert e['balance'] == [40, 25, 50, 40, 0] and r['OUT'] == [('No such account', 140), ('No such account', 180)]
    A(FO, 1970, '2020 C2 Q9', 'the specification asks for sequential update algorithms to be designed; the papers have only asked for them to be described, and a full algorithm is A*',
      'A water company updates its customer accounts once a week. The master file holds one record for each customer and the transaction file holds one record for each payment. Both files are sorted by account number.\nThe files have been read into arrays. The m master records are held in mKey (account number) and balance (the amount owed). The t transaction records are held in tKey (account number) and paid (the amount paid). A customer may have made no payments, one payment or several payments. Some account numbers in the transaction file may be wrong.\nWrite an algorithm, in pseudo-code, that updates the balances and outputs a message for each payment that has no matching account. Each array should be read only once, from start to finish.',
      scheme=S(8, 'use a separate index for each file, both starting at 0', 'loop until every transaction has been processed', 'move on through the master records while the master key is less than the transaction key', 'stop before going past the last master record', 'compare the two keys for equality', 'take the payment from the balance of the matching record', 'move to the next transaction without moving the master index, so that several payments to one account are all used', 'output a message when the keys do not match', '!An algorithm that searches the master file from the start for every payment can score a maximum of 5 marks.'),
      expl=model(up, '\nThe master index never goes back. That is only possible because both files are in the same order.'))

    recs, per, ent = 90000, 30, 100; blocks = recs // per; low = blocks // ent; assert (blocks, low) == (3000, 30)
    A(FO, 1950, 'SAM C2 Q4', 'multi-level indexes are on the specification and the 2018 report says they are poorly understood; the reason for a second level has to be proved with numbers',
      'A driving licence office has an indexed sequential file of 90 000 records. A block of the disk can hold 30 records or 100 index entries. The index has one entry for each block of records, and is itself stored on the disk. The index is searched one block at a time, from its first block.',
      ('a', 'Calculate the number of blocks of records and the number of blocks in the index.', S(2, '90 000 / 30 = 3 000 blocks of records', '3 000 / 100 = 30 blocks of index')),
      ('b', 'Calculate the average number of index blocks that must be read to find an entry.', S(1, 'about 15 (accept 15.5)')),
      ('c', 'A second level of index is added, with one entry for each block of the first index. It is small enough to be kept in main memory. Calculate the number of blocks that must now be read from the disk to find a record. Explain your answer.', S(3, 'the index in main memory shows which one of the 30 index blocks to read, so 1 index block is read', 'that index block shows which block of records to read, so 1 more block is read', '2 blocks in total')),
      ('d', 'A new record belongs in a block that is already full. Describe how the record is stored, and one effect that this has when it happens many times.', S(3, 'the record is put in an overflow area', 'with a pointer to it from the block in which it belongs', 'more records need an extra read from the overflow area, so access becomes slower until the file is reorganised')))

    d = D(('MEMBER', [('MemberID', 'TEXT'), ('MemberName', 'TEXT')], [('M1', 'Ada Bright'), ('M2', 'Sol Reyes'), ('M3', 'Kim Doyle'), ('M4', 'Wes Hart')]),
          ('BOOKING', [('BookingNo', 'INT'), ('MemberID', 'TEXT'), ('ClassName', 'TEXT')], [(1, 'M1', 'Yoga'), (2, 'M2', 'Yoga'), (3, 'M2', 'Boxing'), (4, 'M3', 'Boxing'), (5, 'M4', 'Yoga'), (6, 'M4', 'Spin')]))
    bad = "SELECT MemberName FROM MEMBER WHERE MemberID IN (SELECT MemberID FROM BOOKING WHERE ClassName = 'Yoga' AND ClassName <> 'Boxing')"
    good = "SELECT MemberName FROM MEMBER WHERE MemberID IN (SELECT MemberID FROM BOOKING WHERE ClassName = 'Yoga') AND MemberID NOT IN (SELECT MemberID FROM BOOKING WHERE ClassName = 'Boxing')"
    assert d.out(bad) == 'Ada Bright; Sol Reyes; Wes Hart' and d.out(good) == 'Ada Bright; Wes Hart'
    A(JN, 1990, '2021 C2 Q4', 'a condition about two different records of the same person; one test on each record can never answer it, and the wrong command looks right',
      'A gym stores its members and their class bookings in two tables:\n' + d.schema() + FIGS + '\nThe manager wants the MemberName of every member who has booked Yoga but has not booked Boxing. A trainee writes this command:\n' + bad,
      ('a', 'State the output of the trainee\'s command.', S(1, 'Ada Bright, Sol Reyes and Wes Hart')),
      ('b', 'Explain why the condition on Boxing has no effect.', S(2, 'the conditions are tested on one booking record at a time', 'a record with the class Yoga can never have the class Boxing, so the second condition is always true for it')),
      ('c', 'Write the correct command.', S(4, 'SELECT MemberName FROM MEMBER', "WHERE MemberID IN (SELECT MemberID FROM BOOKING WHERE ClassName = 'Yoga')", 'AND MemberID NOT IN', "(SELECT MemberID FROM BOOKING WHERE ClassName = 'Boxing')", sql(good, d.out(good)))), diagram=d.fig())

    d = D(('ENGINEER', [('EngineerID', 'TEXT'), ('Surname', 'TEXT'), ('Region', 'TEXT')], [('E1', 'Mbeki', 'North'), ('E2', 'Larsen', 'South'), ('E3', 'Quinn', 'North'), ('E4', 'Osei', 'North')]),
          ('REPAIR', [('RepairNo', 'INT'), ('EngineerID', 'TEXT'), ('Hours', 'INT')], [(71, 'E1', 3), (72, 'E2', 5), (73, 'E1', 2), (74, 'E3', 4), (75, 'E2', 1), (76, 'E1', 6)]))
    g1 = 'SELECT EngineerID, SUM(Hours) FROM REPAIR GROUP BY EngineerID'
    g2 = "SELECT EngineerID, COUNT(RepairNo) FROM REPAIR WHERE EngineerID IN (SELECT EngineerID FROM ENGINEER WHERE Region = 'North') GROUP BY EngineerID"
    n1 = "SELECT Surname FROM ENGINEER WHERE EngineerID NOT IN (SELECT EngineerID FROM REPAIR)"
    assert d.out(g1) == 'E1, 11; E2, 6; E3, 4' and d.out(g2) == 'E1, 3; E3, 1' and d.out(n1) == 'Osei'
    A(SQ, 1950, '2023 C2 Q7', 'GROUP BY and a sub query in one command, with the clauses in the right order; each is on the specification list but they are never seen together',
      'A lift company records its engineers and their repairs in two tables:\n' + d.schema() + FIGS,
      ('a', 'State the output of this command: ' + g1, S(2, 'one row each for E1, E2 and E3', 'totals of 11, 6 and 4 hours', '!Accept the rows in any order.')),
      ('b', 'Write an SQL command to output the EngineerID and the number of repairs carried out by each engineer who works in the North region.', S(4, 'SELECT EngineerID, COUNT(RepairNo) FROM REPAIR', 'WHERE EngineerID IN (sub query) before GROUP BY', "(SELECT EngineerID FROM ENGINEER WHERE Region = 'North')", 'GROUP BY EngineerID at the end', '!Accept COUNT(*). Accept a join of the two tables on EngineerID.', sql(g2, d.out(g2)))),
      ('c', 'Osei works in the North region but does not appear in the output of the command in part (b). Explain why.', S(1, 'Osei has no records in REPAIR, so there is nothing to group or count')), diagram=d.fig())

    d = D(('TENANT', [('TenantID', 'TEXT'), ('TenantName', 'TEXT'), ('KeyWorker', 'TEXT')], [('T1', 'R Vale', 'Y'), ('T2', 'S Moss', 'N'), ('T3', 'J Finch', 'Y')]),
          ('FLAT', [('FlatNo', 'INT'), ('TenantID', 'TEXT'), ('Rent', 'NUM')], [(1, 'T2', 700.0), (2, 'T1', 650.0), (3, 'T3', 800.0), (4, 'T2', 500.0)]))
    f1 = d.fig(); sch = d.schema()
    u = "UPDATE FLAT SET Rent = Rent - 50 WHERE TenantID IN (SELECT TenantID FROM TENANT WHERE KeyWorker = 'Y') AND Rent > 700"
    d.run(u); after = d.out('SELECT FlatNo, Rent FROM FLAT', '1, 700.00; 2, 650.00; 3, 750.00; 4, 500.00'); d.run(u); again = d.out('SELECT FlatNo, Rent FROM FLAT')
    assert '3, 700.00' in again
    A(IU, 1930, '2023 C2 Q7', 'the one mark UPDATE of 2023 with its condition in another table, and the effect of running it twice',
      'A housing trust stores its tenants and flats in two tables:\n' + sch + FIGS + '\nThe rent of a flat is to be cut by £50 if the tenant is a key worker and the rent is more than £700.',
      ('a', 'Write a single SQL command to make this change.', S(4, 'UPDATE FLAT', 'SET Rent = Rent - 50', "WHERE TenantID IN (SELECT TenantID FROM TENANT WHERE KeyWorker = 'Y')", 'AND Rent > 700', sql(u))),
      ('b', 'State the FlatNo and new Rent of every flat that is changed.', S(1, 'only flat 3, which is now £750.00')),
      ('c', 'A member of staff is not sure that the command has worked and runs it again. State the effect on the data, and describe how the database could be designed so that this mistake could be found.', S(3, 'the rent of flat 3 is cut again, to £700.00', 'a log (or a table of rent changes) records each change, with the date and the user', 'so the second change can be seen and reversed')), diagram=f1)

    fig = table(['OrderNo', 'Date', 'FloristID', 'FloristName', 'FlowerCode', 'FlowerName', 'PricePerStem', 'Stems'], [['811', '04/01/27', 'F3', 'Petal & Co', 'RO1, TU2', 'Rose, Tulip', '0.90, 0.35', '50, 200'], ['812', '04/01/27', 'F7', 'Wild Stem', 'TU2', 'Tulip', '0.35', '80'], ['813', '05/01/27', 'F3', 'Petal & Co', 'LI5, RO1', 'Lily, Rose', '1.20, 0.90', '30, 40']])
    A(ER, 1980, '2020 C2 Q2', 'the whole route from an unnormalised form to third normal form, with a reason at each stage; the papers ask only for the last step and it scores under half',
      'A flower wholesaler records its orders as shown in Figure 1. The data has not been normalised.',
      ('a', 'Explain why the data is not in first normal form and describe how it would be put into first normal form.', S(3, 'FlowerCode, FlowerName, PricePerStem and Stems hold more than one value in a field (repeating groups)', 'there should be a separate record for each flower on an order', 'the primary key becomes OrderNo and FlowerCode together')),
      ('b', 'Explain why the first normal form version is not in second normal form.', S(2, 'some fields depend on only part of the key', 'for example FlowerName and PricePerStem depend only on FlowerCode, or Date and FloristID depend only on OrderNo')),
      ('c', 'Give the data in third normal form, showing the primary key [P] and any foreign keys [F] of each table.', S(5, 'FLORIST (FloristID [P], FloristName)', 'ORDER (OrderNo [P], Date, FloristID [F])', 'FLOWER (FlowerCode [P], FlowerName, PricePerStem)', 'ORDERLINE with the primary key OrderNo and FlowerCode together', 'ORDERLINE also holds Stems, with OrderNo [F] and FlowerCode [F]')),
      ('d', 'The wholesaler changes the price of a rose. Explain a problem that this causes for old orders and how the design could be changed to avoid it.', S(2, 'the cost of an old order, worked out from FLOWER, would use the new price', 'store the price paid in ORDERLINE when the order is made')), diagram=fig)

    A(ER, 1940, '2021 C2 Q2', 'two many-to-many links, each with its own data, hidden in plain sentences; ER and 3NF design scores 48% even with none',
      'A company produces many podcasts. Each podcast has many episodes, and each episode belongs to one podcast. Guests appear on episodes. A guest can appear on many episodes and an episode can have several guests; the guest is paid a different fee each time. Businesses sponsor episodes. A business can sponsor many episodes, and an episode can have several sponsors, each of whom has an advert of a different length in seconds.',
      ('a', 'Draw an entity relationship diagram, in third normal form, for this scenario.', S(4, 'PODCAST to EPISODE is one-to-many', 'GUEST and EPISODE are joined through a link entity (such as APPEARANCE)', 'BUSINESS and EPISODE are joined through a second link entity (such as SPONSORSHIP)', 'the many end is on the link entity in all four of those relationships')),
      ('b', 'Design a database structure in third normal form, clearly indicating the primary key [P] and the foreign keys [F] in each table.', S(6, 'PODCAST, EPISODE, GUEST and BUSINESS each have a suitable primary key', 'EPISODE (EpisodeID [P], Title, Date, PodcastID [F])', 'APPEARANCE has EpisodeID [F] and GuestID [F]', 'Fee is in APPEARANCE and not in GUEST or EPISODE', 'SPONSORSHIP has EpisodeID [F] and BusinessID [F]', 'the length of the advert is in SPONSORSHIP', '!The link tables may use the two foreign keys together as the primary key, or a separate ID.')),
      expl='Test for a link entity: "a different fee each time" means that the fee belongs to the pairing, not to the guest or the episode.')

    A(DC, 1950, '2020 C2 Q1', 'measures against double booking scored 17%, the lowest item in the reports; here the hold and its time limit have to be followed minute by minute',
      'An escape room company takes bookings on its website. When a customer selects a room and a time, the system makes a provisional booking, which lasts for 10 minutes. The customer must pay within that time. The events for one room and time are shown in Figure 1.',
      ('a', 'State what the system should show to Priya at 14:06 and at 14:13. Give a reason for each.', S(4, '14:06: not available', 'Lee has a provisional booking until 14:12', '14:13: available', 'Lee did not pay in time, so the provisional booking has been removed')),
      ('b', 'State what should happen at 14:15, giving a reason.', S(2, 'Lee\'s payment is refused (or not taken) and he is told that the booking has expired', 'Priya now holds the provisional booking')),
      ('c', 'Explain why a provisional booking is better than checking that the room is free only when the customer pays.', S(2, 'two customers could both fill in the form for the same room', 'and one of them would find out only after entering all of the details, or both could be charged')),
      ('d', 'Describe how the design of the BOOKING table could make a double booking impossible, even if there is an error in the program.', S(2, 'make the room, date and time together the primary key (or a unique field combination)', 'so the DBMS rejects a second record with the same three values')),
      diagram=table(['Time', 'Event'], [['14:02', 'Lee selects the room'], ['14:06', 'Priya looks for the same room and time'], ['14:13', 'Priya looks again and selects the room'], ['14:15', 'Lee enters card details and presses Pay']]))

    A(DC, 1920, '2023 C2 Q3', 'data independence was the part of the 2023 question that candidates did not know; it has to be explained through a change that breaks programs',
      'A college has separate programs for exams, timetables and fees. Each program reads the same file of student records directly. A field for the student\'s preferred name is added to the middle of each record. The next day all three programs give incorrect results.',
      ('a', 'Explain why the programs stopped working although none of them was changed.', S(2, 'the layout of the record is written into each program', 'so after the new field, data is read from the wrong position in the record')),
      ('b', 'Explain what is meant by data independence, and how a database management system (DBMS) would have prevented this problem.', S(3, 'the structure of the data can be changed without changing the programs that use it', 'programs ask the DBMS for fields by name', 'the DBMS uses its data dictionary to find where and how each field is stored')),
      ('c', 'The DBMS gives each group of staff a different view of the data. Using this college as an example, explain two advantages of doing this.', S(4, 'security or privacy', 'for example, exams staff cannot see which students owe fees', 'simplicity', 'for example, timetable staff see only the fields that they need, so there is less to search and less risk of a mistake', '!One mark for each advantage and one for each example that fits the college.')))

    A(DC, 1910, 'SAM C2 Q8', 'the specimen asks only for the meaning of a distributed database; this asks what goes wrong when the link does',
      'A vet business has 40 surgeries. Each surgery keeps the records of its own animals on a local server. The 40 servers are linked and behave as a single distributed database. About 95% of searches are for animals registered at the same surgery.',
      ('a', 'Explain two benefits of storing the data in this way, rather than on one central server. You should refer to the figure of 95%.', S(4, 'most searches are faster', 'because 95% of them do not need to be sent over the network', 'one failure does not stop the whole business', 'because each surgery can go on using its own records if the network or another server fails')),
      ('b', 'An animal is taken to a different surgery in an emergency, but the link to its usual surgery has failed. State the effect of this, and suggest a change to the way in which the data is stored that would help.', S(2, 'the animal\'s record cannot be read', 'keep a copy (replica) of the records on a second server')),
      ('c', 'Explain a problem that this change could cause, and how it could be dealt with.', S(3, 'one copy may be changed while the link is down', 'so the two copies are inconsistent', 'changes are saved with a time, and applied to the other copy when the link is restored')))

    n = 2000000; assert 2 ** 20 < n < 2 ** 21
    A(DC, 1910, '2023 C2 Q5', 'indexes are on the specification but only their definition is ever asked; this weighs what they cost against what they save',
      'An estate agency has a table called PROPERTY with 2 000 000 records. The primary key is PropertyID. Staff often search for all of the properties with a particular postcode.',
      ('a', 'Explain why a search on postcode is slow when there is no index on the Postcode field.', S(1, 'the records are not in order of postcode, so every record must be read')),
      ('b', 'An index on Postcode is created. The index is kept in order and is searched with a binary search. Calculate the greatest number of index entries that would be examined to find a postcode.', S(2, '2^20 = 1 048 576 is too small and 2^21 = 2 097 152 is large enough', 'so 21 entries')),
      ('c', 'A manager suggests creating an index on every field in the table. Discuss this suggestion.', S(5, 'searches and sorting on any field would be faster', 'each index takes up extra storage', 'every time that a record is added or deleted, all of the indexes must be changed', 'so adding and changing data becomes slower', 'fields that are never searched gain nothing from an index', 'a reasoned conclusion, for example to index only the fields that are searched often, such as postcode and price')))

    A('Big Data and analytics', 1950, '2020 C2 Q12', 'a banded discussion; the reports say candidates define Big Data but do not weigh its use',
      'A national health service holds the medical records of 60 million people. It plans to store them in a data warehouse and to use data mining and predictive analytics on them.\nDiscuss the possible benefits of this plan and the problems that it may cause.' + SYN,
      scheme=essay(9, 'Both sides are linked to medical records, and there is a justified conclusion.',
        'the data is Big Data: the volume is very large, it comes in many forms (numbers, notes, scans) and it arrives quickly', 'a data warehouse brings together current and past data from many hospitals in one form, ready to be analysed', 'data mining finds patterns that nobody has looked for, such as a link between a medicine and a later illness', 'predictive analytics uses past data to forecast, such as who is likely to develop diabetes, or how many beds will be needed', 'earlier treatment and better planning save lives and money', 'patterns may be coincidence, so they must be tested by experts before they are used', 'incomplete or wrong data gives wrong predictions, and groups who rarely see a doctor are not represented', 'patients may not have agreed to this use; data protection law limits how personal data can be used', 'names can be removed, but people may still be recognised from other details', 'one large store is an attractive target for attackers, so encryption, access levels and audit logs are needed', 'very large storage and parallel processing are needed, which are expensive', 'data could be sold or shared with insurers, which would damage trust'))

    fields = [('MemberNo', 6), ('Surname', 20), ('Postcode', 8), ('DateJoined', 8), ('Balance', 4), ('Active', 1)]
    rec = sum(k for _, k in fields); assert rec == 47; pb = 512 // rec; nb = math.ceil(14500 / pb); assert pb == 10 and nb == 1450
    A(FO, 1870, '2019 C2 Q8', 'the specification asks for files and records to be designed; the records that do not fill a block are the step that is missed',
      'A cycling club is designing a file of fixed length records for its 14 500 members. The fields are shown in Figure 1. The disk reads and writes blocks of 512 bytes. A record must not be split between two blocks.',
      ('a', 'Suggest a suitable data type for MemberNo, Balance and Active.', S(3, 'MemberNo: string (character), because values such as 004127 start with zeros, or integer', 'Balance: real', 'Active: Boolean')),
      ('b', 'Calculate the length of one record and the number of records in each block.', S(2, '6 + 20 + 8 + 8 + 4 + 1 = 47 bytes', '512 / 47 = 10.9, so 10 whole records')),
      ('c', 'Calculate the number of blocks needed for the file and the number of bytes that are not used in each full block.', S(2, '14 500 / 10 = 1 450 blocks', '512 - 470 = 42 bytes')),
      ('d', 'Explain one advantage and one disadvantage of using a fixed length of 20 bytes for Surname.', S(2, 'advantage: the position of any record or field can be calculated, so it can be found and changed quickly', 'disadvantage: space is wasted for short names, or a name longer than 20 characters is cut short')),
      diagram=table(['Field', 'Bytes'], fields))

def hashing(B):
    A = Set(B, 'Hash tables', 'hatop').add
    HC, HK = 'Hashing and collisions', 'Hashing calculations'
    dele = ['input key', 'set pos = key MOD size', 'set count = 0', 'while (count < size AND table[pos] <> 0 AND table[pos] <> key)', '    set pos = (pos + 1) MOD size', '    set count = count + 1', 'end while', 'if (table[pos] = key) then', '    set table[pos] = -1', '    output "Deleted"', 'else', '    output "Not found"', 'end if']
    def go(t, k): r = out(dele, {'table': t, 'size': len(t)}, [k]); return r[0]
    t = [14, 0, 9, 16, 23, 0, 6]; assert go(t, 23) == 'Deleted' and t == [14, 0, 9, 16, -1, 0, 6]
    assert go([14, 0, -1, 16, 23, 0, 6], 23) == 'Deleted' and go([7, 8, 9], 5) == 'Not found' and go([14, 0, 9, 16, 23, 0, 6], 5) == 'Not found'
    A(HC, 1960, '2017 C1 Q1', 'a written algorithm; it has to follow the probing, step over earlier deletions and stop when the table is full',
      'A hash table is held in a one-dimensional array called table, which has size elements, numbered from 0. The keys are positive integers and the home address of a key is key MOD size. Collisions are dealt with by linear probing. An element holds:\n- 0 if it has never been used\n- -1 if it held a key that has been deleted.\nWrite an algorithm, in pseudo-code, that inputs a key, deletes it from the table if it is there, and outputs a suitable message. The other keys must still be found correctly afterwards.',
      scheme=S(8, 'input the key', 'calculate the home address using MOD', 'loop while the key has not been found', 'stop at an element that holds 0, but not at one that holds -1', 'move to the next element, going back to 0 after the last (MOD size)', 'count the elements examined, so that the loop ends when the table is full', 'store -1, and not 0, in the element that held the key', 'output a suitable message for each case, after the loop'),
      expl=model(dele))

    reh = ['for i = 0 to newSize - 1', '    set new[i] = 0', 'next i', 'for i = 0 to size - 1', '    if (table[i] > 0) then', '        set pos = table[i] MOD newSize', '        while (new[pos] <> 0)', '            set pos = (pos + 1) MOD newSize', '        end while', '        set new[pos] = table[i]', '    end if', 'next i']
    old, new = [21, 15, 36, 0, -1, 19, 13], [None] * 13
    pseudo.run(reh, {'table': old, 'new': new, 'size': 7, 'newSize': 13}); want = [13, 0, 15, 0, 0, 0, 19, 0, 21, 0, 36, 0, 0]
    assert new == want, new
    A(HC, 1970, 'SAM C2 Q4', 'reorganisation written as a program: the reports say candidates copy the records and forget to hash them again',
      'A hash table is held in the array table, which has size elements. It has become nearly full. Its keys are to be moved to a larger array called new, which has newSize elements. Both arrays are numbered from 0. In both arrays, the home address of a key is found by dividing the key by the number of elements and taking the remainder, and collisions are dealt with by linear probing. An element of table holds 0 if it has never been used and -1 if its key has been deleted.',
      ('a', 'Explain why the keys cannot be copied to the same positions in the new array.', S(2, 'the home address depends on the number of elements', 'so a search of the new array would look in a different place and would not find the key')),
      ('b', 'Write an algorithm, in pseudo-code, to move the keys.', S(7, 'set every element of new to 0 first', 'loop through every element of table', 'ignore the elements that hold 0 or -1', 'calculate the new home address with MOD newSize', 'loop while the element of new is already in use', 'move on by one, going back to 0 after the last element of new', 'store the key in the free element')),
      ('c', 'State one benefit, other than having more space, of moving the keys in this way.', S(1, 'the markers left by deleted keys are removed, or there are fewer collisions, so searches are shorter')),
      expl=model(reh))

    ins = ['set pos = key MOD 5', 'set data[free] = key', 'set next[free] = head[pos]', 'set head[pos] = free', 'set free = free + 1']
    h, dt, nx, fr = [-1] * 5, [None] * 8, [None] * 8, 0
    for k in (12, 7, 20, 32, 14): g = pseudo.run(ins, {'head': h, 'data': dt, 'next': nx, 'free': fr, 'key': k}); fr = g['free']
    assert h == [2, -1, 3, -1, 4] and nx[:5] == [-1, 0, -1, 1, -1]
    sr = ['input key', 'set p = head[key MOD 5]', 'set found = FALSE', 'while (p <> -1 AND found = FALSE)', '    if (data[p] = key) then', '        set found = TRUE', '    else', '        set p = next[p]', '    end if', 'end while', 'output found']
    for k in (12, 7, 20, 32, 14, 22, 1): assert out(sr, {'head': h, 'data': dt, 'next': nx}, [k]) == [k in (12, 7, 20, 32, 14)]
    A(HC, 1980, '2024 C1 Q1', 'a hash table and linked lists together, stored in arrays: two structures to follow at once and then a search to write',
      'A hash table has 5 locations and deals with collisions by chaining. The chains are held in arrays:\n- head[0] to head[4] hold the index of the first item in each chain, or -1 if the chain is empty\n- data holds the keys and next holds the index of the next item in the same chain, or -1 at the end of a chain\n- free holds the index of the first unused element of data.\nAt the start, every element of head is -1 and free is 0. The algorithm below adds a key.',
      ('a', 'The keys 12, 7, 20, 32 and 14 are added in this order. Show the contents of the array head and the first five elements of data and next.', S(4, 'data holds 12, 7, 20, 32, 14', 'head holds 2, -1, 3, -1, 4', 'next[1] = 0 and next[3] = 1 (the chain at location 2)', 'the other three elements of next hold -1')),
      ('b', 'State the order in which the keys are examined when the program searches for 12.', S(1, '32, 7, 12')),
      ('c', 'Write an algorithm, in pseudo-code, that inputs a key and outputs whether or not it is in the table.', S(6, 'input the key', 'set a pointer to head[key MOD 5]', 'loop while the pointer is not -1 and the key has not been found', 'compare the key with data[pointer]', 'move on with next[pointer] and not by adding 1', 'output a suitable message or the flag after the loop')),
      code=ins, expl=model(sr))

    recs, per = 12000, 10; blocks = round(recs / per / .75); more = int(.9 * blocks * per) - recs
    assert blocks == 1600 and more == 2400
    A(HK, 1940, '2020 C2 Q10', 'random access files scored 29%; the load, overflow and reorganisation have to be planned together with figures',
      'A loyalty card scheme will store 12 000 records in a direct (random) access file. Each block of the file can hold 10 records. A record\'s block number is calculated from its card number with a hashing algorithm. The file should be 75% full when it is first used.',
      ('a', 'Calculate the number of blocks needed.', S(2, '12 000 / 0.75 = 16 000 spaces', '16 000 / 10 = 1 600 blocks')),
      ('b', 'Explain why the file is not filled completely at the start.', S(2, 'the hashing algorithm does not spread the records evenly, so some blocks would be full while others have space', 'a record for a full block goes to the overflow area, which needs extra reads')),
      ('c', 'The scheme gains 150 members each month. The file is to be reorganised when it is 90% full. Calculate how many months this will take.', S(2, '90% of 16 000 = 14 400, which is 2 400 more records', '2 400 / 150 = 16 months')),
      ('d', 'Describe how the file is reorganised.', S(3, 'a new, larger file with more blocks is created', 'the hashing algorithm is changed to match the new number of blocks', 'every record, including those in the overflow area, is hashed again and written to its new block')))

    A(HC, 1920, '2017 C1 Q1', 'hashing used to compare files; the second half looks like the first but has the opposite answer',
      'A backup program divides a file into blocks of 1 MB, starting from the beginning. It stores a hash of each block. The next night it calculates the hashes again and copies only the blocks whose hash has changed. One file is 500 MB.',
      ('a', 'Explain why the program compares hashes and not the blocks themselves.', S(2, 'a hash is very small, so it is quick to store and compare', 'the copy of the data is in another place, and the whole block would have to be sent to compare it')),
      ('b', 'On Monday, a few bytes in the middle of the file are replaced with the same number of different bytes. State how many blocks are likely to be copied, giving a reason.', S(2, '1 (or 2 if the bytes cross from one block into the next)', 'every other block holds the same data as before, so its hash is the same')),
      ('c', 'On Tuesday, one byte is inserted at the start of the file. Explain why the program copies the whole file.', S(3, 'every byte after the new one moves along by one place', 'so the contents of every block are different', 'and even a small change to the contents gives a different hash')),
      ('d', 'Two different blocks could have the same hash. State the effect if a changed block had the same hash as before.', S(1, 'the change would not be noticed, so the block would not be copied to the backup')))

    A(HC, 1950, '2020 C1 Q7', 'choosing between structures for real tasks, argued and not listed; hash tables scored 35% in 2022',
      'An app for bird watchers stores details of 11 000 species. It must:\n- show the details of a species as soon as its exact name has been typed\n- list all of the species in alphabetical order\n- suggest names while the user is typing, for example every name that starts with "gol"\n- let new species be added from time to time.\nThe data could be held in a hash table, in a binary tree or in a sorted array.\nDiscuss how suitable each data structure would be for this app.' + SYN,
      scheme=essay(9, 'Each structure is tested against the four tasks, and a choice is made and justified.',
        'a hash table calculates the location from the name, so an exact name is found almost at once, whatever the number of species', 'collisions must be dealt with, and a nearly full table becomes slower', 'a hash table is not in alphabetical order, so the names would have to be sorted before they are listed', 'names that start with the same letters are not stored together, so suggestions would need a search of the whole table', 'a binary tree in order of name gives the alphabetical list with an in-order traversal', 'a balanced tree of 11 000 names needs about 14 comparisons to find one', 'a tree becomes unbalanced if names are added in alphabetical order, and searches are then as slow as a linear search', 'a new species is added to a tree by changing one pointer', 'a sorted array can be searched with a binary search in at most 14 comparisons and is already in order', 'in a sorted array or a tree the names that start with "gol" are next to each other in the order', 'adding to a sorted array means moving every later item, but this happens rarely in this app', 'a justified conclusion, for example a sorted array or tree for the names, with a hash table as well for exact names'))

    keys = [31, 47, 23, 15, 40, 55]
    def load(ks):
        tb, pr = [None] * 8, {}
        for k in ks:
            p, c = k % 8, 1
            while tb[p] is not None: p = (p + 1) % 8; c += 1
            tb[p] = k; pr[k] = c
        return tb, pr
    tb, pr = load(keys); assert sum(k % 8 == 7 for k in keys) == 5, [k % 8 for k in keys]
    show = lambda t: ', '.join('%d: %s' % (i, 'empty' if v is None else v) for i, v in enumerate(t))
    t11 = {k: k % 11 for k in keys}; assert len(set(t11.values())) == 6 - (6 - len(set(t11.values())))
    A(HK, 1870, '2020 C2 Q10', 'collisions counted, and then the cause found in the keys; a longer calculation but each step is routine',
      'The keys 31, 47, 23, 15, 40 and 55 are stored, in this order, in a hash table with 8 locations, numbered 0 to 7. The hashing algorithm is key MOD 8 and collisions are dealt with by linear probing.',
      ('a', 'Show the contents of the table after the six keys have been added.', S(3, '31 is at location 7, 47 is at 0, 23 is at 1 and 15 is at 2', '40 is at location 3', '55 is at location 4 and locations 5 and 6 are empty', '!Table: ' + show(tb) + '.')),
      ('b', 'Calculate the mean number of locations that are examined to find a key that is in the table.', S(2, 'the numbers of locations are %s for the keys in the order given' % ', '.join(str(pr[k]) for k in keys), '%d / 6 = %.1f' % (sum(pr.values()), sum(pr.values()) / 6))),
      ('c', 'Explain why the key 40, which does not have the same home address as the other keys, is also slow to find.', S(2, 'the keys that collided at location 7 have filled a group of locations from 0 onwards', 'so location 0, the home address of 40, is in use and the search has to go to the end of the group')),
      ('d', 'State the pattern in the keys that causes the collisions and suggest one way of reducing them.', S(2, 'five of the keys are one less than a multiple of 8, so they all give 7', 'use a different number of locations, such as a prime number, that does not match the pattern')))
    assert tb == [47, 23, 15, 40, 55, None, None, 31]

def security(B):
    A = Set(B, 'Cyber security', 'setop').add
    CR, TH, PR, EX = 'Cryptography', 'Threats and malware', 'Protecting data', 'Extended answers'
    g, p, a, b, e = 3, 17, 5, 6, 4
    pa, pb, pe = pow(g, a, p), pow(g, b, p), pow(g, e, p); k1, k2 = pow(pe, a, p), pow(pe, b, p)
    assert k1 == pow(pa, e, p) and k2 == pow(pb, e, p) and k1 != k2
    A(CR, 1980, '2020 C2 Q11', 'Diffie-Hellman with someone in the middle: the sums are routine, but the purpose of the method scored 35% in 2026 and this shows its limit',
      'Ana and Ben use Diffie-Hellman key exchange to agree a secret key. The public values are g = 3 and p = 17. Ana chooses the private value 5 and Ben chooses the private value 6. Each sends the other the value g^x MOD p, where x is their own private value.\nAn attacker, Eve, controls the network between them. She chooses the private value 4. She stops both messages and sends her own value, 3^4 MOD 17, to Ana and to Ben instead.',
      ('a', 'Calculate the values sent by Ana, Ben and Eve.', S(3, 'Ana: 3^5 MOD 17 = 243 MOD 17 = %d' % pa, 'Ben: 3^6 MOD 17 = 729 MOD 17 = %d' % pb, 'Eve: 3^4 MOD 17 = 81 MOD 17 = %d' % pe)),
      ('b', 'Ana uses the value that she receives to calculate her key. Calculate this key, and show that Eve can calculate the same key.', S(3, 'Ana: %d^5 MOD 17 = %d' % (pe, k1), 'Eve uses the value that Ana sent and her own private value', 'Eve: %d^4 MOD 17 = %d' % (pa, k1))),
      ('c', 'Explain how Eve can now read the messages between Ana and Ben without either of them noticing.', S(3, 'Eve shares one key with Ana and a different key with Ben', 'she decrypts a message from Ana with the first key and reads it', 'she then encrypts it with the second key and sends it to Ben, who can decrypt it as normal')),
      ('d', 'State what Ana and Ben need, in addition to Diffie-Hellman, to prevent this attack.', S(1, 'a way of proving who sent each value, such as a digital signature or certificate')),
      expl='Ben\'s key, shared with Eve, is %d^6 MOD 17 = %d. Diffie-Hellman keeps the key secret from someone who only listens. It does not prove who is at the other end.' % (pe, k2))

    nA, eA, dA, nB, eB, dB, m = 15, 3, 3, 33, 3, 7, 7
    s = pow(m, dA, nA); c = pow(s, eB, nB); assert pow(c, dB, nB) == s and pow(s, eA, nA) == m and (s, c) == (13, 19)
    A(CR, 1980, '2020 C2 Q11', 'two pairs of keys used for two purposes in one message; choosing the right key is where symmetric and asymmetric answers lose marks',
      'A simple method of asymmetric encryption uses pairs of keys. Using the key (k, n), a value v is changed to v^k MOD n. The keys of a bank and of a customer are shown in Figure 1.\nThe bank must send the value 7 to the customer so that:\n- only the customer can read it\n- the customer can be sure that it came from the bank.\nThe bank first uses one key on the value 7 to sign it, and then uses a second key on the result to encrypt it.',
      ('a', 'State the two keys that the bank must use, in order, and give a reason for each.', S(4, 'first, the bank\'s private key', 'only the bank has this key, so only the bank could have made the signed value', 'second, the customer\'s public key', 'only the customer has the private key that is needed to decrypt it')),
      ('b', 'Calculate the value that is sent. You must show your working.', S(2, '7^3 MOD 15 = 343 MOD 15 = 13', '13^3 MOD 33 = 2197 MOD 33 = 19')),
      ('c', 'Describe the two steps that the customer carries out to obtain the value 7.', S(2, 'use the customer\'s private key (7, 33) on 19, which gives 13', 'then use the bank\'s public key (3, 15) on 13, which gives 7')),
      ('d', 'An attacker has the same information as Figure 1 except for the two private keys. Explain what the attacker could learn if the bank had signed the value but not encrypted it.', S(2, 'the attacker could use the bank\'s public key', 'so the value 7 could be read by anyone')),
      diagram=table(['', 'Public key', 'Private key'], [['Bank', '(3, 15)', '(3, 15)'], ['Customer', '(3, 33)', '(7, 33)']]),
      expl='The numbers are far too small to be secure: here the two keys of the bank even turn out to be the same. Real values of n have hundreds of digits.')

    vig = ['input message', 'input key', 'set result = ""', 'for i = 0 to len(message) - 1', '    set shift = Asc(key[i MOD len(key)]) - 65', '    set code = Asc(message[i]) - 65', '    set code = (code + shift) MOD 26', '    set result = result + Chr(code + 65)', 'next i', 'output result']
    env = lambda: {'Asc': ord, 'Chr': chr}
    ct = out(vig, env(), ['BANANA', 'CAT'])[0]; assert ct == ''.join(chr((ord(x) + ord(y) - 130) % 26 + 65) for x, y in zip('BANANA', 'CATCAT'))
    assert out(vig, env(), ['ZOO', 'B'])[0] == 'APP'
    A(CR, 1970, '2023 C2 Q9', 'the 2023 paper gave a cipher to trace; this one has to be written, with a repeating key and the wrap past Z',
      'In a cipher, each letter of a message is moved forward through the alphabet by a number of places set by a letter of a key word: A means 0 places, B means 1, C means 2 and so on. Z is followed by A. The key word is used again from its first letter when it runs out.\nThe message and the key contain only capital letters. Asc returns the character code of a letter (A = 65, Z = 90) and Chr returns the letter for a code.',
      ('a', 'Encrypt the message BANANA with the key word CAT.', S(2, 'the shifts are 2, 0, 19, 2, 0, 19', ct)),
      ('b', 'Write an algorithm, in pseudo-code, that inputs a message and a key word and outputs the encrypted message.', S(7, 'input the message and the key and set the result to an empty string', 'loop through every letter of the message', 'choose the letter of the key with i MOD the length of the key', 'change the key letter to a shift from 0 to 25 by subtracting 65', 'add the shift to the message letter, also counted from 0', 'use MOD 26 so that the alphabet wraps round, then add 65 and use Chr', 'join each letter to the result and output it after the loop')),
      ('c', 'Explain why this cipher is harder to break by counting letters than a Caesar cipher.', S(2, 'the same letter in the message can be encrypted as different letters', 'so the most common letter in the cipher text does not stand for a single letter such as E', '!In part (a), for example, the letter A becomes both A and T.')),
      expl=model(vig))

    m1, m2, key = 0b01001000, 0b01000111, 0b10011010; c1, c2 = m1 ^ key, m2 ^ key; f = lambda v: format(v, '08b')
    A(CR, 1950, '2019 C1 Q7', 'XOR encryption is a banker when it is carried out once; using it twice with one key shows whether it is understood',
      'A sensor encrypts each reading, which is one byte, by combining it with an 8 bit key using the XOR operation. The same key is used for every reading. An attacker records two encrypted readings:\nreading 1: %s\nreading 2: %s\nThe attacker also finds out that reading 1, before it was encrypted, was %s.' % (f(c1), f(c2), f(m1)),
      ('a', 'Show how the attacker can find the key.', S(2, 'use XOR on the encrypted and the original versions of reading 1', '%s XOR %s = %s' % (f(c1), f(m1), f(key)))),
      ('b', 'Find the original value of reading 2, in binary and in denary.', S(2, '%s XOR %s = %s' % (f(c2), f(key), f(m2)), '%d' % m2)),
      ('c', 'Before the attacker knew either reading, they combined the two encrypted readings using XOR. Explain what this tells the attacker.', S(3, 'the result is %s' % f(c1 ^ c2), 'the key cancels out, so this is the same as the two original readings combined with XOR', 'each 1 shows a bit in which the two original readings are different')),
      ('d', 'Describe how the system should be changed so that it cannot be attacked in this way.', S(2, 'use a different random key for each reading (a key as long as all of the data)', 'and never use a key again')))
    assert (c1 ^ m1, c2 ^ key, c1 ^ c2) == (key, m2, m1 ^ m2)

    mb = 4000; assert mb / 500 == 8 and mb / .5 == 8000
    A(CR, 1920, '2023 C2 Q9', 'the reasons for choosing symmetric or asymmetric encryption scored 17% in 2024; the choice is made here with figures and then combined',
      'An architect needs to send a 4 GB file to a client whom she has never met. Her computer can encrypt data at 500 MB per second with a symmetric method and at 0.5 MB per second with an asymmetric method. Assume that 1 GB = 1000 MB.',
      ('a', 'Calculate the time needed to encrypt the file with each method. Give the longer time in hours and minutes, to the nearest minute.', S(3, 'symmetric: 4000 / 500 = 8 seconds', 'asymmetric: 4000 / 0.5 = 8000 seconds', '8000 seconds = 2 hours 13 minutes')),
      ('b', 'Explain the problem with using only the symmetric method in this situation.', S(2, 'the client needs the same key to decrypt the file', 'and there is no safe way to send it, because anyone who intercepts the key can read the file')),
      ('c', 'Describe how both methods can be used together, so that the file is sent quickly and securely.', S(4, 'the architect\'s computer makes a random symmetric key', 'the file is encrypted with this key', 'the key is encrypted with the client\'s public key and sent with the file', 'the client uses their private key to decrypt the symmetric key, and then uses that to decrypt the file')))

    A(EX, 1980, '2019 C2 Q13', 'a banded report like 2019; the reports say procedures for people score higher than a list of software',
      'A trade union has 200 000 members. At present they vote on paper. The union wants members to vote online, from their own phones and computers, over a period of two weeks.\nYou have been asked to advise the union. Write a report that explains the risks to the security and integrity of the vote, and the measures that should be taken to deal with them.',
      scheme=essay(11, 'Each risk is matched with a measure and applied to voting, including the people who run the vote, and there is a clear recommendation.',
        'only members may vote, so each voter must be identified, for example with a membership number and a code sent by post', 'each member may vote only once, so the system records that the member has voted', 'the vote must be secret, so the record of who has voted is kept apart from the votes', 'votes are encrypted while they are sent, using HTTPS, so that they cannot be read or changed', 'malware on a member\'s own phone could change a vote, so a message confirms the choice that was received', 'fake emails or websites could collect members\' codes, so members are told the only address that will be used', 'a denial of service attack could stop voting, so two weeks are allowed, there is spare capacity and voting can be extended', 'staff who run the system could change votes, so no person has full access alone and duties are divided', 'an audit log records every access and every change, and it cannot be edited', 'the votes are backed up regularly to another place, so that none is lost if a server fails', 'the system is tested before use, including penetration testing by an outside company', 'an independent body checks the count', 'members\' details are personal data and must be protected by law', 'members without the internet need another way to vote'))
    A(EX, 1940, '2021 C2 Q12', 'a banded discussion of a claim, so the answer has to take a position on how far encryption goes',
      'The manager of a law firm says: "All of our files are encrypted, so our data is safe."\nDiscuss how far you agree with the manager.' + SYN,
      scheme=essay(9, 'The answer says what encryption does and does not protect against, uses the law firm in its examples and reaches a judgement.',
        'encryption changes data so that it cannot be understood without the key', 'it protects files on a laptop that is lost or stolen', 'it protects data that is intercepted on a network', 'data must be decrypted to be used, so malware on a computer that is logged in can read it', 'an attacker who tricks a member of staff into giving a password sees the files as the member of staff does', 'encryption does not stop files from being deleted, or encrypted again by ransomware, so backups are needed', 'a member of staff with access can copy or leak files, so access levels and audit logs are needed', 'if the key is stored with the data or is easy to guess, encryption is of little use', 'if the key is lost, the firm cannot read its own files', 'encryption does not prevent accidental changes, so validation and backups are needed for integrity', 'staff training, updates, firewalls and physical security are also needed', 'conclusion: encryption is necessary but protects confidentiality only, so it is one measure among several'))

    A(TH, 1860, '2021 C2 Q12', 'an attack read from evidence; every mark needs a line of the log',
      'Part of the log of an online shop\'s server is shown in Figure 1. All of the times are on the same night. The shop has no customers in the country where the address 203.0.113.9 is found.',
      ('a', 'Describe what the attacker was doing between 02:10 and 02:14, using evidence from the log.', S(2, 'trying a common password on many different accounts', 'there is one failed log in for each username, all from the same address')),
      ('b', 'Explain why locking an account after three failed attempts would not have stopped this.', S(1, 'only one attempt was made on each account, so the limit was never reached')),
      ('c', 'Describe what the attacker did after 02:14.', S(2, 'the log in as mbaker worked', 'and the attacker used that account to copy the table of customers')),
      ('d', 'Suggest three changes that would make an attack like this less likely to succeed. Give a reason for each.', S(6, 'require a second factor, such as a code sent to a phone', 'so a password alone is not enough', 'block or slow down an address after many failures on any accounts', 'so that attempts across several accounts are noticed', 'reject common passwords', 'so that a list of popular passwords does not work', 'give each user only the access that their job needs', 'so that one account cannot export every customer', '!One mark for each change and one for its reason.')),
      diagram=table(['Time', 'Address', 'User', 'Event'], [['02:10', '203.0.113.9', 'adams', 'log in failed'], ['02:11', '203.0.113.9', 'akhtar', 'log in failed'], ['02:12', '203.0.113.9', 'allen', 'log in failed'], ['02:13', '203.0.113.9', 'baird', 'log in failed'], ['02:14', '203.0.113.9', 'mbaker', 'log in successful'], ['02:16', '203.0.113.9', 'mbaker', 'export of table CUSTOMER']]))

def systems(B):
    A = Set(B, 'Operating systems', 'ostop').add
    SC, MM, IN, PU, AP = 'Scheduling and processes', 'Memory management', 'Interrupts', 'Purpose and utilities', 'Applications'
    ref, fr, faults, rows = [1, 2, 3, 1, 4, 1, 2], [], 0, []
    for r in ref:
        f = r not in fr
        if f:
            faults += 1
            if len(fr) == 3: fr.pop(0)
            fr.append(r)
        rows.append((r, list(fr), f))
    assert [x[2] for x in rows] == [True, True, True, False, True, True, True] and faults == 6
    A(MM, 1960, '2026 C2 Q1', 'virtual memory scored 24% in 2026, the lowest item on that paper; the swapping has to be followed step by step',
      'A program is divided into pages. Only three pages can be in main memory at the same time; the others are kept in virtual memory. When a page is needed and there is no space, the page that has been in main memory for the longest time is moved out. Main memory is empty at the start.\nThe program needs its pages in this order: 1, 2, 3, 1, 4, 1, 2',
      ('a', 'Show the pages that are in main memory after each page has been used.', S(4, '1; then 1, 2; then 1, 2, 3; then 1, 2, 3 (page 1 is already there)', 'page 4 replaces page 1, which has been there the longest: 2, 3, 4', 'page 1 is needed again and replaces page 2: 3, 4, 1', 'page 2 is needed again and replaces page 3: 4, 1, 2', '!The order of the pages within main memory does not matter.')),
      ('b', 'State how many times a page has to be fetched from virtual memory.', S(1, '6 (every time except the second use of page 1)')),
      ('c', 'Reading from main memory takes about 100 nanoseconds and fetching a page from a solid state drive takes about 100 microseconds. Calculate how many times slower it is to fetch a page.', S(1, '100 microseconds / 100 nanoseconds = 1000 times slower')),
      ('d', 'Explain what the user would notice if many programs were open and each had only a few of its pages in main memory.', S(3, 'pages would be moved in and out of main memory almost all of the time (thrashing)', 'the processor would spend most of its time waiting for pages', 'so the computer would become very slow, although the processor is not busy')))

    def run(prio):  # P: 2 cpu, 6 io, 2, 6, 2 ; Q: 10 cpu; prio = name with the higher priority
        Pseq, Q, t, log, io, i = [2, 2, 2], 10, 0, [], 0, 0
        left = Pseq[0]
        while i < 3 or Q:
            pr = i < 3 and t >= io
            who = ('P' if pr and (prio == 'P' or not Q) else 'Q' if Q else 'idle')
            if log and log[-1][0] == who: log[-1][2] = t + 1
            else: log.append([who, t, t + 1])
            t += 1
            if who == 'P':
                left -= 1
                if not left: i += 1; io = t + 6; left = 2
            if who == 'Q': Q -= 1
        return [tuple(x) for x in log]
    l1, l2 = run('P'), run('Q')
    assert l1 == [('P', 0, 2), ('Q', 2, 8), ('P', 8, 10), ('Q', 10, 14), ('idle', 14, 16), ('P', 16, 18)], l1
    assert l2 == [('Q', 0, 10), ('P', 10, 12), ('idle', 12, 18), ('P', 18, 20), ('idle', 20, 26), ('P', 26, 28)], l2
    A(SC, 1960, '2023 C2 Q5', 'CPU scheduling scored 27%; the reason for job priorities, keeping the processor busy, is proved here with two timelines',
      'Two processes are ready to run on a single processor at time 0.\nProcess P needs 2 ms of processor time, then waits 6 ms for the disk, needs 2 ms more, waits 6 ms for the disk again, and then needs a last 2 ms.\nProcess Q needs 10 ms of processor time and does not use the disk.\nA process with a higher priority takes the processor as soon as it is ready. The time needed to switch between processes can be ignored.',
      ('a', 'P has the higher priority. Show when each process uses the processor, and state the time at which both processes are complete.', S(4, 'P 0 to 2, then Q from 2 while P waits for the disk', 'P takes the processor back at 8: P 8 to 10', 'Q 10 to 14, when it is complete', 'P 16 to 18, so both are complete at 18 ms')),
      ('b', 'Q is given the higher priority instead. State the time at which both processes are complete. You should show your working.', S(3, 'Q runs from 0 to 10 without stopping', 'P 10 to 12, 18 to 20 and 26 to 28', '28 ms')),
      ('c', 'Calculate the percentage of the total time for which the processor is busy in part (a) and in part (b), to the nearest whole number.', S(2, '16 / 18 = %d%%' % round(1600 / 18), '16 / 28 = %d%%' % round(1600 / 28))),
      ('d', 'Use your answers to explain which kind of process should be given a high priority.', S(2, 'a process that uses input and output a lot and needs the processor only for short times', 'because other processes can use the processor while it waits, so the processor is idle for less time')))

    A(MM, 1930, '2021 C2 Q5', 'partitioning scored 30% in 2023; here the free space has to be tracked as processes come and go',
      'A computer has 1000 KB of main memory for processes and uses dynamic partitioning. A new process is placed at the start of the first gap that is large enough. The following happen in order:\n1. process A (300 KB), process B (200 KB) and process C (350 KB) are loaded\n2. B finishes\n3. process D (120 KB) is loaded\n4. A finishes\n5. process E (250 KB) is loaded\n6. process F (200 KB) is waiting to be loaded',
      ('a', 'Draw or describe the contents of main memory after step 5, giving the size of each process and each gap in order.', S(5, 'E 250 KB is at the start, where A had been', 'followed by a gap of 50 KB', 'D 120 KB followed by a gap of 80 KB, where B had been', 'C 350 KB in its original place', 'a gap of 150 KB at the end')),
      ('b', 'Calculate the total free memory after step 5 and explain why process F cannot be loaded.', S(2, '50 + 80 + 150 = 280 KB', 'the largest single gap is 150 KB, which is less than 200 KB')),
      ('c', 'Describe two different ways in which the operating system could make it possible to load F without waiting for a process to finish.', S(4, 'compaction', 'the processes are moved together so that the gaps join into one gap of 280 KB', 'paging (or segmentation)', 'F is divided into pages, which can be placed in separate gaps', 'swapping', 'another process is moved to backing store for a time', '!One mark for each method and one for its description.')))
    assert 300 - 250 == 50 and 200 - 120 == 80 and 1000 - 850 == 150

    n, rd, pr = 100, 10, 8; one, two = n * (rd + pr), rd * n + pr; slow = rd + n * 14
    assert (one, two, slow) == (1800, 1008, 1410)
    A(MM, 1930, '2021 C2 Q5', 'double buffering is always asked in words; the time saved, and when it stops helping, has to be reasoned out',
      'A program processes 100 blocks of data from a disk. It takes 10 ms to read a block into a buffer and 8 ms for the program to process the contents of the buffer. A buffer cannot be filled and processed at the same time.',
      ('a', 'Calculate the total time needed with a single buffer.', S(1, '100 x (10 + 8) = 1800 ms')),
      ('b', 'Two buffers are used, so that one can be filled while the other is processed. Show that the total time is 1008 ms.', S(3, 'the disk can read all of the time, because a buffer has always been emptied before the next read has to start', 'reading 100 blocks takes 100 x 10 = 1000 ms', 'the last block must still be processed, which takes 8 ms more')),
      ('c', 'A more complex program takes 14 ms to process each block. Calculate the new total time with two buffers.', S(2, 'the program is now the slower part: 100 x 14 = 1400 ms', 'the first block must be read before processing can start: 1400 + 10 = 1410 ms')),
      ('d', 'A manager suggests adding ten more buffers to the system in part (c). Explain why this would not make it faster.', S(2, 'the processor is already busy all of the time after the first block has been read', 'more buffers would only hold blocks that are waiting to be processed')),
      expl='With two buffers the slower of the two jobs sets the pace.')

    A(PU, 1950, '2020 C2 Q13', 'a banded discussion built round one idea, the difference in speed, which links five areas of the specification',
      'A processor can carry out billions of instructions in a second, but disks, printers, networks and people are far slower.\nDiscuss the methods that an operating system uses so that the processor does not waste time waiting for slower devices.' + SYN,
      scheme=essay(9, 'The methods are linked to each other, for example an interrupt that shows a buffer is empty, and each is explained with an example.',
        'the processor is moved to another process while one waits for a device (multiprogramming)', 'a process that waits for a device is blocked, and becomes ready when the transfer is complete', 'interrupts let a device tell the processor that it needs attention, so the processor does not have to keep checking', 'polling, where the processor checks each device in turn, wastes time if the devices are rarely ready', 'buffers hold data until the slower device can take it, or until there is enough to be worth processing', 'double buffering lets one buffer be filled while the other is emptied', 'spooling sends output for a printer to a disk first, so that the program can carry on', 'jobs that use devices a lot are given a high priority, so that they start the next transfer quickly', 'files that are used often are kept in main memory (disk cache), because main memory is faster than a disk', 'virtual memory lets more programs be loaded, but too much swapping makes the processor wait', 'each switch between processes takes some time, so switching too often is wasteful', 'an example that links two of these methods, such as an interrupt when a printer buffer is empty'))
    A(AP, 1930, '2019 C2 Q6', 'a banded version of the robotics theme: benefits to employers, effects on staff and safety must be weighed',
      'A container port plans to replace the drivers of its cranes and trucks with a fully automatic system. Sensors, cameras and computers will control all of the movements, 24 hours a day.\nDiscuss the benefits of this plan and the problems that it may cause for the company, its employees and the local community.' + SYN,
      scheme=essay(9, 'All three groups are considered, with examples from the port, and the benefits are weighed against the problems.',
        'the port can work all day and night without breaks, so ships are unloaded sooner', 'wages are saved, although the system is expensive to buy', 'movements are planned by computer, so there is less waiting and less fuel is used', 'fewer people work near heavy machines, so there are fewer accidents', 'the system is safety-critical: it must be tested carefully and must stop safely if a sensor fails', 'a failure or a cyber attack could stop the whole port, so backup systems are needed', 'real time control is needed: sensors, processing and actuators work in a feedback loop', 'drivers lose their jobs, and new jobs in maintenance need different skills', 'the company has a duty to retrain staff or to help them find work', 'less money is spent in local shops, but the port may grow and attract other businesses', 'it may not be clear who is to blame if an accident happens', 'unusual events, such as a damaged container, may still need a person', 'the change can be made in phases so that problems are found early'))
    A(SC, 1860, '2019 C2 Q7', 'the allocation of devices is named in the specification with scheduling, but is not on any paper held',
      'Two programs are running at the same time on one computer. The report program is using the printer and needs a file called sales. The update program is using the file sales and needs the printer to print a list. Neither program will give up what it has until it is finished.',
      ('a', 'Explain why neither program can continue. Your answer should state which of the three basic states each process is in.', S(3, 'each program is waiting for something that the other one holds (deadlock)', 'both processes are blocked', 'neither can finish, so neither will release the printer or the file')),
      ('b', 'Explain why giving the programs more processor time would not help.', S(1, 'they are waiting for a resource and not for the processor')),
      ('c', 'Describe two ways in which the operating system could prevent this situation or deal with it.', S(4, 'a program must be given everything that it needs before it starts', 'so it never holds one resource while it waits for another', 'all programs must ask for resources in the same order', 'so the second program would wait for the file before it had been given the printer', 'one program is stopped by the operating system', 'its resources are released, and it is started again later', '!One mark for each method and one for how it works.')),
      ('d', 'Explain how spooling would avoid the problem with the printer.', S(2, 'the output is sent to a file on the disk and not straight to the printer', 'so neither program ever needs to hold the printer')))
    A(IN, 1850, 'SAM C2 Q9', 'the factors used when priorities are allocated are a line of the specification that is answered with a list and no reasons',
      'A computer in a factory receives the following interrupts:\n- the power supply is about to fail\n- a sensor has a new reading, which is replaced by the next reading after 5 ms\n- a printer has run out of paper\n- the disk has finished reading a block',
      ('a', 'Put the four interrupts in order of priority, with the highest first. Justify your order.', S(5, 'power supply, sensor, disk, printer', 'power: there is very little time to save data before the computer stops', 'sensor: the reading is lost if it is not read within 5 ms', 'disk: a process is waiting for the data, so a delay slows the work, but nothing is lost', 'printer: a person has to add paper, so a short delay makes no difference')),
      ('b', 'The routine for the disk interrupt takes 7 ms. Explain what would happen to a reading from the sensor if the disk interrupt could not itself be interrupted.', S(2, 'the reading would wait for up to 7 ms', 'so it could be replaced by the next reading before it was read, and would be lost')),
      ('c', 'Describe how a buffer in the sensor could help.', S(1, 'several readings could be held until the processor is free to read them')))

def networks(B):
    A = Set(B, 'Networks', 'netop').add
    PC, DT, NH, IA = 'Protocols', 'Data transmission', 'Network hardware', 'Internet and applications'
    a1 = 1000 * (1 + 40); a2 = 50 * (20 + 40); assert (a1, a2) == (41000, 3000)
    A(PC, 1950, '2023 C2 Q10', 'TCP/IP scored 27%, the lowest of 2023; how acknowledgements work and what they cost is shown with figures',
      'A file is sent as 1000 packets using TCP. It takes 1 ms to put one packet onto the network. An acknowledgement for a packet arrives back at the sender 40 ms after the packet has been sent.',
      ('a', 'Explain why TCP uses acknowledgements.', S(2, 'the sender finds out that each packet has arrived', 'a packet that is not acknowledged within a set time is sent again')),
      ('b', 'Calculate the total time, in seconds, if the sender waits for each acknowledgement before it sends the next packet.', S(2, 'each packet takes 1 + 40 = 41 ms', '1000 x 41 ms = 41 seconds')),
      ('c', 'The sender now sends 20 packets, one after another, and then waits for the last of the 20 to be acknowledged before it sends the next 20. Calculate the new total time.', S(3, '1000 / 20 = 50 groups', 'each group takes 20 + 40 = 60 ms', '50 x 60 ms = 3 seconds')),
      ('d', 'Explain why each packet must have a sequence number when packets are sent in this way.', S(2, 'packets may arrive in a different order or be missing', 'the receiver uses the numbers to put them in order and to find which one is missing')),
      ('e', 'Explain why a live video call does not usually use TCP.', S(2, 'a packet that is sent again would arrive too late to be useful', 'waiting for it would make the picture stop, so UDP, which does not wait, is preferred')))

    A(DT, 1930, '2020 C2 Q6', 'multiplexers scored 31% and their disadvantages 23%; the frequency method is worked out here and then judged',
      'A radio link has a range of frequencies that is 1000 kHz wide. It is shared by several voice channels using frequency division multiplexing. Each channel needs 20 kHz, and a gap of 5 kHz is left after each channel.',
      ('a', 'Describe how frequency division multiplexing allows several channels to share the link.', S(2, 'each channel is given its own part of the range of frequencies', 'so all of the channels are sent at the same time without affecting each other')),
      ('b', 'Calculate the number of channels that the link can carry.', S(2, 'each channel uses 20 + 5 = 25 kHz', '1000 / 25 = 40')),
      ('c', 'Explain why the gaps are needed and state the percentage of the link that they use.', S(2, 'to stop signals on neighbouring frequencies from interfering with each other', '5 / 25 = 20%')),
      ('d', 'At night only three channels are in use. Explain why frequency division multiplexing is wasteful at this time, and how a time division system could make better use of the link.', S(3, 'the frequencies of the 37 unused channels cannot be used by the other three', 'in time division the whole link is given to one channel at a time', 'time slots can be given only to the channels that have data to send, so each gets more of the link')),
      ('e', 'Describe one disadvantage, other than cost, of sending all of the channels over one link.', S(1, 'if the link or the multiplexer fails, every channel is lost')))

    A(PC, 1940, '2023 C2 Q10', 'the three-way handshake explained through what happens when it is not finished; recalled steps alone do not score',
      'A web server can hold details of up to 200 TCP connections that have been started but not completed. The details of a connection that is not completed are removed after 30 seconds.\nAn attacker\'s program sends the first message of the TCP handshake again and again, but never sends the last message.',
      ('a', 'Describe the three messages in a normal TCP handshake.', S(3, 'the client sends SYN to ask for a connection', 'the server replies with SYN-ACK to agree', 'the client sends ACK to confirm, and data can then be sent')),
      ('b', 'Explain why the attacker\'s program stops other people from using the website.', S(3, 'the server keeps the details of each connection while it waits for the ACK', 'the 200 places are soon all in use', 'so the SYN messages of real users cannot be accepted')),
      ('c', 'Calculate the smallest whole number of SYN messages per second that would keep all 200 places in use.', S(2, '200 / 30 = 6.67', '7 each second')),
      ('d', 'The company reduces the time from 30 seconds to 5 seconds. Explain one benefit and one drawback of this change.', S(2, 'benefit: places are freed sooner, so the attacker must send at least 40 messages each second', 'drawback: real users with very slow connections may be cut off before their ACK arrives')),
      expl='This is a denial of service attack. The handshake exists so that both sides know that the other is ready; the attack uses the time that the server spends waiting.')
    assert math.ceil(200 / 30) == 7 and 200 / 5 == 40

    A(PC, 1860, '2026 C2 Q5', 'the role of DHCP is usually one sentence; here a fault has to be found and mended',
      'A motorway service station offers free Wi-Fi. A DHCP server gives out addresses from a pool of 250 IP addresses. An address is kept for a device for 24 hours after it is given out. About 2000 visitors use the Wi-Fi each day, and each stays for about 30 minutes. Every day, by late morning, new visitors cannot connect.',
      ('a', 'Describe the purpose of the DHCP server.', S(2, 'it gives each device an IP address automatically when it joins the network', 'so that addresses do not have to be typed in and no two devices have the same one')),
      ('b', 'Explain why new visitors cannot connect by late morning.', S(2, 'an address stays reserved for 24 hours although the visitor leaves after 30 minutes', 'so all 250 addresses have been given out, and none is free')),
      ('c', 'The time is reduced from 24 hours to 1 hour. The busiest hour has 220 visitors. Explain whether this will solve the problem.', S(2, 'yes, because an address can be used again an hour after it was given out', 'so at most about 220 addresses are in use at once, which is less than 250')),
      ('d', 'The till computers use the same network. Suggest why each of these should have a fixed IP address, and give one reason why they should not share a network with visitors.', S(2, 'other devices, such as printers or servers, must always be able to find them at the same address', 'visitors could intercept data or attack the tills')))

    A(DT, 1850, '2020 C2 Q6', 'collision detection traced on a timeline; the marks go to what each device does and when',
      'Three computers, P, Q and R, share one cable in a bus network. A computer listens to the cable before it sends, and it goes on listening while it sends. The events in Figure 1 take place.',
      ('a', 'Explain why Q does not start to send at 2 ms.', S(1, 'Q listens and finds that the cable is in use by P')),
      ('b', 'Explain what happens between 6 ms and 7 ms, and how P\'s message is not affected.', S(3, 'Q and R both find that the cable is free and start to send at the same time', 'their signals collide, and the data is damaged', 'P had already finished at 6 ms')),
      ('c', 'Describe what Q and R do after 7 ms.', S(3, 'both stop sending', 'each waits for a random length of time', 'then listens again and sends its message again if the cable is free')),
      ('d', 'Explain why the length of time is random.', S(1, 'if they waited for the same time they would collide again')),
      ('e', 'More computers are added to the cable. Explain the effect on the rate at which useful data is sent.', S(2, 'collisions happen more often', 'so more time is spent waiting and sending data again, and less useful data is sent')),
      diagram=table(['Time', 'Event'], [['0 ms', 'P starts to send'], ['2 ms', 'Q has a message ready'], ['3 ms', 'R has a message ready'], ['6 ms', 'P finishes; Q and R start to send'], ['7 ms', 'Q and R detect a problem']]))
