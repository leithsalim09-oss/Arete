"""Hashing for direct access files and hash tables: twins of 2023 Q6 (MOD of a character code total, two keys that
collide), Oct 2020 Q10 (a MOD hash that ignores the part of the key that varies) and SAM Q4(b) (mid-square against
last two digits). Every total, address and square is computed here."""
import random
from core import svg_tables, pts

TOPIC = 'Hash tables'
CALC, TH = 'Hashing calculations', 'Hashing and collisions'

def ascii_fig(chars):
    cs = sorted(set(chars))
    return svg_tables([('Character codes', ['Character'] + cs, [['Code'] + [str(ord(c)) for c in cs]])])

def g_mod(rng):
    while True:
        m = rng.choice([31, 37, 41, 43, 47, 53])
        L = rng.choice([4, 5])
        mk = lambda: ''.join(rng.choice('ABCDEFGHKMNPRSTW') for _ in range(L - 1)) + rng.choice('23456789')
        a = mk()
        ta = sum(map(ord, a))
        for _ in range(4000):
            b = mk()
            tb = sum(map(ord, b))
            if b != a and tb % m == ta % m and tb != ta: break
        else: continue
        break
    return m, a, b, ta, tb

def g_suffix(rng):
    suf = rng.choice(['26', '27', '30', '31'])
    digits = rng.choice([4, 5])
    code = str(rng.randint(10 ** (digits - 1), 10 ** digits - 1))
    key = int(code + suf)
    size = 1000
    return suf, digits, code, key, size

def register(B):
    rng = random.Random(77)
    for i in range(12):
        m, a, b, ta, tb = g_mod(rng)
        fig = ascii_fig(a + b)
        stem = ('A sports club stores its records in a direct access file. The position of each record is calculated from its key using the hashing algorithm:\nPosition K = T MOD %d\nwhere T is the total of the character codes of the key. The codes needed are shown in Figure 1.' % m)
        parts = [('a', 'Describe the purpose of a hashing algorithm.', pts(['a mathematical function applied to a key', 'that turns data of any length into a fixed length value, used here as the address of the record'], 2)),
                 ('b', 'Calculate the value of K for the keys %s and %s. You must show your working.' % (a, b),
                  [['1', '%s: T = %s = %d' % (a, ' + '.join(str(ord(c)) for c in a), ta)], ['1', 'K = %d MOD %d = %d' % (ta, m, ta % m)], ['1', '%s: T = %s = %d' % (b, ' + '.join(str(ord(c)) for c in b), tb)], ['1', 'K = %d MOD %d = %d' % (tb, m, tb % m)]]),
                 ('c', 'Describe two ways in which both records could be stored.', pts(['store the second record in the next free position (linear probing)', 'chain the records with a linked list from position %d' % (ta % m), 'put the second record in an overflow area, with a pointer from position %d' % (ta % m)], 2))]
        B.add(TOPIC, CALC, stem.replace('A sports club', rng.choice(['A sports club', 'A garden centre', 'A recruitment agency', 'A pharmacy', 'A car dealer', 'A school library'])), parts=parts, source='2023 C2 Q6', style='exam', rating=1760, tpl='hash_mod', diagram=fig,
              explanation='Both keys give K = %d: a collision. MOD gives the remainder after dividing by %d, so %d = %d x %d + %d.' % (ta % m, m, ta, ta // m, m, ta % m))
        B.add(TOPIC, CALC, 'Records are stored in a direct access file at Position K = T MOD %d, where T is the total of the character codes of the key (Figure 1).\nCalculate the position of the record with key %s.' % (m, a),
              scheme=[['1', 'T = %d' % ta], ['1', 'K = %d' % (ta % m)]], style='skill', rating=1640, tpl='hash_mod_skill', diagram=ascii_fig(a))
    for i in range(6):
        suf, digits, code, key, size = g_suffix(rng)
        other = str(rng.randint(10 ** (digits - 1), 10 ** digits - 1)) + suf
        B.add(TOPIC, CALC, 'A company stores up to %d product records in a direct access file with a separate overflow area. Each key is a %d digit product code followed by the two digits %s, for example %s. The address of a record is calculated as: key MOD %d.' % (size, digits, suf, key, size),
              parts=[('a', 'Calculate the address of the record with key %s.' % other, [['1', '%s MOD %d = %d' % (other, size, int(other) % size)]]),
                     ('b', 'Explain why this hashing algorithm is unsuitable.', pts(['every key ends in %s, so the address always ends in %s' % (suf, suf[-1] if False else suf), 'so only 10 of the %d addresses can ever be used' % size, 'there will be very many collisions', 'records go to the overflow area, which must be searched serially, so access is slow'], 3)),
                     ('c', 'Suggest a better hashing algorithm for these keys.', [['1', 'a suitable change, for example (key DIV 100) MOD %d, which removes the %s before the remainder is taken' % (size, suf)], ['1', 'reason: the address now depends on digits that change from key to key, so the records are spread over the whole file'], ['', 'Also accept key MOD 997: 997 is prime, so it shares no factor with 100 and keys that all end in %s still give different remainders.' % suf]])],
              source='2020 C2 Q10', style='exam', rating=1780, tpl='hash_suffix',
              explanation='%s MOD %d keeps the last three digits, and two of them are always %s.' % (other, size, suf))
    for i in range(6):
        while True:
            a = rng.choice([x for x in range(110, 899) if x % 10])
            b = a + 100 * rng.randint(1, 3)
            sa, sb = str(a * a).zfill(6), str(b * b).zfill(6)
            if b < 1000 and sa[2:4] != sb[2:4]: break
        B.add(TOPIC, CALC, 'Two hashing algorithms are being considered for three digit keys.\nAlgorithm 1: square the key, write the result as six digits (adding leading zeros if needed) and take the middle two digits.\nAlgorithm 2: square the key and take the right-hand two digits.',
              parts=[('i', 'Use algorithm 1 to calculate the hash values of the keys %d and %d.' % (a, b), [['1', '%d^2 = %s, hash %s' % (a, sa, sa[2:4])], ['1', '%d^2 = %s, hash %s' % (b, sb, sb[2:4])]]),
                     ('ii', 'Use algorithm 2 to calculate the hash values of the same two keys.', [['1', '%d: hash %s' % (a, sa[4:])], ['1', '%d: hash %s' % (b, sb[4:])]]),
                     ('iii', 'Discuss which algorithm is better.', [['1', 'algorithm 2 is weaker: keys whose last two digits are the same, like %d and %d, always give the same hash (they collide)' % (a, b)], ['1', 'algorithm 1 uses the middle of the square, which depends on every digit of the key, so it spreads keys out more evenly']])],
              source='SAM C2 Q4', style='exam', rating=1740, tpl='hash_square')
    th = [
        ('Explain what is meant by a collision in a hash table and describe two ways collisions can be handled.', [['1', 'two different keys give the same hash value (address)'], ['', 'One mark for each method and one for its description, up to a maximum of 4.'], ['1', 'open addressing (linear probing)'], ['1', 'the record is put in the next free position, searched for in the same way'], ['1', 'chaining'], ['1', 'each position holds a linked list of all the records that hash to it'], ['ALT 1', 'overflow area: the record goes to a separate area, found by a serial search']], '2023 C2 Q6', 1700),
        ('Describe the features of a good hashing algorithm.', pts(['it is quick to calculate', 'it gives an even spread of addresses over the whole table', 'it gives few collisions', 'it always gives the same address for the same key', 'it uses every part of the key'], 3), '2020 C2 Q10', 1680),
        ('A website stores the hash of each user\'s password rather than the password itself. Explain how a password is checked when a user logs in, and why storing hashes is more secure.', [['1', 'the password typed in is hashed with the same algorithm'], ['1', 'the result is compared with the stored hash; if they match the user is let in'], ['1', 'the real password is never stored, so if the database is stolen the passwords cannot be read'], ['1', 'a hash cannot be reversed to give the password']], '2023 C2 Q6', 1720),
        ('Explain how comparing hash values can show that a downloaded file has not been changed.', [['1', 'the publisher gives the hash of the original file'], ['1', 'the same hashing algorithm is run on the downloaded file'], ['1', 'if the two hashes are the same the file has not been changed or corrupted; a change of even one bit gives a different hash']], '2023 C2 Q6', 1700),
        ('Explain why a hash table can find a record faster than a linear search of a list.', [['1', 'the address is calculated directly from the key, so the record is read in one step'], ['1', 'a linear search may have to read every item, so its time grows with the size of the list']], '2023 C2 Q6', 1600),
        ('Explain why a hash table becomes slower when it is nearly full.', [['1', 'more keys collide'], ['1', 'so more probing or longer chains must be searched before the record is found'], ['ALT 1', 'the table should be made bigger and the records rehashed']], '2023 C2 Q6', 1680),
    ]
    for i, (q, rows, src, r) in enumerate(th):
        B.add(TOPIC, TH, q, scheme=rows, source=src, style='exam', rating=r, tpl='hash_th%d' % i)
