# Specimen (SAM) Component 2 (A500U20-1): breakdown with the specimen mark scheme

The Eduqas specimen paper (2014). 2 hours 45 minutes, 100 marks, 11 questions. Format as in `c2-2017.md`. Not a live
paper, but it shows things live papers never asked: sign and magnitude, a register XOR trace, an eight part SQL block
with UPDATE and a two-table WHERE join, mid-square hashing, and a 13 mark banded essay. Answers are from the specimen
scheme; calculations re-checked.

Paper shape: 7, 7, 17, 11, 2, 6, 6, 8, 14, 9, 13.

---

## Q1. Number representation (Data representation). 1 + 2 + 2 + 2. Rank B to A
- **(a)** 16-bit sign and magnitude 1000000000001001 (1): **−9**.
- **(b)** how two's complement is derived, with an example (2): copy from the right up to and including the first 1,
  flip the rest (or flip all bits and add 1, ignore the ninth bit) 1; worked example (00001000 → 11111000) 1.
- **(c)** 22.75 into a 16-bit mantissa / 4-bit exponent (2): 10110.11 → mantissa **0101101100000000** 1, exponent
  **0101** 1.
- **(d)** floating point vs integer (2): bigger range in the same bits 1; but not exact, slower to process, no exact
  zero (any 1) 1.

## Q2. Fetch phase and an XOR register trace (Computer architecture). 3 + 4. Rank A
- **(a)** fetch with the PC, MAR and MDR (3): PC address copied to the MAR; instruction copied to the MDR; PC
  incremented.
- **(b)** trace LOAD 1,d1 / LOAD 2,d2 / XORR 1,2 / STOR 1,d3 / XORR 1,2 with d1 = 1001 0110 1110 1100 and d2 = 1110
  1011 1010 0011 (4): register 1 = d1 1; register 2 = d2 1; after XORR, register 1 = **0111 1101 0100 1111**, stored in
  d3 1; second XORR restores register 1 to **1001 0110 1110 1100** (the original d1) 1.
- **Twin:** a short register-only fragment with a bitwise operation to trace; the hidden point is that XOR twice
  undoes itself.

## Q3. Foreign keys, 3NF step, eight SQL parts (Databases). 2 + 1 + 14. Rank B to A
- **Set-up:** STUDENTS (StuNum, StuName, DateBirth, TutNum) with five rows; TUTORS (TutNum, TutName, RoomNum) with
  three rows.
- **(a)** foreign key (2): a field linking to the primary key of another table 1; lets tables be linked 1.
- **(b)** 2NF to 3NF (1): remove transitive dependencies.
- **(c)(i)** names and tutor numbers: `SELECT StuName, TutNum FROM STUDENTS` (1).
- **(c)(ii)** students of tutor 378: `WHERE TutNum = '378'` (1).
- **(c)(iii)** move tutor 378's students to 345 (2): `UPDATE STUDENTS SET TutNum = '345' WHERE TutNum = '378'`;
  1 update, 1 change. The only UPDATE on any paper held.
- **(c)(iv)** students with the same tutor as 13777 (2): sub query on the same table, 1 per SELECT.
- **(c)(v)** student names with tutor names (2): `SELECT StuName, TutName FROM STUDENTS, TUTORS WHERE STUDENTS.TutNum
  = TUTORS.TutNum`.
- **(c)(vi)** CREATE TABLE PHONES (RoomNum, PhoneNum, one phone per room) (2): table 1, fields 1, any sensible size.
- **(c)(vii)** two INSERT INTO PHONES VALUES rows (2).
- **(c)(viii)** names and dates of birth in descending age order (2): `ORDER BY DateBirth` (oldest first = earliest
  date first).

## Q4. Sequential vs indexed sequential, two hashes (File organisation). 5 + 2 + 2 + 2. Rank A
- **(a)** compare sequential and indexed sequential (5): sequential copies records to a new file to add or delete;
  indexed sequential uses blocks, a multi-level index, overflow areas, deleted records only marked. "If addition and
  deletion of records not discussed, max 4"; "If only one access type discussed, max 2"; must compare both for 3+.
- **(b)(i)** mid-square hash: square, pad to six digits, take the middle two (2): $123^2 = 015129$ → **51**;
  $223^2 = 049729$ → **97**.
- **(b)(ii)** right-hand two digits of the square (2): **29** and **29**.
- **(b)(iii)** discuss (2): the second is weaker, keys ending in the same two digits always collide; the first does
  not (e.g. $323^2 = 104329$).

## Q5. A fragment fit for parallel processing (Parallel processing). 2 marks. Rank A
- Given a dependent chain (a = b*c, d = a*e, f = a+d), write three independent statements: `a = b*c / d = b*e / f =
  b*g`. 1 for two independent statements, 1 for a third that uses neither result.

## Q6. Duplex modes and collisions (Networks). 3 + 3. Rank B
- **(a)** simplex, half duplex, full duplex, 1 each. **(b)** collision = two transmissions at once 1; detected 1; each
  waits a random time and resends 1.

## Q7. Arithmetic shifts and hex (Data representation). 2 + 2 + 2. Rank A
- **(a)(i)** arithmetic shift left 2 of 00001111 (2): **00111100**, multiplies by 4. (The specimen scheme prints
  01111000, which is a slip.)
- **(a)(ii)** same shift on 01001111 (2): the result (1)00111100 overflows, the left digit is lost 1; more bits needed
  or report an error 1.
- **(b)** why hex (2): easier for people to read and copy 1; example 2AD = 0010 1010 1101 1.

## Q8. Estate agent distributed database, Big Data, data mining (applications). 3 + 1 + 4. Rank B
- **(a)** why a distributed database (3): huge data spread over branch computers for performance; hard to keep all
  copies up to date; processing and data both distributed.
- **(b)** Big Data (1): too large and complex for standard database techniques.
- **(c)** data mining with a supermarket example (4): analysis of warehouse data 1; finds patterns 1; loyalty card
  data 1; targeted offers or product placement 1.

## Q9. Real time systems, multiprogramming, interrupt priorities (Operating systems). 6 + 4 + 4. Rank A
- **(a)** real time control (reacts fast enough to affect the outside; chemical plant cooling) and real time
  transaction processing (locks records to avoid double booking; theatre seats): definition 1 + example 2 each.
- **(b)** multiprogramming terms (4): several jobs in memory, time slice, scheduling, polling, partitions, interrupts.
- **(c)** a high priority then a medium priority interrupt arrive during a low priority task (4): low task halted;
  high ISR serviced; medium held until the high is done, then serviced; low task resumed.

## Q10. Depots, drivers, vehicles, supervisors (Databases: ER + 3NF). 3 + 6. Rank A
- **(a)** ER diagram (3): minus 1 per error.
- **(b)** tables (6): four named tables 1; primary keys 2 (3 correct = 1); foreign keys 3. DRIVER (DepotTown [F]),
  VEHICLE (DepotTown [F]), DEPOT (SupervisorID [F]), SUPERVISOR.

## Q11. Safety and security of an automated plant (banded essay). 13 marks banded 10-13 / 5-9 / 1-4. Rank A*
- Two areas: general issues (consistent, real time, safer for workers, 24/7, efficient, cheap to run, fewer staff,
  cannot adapt to faults) and security (built in from design, penetration testing, white hat hackers, malware via USB
  or remote access, damage, injury, reputation, blackmail or terrorism, staff vetting, physical security). Band 3 =
  "six or seven points in both areas"; band 2 = four or five in both; band 1 = two in both. Live papers cut the essay
  to 8-11 marks.
