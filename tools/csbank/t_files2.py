"""File organisation and shared data, second set: the calculations behind the theory (where a record is, how many reads a
search takes), recovery from backups and a transaction log, and two users changing the same record, which the examiner
reports show is answered worst (17%). The numbers are worked out here."""
import math
from core import svg_tables
from more import S, Set

FO, DB = 'File organisation', 'Database concepts'
sp = lambda n: format(n, ',').replace(',', ' ')

def register(B):
    A = Set(B, 'Databases and SQL', 'fo2').add
    size, n, k = 80, 50000, 1250
    reads = math.ceil(math.log2(n)); assert reads == 16
    A(FO, 1860, '2019 C2 Q8', 'the 2019 "why is fixed length faster" part proved with numbers: the position of a record and the number of reads for each search',
      'A library stores a record for each of its 50 000 books in a sequential file of fixed length records, in order of BookNo. Each record is 80 bytes long. The first record is record number 0 and starts at byte 0.',
      ('a', 'Calculate the byte at which record number 1250 starts.', S(1, '1250 x 80 = %s' % sp(size * k))),
      ('b', 'State the average number of records that a linear search must read to find a book that is in the file.', S(1, 'about half of them: 25 000')),
      ('c', 'Calculate the greatest number of records that a binary search must read.', S(2, '2^15 = 32 768 is less than 50 000 and 2^16 = 65 536 is more', 'so at most 16 records')),
      ('d', 'Explain why a binary search could not be used if the records had variable lengths.', S(2, 'the start of the middle record cannot be calculated from its number', 'so the file has to be read from the beginning')),
      expl='Start of a record = record number x record length. Each step of a binary search halves the records left to search.')
    names = [9, 14, 22, 11, 14]; tot = sum(names); fx, vr = 25 * 5, tot + 5
    A(FO, 1880, '2019 C2 Q8', 'fixed against variable length records as a calculation, with the end markers that candidates forget',
      'A program stores the names of five towns. The lengths of the names are 9, 14, 22, 11 and 14 characters. Each character uses 1 byte.',
      ('a', 'Calculate the space used if each name is stored in a fixed length field of 25 bytes.', S(1, '5 x 25 = %d bytes' % fx)),
      ('b', 'Calculate the space used if each name is stored in a variable length field that ends with a 1 byte marker.', S(2, '9 + 14 + 22 + 11 + 14 = %d' % tot, '%d + 5 markers = %d bytes' % (tot, vr))),
      ('c', 'Explain why the marker is needed.', S(1, 'the program cannot know in advance how long the name is, so the marker shows where one name ends and the next begins')),
      ('d', 'The second name is changed to one that is 3 characters longer. Explain why this is simple with fixed length fields but not with variable length fields.', S(2, 'the new name has 17 characters, which still fits in the 25 bytes, so it is written over the old one', 'with variable length fields it would overwrite the start of the next name, so everything after it has to be moved or the file rewritten')))
    A(FO, 1840, 'SAM C2 Q4', 'grandfather, father, son applied to a failure on a given day; the SAM only asks for a description of the method',
      'A credit union updates its master file at the end of each day by running that day\'s transaction file against it. Three generations of the master file are kept. Each file is named after the day on which it was made.\nOn Thursday evening the update has just finished when the disk holding Thursday\'s master file fails.',
      ('a', 'Name the files that are the son, the father and the grandfather when the disk fails.', S(2, 'son: Thursday\'s master file', 'father: Wednesday\'s master file and grandfather: Tuesday\'s master file')),
      ('b', 'Describe how Thursday\'s master file can be recreated.', S(2, 'load Wednesday\'s master file', 'run Thursday\'s transaction file against it again')),
      ('c', 'Wednesday\'s master file is found to be damaged as well. State which files are needed now, in the order in which they are used.', S(2, 'Tuesday\'s master file, then Wednesday\'s transaction file', 'then Thursday\'s transaction file')),
      ('d', 'State why the generations should not all be kept in the same place.', S(1, 'one fire, flood or theft could destroy all of them')))
    log = [('10:02', 'A17', '-40', 'complete'), ('10:05', 'A52', '+120', 'complete'), ('10:09', 'A17', '+15', 'complete'), ('10:11', 'A52', '-300', 'not complete'), ('10:12', 'A17', '-25', 'complete')]
    a17 = 200 - 40 + 15 - 25; a52 = 350 + 120
    A(FO, 1900, 'SAM C2 Q4', 'the transaction log used to recover data, including a transaction that must not be applied; the bank only had its purpose',
      'A shop gives its customers gift accounts. The accounts are backed up at 10:00, when account A17 holds £200 and account A52 holds £350. The system fails at 10:13. The transaction log since the backup is shown in Figure 1.',
      ('a', 'Calculate the balance of each account after the data has been recovered.', S(3, 'A17: 200 - 40 + 15 - 25 = £%d' % a17, 'A52: 350 + 120 = £%d' % a52, 'the transaction at 10:11 is not applied, because it was not complete')),
      ('b', 'Explain why the transaction log should be stored on a different disk from the accounts.', S(2, 'the failure of one disk would otherwise destroy the data and the log', 'and the changes made since the backup could not be recovered')),
      ('c', 'Describe one other use of the transaction log.', S(2, 'an audit trail showing who changed each account and when', 'so that errors or fraud can be investigated')),
      diagram=svg_tables([('Transaction log', ['Time', 'Account', 'Change (£)', 'Status'], [list(r) for r in log])]))
    A(DB, 1940, '2020 C2 Q1', 'the lost update followed step by step; measures against double booking scored 17%, mostly because the problem itself was not understood',
      'A warehouse has 10 lamps in stock. Two members of staff, using terminals 1 and 2, sell lamps at the same time. The steps are carried out in the order shown in Figure 1.',
      ('a', 'State the number of lamps in stock that is stored after step 6, and the number that should be stored.', S(2, '7 is stored', '3 should be stored (10 - 4 - 3)')),
      ('b', 'Explain how the error happened.', S(2, 'terminal 2 read the stock level before terminal 1 had saved its change', 'so terminal 2 worked from the old value, 10, and its save replaced the change made by terminal 1')),
      ('c', 'Describe how record locking would change the order of the steps so that the correct number is stored.', S(3, 'terminal 1 locks the record when it reads it in step 1', 'terminal 2 has to wait until terminal 1 has saved 6 and released the lock', 'terminal 2 then reads 6, takes away 3 and saves 3')),
      ('d', 'Locking can itself cause a problem called deadlock. Describe how deadlock could occur when each terminal needs two records.', S(2, 'each terminal has locked one record and is waiting for the record that the other has locked', 'so neither can continue or release its lock')),
      diagram=svg_tables([('', ['Step', 'Terminal', 'Action'], [['1', '1', 'reads the stock level'], ['2', '2', 'reads the stock level'], ['3', '1', 'takes away the 4 lamps sold'], ['4', '1', 'saves the new stock level'], ['5', '2', 'takes away the 3 lamps sold'], ['6', '2', 'saves the new stock level']])]))
    assert 10 - 3 == 7
    A(FO, 1940, 'SAM C2 Q4', 'the SAM comparison of file types as a count of disk reads, which shows why random access is chosen; random access scored 29%',
      'A company has a file of 20 000 customer records. The disk reads one block at a time and each block holds 20 records. Three ways of organising the file are being considered:\nsequential\nindexed sequential, with an index that is kept in main memory\ndirect (random) access, using a hashing algorithm',
      ('a', 'Calculate the number of blocks in the file.', S(1, '20 000 / 20 = 1 000')),
      ('b', 'State the average number of blocks that must be read from the disk to find one customer (i) in the sequential file, searching from the start, (ii) in the indexed sequential file, with no overflow, and (iii) in the direct access file, with no collisions.', S(3, 'sequential: about 500', 'indexed sequential: 1, because the index in main memory gives the number of the block', 'direct access: 1, because the block is calculated from the key')),
      ('c', 'Once a month a bill is printed for every customer, in order of customer number. Explain which of the three organisations is the least suitable for this task.', S(2, 'direct access', 'the records are not stored in key order, so they would have to be sorted first or found one at a time')),
      ('d', 'After a year, finding a record in the indexed sequential file takes longer than it did at first. Explain why.', S(2, 'new records have been put in an overflow area', 'so a second read, or a search of the overflow area, is needed until the file is reorganised')))
