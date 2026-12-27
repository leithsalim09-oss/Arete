"""Databases and SQL, second set: the commands in the specification's list (Note 4) that the first set never used (OR,
<>, GROUP BY, parentheses, NOT NULL read from a scenario), queries over three tables, queries to read or correct, and
normalisation questions about why a design is wrong. Every command, including the faulty ones and the wrong answers they
give, is run on SQLite against the printed tables, and the output is written into the explanation."""
import re, sqlite3
from core import svg_tables
from more import S, Set
from t_sql import to_exec, show

SQ, JN, CR, IU, ER, DB_ = 'SELECT queries', 'Sub queries and joins', 'CREATE TABLE', 'INSERT and UPDATE', 'ER diagrams and normalisation', 'Database concepts'

class D:
    """tables: [(NAME, [(field, type)...], [rows])]"""
    def __init__(self, *tables):
        self.t, self.c = tables, sqlite3.connect(':memory:')
        for n, f, rows in tables:
            self.c.execute('CREATE TABLE %s (%s)' % (n, ', '.join('%s %s' % (a, {'INT': 'INTEGER', 'NUM': 'REAL', 'BOOLEAN': 'INTEGER'}.get(t, 'TEXT')) for a, t in f)))
            for r in rows: self.c.execute('INSERT INTO %s VALUES (%s)' % (n, ','.join('?' * len(r))), [int(v == 'TRUE') if t == 'BOOLEAN' else v for v, (a, t) in zip(r, f)])
    def fig(self):
        return svg_tables([(n, [a for a, _ in f], [[('%.2f' % v if t == 'NUM' else show(v, 'DATE') if t == 'DATE' else str(v)) for v, (a, t) in zip(r, f)] for r in rows]) for n, f, rows in self.t])
    def run(self, sql): return self.c.execute(to_exec(sql)).fetchall()
    def out(self, sql, want=None):
        rows = self.run(sql)
        assert rows, sql
        f = lambda v: '%.2f' % v if isinstance(v, float) else re.sub(r'^(\d{4})-(\d\d)-(\d\d)$', r'\3/\2/\1', str(v))
        got = '; '.join(', '.join(f(v) for v in r) for r in rows)
        assert want is None or got == want, (sql, got)
        return got
    def schema(self): return '\n'.join('%s (%s)' % (n, ', '.join(a for a, _ in f)) for n, f, _ in self.t)

def model(sql, out=None): return '!Model answer: ' + sql + '.' + (' On the sample data this outputs: ' + out + '.' if out else '')

def register(B):
    A = Set(B, 'Databases and SQL', 'db2').add
    FIGS, FIG1 = '\nThe data in the tables is shown in Figure 1.', '\nThe data in the table is shown in Figure 1.'

    # ---------------- OR, <>, parentheses ----------------
    d = D(('CAMP', [('CampID', 'TEXT'), ('Activity', 'TEXT'), ('County', 'TEXT'), ('Price', 'NUM'), ('PlacesLeft', 'INT')],
           [('C01', 'Sailing', 'Gwynedd', 240.0, 6), ('C02', 'Climbing', 'Powys', 185.0, 0), ('C03', 'Sailing', 'Pembrokeshire', 310.0, 4), ('C04', 'Climbing', 'Gwynedd', 205.0, 9), ('C05', 'Drama', 'Powys', 150.0, 12), ('C06', 'Sailing', 'Gwynedd', 275.0, 0)]))
    good = "SELECT CampID, Price FROM CAMP WHERE (Activity = 'Sailing' OR Activity = 'Climbing') AND PlacesLeft > 0"
    wrong = good.replace('(', '').replace(')', '')
    og, ow = d.out(good, 'C01, 240.00; C03, 310.00; C04, 205.00'), d.out(wrong)
    assert og != ow and 'C06' in ow
    A(SQ, 1920, '2023 C2 Q7', 'OR and parentheses are in the specification list but the first set never used them; the wrong version still runs, so the learner has to reason about order',
      'A company runs summer camps. Details of the camps are stored in a table called CAMP:\n' + d.schema() + FIG1 + '\nA parent wants the CampID and Price of all sailing or climbing camps that still have places left. A student writes this command:\n' + wrong,
      ('a', 'State the output of the student\'s command when it is run on the data in Figure 1.', S(2, 'C01, C03 and C04 with their prices, which are correct', 'and also C06, 275.00, which has no places left', '!Output: ' + ow + '.')),
      ('b', 'Explain why the command gives a camp that the parent does not want.', S(2, 'AND is carried out before OR', 'so the test on PlacesLeft is applied only to climbing camps, and every sailing camp is output')),
      ('c', 'Write the correct command.', S(2, 'parentheses around the two activities joined by OR', 'AND PlacesLeft > 0 after the parentheses', model(good, og))), diagram=d.fig())
    sql = "SELECT Activity, County, Price FROM CAMP WHERE County <> 'Powys' AND Price <= 250 ORDER BY Price"
    A(SQ, 1720, '2023 C2 Q7', 'a routine two condition filter, with the <> operator that the specification lists and the bank had not tested',
      'A company runs summer camps. Details of the camps are stored in a table called CAMP:\n' + d.schema() + FIG1 + '\nWrite an SQL command to output the Activity, County and Price of all camps that are not in Powys and cost £250 or less, with the cheapest first.',
      scheme=S(3, 'SELECT Activity, County, Price FROM CAMP', "WHERE County <> 'Powys' AND Price <= 250", 'ORDER BY Price (accept ASC)', '!Accept NOT County = \'Powys\'. Do not accept quotes around 250.', model(sql, d.out(sql))), diagram=d.fig())

    # ---------------- GROUP BY ----------------
    d = D(('SALE', [('SaleNo', 'INT'), ('Shop', 'TEXT'), ('Item', 'TEXT'), ('Quantity', 'INT'), ('Amount', 'NUM')],
           [(1, 'Bangor', 'Rucksack', 2, 90.0), (2, 'Tenby', 'Tent', 1, 160.0), (3, 'Bangor', 'Stove', 3, 105.0), (4, 'Brecon', 'Rucksack', 1, 45.0), (5, 'Tenby', 'Stove', 1, 35.0), (6, 'Bangor', 'Tent', 1, 160.0)]))
    s1 = 'SELECT Shop, SUM(Amount) FROM SALE GROUP BY Shop'
    s2 = "SELECT Item, SUM(Quantity) FROM SALE WHERE Shop <> 'Brecon' GROUP BY Item"
    A(SQ, 1840, '2023 C2 Q7', 'GROUP BY is in the specification list but on none of the papers held, so it is asked with its purpose first and a query to read before one to write',
      'An outdoor clothing company stores its sales in a table called SALE:\n' + d.schema() + FIG1,
      ('a', 'State the output of this command when it is run on the data in Figure 1: ' + s1, S(2, 'one row for each shop: Bangor, Brecon and Tenby', 'with the correct totals: Bangor 355.00, Brecon 45.00, Tenby 195.00', '!Accept the rows in any order.')),
      ('b', 'Explain the purpose of GROUP BY in this command.', S(2, 'records with the same value of Shop are put together in a group', 'and SUM then gives one total for each group instead of one for the whole table')),
      ('c', 'Write an SQL command to output each Item and the total Quantity sold, leaving out sales made in Brecon.', S(3, 'SELECT Item, SUM(Quantity) FROM SALE', "WHERE Shop <> 'Brecon'", 'GROUP BY Item, after the WHERE clause', model(s2, d.out(s2)))), diagram=d.fig(),
      expl='Order of the clauses: SELECT, FROM, WHERE, GROUP BY, ORDER BY. WHERE removes records before the groups are made.')
    assert d.out(s1) == 'Bangor, 355.00; Brecon, 45.00; Tenby, 195.00'
    d = D(('VISIT', [('VisitID', 'INT'), ('PatientNo', 'TEXT'), ('Clinic', 'TEXT'), ('Minutes', 'INT')],
           [(1, 'P17', 'Eye', 20), (2, 'P22', 'Skin', 15), (3, 'P17', 'Eye', 10), (4, 'P31', 'Eye', 25), (5, 'P22', 'Heart', 40)]))
    s1 = 'SELECT Clinic, COUNT(VisitID) FROM VISIT GROUP BY Clinic'
    A(SQ, 1760, '2020 C2 Q4', 'a single GROUP BY command with one mark for each clause',
      'A hospital stores each visit to its clinics in a table called VISIT:\n' + d.schema() + FIG1 + '\nWrite an SQL command to output the name of each clinic and the number of visits made to it.',
      scheme=S(3, 'SELECT Clinic with COUNT(VisitID) (accept COUNT(*))', 'FROM VISIT', 'GROUP BY Clinic', model(s1, d.out(s1))), diagram=d.fig())

    # ---------------- queries to correct and to read ----------------
    d = D(('TEAM', [('TeamID', 'TEXT'), ('TeamName', 'TEXT'), ('League', 'TEXT')], [('T1', 'Gowerton', 'A'), ('T2', 'Penarth', 'B'), ('T3', 'Rhyl', 'A')]),
          ('PLAYER', [('PlayerID', 'INT'), ('PlayerName', 'TEXT'), ('TeamID', 'TEXT'), ('Goals', 'INT')], [(11, 'E Morgan', 'T1', 9), (12, 'S Khan', 'T3', 14), (13, 'J Price', 'T2', 4), (14, 'L Webb', 'T1', 14)]))
    good = 'SELECT PlayerName, Goals FROM PLAYER WHERE Goals >= 10 ORDER BY Goals DESC'
    A(SQ, 1800, '2021 C2 Q4', 'correcting a faulty command: each error is one that loses marks in real scripts (quotes, a missing comma, clause order, "or more")',
      'A hockey association uses two tables:\n' + d.schema() + FIGS + "\nThis command should output the PlayerName and Goals of all players with 10 goals or more, with the highest first, but it contains five errors:\nSELECT PlayerName Goals FROM PLAYER ORDER BY Goals WHERE Goals > '10'",
      scheme=S(5, 'a comma is needed between PlayerName and Goals', 'WHERE must come before ORDER BY', '>= is needed in place of >, because 10 goals should be included', 'there should be no quotes around 10, because Goals is a number', 'DESC is needed so that the highest comes first', model(good, d.out(good))), diagram=d.fig())
    nest = "SELECT TeamName FROM TEAM WHERE TeamID IN (SELECT TeamID FROM PLAYER WHERE Goals > 8)"
    assert d.out(nest) == 'Gowerton; Rhyl'
    A(JN, 1820, '2021 C2 Q4', 'the 2021 sub query to be read rather than written, one level at a time',
      'A hockey association uses two tables:\n' + d.schema() + FIGS + '\nThe following command is run:\n' + nest,
      ('a', 'State the output of the sub query, SELECT TeamID FROM PLAYER WHERE Goals > 8.', S(1, 'T1, T3 and T1')),
      ('b', 'State the output of the whole command.', S(1, 'Gowerton and Rhyl')),
      ('c', 'Explain why Gowerton is output only once although two of its players have more than 8 goals.', S(2, 'the outer query looks at each record in TEAM once', 'and IN only tests whether its TeamID is in the list, however many times it is there')),
      ('d', 'Explain why the command may fail or give the wrong result if IN is replaced by =.', S(1, 'the sub query returns more than one value, and = can only compare with one value')), diagram=d.fig())

    # ---------------- three tables, NOT IN, link table ----------------
    d = D(('STUDENT', [('StudentID', 'TEXT'), ('StudentName', 'TEXT')], [('S1', 'Aisha Noor'), ('S2', 'Tom Rees'), ('S3', 'Grace Eze'), ('S4', 'Owen Hill')]),
          ('CLUB', [('ClubID', 'INT'), ('ClubName', 'TEXT'), ('Day', 'TEXT')], [(1, 'Chess', 'Monday'), (2, 'Robotics', 'Thursday'), (3, 'Choir', 'Thursday')]),
          ('MEMBERSHIP', [('StudentID', 'TEXT'), ('ClubID', 'INT'), ('Paid', 'TEXT')], [('S1', 2, 'Y'), ('S2', 1, 'Y'), ('S2', 2, 'N'), ('S3', 3, 'Y')]))
    j = "SELECT StudentName FROM STUDENT WHERE StudentID IN (SELECT StudentID FROM MEMBERSHIP WHERE ClubID IN (SELECT ClubID FROM CLUB WHERE Day = 'Thursday'))"
    j2 = "SELECT StudentName FROM STUDENT, MEMBERSHIP, CLUB WHERE STUDENT.StudentID = MEMBERSHIP.StudentID AND MEMBERSHIP.ClubID = CLUB.ClubID AND Day = 'Thursday'"
    assert sorted(d.run(j)) == sorted(d.run(j2))
    ni = 'SELECT StudentName FROM STUDENT WHERE StudentID NOT IN (SELECT StudentID FROM MEMBERSHIP)'
    st = 'A school stores its clubs and their members in three tables:\n' + d.schema() + FIGS
    A(JN, 1980, '2021 C2 Q4', 'the 2021 sub query with a second level, because the two tables are linked only through a third',
      st + '\nWrite an SQL command to output the StudentName of every student who belongs to a club that meets on a Thursday.',
      scheme=S(4, 'SELECT StudentName FROM STUDENT', 'WHERE StudentID IN (SELECT StudentID FROM MEMBERSHIP ...', 'WHERE ClubID IN (SELECT ClubID FROM CLUB ...', "WHERE Day = 'Thursday'))", '!Accept a join of the three tables: ' + j2 + '.', model(j, d.out(j))), diagram=d.fig(),
      expl='Work backwards: the clubs on a Thursday, then the memberships of those clubs, then the names of those students.')
    A(JN, 1940, '2020 C2 Q4', 'finding records that are missing, which cannot be done by matching two tables; the wrong command gives a believable answer',
      st + "\nThe head of year wants a list of the students who do not belong to any club. A teacher suggests this command:\nSELECT StudentName FROM STUDENT, MEMBERSHIP WHERE STUDENT.StudentID <> MEMBERSHIP.StudentID",
      ('a', 'Explain why the teacher\'s command does not give the correct list.', S(2, 'it pairs every student with every membership record that belongs to someone else', 'so students who are in a club are output as well, many of them several times')),
      ('b', 'Write a command that gives the correct list.', S(3, 'SELECT StudentName FROM STUDENT', 'WHERE StudentID NOT IN', '(SELECT StudentID FROM MEMBERSHIP)', model(ni, d.out(ni, 'Owen Hill')))), diagram=d.fig())
    cr = "CREATE TABLE MEMBERSHIP (StudentID CHAR(6) NOT NULL, ClubID INT NOT NULL, DateJoined DATETIME NOT NULL, Fee NUMERIC(5,2), PRIMARY KEY (StudentID, ClubID))"
    sqlite3.connect(':memory:').execute(cr)
    A(CR, 1940, '2023 C2 Q7', 'the 2023 CREATE block with a link table: the key has two fields and NOT NULL has to be decided from the scenario',
      'A school database has the tables STUDENT, with the primary key StudentID, and CLUB, with the primary key ClubID. A third table, MEMBERSHIP, records which students belong to which clubs. A student can join many clubs but can join each club only once. The StudentID has 6 characters, such as 24-117, and the ClubID is a whole number. The date on which the student joined must always be entered. The fee, in pounds and pence, is left empty until it has been paid.',
      ('a', 'Explain why neither StudentID nor ClubID can be the primary key of MEMBERSHIP on its own.', S(2, 'a StudentID appears once for every club that the student joins, and a ClubID once for every member', 'so neither identifies a single record; the two together do')),
      ('b', 'Write an SQL command that will create the MEMBERSHIP table.', S(5, 'CREATE TABLE MEMBERSHIP ( ... ) with the four fields', 'StudentID CHAR(6) and ClubID INT', 'DateJoined DATETIME (or DATE) and Fee NUMERIC(5,2), with the 2 decimal places', 'NOT NULL for DateJoined (and the key fields) but not for Fee', 'PRIMARY KEY (StudentID, ClubID)', '!Accept a separate MembershipID as the primary key only if part (a) has been answered correctly.', model(cr))))

    # ---------------- updating many records ----------------
    d = D(('ROOM', [('RoomNo', 'INT'), ('RoomType', 'TEXT'), ('Floor', 'INT'), ('PricePerNight', 'NUM')], [(101, 'Single', 1, 55.0), (102, 'Double', 1, 80.0), (201, 'Double', 2, 90.0), (202, 'Family', 2, 120.0), (301, 'Double', 3, 100.0)]))
    up = "UPDATE ROOM SET PricePerNight = PricePerNight * 1.1 WHERE RoomType = 'Double'"
    d.run(up); after = d.out("SELECT RoomNo, PricePerNight FROM ROOM WHERE RoomType = 'Double'", '102, 88.00; 201, 99.00; 301, 110.00')
    d2 = D(*d.t)
    A(IU, 1860, '2023 C2 Q7', 'the 2023 one mark UPDATE changed to a calculation on several records, and the mistake of leaving out WHERE',
      'A hotel stores its rooms in a table called ROOM:\n' + d2.schema() + FIG1,
      ('a', 'The price of every double room is increased by 10%. Write an SQL command to make this change.', S(3, 'UPDATE ROOM', 'SET PricePerNight = PricePerNight * 1.1', "WHERE RoomType = 'Double'", '!Accept PricePerNight + PricePerNight * 0.1. ' + model(up)[1:])),
      ('b', 'State the new prices of rooms 201 and 202.', S(1, 'room 201 is £99.00 and room 202 is still £120.00 (both needed)')),
      ('c', 'Explain what would have happened if the WHERE clause had been left out.', S(1, 'the price of every room in the table would have been increased')),
      ('d', 'Describe one way in which the hotel could recover the old prices after such a mistake.', S(2, 'restore the table from the last backup', 'and apply the changes recorded in the transaction log up to the moment before the mistake', 'divide every price that was changed by mistake by 1.1', 'because the same change was made to every record')), diagram=d2.fig())

    # ---------------- normal forms and anomalies ----------------
    fig = svg_tables([('', ['CourseCode', 'StaffID', 'CourseTitle', 'StaffName', 'StaffPhone', 'HoursTaught'], [['FA1', '207', 'First Aid', 'B Lloyd', '4417', '6'], ['FA1', '212', 'First Aid', 'M Aziz', '4420', '2'], ['WD2', '207', 'Web Design', 'B Lloyd', '4417', '10'], ['PH1', '230', 'Photography', 'C Bell', '4402', '8']])])
    A(ER, 1960, 'SAM C2 Q3', 'second normal form with a two field key: partial dependency is on the specification but the first set only asked for the step to third normal form',
      'A training centre stores the hours that its staff teach on each course in one table, shown in Figure 1. The primary key is made of two fields, CourseCode and StaffID.',
      ('a', 'Explain why the table is in first normal form.', S(1, 'every field holds a single (atomic) value and there are no repeating groups')),
      ('b', 'Explain, with an example from the table, why it is not in second normal form.', S(2, 'some non-key fields depend on only part of the primary key (a partial dependency)', 'for example CourseTitle depends on CourseCode alone (or StaffName and StaffPhone depend on StaffID alone)')),
      ('c', 'Course PH1 is taught only by C Bell. Describe the problem that occurs if C Bell leaves and the record is deleted.', S(2, 'the only record of course PH1 is lost', 'so the title of the course is lost as well (a deletion anomaly)')),
      ('d', 'Restructure the data into third normal form, showing the primary key [P] and any foreign keys [F] of each table.', S(4, 'COURSE (CourseCode [P], CourseTitle)', 'STAFF (StaffID [P], StaffName, StaffPhone)', 'TEACHING with HoursTaught and a primary key of CourseCode and StaffID together', 'CourseCode [F] and StaffID [F] shown as foreign keys in TEACHING')), diagram=fig,
      expl='First normal form: single values. Second: every non-key field needs the whole key. Third: no non-key field depends on another non-key field.')
    fig = svg_tables([('', ['OrderNo', 'OrderDate', 'CustomerID', 'CustomerName', 'CustomerTown'], [['5001', '03/02/2027', 'C14', 'Rowan Ellis', 'Cardiff'], ['5002', '03/02/2027', 'C09', 'Mina Patel', 'Barry'], ['5003', '05/02/2027', 'C14', 'Rowan Ellis', 'Cardif'], ['5004', '09/02/2027', 'C14', 'Rowan Ellis', 'Cardiff']])])
    A(ER, 1840, 'SAM C2 Q3', 'the three anomalies found in real data, which shows why normalisation matters; the reports say candidates describe the steps but not the reason',
      'A florist stores its orders in one table. Part of the table is shown in Figure 1. The primary key is OrderNo.',
      ('a', 'Use the data in Figure 1 to give an example of (i) data redundancy and (ii) data inconsistency.', S(2, 'redundancy: the name and town of customer C14 are stored three times', 'inconsistency: the town of customer C14 is Cardiff in two records but Cardif in another')),
      ('b', 'Explain why a new customer who has not yet placed an order cannot be added to this table.', S(1, 'the primary key, OrderNo, would be empty, which is not allowed')),
      ('c', 'Explain why the table is not in third normal form, and state how it should be changed.', S(3, 'CustomerName and CustomerTown depend on CustomerID, which is not the primary key (a transitive dependency)', 'they are moved to a new table, CUSTOMER, with the primary key CustomerID', 'CustomerID stays in the order table as a foreign key')), diagram=fig)
    A(DB_, 1880, '2023 C2 Q5', 'referential integrity asked through what a user would see; it is the reason for foreign keys, which most answers only define',
      'A furniture shop has two tables, linked by CustomerID:\nCUSTOMER (CustomerID, CustomerName, Telephone)\nDELIVERY (DeliveryNo, CustomerID, DeliveryDate, Address)\nThe database management system enforces referential integrity.',
      ('a', 'A member of staff tries to add a delivery for customer C882, but there is no such customer. Describe what the database management system will do and explain why.', S(3, 'the new record is rejected and an error message is shown', 'CustomerID in DELIVERY is a foreign key', 'so its value must already exist as a primary key in CUSTOMER')),
      ('b', 'A customer who has three deliveries asks for their details to be deleted. Explain the problem that this causes and describe one way of dealing with it.', S(3, 'the three delivery records would refer to a customer who does not exist', 'so the deletion is refused while they exist', 'the deliveries are deleted first, or deleted automatically with the customer')))
