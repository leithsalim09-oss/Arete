"""Cyber security, second set: applied, multi-part questions and banded essays for the February 2027 Component 2 mock.
Shapes come from 2019, Oct 2020, Oct 2021, 2023, June 2026 (examiner report) and the specimen. Every key, cipher text,
shared secret, firewall decision and time is computed below, the injected SQL is run on SQLite and the log-in
algorithm is run by pseudo.py."""
import sqlite3
from collections import Counter
import pseudo
from core import svg_tables
from more import S, Set, essay, SYN
from t_sec import caesar

CRYPT, THREAT, PROT, ESSAY = 'Cryptography', 'Threats and malware', 'Protecting data', 'Extended answers'

def columnar(text, cols):
    """written in rows, read down the columns"""
    return ''.join(text[i::cols] for i in range(cols))

def register(B):
    A = Set(B, 'Cyber security', 'sec2').add

    # ---------------- cryptography ----------------
    n, e, d, m = 33, 3, 7, 29
    c = pow(m, e, n)
    assert c == 2 and pow(c, d, n) == m and all(pow(pow(x, 3, 55), 27, 55) == x for x in range(55))
    A(CRYPT, 1840, '2020 C2 Q11', 'the 2020 sums plus choosing the right key first, which is the idea learners miss',
      'Amir and Beth use a simple form of asymmetric encryption. Each has a public key (e, n) and a private key (d, n), shown in Figure 1. A value m is encrypted as c = m^e MOD n and decrypted as m = c^d MOD n.\nAmir wants to send the value %d to Beth so that only Beth can read it.' % m,
      ('a', 'State which key Amir should use to encrypt the value, giving a reason.', S(2, 'Beth\'s public key', 'because only Beth has the private key that can decrypt it', '!No reason mark if Amir\'s key is chosen.')),
      ('b', 'Encrypt the value %d. You must show your working.' % m, S(2, '%d^%d = %d' % (m, e, m ** e), '%d MOD %d = %d' % (m ** e, n, c))),
      ('c', 'Show that Beth can recover the original value.', S(2, '%d^%d = %d, using her private key' % (c, d, c ** d), '%d MOD %d = %d' % (c ** d, n, m))),
      ('d', 'Explain why the values of n used in practice are hundreds of digits long.', S(2, 'the private key could be worked out from a small n, by finding its factors or trying every value', 'with a very large n this would take far too long with any computer available')),
      diagram=svg_tables([('Keys', ['Person', 'Public key (e, n)', 'Private key (d, n)'], [['Amir', '(3, 55)', '(27, 55)'], ['Beth', '(%d, %d)' % (e, n), '(%d, %d)' % (d, n)]])]),
      expl='Encrypt for a person with that person\'s public key. %d = %d x %d + %d.' % (m ** e, m ** e // n, n, c))
    g, p, a, b = 5, 23, 7, 3
    X, Y = pow(g, a, p), pow(g, b, p); K = pow(Y, a, p)
    assert K == pow(X, b, p) and len({g, p, a, b, X, Y, K}) == 7  # a private value must never equal a number that is sent
    A(CRYPT, 1880, '2026 C2 Q9', 'in 2026 the sums scored 69% but the purpose only 35%: four marks of routine sums and five for the purpose and its limits, so a top A',
      'Two computers use Diffie-Hellman key exchange. They agree the public values g = %d and p = %d. Computer 1 chooses the private value %d and computer 2 chooses the private value %d. Each sends the other the result of g^(private value) MOD p.' % (g, p, a, b),
      ('a', 'Calculate the two values that are sent.', S(2, 'computer 1 sends %d^%d MOD %d = %d MOD %d = %d' % (g, a, p, g ** a, p, X), 'computer 2 sends %d^%d MOD %d = %d MOD %d = %d' % (g, b, p, g ** b, p, Y))),
      ('b', 'Show that both computers obtain the same shared key.', S(2, 'computer 1: %d^%d MOD %d = %d' % (Y, a, p, K), 'computer 2: %d^%d MOD %d = %d' % (X, b, p, K))),
      ('c', 'An attacker records everything that is sent. Explain why the attacker cannot easily find the shared key.', S(3, 'the attacker sees g, p and the two values sent (%d, %d, %d and %d)' % (g, p, X, Y), 'but the private values are never sent, and one of them is needed to calculate the key',
        'finding a private value from g, p and the result means reversing the power MOD p, which is not practical when p is very large')),
      ('d', 'Explain why the shared key is then used with symmetric encryption, rather than sending all of the data with asymmetric encryption.', S(2, 'symmetric encryption is much faster, so it suits large amounts of data', 'and the usual weakness of symmetric encryption, sharing the key safely, has already been solved')),
      expl='The purpose in one sentence: two computers agree a shared secret over an insecure channel without ever sending the secret or their private values.')
    A(CRYPT, 1860, '2020 C2 Q11', 'joins both kinds of encryption in one process; comparing them scored 29 to 35%',
      'A customer connects to an online bookshop using HTTPS. The browser first checks the shop\'s digital certificate. Asymmetric encryption is used at the start of the connection, and symmetric encryption is used for the rest of it.',
      ('a', 'Explain the purpose of checking the digital certificate.', S(2, 'it shows that the public key really belongs to the bookshop and not to a fake site', 'because the certificate has been signed by a trusted certificate authority')),
      ('b', 'Explain how the browser and the shop can use the shop\'s public and private keys to share a session key.', S(3, 'the browser generates a random session key', 'it encrypts the session key with the shop\'s public key and sends it', 'only the shop can decrypt it, using its private key, so both now have the same session key',
        '!Also accept a correct description of the two computers agreeing the key by Diffie-Hellman, signed with the shop\'s private key.')),
      ('c', 'Explain why the rest of the connection uses the session key.', S(2, 'one key encrypts and decrypts, which needs much less processing than asymmetric encryption', 'so pages load quickly and the shop\'s server can deal with many customers at once')),
      ('d', 'A new session key is made for every connection. Explain why this improves security.', S(1, 'if one session key is discovered, only the data from that connection can be read')))
    msg, k = 'MEET THE ENGINEER AT THE GATE', 7
    ct = caesar(msg, k)
    top = Counter(ct.replace(' ', '')).most_common(1)[0]
    assert top == ('L', 8) and caesar(ct, -k) == msg
    A(CRYPT, 1780, '2023 C2 Q9', 'the Caesar cipher attacked rather than traced; the wrap-round is still needed',
      'The following message, encrypted with a Caesar cipher, has been intercepted:\n%s\nThe letter used most often in English text is E.' % ct,
      ('a', 'Explain how the attacker can use this fact to find the shift, and state the shift.', S(3, 'count how many times each letter appears in the cipher text', 'the letter used most often is L, which probably stands for E', 'E to L is a shift of %d' % k)),
      ('b', 'Decrypt the first two words of the message.', S(1, 'MEET THE')),
      ('c', 'Give another method of breaking this cipher that does not depend on the frequency of the letters.', S(2, 'try every possible shift (brute force) and see which one gives readable text', 'there are only 25 possible shifts, so this is very quick')),
      ('d', 'A second cipher replaces each letter with another letter chosen at random. Explain why frequency analysis can still be used against it.', S(2, 'each letter is always replaced by the same letter', 'so the pattern of common and rare letters is still present in the cipher text')))
    pt = 'OK'; key = [0b01101100, 0b10010011]
    bits = lambda v: format(v, '08b')
    cb = [ord(ch) ^ kk for ch, kk in zip(pt, key)]
    assert ''.join(chr(x ^ kk) for x, kk in zip(cb, key)) == pt
    A(CRYPT, 1820, 'SAM C2 Q2', 'the specimen XOR trace used as a cipher, with the conditions that make it secure',
      'The message OK is to be encrypted using a Vernam cipher. The character codes are O = %s and K = %s. The key is %s.' % (bits(ord('O')), bits(ord('K')), ' '.join(map(bits, key))),
      ('a', 'Calculate the cipher text, using the XOR operation.', S(2, 'O: %s XOR %s = %s' % (bits(ord('O')), bits(key[0]), bits(cb[0])), 'K: %s XOR %s = %s' % (bits(ord('K')), bits(key[1]), bits(cb[1])))),
      ('b', 'Describe how the receiver obtains the original message.', S(2, 'XOR the cipher text with the same key', 'applying XOR twice with the same value gives back the original value')),
      ('c', 'State three conditions the key must meet for the cipher to be impossible to break.', S(3, 'the key must be at least as long as the message', 'it must be truly random', 'it must be used only once', 'it must be kept secret and shared securely')),
      ('d', 'Explain why this cipher is rarely used to protect internet traffic.', S(2, 'a new key as long as all of the data would have to be sent to the receiver', 'and if there were a secure way to send the key, the message could have been sent that way instead')))
    plain, cols = 'MOVEMONEYATNOONX', 4
    tr = columnar(plain, cols)
    assert columnar(tr, 4) == plain
    A(CRYPT, 1760, '2023 C2 Q9', 'a hand cipher at the level of the 2023 trace, then a two-sided comparison',
      'In a transposition cipher the letters of a message are kept but their order is changed. The message is written in rows of %d letters in a grid, and the cipher text is read down each column in turn, starting from the left.\nThe message is MOVE MONEY AT NOON. Spaces are removed and an X is added to fill the grid.' % cols,
      ('a', 'Encrypt the message. You must show your working.', S(2, 'the grid is %s' % ' / '.join(plain[i:i + 4] for i in range(0, 16, 4)), tr)),
      ('b', 'State what the receiver must know to decrypt the message.', S(1, 'the number of columns and the order in which they were read')),
      ('c', 'Compare this cipher with a Caesar cipher.', S(3, 'a Caesar cipher changes each letter but keeps its position, whereas a transposition cipher keeps each letter but changes its position', 'counting letters reveals the shift of a Caesar cipher, but in a transposition cipher the letter counts are the same as in the message, so they reveal no shift',
        'both are symmetric, because the same key is used to encrypt and decrypt', 'both have few possible keys and can be broken quickly by a computer')))
    staff = 12
    pairs = staff * (staff - 1) // 2
    A(CRYPT, 1820, '2020 C2 Q11', 'the key distribution problem, a point in the 2020 scheme, made into a calculation and a judgement',
      'A company has %d directors. Each director must be able to send an encrypted message to any other director that no one else can read.' % staff,
      ('a', 'If symmetric encryption is used, each pair of directors needs its own key. Calculate the number of keys needed.', S(2, 'each director shares a key with %d others: %d x %d = %d' % (staff - 1, staff, staff - 1, staff * (staff - 1)), 'each key is shared by two people, so %d / 2 = %d keys' % (staff * (staff - 1), pairs))),
      ('b', 'State the number of keys needed if asymmetric encryption is used.', S(1, '%d: a public key and a private key for each director' % (2 * staff))),
      ('c', 'Discuss which type of encryption the company should use.', S(4, 'asymmetric needs fewer keys, and the public keys can be sent openly', 'with symmetric encryption every key must first be passed to the other person by a secure method', 'when a director leaves, asymmetric needs only one key pair to be withdrawn, but symmetric needs every key shared with that person to be replaced',
        'symmetric encryption is much faster, which matters for large files', 'a combination could be used: asymmetric encryption to send a symmetric key, which then encrypts the message', '!Award a maximum of 3 marks if only one type is considered.')))
    A(CRYPT, 1840, '2020 C2 Q11', 'the private key is used to encrypt here, the reverse of (a) in the 2020 question, and the parts separate secrecy from proof',
      'A hospital downloads an update for its heart monitors from the manufacturer\'s website. The file has a digital signature.',
      ('a', 'Explain how the hospital\'s computer uses the digital signature to check the file.', S(4, 'it calculates a hash of the file that has been downloaded', 'it decrypts the signature with the manufacturer\'s public key to obtain the original hash', 'it compares the two hashes',
        'if they are the same, the file has not been changed and must have been signed with the manufacturer\'s private key')),
      ('b', 'Explain why encrypting the file with the manufacturer\'s private key does not keep its contents secret.', S(1, 'anyone can decrypt it, because the public key is available to everyone')),
      ('c', 'Explain why it is important that the hospital makes this check.', S(2, 'an attacker could have replaced the file with one containing malware', 'which could stop the monitors or give false readings, putting patients in danger')),
      expl='Secrecy: encrypt with the receiver\'s public key. Proof of who sent it: sign with the sender\'s private key.')

    # ---------------- algorithm to read ----------------
    code = ['attempts = 0', 'access = FALSE', 'repeat', '    input passwordIn', '    if getHash(passwordIn) = storedHash then', '        access = TRUE', '    else', '        attempts = attempts + 1', '    end if', 'until access = TRUE OR attempts = 3',
            'if access = TRUE then', '    output "Welcome"', 'else', '    output "Account locked"', 'end if']
    go = lambda inp: pseudo.run(code, env={'getHash': lambda s: s[::-1], 'storedHash': 'terces'}, inputs=inp)['OUT']
    assert go(['a', 'b', 'secret']) == [('Welcome',)] and go(['a', 'b', 'c']) == [('Account locked',)]
    A(PROT, 1760, '2023 C2 Q9', 'same demand as the 2023 trace: describe a security algorithm, then explain one consequence',
      'The algorithm below is part of the log in process for a website. getHash returns the hash of a string.', 
      ('a', 'Describe the process carried out by this algorithm.', S(4, 'the user enters a password and its hash is calculated', 'the hash is compared with the stored hash', 'if they match, access is allowed and "Welcome" is output', 'if they do not match, a count of failed attempts is increased and the password is asked for again',
        'after three failed attempts the loop ends and "Account locked" is output')),
      ('b', 'Explain how limiting the number of attempts protects the account.', S(2, 'an attacker\'s program cannot try thousands of passwords in turn (a brute force attack)', 'as three guesses are very unlikely to include the right one')),
      ('c', 'The count is set to 0 each time the algorithm starts. Explain why this is a weakness and describe how it could be corrected.', S(2, 'an attacker can make two guesses, restart the log in page and never be locked out', 'store the number of failed attempts with the user\'s record, so it is kept between sessions')),
      code=code)

    # ---------------- threats ----------------
    A(THREAT, 1640, '2021 C2 Q12', 'recognising phishing is familiar; the marks depend on quoting the email',
      'A member of staff at a college receives this email:\n"From: IT Support <helpdesk@college-support-login.com>. Dear user, your mailbox is full and will be deleted TODAY. Click here and enter your username and password to keep your account."',
      ('a', 'Identify three features of this email that suggest it is a phishing attack.', S(3, 'the address is not the college\'s own domain', 'it is addressed to "Dear user" and not to a named person', 'it creates a sense of urgency or threat ("will be deleted TODAY")', 'it asks for a username and password through a link', '!Do not accept "it looks fake" or "bad spelling".')),
      ('b', 'Describe what the attacker could do if the member of staff follows the instructions.', S(3, 'log in to the member of staff\'s account and read or copy personal data about students', 'send convincing emails to other staff from the real account', 'use the same password to try to enter other systems', 'install malware or delete files that the account can reach')),
      ('c', 'Describe one procedure the college could introduce to reduce the risk from emails like this.', S(2, 'regular staff training, including test phishing emails', 'so that staff recognise the signs and report the email instead of clicking the link', 'a rule that IT staff never ask for a password', 'so that any request for one is known to be false')))
    A(THREAT, 1680, '2019 C2 Q13', 'each type must be identified from its behaviour, not defined from memory',
      'Three businesses have been attacked by malicious software.\nBusiness 1: a free currency converter was installed by a member of staff. It worked correctly but also copied customer files to an unknown address.\nBusiness 2: within one hour, every computer on the network was infected without any user opening a file.\nBusiness 3: a spreadsheet sent by a supplier was infected. Each time it was opened, other spreadsheets on that computer were infected.',
      ('a', 'Identify the type of malicious software used in each attack, giving a reason for each answer.', S(6, 'business 1: trojan', 'because it appeared to be useful software but carried out a hidden harmful task', 'business 2: worm', 'because it copied itself across the network without needing a user or a host file', 'business 3: virus',
        'because it was attached to a file and spread when the file was opened', '!One mark for each type and one for each reason. The reason is needed even if the type is correct.')),
      ('b', 'Explain why anti-malware software may not have detected the attack on business 2.', S(2, 'anti-malware software compares files with a list of known signatures', 'a new worm will not be on the list until the software is updated')))
    A(THREAT, 1740, '2021 C2 Q12', 'one attack followed from cause to effect to defence; naming it earns little',
      'When tickets for a music tour go on sale, the ticket company\'s website receives millions of requests from computers all over the world and stops responding. The company finds that it has been the victim of a distributed denial of service (DDoS) attack.',
      ('a', 'Describe how a distributed denial of service attack is carried out.', S(4, 'the attacker first infects a large number of computers with malware', 'so that they can be controlled remotely as a botnet, without their owners knowing', 'all of them are instructed to send requests to the website at the same time', 'the server uses all of its processing power or bandwidth dealing with them, so real customers cannot be served')),
      ('b', 'Explain why it is difficult to stop this attack by blocking addresses.', S(2, 'the requests come from thousands of different addresses, which can keep changing', 'and the computers belong to ordinary people, so real customers could be blocked')),
      ('c', 'Explain two effects of the attack on the ticket company.', S(4, 'income is lost', 'because customers cannot buy tickets, or buy them from a competitor', 'its reputation is damaged', 'because customers think the site is unreliable or not secure', 'extra costs are incurred', 'for specialist staff or a service that filters the traffic',
        '#One mark for each effect and one for its explanation, up to a maximum of 4 marks.', '!Do not accept "customer data is stolen": a denial of service attack does not give access to data.')))
    typed = "' OR '1'='1"
    db = sqlite3.connect(':memory:')
    db.executescript("CREATE TABLE STAFF (Username, Password); INSERT INTO STAFF VALUES ('jpatel','x1'),('rowen','x2'),('mlee','x3');")
    q = "SELECT * FROM STAFF WHERE Username = 'jpatel' AND Password = '%s'"
    assert len(db.execute(q % typed).fetchall()) == 3 and not db.execute(q % 'wrong').fetchall()
    A(THREAT, 1880, '2021 C2 Q12', 'joins SQL to an attack: the condition has to be evaluated, which no recall answer reaches',
      'A company\'s log in page builds the following SQL command from what the user types:\nSELECT * FROM STAFF WHERE Username = \'[username]\' AND Password = \'[password]\'\nThe user is allowed in if at least one record is returned. An attacker enters the username jpatel and types this as the password:\n%s' % typed,
      ('a', 'Write out the SQL command that is run.', S(1, q % typed)),
      ('b', 'Explain why the attacker is allowed in.', S(3, 'the quote typed by the attacker ends the password string, so the rest is treated as part of the command', "the condition '1'='1' is always true", 'AND is evaluated before OR, so the whole condition is true for every record and records are returned')),
      ('c', 'Describe two changes the company should make so that its system is more secure.', S(4, 'validate or clean the input, or use parameterised queries', 'so that what is typed is always treated as data and never as part of the command', 'store a hash of each password and not the password itself', 'so that passwords cannot be read if the table is stolen', 'limit what the web page\'s database account can do', 'so that an injected command cannot change or delete tables',
        '#One mark for each change and one for its explanation, up to a maximum of 4 marks.')),
      expl='Run on a three record table, this command returns all three records.')
    A(THREAT, 1620, '2019 C2 Q13', 'accidental and deliberate damage sorted from real events, with a routine control for each',
      'A council has recorded these events:\n- a member of staff deleted a folder of planning applications while tidying up files\n- a member of staff who had been dismissed logged in from home and changed records\n- a power cut occurred while records were being updated.',
      ('a', 'State whether each event is accidental or malicious damage.', S(2, 'deleted folder and power cut: accidental', 'dismissed member of staff: malicious')),
      ('b', 'Describe one measure for each event that would have prevented the damage or reduced its effect. A different measure must be given each time.', S(3, 'deleted folder: regular backups so it can be restored, or read only access to applications', 'dismissed member of staff: a procedure to disable accounts on the day someone leaves', 'power cut: an uninterruptible power supply, or a transaction log to undo part-finished updates')),
      ('c', 'Explain how an audit log would help the council to investigate the second event.', S(2, 'it records which account made each change, and when and from where', 'so the changes can be traced to that person, undone and used as evidence')))
    A(THREAT, 1720, 'SAM C2 Q11', 'penetration testing appears only inside the specimen essay; the distinction between tests needs exact wording',
      'A building society pays a company of ethical (white hat) hackers to test the security of its systems.',
      ('a', 'Explain how the work of these hackers differs from that of black hat hackers.', S(2, 'they have the owner\'s permission, within agreed limits, so their work is legal', 'they report the weaknesses so they can be fixed, rather than using them for gain or to cause damage', '!Do not accept "white hat hackers are good".')),
      ('b', 'The company carries out an external test and an internal test. Describe what each test would show.', S(4, 'external: attacks from outside the network, for example through the website', 'shows whether someone with no account could get past the firewall and log in', 'internal: attacks from inside, with the access of an ordinary member of staff',
        'shows how much damage a dishonest employee, or an attacker with a stolen password, could do')),
      ('c', 'Explain why the building society should repeat the tests every year.', S(2, 'new vulnerabilities and methods of attack are discovered all the time', 'the society\'s own software, hardware and staff change, which can create new weaknesses')))

    # ---------------- protecting data ----------------
    pin = 10 ** 6; rate = 500; secs = pin // rate
    assert secs == 2000 and round(secs / 60, 1) == 33.3 and 26 ** 2 == 676
    A(PROT, 1740, '2021 C2 Q12', 'a short calculation supports each explanation; password advice alone would be a B',
      'A phone is protected by a 6 digit PIN. An attacker connects it to a computer that can try %d PINs every second.' % rate,
      ('a', 'Calculate the longest time it would take the attacker to find the PIN. Give your answer to the nearest minute.', S(3, '10^6 = %s possible PINs' % format(pin, ','), '%s / %d = %s seconds' % (format(pin, ','), rate, format(secs, ',')), '%s / 60 = %d minutes to the nearest minute' % (format(secs, ','), round(secs / 60)))),
      ('b', 'Explain why a password of 6 characters, chosen from the letters a to z and the digits 0 to 9, would be more secure.', S(2, 'there are 36 possibilities for each character and not 10', 'so there are 36^6 (over 2 thousand million) combinations and a brute force attack takes far longer')),
      ('c', 'Describe two features of the phone\'s software that could defeat this attack even if a PIN is used.', S(2, 'a delay that gets longer after each wrong attempt', 'the phone locks or erases its data after a set number of wrong attempts', 'a second factor, such as a fingerprint, is also needed')))
    rules = [('1', 'any', '443', 'Allow'), ('2', '203.0.113.0 to 203.0.113.255', 'any', 'Block'), ('3', '198.51.100.20', '22', 'Allow'), ('4', 'any', 'any', 'Block')]
    def fw(ip, port):
        for r, src, po, act in rules:
            lo = src.split(' to ')
            hit = src == 'any' or (ip.rsplit('.', 1)[0] == lo[0].rsplit('.', 1)[0] if len(lo) == 2 else ip == src)
            if hit and po in ('any', port): return r, act
    pk = [('P', '203.0.113.9', '443'), ('Q', '198.51.100.20', '22'), ('R', '192.0.2.44', '22'), ('S', '203.0.113.7', '22')]
    res = {nm: fw(ip, po) for nm, ip, po in pk}
    assert res == {'P': ('1', 'Allow'), 'Q': ('3', 'Allow'), 'R': ('4', 'Block'), 'S': ('2', 'Block')}
    A(PROT, 1800, '2019 C2 Q4', 'a table to apply rule by rule, then a design fault to explain; the 2019 paper only asks for functions',
      'A firewall checks each packet that arrives from the internet against the rules in Figure 1, starting with rule 1. The first rule that matches the packet is used and the rest are ignored. Port 443 is used for HTTPS and port 22 for remote log in.',
      ('a', 'For each of packets P, Q, R and S, state whether it is allowed or blocked and give the number of the rule used.', S(4, *['%s: %s, rule %s' % (nm, 'allowed' if res[nm][1] == 'Allow' else 'blocked', res[nm][0]) for nm in 'PQRS'])),
      ('b', 'Rule 2 was added because attacks had come from those addresses. Explain why it does not give full protection from them, and how the rules should be changed.', S(2, 'packets from those addresses to port 443 match rule 1 first and are allowed', 'the block rule must be placed before rule 1')),
      ('c', 'Explain why rule 4 is needed.', S(1, 'any traffic that has not been specifically allowed is blocked, so a forgotten port is not left open')),
      ('d', 'Describe one type of attack that this firewall would not prevent.', S(2, 'malware brought in on a USB drive or in an email attachment', 'because it does not arrive as a packet that breaks a rule', 'an attack by a member of staff who is already inside the network', 'because the traffic does not pass through the firewall')),
      diagram=svg_tables([('Firewall rules', ['Rule', 'Source address', 'Port', 'Action'], [list(r) for r in rules]), ('Packets', ['Packet', 'Source address', 'Port'], [list(x) for x in pk])]))
    full, day = 400, 12
    inc, dif = full + 3 * day, full + day + 2 * day + 3 * day
    assert (inc, dif) == (436, 472)
    A(PROT, 1780, '2019 C2 Q13', 'backup is one bullet of the 2019 report; here the methods must be worked through and compared',
      'A vet\'s surgery makes a full backup of its %d GB of data every Sunday night. On the other nights it makes a smaller backup. Each day, %d GB of different data is changed or added.\nAn incremental backup copies the data changed since the last backup of any kind. A differential backup copies the data changed since the last full backup.' % (full, day),
      ('a', 'Calculate the total size of the backups held after the backup on Wednesday night if the surgery uses:\n- incremental backups\n- differential backups.', S(2, 'incremental: %d + %d + %d + %d = %d GB' % (full, day, day, day, inc), 'differential: %d + %d + %d + %d = %d GB' % (full, day, 2 * day, 3 * day, dif))),
      ('b', 'The disk fails at noon on Thursday. State which backups must be restored with each method.', S(2, 'incremental: the full backup, then Monday, Tuesday and Wednesday in order', 'differential: the full backup, then Wednesday only')),
      ('c', 'Explain what data is lost, and how a transaction log could reduce this loss.', S(2, 'the changes made on Thursday morning, since the last backup', 'a log of each change, kept on a different device, can be replayed after the backups have been restored')),
      ('d', 'The backups are kept on a drive that is always connected to the surgery\'s server. Explain why this is not good practice.', S(2, 'a fire, flood or theft at the surgery would destroy the backups as well as the original data', 'ransomware on the server could encrypt the backups too', '!Do not accept "it could break" alone.')))
    A(PROT, 1660, '2019 C2 Q13', 'access levels and logs for named roles, the part of the 2019 report that most candidates reach',
      'An examination centre stores question papers, candidates\' personal details and marks on its network. The system is used by the examinations officer, teachers and invigilators.',
      ('a', 'Suggest suitable access rights for each of the three types of user.', S(3, 'examinations officer: read and write access to all of the data', 'teachers: read the details of their own candidates and write their marks, with no access to unopened question papers', 'invigilators: read only access to candidates\' names and photographs')),
      ('b', 'Explain why it is good practice to give each user only the access that they need.', S(2, 'mistakes or dishonest actions by a user can affect only a small part of the data', 'if a user\'s password is stolen, the attacker gets only that user\'s limited access')),
      ('c', 'Explain why every user should have their own username rather than sharing one for each role.', S(2, 'the log can show exactly which person viewed or changed a file', 'access can be removed when one person leaves without affecting the others', '!Do not accept "it is more secure" alone.')))
    A(PROT, 1700, '2019 C2 Q13', 'encryption at rest argued from a lost laptop; the first part catches answers that rely on passwords',
      'A charity worker leaves a laptop on a train. It holds the names, addresses and bank details of 3,000 supporters. The laptop needs a password to log in, but its disk is not encrypted.',
      ('a', 'Explain why the password does not protect the data on the laptop.', S(2, 'the disk can be removed and connected to another computer', 'where its files can be read without logging in, because they are not encrypted')),
      ('b', 'Explain how full disk encryption would have protected the data.', S(2, 'everything on the disk is stored as cipher text', 'and cannot be read without the key, which is released only when the correct password is entered')),
      ('c', 'Describe three actions the charity should take now that the laptop has been lost.', S(3, 'report the loss of personal data to the data protection regulator', 'tell the supporters, so they can watch their bank accounts', 'change the worker\'s passwords and block the laptop from its network', 'send a command to erase the laptop remotely, if this was set up', '!Do not accept "buy a new laptop".')),
      ('d', 'Suggest a change to the way the charity works so that a lost laptop no longer puts data at risk.', S(1, 'keep the data on a central server and view it over a secure connection, with nothing stored on laptops')))
    A(PROT, 1840, '2020 C2 Q1', 'the 2020 concurrency idea moved to a failure half way through; the order of the log is what earns the marks',
      'A customer uses a banking app to move £200 from a savings account to a current account. The system subtracts £200 from the savings record and then adds £200 to the current account record. The server fails between these two steps.',
      ('a', 'Describe the problem this causes.', S(2, 'the savings account has been reduced but the current account has not been increased', 'so £200 has disappeared and the data has lost its integrity')),
      ('b', 'Explain how a transaction log is used to correct this when the server restarts.', S(4, 'before each change is made, the old and new values are written to the log', 'a "transaction complete" entry is written only when both changes have been made', 'on restart the system finds a transaction in the log with no "complete" entry', 'the old values are written back (rolled back), so the savings account is restored', 'the transfer can then be carried out again from the start')),
      ('c', 'Explain why the log should be stored on a different disk from the accounts.', S(1, 'so that one disk failure does not destroy both the accounts and the record of the changes')))
    A(PROT, 1680, '2019 C2 Q13', 'procedures scored higher than lists of software in the 2019 report; each needs its reason',
      'A builder\'s merchant receives an email that appears to come from a regular supplier. It says that the supplier\'s bank details have changed. A clerk updates the record and pays an invoice for £18,000. The email was false.',
      ('a', 'State the name given to attacks that rely on deceiving people.', S(1, 'social engineering', '!Accept phishing.')),
      ('b', 'Describe three clerical procedures that would help to prevent this from happening again, explaining how each would help.', S(6, 'telephone the supplier on a number already held', 'so that a false request is discovered before anything is changed', 'a second person must approve changes to bank details or large payments', 'so that one person\'s mistake or dishonesty is not enough',
        'staff are trained to recognise suspicious emails', 'so that they question unusual requests', 'a small test payment is made and confirmed first', 'so that a large sum is not lost', '#One mark for each procedure and one for how it helps, up to a maximum of 6 marks.', '!Do not accept software measures such as a firewall: the question asks for clerical procedures.')),
      ('c', 'Explain why anti-malware software did not prevent the loss.', S(1, 'the email contained no malicious software, only false information')))

    # ---------------- banded essays ----------------
    A(ESSAY, 2000, '2019 C2 Q13', 'the 11 mark consultant report of 2019, where naming measures without why or how stayed in the middle band',
      'You work as a computer security consultant. A firm of solicitors is about to allow its 40 staff to work from home for three days a week, using laptops supplied by the firm to reach confidential client files on the office server.\nWrite a brief report advising the partners on the steps you consider necessary to keep the files secure. Explain why it is important to carry out these steps.' + SYN,
      scheme=essay(11, 'The best answers are written as a report, are specific to home working, include procedures as well as technology, and give a reason for every step.',
        'connect through a virtual private network, so data is encrypted as it crosses home and public networks', 'encrypt the laptop disks, so a lost or stolen laptop does not reveal client files', 'keep files on the server rather than on the laptops', 'use strong passwords with a second factor, because a stolen password could be used from anywhere',
        'give each solicitor access only to their own clients\' files', 'log all access and look for unusual activity, such as large downloads at night', 'manage the laptops centrally: patches, anti-malware and no installation of other software', 'lock screens and do not let family members use the laptop',
        'train staff to recognise phishing, as they cannot easily ask a colleague', 'a policy for printing and disposing of confidential papers at home', 'a procedure for reporting a lost laptop at once, with remote wiping', 'back up the server, with a copy kept off site and tested',
        'data protection law: a breach can lead to fines and claims', 'loss of trust: clients expect confidentiality and would go elsewhere'))
    A(ESSAY, 1980, '2021 C2 Q12', 'argues a view for and against, a step beyond the 2021 discussion of effects and measures',
      '"People, not technology, are the weakest part of any computer security system."\nDiscuss this statement.' + SYN,
      scheme=essay(9, 'The best answers argue both sides with examples of attacks and reach a supported conclusion.',
        'phishing and other social engineering deceive people and so bypass technical protection', 'weak or reused passwords, or passwords written down, let attackers in', 'accidental loss of laptops or USB drives, or data emailed to the wrong person', 'dishonest or dismissed employees already have access',
        'staff may ignore updates or turn off protection that slows them down', 'but software contains vulnerabilities that can be used with no mistake by the user, as a worm does', 'denial of service attacks do not depend on staff at all', 'poorly configured firewalls or weak encryption are technical failures, although people set them up',
        'people can also be the strongest defence, by noticing and reporting unusual events', 'training, clear policies and an open culture reduce human error', 'technology can limit human error: two factor authentication, access levels and automatic updates', 'a conclusion, for example that good security needs both because attackers use whichever is weaker'))
    A(ESSAY, 1960, '2021 C2 Q12', 'cryptography items score 29 to 35%, and this answer has to connect four of them to one service',
      'Discuss how cryptography is used to protect a customer who uses an online banking service, and the limits of the protection it gives.' + SYN,
      scheme=essay(9, 'The best answers explain how each method works in the banking example and say what cryptography cannot do.',
        'data in transit is encrypted, so an intercepted message cannot be read', 'asymmetric encryption: the bank publishes a public key and keeps the matching private key', 'so a session key can be shared without meeting in advance', 'symmetric encryption with the session key is used for the data, because it is faster',
        'a digital certificate shows that the public key belongs to the bank and not to a fake site', 'passwords are stored as hashes, so they cannot be read if the database is stolen', 'digital signatures or hashes show that an instruction to pay has not been altered', 'stored account data is encrypted, so a stolen disk or backup is useless',
        'limit: it cannot help if the customer gives their password to a phishing site', 'limit: malware on the customer\'s device reads the data before it is encrypted', 'limit: the keys must be kept secret, and short keys can be broken by brute force', 'limit: it does not prevent dishonest staff or denial of service attacks'))
