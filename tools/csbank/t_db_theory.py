"""Describe and explain questions for Databases and SQL: database concepts, Big Data and analytics, and file
organisation (which has no app topic of its own, docs/cs-c2-replication.md section 6). Written by hand from the real
schemes' wording ("Award one mark for each of the following, up to a maximum of ...", one identify + one expand).
Twins name the real question whose shape they copy. Spec points never examined borrow the nearest real shape."""
from core import pts

TOPIC = 'Databases and SQL'
DB, BIG, FO = 'Database concepts', 'Big Data and analytics', 'File organisation'

UPTO = 'Award up to 2 marks for the description and 1 more for applying it to the bus company.'

def two_terms(a, pa, b, pb):
    """2021 Q1 shape: Explain the terms A and B, 2 marks each"""
    return [('a', 'Explain the term %s.' % a, pts(pa, 2)), ('b', 'Explain the term %s.' % b, pts(pb, 2))]

Q = []
def add(sub, q, rows=None, parts=None, src='', style='exam', r=1640, expl=''):
    Q.append((sub, q, rows, parts, src, style, r, expl))

# ---------- database concepts ----------
add(DB, 'A dog grooming salon stores details of its customers, their dogs and their appointments in a relational database.\nExplain what is meant by data redundancy, data consistency and data independence.',
    pts(['data redundancy: the same data is stored more than once', 'for example a customer\'s address held with every appointment, which wastes storage',
         'data consistency: every copy of a data item has the same value', 'so a change made in one place is made everywhere, for example when a customer moves house',
         'data independence: the way data is stored can change without changing the programs that use it', 'for example a new field can be added to a table without rewriting the booking software']),
    src='2023 C2 Q3', r=1700, expl='One statement and one expansion for each term. Normalised relational databases cut redundancy, which keeps data consistent.')
add(DB, 'Explain the terms primary key and foreign key, using an example of each.',
    parts=two_terms('primary key', ['a field (or fields) that uniquely identifies each record in a table', 'for example StudentID in a STUDENT table', 'it cannot be empty or repeated'],
                    'foreign key', ['a field in one table that is the primary key of another table', 'it links the two tables, for example StudentID in a LOAN table', 'it allows records to be matched across the tables']),
    src='2021 C2 Q1', r=1580)
add(DB, 'A database for a vet surgery is being normalised.\nDescribe what must be done to a table in second normal form to put it into third normal form.',
    [['1', 'remove any transitive dependencies'], ['1', 'so that every non-key field depends only on the primary key, for example the owner\'s phone number depends on OwnerID, not on AnimalID, so it moves to an OWNER table']],
    src='SAM C2 Q3', r=1700)
add(DB, 'Explain the terms validation and verification, giving an example of each.',
    parts=two_terms('validation', ['a check made by the computer that data is sensible and follows set rules', 'for example a range check that a mark is between 0 and 100', 'it cannot check that data is correct, only that it is reasonable'],
                    'verification', ['a check that data has been copied or entered accurately', 'for example double entry of a password, or a person proofreading the data against the original form', 'it does not check that the data is sensible']),
    src='2021 C2 Q1', r=1580)
add(DB, 'Explain the terms database management system and data dictionary.',
    parts=two_terms('database management system', ['software that controls the creation, use and maintenance of a database', 'it manages access, security, backups and concurrent use, so programs do not handle the files directly'],
                    'data dictionary', ['a file within the DBMS that holds data about the data (metadata)', 'for each field its name, data type, size, validation rules and relationships']),
    src='2021 C2 Q1', r=1640)
add(DB, 'A hospital database is used by receptionists, nurses and consultants.\nDescribe how user views and access levels can be used to protect the data held in the database.',
    pts(['each group of users is given a view: they see only the fields and records they need', 'for example receptionists see contact details and appointments but not medical notes',
         'access levels set what each user can do: read only, edit, add or delete', 'for example only consultants can change a diagnosis', 'this reduces accidental and deliberate damage and protects confidential data'], 4),
    src='2023 C2 Q5', r=1660)
add(DB, 'Explain the purpose of an index in a database, and describe one disadvantage of creating an index on every field.',
    parts=[('a', 'Explain the purpose of an index in a database.', pts(['an index holds the values of a field with a pointer to each record', 'so a record can be found directly without searching the whole table, which makes queries faster'])),
           ('b', 'Describe one disadvantage of creating an index on every field.', pts(['each index takes extra storage', 'every insert, update or delete must also update every index, which slows changes down'], 2))],
    src='2023 C2 Q5', r=1680)
add(DB, 'A small business keeps its customer and order data in a flat file spreadsheet.\nDescribe two advantages of moving this data into a relational database.',
    pts(['less data redundancy: each customer is stored once in a CUSTOMER table', 'so storage is saved and there is less chance of different copies disagreeing',
         'better data integrity: a change is made in one place only', 'so every order shows the up to date customer details',
         'data can be queried across tables with SQL', 'so management reports can be produced quickly',
         'security: access levels and user views can be set by the DBMS', 'so staff see only the data they need'], 4,
        note='One mark for each advantage and one for its description, up to a maximum of 4 marks.'),
    src='2019 C2 Q8', r=1600)
add(DB, 'An online ticket agency sells seats for concerts. Customers can buy tickets on the agency\'s website or by phone, and both systems use the same database at the same time.\nDescribe a problem that could occur when two customers try to buy the same seat at the same moment, and explain how the database can prevent it.',
    [['1', 'problem: both transactions read the seat as free before either saves, so the seat is sold twice (data integrity is lost)'],
     ['1', 'the record for the seat is locked while the first transaction updates it'], ['1', 'the second transaction must wait (it is queued) and then sees the seat is sold']],
    src='2020 C2 Q1', r=1720, expl='Record locking is the expected answer. The examiner report says double booking measures were answered poorly (17%), so name the lock and what the second user sees.')
add(DB, 'A warehouse uses real time transaction processing. Several staff can update the stock file at the same time from hand-held terminals.',
    parts=[('a', 'Explain how the stock control system would operate when goods are picked for an order.', pts(['each item is scanned as it is picked', 'the stock level on the master file is reduced immediately', 'the new level is compared with a reorder level', 'items below the reorder level are added to a reorder file straight away'])),
           ('b', 'Two terminals try to update the stock level of the same item at the same time. Describe the problem this could cause and how it can be solved.', [['1', 'problem: one update overwrites the other, so the stock level is wrong'], ['1', 'solution: the record is locked by the first terminal until its update is complete'], ['1', 'the second update is held in a buffer or queue and applied afterwards']])],
    src='2020 C2 Q1', r=1700)
add(DB, 'A booking system for a village hall lets people book rooms online.\nSuggest measures that could be built into the database and booking system to prevent a room being double booked.',
    pts(['make the combination of RoomID, date and time slot unique (a composite key or unique index)', 'so a second booking for the same room and slot is rejected by the DBMS',
         'lock the record while a booking is being made', 'check that the slot is free immediately before the booking is saved', 'show only free slots to the user'], 3),
    src='2020 C2 Q1', r=1760)

# ---------- Big Data and analytics ----------
add(BIG, 'Explain, giving an example of each, the terms Big Data, data mining and predictive analytics.',
    parts=[('a', 'Big Data', [['1', 'data sets too large and complex to process with standard database tools'], ['1', 'high volume, variety and velocity'], ['1', 'example: data from GPS trackers or social media posts']]),
           ('b', 'data mining', [['1', 'analysing large amounts of data, for example from a data warehouse'], ['1', 'to find patterns, trends and relationships'], ['1', 'example: a retailer finding which products are bought together']]),
           ('c', 'predictive analytics', [['1', 'uses historical data to predict future events'], ['1', 'using statistics and machine learning to give a probability for an outcome'], ['1', 'example: an insurer predicting the risk of a claim']])],
    src='2020 C2 Q12', r=1640)
add(BIG, 'A national bus company collects journey data from the smart cards used by its passengers.\nExplain the terms data mining and predictive analytics, in the context of the bus company.',
    parts=[('a', 'data mining', pts(['analysing the large set of journey records', 'to find patterns such as the busiest routes and times', 'for example many journeys between two towns on Saturday mornings'], 2, note=UPTO) + [['1', 'applied to the bus company']]),
           ('b', 'predictive analytics', pts(['using the past journey data to predict future demand', 'using statistical models that give a probability', 'for example to plan extra buses for a football match'], 2, note=UPTO) + [['1', 'applied to the bus company']])],
    src='2021 C2 Q6', r=1660)
add(BIG, 'A supermarket chain offers a predictive analytics service to the farms that supply it.',
    parts=[('a', 'Explain what a predictive analytics service could do for the farms.', pts(['collects large amounts of data such as sales, weather and prices', 'applies statistical algorithms and machine learning', 'to give the likelihood of future outcomes, such as demand for a crop next season', 'based on historical data', 'results shown as visualisations such as charts', 'data is cleansed before analysis'], 4)),
           ('b', 'Identify two sources of unstructured data the supermarket could use.', pts(['customer comments on social media', 'reviews written on its website', 'images from in-store cameras', 'free text answers to customer surveys'], 2))],
    src='2023 C2 Q2', r=1640)
add(BIG, 'A chain of estate agents has a branch in every large town in Wales.',
    parts=[('a', 'Explain why the company might use a distributed database.', pts(['the data is very large, so it is spread over computers at the branches', 'each branch holds the data it uses most, so access is faster', 'processing is shared between the branch computers', 'the system keeps working if one site fails'], 3) + [['', 'Also credit the disadvantage that keeping all copies up to date is hard, if it is part of the explanation.']]),
           ('b', 'State what is meant by Big Data.', [['1', 'data too large or complex to be handled by standard database techniques']]),
           ('c', 'Describe, using an example, how data mining could help the company.', [['1', 'analysis of large amounts of stored data, for example from a data warehouse'], ['1', 'to find patterns and trends'], ['1', 'example: which house types sell fastest in each town'], ['1', 'so it can advise sellers on price or target buyers with offers']])],
    src='SAM C2 Q8', r=1640)
add(BIG, 'A national retailer stores five years of sales data from all of its shops in a data warehouse.\nExplain what is meant by a data warehouse and describe how the retailer could use it.',
    pts(['a large store of historical data copied from the day to day (operational) systems', 'data from many sources is cleaned and put into one consistent format', 'it is used for analysis and reports, not for processing transactions',
         'the retailer can mine it for trends, such as seasonal demand', 'so it can plan stock and staffing', 'or target customers with offers'], 4),
    src='2021 C2 Q6', r=1660)

# ---------- file organisation ----------
add(FO, 'A mobile phone company stores customer records in files on disk.',
    parts=[('a', 'Explain why a file of fixed length records can be searched and updated faster than a file of variable length records.', pts(['the position of a record can be calculated as record length x record number', 'so a record can be read directly, or a binary search used', 'variable length records must be read one after another (a linear search)', 'a fixed length record can be updated in place', 'a longer variable length record may not fit, so the file must be rewritten'], 4)),
           ('b', 'Describe a situation where variable length records would be more suitable.', [['1', 'records whose sizes differ greatly, for example customer comments or call logs'], ['1', 'because fixed length records would waste a lot of space']])],
    src='2019 C2 Q8', r=1680)
add(FO, 'Describe a data processing system which makes use of a master file and a transaction file to produce monthly payslips for the staff of a large company.',
    [['', 'Award marks for inputs (up to 2), processing (up to 3) and outputs (up to 3).'],
     ['1', 'input: hours worked, overtime and absence for each employee'], ['1', 'input: new starters, leavers and changes of pay rate'],
     ['1', 'the transaction file is sorted into the same key order as the master file (EmployeeID)'], ['1', 'the transaction file is merged with the master file to produce a new master file'], ['1', 'gross pay, tax, National Insurance and net pay are calculated for each employee'],
     ['1', 'output: an updated master file'], ['1', 'output: payslips for every employee'], ['1', 'output: an error log of invalid transactions, and payments to the bank']],
    src='2020 C2 Q9', r=1640)
add(FO, 'Describe the steps taken to update a sequential master file using a transaction file.',
    pts(['the transaction file is sorted into the same key order as the master file', 'a record is read from each file', 'if the keys match, the master record is updated and written to a new master file',
         'if the master key is smaller, the master record is copied unchanged to the new file', 'a new record (insert) is written in key order; a delete is simply not copied',
         'this repeats to the end of both files', 'the old master is kept as a backup (generations)'], 6),
    src='2020 C2 Q9', r=1760, expl='A sequential file cannot be changed in place, so the update always writes a whole new master file. The old one becomes the father generation.')
add(FO, 'Compare sequential and indexed sequential file organisation, including how records are added and deleted.',
    pts(['sequential: records are stored one after another in key order', 'to find a record, every record before it must be read',
         'to add or delete a record, the whole file is copied to a new file with the change made', 'indexed sequential: records are in key order and in blocks, with an index (often multi-level) giving the block of each key',
         'a record can be found directly using the index, or read in order for batch processing', 'new records go into an overflow area, and deleted records are only marked as deleted', 'the file is reorganised from time to time'], 5,
        note='Award one mark for each point, up to a maximum of 5 marks. If adding and deleting are not discussed, maximum 4. If only one organisation is discussed, maximum 2.'),
    src='SAM C2 Q4', r=1760)
add(FO, 'A stock file is stored using random (direct) access organisation.\nDescribe how a record is stored and found in this type of file.',
    pts(['a hashing algorithm is applied to the record key', 'to calculate the address (block) where the record is stored', 'to find the record the same algorithm is applied to the key and the record is read directly',
         'no index or search is needed, so access is very fast', 'if two keys give the same address (a collision) the record is put in an overflow area or the next free space'], 4),
    src='SAM C2 Q4', r=1780, expl='The examiner reports show random access files are answered badly (about 29%). The key word is the hashing algorithm that turns the key into an address.')
add(FO, 'Explain the difference between a serial file and a sequential file, and give a suitable use for each.',
    parts=[('a', 'serial file', [['1', 'records are stored in the order they were added (time order), not in key order'], ['1', 'use: a transaction file of sales made during a day, or a log file']]),
           ('b', 'sequential file', [['1', 'records are stored in order of a key field'], ['1', 'use: a master file updated in a batch, such as payroll']])],
    src='2021 C2 Q1', r=1600)
add(FO, 'Describe how a record is found in an indexed sequential file that uses a multi-level index.',
    pts(['the key is compared with the entries in the top level index', 'which points to the correct lower level index (for example a cylinder index)', 'the lower level index is searched to find the block (track) holding the key',
         'the block is read and searched sequentially for the record', 'if the record is not in the block, the overflow area is searched'], 4),
    src='SAM C2 Q4', r=1760)
add(FO, 'An indexed sequential file has had many records added and deleted.',
    parts=[('a', 'Explain why the file needs to be reorganised from time to time.', pts(['new records are placed in overflow areas', 'so finding them needs extra searching and access gets slower', 'deleted records are only marked, so space is wasted'], 2)),
           ('b', 'Describe what happens when the file is reorganised.', [['1', 'the records, including those in overflow, are rewritten in key order into a new file'], ['1', 'records marked as deleted are left out and the index is rebuilt']])],
    src='SAM C2 Q4', r=1700)
add(FO, 'A building society keeps its customer accounts on a master file that is updated every night.',
    parts=[('a', 'Describe the grandfather, father, son method of backing up the master file.', [['1', 'each update creates a new master file (son) from the old one (father) and the transactions'], ['1', 'the previous two generations and their transaction files are kept'], ['1', 'if the son is lost or corrupted it can be recreated by running the transactions against the father']]),
           ('b', 'Explain the purpose of a transaction log.', [['1', 'a record of every change made to the data since the last backup'], ['1', 'so the data can be brought up to date after a failure by applying the logged transactions to the backup']]),
           ('c', 'Explain the difference between archiving and backing up data.', [['1', 'a backup is a copy of current data kept so it can be restored if lost'], ['1', 'an archive is old data no longer in use, moved off the main system and kept for reference or legal reasons']])],
    src='SAM C2 Q4', r=1660)
add(FO, 'Explain why data is backed up and why backups should be stored off site.',
    [['1', 'so data can be restored if it is lost, corrupted, deleted by mistake or encrypted by ransomware'], ['1', 'off site (or in the cloud) so a fire, flood or theft at the main site does not destroy the backup as well'],
     ['', 'Award one mark for each point, up to a maximum of 2 marks.'], ['ALT 1', 'backups must be made regularly and tested so that recent data can be recovered']],
    src='2019 C2 Q8', style='skill', r=1560)

def register(B):
    for i, (sub, q, rows, parts, src, style, r, expl) in enumerate(Q):
        B.add(TOPIC, sub, q, scheme=rows, parts=parts, source=src if style == 'exam' else '', style=style, rating=r, tpl='dbt_%d' % i, explanation=expl)
