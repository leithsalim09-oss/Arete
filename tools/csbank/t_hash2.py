"""Hash tables, second set: tables built, searched, deleted from and re-hashed, hashing algorithms compared, and
hashing used for passwords and file checks. Shapes come from 2019, Oct 2020, Oct 2021, 2023 and the specimen (and the
Component 1 algorithm shapes where one is written). Every address, table, search count and checksum is computed here,
and the pseudo-code is run by pseudo.py."""
import math
import pseudo
from core import svg_tables
from more import S, Set, essay, SYN

CALC, TH = 'Hashing calculations', 'Hashing and collisions'

def probe(keys, m, step=lambda k: 1):
    """open addressing: returns the table, and for each key the list of addresses tried"""
    t, tried = [None] * m, {}
    for k in keys:
        a, seen = k % m, []
        while True:
            seen.append(a)
            if t[a] is None: break
            a = (a + step(k)) % m
            assert len(seen) <= m
        t[a] = k; tried[k] = seen
    return t, tried

show = lambda t: ', '.join('%d: %s' % (i, k) for i, k in enumerate(t) if k is not None)
codes = lambda s: [ord(c) for c in s]
def code_fig(s):
    cs = sorted(set(s))
    return svg_tables([('Character codes', ['Character'] + cs, [['Code'] + [str(ord(c)) for c in cs]])])

def register(B):
    A = Set(B, 'Hash tables', 'hash2').add

    # ---------------- building and searching a table ----------------
    keys, m = [47, 90, 25, 31, 58, 9], 11
    t, tried = probe(keys, m)
    assert tried == {47: [3], 90: [2], 25: [3, 4], 31: [9], 58: [3, 4, 5], 9: [9, 10]}, tried
    A(CALC, 1820, '2023 C2 Q6', 'the 2023 collision carried on until the whole table is built and searched',
      'A hash table has 11 locations, numbered 0 to 10. The address of a record is calculated as: key MOD 11. Collisions are dealt with by linear probing: the record is stored in the next free location.\nRecords with these keys are added, in this order, to the empty table: %s.' % ', '.join(map(str, keys)),
      ('a', 'Show the contents of the table after all six records have been added.', S(4, '47 at 3 and 90 at 2 (no collision)', '25 hashes to 3, which is full, so it is stored at 4', '31 at 9, and 9 hashes to 9, which is full, so it is stored at 10', '58 hashes to 3, then tries 4, and is stored at 5')),
      ('b', 'State the number of locations that must be examined to find the record with key 58.', S(1, '3 (locations 3, 4 and 5)')),
      ('c', 'Describe how the system finds out that there is no record with key 36.', S(3, '36 MOD 11 = 3, so the search starts at location 3', 'the keys at 3, 4 and 5 are compared with 36 and do not match', 'location 6 is empty, so the search stops: the record is not in the table', '!Do not accept "it searches the whole table".')),
      expl='Final table: %s.' % show(t))
    keys, m = [204, 134, 57, 141, 90], 7
    t, tried = probe(keys, m)
    assert tried == {204: [1], 134: [1, 2], 57: [1, 2, 3], 141: [1, 2, 3, 4], 90: [6]}, tried
    A(TH, 1890, '2023 C2 Q6', 'deleting from a probed table is the step past every paper so far; the fault has to be found by following a search',
      'A hash table has 7 locations, numbered 0 to 6, and uses the hashing algorithm: address = key MOD 7. Collisions are dealt with by linear probing. The table contains:\n%s. The other locations are empty.\nA search stops when it finds the key or reaches an empty location.' % show(t),
      ('a', 'Show that the keys 204 and 57 hash to the same address.', S(1, '204 MOD 7 = 1 and 57 MOD 7 = 1')),
      ('b', 'The record with key 134 is deleted by making location 2 empty. Explain what happens when the system next searches for key 57.', S(3, 'the search starts at location 1, which holds 204 and does not match', 'it moves to location 2, which is now empty, so the search stops', 'the system reports that 57 is not in the table, although it is still at location 3')),
      ('c', 'Describe how records should be deleted so that this does not happen.', S(2, 'mark the location as deleted instead of making it empty', 'a search continues past a location marked as deleted, and a new record can still be stored there')),
      ('d', 'Explain why this problem would not occur if collisions were dealt with by chaining.', S(1, 'records with the same address are held in their own linked list, so removing one only means changing a pointer')))
    keys, m = [130, 75, 41, 96, 64, 23], 11
    ch = {}
    for k in keys: ch.setdefault(k % m, []).append(k)
    assert ch == {9: [130, 75, 64], 8: [41, 96], 1: [23]}, ch
    A(CALC, 1760, '2023 C2 Q6', 'chaining was one mark in 2023; here the lists are built and then judged',
      'A hash table has 11 locations and uses the hashing algorithm: address = key MOD 11. Each location holds a pointer to a linked list of the records with that address. New records are added to the end of a list.\nRecords with the keys %s are added in this order.' % ', '.join(map(str, keys)),
      ('a', 'Draw or describe the linked lists after all of the records have been added.', S(3, 'address 9: 130, then 75, then 64', 'address 8: 41, then 96', 'address 1: 23, with all other addresses holding a null pointer')),
      ('b', 'State how many keys are compared to find the record with key 64.', S(1, '3')),
      ('c', 'Describe one advantage and one disadvantage of chaining compared with linear probing.', S(2, 'advantage: the table can never become full, and a collision does not take the location that another key needs', 'disadvantage: extra memory is needed for the pointers')),
      ('d', 'Explain what happens to the time taken to find a record if most of the keys give the same address.', S(2, 'one list becomes very long', 'and it must be searched from the start, one record at a time, so it is no better than a linear search')))
    keys = [38, 52, 73, 19, 87]
    h7, h13 = [k % 7 for k in keys], [k % 13 for k in keys]
    t7, tr7 = probe(keys, 7); t13, tr13 = probe(keys, 13)
    assert h7 == [3, 3, 3, 5, 3] and h13 == [12, 0, 8, 6, 9]
    A(CALC, 1860, '2020 C2 Q10', 'a hash improved as in 2020, but the consequence for records already stored has to be explained',
      'A shop stores the records of its customers in a hash table with 7 locations, using: address = customer number MOD 7. It now holds the customer numbers %s. The table is to be replaced with one that has 13 locations.' % ', '.join(map(str, keys)),
      ('a', 'Show that the table with 7 locations produces many collisions.', S(2, 'the addresses are %s' % ', '.join('%d: %d' % x for x in zip(keys, h7)), 'four of the five customer numbers have the address 3')),
      ('b', 'Explain why the records cannot simply be copied to the same addresses in the new table.', S(2, 'the hashing algorithm must change to MOD 13 so that all of the new locations are used', 'a search would then calculate a different address, so the record would not be found where it was copied')),
      ('c', 'Calculate the address of each record in the new table.', S(2, *(['%s' % ', '.join('%d MOD 13 = %d' % x for x in list(zip(keys, h13))[:3]), '%s' % ', '.join('%d MOD 13 = %d' % x for x in list(zip(keys, h13))[3:])]))),
      ('d', 'Suggest a suitable time to carry out this change, giving a reason.', S(1, 'when the shop is closed, because records cannot be found reliably while they are being moved')))
    st = lambda k: 5 - k % 5
    ks = [44, 72, 58, 30]
    tl, trl = probe(ks, 7)
    ts, trs = probe(ks, 7, st)
    assert trl == {44: [2], 72: [2, 3], 58: [2, 3, 4], 30: [2, 3, 4, 5]} and trs == {44: [2], 72: [2, 5], 58: [2, 4], 30: [2, 0]}, (trl, trs)
    A(CALC, 1860, 'SAM C2 Q4', 'two methods worked on the same keys and then judged, as in the specimen, with a second hashing calculation inside',
      'A hash table has 7 locations, numbered 0 to 6. The home address of a record is key MOD 7. Records with the keys 44, 72, 58 and 30 are added to the empty table in this order. Two ways of dealing with collisions are considered.\nMethod 1: try the next location, one at a time.\nMethod 2: calculate a step, 5 - (key MOD 5), and keep adding the step to the address until a free location is found. After location 6 the count continues from 0.',
      ('a', 'Show that all four keys have the same home address.', S(1, '44, 72, 58 and 30 all leave a remainder of 2 when divided by 7')),
      ('b', 'State the location used for each record with method 1.', S(2, '44 at 2 and 72 at 3', '58 at 4 and 30 at 5')),
      ('c', 'Calculate the step for the keys 72, 58 and 30, and state the location used for each record with method 2.', S(3, *['key %d: step 5 - %d = %d, so location %s' % (k, k % 5, st(k), ('(2 + %d) MOD 7 = %d' % (st(k), trs[k][-1]))) for k in ks[1:]])),
      ('d', 'Explain why method 2 is likely to give faster access as more records are added.', S(3, 'method 1 fills neighbouring locations, so records form a cluster', 'any key that hashes into the cluster must search to its end, which makes the cluster longer', 'with method 2 keys with the same home address usually move by different steps, so they are spread through the table and fewer locations are examined')))
    # overflow area with blocks
    size, cap = 5, 2
    recs = [31, 46, 12, 81, 27, 56]
    home, over = {}, []
    for k in recs:
        home.setdefault(k % size, [])
        (home[k % size] if len(home[k % size]) < cap else over).append(k)
    assert home == {1: [31, 46], 2: [12, 27]} and over == [81, 56]
    A(CALC, 1840, '2020 C2 Q10', 'the overflow area named in the 2020 question is filled and searched, with accesses counted',
      'A direct access file has 5 blocks, numbered 0 to 4. Each block can hold 2 records. The block for a record is calculated as: key MOD 5. If a block is full, the record is added to the end of a serial overflow area. Records with the keys %s are added in this order.' % ', '.join(map(str, recs)),
      ('a', 'Show which records are stored in each block and which are stored in the overflow area.', S(3, 'block 1: 31 and 46', 'block 2: 12 and 27', 'overflow area: 81, then 56')),
      ('b', 'Describe the steps taken to find the record with key 56.', S(3, '56 MOD 5 = 1, so block 1 is read', 'neither record in the block has the key 56, and the block is full', 'so the overflow area is searched from the start until 56 is found')),
      ('c', 'After several months, access to the file has become slow. Explain why, and describe what should be done.', S(3, 'many blocks are full, so more records are in the overflow area, which has to be searched serially', 'a larger file is created, with a hashing algorithm to match the new number of blocks', 'and every record is hashed again and moved to its new block')))

    # ---------------- comparing hashing algorithms ----------------
    key = '27914536'
    fold = lambda s: sum(int(s[i:i + 2]) for i in range(0, 8, 2))
    k2 = '45279136'
    assert fold(key) == 199 and fold(k2) == 199 and fold('99999999') == 396
    A(CALC, 1780, 'SAM C2 Q4', 'a new algorithm to apply from its description, then its weakness, as in the specimen',
      'A delivery company gives each parcel an 8 digit tracking number. The address of a parcel\'s record is found by folding: the number is split into four 2 digit numbers, these are added together, and the total MOD 100 is the address.',
      ('a', 'Calculate the address for the tracking number %s. You must show your working.' % key, S(2, '27 + 91 + 45 + 36 = %d' % fold(key), '%d MOD 100 = %d' % (fold(key), fold(key) % 100))),
      ('b', 'Give another tracking number, using the same digits, that has the same address. Explain why this happens.', S(2, 'the same pairs in a different order, for example %s' % k2, 'the order in which numbers are added does not change the total')),
      ('c', 'The company has 40,000 parcels in its system each day. Explain why this algorithm is not suitable.', S(2, 'it can only produce 100 different addresses (0 to 99)', 'so about 400 parcels would share each address and nearly every record would cause a collision')))
    wa, wb = 'PART', 'TRAP'
    tot = lambda s: sum(codes(s)); wt = lambda s: sum((i + 1) * c for i, c in enumerate(codes(s)))
    M = 97
    assert tot(wa) == tot(wb) == 311 and wt(wa) % M != wt(wb) % M
    A(CALC, 1820, '2023 C2 Q6', 'the 2023 character code hash repaired: the learner calculates both versions and explains the difference',
      'A spelling game stores words in a hash table with 97 locations. The character codes needed are shown in Figure 1.\nAlgorithm 1: add the character codes of the letters, then take the total MOD 97.\nAlgorithm 2: multiply each character code by the position of the letter in the word (1 for the first letter, 2 for the second and so on), add the results, then take the total MOD 97.',
      ('a', 'Explain, without a calculation, why algorithm 1 gives the same address for the words PART and TRAP.', S(1, 'the words contain the same letters, so the total of the codes is the same')),
      ('b', 'Use algorithm 2 to calculate the addresses for PART and TRAP. You must show your working.', S(4, *[r for w in (wa, wb) for r in ('%s: %s = %d' % (w, ' + '.join('%d x %d' % (i + 1, c) for i, c in enumerate(codes(w))), wt(w)), '%d MOD 97 = %d' % (wt(w), wt(w) % M))])),
      ('c', 'Explain why algorithm 2 is the better choice for this game.', S(2, 'the address depends on the order of the letters as well as the letters used', 'so words made from the same letters are usually given different addresses, and there are fewer collisions')),
      diagram=code_fig(wa + wb))
    ids = [1250, 1300, 1350, 1475]
    a50, a47 = [k % 50 for k in ids], [k % 47 for k in ids]
    assert a50 == [0, 0, 0, 25] and len(set(a47)) == 4, a47
    A(CALC, 1800, '2020 C2 Q10', 'the 2020 idea of a modulus that shares a factor with the keys, but the pattern has to be spotted from results',
      'A theatre numbers its product codes in steps of 25, for example 1250, 1275, 1300. The records are stored in a hash table. Two hashing algorithms are considered: code MOD 50 and code MOD 47.',
      ('a', 'Calculate the address of each of the codes %s with both algorithms.' % ', '.join(map(str, ids)), S(4, 'MOD 50: %s' % ', '.join('%d gives %d' % x for x in list(zip(ids, a50))[:2]), 'MOD 50: %s' % ', '.join('%d gives %d' % x for x in list(zip(ids, a50))[2:]),
        'MOD 47: %s' % ', '.join('%d gives %d' % x for x in list(zip(ids, a47))[:2]), 'MOD 47: %s' % ', '.join('%d gives %d' % x for x in list(zip(ids, a47))[2:]))),
      ('b', 'State the number of different addresses that MOD 50 can produce for these product codes, giving a reason.', S(2, '2 (addresses 0 and 25)', 'because every code is a multiple of 25, so the remainder when it is divided by 50 is always 0 or 25')),
      ('c', 'Explain why MOD 47 is more suitable, even though the table is smaller.', S(2, '47 is prime and shares no factor with 25', 'so the codes are spread over all 47 locations and there are fewer collisions')))
    A(TH, 1840, 'SAM C2 Q4', 'three algorithms to reject or accept with a reason for each; "random" is the trap',
      'A police force stores records of vehicles by registration number, for example KD19 XWB. The hash table has 100,000 locations. Three hashing algorithms have been suggested.\nAlgorithm A: the position in the alphabet of the first letter.\nAlgorithm B: a random number from 0 to 99,999.\nAlgorithm C: a calculation that uses the code and position of every character, followed by MOD 100,000.',
      ('a', 'Explain why algorithm A is not suitable.', S(2, 'it can give only 26 different addresses', 'so nearly all of the 100,000 locations would never be used and there would be a very large number of collisions')),
      ('b', 'Explain why algorithm B is not suitable.', S(2, 'it would give a different address each time it was used for the same registration number', 'so a record could not be found again after it had been stored', '!Do not accept "it causes collisions" alone.')),
      ('c', 'Explain why algorithm C is suitable.', S(2, 'it always gives the same address for the same registration number, and that address is in the range 0 to 99,999', 'using every character spreads similar registration numbers across the table, which reduces collisions')),
      ('d', 'Explain why collisions can still occur with algorithm C.', S(1, 'there are many more possible registration numbers than locations, so some must share an address')))
    A(TH, 1720, '2020 C2 Q10', 'judging an algorithm from evidence, with the marks in using the figures',
      'A programmer tests three hashing algorithms by adding the same 1,000 records to a hash table with 1,500 locations. The results are shown in Figure 1.',
      ('a', 'State which algorithm should be used, giving two reasons based on the figures.', S(3, 'algorithm Q', 'it has far fewer collisions than P (212 compared with 640)', 'it takes much less time to calculate than R, although R has only slightly fewer collisions', '!No marks for the reasons unless figures or a comparison are used.')),
      ('b', 'Explain why a table of 1,500 locations was used for 1,000 records.', S(2, 'the spare locations make it less likely that a new key hashes to a full location', 'so there are fewer collisions, and searches stay short')),
      ('c', 'Describe one disadvantage of using a much larger table, such as 100,000 locations.', S(1, 'most of the memory is reserved but never used')),
      diagram=svg_tables([('Test results', ['Algorithm', 'Collisions', 'Time to calculate one address (microseconds)'], [['P', '640', '0.2'], ['Q', '212', '0.3'], ['R', '205', '9.0']])]))

    # ---------------- why hash at all ----------------
    A(TH, 1620, '2023 C2 Q6', 'the 2 mark purpose of 2023 with one easy MOD calculation: the way in to the topic',
      'A museum stores a record for each of its exhibits in a hash table with 97 locations. The key is the exhibit number and the address is calculated as: exhibit number MOD 97.',
      ('a', 'Calculate the address of exhibit number 4173.', S(1, '4173 MOD 97 = %d' % (4173 % 97))),
      ('b', 'Explain the purpose of the hashing algorithm.', S(2, 'it carries out a calculation on the key', 'to give the address where the record is stored, so the record can be found without searching')),
      ('c', 'Explain what is meant by a collision, giving another exhibit number that would collide with 4173.', S(2, 'two different keys give the same address', 'for example exhibit number %d, because %d MOD 97 = %d' % (4173 + 97, 4173 + 97, 4173 % 97), '!Accept any number that differs from 4173 by a multiple of 97.')))
    A(TH, 1660, '2023 C2 Q6', 'a comparison of two ways of using a key, needing one simple estimate',
      'A club has 900 members. Each has an 8 digit membership number. A programmer suggests storing each member\'s record in an array, using the membership number itself as the index.',
      ('a', 'Explain why this is not a sensible use of memory.', S(2, 'the array would need 100 million locations (00000000 to 99999999)', 'but only 900 would be used')),
      ('b', 'Explain how a hash table solves this problem.', S(2, 'a hashing algorithm turns the 8 digit number into a much smaller range of addresses', 'so a table with a little more than 900 locations is enough')),
      ('c', 'State one problem that the hash table has which the array does not, and name one method of dealing with it.', S(2, 'two membership numbers can give the same address (a collision)', 'linear probing, chaining or an overflow area')))
    A(TH, 1640, '2024 C1 Q1', 'using a key and value structure; a banker, as in the C1 papers, once the key is used and not a position',
      'A program stores the number of each type of drink sold in a hash table named sales. The key is the name of the drink and the value is the number sold. It contains:\ntea 45, coffee 112, cola 38, water 20.',
      ('a', 'State the value of sales["coffee"].', S(1, '112')),
      ('b', 'Write statements to:\n- record that one more cola has been sold\n- add a new drink, juice, of which 6 have been sold.', S(2, 'sales["cola"] = sales["cola"] + 1', 'sales["juice"] = 6', '!Do not accept sales[2] or any other position number.')),
      ('c', 'Explain what happens inside the hash table when sales["water"] is read.', S(3, 'the key "water" is passed to the hashing algorithm', 'which calculates the address (index) of the entry', 'the key stored there is checked, in case of a collision, and its value is returned')),
      ('d', 'Explain why a hash table is a poor choice if the drinks often have to be listed in alphabetical order.', S(1, 'the entries are stored in the order of their hashed addresses, so the keys would have to be sorted each time')))
    N = 60000
    bs = math.floor(math.log2(N)) + 1
    assert bs == 16
    A(TH, 1800, '2019 C2 Q8', 'the fixed or variable record comparison of 2019 changed to search methods, with a number to support it',
      'An airline keeps %s frequent flyer records in main memory. They can be stored in an array sorted by membership number and found using a binary search, or in a hash table.' % format(N, ','),
      ('a', 'State the largest number of records that a binary search would have to examine to find one record.', S(1, '%d, because 2^15 = 32,768 is less than 60,000 and 2^16 = 65,536 is more' % bs)),
      ('b', 'Compare the two methods for finding a record and for adding a new record.', S(4, 'finding: the hash table usually goes straight to the record, whereas the binary search examines up to %d records' % bs, 'finding: the time for the hash table does not depend on the number of records unless there are many collisions, whereas the binary search takes longer as the array grows',
        'adding: the hash table stores the record at its calculated address', 'adding: in the sorted array, all of the records after the new one must be moved to make space', '!Award a maximum of 2 marks if only finding or only adding is considered.')),
      ('c', 'Describe a task for which the sorted array would be the better choice.', S(2, 'producing a list of members in order, or finding every member in a range of numbers', 'because the records are already in order, but in a hash table they are scattered')))
    A(TH, 1840, '2019 C2 Q8', 'choosing file organisation for two uses of the same kind of data; Autumn 2020 examiners named this as weak',
      'A city car park uses cameras to read number plates. When a car leaves, its record must be found within one second so that the barrier can open. At the end of each month, a bill is produced for every one of the 20,000 season ticket holders.',
      ('a', 'Explain why a random access file, using a hashing algorithm, is suitable for finding the record when a car leaves.', S(3, 'the number plate is hashed to give the address of the record', 'the record is read directly without reading the ones before it', 'so the time is very short and does not increase much as the file grows, which meets the one second limit')),
      ('b', 'Explain why a sequential file would be more suitable for producing the monthly bills.', S(3, 'every record must be processed (the hit rate is very high)', 'reading the records one after another in key order is faster than calculating an address and moving to a new position for each', 'no space is wasted on empty addresses, and no overflow area has to be searched')),
      ('c', 'Suggest how both needs could be met with one file.', S(1, 'use an indexed sequential file, which can be read in order or accessed through its index')))

    # ---------------- passwords and checks ----------------
    A(TH, 1840, '2023 C2 Q6', 'a purpose of hashing applied to a stolen table; the salt has to be explained, not named',
      'A company stores a hash of each user\'s password and not the password itself. Part of a table stolen by an attacker is shown in Figure 1.',
      ('a', 'Explain what the attacker can learn from the table about the passwords of users adavis and mokafor.', S(2, 'they have the same password', 'because the same input always gives the same hash')),
      ('b', 'Explain how the attacker could find the password of a user who has chosen a common word, even though a hash cannot be reversed.', S(2, 'calculate the hash of each word in a list of common passwords (or use a table already calculated)', 'and compare the results with the stolen hashes until one matches')),
      ('c', 'The company decides to add a different random value (a salt) to each password before it is hashed. The salt is stored with the hash. Explain how this improves security.', S(3, 'two users with the same password now have different hashes', 'a table of hashes calculated in advance is useless, because it does not include the salts', 'so the attacker must repeat the whole attack separately for every user')),
      diagram=svg_tables([('Users', ['Username', 'Password hash'], [['adavis', '7C41E9'], ['blin', '03FA6D'], ['mokafor', '7C41E9'], ['tshaw', 'B8820E']])]))
    A(TH, 1800, '2023 C2 Q6', 'why a hash cannot prove two files are the same: a point most answers get backwards',
      'A photo storage service calculates a 64-bit hash of every photograph that is uploaded. If the hash is already in its table, the service assumes that the photograph has been uploaded before and does not store it again.',
      ('a', 'Explain why the service compares hashes and not the photographs themselves.', S(2, 'a hash is a short, fixed length value, whereas a photograph may be several megabytes', 'so it can be looked up in a hash table far faster than comparing every byte of every stored photograph')),
      ('b', 'Two photographs have different hashes. State what this shows.', S(1, 'the photographs are definitely different')),
      ('c', 'Two photographs have the same hash. Explain why the service should not assume that they are identical, and describe what it should do.', S(3, 'there are more possible photographs than 64-bit values', 'so two different photographs can have the same hash (a collision)', 'the two files should be compared byte by byte before the new one is discarded')),
      ('d', 'Explain what will happen if a user changes the brightness of a photograph slightly and uploads it again.', S(1, 'its data has changed, so it will have a different hash and be stored as a new photograph')))
    by = [72, 101, 201, 54]; cs = sum(by) % 256; ch2 = [72, 100, 201, 54]; sw = [101, 72, 201, 54]
    assert sum(by) == 428 and cs == 172 and sum(ch2) % 256 == 171 and sum(sw) % 256 == cs
    A(CALC, 1760, '2020 C2 Q10', 'MOD used for error checking, with a case it misses to be explained',
      'Before a block of data is sent across a network, a checksum is calculated: the values of the bytes are added together and the total MOD 256 is sent with the block. A block contains the values %s.' % ', '.join(map(str, by)),
      ('a', 'Calculate the checksum. You must show your working.', S(2, '%s = %d' % (' + '.join(map(str, by)), sum(by)), '%d MOD 256 = %d' % (sum(by), cs))),
      ('b', 'The second value is changed to 100 by interference. Describe how the receiver detects the error.', S(2, 'the receiver calculates its own checksum from the values it receives, which gives %d' % (sum(ch2) % 256), 'this does not match the checksum sent, so it asks for the block to be sent again')),
      ('c', 'Give an example of an error that this checksum would not detect, explaining why.', S(2, 'two values swapped, for example %s' % ', '.join(map(str, sw)), 'the total is the same whatever the order, so the checksum still matches', '!Accept any other changes that leave the total the same.')))

    # ---------------- algorithms ----------------
    fn = ['declare function getAddress(codes, n)', 'total = 0', 'for i = 0 to n - 1', '    total = (total * 3 + codes[i]) MOD 50', 'next i', 'return total', 'End Function']
    call = lambda c: (lambda g: g['r'])(pseudo.run(fn, call='r = getAddress(%r, %d)' % (c, len(c))))
    x1, x2 = codes('CAB'), codes('BAC')
    r1, r2 = call(x1), call(x2)
    steps, tt = [], 0
    for c in x1:
        nt = (tt * 3 + c) % 50; steps.append('(%d x 3 + %d) MOD 50 = %d' % (tt, c, nt)); tt = nt
    assert tt == r1 and r1 != r2
    A(CALC, 1820, '2023 C2 Q9', 'a function to read and trace like the 2023 cipher, with the total carried through each pass',
      'The function below is a hashing algorithm. The array codes contains the character codes of a key and n is the number of characters.\nThe character codes are A = 65, B = 66 and C = 67.',
      ('a', 'Trace the function for the key CAB. Show the value of total at the end of each pass of the loop.', S(3, *['pass %d: %s' % (i + 1, s) for i, s in enumerate(steps)])),
      ('b', 'State the number of locations the hash table should have, giving a reason.', S(2, '50', 'because MOD 50 always gives a result from 0 to 49')),
      ('c', 'The key BAC gives the address %d. Explain why it is different from the address for CAB although the letters are the same.' % r2, S(2, 'the total is multiplied by 3 before each new code is added', 'so the effect of each letter depends on its position in the key')),
      code=['function getAddress(codes, n)'] + ['    ' + l for l in fn[1:-1]] + ['end function'])
    ins = ['declare function store(key)', 'address = key MOD size', 'count = 0', 'while table[address] <> 0 AND count < size', '    address = (address + 1) MOD size', '    count = count + 1', 'end while',
           'if count = size then', '    return FALSE', 'else', '    table[address] = key', '    return TRUE', 'end if', 'End Function']
    env = {'table': [0] * 5, 'size': 5}
    g = pseudo.run(ins, env=env, call='r = [store(k) for k in (13, 8, 23, 4, 11, 99)]')
    assert g['r'] == [True] * 5 + [False] and env['table'] == [23, 4, 11, 13, 8]
    A(TH, 1960, '2020 C1 Q10', 'an algorithm from a description; writing an algorithm from memory scored 42% on the 2023 paper, and the wrap round and the full table are easy to forget',
      'An array named table has size elements, numbered from 0, and is used as a hash table. An element containing 0 is free. The address of a key is key MOD size. If the location is not free, the next locations are tried in turn, and after the last location the search continues from location 0.\nWrite an algorithm, using pseudo-code, for a function that stores a key in the table. The function should return TRUE if the key is stored and FALSE if the table is full.',
      scheme=S(7, 'calculates the first address: key MOD size', 'a loop that continues while the location is not free', 'moves to the next address', 'goes from the last location back to 0, for example with MOD size', 'a count or other test that stops the loop when every location has been tried', 'stores the key in the free location and returns TRUE', 'returns FALSE when the table is full',
        '!Any working solution is accepted.'),
      expl='Model answer:\n' + '\n'.join(['function store(key)'] + ['    ' + l for l in ins[1:-1]] + ['end function']))
    bad = ['declare function find(key)', 'address = key MOD size', 'while table[address] <> key', '    address = address + 1', 'end while', 'return address', 'End Function']
    T = [40, 0, 0, 13, 23]
    assert pseudo.run(bad, env={'table': T, 'size': 5}, call='r = find(23)')['r'] == 4
    try: pseudo.run(bad, env={'table': T, 'size': 5}, call='find(8)'); assert False
    except RuntimeError as err: assert 'index' in str(err)
    A(TH, 1900, '2023 C2 Q9', 'faults have to be found by running the algorithm, first for a key that works and then for one that does not',
      'The function below searches a hash table that uses linear probing. The array table has 5 elements, numbered 0 to 4, so size is 5. An element containing 0 is empty. The table contains:\ntable[0] = 40, table[1] = 0, table[2] = 0, table[3] = 13, table[4] = 23.',
      ('a', 'State the value returned by find(23), and explain how it is reached.', S(2, '4', '23 MOD 5 = 3, but table[3] holds 13, so the address is increased to 4, where 23 is found')),
      ('b', 'Explain what happens when find(8) is called.', S(3, '8 MOD 5 = 3 and neither table[3] nor table[4] holds 8', 'the address then becomes 5', 'which is outside the array, so an error occurs and the program stops')),
      ('c', 'Describe the changes needed so that the function works correctly for every key.', S(3, 'wrap round to the start of the table: address = (address + 1) MOD size', 'stop the loop when an empty element (0) is reached', 'count the locations tried, so the loop also stops when the table is full', 'return a value such as -1 to show that the key was not found')),
      code=['function find(key)'] + ['    ' + l for l in bad[1:-1]] + ['end function'])

    # ---------------- banded essays ----------------
    A(TH, 1950, '2021 C2 Q12', 'three separate uses of one idea joined into an argument; hash suitability was named as weak by examiners in Autumn 2020',
      'Hashing is used to store records in files, to protect passwords and to check that files have not been changed.\nDiscuss why hashing is suitable for each of these purposes, and what makes a hashing algorithm good or poor for each one.' + SYN,
      scheme=essay(9, 'The best answers show that a good algorithm for one purpose may be a poor one for another.',
        'files: the key is turned into an address, so a record is found directly without a search', 'files: the algorithm must be quick to calculate and always give the same address for the same key', 'files: it should use every part of the key and spread records evenly, to reduce collisions', 'files: collisions are expected and can be dealt with by probing, chaining or an overflow area',
        'files: a poor example is one that ignores the part of the key that varies', 'passwords: only the hash is stored, so a stolen table does not reveal the passwords', 'passwords: the algorithm must be one way, so the password cannot be calculated from the hash', 'passwords: a slow algorithm is better, because it makes a brute force attack take longer',
        'passwords: a salt stops equal passwords from having equal hashes', 'file checks: the hash is recalculated and compared with the original', 'file checks: a small change to the file must give a completely different hash', 'file checks: collisions must be almost impossible, so the hash is long, for example 256 bits',
        'a simple MOD algorithm suits a file but would be useless for passwords, because keys with the same hash are easy to find'))
    A(TH, 1970, '2019 C2 Q13', 'a report that weighs three file organisations against stated needs; file access items score 28 to 51%',
      'An ambulance service is designing a system that holds records for 2 million patients. When an emergency call is received, the operator enters the patient\'s 10 digit health number and must see the record at once. About 500 patients are added each day. Once a year, a report is produced from every record.\nWrite a report recommending how the file of patients should be organised. You should consider sequential, indexed sequential and random access organisation, and explain how your chosen method would be kept working well.' + SYN,
      scheme=essay(11, 'The best answers compare all three, link each point to the emergency call, the 500 additions or the yearly report, and justify the choice.',
        'sequential: on average half of the 2 million records would be read, which is far too slow for a call', 'sequential: suits the yearly report, because every record is processed', 'sequential: adding records means copying the whole file, although the daily additions could be processed as a batch', 'indexed sequential: the index leads quickly to the right block, and the file can also be read in order',
        'indexed sequential: several index reads are needed, and the overflow areas need reorganising as records are added', 'random access: the health number is hashed to an address and the record is read directly, usually in one access', 'random access: the time does not grow with the size of the file, so it suits an emergency',
        'the hashing algorithm should use all 10 digits and spread the records evenly, for example with a prime modulus', 'the file should have many more addresses than records, to keep collisions low', 'collisions are stored in an overflow area or the next free address', 'as patients are added the overflow grows and access slows',
        'so the file must be reorganised from time to time: a larger file, a new modulus and every record hashed again', 'the reorganisation is done on a copy, so that calls can still be answered', 'the yearly report is not urgent, so slower processing of a random access file is acceptable'))
