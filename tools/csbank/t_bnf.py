"""Component 1 BNF: twins of the every-paper BNF item (2017 Q8, 2018, 2019, Oct 2020, Oct 2021, 2022, 2023 Q6, 2024)
and the syntax diagram parts (2017 Q8, 2023 Q6(b)). Every model BNF is parsed by a small recogniser here: the
examples in the stem must be accepted and the listed invalid strings rejected, so a scheme can't contain a rule that
doesn't describe the code. June 2025 C1 is kept unseen."""
import re
from core import pts, art

TOPIC = 'Programming fundamentals'
SUB = 'BNF and syntax diagrams'

DIGIT = '<digit> ::= 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9'
UPPER = '<letter> ::= A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z'
LOWER = '<letter> ::= a | b | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z'

def parse(rules):
    g = {}
    for r in rules:
        lhs, rhs = r.split('::=')
        alts = []
        for alt in rhs.split(' | '):
            alt = alt.strip()
            toks = re.findall(r'<[\w-]+>|\S', alt)
            alts.append(toks)
        g[lhs.strip()] = alts
    return g

def accepts(rules, s):
    g = parse(rules)
    start = rules[0].split('::=')[0].strip()
    memo = {}
    def ends(sym, i):
        key = (sym, i)
        if key in memo: return memo[key]
        memo[key] = set()
        res = set()
        for alt in g[sym]:
            pos = {i}
            for t in alt:
                nxt = set()
                for p in pos:
                    if t == '<space>':
                        if p < len(s) and s[p] == ' ': nxt.add(p + 1)
                    elif t.startswith('<') and len(t) > 2:
                        nxt |= ends(t, p)
                    elif p < len(s) and s[p] == t:
                        nxt.add(p + 1)
                pos = nxt
                if not pos: break
            res |= pos
        memo[key] = res
        return res
    return len(s) in ends(start, 0)

# (context sentence, bullets, examples, rules, invalid strings, source, rating)
C = [
 ('A public library gives every member a unique card code. The code comprises:', ['the letters LIB', 'a hyphen', 'five digits', 'a check letter from A to F'], ['LIB-40213C', 'LIB-00981A'],
  ['<card> ::= LIB-<number><check>', '<number> ::= <digit><digit><digit><digit><digit>', '<check> ::= A | B | C | D | E | F', DIGIT], ['LIB-4021C', 'LIB-40213G', 'LIB40213C'], '2018 C1 Q9', 1700),
 ('A council issues a unique code for each parking permit. The code comprises:', ['a zone letter, which is N, S, E or W', 'the last two digits of the year', 'a hyphen', 'a permit number of one or more digits'], ['N27-4410', 'W26-7'],
  ['<permit> ::= <zone><year>-<number>', '<zone> ::= N | S | E | W', '<year> ::= <digit><digit>', '<number> ::= <digit> | <digit><number>', DIGIT], ['X27-4410', 'N2-44', 'N27-'], '2019 C1 Q10', 1740),
 ('A warehouse labels every storage bin with a location code. The code comprises:', ['an aisle letter from A to H', 'a full stop', 'a shelf number from 1 to 6', 'a full stop', 'a position given as two digits'], ['A.4.17', 'H.1.03'],
  ['<location> ::= <aisle>.<shelf>.<position>', '<aisle> ::= A | B | C | D | E | F | G | H', '<shelf> ::= 1 | 2 | 3 | 4 | 5 | 6', '<position> ::= <digit><digit>', DIGIT], ['J.4.17', 'A.7.17', 'A.4.7'], '2020 C1 Q8', 1720),
 ('An airline gives every flight a flight number. The flight number comprises:', ['two upper case letters that identify the airline', 'between one and four digits'], ['KL1204', 'BA9', 'EZ340'],
  ['<flight> ::= <letter><letter><num>', '<num> ::= <digit> | <digit><digit> | <digit><digit><digit> | <digit><digit><digit><digit>', UPPER, DIGIT], ['K1204', 'KL12045', 'KL'], '2021 C1 Q7', 1700),
 ('A gym uses a code to open each locker. The code comprises:', ['one or more colour letters, each of which is R, G, B or Y', 'a hash symbol (#)', 'a two-digit locker number'], ['RGY#07', 'B#40'],
  ['<code> ::= <colours>#<locker>', '<colours> ::= <colour> | <colour><colours>', '<colour> ::= R | G | B | Y', '<locker> ::= <digit><digit>', DIGIT], ['#07', 'RGX#07', 'RG#7'], '2022 C1 Q8', 1740),
 ('A train company prints a seat reservation code on each ticket. The code comprises:', ['a coach letter from A to H', 'a seat number from 1 to 80, written without leading zeros', 'W for a window seat or A for an aisle seat'], ['D57W', 'A8A', 'H80W'],
  ['<seat> ::= <coach><number><side>', '<coach> ::= A | B | C | D | E | F | G | H', '<number> ::= <nonzero> | <one-to-seven><digit> | 80', '<nonzero> ::= 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9', '<one-to-seven> ::= 1 | 2 | 3 | 4 | 5 | 6 | 7', '<side> ::= W | A', DIGIT],
  ['D81W', 'D07W', 'J57W', 'D57'], '2024 C1 Q10', 1880),
 ('A timetable stores times in the 24-hour format HH:MM. A time comprises:', ['an hour from 00 to 23', 'a colon', 'minutes from 00 to 59'], ['07:45', '23:59', '00:00'],
  ['<time> ::= <hour>:<minute>', '<hour> ::= <zero-one><digit> | 2<zero-three>', '<minute> ::= <zero-five><digit>', '<zero-one> ::= 0 | 1', '<zero-three> ::= 0 | 1 | 2 | 3', '<zero-five> ::= 0 | 1 | 2 | 3 | 4 | 5', DIGIT],
  ['24:00', '12:60', '7:45'], '2024 C1 Q10', 1860),
 ('In a programming language, a variable identifier must follow these rules:', ['it starts with a lower case letter', 'it is followed by any number of lower case letters, digits or underscores'], ['total', 'x', 'lap_time2'],
  ['<identifier> ::= <letter> | <letter><rest>', '<rest> ::= <char> | <char><rest>', '<char> ::= <letter> | <digit> | _', LOWER, DIGIT], ['2total', '_x', 'Total'], '2017 C1 Q8', 1740),
 ('A social media app allows hashtags in posts. A hashtag comprises:', ['a hash symbol (#)', 'one or more characters, each of which is a lower case letter or a digit'], ['#revision', '#f1', '#2027'],
  ['<hashtag> ::= #<body>', '<body> ::= <char> | <char><body>', '<char> ::= <letter> | <digit>', LOWER, DIGIT], ['#', 'revision', '#Revision'], '2019 C1 Q10', 1700),
 ('A school creates a login for every member of staff. The login comprises:', ['the surname, as one or more lower case letters', 'a full stop', 'the first initial as one lower case letter', 'two digits for the year the member of staff started'], ['jones.k19', 'li.a24'],
  ['<login> ::= <surname>.<letter><digit><digit>', '<surname> ::= <letter> | <letter><surname>', LOWER, DIGIT], ['.k19', 'jones.k1', 'jones.19'], '2020 C1 Q8', 1700),
 ('A mapping app uses grid references. A grid reference comprises:', ['two square letters, each of which is H, N, S or T', 'then 2, 4 or 6 digits'], ['SN6532', 'TH19', 'NS413276'],
  ['<reference> ::= <square><square><digits>', '<square> ::= H | N | S | T', '<digits> ::= <pair> | <pair><pair> | <pair><pair><pair>', '<pair> ::= <digit><digit>', DIGIT], ['SN653', 'SX6532', 'SN'], '2021 C1 Q7', 1780),
 ('A weather station records each latitude to one decimal place, from -90.0 to 90.0. A latitude comprises:', ['an optional minus sign', 'a whole number of degrees from 0 to 90', 'a decimal point', 'one digit after the decimal point, which must be 0 when the degrees are 90'], ['51.4', '-33.9', '90.0', '0.5'],
  ['<latitude> ::= <value> | -<value>', '<value> ::= <degrees>.<digit> | 90.0', '<degrees> ::= <digit> | <one-to-eight><digit>', '<one-to-eight> ::= 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8', DIGIT], ['90.5', '91.0', '51', '-'], '2024 C1 Q10', 1900),
 ('A bus company names each route. A route name comprises:', ['a number of one, two or three digits', 'optionally followed by one letter, A, B or X'], ['132X', '7', '45B'],
  ['<route> ::= <num> | <num><suffix>', '<num> ::= <digit> | <digit><digit> | <digit><digit><digit>', '<suffix> ::= A | B | X', DIGIT], ['1324', '13C', 'X'], '2022 C1 Q8', 1700),
 ('An online shop gives each product a stock code. The code comprises:', ['a category, which is TOY, GAR or KIT', 'a hyphen', 'a size, which is S, M, L or XL', 'a hyphen', 'a four-digit number'], ['KIT-XL-0042', 'TOY-S-9310'],
  ['<stock> ::= <category>-<size>-<number>', '<category> ::= TOY | GAR | KIT', '<size> ::= S | M | L | XL', '<number> ::= <digit><digit><digit><digit>', DIGIT], ['KIT-XXL-0042', 'BAG-S-9310', 'KIT-S-42'], '2018 C1 Q9', 1700),
 ('A camera saves each photo with a file name. The file name comprises:', ['the characters IMG_', 'four digits', 'an extension, which is .jpg or .png'], ['IMG_0457.png', 'IMG_2210.jpg'],
  ['<filename> ::= IMG_<digit><digit><digit><digit><extension>', '<extension> ::= .jpg | .png', DIGIT], ['IMG_457.png', 'IMG_0457.gif', 'img_0457.png'], '2019 C1 Q10', 1640),
 ('An exam board identifies each entry with a code. The code comprises:', ['a five-digit centre number', 'a forward slash', 'a four-digit candidate number', 'an optional letter R if the entry is a resit'], ['68402/0153', '10077/2219R'],
  ['<entry> ::= <centre>/<candidate> | <centre>/<candidate>R', '<centre> ::= <digit><digit><digit><digit><digit>', '<candidate> ::= <digit><digit><digit><digit>', DIGIT], ['68402/015', '6840/0153', '68402/0153S'], '2020 C1 Q8', 1680),
 ('A hospital labels every bed. The label comprises:', ['a ward letter from A to F', 'a bed number from 1 to 24, written without leading zeros'], ['C17', 'A3', 'F24'],
  ['<bed> ::= <ward><number>', '<ward> ::= A | B | C | D | E | F', '<number> ::= <nonzero> | 1<digit> | 2<zero-four>', '<nonzero> ::= 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9', '<zero-four> ::= 0 | 1 | 2 | 3 | 4', DIGIT], ['C25', 'C07', 'G17', 'C0'], '2024 C1 Q10', 1860),
 ('A web page sets colours using a colour code. The code comprises:', ['a hash symbol (#)', 'either exactly six or exactly three hexadecimal digits (0 to 9 and A to F)'], ['#1F8A3C', '#FFF'],
  ['<colour> ::= #<hex><hex><hex> | #<hex><hex><hex><hex><hex><hex>', '<hex> ::= <digit> | A | B | C | D | E | F', DIGIT], ['#1F8A3', '#1G8A3C', '1F8A3C'], '2021 C1 Q7', 1720),
 ('A library catalogue allows searches that combine words. A search comprises:', ['one or more terms joined by AND or OR, with a single space either side', 'each term is a word, which may be preceded by NOT and a space', 'a word is one or more lower case letters'], ['cats', 'cats AND NOT dogs', 'rugby OR football OR cricket'],
  ['<search> ::= <term> | <term><space><op><space><search>', '<term> ::= <word> | NOT<space><word>', '<op> ::= AND | OR', '<word> ::= <letter> | <letter><word>', LOWER],
  ['cats AND', 'AND dogs', 'cats  AND dogs', 'Cats'], '2024 C1 Q10', 1920),
 ('A car park prints a code on each ticket. The code comprises:', ['the letter P', 'a level number from 0 to 4', 'a bay letter from A to J', 'a two-digit bay number'], ['P3G14', 'P0A01'],
  ['<ticket> ::= P<level><bay><digit><digit>', '<level> ::= 0 | 1 | 2 | 3 | 4', '<bay> ::= A | B | C | D | E | F | G | H | I | J', DIGIT], ['P5G14', 'P3K14', 'P3G4'], '2018 C1 Q9', 1660),
 ('Each device on a school network has an address made of four numbers separated by full stops. Each number is from 0 to 255, written without leading zeros.', [], ['192.168.0.25', '10.0.255.7'],
  ['<address> ::= <octet>.<octet>.<octet>.<octet>', '<octet> ::= <digit> | <nonzero><digit> | 1<digit><digit> | 2<zero-four><digit> | 25<zero-five>', '<nonzero> ::= 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9', '<zero-four> ::= 0 | 1 | 2 | 3 | 4', '<zero-five> ::= 0 | 1 | 2 | 3 | 4 | 5', DIGIT],
  ['192.168.0.256', '192.168.01.25', '192.168.0', '300.1.1.1'], '2024 C1 Q10', 1940),
 ('A company gives each phone an extension number. An extension comprises:', ['a first digit, which is 2 or 7', 'then two or three more digits'], ['204', '7319'],
  ['<extension> ::= <first><digit><digit> | <first><digit><digit><digit>', '<first> ::= 2 | 7', DIGIT], ['304', '20', '73190'], '2022 C1 Q8', 1640),
]

def rule_rows(rules, marks):
    rows = [['', 'One mark for each correct rule (the order of the rules does not matter, and other names for the non-terminals are fine). Answer not correct if BNF notation is used incorrectly. Recursion must repeat the same item on both sides of the rule.']]
    for i, r in enumerate(rules):
        rows.append(['1' if i < marks else 'ALT 1', r])
    return rows

def syntax_rows(rules):
    split = [[x.strip() for x in r.split('::=')] for r in rules]
    rec = any(name in body for name, body in split)  # a rule that uses itself
    opt = any(re.search(r'<[\w-]+> \| .*<[\w-]+>(<|\w)', body) for name, body in split)  # longer and shorter versions of the same part
    rows = [['1', 'each part of the code in order, as boxes on one path, with the literal characters in rounded boxes (terminals)'],
            ['1', 'the choices for each restricted part shown as parallel branches'],
            ['1', 'a loop arrow back over the repeated part for "one or more"' if rec else 'the right number of repeats for each part, with a branch that skips any item that may be left out' if opt else 'the right number of repeats for each fixed length part, drawn as separate boxes, not a loop'],
            ['1', 'entry and exit arrows, with arrows showing the direction (must have arrows for repetition)']]
    return rows

def register(B):
    for i, (ctx, bullets, ex, rules, bad, src, r) in enumerate(C):
        for e in ex: assert accepts(rules, e), (rules[0], e)
        for b in bad: assert not accepts(rules, b), (rules[0], b)
        name = rules[0].split('::=')[0].strip()[1:-1]
        stem = ctx + ('\n' + '\n'.join('• ' + b for b in bullets) if bullets else '') + '\n' + ('Examples: ' if len(ex) > 1 else 'Example: ') + ', '.join(ex)
        marks = min(len(rules), 8)
        what = {'card': 'card code', 'permit': 'permit code', 'location': 'location code', 'flight': 'flight number', 'code': 'locker code', 'seat': 'seat reservation code', 'time': 'time',
                'identifier': 'variable identifier', 'hashtag': 'hashtag', 'login': 'staff login', 'reference': 'grid reference', 'latitude': 'latitude', 'route': 'route name',
                'stock': 'stock code', 'filename': 'file name', 'entry': 'entry code', 'bed': 'bed label', 'colour': 'colour code', 'search': 'search', 'ticket': 'ticket code',
                'address': 'device address', 'extension': 'extension number'}[name]
        q_bnf = 'Produce a Backus-Naur Form (BNF) definition for the %s.' % what
        expl = 'Model BNF, checked against the examples:\n' + '\n'.join(rules) + '\nWrite a rule for every part. "One or more" needs recursion (<x> ::= <item> | <item><x>); a fixed length is written out in full.'
        B.add(TOPIC, SUB, stem + '\n' + q_bnf, scheme=rule_rows(rules, marks), source=src, rating=r, style='exam', tpl='bnf', explanation=expl)
        if i % 2 == 0:
            B.add(TOPIC, SUB, stem, parts=[('a', q_bnf, rule_rows(rules, marks)), ('b', 'Produce an appropriate syntax diagram to define the %s.' % what, syntax_rows(rules))],
                  source='2023 C1 Q6', rating=r + 20, tpl='bnf_syntax', explanation=expl)
        # skill: which strings are valid? (computed by the recogniser)
        tests = ex[:1] + bad[:3]
        verdicts = ['%s is %s' % (t, 'valid' if accepts(rules, t) else 'invalid') for t in tests]
        B.add(TOPIC, SUB, 'The following BNF defines %s:\n%s\nState whether each of the following is valid or invalid:\n%s' % (art(what), '\n'.join(rules), '\n'.join(tests)),
              scheme=[['1', v] for v in verdicts], source=src, style='skill', rating=1640, tpl='bnf_check',
              explanation='Follow the rules from the first one, matching the string one character at a time.')
    TH = [
        ('Explain what is meant by Backus-Naur Form (BNF) and describe the meaning of the symbols ::=, | and < >.', pts(['BNF is a meta-language: a formal notation used to describe the syntax of a language', '::= means "is defined as"', '| means "or", separating alternatives', '< > enclose a non-terminal, an item that is defined by another rule', 'characters outside < > are terminals, which appear in the final string as they are'], 4), '2019 C1 Q10', 1600),
        ('Explain why recursion is needed in BNF to define a whole number of any length, giving an example rule.', pts(['BNF has no symbol for repetition', 'so a rule refers to itself to allow one or more items', '<number> ::= <digit> | <digit><number>', 'the first alternative stops the recursion (a single digit)'], 4), '2017 C1 Q8', 1660),
        ('Describe one advantage of a syntax diagram over BNF, and one advantage of BNF over a syntax diagram.', [['1', 'a syntax diagram is visual, so it is easier for a person to follow'], ['1', 'BNF is text, so it can be processed by a computer, for example to build a parser, and is more compact']], '2023 C1 Q6', 1620),
    ]
    for q, sch, src, r in TH:
        B.add(TOPIC, SUB, q, scheme=sch, source=src, style='skill', rating=r, tpl='bnf_theory')
