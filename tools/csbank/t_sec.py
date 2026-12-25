"""Cyber security and cryptography: symmetric vs asymmetric (Oct 2020 Q11(a)), an RSA-style encrypt and decrypt with
small numbers (Oct 2020 Q11(b)), Diffie-Hellman K1 and K2 (June 2026), tracing a Caesar cipher function (2023 Q9),
Caesar and XOR drills, the security describe items, and the banded report and essays (2019 Q13, Oct 2021 Q12,
SAM Q11). Every key, cipher text and shared secret is computed here and checked by decrypting."""
import random
from core import pts, named
from t_os import banded, SYN

TOPIC = 'Cyber security'
CRYPT, THREAT, PROT, ESSAY = 'Cryptography', 'Threats and malware', 'Protecting data', 'Extended answers'

def egcd(a, b):
    if b == 0: return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

def rsa_sets():
    """small (n, e, d, m) where m^e and c^d stay hand-sized, like Oct 2020 (8^3 = 512, 2^7 = 128)"""
    out = []
    for n in range(15, 60):
        for e in range(3, 8):
            for d in range(3, 9):
                if d == e: continue
                if any(pow(pow(x, e, n), d, n) != x for x in range(n)): continue
                for m in range(2, n):
                    c = pow(m, e, n)
                    if c != m and c > 1 and m ** e < 100000 and c ** d < 10 ** 7 and (n, e, d) != (30, 3, 7): out.append((n, e, d, m))
    return out

def caesar(s, k):
    out = ''
    for ch in s:
        if ch.isupper(): out += chr((ord(ch) - 65 + k) % 26 + 65)
        elif ch.islower(): out += chr((ord(ch) - 97 + k) % 26 + 97)
        else: out += ch
    return out

WORDS = ['FIREWALL', 'NETWORK', 'BACKUP', 'PATCH', 'TOKEN', 'ROUTER', 'CIPHER', 'SERVER', 'PROXY', 'VIRUS', 'BREACH', 'SECURE', 'QUOTA', 'WIZARD', 'ZEBRA', 'OXYGEN']

def register(B):
    rng = random.Random(911)
    RSA = rsa_sets()
    # Oct 2020 Q11(b): encrypt and decrypt with e, d, n
    for i in range(8):
        n, e, d, m = rng.choice(RSA)
        c = pow(m, e, n)
        assert pow(c, d, n) == m
        B.add(TOPIC, CRYPT, 'A simple asymmetric encryption method uses a public key (e, n) and a private key (d, n). A number m is encrypted as c = m^e MOD n, and decrypted as m = c^d MOD n. In this system e = %d, d = %d and n = %d.' % (e, d, n), parts=[
            ('i', 'Encrypt the value %d. Show your working.' % m, [['1', '%d^%d = %d' % (m, e, m ** e)], ['1', '%d MOD %d = %d' % (m ** e, n, c)]]),
            ('ii', 'Decrypt the value %d to show that it gives the original value. Show your working.' % c, [['1', '%d^%d = %d' % (c, d, c ** d)], ['1', '%d MOD %d = %d' % (c ** d, n, m)]])],
            source='2020 C2 Q11', style='exam', rating=1780, tpl='sec_rsa', explanation='MOD gives the remainder: %d = %d x %d + %d.' % (m ** e, (m ** e) // n, n, c))
    # Diffie-Hellman
    for i in range(6):
        p = rng.choice([11, 13, 17, 19, 23])
        g = rng.choice([x for x in range(2, 7) if len({pow(x, k, p) for k in range(1, p)}) == p - 1] or [2])
        a, b = rng.sample(range(2, 7), 2)
        A, Bv = pow(g, a, p), pow(g, b, p)
        K1, K2 = pow(Bv, a, p), pow(A, b, p)
        assert K1 == K2
        B.add(TOPIC, CRYPT, 'Two computers, X and Y, use the Diffie-Hellman method to agree a secret key. They publicly agree the values g = %d and p = %d. X chooses the private value a = %d and Y chooses the private value b = %d.\nX sends Y the value A = g^a MOD p and Y sends X the value B = g^b MOD p.' % (g, p, a, b), parts=[
            ('a', 'Calculate the values of A and B.', [['1', 'A = %d^%d MOD %d = %d MOD %d = %d' % (g, a, p, g ** a, p, A)], ['1', 'B = %d^%d MOD %d = %d MOD %d = %d' % (g, b, p, g ** b, p, Bv)]]),
            ('b', 'X calculates K1 = B^a MOD p and Y calculates K2 = A^b MOD p. Calculate K1 and K2.', [['1', 'K1 = %d^%d MOD %d = %d' % (Bv, a, p, K1)], ['1', 'K2 = %d^%d MOD %d = %d' % (A, b, p, K2)]]),
            ('c', 'Describe the process of Diffie-Hellman key exchange and explain why it is secure.', pts(['both computers agree the public values g and p over the insecure channel', 'each chooses a private value that is never sent', 'each sends g to the power of its private value MOD p, which cannot practically be reversed to find the private value', 'each combines the value it receives with its own private value, so both get the same secret key (K1 = K2)', 'the shared key is then used for fast symmetric encryption'], 4))],
            source='2026 C2 Q9', style='exam', rating=1820, tpl='sec_dh', explanation='The examiner report says the calculations were done well but the purpose was weak: it lets two computers agree a shared secret over an insecure channel without ever sending the private values.')
    # Caesar drills and a Caesar function to trace (2023 Q9)
    for i in range(8):
        w, k = rng.choice(WORDS), rng.randint(3, 11)
        enc = caesar(w, k)
        if i % 2 == 0:
            B.add(TOPIC, CRYPT, 'A Caesar cipher with a shift of %d is used. Encrypt the word %s.' % (k, w), scheme=[['1', 'each letter moved %d places forward, wrapping from Z back to A' % k], ['1', enc]], style='skill', rating=1560, tpl='sec_caesar')
        else:
            B.add(TOPIC, CRYPT, 'The cipher text %s was made with a Caesar cipher using a shift of %d. Decrypt it.' % (enc, k), scheme=[['1', 'each letter moved %d places back, wrapping from A to Z' % k], ['1', w]], style='skill', rating=1580, tpl='sec_caesar')
    for i in range(5):
        k = rng.randint(3, 9)
        w = rng.choice(['Zebra', 'Yacht', 'Wax', 'Xylophone', 'Vortex'])
        wrap = next(c for c in w if (c.isupper() and ord(c) + 2 * k > 90) or (c.islower() and ord(c) + 2 * k > 122))
        code = ['function Encode(text, s)', '    result = ""', '    for i = 0 to Len(text) - 1', '        c = Asc(text[i])', '        if c >= 65 and c <= 90 then', '            c = c + s', '            if c > 90 then c = c - 26 endif',
                '        elseif c >= 97 and c <= 122 then', '            c = c + s', '            if c > 122 then c = c - 26 endif', '        endif', '        result = result + Chr(c)', '    next i', '    return result', 'endfunction', '',
                'shift = %d' % k, 'message = "%s"' % w, 'output Encode(message, shift)', 'shift = shift * 2', 'output Encode(message, shift)']
        o1, o2 = caesar(w, k), caesar(w, 2 * k)
        j = w.index(wrap)
        B.add(TOPIC, CRYPT, 'The algorithm below uses the ASCII codes of characters (A = 65, Z = 90, a = 97, z = 122). Asc returns the code of a character and Chr returns the character for a code.', code=code, parts=[
            ('a', 'Describe the process carried out by this algorithm.', pts(['it encrypts the text', 'using a Caesar (substitution) cipher: each letter is moved s places along the alphabet', 'by adding s to its ASCII code and wrapping back by 26 past Z or z, so upper and lower case stay the same and other characters are unchanged'], 3)),
            ('b', 'The program outputs %s and then %s. Explain why the letter %s became %s in the second output.' % (o1, o2, wrap, o2[j]), [['1', 'the shift is doubled before the second call, so s = %d' % (2 * k)], ['1', 'Asc(%s) + %d = %d, which is past %s' % (wrap, 2 * k, ord(wrap) + 2 * k, 'Z (90)' if wrap.isupper() else 'z (122)')], ['1', 'so 26 is subtracted, giving %d, which is %s' % (ord(wrap) + 2 * k - 26, o2[j])]])],
            source='2023 C2 Q9', style='exam', rating=1800, tpl='sec_trace')
    for i in range(4):
        a, kk = rng.randint(17, 250), rng.randint(17, 250)
        B.add(TOPIC, CRYPT, 'A Vernam-style cipher combines each byte of plain text with a byte of the key using XOR. The plain text byte is %s and the key byte is %s.' % (format(a, '08b'), format(kk, '08b')), parts=[
            ('a', 'Calculate the cipher text byte.', [['1', format(a ^ kk, '08b')]]), ('b', 'Show that applying XOR with the same key to the cipher text gives the plain text back.', [['1', '%s XOR %s = %s, the original' % (format(a ^ kk, '08b'), format(kk, '08b'), format(a, '08b'))]])],
            style='skill', rating=1640, tpl='sec_xor')
    D = []
    def d(sub, q, rows=None, parts=None, src='', r=1640, style='exam'): D.append((sub, q, rows, parts, src, r, style))
    d(CRYPT, 'Discuss the advantages and disadvantages of single key (symmetric) and double key (asymmetric) encryption, and describe a situation where each would be suitable.', [
        ['', 'Up to 4 marks for points and up to 4 for the two situations with explanations.'], ['1', 'single key: the same key encrypts and decrypts, so it is fast and simple'], ['1', 'single key: the key has to be shared, and could be intercepted when it is sent'],
        ['1', 'double key: a public key encrypts and only the matching private key decrypts, so the private key is never sent'], ['1', 'double key: slower, so it is often used only to exchange a single key'],
        ['1', 'single key situation: encrypting your own files or backups'], ['1', 'because no key needs to be sent to anyone else'], ['1', 'double key situation: sending card details to an online shop'], ['1', 'because the shop publishes its public key and keeps its private key secret']], src='2020 C2 Q11', r=1760)
    d(CRYPT, 'Explain how a digital signature is used to show that a message has come from the sender and has not been changed.', pts(['a hash of the message is made', 'the hash is encrypted with the sender\'s private key: this is the signature', 'the receiver decrypts the signature with the sender\'s public key', 'and hashes the received message; if the two hashes match, the message is genuine and unchanged'], 4), src='2020 C2 Q11', r=1780)
    d(CRYPT, 'Explain the purpose of a digital certificate.', [['1', 'it links a public key to the identity of its owner, such as a website'], ['1', 'it is issued and signed by a trusted certificate authority, so a browser can trust that the key is genuine']], src='2020 C2 Q11', r=1680, style='skill')
    d(CRYPT, 'Compare encryption of data in transit with encryption of data at rest.', [['1', 'in transit: data is encrypted while it travels across a network, for example with HTTPS, so intercepted data cannot be read'], ['1', 'at rest: data is encrypted where it is stored, for example on a disk or in a database, so a stolen device or file cannot be read']], src='2019 C2 Q13', r=1620, style='skill')
    d(THREAT, 'Describe three different types of malware and how each could reach a computer.', named(['a virus attaches itself to a program or file and copies itself when the file is opened: it arrives in an infected file from an email, a download or a USB drive', 'a worm copies itself from computer to computer without any action by a user: it arrives across the network through a security hole that has not been patched', 'a trojan is harmful software that pretends to be useful: it arrives because the user chooses to download and install it', 'ransomware encrypts the files and demands payment: it often arrives as an attachment or link in a phishing email', 'spyware, such as a keylogger, records what the user does and sends it to the attacker: it is often installed along with free software'], 6,
        note='One mark for each type and one for how it reaches the computer, up to a maximum of 6 marks.'), src='2019 C2 Q13', r=1640)
    d(THREAT, 'Explain the difference between black hat and white hat hacking, and describe the purpose of penetration testing.', parts=[
        ('a', 'Explain the difference between black hat and white hat hacking.', [['1', 'black hat: gains unauthorised access to systems, illegally, for personal gain or to cause damage'], ['1', 'white hat: an ethical hacker who tests systems with the owner\'s permission to find weaknesses so they can be fixed']]),
        ('b', 'Describe the purpose of penetration testing.', pts(['an authorised, planned attack on a system', 'to find vulnerabilities before criminals do', 'testing from outside (as an outsider) and inside (as a member of staff)', 'producing a report so the weaknesses can be fixed'], 3))], src='SAM C2 Q11', r=1660)
    d(THREAT, 'Describe what is meant by social engineering, with two examples.', pts(['tricking people into giving away information or access, rather than attacking the technology', 'phishing: emails that pretend to be from a bank to get log-in details', 'pretexting or phone calls pretending to be IT support', 'shouldering: watching someone type a PIN or password', 'baiting: leaving an infected USB stick to be found'], 3), src='2019 C2 Q13', r=1600)
    d(THREAT, 'Explain the dangers to individuals of personal data being collected and stored by online companies.', pts(['data may be stolen in a breach and used for identity theft or fraud', 'it may be sold or shared with other companies without the person knowing', 'profiles can be built to target adverts or influence opinions', 'inaccurate data can lead to wrong decisions, such as a refused loan'], 3), src='2021 C2 Q12', r=1600)
    d(THREAT, 'Describe the difference between accidental and malicious damage to data, with an example of each and a way to reduce each.', [['1', 'accidental: for example a file deleted by mistake or a power cut during an update'], ['1', 'reduced by regular backups, training and confirmation messages'], ['1', 'malicious: deliberate, for example a hacker deleting records or a disgruntled employee'], ['1', 'reduced by access levels, passwords, firewalls and audit logs']], src='2019 C2 Q13', r=1600)
    d(PROT, 'Staff at a company often use USB memory sticks to carry files between the office and their homes.', parts=[
        ('a', 'Describe two security risks of using USB memory sticks in this way.', named(['a memory stick is easily lost or stolen: anyone who finds it can read the company\'s data if it is not encrypted', 'malware on a home computer can be copied onto the memory stick: it then spreads to the company\'s network when the stick is plugged in', 'a member of staff can copy large amounts of data and take it out of the building: the company would not know that it had gone'], 4, note='One mark for each risk and one for its expansion, up to a maximum of 4 marks.')),
        ('b', 'Describe measures the company could take to reduce these risks.', pts(['only allow memory sticks supplied by the company that encrypt their contents', 'scan every memory stick for malware when it is plugged in', 'disable the USB ports on computers that do not need them', 'let staff reach their files from home through a virtual private network (VPN) or cloud storage instead', 'train staff and set out the rules in an acceptable use policy'], 3))], src='2019 C2 Q13', r=1660)
    d(PROT, 'Describe the steps an organisation should take in drawing up a contingency (disaster recovery) plan.', pts(['identify the possible threats, such as fire, flood, hacking or hardware failure', 'assess the likelihood and impact of each (risk analysis)', 'put measures in place to reduce the risks, such as off site backups and spare hardware', 'plan how to recover: who does what and in what order, and alternative premises', 'test the plan and keep it up to date', 'train staff so they know the plan'], 5), src='2019 C2 Q13', r=1680)
    d(PROT, 'A school is introducing fingerprint recognition for pupils to pay in the canteen.', parts=[
        ('a', 'Describe how a biometric system recognises a pupil.', [['1', 'the fingerprint is scanned and key features are stored as a template when the pupil enrols'], ['1', 'each time a finger is scanned, its features are compared with the stored templates'], ['1', 'if they match closely enough the pupil is identified']]),
        ('b', 'Discuss the advantages and disadvantages of using biometrics in this situation.', pts(['cannot be forgotten, lost or shared like a card or PIN', 'quick for pupils in a queue', 'false rejections can happen with dirty or injured fingers', 'biometric data is sensitive personal data and needs consent and strong protection', 'if the data is stolen a fingerprint cannot be changed like a password'], 4))], src='2019 C2 Q13', r=1640)
    d(PROT, 'Describe the clerical procedures an organisation can use to protect its data.', pts(['staff are checked (vetted) before they are employed', 'clear desk and clear screen policies', 'documents containing personal data are locked away and shredded', 'visitors sign in and are escorted', 'staff are trained on data protection and phishing', 'leavers have their access removed straight away'], 4), src='2019 C2 Q13', r=1580)
    d(PROT, 'Describe how access levels and passwords can protect data in a network.', pts(['each user has a unique username and password', 'passwords should be long and complex and changed if they may be known', 'accounts lock after several wrong attempts', 'access levels give each user only the rights they need, such as read only', 'two factor authentication adds a second check such as a code sent to a phone'], 4), src='2019 C2 Q13', r=1580)
    d(PROT, 'Explain the purpose of a firewall.', [['1', 'it monitors traffic between a network and the internet'], ['1', 'and blocks traffic that does not meet its rules, for example from unknown addresses or on unused ports']], src='2021 C2 Q12', r=1560, style='skill')
    d(PROT, 'Explain how write protection can be used to protect data.', [['1', 'a file, folder or storage device is set so it can be read but not changed or deleted'], ['1', 'so data such as an archive or installation files cannot be altered by accident or by malware']], src='2019 C2 Q13', r=1540, style='skill')
    d(PROT, 'Explain how a system that updates records online can protect the integrity of the data if the connection fails part way through a transaction.', pts(['the transaction is either completed in full or not at all (it is atomic)', 'changes are written to a transaction log before the main file is changed', 'if the update fails, the log is used to roll back to the state before the transaction', 'records are locked during the update so no other user changes them'], 3), src='2020 C2 Q1', r=1720)
    d(PROT, 'Explain why software updates and patches should be installed promptly.', [['1', 'updates fix security holes (vulnerabilities) that attackers know about'], ['1', 'unpatched software can be exploited by malware such as worms and ransomware']], src='2021 C2 Q12', r=1540, style='skill')
    d(PROT, 'Describe the main principles of data protection law that an online shop must follow when it stores customers\' personal data.', pts(['data must be collected for a stated purpose and used only for that purpose', 'only the data needed should be collected', 'it must be accurate and kept up to date', 'it must not be kept longer than needed', 'it must be kept secure', 'people can see the data held about them and ask for it to be corrected or deleted'], 4), src='2019 C2 Q13', r=1600)
    d(ESSAY, 'You work as a computer security consultant. You have been asked to visit a dental practice which keeps patient records, appointments and payment details on a small network. The practice manager is worried about the security of this data.\nWrite a brief report, advising the manager on the steps you consider necessary to keep the data secure. Explain why it is important to carry out these steps.' + SYN, banded(11, [
        'physical security: locked server room, computers away from patients\' view', 'unique usernames and strong passwords for every member of staff', 'access levels: receptionists see appointments but not clinical notes',
        'audit logs of who opened or changed each record', 'staff training on phishing and data protection', 'encryption of data at rest and in transit', 'firewall and up to date anti-malware software', 'regular backups kept off site or in the cloud, and tested',
        'transaction logs so lost changes can be recovered', 'secure payment handling, never storing full card numbers', 'a contingency plan for fire, theft or ransomware', 'data protection law: patient data is sensitive and must be kept secure, with fines for breaches'],
        '8 to 11, 4 to 7, 1 to 3 (eight or more valid points for the top band)'), src='2019 C2 Q13', r=2000)
    d(ESSAY, 'Discuss the implications of ransomware attacks on individuals, organisations and society, and describe measures that can be taken to prevent these attacks.' + SYN, banded(9, [
        'individuals lose access to photos, documents and accounts', 'money is lost, and paying does not guarantee the files are returned', 'stolen personal data may also be published or sold', 'organisations such as hospitals or councils cannot provide services',
        'reputational damage and fines for data breaches', 'society: critical infrastructure such as power or transport can be disrupted', 'criminals are funded, encouraging more attacks',
        'measures: regular offline or immutable backups', 'patching software and operating systems promptly', 'anti-malware and firewalls', 'staff training to spot phishing emails', 'least privilege access and two factor authentication'], '7 to 9, 4 to 6, 1 to 3'), src='2021 C2 Q12', r=1920)
    d(ESSAY, 'An online retailer is moving its whole warehouse to a fully automated system, with robots picking orders and computers controlling stock.\nDiscuss the general issues of using an automated system like this, and the security issues that must be considered.' + SYN, banded(13, [
        'consistent, accurate picking with fewer errors', 'can run 24 hours a day', 'cheaper to run once installed, with fewer staff', 'safer for workers: robots do heavy lifting', 'real time stock levels',
        'cannot adapt easily to unusual items or faults; a breakdown can stop all orders', 'high set up cost and staff retraining',
        'security must be built in from the design stage', 'penetration testing by white hat hackers before going live', 'malware could enter by USB sticks or remote maintenance access', 'an attack could damage stock, injure staff or halt the business',
        'blackmail by ransomware', 'staff vetting and physical security of the control room', 'network segmentation so robots are not reachable from the internet'], '10 to 13, 5 to 9, 1 to 4 (six or seven points in both areas for the top band)'), src='SAM C2 Q11', r=2020)
    for i, (sub, q, rows, parts, src, r, style) in enumerate(D):
        B.add(TOPIC, sub, q, scheme=rows, parts=parts, source=src if style == 'exam' else '', style=style, rating=r, tpl='sec_d%d' % i)
