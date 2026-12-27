// The tables behind the SQL cards, from tools/csbank/sql_contexts.py. Made by a script, not by hand.
window.TABLES={"music": {"intro": "A music school uses a relational database to store details of its pupils and the lessons they have booked.", "tables": [{"name": "PUPIL", "fields": [["PupilID", "INT"], ["Surname", "VARCHAR(20)"], ["Forename", "VARCHAR(20)"], ["Instrument", "VARCHAR(15)"], ["Grade", "INT"]], "rows": [[1041, "Hughes", "Amira", "Violin", 5], [1042, "Okafor", "Daniel", "Piano", 3], [1043, "Bevan", "Cerys", "Cello", 6], [1044, "Patel", "Ravi", "Piano", 2]]}, {"name": "LESSON", "fields": [["LessonID", "CHAR(6)"], ["PupilID", "INT"], ["LessonDate", "DATE"], ["Minutes", "INT"], ["Fee", "NUMERIC(5,2)"]], "rows": [["L00317", 1042, "2027-03-02", 30, 18.5], ["L00318", 1043, "2027-03-02", 60, 34.0], ["L00319", 1041, "2027-03-09", 45, 26.0], ["L00320", 1042, "2027-04-06", 30, 18.5], ["L00321", 1044, "2027-04-13", 60, 34.0]]}]}, "vets": {"intro": "A veterinary surgery stores details of the animals it treats and their appointments in a relational database.", "tables": [{"name": "ANIMAL", "fields": [["AnimalID", "CHAR(5)"], ["AnimalName", "VARCHAR(20)"], ["Species", "VARCHAR(15)"], ["OwnerSurname", "VARCHAR(25)"], ["YearOfBirth", "INT"]], "rows": [["A2210", "Bramble", "Rabbit", "Lloyd", 2023], ["A2211", "Max", "Dog", "Kowalski", 2018], ["A2212", "Pepper", "Cat", "Ahmed", 2020], ["A2213", "Bonnie", "Dog", "Lloyd", 2025]]}, {"name": "APPOINTMENT", "fields": [["ApptNo", "INT"], ["AnimalID", "CHAR(5)"], ["ApptDate", "DATE"], ["Vet", "VARCHAR(20)"], ["Charge", "NUMERIC(6,2)"]], "rows": [[5501, "A2211", "2027-05-04", "Rees", 48.0], [5502, "A2210", "2027-05-04", "Shah", 35.5], [5503, "A2213", "2027-05-18", "Rees", 112.75], [5504, "A2212", "2027-06-01", "Shah", 35.5], [5505, "A2211", "2027-06-15", "Shah", 64.2]]}]}, "bikes": {"intro": "A cycle hire company keeps details of its bikes and every hire in a relational database.", "tables": [{"name": "BIKE", "fields": [["BikeID", "CHAR(4)"], ["BikeType", "VARCHAR(15)"], ["FrameSize", "INT"], ["DailyRate", "NUMERIC(5,2)"], ["Depot", "VARCHAR(20)"]], "rows": [["B101", "Mountain", 18, 25.0, "Bala"], ["B102", "Electric", 17, 40.0, "Bala"], ["B103", "Hybrid", 19, 20.0, "Dolgellau"], ["B104", "Electric", 19, 40.0, "Dolgellau"]]}, {"name": "HIRE", "fields": [["HireNo", "INT"], ["BikeID", "CHAR(4)"], ["CustomerName", "VARCHAR(30)"], ["StartDate", "DATE"], ["Days", "INT"]], "rows": [[880, "B102", "J Morgan", "2027-07-03", 2], [881, "B101", "S Ellis", "2027-07-05", 5], [882, "B104", "P Okoro", "2027-07-19", 1], [883, "B103", "A Haddad", "2027-08-02", 3], [884, "B102", "L Turner", "2027-08-09", 4]]}]}, "cinema": {"intro": "An independent cinema stores details of the films it shows and each screening in a relational database.", "tables": [{"name": "FILM", "fields": [["FilmID", "CHAR(4)"], ["Title", "VARCHAR(40)"], ["Certificate", "CHAR(3)"], ["RunningTime", "INT"], ["Language", "VARCHAR(15)"]], "rows": [["F501", "Northern Lights", "PG", 104, "English"], ["F502", "The Long Road", "15", 131, "Welsh"], ["F503", "Paper Planes", "U", 92, "English"], ["F504", "Night Market", "12A", 118, "Korean"]]}, {"name": "SCREENING", "fields": [["ScreeningID", "INT"], ["FilmID", "CHAR(4)"], ["ScreenDate", "DATE"], ["Screen", "INT"], ["TicketPrice", "NUMERIC(4,2)"]], "rows": [[7001, "F503", "2027-10-02", 1, 6.5], [7002, "F502", "2027-10-02", 2, 8.75], [7003, "F501", "2027-10-16", 1, 7.25], [7004, "F504", "2027-10-23", 2, 8.75], [7005, "F503", "2027-11-06", 2, 6.5]]}]}, "garden": {"intro": "A garden centre takes online orders for plants and stores them in a relational database.", "tables": [{"name": "PLANT", "fields": [["PlantCode", "CHAR(5)"], ["PlantName", "VARCHAR(30)"], ["Category", "VARCHAR(15)"], ["Price", "NUMERIC(5,2)"], ["InStock", "INT"]], "rows": [["P0310", "Lavender", "Shrub", 6.99, 40], ["P0311", "Foxglove", "Perennial", 4.5, 12], ["P0312", "Japanese Maple", "Tree", 34.99, 3], ["P0313", "Hosta", "Perennial", 7.25, 0]]}, {"name": "PLANTORDER", "fields": [["OrderNo", "INT"], ["PlantCode", "CHAR(5)"], ["OrderDate", "DATE"], ["Quantity", "INT"], ["Delivery", "VARCHAR(10)"]], "rows": [[22101, "P0310", "2027-04-03", 6, "Courier"], [22102, "P0312", "2027-04-10", 1, "Collect"], [22103, "P0311", "2027-04-24", 10, "Courier"], [22104, "P0310", "2027-05-01", 3, "Collect"], [22105, "P0313", "2027-05-08", 4, "Courier"]]}]}, "gym": {"intro": "A leisure centre stores details of its members and their fitness class bookings in a relational database.", "tables": [{"name": "MEMBER", "fields": [["MemberID", "CHAR(5)"], ["MemberName", "VARCHAR(30)"], ["MembershipType", "VARCHAR(10)"], ["JoinYear", "INT"], ["MonthlyFee", "NUMERIC(5,2)"]], "rows": [["G0071", "Hana Begum", "Peak", 2022, 32.0], ["G0072", "Tomos Rhys", "Off-peak", 2025, 21.5], ["G0073", "Lucy Fox", "Peak", 2019, 32.0], ["G0074", "Arjun Nair", "Student", 2026, 15.0]]}, {"name": "CLASSBOOKING", "fields": [["BookingID", "INT"], ["MemberID", "CHAR(5)"], ["ClassName", "VARCHAR(20)"], ["ClassDate", "DATE"], ["Places", "INT"]], "rows": [[4401, "G0073", "Spin", "2027-01-11", 1], [4402, "G0071", "Yoga", "2027-01-11", 2], [4403, "G0074", "Spin", "2027-01-25", 1], [4404, "G0072", "Pilates", "2027-02-01", 1], [4405, "G0073", "Yoga", "2027-02-08", 2]]}]}, "studio": {"intro": "A recording studio stores details of the bands that use it and their recording sessions in a relational database.", "tables": [{"name": "BAND", "fields": [["BandID", "CHAR(3)"], ["BandName", "VARCHAR(30)"], ["Genre", "VARCHAR(15)"], ["Members", "INT"], ["ContactEmail", "VARCHAR(40)"]], "rows": [["B21", "The Estuary", "Indie", 4, "estuary@mail.example"], ["B22", "Slate Hearts", "Rock", 5, "slate@mail.example"], ["B23", "Moorland", "Folk", 3, "moor@mail.example"], ["B24", "Neon Tide", "Electronic", 2, "neon@mail.example"]]}, {"name": "RECSESSION", "fields": [["SessionID", "INT"], ["BandID", "CHAR(3)"], ["SessionDate", "DATE"], ["Hours", "INT"], ["Engineer", "VARCHAR(20)"]], "rows": [[651, "B23", "2027-02-06", 4, "Cai"], [652, "B21", "2027-02-13", 8, "Mira"], [653, "B22", "2027-02-20", 6, "Cai"], [654, "B24", "2027-03-06", 3, "Mira"], [655, "B21", "2027-03-13", 5, "Cai"]]}]}, "dentist": {"intro": "A dental practice keeps details of its patients and their appointments in a relational database.", "tables": [{"name": "PATIENT", "fields": [["PatientNo", "CHAR(6)"], ["Surname", "VARCHAR(25)"], ["Forename", "VARCHAR(20)"], ["DateOfBirth", "DATE"], ["NHS", "BOOLEAN"]], "rows": [["P40021", "Ward", "Isla", "2009-04-17", "TRUE"], ["P40022", "Haddad", "Omar", "1987-11-02", "FALSE"], ["P40023", "Griffiths", "Seren", "2014-08-30", "TRUE"], ["P40024", "Clarke", "Jacob", "1965-01-21", "TRUE"]]}, {"name": "DENTALAPPT", "fields": [["ApptID", "INT"], ["PatientNo", "CHAR(6)"], ["ApptDate", "DATE"], ["Treatment", "VARCHAR(20)"], ["Charge", "NUMERIC(6,2)"]], "rows": [[10301, "P40022", "2027-09-03", "Check-up", 55.0], [10302, "P40024", "2027-09-03", "Filling", 73.2], [10303, "P40021", "2027-09-17", "Check-up", 0.0], [10304, "P40022", "2027-10-01", "Crown", 420.0], [10305, "P40023", "2027-10-08", "Check-up", 0.0]]}]}, "venue": {"intro": "A concert venue stores details of the acts it books and their gigs in a relational database.", "tables": [{"name": "ACT", "fields": [["ActID", "INT"], ["ActName", "VARCHAR(30)"], ["HomeCountry", "VARCHAR(20)"], ["Fee", "NUMERIC(8,2)"], ["Headliner", "BOOLEAN"]], "rows": [[91, "Copper Kites", "Wales", 1500.0, "FALSE"], [92, "Lumen", "Norway", 4200.0, "TRUE"], [93, "The Harbour Lights", "Ireland", 2750.0, "TRUE"], [94, "Dusk Choir", "Wales", 900.0, "FALSE"]]}, {"name": "GIG", "fields": [["GigID", "CHAR(5)"], ["ActID", "INT"], ["GigDate", "DATE"], ["TicketsSold", "INT"], ["TicketPrice", "NUMERIC(5,2)"]], "rows": [["G2701", 92, "2027-03-12", 1180, 32.5], ["G2702", 91, "2027-03-19", 410, 15.0], ["G2703", 93, "2027-04-02", 960, 27.5], ["G2704", 94, "2027-04-09", 230, 12.0], ["G2705", 91, "2027-04-23", 655, 15.0]]}]}, "ski": {"intro": "A dry ski slope stores details of its instructors and the group sessions they teach in a relational database.", "tables": [{"name": "INSTRUCTOR", "fields": [["InstructorID", "CHAR(3)"], ["InstructorName", "VARCHAR(30)"], ["Discipline", "VARCHAR(12)"], ["Level", "INT"], ["StartYear", "INT"]], "rows": [["I01", "Carys Lloyd", "Ski", 3, 2015], ["I02", "Ben Hart", "Snowboard", 2, 2021], ["I03", "Noor Saleh", "Ski", 4, 2011], ["I04", "Liam Pugh", "Snowboard", 1, 2025]]}, {"name": "GROUPSESSION", "fields": [["SessionNo", "INT"], ["InstructorID", "CHAR(3)"], ["SessionDate", "DATE"], ["GroupSize", "INT"], ["PricePerPerson", "NUMERIC(5,2)"]], "rows": [[501, "I03", "2027-12-04", 8, 22.0], [502, "I02", "2027-12-04", 5, 25.0], [503, "I01", "2027-12-18", 10, 22.0], [504, "I04", "2028-01-08", 4, 25.0], [505, "I03", "2028-01-15", 6, 30.0]]}]}};
window.SQLCASES={
 "sub": [
  {
   "ctx": "music",
   "ask": "Write an SQL command to output the Forename and Surname of all pupils who had a lesson on 6 April 2027. [2]",
   "model": "SELECT Forename, Surname FROM PUPIL\nWHERE PupilID IN\n  (SELECT PupilID FROM LESSON WHERE LessonDate = '06/04/2027')",
   "p1": "SELECT Forename, Surname FROM PUPIL WHERE PupilID IN",
   "p2": "(SELECT PupilID FROM LESSON WHERE LessonDate = '06/04/2027')",
   "r1": "select\\s+(Forename\\s*,\\s*Surname|Surname\\s*,\\s*Forename)\\s+from\\s+PUPIL\\s+where\\s+(PUPIL\\.)?PupilID\\s+in\\b",
   "r2": "\\(\\s*select\\s+(LESSON\\.)?PupilID\\s+from\\s+LESSON\\s+where\\s+(LESSON\\.)?LessonDate\\s*=\\s*['\"]06/04/2027['\"]\\s*\\)",
   "pn": "PUPIL",
   "kn": "LESSON",
   "pk": "PupilID",
   "fk": "PupilID",
   "a": "Forename",
   "b": "Surname",
   "cond": "LessonDate = '06/04/2027'",
   "ph": "pupils who had a lesson on 6 April 2027",
   "pnl": [
    "pupil"
   ],
   "knl": [
    "lesson"
   ],
   "pkl": [
    "pupilid"
   ],
   "fkl": [
    "pupilid"
   ]
  },
  {
   "ctx": "vets",
   "ask": "Write an SQL command to output the AnimalName and OwnerSurname of all animals that have had an appointment with the vet Shah. [2]",
   "model": "SELECT AnimalName, OwnerSurname FROM ANIMAL\nWHERE AnimalID IN\n  (SELECT AnimalID FROM APPOINTMENT WHERE Vet = 'Shah')",
   "p1": "SELECT AnimalName, OwnerSurname FROM ANIMAL WHERE AnimalID IN",
   "p2": "(SELECT AnimalID FROM APPOINTMENT WHERE Vet = 'Shah')",
   "r1": "select\\s+(AnimalName\\s*,\\s*OwnerSurname|OwnerSurname\\s*,\\s*AnimalName)\\s+from\\s+ANIMAL\\s+where\\s+(ANIMAL\\.)?AnimalID\\s+in\\b",
   "r2": "\\(\\s*select\\s+(APPOINTMENT\\.)?AnimalID\\s+from\\s+APPOINTMENT\\s+where\\s+(APPOINTMENT\\.)?Vet\\s*=\\s*['\"]Shah['\"]\\s*\\)",
   "pn": "ANIMAL",
   "kn": "APPOINTMENT",
   "pk": "AnimalID",
   "fk": "AnimalID",
   "a": "AnimalName",
   "b": "OwnerSurname",
   "cond": "Vet = 'Shah'",
   "ph": "animals that have had an appointment with the vet Shah",
   "pnl": [
    "animal"
   ],
   "knl": [
    "appointment"
   ],
   "pkl": [
    "animalid"
   ],
   "fkl": [
    "animalid"
   ]
  },
  {
   "ctx": "bikes",
   "ask": "Write an SQL command to output the BikeID and BikeType of all bikes that have been hired by S Ellis. [2]",
   "model": "SELECT BikeID, BikeType FROM BIKE\nWHERE BikeID IN\n  (SELECT BikeID FROM HIRE WHERE CustomerName = 'S Ellis')",
   "p1": "SELECT BikeID, BikeType FROM BIKE WHERE BikeID IN",
   "p2": "(SELECT BikeID FROM HIRE WHERE CustomerName = 'S Ellis')",
   "r1": "select\\s+(BikeID\\s*,\\s*BikeType|BikeType\\s*,\\s*BikeID)\\s+from\\s+BIKE\\s+where\\s+(BIKE\\.)?BikeID\\s+in\\b",
   "r2": "\\(\\s*select\\s+(HIRE\\.)?BikeID\\s+from\\s+HIRE\\s+where\\s+(HIRE\\.)?CustomerName\\s*=\\s*['\"]S\\s*Ellis['\"]\\s*\\)",
   "pn": "BIKE",
   "kn": "HIRE",
   "pk": "BikeID",
   "fk": "BikeID",
   "a": "BikeID",
   "b": "BikeType",
   "cond": "CustomerName = 'S Ellis'",
   "ph": "bikes that have been hired by S Ellis",
   "pnl": [
    "bike"
   ],
   "knl": [
    "hire"
   ],
   "pkl": [
    "bikeid"
   ],
   "fkl": [
    "bikeid"
   ]
  },
  {
   "ctx": "cinema",
   "ask": "Write an SQL command to output the Title and Language of all films that have a screening with a ticket price of more than £8. [2]",
   "model": "SELECT Title, Language FROM FILM\nWHERE FilmID IN\n  (SELECT FilmID FROM SCREENING WHERE TicketPrice > 8)",
   "p1": "SELECT Title, Language FROM FILM WHERE FilmID IN",
   "p2": "(SELECT FilmID FROM SCREENING WHERE TicketPrice > 8)",
   "r1": "select\\s+(Title\\s*,\\s*Language|Language\\s*,\\s*Title)\\s+from\\s+FILM\\s+where\\s+(FILM\\.)?FilmID\\s+in\\b",
   "r2": "\\(\\s*select\\s+(SCREENING\\.)?FilmID\\s+from\\s+SCREENING\\s+where\\s+(SCREENING\\.)?TicketPrice\\s*>\\s*8\\s*\\)",
   "pn": "FILM",
   "kn": "SCREENING",
   "pk": "FilmID",
   "fk": "FilmID",
   "a": "Title",
   "b": "Language",
   "cond": "TicketPrice > 8",
   "ph": "films that have a screening with a ticket price of more than £8",
   "pnl": [
    "film"
   ],
   "knl": [
    "screening"
   ],
   "pkl": [
    "filmid"
   ],
   "fkl": [
    "filmid"
   ]
  },
  {
   "ctx": "garden",
   "ask": "Write an SQL command to output the PlantName and Category of all plants that have been ordered for collection. [2]",
   "model": "SELECT PlantName, Category FROM PLANT\nWHERE PlantCode IN\n  (SELECT PlantCode FROM PLANTORDER WHERE Delivery = 'Collect')",
   "p1": "SELECT PlantName, Category FROM PLANT WHERE PlantCode IN",
   "p2": "(SELECT PlantCode FROM PLANTORDER WHERE Delivery = 'Collect')",
   "r1": "select\\s+(PlantName\\s*,\\s*Category|Category\\s*,\\s*PlantName)\\s+from\\s+PLANT\\s+where\\s+(PLANT\\.)?PlantCode\\s+in\\b",
   "r2": "\\(\\s*select\\s+(PLANTORDER\\.)?PlantCode\\s+from\\s+PLANTORDER\\s+where\\s+(PLANTORDER\\.)?Delivery\\s*=\\s*['\"]Collect['\"]\\s*\\)",
   "pn": "PLANT",
   "kn": "PLANTORDER",
   "pk": "PlantCode",
   "fk": "PlantCode",
   "a": "PlantName",
   "b": "Category",
   "cond": "Delivery = 'Collect'",
   "ph": "plants that have been ordered for collection",
   "pnl": [
    "plant"
   ],
   "knl": [
    "plantorder"
   ],
   "pkl": [
    "plantcode"
   ],
   "fkl": [
    "plantcode"
   ]
  },
  {
   "ctx": "gym",
   "ask": "Write an SQL command to output the MemberName and MembershipType of all members who have booked a Yoga class. [2]",
   "model": "SELECT MemberName, MembershipType FROM MEMBER\nWHERE MemberID IN\n  (SELECT MemberID FROM CLASSBOOKING WHERE ClassName = 'Yoga')",
   "p1": "SELECT MemberName, MembershipType FROM MEMBER WHERE MemberID IN",
   "p2": "(SELECT MemberID FROM CLASSBOOKING WHERE ClassName = 'Yoga')",
   "r1": "select\\s+(MemberName\\s*,\\s*MembershipType|MembershipType\\s*,\\s*MemberName)\\s+from\\s+MEMBER\\s+where\\s+(MEMBER\\.)?MemberID\\s+in\\b",
   "r2": "\\(\\s*select\\s+(CLASSBOOKING\\.)?MemberID\\s+from\\s+CLASSBOOKING\\s+where\\s+(CLASSBOOKING\\.)?ClassName\\s*=\\s*['\"]Yoga['\"]\\s*\\)",
   "pn": "MEMBER",
   "kn": "CLASSBOOKING",
   "pk": "MemberID",
   "fk": "MemberID",
   "a": "MemberName",
   "b": "MembershipType",
   "cond": "ClassName = 'Yoga'",
   "ph": "members who have booked a Yoga class",
   "pnl": [
    "member"
   ],
   "knl": [
    "classbooking"
   ],
   "pkl": [
    "memberid"
   ],
   "fkl": [
    "memberid"
   ]
  },
  {
   "ctx": "studio",
   "ask": "Write an SQL command to output the BandName and Genre of all bands that have recorded with the engineer Mira. [2]",
   "model": "SELECT BandName, Genre FROM BAND\nWHERE BandID IN\n  (SELECT BandID FROM RECSESSION WHERE Engineer = 'Mira')",
   "p1": "SELECT BandName, Genre FROM BAND WHERE BandID IN",
   "p2": "(SELECT BandID FROM RECSESSION WHERE Engineer = 'Mira')",
   "r1": "select\\s+(BandName\\s*,\\s*Genre|Genre\\s*,\\s*BandName)\\s+from\\s+BAND\\s+where\\s+(BAND\\.)?BandID\\s+in\\b",
   "r2": "\\(\\s*select\\s+(RECSESSION\\.)?BandID\\s+from\\s+RECSESSION\\s+where\\s+(RECSESSION\\.)?Engineer\\s*=\\s*['\"]Mira['\"]\\s*\\)",
   "pn": "BAND",
   "kn": "RECSESSION",
   "pk": "BandID",
   "fk": "BandID",
   "a": "BandName",
   "b": "Genre",
   "cond": "Engineer = 'Mira'",
   "ph": "bands that have recorded with the engineer Mira",
   "pnl": [
    "band"
   ],
   "knl": [
    "recsession"
   ],
   "pkl": [
    "bandid"
   ],
   "fkl": [
    "bandid"
   ]
  },
  {
   "ctx": "dentist",
   "ask": "Write an SQL command to output the Forename and Surname of all patients who have had a check-up. [2]",
   "model": "SELECT Forename, Surname FROM PATIENT\nWHERE PatientNo IN\n  (SELECT PatientNo FROM DENTALAPPT WHERE Treatment = 'Check-up')",
   "p1": "SELECT Forename, Surname FROM PATIENT WHERE PatientNo IN",
   "p2": "(SELECT PatientNo FROM DENTALAPPT WHERE Treatment = 'Check-up')",
   "r1": "select\\s+(Forename\\s*,\\s*Surname|Surname\\s*,\\s*Forename)\\s+from\\s+PATIENT\\s+where\\s+(PATIENT\\.)?PatientNo\\s+in\\b",
   "r2": "\\(\\s*select\\s+(DENTALAPPT\\.)?PatientNo\\s+from\\s+DENTALAPPT\\s+where\\s+(DENTALAPPT\\.)?Treatment\\s*=\\s*['\"]Check\\-up['\"]\\s*\\)",
   "pn": "PATIENT",
   "kn": "DENTALAPPT",
   "pk": "PatientNo",
   "fk": "PatientNo",
   "a": "Forename",
   "b": "Surname",
   "cond": "Treatment = 'Check-up'",
   "ph": "patients who have had a check-up",
   "pnl": [
    "patient"
   ],
   "knl": [
    "dentalappt"
   ],
   "pkl": [
    "patientno"
   ],
   "fkl": [
    "patientno"
   ]
  },
  {
   "ctx": "venue",
   "ask": "Write an SQL command to output the ActName and HomeCountry of all acts that have played a gig with tickets under £20. [2]",
   "model": "SELECT ActName, HomeCountry FROM ACT\nWHERE ActID IN\n  (SELECT ActID FROM GIG WHERE TicketPrice < 20)",
   "p1": "SELECT ActName, HomeCountry FROM ACT WHERE ActID IN",
   "p2": "(SELECT ActID FROM GIG WHERE TicketPrice < 20)",
   "r1": "select\\s+(ActName\\s*,\\s*HomeCountry|HomeCountry\\s*,\\s*ActName)\\s+from\\s+ACT\\s+where\\s+(ACT\\.)?ActID\\s+in\\b",
   "r2": "\\(\\s*select\\s+(GIG\\.)?ActID\\s+from\\s+GIG\\s+where\\s+(GIG\\.)?TicketPrice\\s*<\\s*20\\s*\\)",
   "pn": "ACT",
   "kn": "GIG",
   "pk": "ActID",
   "fk": "ActID",
   "a": "ActName",
   "b": "HomeCountry",
   "cond": "TicketPrice < 20",
   "ph": "acts that have played a gig with tickets under £20",
   "pnl": [
    "act"
   ],
   "knl": [
    "gig"
   ],
   "pkl": [
    "actid"
   ],
   "fkl": [
    "actid"
   ]
  },
  {
   "ctx": "ski",
   "ask": "Write an SQL command to output the InstructorName and Level of all instructors who have taught a group of fewer than 6. [2]",
   "model": "SELECT InstructorName, Level FROM INSTRUCTOR\nWHERE InstructorID IN\n  (SELECT InstructorID FROM GROUPSESSION WHERE GroupSize < 6)",
   "p1": "SELECT InstructorName, Level FROM INSTRUCTOR WHERE InstructorID IN",
   "p2": "(SELECT InstructorID FROM GROUPSESSION WHERE GroupSize < 6)",
   "r1": "select\\s+(InstructorName\\s*,\\s*Level|Level\\s*,\\s*InstructorName)\\s+from\\s+INSTRUCTOR\\s+where\\s+(INSTRUCTOR\\.)?InstructorID\\s+in\\b",
   "r2": "\\(\\s*select\\s+(GROUPSESSION\\.)?InstructorID\\s+from\\s+GROUPSESSION\\s+where\\s+(GROUPSESSION\\.)?GroupSize\\s*<\\s*6\\s*\\)",
   "pn": "INSTRUCTOR",
   "kn": "GROUPSESSION",
   "pk": "InstructorID",
   "fk": "InstructorID",
   "a": "InstructorName",
   "b": "Level",
   "cond": "GroupSize < 6",
   "ph": "instructors who have taught a group of fewer than 6",
   "pnl": [
    "instructor"
   ],
   "knl": [
    "groupsession"
   ],
   "pkl": [
    "instructorid"
   ],
   "fkl": [
    "instructorid"
   ]
  }
 ],
 "create": [
  {
   "intro": "A music school uses a relational database to store details of its pupils and the lessons they have booked.",
   "ask": "The school now wants to store details of its teachers in a table called TEACHER. An example record is:<br><small>TeacherID: T007<br>TeacherName: Gwen Pryce<br>HourlyRate: 36.50<br>DBSChecked: TRUE</small>Write an SQL command that will create the TEACHER table using appropriate data types and sizes. [4]",
   "model": "CREATE TABLE TEACHER (\n  TeacherID CHAR(4) NOT NULL PRIMARY KEY,\n  TeacherName VARCHAR(30),\n  HourlyRate NUMERIC(5,2),\n  DBSChecked BOOLEAN\n)",
   "p1": "CREATE TABLE TEACHER with every field and a suitable data type",
   "c3": "notnull:TeacherID",
   "c4": "money:HourlyRate:2",
   "p2": "TeacherID is the PRIMARY KEY",
   "p3": "TeacherID is NOT NULL",
   "p4": "HourlyRate NUMERIC with 2 decimal places",
   "r1": "create\\s+table\\s+TEACHER\\s*\\((?=[\\s\\S]*\\bTeacherID\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bTeacherName\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bHourlyRate\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bDBSChecked\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))",
   "r2": "(TeacherID[^,]*primary\\s+key|primary\\s+key\\s*\\(\\s*TeacherID\\s*\\))",
   "r3": "TeacherID[^,]*not\\s+null",
   "r4": "HourlyRate\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"
  },
  {
   "intro": "A veterinary surgery stores details of the animals it treats and their appointments in a relational database.",
   "ask": "The surgery now wants to record the medicines it sells in a table called MEDICINE. An example record is:<br><small>MedicineCode: MED104<br>MedicineName: Wormer tablet<br>PricePerDose: 4.25<br>PrescriptionOnly: FALSE</small>Write an SQL command that will create the MEDICINE table using appropriate data types and sizes. [4]",
   "model": "CREATE TABLE MEDICINE (\n  MedicineCode CHAR(6) NOT NULL PRIMARY KEY,\n  MedicineName VARCHAR(30),\n  PricePerDose NUMERIC(5,2),\n  PrescriptionOnly BOOLEAN\n)",
   "p1": "CREATE TABLE MEDICINE with every field and a suitable data type",
   "c3": "notnull:MedicineCode",
   "c4": "money:PricePerDose:1",
   "p2": "MedicineCode is the PRIMARY KEY",
   "p3": "MedicineCode is NOT NULL",
   "p4": "PricePerDose NUMERIC with 2 decimal places",
   "r1": "create\\s+table\\s+MEDICINE\\s*\\((?=[\\s\\S]*\\bMedicineCode\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bMedicineName\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bPricePerDose\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bPrescriptionOnly\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))",
   "r2": "(MedicineCode[^,]*primary\\s+key|primary\\s+key\\s*\\(\\s*MedicineCode\\s*\\))",
   "r3": "MedicineCode[^,]*not\\s+null",
   "r4": "PricePerDose\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"
  },
  {
   "intro": "An independent cinema stores details of the films it shows and each screening in a relational database.",
   "ask": "The cinema now wants to store details of its ushers in a table called USHER. An example record is:<br><small>UsherID: 14<br>UsherName: Owain Thomas<br>HourlyPay: 11.44<br>FirstAider: TRUE</small>Write an SQL command that will create the USHER table using appropriate data types and sizes. [4]",
   "model": "CREATE TABLE USHER (\n  UsherID INT NOT NULL PRIMARY KEY,\n  UsherName VARCHAR(30),\n  HourlyPay NUMERIC(5,2),\n  FirstAider BOOLEAN\n)",
   "p1": "CREATE TABLE USHER with every field and a suitable data type",
   "c3": "notnull:UsherID",
   "c4": "money:HourlyPay:2",
   "p2": "UsherID is the PRIMARY KEY",
   "p3": "UsherID is NOT NULL",
   "p4": "HourlyPay NUMERIC with 2 decimal places",
   "r1": "create\\s+table\\s+USHER\\s*\\((?=[\\s\\S]*\\bUsherID\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bUsherName\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bHourlyPay\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bFirstAider\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))",
   "r2": "(UsherID[^,]*primary\\s+key|primary\\s+key\\s*\\(\\s*UsherID\\s*\\))",
   "r3": "UsherID[^,]*not\\s+null",
   "r4": "HourlyPay\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"
  },
  {
   "intro": "A garden centre takes online orders for plants and stores them in a relational database.",
   "ask": "The garden centre now wants to store details of its suppliers in a table called SUPPLIER. An example record is:<br><small>SupplierID: S04<br>SupplierName: Greenfield Nurseries<br>MinimumOrder: 150.00<br>Organic: TRUE</small>Write an SQL command that will create the SUPPLIER table using appropriate data types and sizes. [4]",
   "model": "CREATE TABLE SUPPLIER (\n  SupplierID CHAR(3) NOT NULL PRIMARY KEY,\n  SupplierName VARCHAR(30),\n  MinimumOrder NUMERIC(6,2),\n  Organic BOOLEAN\n)",
   "p1": "CREATE TABLE SUPPLIER with every field and a suitable data type",
   "c3": "notnull:SupplierID",
   "c4": "money:MinimumOrder:3",
   "p2": "SupplierID is the PRIMARY KEY",
   "p3": "SupplierID is NOT NULL",
   "p4": "MinimumOrder NUMERIC with 2 decimal places",
   "r1": "create\\s+table\\s+SUPPLIER\\s*\\((?=[\\s\\S]*\\bSupplierID\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bSupplierName\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bMinimumOrder\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bOrganic\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))",
   "r2": "(SupplierID[^,]*primary\\s+key|primary\\s+key\\s*\\(\\s*SupplierID\\s*\\))",
   "r3": "SupplierID[^,]*not\\s+null",
   "r4": "MinimumOrder\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"
  },
  {
   "intro": "A leisure centre stores details of its members and their fitness class bookings in a relational database.",
   "ask": "The centre now rents out lockers and wants to store them in a table called LOCKER. An example record is:<br><small>LockerNo: 12<br>Location: Pool<br>RentPerMonth: 4.00<br>Available: TRUE</small>Write an SQL command that will create the LOCKER table using appropriate data types and sizes. [4]",
   "model": "CREATE TABLE LOCKER (\n  LockerNo INT NOT NULL PRIMARY KEY,\n  Location VARCHAR(15),\n  RentPerMonth NUMERIC(4,2),\n  Available BOOLEAN\n)",
   "p1": "CREATE TABLE LOCKER with every field and a suitable data type",
   "c3": "notnull:LockerNo",
   "c4": "money:RentPerMonth:1",
   "p2": "LockerNo is the PRIMARY KEY",
   "p3": "LockerNo is NOT NULL",
   "p4": "RentPerMonth NUMERIC with 2 decimal places",
   "r1": "create\\s+table\\s+LOCKER\\s*\\((?=[\\s\\S]*\\bLockerNo\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bLocation\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bRentPerMonth\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bAvailable\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))",
   "r2": "(LockerNo[^,]*primary\\s+key|primary\\s+key\\s*\\(\\s*LockerNo\\s*\\))",
   "r3": "LockerNo[^,]*not\\s+null",
   "r4": "RentPerMonth\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"
  },
  {
   "intro": "A recording studio stores details of the bands that use it and their recording sessions in a relational database.",
   "ask": "The studio now hires out equipment and wants to store it in a table called EQUIPMENT. An example record is:<br><small>ItemNo: 81<br>ItemName: Valve amplifier<br>HireCharge: 25.00<br>NeedsRepair: FALSE</small>Write an SQL command that will create the EQUIPMENT table using appropriate data types and sizes. [4]",
   "model": "CREATE TABLE EQUIPMENT (\n  ItemNo INT NOT NULL PRIMARY KEY,\n  ItemName VARCHAR(30),\n  HireCharge NUMERIC(5,2),\n  NeedsRepair BOOLEAN\n)",
   "p1": "CREATE TABLE EQUIPMENT with every field and a suitable data type",
   "c3": "notnull:ItemNo",
   "c4": "money:HireCharge:2",
   "p2": "ItemNo is the PRIMARY KEY",
   "p3": "ItemNo is NOT NULL",
   "p4": "HireCharge NUMERIC with 2 decimal places",
   "r1": "create\\s+table\\s+EQUIPMENT\\s*\\((?=[\\s\\S]*\\bItemNo\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bItemName\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bHireCharge\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bNeedsRepair\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))",
   "r2": "(ItemNo[^,]*primary\\s+key|primary\\s+key\\s*\\(\\s*ItemNo\\s*\\))",
   "r3": "ItemNo[^,]*not\\s+null",
   "r4": "HireCharge\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"
  },
  {
   "intro": "A concert venue stores details of the acts it books and their gigs in a relational database.",
   "ask": "The venue now wants to store details of its stewards in a table called STEWARD. An example record is:<br><small>StewardID: ST01<br>StewardName: Gareth Hopkins<br>ShiftRate: 72.00<br>Licensed: TRUE</small>Write an SQL command that will create the STEWARD table using appropriate data types and sizes. [4]",
   "model": "CREATE TABLE STEWARD (\n  StewardID CHAR(4) NOT NULL PRIMARY KEY,\n  StewardName VARCHAR(30),\n  ShiftRate NUMERIC(5,2),\n  Licensed BOOLEAN\n)",
   "p1": "CREATE TABLE STEWARD with every field and a suitable data type",
   "c3": "notnull:StewardID",
   "c4": "money:ShiftRate:2",
   "p2": "StewardID is the PRIMARY KEY",
   "p3": "StewardID is NOT NULL",
   "p4": "ShiftRate NUMERIC with 2 decimal places",
   "r1": "create\\s+table\\s+STEWARD\\s*\\((?=[\\s\\S]*\\bStewardID\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bStewardName\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bShiftRate\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))(?=[\\s\\S]*\\bLicensed\\s+(char|varchar|int|integer|numeric|decimal|date|datetime|time|bool|boolean|text|real|float))",
   "r2": "(StewardID[^,]*primary\\s+key|primary\\s+key\\s*\\(\\s*StewardID\\s*\\))",
   "r3": "StewardID[^,]*not\\s+null",
   "r4": "ShiftRate\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"
  }
 ]
};
